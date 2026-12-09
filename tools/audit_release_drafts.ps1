param([string]$OutDir = "$env:RUNNER_TEMP/gs-release-audit")
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force $OutDir | Out-Null
# Windows PowerShell 5.1 emits a JSON top-level array as one pipeline object.
# Assign directly rather than wrapping that object in a second array.
$specs = Get-Content distribution/release-specs.json -Raw -Encoding UTF8 | ConvertFrom-Json
if ($specs.Count -ne 6) { throw 'Unexpected public catalogue size' }
$allowed = @('Opsis','GearWin','OpsisMediaSuite','OpsisNewsCrawler','Kombos','san-shmera')
$results = @()
foreach ($app in $specs) {
  if ($app.repo -notin $allowed -or !$app.url.StartsWith("https://github.com/gs-applabs/$($app.repo)/releases/download/v$($app.version)/")) { throw 'Invalid public asset source' }
  $p = $app.provenance
  if ($null -eq $p -or $p.tag -ne "v$($app.version)" -or $p.sourceCommit -notmatch '^[a-f0-9]{40}$' -or
      $app.sha256 -notmatch '^[A-F0-9]{64}$' -or $p.checksumAssetSha256 -notmatch '^[A-F0-9]{64}$' -or
      $p.assetBytes -le 0 -or $p.checksumAssetBytes -le 0 -or $p.checksumAssetBytes -gt 4096) { throw 'Missing or invalid exact release provenance' }
  $api = "https://api.github.com/repos/gs-applabs/$($app.repo)"
  $headers = @{ Accept='application/vnd.github+json'; 'User-Agent'='GSAppLabs-release-audit' }
  if ($env:GH_TOKEN) { $headers.Authorization = "Bearer $env:GH_TOKEN" }
  $repoMeta = Invoke-RestMethod -Uri $api -Headers $headers -UseBasicParsing
  if ($repoMeta.private -or $repoMeta.archived) { throw 'Public active allowlist only' }
  $release = Invoke-RestMethod -Uri "$api/releases/tags/$($p.tag)" -Headers $headers -UseBasicParsing
  $commit = Invoke-RestMethod -Uri "$api/commits/$($p.tag)" -Headers $headers -UseBasicParsing
  if ($release.draft -or $release.prerelease -or $release.id -ne $p.releaseId -or $commit.sha -ne $p.sourceCommit) { throw 'Release/tag provenance changed' }
  $assets = @($release.assets | Where-Object { $_.name -ceq $app.asset })
  $checksums = @($release.assets | Where-Object { $_.name -ceq ($app.asset + '.sha256') })
  if ($assets.Count -ne 1 -or $checksums.Count -ne 1) { throw 'Missing or duplicate exact asset' }
  $a = $assets[0]; $c = $checksums[0]
  if ($a.id -ne $p.assetId -or $a.size -ne $p.assetBytes -or $a.digest -ne ('sha256:' + $app.sha256) -or
      $a.browser_download_url -cne $app.url -or $c.id -ne $p.checksumAssetId -or
      $c.size -ne $p.checksumAssetBytes -or $c.digest -ne ('sha256:' + $p.checksumAssetSha256) -or
      $c.browser_download_url -cne ($app.url + '.sha256')) { throw 'Release asset provenance changed' }
  $temp = Join-Path $OutDir $app.repo
  New-Item -ItemType Directory -Force $temp | Out-Null
  $exe = Join-Path $temp $app.asset
  $sum = "$exe.sha256"
  try {
    Invoke-WebRequest -Uri $app.url -OutFile $exe
    Invoke-WebRequest -Uri ($app.url + '.sha256') -OutFile $sum
    $expected = $app.sha256.ToUpperInvariant()
    if ((Get-Item -LiteralPath $exe).Length -ne $p.assetBytes -or (Get-Item -LiteralPath $sum).Length -ne $p.checksumAssetBytes -or
        (Get-FileHash -LiteralPath $sum -Algorithm SHA256).Hash -ne $p.checksumAssetSha256) { throw 'Downloaded asset size or checksum file digest mismatch' }
    $line = (Get-Content -LiteralPath $sum -Raw).Trim()
    $match = [regex]::Match($line, '^(?<hash>[0-9a-fA-F]{64})(?:[ \t]+\*?(?<name>[^\r\n]+))?$')
    if (!$match.Success -or ($match.Groups['name'].Success -and $match.Groups['name'].Value -cne $app.asset)) { throw 'Invalid or ambiguous SHA256 sidecar' }
    $sidecar = $match.Groups['hash'].Value.ToUpperInvariant()
    $actual = (Get-FileHash $exe -Algorithm SHA256).Hash
    if ($expected -ne $actual -or $sidecar -ne $actual) { throw "SHA-256 mismatch: $($app.repo)" }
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
