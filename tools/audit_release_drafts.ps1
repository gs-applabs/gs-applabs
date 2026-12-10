param([string]$OutDir = "$env:RUNNER_TEMP/gs-release-audit")
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force $OutDir | Out-Null
. (Join-Path $PSScriptRoot 'release-preflight.ps1')
$specs = @(Read-GsPublicReleaseSpecs)
$results = @()
foreach ($app in $specs) {
  $p = $app.provenance
  $commit = Confirm-GsReleaseProvenance $app
  $temp = Join-Path $OutDir $app.repo
  New-Item -ItemType Directory -Force $temp | Out-Null
  $exe = Join-Path $temp $app.asset
  $sum = "$exe.sha256"
  try {
    Invoke-WebRequest -Uri $app.url -OutFile $exe -UseBasicParsing -TimeoutSec 600
    Invoke-WebRequest -Uri ($app.url + '.sha256') -OutFile $sum -UseBasicParsing -TimeoutSec 60
    $actual = Confirm-GsReleaseBytes $app $exe $sum
    $version = [Diagnostics.FileVersionInfo]::GetVersionInfo($exe)
    $signature = Get-AuthenticodeSignature -FilePath $exe
    $schema = 'not-run: winget CLI unavailable'
    $manifest = "distribution/winget-drafts/$($app.packageId)/$($app.version)/$($app.packageId).yaml"
    if (Get-Command winget -ErrorAction SilentlyContinue) {
      $output = & winget validate --manifest $manifest 2>&1 | Out-String
      $status = $LASTEXITCODE
      $output | Set-Content (Join-Path $OutDir "$($app.repo)-winget-validation.txt") -Encoding utf8
      $schema = if ($status -eq 0) { 'passed' } else { "failed: $status" }
    }
    $results += [ordered]@{
      repo=$app.repo; release=$app.version; asset=$app.asset; sha256=$actual
      releaseId=$p.releaseId; tagCommit=$p.sourceCommit; assetId=$p.assetId; checksumAssetId=$p.checksumAssetId; tagCommitSignatureVerified=$commit.commit.verification.verified
      integrity='matched binary, release API digest and published SHA-256 sidecar'
      fileCompanyName=$version.CompanyName; fileProductName=$version.ProductName; fileVersion=$version.FileVersion
      signatureStatus=$signature.Status.ToString(); signer=if($signature.SignerCertificate){$signature.SignerCertificate.Subject}else{$null}
      manifestValidation=$schema; silentInstall='not-run'; silentUninstall='not-run'; submission='not-submitted'
    }
    Write-Host "Verified $($app.repo) $actual"
  } finally { Remove-Item $temp -Recurse -Force -ErrorAction SilentlyContinue }
}
$results | ConvertTo-Json -Depth 6 | Set-Content (Join-Path $OutDir 'release-audit.json') -Encoding utf8
$lines=@('# Installer integrity and WinGet draft audit','',"Source commit: $env:GITHUB_SHA",'','Windows CI verified downloaded bytes; this is not malware certification or installer acceptance. Signing and installation were not performed.','','| App | Release | Integrity | Signature status | WinGet validation |','|---|---|---|---|---|')
foreach($r in $results){$lines+="| $($r.repo) | $($r.release) | SHA-256 matched | $($r.signatureStatus) | $($r.manifestValidation) |"}
$lines | Set-Content (Join-Path $OutDir 'README.md') -Encoding utf8
if(@($results|Where-Object {$_.manifestValidation -like 'failed*'}).Count -gt 0){throw 'One or more WinGet draft validations failed; inspect report.'}
