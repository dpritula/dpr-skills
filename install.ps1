# Links the skills, the subagents and the shared rules into ~/.claude, so Claude Code loads them from this repository.
# Skills are grouped in folders (skills/<group>/<skill>/SKILL.md); Claude Code's skills folder is flat,
# so each skill is linked by its own folder name, which must be unique across groups.
# Directory junctions need no admin rights. Safe to re-run: existing junctions are replaced,
# real folders are left alone with a warning.

$ErrorActionPreference = 'Stop'
$repo = $PSScriptRoot
$claude = Join-Path $HOME '.claude'

$links = @{}
Get-ChildItem (Join-Path $repo 'skills') -Recurse -Filter 'SKILL.md' -File | ForEach-Object {
    $skill = $_.Directory
    $link = Join-Path $claude "skills\$($skill.Name)"
    if ($links.ContainsKey($link)) {
        throw "Two skills named '$($skill.Name)': $($links[$link]) and $($skill.FullName). Skill names must be unique."
    }
    $links[$link] = $skill.FullName
}
$links[(Join-Path $claude 'dpr\shared')] = Join-Path $repo 'shared'
$links[(Join-Path $claude 'agents\dpr')] = Join-Path $repo 'agents'  # Claude Code scans agents/ recursively

foreach ($link in $links.Keys) {
    $target = $links[$link]
    New-Item -ItemType Directory -Force (Split-Path $link) | Out-Null
    if (Test-Path $link) {
        $item = Get-Item $link -Force
        if ($item.LinkType -eq 'Junction' -or $item.LinkType -eq 'SymbolicLink') {
            $item.Delete()
        } else {
            Write-Warning "$link is a real folder, not a link: move it away and re-run."
            continue
        }
    }
    New-Item -ItemType Junction -Path $link -Target $target | Out-Null
    Write-Output "linked $link -> $target"
}

$profilePath = Join-Path $claude 'dpr\profile.md'
if (-not (Test-Path $profilePath)) {
    Write-Output "No profile yet: copy profile.example.md to $profilePath and adjust it (optional)."
}
