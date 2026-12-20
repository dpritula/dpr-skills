# Fresh-copy check for /dpr-bootstrap: copies the files git would commit (tracked + untracked, not ignored)
# into an empty temp folder and runs the project's one check command there, so a result never depends on
# local leftovers (node_modules, .venv, caches, uncommitted-but-ignored files). Needs no commit.
# Usage: powershell -File verify-copy.ps1 -Command "<one check command>" [-Setup "<install/restore command>"] [-Keep]
# Prints the temp path, the exit code of each step and the tail of the output. Exit code = the check's exit code.
param(
    [Parameter(Mandatory)][string]$Command,
    [string]$Setup = '',
    [string]$Path = (Get-Location).Path,
    [int]$Tail = 40,
    [switch]$Keep
)
Set-Location $Path
$tmp = Join-Path ([IO.Path]::GetTempPath()) ("dpr-verify-" + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory $tmp | Out-Null
git ls-files -co --exclude-standard -z | ForEach-Object { $_ -split "`0" } | Where-Object { $_ } | ForEach-Object {
    if (Test-Path -LiteralPath $_ -PathType Leaf) {
        $dest = Join-Path $tmp $_
        New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
        Copy-Item -LiteralPath $_ -Destination $dest
    }
}
Write-Output "copy: $tmp ($((Get-ChildItem $tmp -Recurse -File | Measure-Object).Count) files)"
Push-Location $tmp
$code = 0
foreach ($step in @($Setup, $Command) | Where-Object { $_ }) {
    Write-Output "`n>> $step"
    $out = & powershell -NoProfile -Command $step 2>&1
    $code = $LASTEXITCODE
    $out | Select-Object -Last $Tail | ForEach-Object { Write-Output "$_" }
    Write-Output "exit: $code"
    if ($code -ne 0) { break }
}
Pop-Location
if (-not $Keep) { Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue }
exit $code
