# Publish reviewed research additions in a NEW GitHub branch.
# Requires git, PowerShell 5.1+, and an authenticated GitHub remote.
param(
 [Parameter(Mandatory=$true)][string]$RepositoryPath,
 [string]$Branch = 'research/phase7-11-review-2026-11-28',
 [switch]$Push
)
$ErrorActionPreference = 'Stop'
$src = Join-Path $PSScriptRoot 'research'
if (!(Test-Path -LiteralPath $src -PathType Container)) { throw 'The research folder is missing.' }
$repo = (Resolve-Path -LiteralPath $RepositoryPath).Path
if (!(Test-Path -LiteralPath (Join-Path $repo '.git'))) { throw 'RepositoryPath must point to a local Git repository root.' }
Push-Location $repo
try {
 $status = @(git status --porcelain)
 if ($LASTEXITCODE -ne 0) { throw 'Unable to read git status.' }
 if ($status.Count -gt 0) { throw 'Repository is not clean. Commit or stash existing changes first.' }
 $remote = (git remote get-url origin)
 if ($LASTEXITCODE -ne 0) { throw 'No origin remote is configured.' }
 if ($remote -notmatch '(^|[:/])MonishECE/distance-constrained-subtraction-games(\.git)?$') {
  throw "Unexpected GitHub origin: $remote. Script is restricted to the research repository."
 }
 $current = (git branch --show-current).Trim()
 if ($current -ne 'main') { throw "Switch to main and pull updates before creating a research branch (current: $current)." }
 git fetch origin main
 if ($LASTEXITCODE -ne 0) { throw 'Unable to fetch origin/main.' }
 $localSha = (git rev-parse HEAD).Trim()
 $remoteSha = (git rev-parse origin/main).Trim()
 if ($localSha -ne $remoteSha) { throw 'Local main and origin/main differ. Sync them before publishing.' }
 git show-ref --verify --quiet "refs/heads/$Branch"
 if ($LASTEXITCODE -eq 0) { throw "Local branch $Branch already exists." }
 git ls-remote --exit-code --heads origin $Branch | Out-Null
 if ($LASTEXITCODE -eq 0) { throw "Remote branch $Branch already exists." }
 git switch -c $Branch
 if ($LASTEXITCODE -ne 0) { throw 'Unable to create a research branch.' }
 $dest = Join-Path $repo 'research'
 if (Test-Path -LiteralPath $dest) { throw 'Destination research/ already exists. Resolve the conflict manually.' }
 Copy-Item -LiteralPath $src -Destination $dest -Recurse
 git add -- research
 if ($LASTEXITCODE -ne 0) { throw 'Git stage failed.' }
 Write-Host 'Staged changes:'
 git diff --cached --stat
 if (!$Push) {
  Write-Host 'DRY RUN ONLY: files are staged on a new local branch. Review them, then run git commit and git push.'
  exit 0
 }
 $answer = Read-Host "Type PUBLISH to commit and push branch $Branch"
 if ($answer -cne 'PUBLISH') { Write-Host 'No push performed.'; exit 0 }
 git commit -m 'docs(research): add reviewed Phase 7-11 supplements'
 if ($LASTEXITCODE -ne 0) { throw 'Git commit failed.' }
 git push -u origin $Branch
 if ($LASTEXITCODE -ne 0) { throw 'GitHub push failed. Check credentials and permissions.' }
 Write-Host "Branch pushed: $Branch"
 Write-Host 'Open a pull request after reviewing proof status and CI.'
} finally { Pop-Location }
