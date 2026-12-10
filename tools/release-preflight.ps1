# Shared distribution preflight. This is not a runtime updater.
function Read-GsPublicReleaseSpecs {
    $specs = Get-Content -LiteralPath (Join-Path $PSScriptRoot '../distribution/release-specs.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    $allowed = @('Opsis','GearWin','OpsisMediaSuite','OpsisNewsCrawler','Kombos','san-shmera')
    if ($specs.Count -ne $allowed.Count) { throw 'Unexpected public catalogue size' }
    foreach ($repo in $allowed) {
        if (@($specs | Where-Object { $_.repo -ceq $repo }).Count -ne 1) { throw "Missing or duplicate public repository: $repo" }
    }
    foreach ($app in $specs) { Assert-GsReleaseSpec $app }
    return $specs
}

function Assert-GsReleaseSpec($app) {
    $allowed = @('Opsis','GearWin','OpsisMediaSuite','OpsisNewsCrawler','Kombos','san-shmera')
    if ($app.repo -cnotin $allowed -or $app.version -notmatch '^[0-9]+(?:\.[0-9]+){1,3}$' -or
        $app.asset -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]*\.exe$' -or
        $app.packageId -notmatch '^GSAppLabs\.[A-Za-z0-9]+$' -or
        $app.appId -notmatch '^\{[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}\}_is1$') { throw 'Invalid installer identity' }
    $exact = "https://github.com/gs-applabs/$($app.repo)/releases/download/v$($app.version)/$($app.asset)"
    if ($app.url -cne $exact -or $app.status -cne 'draft') { throw 'Unexpected installer source or promotion state' }
    $p = $app.provenance
    if ($null -eq $p -or $p.tag -cne "v$($app.version)" -or $p.sourceCommit -notmatch '^[a-f0-9]{40}$' -or
        $app.sha256 -notmatch '^[A-F0-9]{64}$' -or $p.checksumAssetSha256 -notmatch '^[A-F0-9]{64}$' -or
        $p.releaseId -le 0 -or $p.assetId -le 0 -or $p.checksumAssetId -le 0 -or $p.assetId -eq $p.checksumAssetId -or
        $p.assetBytes -le 0 -or $p.assetBytes -gt 1073741824 -or
        $p.checksumAssetBytes -le 0 -or $p.checksumAssetBytes -gt 4096) { throw 'Missing or invalid exact release provenance' }
}

function Confirm-GsReleaseProvenance($app) {
    Assert-GsReleaseSpec $app
    $p = $app.provenance
  $api = "https://api.github.com/repos/gs-applabs/$($app.repo)"
  $headers = @{ Accept='application/vnd.github+json'; 'User-Agent'='GSAppLabs-release-audit' }
  if ($env:GH_TOKEN) { $headers.Authorization = "Bearer $env:GH_TOKEN" }
  $repoMeta = Invoke-RestMethod -Uri $api -Headers $headers -UseBasicParsing -TimeoutSec 60
  if ($repoMeta.private -or $repoMeta.archived) { throw 'Public active allowlist only' }
  $release = Invoke-RestMethod -Uri "$api/releases/tags/$($p.tag)" -Headers $headers -UseBasicParsing -TimeoutSec 60
  $commit = Invoke-RestMethod -Uri "$api/commits/$($p.tag)" -Headers $headers -UseBasicParsing -TimeoutSec 60
  if ($release.draft -or $release.prerelease -or $release.id -ne $p.releaseId -or $commit.sha -ne $p.sourceCommit) { throw 'Release/tag provenance changed' }
  $assets = @($release.assets | Where-Object { $_.name -ceq $app.asset })
  $checksums = @($release.assets | Where-Object { $_.name -ceq ($app.asset + '.sha256') })
  if ($assets.Count -ne 1 -or $checksums.Count -ne 1) { throw 'Missing or duplicate exact asset' }
  $a = $assets[0]; $c = $checksums[0]
  if ($a.id -ne $p.assetId -or $a.size -ne $p.assetBytes -or $a.digest -ne ('sha256:' + $app.sha256) -or
      $a.browser_download_url -cne $app.url -or $c.id -ne $p.checksumAssetId -or
      $c.size -ne $p.checksumAssetBytes -or $c.digest -ne ('sha256:' + $p.checksumAssetSha256) -or
      $c.browser_download_url -cne ($app.url + '.sha256')) { throw 'Release asset provenance changed' }
    return $commit
}

function Confirm-GsReleaseBytes($app, [string]$exe, [string]$sum) {
    Assert-GsReleaseSpec $app
    $p = $app.provenance
    $expected = $app.sha256.ToUpperInvariant()
    if ((Get-Item -LiteralPath $exe).Length -ne $p.assetBytes -or (Get-Item -LiteralPath $sum).Length -ne $p.checksumAssetBytes -or
        (Get-FileHash -LiteralPath $sum -Algorithm SHA256).Hash -ne $p.checksumAssetSha256) { throw 'Downloaded asset size or checksum file digest mismatch' }
    $line = (Get-Content -LiteralPath $sum -Raw).Trim()
    $match = [regex]::Match($line, '^(?<hash>[0-9a-fA-F]{64})(?:[ \t]+\*?(?<name>[^\r\n]+))?$')
    if (!$match.Success -or ($match.Groups['name'].Success -and $match.Groups['name'].Value -cne $app.asset)) { throw 'Invalid or ambiguous SHA256 sidecar' }
    $sidecar = $match.Groups['hash'].Value.ToUpperInvariant()
    $actual = (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
    if ($expected -ne $actual -or $sidecar -ne $actual) { throw "SHA-256 mismatch: $($app.repo)" }
    return $actual
}
