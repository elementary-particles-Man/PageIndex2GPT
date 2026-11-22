# Operations

`bootstrap.sh`を先に実行し、`GPTMEM_ROOT`を私的データ専用ディレクトリに設定します。入力はUTF-8のmd/txt/json/htmlだけです。`import-logs.py`→`build-index.py --all`→`pack-memory.py --all`の順に実行します。PageIndex未設定時の`SKIPPED_BLOCKED`は成功ではありません。ZIPは展開後に`integrity/SHA256SUMS`を照合してください。tar.zstのGPT読込は未確認のため採用しません。

公式PageIndexを再生成するには、`pageindex 0.7.4`を含む隔離Python環境で次を実行します。

```sh
.scratch/pageindex-venv/bin/python PageIndex2GPT/scripts/run-official-pageindex.py \
  --source-sha 01bf27fa29b96f7a29443a765e46ab516c4dde2e70b924e7424631755986f913 \
  --gptmem-root "$HOME/GPTMem"
python3 PageIndex2GPT/scripts/verify-official-tree.py \
  --source-sha 01bf27fa29b96f7a29443a765e46ab516c4dde2e70b924e7424631755986f913 \
  --gptmem-root "$HOME/GPTMem"
```

`official-tree.json`の存在だけではPackを公式成功にしません。`environment.json`がSDK実行PASS、`official-mapping.json`がsource-map対応PASS、198メッセージ対応を満たした場合のみ`PASS_OFFICIAL_PAGEINDEX`になります。公式TreeはLLM要約なしのMarkdown変換経路です。

公式Tree経由のliteral検索は`query.py --official --literal '検索語'`です。独自Tree検索と公式Tree検索は別経路として結果に記録します。

Phase 3の応答採点は次で実行します。

```sh
python3 PageIndex2GPT/scripts/verify-phase3-response.py \
  --response "$HOME/GPTMem/audits/phase3-ai-response-codex-r2.txt" \
  --source "$HOME/GPTMem/sources/01bf27fa29b96f7a29443a765e46ab516c4dde2e70b924e7424631755986f913/original.md"
```

これは「応答が過去成果を保持したか」の判定であり、BRGの長文実受信・処理完了・停止試験とは分離しています。後段INGESTが外部AI設定不足で失敗した場合はPhase 3完了にしません。

親repoはpublic、子repoはprivateです。権限のある環境では`git clone --recurse-submodules`を使い、GitHub認証がない第三者はprivate submoduleを取得できません。
