# Reuses the provider's existing explicit candidate-admission and real consumer tests.
# One runner, no production pin changes, no release, no parallel consumer jobs.
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$out = Join-Path $root 'serial-results'
New-Item -ItemType Directory -Force $out | Out-Null
$dll = (Resolve-Path 'canonical-ui/Opsis.UI.Wpf.dll').Path
$hash = (Get-FileHash $dll -Algorithm SHA256).Hash
$manifest = Get-Content 'provider-evidence/manifest.json' -Raw | ConvertFrom-Json
if ($manifest.source -ne $env:UI_SOURCE -or [string]$manifest.run -ne $env:GITHUB_RUN_ID -or
    $manifest.status -ne 'tested-development-candidate' -or
    $hash -ne $manifest.files.'Opsis.UI.Wpf.dll') { throw 'Wrong exact tested WPF DLL' }
if ([Reflection.AssemblyName]::GetAssemblyName($dll).Version.ToString() -ne '0.6.1.0' -or [Diagnostics.FileVersionInfo]::GetVersionInfo($dll).FileVersion -ne '0.7.0.0') { throw 'Wrong WPF product or ABI' }
$apps = @'
[
  {
    "app": "GearWin",
    "repo": "GearWin",
    "ref": "dcc96a4c6b082c15ab6b1012c7e8203beb7ad2f0",
    "project": "wpf/OptimizerWpf/OptimizerWpf.csproj",
    "test": "wpf/OptimizerWpf.Tests/OptimizerWpf.Tests.csproj"
  },
  {
    "app": "Kombos",
    "repo": "Kombos",
    "ref": "fb74fb7b31f8360286e3f311b454d015e1e198c8",
    "project": "Kombos.csproj",
    "test": "Kombos.Tests/Kombos.Tests.csproj"
  },
  {
    "app": "HELLENIKA",
    "repo": "HELLENIKA",
    "ref": "41ad752abbc098401b0d852a58485d80f11d93f7",
    "project": "Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj",
    "test": "tests/Hellenika.Tests/Hellenika.Tests.csproj"
  },
  {
    "app": "PGK",
    "repo": "Pagkosmia-Logotechnia-App",
    "ref": "77c41bdddd063336614c5f89eba3442ca985c346",
    "project": "PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj",
    "test": ""
  },
  {
    "app": "ENFIA",
    "repo": "EnfiaPro",
    "ref": "11d99faecb1e6a34ad2d1679f9b47763750e780a",
    "project": "EnfiaPro.csproj",
    "test": "tests/EnfiaPro.Tests/EnfiaPro.Tests.csproj"
  },
  {
    "app": "Chronikologio-WPF",
    "repo": "san-shmera",
    "ref": "0477c9efc3f50e73966f715d2289bfb5cbbac97e",
    "project": "src/Chronikologio.Wpf/Chronikologio.Wpf.csproj",
    "test": ""
  }
]
'@ | ConvertFrom-Json
if ($env:UI070_SCOPE -eq 'residual') {
    $apps = @($apps | Where-Object { $_.app -eq 'Kombos' })
    if ($apps.Count -ne 1 -or $apps[0].ref -ne $env:KOMBOS_REF) { throw 'Wrong residual candidate' }
} elseif ($env:UI070_SCOPE -ne 'full') { throw 'Unknown acceptance scope' }
$failed = @()
function Check-Native([string]$message) {
    if ($LASTEXITCODE -ne 0) { throw "$message (exit $LASTEXITCODE)" }
}
foreach ($app in $apps) {
    $label = $app.app
    $work = Join-Path $env:RUNNER_TEMP "ui070-$label"
    $evidence = Join-Path $out $label
    New-Item -ItemType Directory -Force $evidence | Out-Null
    $record = [ordered]@{app=$label;repo=$app.repo;source=$app.ref;provider=$env:UI_SOURCE;sha256=$hash;status='FAIL';scope='Exact candidate build and existing consumer tests; no production pin, installer or physical acceptance'}
    try {
        if (Test-Path $work) { throw 'Unexpected previous checkout' }
        git init $work
        Check-Native 'Init'
        git -C $work fetch --no-tags --depth=1 "https://github.com/gs-applabs/$($app.repo).git" $app.ref
        Check-Native 'Fetch exact source'
        git -C $work checkout --detach FETCH_HEAD
        Check-Native 'Checkout'
        if ((git -C $work rev-parse HEAD).Trim() -ne $app.ref) { throw 'Wrong consumer source' }
        Push-Location $work
        try {
            if ($label -eq 'PGK') {
                python -m pip install -r tools/requirements-build.txt
                Check-Native 'PGK fixture dependencies'
                python tests/make_ci_fixture.py
                Check-Native 'PGK fixture'
            }
            if ($label -eq 'HELLENIKA') {
                python tests/make_ci_fixture.py
                Check-Native 'HELLENIKA fixture'
                if (!(Test-Path Hellenika.Desktop.Wpf/Data/hellenika-content.zip)) { throw 'Missing generated corpus' }
            }
            $args = @("-p:OpsisWpfDll=$dll",'-p:OpsisWpfCertification=true',"-p:OpsisWpfExpectedSha256=$hash")
            if ($label -eq 'PGK') { $args += '-p:OpsisWpfCandidateProductVersion=0.7.0.0' }
            dotnet build $app.project -c Release -m:1 --nologo @args
            Check-Native 'Consumer build'
            $projectDir = (Get-Item $app.project).Directory.FullName
            $copies = @(Get-ChildItem "$projectDir/bin/Release" -Recurse -Filter Opsis.UI.Wpf.dll)
            if (!$copies.Count) { throw 'Missing deployed WPF candidate' }
            foreach ($copy in $copies) { if ((Get-FileHash $copy.FullName -Algorithm SHA256).Hash -ne $hash) { throw 'Deployed DLL differs' } }
            $record['deployedCopies'] = $copies.Count
            if ($app.test) {
                $testArgs = @()
                if ($label -eq 'GearWin') { $testArgs = @('--','xUnit.ParallelizeTestCollections=false','xUnit.DiagnosticMessages=true') }
                dotnet test $app.test -c Release -m:1 --nologo @args --logger 'trx;LogFileName=consumer.trx' --results-directory $evidence @testArgs
                Check-Native 'Consumer tests'
                [xml]$trx = Get-Content (Join-Path $evidence 'consumer.trx') -Raw
                $c = $trx.TestRun.ResultSummary.Counters
                if ([int]$c.total -lt 1 -or [int]$c.passed -ne [int]$c.total) { throw 'Incomplete test evidence' }
                $record['testsPassed'] = [int]$c.passed
                $testDir = (Get-Item $app.test).Directory.FullName
                $testCopies = @(Get-ChildItem "$testDir/bin/Release" -Recurse -Filter Opsis.UI.Wpf.dll)
                if (!$testCopies.Count) { throw 'Missing candidate in test output' }
                foreach ($copy in $testCopies) { if ((Get-FileHash $copy.FullName -Algorithm SHA256).Hash -ne $hash) { throw 'Test output DLL differs' } }
            }
            if ($label -eq 'PGK') {
                $exe = Get-ChildItem "$projectDir/bin/Release" -Recurse -Filter PGK.Desktop.Wpf.exe | Where-Object { $_.DirectoryName -notmatch '[\\/]ref[\\/]' } | Select-Object -First 1
                if (!$exe) { throw 'PGK executable missing' }
                foreach ($gate in '--verify-corpus','--smoke-ui','--smoke-reader','--smoke-toc','--smoke-book-layout') {
                    $p = Start-Process $exe.FullName -ArgumentList $gate -PassThru
                    $null = $p.Handle
                    if (!$p.WaitForExit(300000)) { Stop-Process -Id $p.Id -Force; throw "PGK timeout: $gate" }
                    if ($p.ExitCode -ne 0) { throw "PGK gate failed: $gate" }
                    "$gate PASS" | Add-Content (Join-Path $evidence 'smoke.txt')
                }
            }
            if ($label -eq 'Chronikologio-WPF') {
                dotnet run --no-build --project $app.project -c Release -- --smoke (Resolve-Path data).Path
                Check-Native 'Chronikologio real-library smoke'
            }
            $record['status'] = 'PASS'
        } finally { Pop-Location }
    } catch {
        $record['error'] = $_.Exception.Message
        $failed += $label
        Write-Host "Consumer FAIL: $label : $_"
    } finally {
        $record | ConvertTo-Json -Depth 4 | Set-Content (Join-Path $evidence 'receipt.json')
        if (Test-Path $work) {
            try { Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction Stop }
            catch { Write-Warning "Checkout cleanup failed for $label" }
        }
    }
}
if ($failed.Count) { throw "Consumer gates failed: $($failed -join ', ')" }
