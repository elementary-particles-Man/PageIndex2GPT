# Architecture

`sources/<sha256>/original.*`が正本です。`catalog/sources.jsonl`は入力形式、UTF-8/BOM、改行、サイズ、相対パス、取り込み時刻を記録します。`normalized/`は再生成可能な構造化ビューで、H1=会話、H2=セッション、H3=ターンです。各ターンはrole/timestamp/message_idを推測せず、原文SHA-256とbyte rangeを持ちます。`packs/`はZIP搬送物です。

Phase 1ではChatGPT Exporterの行頭`## Prompt:`/`## Response:`だけを認識し、Markdown fenced code block内の同名文字列は境界にしません。`source-map.json`はversion 2.0.0で、原文byte range・body range・node_id・parser warningを保持します。Prompt/Response件数が不均衡でも欠落補完は行いません。
