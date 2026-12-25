#!/usr/bin/env bash
set -euo pipefail

helper="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)/archive_storage.py"
revision=$(git rev-parse HEAD)
dir="commits/${GITHUB_SHA:?}"
if [[ ! -d "$dir" ]]; then
  echo "この統合SHAの証跡は未保存です。" >&2
  exit 1
fi
if [[ ! -s "$dir/verification.json" || ! -s "$dir/merge.json" ]]; then
  echo "保存済みの証跡に検証元の記録が欠けています。" >&2
  exit 1
fi
cd "$dir"
python "$helper" verify .
raw=$(mktemp -d)
trap 'rm -rf -- "$raw"' EXIT
python "$helper" extract . condition-results.json "$raw/conditions.json"
item=$(jq -er '[.conditions[].cases[] | select(.result == "合格")][0].item' "$raw/conditions.json")
[[ "$item" =~ ^items/[a-zA-Z0-9_-]+\.md$ ]]
test -s "$item"
rm -- "$item"
if python "$helper" verify . >/dev/null 2>&1; then
  echo "証跡の欠落を検出できませんでした。" >&2
  exit 1
fi
git restore --source="$revision" -- "$item"
python "$helper" verify .
part=$(python "$helper" first-part .)
if [[ -n "$part" ]]; then
  [[ "$part" =~ ^archive-parts/[a-f0-9]{64}/[0-9]{6}\.part$ ]]
  rm -- "$part"
  if python "$helper" verify . >/dev/null 2>&1; then
    echo "分割原本の欠落を検出できませんでした。" >&2
    exit 1
  fi
  git restore --source="$revision" -- "$part"
  python "$helper" verify .
fi
echo "読取専用の別ジョブで、受入証跡の欠落検知と保存済みの版からの復元を確認しました。"
