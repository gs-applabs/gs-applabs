param([Parameter(Mandatory)][string]$Repository, [string]$OutDir = "$env:RUNNER_TEMP/gs-installer-smoke")
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_OS -ne 'Windows') { throw 'Only run on isolated GitHub Windows VM' }
$specs=@(Get-Content distribution/release-specs.json -Raw | ConvertFrom-Json)
$app=@($specs|Where-Object repo -eq $Repository)
if ($app.Count -ne 1) { throw 'Unknown app' }
$app=$app[0]
if(!$app.url.StartsWith("https://github.com/gs-applabs/$Repository/releases/download/v$($app.version)/")) { throw 'Invalid installer URL' }
$exeNames=@{Opsis='Opsis.exe';GearWin='GearWin.exe';OpsisMediaSuite='Opsis Media Suite.exe';OpsisNewsCrawler='OpsisNewsCrawler.exe';Kombos='Kombos.exe';'san-shmera'='Chronikologio.exe'}
New-Item -ItemType Directory -Force $OutDir | Out-Null
$setup=Join-Path $env:RUNNER_TEMP $app.asset
$sum="$setup.sha256"
Invoke-WebRequest -Uri $app.url -OutFile $setup
Invoke-WebRequest -Uri ($app.url+'.sha256') -OutFile $sum
$hash=(Get-FileHash $setup -Algorithm SHA256).Hash
$sidecar=[regex]::Match((Get-Content $sum -Raw),'(?i)\b[0-9a-f]{64}\b').Value.ToUpperInvariant()
if ($hash -ne $app.sha256 -or $hash -ne $sidecar) { throw 'Hash mismatch' }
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
  if(!$installedRoot.StartsWith($env:ProgramFiles,[StringComparison]::OrdinalIgnoreCase)){throw 'Unexpected install root'}
  $main=Join-Path $installedRoot $exeNames[$Repository]
  if(!(Test-Path -LiteralPath $main -PathType Leaf)){throw "Main program missing: $main"}
  $report.cleanInstall='passed'
  $report.installedFileVersion=[Diagnostics.FileVersionInfo]::GetVersionInfo($main).FileVersion
  # Only uninstall the exact registered Inno package. No cleanup of unrelated apps or user files.
  $uninstaller=([string]$entry.UninstallString).Trim('"')
  if(!$uninstaller.StartsWith($installedRoot+'\',[StringComparison]::OrdinalIgnoreCase) -or !(Test-Path -LiteralPath $uninstaller -PathType Leaf)){throw 'Unexpected uninstall command'}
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
