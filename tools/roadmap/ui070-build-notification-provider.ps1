# Serial producer stage. Reuse existing provider tests and frozen ABI contract.
# Old archive remains untouched. Stage new binaries only after tests and byte-reproducibility.
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$out = Join-Path $root 'provider-evidence'
$stage = Join-Path $root 'canonical-ui'
New-Item -ItemType Directory -Force $out | Out-Null
if ((git -C notification-provider rev-parse HEAD).Trim() -ne $env:UI_SOURCE) { throw 'Wrong notification producer source' }
function Check-Native([string]$label) { if ($LASTEXITCODE -ne 0) { throw "$label (exit $LASTEXITCODE)" } }
Push-Location notification-provider
try {
    python tools/export-ui6-tokens.py --check
    Check-Native 'Design export'
    python -m unittest discover -s tools -p test_ui070_contract.py
    Check-Native 'Design contract'
    if ((Get-FileHash design/opsis-ui6.css -Algorithm SHA256).Hash -ne (Get-FileHash (Join-Path $stage 'design/opsis-ui6.css') -Algorithm SHA256).Hash) { throw 'Unexpected CSS source difference' }
    dotnet test tests/Opsis.UI.Tests/Opsis.UI.Tests.csproj -c Release -m:1 --nologo --logger 'trx;LogFileName=ui.trx' --results-directory $out
    Check-Native 'WinForms provider tests'
    [xml]$trx = Get-Content (Join-Path $out 'ui.trx') -Raw
    $counter = $trx.TestRun.ResultSummary.Counters
    if ([int]$counter.total -lt 1 -or [int]$counter.passed -ne [int]$counter.total) { throw 'Incomplete WinForms test evidence' }
    $notificationTests = @($trx.TestRun.Results.UnitTestResult | Where-Object { $_.testName -like '*NotificationTests*' -and $_.outcome -eq 'Passed' })
    if ($notificationTests.Count -lt 8) { throw 'Notification tests missing from WinForms receipt' }
    dotnet build tests/Opsis.UI.Wpf.Smoke/Opsis.UI.Wpf.Smoke.csproj -c Release -m:1 --nologo
    Check-Native 'WPF provider build'
    $env:OPSIS_WPF_VISUAL_DIR = Join-Path $out 'visual'
    dotnet run --no-build --project tests/Opsis.UI.Wpf.Smoke -c Release | Tee-Object (Join-Path $out 'wpf-smoke.txt')
    Check-Native 'WPF provider STA smoke'
    foreach ($marker in 'Shared notification routing: PASS','Scope isolation and repair: PASS','Resource churn: PASS','Toggle alignment and access keys: PASS','Visual audit: 45 render captures and contrast/automation PASS') {
        if (!(Select-String -LiteralPath (Join-Path $out 'wpf-smoke.txt') -Pattern $marker -SimpleMatch -Quiet)) { throw "Missing $marker" }
    }
    if (@(Get-ChildItem (Join-Path $out 'visual/*.png')).Count -ne 45) { throw 'Incomplete WPF visual evidence' }
    $hashes = [ordered]@{}
    foreach ($item in @(
        @{name='Opsis.UI';abi='0.1.0.0';tested='tests/Opsis.UI.Tests/bin/Release/net11.0-windows/Opsis.UI.dll'},
        @{name='Opsis.UI.Wpf';abi='0.6.1.0';tested='tests/Opsis.UI.Wpf.Smoke/bin/Release/net11.0-windows/Opsis.UI.Wpf.dll'}
    )) {
        $name = $item.name
        $file = "$name.dll"
        $project = "src/$name/$name.csproj"
        $dll = "src/$name/bin/Release/net11.0-windows/$file"
        $first = (Get-FileHash $dll -Algorithm SHA256).Hash
        if ((Get-FileHash $item.tested -Algorithm SHA256).Hash -ne $first) { throw "Test output mismatch: $name" }
        Remove-Item "src/$name/bin","src/$name/obj" -Recurse -Force
        dotnet build $project -c Release -m:1 --nologo
        Check-Native "Independent rebuild $name"
        if ((Get-FileHash $dll -Algorithm SHA256).Hash -ne $first) { throw "Nonreproducible $name" }
        $identity = [Reflection.AssemblyName]::GetAssemblyName((Resolve-Path $dll).Path)
        if ($identity.Name -ne $name -or $identity.Version.ToString() -ne $item.abi -or
            [Diagnostics.FileVersionInfo]::GetVersionInfo((Resolve-Path $dll).Path).FileVersion -ne '0.7.0.0') { throw "Unexpected identity: $name" }
        Copy-Item $dll (Join-Path $out $file)
        $hashes[$file] = $first
    }
    Copy-Item LICENSE (Join-Path $out 'LICENSE')
    [ordered]@{source=$env:UI_SOURCE;baseSource=$env:UI_BASE_SOURCE;run=$env:GITHUB_RUN_ID;sdk=(dotnet --version).Trim();version='0.7.0';files=$hashes;status='tested-development-candidate';winformsTests=[int]$counter.passed;notificationTests=$notificationTests.Count;scope='New WinForms and WPF provider tests and reproducible DLLs; unchanged Composition and CSS remain from original immutable distribution; no release'} | ConvertTo-Json -Depth 5 | Set-Content (Join-Path $out 'manifest.json')
    # Only a tested, byte-identical rebuild is admitted to this isolated consumer workspace.
    foreach ($file in $hashes.Keys) {
        Copy-Item (Join-Path $out $file) (Join-Path $stage $file) -Force
        if ((Get-FileHash (Join-Path $stage $file) -Algorithm SHA256).Hash -ne $hashes[$file]) { throw "Stage mismatch $file" }
    }
    Copy-Item (Join-Path $stage 'manifest.json') (Join-Path $out 'original-base-manifest.json')
    Copy-Item (Join-Path $out 'manifest.json') (Join-Path $stage 'notification-manifest.json')
} finally { Pop-Location }
