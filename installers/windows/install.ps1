param(
    [string]$SourcePath = (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)),
    [string]$Destination = (Join-Path (Get-Location) ".vexnova-skills"),
    [string[]]$AgentTargets = @(),
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$source = (Resolve-Path -LiteralPath $SourcePath).Path
$skillFiles = Get-ChildItem -LiteralPath $source -Filter "SKILL.md" -File -Recurse |
    Where-Object { $_.FullName -notmatch '[\\/](\.git|\.venv|node_modules)[\\/]' }

if (-not $skillFiles) {
    throw "No SKILL.md files found under '$source'. Run this script from the cloned archive or pass -SourcePath."
}

$targets = @()
if ($AgentTargets.Count -eq 0) {
    $targets += [pscustomobject]@{ Name = "Local archive"; Path = $Destination }
} else {
    $map = @{
        claude = ".claude/skills"
        cursor = ".cursor/skills"
        codex  = ".agents/skills"
        gemini = ".gemini/skills"
    }
    foreach ($name in $AgentTargets) {
        if ($name -eq "all") {
            foreach ($key in @("claude","cursor","codex","gemini")) {
                $targets += [pscustomobject]@{ Name = $key; Path = (Join-Path (Get-Location) $map[$key]) }
            }
        } elseif ($map.ContainsKey($name.ToLowerInvariant())) {
            $key = $name.ToLowerInvariant()
            $targets += [pscustomobject]@{ Name = $key; Path = (Join-Path (Get-Location) $map[$key]) }
        } else {
            throw "Unsupported AgentTargets value '$name'. Supported: claude, cursor, codex, gemini, all."
        }
    }
}

foreach ($target in $targets) {
    $root = [System.IO.Path]::GetFullPath($target.Path)
    New-Item -ItemType Directory -Path $root -Force | Out-Null
    $copied = 0
    foreach ($marker in $skillFiles) {
        $relative = $marker.Directory.FullName.Substring($source.Length).TrimStart('\','/')
        $destinationFolder = Join-Path $root $relative
        if ((Test-Path -LiteralPath $destinationFolder) -and -not $Force) {
            Write-Warning "Skipping existing skill folder: $destinationFolder (use -Force to overwrite)"
            continue
        }
        New-Item -ItemType Directory -Path $destinationFolder -Force | Out-Null
        Get-ChildItem -LiteralPath $marker.Directory.FullName -Force | Copy-Item -Destination $destinationFolder -Recurse -Force
        $copied++
    }
    Write-Host "[$($target.Name)] Copied $copied skill folder(s) to $root"
}

Write-Host "Done. No packages or dependencies were installed."
