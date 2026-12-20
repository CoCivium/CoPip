# Living edition weekly gather (CoLoop+). Local, vendor-neutral.
# Collects new or updated issues on the CoPip and IntelligentAliens repos since the last run
# into a dated Markdown report. Read-only: it changes nothing on GitHub.
$ErrorActionPreference = 'Continue'
$out = Join-Path $env:USERPROFILE 'Documents\CoPip-LivingEdition'
New-Item -ItemType Directory -Force $out | Out-Null
$stamp = Join-Path $out '.last_run'
$since = if (Test-Path $stamp) { (Get-Content $stamp -Raw).Trim() } else { (Get-Date).AddDays(-7).ToString('yyyy-MM-dd') }
$today = Get-Date -Format 'yyyy-MM-dd'
$report = Join-Path $out "feedback-$today.md"
$lines = @("# Living edition feedback, $since to $today", "")
foreach ($repo in 'CoCivium/CoPip', 'CoCivium/IntelligentAliens') {
    $lines += "## $repo"
    $items = gh issue list --repo $repo --state all --search "updated:>=$since" --limit 100 --json number,title,state,updatedAt,labels,url 2>$null | ConvertFrom-Json
    if (-not $items) { $lines += "- nothing new"; $lines += ""; continue }
    foreach ($i in $items) {
        $labels = ($i.labels | ForEach-Object name) -join ', '
        $lines += "- [#$($i.number)]($($i.url)) $($i.title) ($($i.state); $labels)"
    }
    $lines += ""
}
$rel = gh release list --repo CoCivium/CoPip --limit 1 2>$null
$lines += "Latest edition: $rel"
$lines += ""
$lines += "Next: triage, write, review panel, build (EPUBCheck), release, republish to stores. See LIVING_EDITION_LOOP.md."
$lines | Set-Content -Encoding utf8 $report
$today | Set-Content $stamp
