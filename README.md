# PageIndex2GPT Phase 0

会話ログを不変原文、構造化Markdown、任意のPageIndex派生物、搬送Packに分離して保存する実装です。

- 入力は UTF-8（BOM有無を許容）の `md`, `txt`, `json`, `html` のみ。
- 原文はバイト列のまま `sources/<sha256>/original.*` に保存します。
- 同じSHA-256は一度だけ保存し、変更版は別SHA-256になります。
- PageIndexが設定されていない場合は `SKIPPED_BLOCKED` と記録します。
- 出力先は既定で `$HOME/GPTMem`。`GPTMEM_ROOT`で変更できます。

```sh
PageIndex2GPT/scripts/bootstrap.sh
PageIndex2GPT/scripts/import-logs.py ./logs
PageIndex2GPT/scripts/build-index.py --all
PageIndex2GPT/scripts/pack-memory.py --all
python3 PageIndex2GPT/tests/test_phase0.py
```

Phase 2のローカルTreeとliteral検索：

```sh
GPTMEM_ROOT="$HOME/GPTMem" PageIndex2GPT/scripts/build-tree.py --source-sha SHA256
GPTMEM_ROOT="$HOME/GPTMem" PageIndex2GPT/scripts/query.py --source-sha SHA256 --literal '検索語'
GPTMEM_ROOT="$HOME/GPTMem" PageIndex2GPT/scripts/query.py --source-sha SHA256 --ordinal 198
```

`pageindex2gpt-local`は公式PageIndex Treeではありません。公式SDK/API未設定時の決定論的な代替表示であり、実索引成功とは別 status です。

## Phase 3 E2E

`verify-phase3-response.py`は、実AI応答が既存の確定成果を保持し、未確認事項を断定せず、`q`だけの成功で長文障害を合格にしないことを自動採点します。実行結果と応答本文はprivateな`$HOME/GPTMem/audits`に保存し、Gitへ入れません。長文WebSocket受信・処理完了・SIGINTは親BRGの実行環境で別々に検証します。
