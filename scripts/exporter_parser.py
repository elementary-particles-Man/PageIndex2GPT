#!/usr/bin/env python3
"""Deterministic parser for ChatGPT Exporter markdown, preserving byte offsets."""
import hashlib, re

VERSION = "exporter-parser-v1"
MARKER = re.compile(rb"(?m)^## (Prompt|Response):[ \t]*(?:\r?\n|$)")
DATE = re.compile(r"^(\d{4}/\d{1,2}/\d{1,2} \d{2}:\d{2}:\d{2})(?:\s*[·|•]\s*(.+))?\s*$")
META = re.compile(r"^\*\*(Created|Updated|Exported):\*\*\s*(.*?)\s*$")

def _lines(data):
    pos = 0
    for raw in data.splitlines(keepends=True):
        start, end = pos, pos + len(raw); pos = end
        yield start, end, raw
    if not data and pos == 0: return

def _in_fence(data, offset):
    fenced = False
    for start, end, raw in _lines(data[:offset]):
        if re.match(rb"^[ \t]{0,3}(```+|~~~+)", raw): fenced = not fenced
    return fenced

def parse(data):
    source_sha256 = hashlib.sha256(data).hexdigest()
    text = data.decode("utf-8-sig")
    title = None; metadata = {"created": None, "updated": None, "exported": None}; header_end = 0
    for start, end, raw in _lines(data):
        line = raw.decode("utf-8", "replace").rstrip("\r\n")
        if title is None and line.startswith("# "): title = line[2:].strip()
        m = META.match(line)
        if m: metadata[m.group(1).lower()] = m.group(2).strip()
        header_end = end
        if line.startswith("## Prompt:") or line.startswith("## Response:"): break
    candidates = [m for m in MARKER.finditer(data) if not _in_fence(data, m.start())]
    messages=[]; warnings=[]
    for ordinal, match in enumerate(candidates, 1):
        start = match.start(); end = candidates[ordinal].start() if ordinal < len(candidates) else len(data)
        role = "user" if match.group(1) == b"Prompt" else "assistant"
        marker_end = match.end(); cursor = marker_end
        while cursor < end and data[cursor:cursor+1] in (b"\r", b"\n"): cursor += 1
        timestamp_raw = model_raw = None; body_start = cursor
        line_end = data.find(b"\n", cursor, end)
        if line_end < 0: line_end = end
        first = data[cursor:line_end].decode("utf-8", "replace").rstrip("\r")
        dm = DATE.match(first)
        if dm:
            timestamp_raw, model_raw = dm.group(1), dm.group(2)
            body_start = line_end + (1 if line_end < end else 0)
        while body_start < end and data[body_start:body_start+1] in (b"\r", b"\n"): body_start += 1
        node_id = f"msg-{ordinal:06d}-{source_sha256[:8]}"
        messages.append({"ordinal": ordinal, "node_id": node_id, "role": role, "raw_marker": match.group(0).decode("utf-8").rstrip("\r\n"), "timestamp_raw": timestamp_raw, "timestamp_parsed": timestamp_raw, "model_raw": model_raw, "message_id": None, "byte_start": start, "byte_end": end, "body_byte_start": body_start, "body_byte_end": end, "source_sha256": source_sha256, "parse_warnings": []})
    if not candidates: warnings.append("no_exporter_markers")
    if candidates and sum(1 for x in messages if x["role"]=="user") != sum(1 for x in messages if x["role"]=="assistant"): warnings.append("unbalanced_prompt_response_count")
    return {"source_sha256": source_sha256, "source_size": len(data), "original_title": title, "detected_format": "chatgpt-exporter-markdown" if candidates else "generic-markdown", "parser_version": VERSION, "header_ranges": [{"byte_start": 0, "byte_end": candidates[0].start() if candidates else len(data)}], "metadata": metadata, "messages": messages, "parse_warnings": warnings}
