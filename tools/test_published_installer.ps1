param([Parameter(Mandatory)][string]$Repository, [string]$OutDir = "$env:RUNNER_TEMP/gs-installer-smoke")
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_OS -ne 'Windows') { throw 'Only run on isolated GitHub Windows VM' }
. (Join-Path $PSScriptRoot 'release-preflight.ps1')
$specs = @(Read-GsPublicReleaseSpecs)
$app = @($specs | Where-Object { $_.repo -ceq $Repository })
if ($app.Count -ne 1) { throw 'Unknown app' }
$app = $app[0]
$commit = Confirm-GsReleaseProvenance $app
$exeNames=@{Opsis='Opsis.exe';GearWin='GearWin.exe';OpsisMediaSuite='Opsis Media Suite.exe';OpsisNewsCrawler='OpsisNewsCrawler.exe';Kombos='Kombos.exe';'san-shmera'='Chronikologio.exe'}
New-Item -ItemType Directory -Force $OutDir | Out-Null
$setup=Join-Path $env:RUNNER_TEMP $app.asset
$sum="$setup.sha256"
Invoke-WebRequest -Uri $app.url -OutFile $setup -UseBasicParsing -TimeoutSec 600
Invoke-WebRequest -Uri ($app.url+'.sha256') -OutFile $sum -UseBasicParsing -TimeoutSec 60
$hash = Confirm-GsReleaseBytes $app $setup $sum
$roots=@('HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall','HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall')
function FindEntry {
  foreach($root in $roots) {
    $key=Join-Path $root $app.appId
    if(Test-Path -LiteralPath $key) { Get-ItemProperty -LiteralPath $key }
  }
}
function InvokeSetup([string]$File,[string]$Arguments,[string]$Label) {
  $sw=[Diagnostics.Stopwatch]::StartNew()
  $p=Start-Process -FilePath $File -ArgumentList $Arguments -PassThru
  if(!$p.WaitForExit(480000)){ Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; throw "$Label timeout" }
  $sw.Stop()
  if($p.ExitCode -ne 0){throw "$Label exit $($p.ExitCode)"}
  return [Math]::Round($sw.Elapsed.TotalSeconds,2)
}
$before=@(FindEntry)
if ($before.Count -ne 0) { throw 'Runner is not a clean installation environment' }
$dir=Join-Path $env:ProgramFiles "GSAppLabs-CI\$Repository"
$installLog=Join-Path $OutDir 'install.log'
$uninstallLog=Join-Path $OutDir 'uninstall.log'
$extra='/TASKS=""'
if($Repository -eq 'Opsis'){ $extra+=' /DEPS=none' }
if($Repository -eq 'OpsisNewsCrawler'){ $extra+=' /MODE=separate /DEPS=none' }
if($Repository -eq 'san-shmera'){ $extra+=' /COMPONENTS="app"' }
$argsList="/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP- /DIR=`"$dir`" /LOG=`"$installLog`" $extra"
$report=[ordered]@{
  repo=$Repository;release=$app.version;installerSha256=$hash
  releaseId=$app.provenance.releaseId;tagCommit=$app.provenance.sourceCommit;assetId=$app.provenance.assetId
  cleanInstall='not-run';uninstall='not-run';sameVersionRepair='not-run';crossVersionUpgrade='not-run'
  runtimeLaunch='not-run';signatureChanged=$false;thirdPartyPublication='not-submitted'
}
try {
  $report.installSeconds=InvokeSetup $setup $argsList 'Silent clean install'
  $entries=@(FindEntry)
  if($entries.Count -ne 1){throw "Expected one uninstall entry, found $($entries.Count)"}
  $entry=$entries[0]
  $report.displayName=$entry.DisplayName
  $report.publisher=$entry.Publisher
  $report.displayVersion=$entry.DisplayVersion
  $report.productCode=$app.appId
  $report.installLocation=$entry.InstallLocation
  if([string]$entry.Publisher -ne $app.publisher){throw "Publisher mismatch: $($entry.Publisher)"}
  if([string]$entry.DisplayVersion -ne $app.version){throw "Version mismatch: $($entry.DisplayVersion)"}
  $installedRoot=([string]$entry.InstallLocation).TrimEnd('\')
  if ([IO.Path]::GetFullPath($installedRoot) -ne [IO.Path]::GetFullPath($dir)) { throw 'Installer did not use the isolated requested destination' }
  if ((Get-Item -LiteralPath $installedRoot).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Unexpected linked install root' }
  $main=Join-Path $installedRoot $exeNames[$Repository]
  if(!(Test-Path -LiteralPath $main -PathType Leaf)){throw "Main program missing: $main"}
  $report.cleanInstall='passed'
  $report.installedFileVersion=[Diagnostics.FileVersionInfo]::GetVersionInfo($main).FileVersion
  # Only uninstall the exact registered Inno package. No cleanup of unrelated apps or user files.
  $uninstaller=([string]$entry.UninstallString).Trim('"')
  if (!(Test-Path -LiteralPath $uninstaller -PathType Leaf) -or
      [IO.Path]::GetDirectoryName([IO.Path]::GetFullPath($uninstaller)) -ne [IO.Path]::GetFullPath($installedRoot) -or
      ((Get-Item -LiteralPath $uninstaller).Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw 'Unexpected uninstall command' }
  if([IO.Path]::GetFileName($uninstaller) -notmatch '^unins[0-9]+\.exe$'){throw 'Not an Inno uninstaller'}
  $report.uninstallSeconds=InvokeSetup $uninstaller "/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /LOG=`"$uninstallLog`"" 'Silent uninstall'
  if(@(FindEntry).Count -ne 0){throw 'Uninstall entry remains'}
  if(Test-Path -LiteralPath $main){throw 'Main executable remains'}
  $report.uninstall='passed'
  Write-Host "PASS $Repository clean install/uninstall; actual publisher $($report.publisher); installer seconds $($report.installSeconds); uninstaller seconds $($report.uninstallSeconds)"
} catch {
  $report.error=$_.Exception.Message
  throw
} finally {
  $report|ConvertTo-Json -Depth 6|Set-Content (Join-Path $OutDir 'result.json') -Encoding utf8
}
