# Operations

`bootstrap.sh`を先に実行し、`GPTMEM_ROOT`を私的データ専用ディレクトリに設定します。入力はUTF-8のmd/txt/json/htmlだけです。`import-logs.py`→`build-index.py --all`→`pack-memory.py --all`の順に実行します。PageIndex未設定時の`SKIPPED_BLOCKED`は成功ではありません。ZIPは展開後に`integrity/SHA256SUMS`を照合してください。tar.zstのGPT読込は未確認のため採用しません。
