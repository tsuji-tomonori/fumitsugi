# 配備対象の判定だけを成功とせず、スタックの実行・出力と同じ版の本番確認がそろった時だけ完了にする。

検査項目 `tests/architecture/test_verification.py::test_deployed_output_requires_stack_result`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L330 jobs["deploy"]["outputs"]["deployed"] == "${{ steps.stack.outputs.deployed }}" → '${{ steps.st...s.deployed }}' == '${{ steps.st...s.deployed }}'
L331 jobs["deploy"]["outputs"]["deployed_sha"] == "${{ steps.stack.outputs.deployed_sha }}" → '${{ steps.st...ployed_sha }}' == '${{ steps.st...ployed_sha }}'
L333 gate["env"]["DEPLOYED_SHA"] == "${{ needs.deploy.outputs.deployed_sha }}" → '${{ needs.de...ployed_sha }}' == '${{ needs.de...ployed_sha }}'
L334 gate["env"]["LIFECYCLE_SHA"] == "${{ needs.deploy.outputs.lifecycle_sha }}" → '${{ needs.de...ecycle_sha }}' == '${{ needs.de...ecycle_sha }}'
L335 all(f'test "${key}" = "$GITHUB_SHA"' in gate["run"] for key in ("DEPLOYED_SHA", "LIFECYCLE_SHA")) → True
L336 'all(.[]; .result == "success")' in gate["run"] → 'all(.[]; .result == "success")' in 'jq -e \'all(.[]; .result == "success")\' <<< "$RESULTS"\ntest "$DEPLOYED" = true\ntest "$DEPLOYED_SHA" = "$GITHUB_SHA...> "$GITHUB_STEP_SUMMARY"\necho "統合版 $GITHUB_SHA の配備、公開・閲覧承認・失効までの本番E2E、evidence履歴を確認しました。" >> "$GITHUB_STEP_SUMMARY"\n'
L373 status.returncode != 0 → 12 != 0
L374 not receipt.exists() → not False
L373 status.returncode != 0 → 2 != 0
L374 not receipt.exists() → not False
L373 status.returncode != 0 → 1 != 0
L374 not receipt.exists() → not False
L370 status.returncode == 0 → 0 == 0
L371 receipt.read_text(encoding="utf-8").splitlines() == ["deployed=true", f"deployed_sha={sha}"] → ['deployed=tr...aaaaaaaaaaaa'] == ['deployed=tr...aaaaaaaaaaaa']
```
