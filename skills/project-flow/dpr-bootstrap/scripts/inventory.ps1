# Read-only inventory of a project folder for /dpr-bootstrap. Prints a compact report; changes nothing.
# Usage: powershell -File inventory.ps1 [-Path <project folder>] [-Tools node,npm,dotnet,python,docker,gh,openspec,...]
param(
    [string]$Path = (Get-Location).Path,
    [string[]]$Tools = @('git', 'gh', 'node', 'npm', 'pnpm', 'python', 'uv', 'dotnet', 'go', 'cargo', 'java', 'docker', 'openspec')
)
$ErrorActionPreference = 'SilentlyContinue'
Set-Location $Path

Write-Output "## Folder"
Write-Output "path: $((Get-Location).Path)"
$entries = Get-ChildItem -Force | Where-Object { $_.Name -notin @('.git') }
Write-Output "top-level entries: $($entries.Count)"
Write-Output (($entries | Select-Object -First 40 | ForEach-Object { if ($_.PSIsContainer) { "$($_.Name)/" } else { $_.Name } }) -join ', ')

Write-Output "`n## Git"
if (Test-Path .git) {
    Write-Output "repository: yes"
    Write-Output "branch: $(git branch --show-current)"
    Write-Output "commits: $(git rev-list --count HEAD 2>$null)"
    Write-Output "remotes: $((git remote -v) -join '; ')"
    Write-Output "uncommitted paths: $((git status --porcelain | Measure-Object).Count)"
} else { Write-Output "repository: no" }

Write-Output "`n## Key files (present = yes)"
$keys = 'CLAUDE.md','README.md','LICENSE','.gitignore','.gitattributes','.editorconfig','.ignore','.env.example',
        'docs/discovery.md','docs/idea.md','docs/roadmap.md','docs/adr','openspec','openspec/config.yaml','.claude/settings.json',
        '.github/workflows','.github/pull_request_template.md','docker-compose.yml','compose.yaml','Makefile','justfile',
        'package.json','pyproject.toml','global.json','go.mod','Cargo.toml','pom.xml','.pre-commit-config.yaml','.husky'
foreach ($k in $keys) { if (Test-Path $k) { Write-Output "yes  $k" } }
Write-Output "(absent: everything not listed above)"
$sln = Get-ChildItem -Recurse -Depth 2 -Include *.sln,*.csproj,*.slnx -File | Select-Object -First 5 -ExpandProperty Name
if ($sln) { Write-Output "dotnet projects: $($sln -join ', ')" }

Write-Output "`n## Tools (first line of --version)"
foreach ($t in $Tools) {
    $cmd = Get-Command $t -ErrorAction SilentlyContinue
    if ($cmd) {
        $v = (& $t --version 2>$null | Select-Object -First 1)
        Write-Output ("{0,-9} {1}" -f $t, $v)
    } else { Write-Output ("{0,-9} MISSING" -f $t) }
}
if (Get-Command docker -ErrorAction SilentlyContinue) {
    docker info --format '{{.ServerVersion}}' 2>$null | ForEach-Object { Write-Output "docker daemon: running ($_)" }
    if ($LASTEXITCODE -ne 0) { Write-Output "docker daemon: NOT running" }
}
if (Get-Command gh -ErrorAction SilentlyContinue) {
    gh auth status 2>&1 | Select-Object -First 2 | ForEach-Object { Write-Output "gh: $_" }
}
