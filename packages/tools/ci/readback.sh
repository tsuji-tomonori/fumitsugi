#!/usr/bin/env bash
set -euo pipefail

revision=$(git rev-parse HEAD)
dir="commits/${GITHUB_SHA:?}"
cd "$dir"
checks=$(mktemp)
trap 'rm -f "$checks"' EXIT
jq -er '.files | to_entries[] | "\(.value)  \(.key)"' verification.json > "$checks"
sha256sum --check --quiet "$checks"
item=$(jq -er '[.conditions[].cases[] | select(.result == "合格")][0].item' condition-results.json)
[[ "$item" =~ ^items/[a-zA-Z0-9_-]+\.md$ ]]
test -s "$item"
rm -- "$item"
if sha256sum --check --quiet "$checks" >/dev/null 2>&1; then
  echo "証跡の欠落を検出できませんでした。" >&2
  exit 1
fi
git restore --source="$revision" -- "$item"
sha256sum --check --quiet "$checks"
echo "読取専用の別ジョブで、受入証跡の欠落検知と保存済みの版からの復元を確認しました。"
