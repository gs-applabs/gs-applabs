# Verify normal consumer builds against the exact released, committed WPF payload.
# One runner, no hash overrides or package publication.
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$out = Join-Path $root 'serial-results'
New-Item -ItemType Directory -Force $out | Out-Null
$dll = (Resolve-Path 'canonical-ui/Opsis.UI.Wpf.dll').Path
$hash = (Get-FileHash $dll -Algorithm SHA256).Hash
$manifest = Get-Content 'provider-evidence/manifest.json' -Raw | ConvertFrom-Json
if ($manifest.source -ne $env:UI_SOURCE -or $manifest.acceptanceRun -ne '52057591603' -or
    $manifest.status -ne 'stable-core-library' -or
    $hash -ne $manifest.files.'Opsis.UI.Wpf.dll') { throw 'Wrong exact released WPF DLL' }
if ([Reflection.AssemblyName]::GetAssemblyName($dll).Version.ToString() -ne '0.6.1.0' -or [Diagnostics.FileVersionInfo]::GetVersionInfo($dll).FileVersion -ne '0.7.0.0') { throw 'Wrong WPF product or ABI' }
$apps = @'
[
  {
    "app": "GearWin",
    "repo": "GearWin",
    "ref": "32e44f23a176592220666dc81fe0ff0f84b17e29",
    "project": "wpf/OptimizerWpf/OptimizerWpf.csproj",
    "test": "wpf/OptimizerWpf.Tests/OptimizerWpf.Tests.csproj"
  },
  {
    "app": "Kombos",
    "repo": "Kombos",
    "ref": "32e2114c771716797d79496d6c25fe48bdcb076a",
    "project": "Kombos.csproj",
    "test": "Kombos.Tests/Kombos.Tests.csproj"
  },
  {
    "app": "HELLENIKA",
    "repo": "HELLENIKA",
    "ref": "94493215f108868e737f00b4aba009948296f098",
    "project": "Hellenika.Desktop.Wpf/Hellenika.Desktop.Wpf.csproj",
    "test": "tests/Hellenika.Tests/Hellenika.Tests.csproj"
  },
  {
    "app": "PGK",
    "repo": "Pagkosmia-Logotechnia-App",
    "ref": "ea5d23abfa336de0a0941f37bd19b706a5764678",
    "project": "PGK.Desktop.Wpf/PGK.Desktop.Wpf.csproj",
    "test": ""
  },
  {
    "app": "ENFIA",
    "repo": "EnfiaPro",
    "ref": "82512cf07f01f382d72e159fce3953fa011e44c4",
    "project": "EnfiaPro.csproj",
    "test": "tests/EnfiaPro.Tests/EnfiaPro.Tests.csproj"
  },
  {
    "app": "Chronikologio-WPF",
    "repo": "san-shmera",
    "ref": "089a3239868702aff9a82b1055cd4f39289ee7a3",
    "project": "src/Chronikologio.Wpf/Chronikologio.Wpf.csproj",
    "test": ""
  }
]
'@ | ConvertFrom-Json
if ($env:UI070_SCOPE -eq 'residual') {
    $apps = @($apps | Where-Object { $_.app -eq 'Kombos' })
    if ($apps.Count -ne 1 -or $apps[0].ref -ne $env:KOMBOS_REF) { throw 'Wrong residual candidate' }
} elseif ($env:UI070_SCOPE -eq 'gearwin-media') {
    $apps = @($apps | Where-Object { $_.app -eq 'GearWin' })
    if ($apps.Count -ne 1) { throw 'Wrong GearWin candidate scope' }
} elseif ($env:UI070_SCOPE -eq 'gearwin-media-hellenika') {
    $apps = @($apps | Where-Object { $_.app -in @('GearWin','HELLENIKA') })
    if ($apps.Count -ne 2 -or ($apps | Where-Object app -eq 'HELLENIKA').ref -ne $env:HELLENIKA_REF) { throw 'Wrong three-app scope' }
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
    $record = [ordered]@{app=$label;repo=$app.repo;source=$app.ref;provider=$env:UI_SOURCE;sha256=$hash;status='FAIL';scope='Exact normal build with committed stable pin; no installer or physical acceptance'}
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
            $projectDir = (Get-Item $app.project).Directory.FullName
            $dependency = if ($label -eq 'GearWin') { Join-Path $projectDir 'libs/0.7.0/Opsis.UI.Wpf.dll' } else { Join-Path $projectDir 'libs/Opsis.UI.Wpf.dll' }
            if ((Get-FileHash -LiteralPath $dependency -Algorithm SHA256).Hash -ne $hash) { throw 'Committed WPF dependency differs from stable release' }
            dotnet build $app.project -c Release -m:1 --nologo
            Check-Native 'Consumer build'
            $projectDir = (Get-Item $app.project).Directory.FullName
            $copies = @(Get-ChildItem "$projectDir/bin/Release" -Recurse -Filter Opsis.UI.Wpf.dll)
            if (!$copies.Count) { throw 'Missing deployed stable WPF DLL' }
            foreach ($copy in $copies) { if ((Get-FileHash $copy.FullName -Algorithm SHA256).Hash -ne $hash) { throw 'Deployed DLL differs' } }
            $record['deployedCopies'] = $copies.Count
            if ($app.test) {
                $testArgs = @()
                if ($label -eq 'GearWin') { $testArgs = @('--','xUnit.ParallelizeTestCollections=false','xUnit.DiagnosticMessages=true') }
                dotnet test $app.test -c Release -m:1 --nologo --logger 'trx;LogFileName=consumer.trx' --results-directory $evidence @testArgs
                Check-Native 'Consumer tests'
                [xml]$trx = Get-Content (Join-Path $evidence 'consumer.trx') -Raw
                $c = $trx.TestRun.ResultSummary.Counters
                if ([int]$c.total -lt 1 -or [int]$c.passed -ne [int]$c.total) { throw 'Incomplete test evidence' }
                $record['testsPassed'] = [int]$c.passed
                $testDir = (Get-Item $app.test).Directory.FullName
                $testCopies = @(Get-ChildItem "$testDir/bin/Release" -Recurse -Filter Opsis.UI.Wpf.dll)
                if (!$testCopies.Count) { throw 'Missing stable DLL in test output' }
                foreach ($copy in $testCopies) { if ((Get-FileHash $copy.FullName -Algorithm SHA256).Hash -ne $hash) { throw 'Test output DLL differs' } }
            }
            if ($label -eq 'GearWin' -and $env:UI070_SCOPE -in @('gearwin-media','gearwin-media-hellenika')) {
                $env:GEARWIN_TEST_HOST = '1'
                $env:GEARWIN_UI_SWEEP = Join-Path $evidence 'ui-sweep'
                try {
                    # Separate processes on the same runner: avoid reuse of a WPF Application on a different STA.
                    dotnet test $app.test -c Release -m:1 --nologo --filter 'FullyQualifiedName~UiSweepTests' --logger 'trx;LogFileName=ui-sweep.trx' --results-directory $evidence --blame-hang-timeout 30m --blame-hang-dump-type none -- xUnit.ParallelizeTestCollections=false
                    $sweepExit = $LASTEXITCODE
                    Remove-Item Env:GEARWIN_UI_SWEEP -ErrorAction SilentlyContinue
                    $env:GEARWIN_UI_CLICKTHROUGH = '1'
                    $env:GEARWIN_UI_CLICKTRACE = Join-Path $evidence 'clickthrough-trace.txt'
                    dotnet test $app.test -c Release -m:1 --nologo --filter 'FullyQualifiedName~UIAutomationClickThroughTests' --logger 'trx;LogFileName=clickthrough.trx' --results-directory $evidence --blame-hang-timeout 30m --blame-hang-dump-type none -- xUnit.ParallelizeTestCollections=false
                    $clickExit = $LASTEXITCODE
                    if (Test-Path $env:GEARWIN_UI_CLICKTRACE) { Get-Content $env:GEARWIN_UI_CLICKTRACE -Tail 30 }
                    if ($sweepExit -ne 0 -or $clickExit -ne 0) { throw "GearWin UI gates failed: sweep=$sweepExit clickthrough=$clickExit" }
                    foreach ($testFile in 'ui-sweep.trx','clickthrough.trx') {
                        [xml]$ui = Get-Content (Join-Path $evidence $testFile) -Raw
                        $u = $ui.TestRun.ResultSummary.Counters
                        if ([int]$u.total -lt 1 -or [int]$u.passed -ne [int]$u.total) { throw "Incomplete GearWin evidence: $testFile" }
                        $record[$testFile] = [int]$u.passed
                    }
                } finally {
                    Remove-Item Env:GEARWIN_UI_SWEEP,Env:GEARWIN_UI_CLICKTHROUGH,Env:GEARWIN_UI_CLICKTRACE,Env:GEARWIN_TEST_HOST -ErrorAction SilentlyContinue
                }
                $record['scope'] = 'Exact normal build, full desktop tests, UI sweep and clickthrough on Windows 2025; no installer or physical acceptance'
            }
            if ($label -eq 'HELLENIKA' -and $env:UI070_SCOPE -eq 'gearwin-media-hellenika') {
                python tests/check_print_contract.py
                Check-Native 'HELLENIKA static print contract'
                python tests/check_visual_contract.py
                Check-Native 'HELLENIKA static visual contract'
                $exe=Get-ChildItem "$projectDir/bin/Release" -Recurse -Filter Hellenika.Desktop.Wpf.exe | Where-Object { $_.DirectoryName -notmatch '[\\/]ref[\\/]' } | Select-Object -First 1
                if (!$exe) { throw 'HELLENIKA executable missing' }
                $p=Start-Process $exe.FullName -ArgumentList '--smoke-book-layout' -PassThru
                $null=$p.Handle
                if (!$p.WaitForExit(300000)) { Stop-Process -Id $p.Id -Force; throw 'HELLENIKA book-layout timeout' }
                if ($p.ExitCode -ne 0) { throw "HELLENIKA book-layout failed: $($p.ExitCode)" }
                $record['bookLayoutSmoke']='PASS'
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
