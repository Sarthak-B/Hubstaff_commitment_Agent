#!/usr/bin/env bash
# Exports the encrypted dashboard data and force-pushes it as the only commit
# on the `dashboard-data` branch (no history pile-up). Needs GITHUB_TOKEN with contents: write.
set -euo pipefail

out="$(mktemp -d)"
python -m commitment_agent export-dashboard --out "$out/data.json"
cd "$out"
git init -q
git checkout -q -b dashboard-data
git add data.json
git -c user.name="dashboard-bot" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit -q -m "Dashboard data $(date -u +%Y-%m-%dT%H:%MZ)"
git push -q -f "https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git" dashboard-data
echo "Dashboard data published."
