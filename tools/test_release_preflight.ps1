$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'release-preflight.ps1')
$specs = @(Read-GsPublicReleaseSpecs)
if ($specs.Count -ne 6) { throw 'Expected six public release specs' }
function Expect-Rejection([scriptblock]$action, [string]$label) {
    $rejected = $false
    try { & $action | Out-Null } catch { $rejected = $true }
    if (!$rejected) { throw "Preflight unexpectedly accepted $label" }
    Write-Host "PASS reject $label"
}
function Clone-Spec { return ($specs[0] | ConvertTo-Json -Depth 10 | ConvertFrom-Json) }
$bad = Clone-Spec; $bad.repo = 'PrivateRepo'; Expect-Rejection { Assert-GsReleaseSpec $bad } 'unlisted repository'
$bad = Clone-Spec; $bad.asset = '../setup.exe'; Expect-Rejection { Assert-GsReleaseSpec $bad } 'path traversal'
$bad = Clone-Spec; $bad.url += '?other=1'; Expect-Rejection { Assert-GsReleaseSpec $bad } 'non-exact URL'
$bad = Clone-Spec; $bad.status = 'published'; Expect-Rejection { Assert-GsReleaseSpec $bad } 'promotion'
$bad = Clone-Spec; $bad.provenance.sourceCommit = 'main'; Expect-Rejection { Assert-GsReleaseSpec $bad } 'mutable source'
$bad = Clone-Spec; $bad.provenance.checksumAssetId = $bad.provenance.assetId; Expect-Rejection { Assert-GsReleaseSpec $bad } 'duplicate asset IDs'
$bad = Clone-Spec; $bad.provenance.assetBytes = 2147483648; Expect-Rejection { Assert-GsReleaseSpec $bad } 'oversize payload'
$temp = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $temp | Out-Null
try {
    $app = Clone-Spec
    $exe = Join-Path $temp $app.asset
    $sum = "$exe.sha256"
    [IO.File]::WriteAllBytes($exe, [byte[]](1,2,3,4))
    $app.sha256 = (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash
    $app.provenance.assetBytes = (Get-Item -LiteralPath $exe).Length
    [IO.File]::WriteAllText($sum, "$($app.sha256)  $($app.asset)")
    $app.provenance.checksumAssetBytes = (Get-Item -LiteralPath $sum).Length
    $app.provenance.checksumAssetSha256 = (Get-FileHash -LiteralPath $sum -Algorithm SHA256).Hash
    if ((Confirm-GsReleaseBytes $app $exe $sum) -ne $app.sha256) { throw 'Valid fixture rejected' }
    [IO.File]::WriteAllBytes($exe, [byte[]](4,3,2,1))
    Expect-Rejection { Confirm-GsReleaseBytes $app $exe $sum } 'tampered same-length binary'
    [IO.File]::WriteAllBytes($exe, [byte[]](1,2,3,4))
    [IO.File]::WriteAllText($sum, "$($app.sha256)  wrong.exe")
    $app.provenance.checksumAssetBytes = (Get-Item -LiteralPath $sum).Length
    $app.provenance.checksumAssetSha256 = (Get-FileHash -LiteralPath $sum -Algorithm SHA256).Hash
    Expect-Rejection { Confirm-GsReleaseBytes $app $exe $sum } 'wrong sidecar filename'
    [IO.File]::WriteAllText($sum, "$($app.sha256)`n$($app.sha256)")
    $app.provenance.checksumAssetBytes = (Get-Item -LiteralPath $sum).Length
    $app.provenance.checksumAssetSha256 = (Get-FileHash -LiteralPath $sum -Algorithm SHA256).Hash
    Expect-Rejection { Confirm-GsReleaseBytes $app $exe $sum } 'ambiguous sidecar'
} finally { Remove-Item -LiteralPath $temp -Recurse -Force }
Write-Host 'PASS shared release preflight fixture tests (no execution or network)'
