#!/usr/bin/env bash
set -euo pipefail

source_dir="$RUNNER_TEMP/verification"
test -s "$source_dir/README.md"
test -s "$source_dir/evidence.md"
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
helper="$RUNNER_TEMP/archive_storage.py"
cp -- packages/tools/ci/archive_storage.py "$helper"
git switch --orphan verification-archive
git config --local remote.origin.promisor true
git config --local remote.origin.partialclonefilter blob:none
git sparse-checkout init --cone
git sparse-checkout set "commits/$GITHUB_SHA"
for attempt in 1 2 3 4 5; do
  remote=$(git ls-remote --heads origin refs/heads/evidence)
  if [[ -n "$remote" ]]; then
    git fetch --filter=blob:none --depth=1 origin refs/heads/evidence
    git reset --hard FETCH_HEAD
  fi
  dest="commits/$GITHUB_SHA"
  if [[ -s "$dest/README.md" ]]; then
    jq -e --slurpfile incoming "$source_dir/merge.json" 'del(.run) == ($incoming[0] | del(.run))' "$dest/merge.json" >/dev/null
    python "$helper" verify "$dest"
  else
    mkdir -p "$dest"
    if [[ -e "$dest/merge.json" ]]; then
      cmp -- "$source_dir/merge.json" "$dest/merge.json"
    fi
    python "$helper" store "$source_dir" "$dest"
    if [[ ! -e "$dest/merge.json" ]]; then
      cp -- "$source_dir/merge.json" "$dest/merge.json"
    fi
    python "$helper" verify "$dest"
    touch README.md
    {
      echo '# 文継の設計資料と検証履歴'
      echo
      echo "- [$GITHUB_SHA]($dest/README.md) · [項目別の証跡]($dest/evidence.md)"
      sed -n '/^- /p' README.md
    } > archive-index.tmp
    mv archive-index.tmp README.md
    git add README.md "$dest"
    git commit -m "検証済みの設計資料と証跡を保存 $GITHUB_SHA"
  fi
  if git push origin HEAD:refs/heads/evidence; then
    echo "[設計資料と証跡](https://github.com/$GITHUB_REPOSITORY/tree/evidence/$dest)" >> "$GITHUB_STEP_SUMMARY"
    exit 0
  fi
  sleep "$attempt"
done
exit 1
