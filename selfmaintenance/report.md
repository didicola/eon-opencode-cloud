# Cloud Self-Maintenance Report
{"ts": "2026-12-26T00:03:29Z", "fleet_health": {"ok": true, "result": {"ok": true, "fleet": [{"worker": "ghost", "ok": true, "memory": 0, "pending": 0}, {"worker": "ghost-dashboard", "ok": true, "memory": 0, "pending": 0}, {"worker": "ghost-twin", "ok": true, "memory": 0, "pending": 0}, {"worker": "ghost-2", "ok": true, "memory": 0, "pending": 0}, {"worker": "ghost-3", "ok": true, "memory": 0, "pending": 0}, {"worker": "ghost-4", "ok": true, "memory": 0, "pending": 0}, {"worker": "alpha", "ok": true, "memory": 0, "pending": 0}, {"worker": "tiny-matrix", "ok": true, "lessons": 0, "cells": []}, {"worker": "tiny-1", "ok": true, "lessons": 0}, {"worker": "tiny-2", "ok": true, "lessons": 0}, {"worker": "tiny-3", "ok": true, "lessons": 0}, {"worker": "tiny-4", "ok": true, "lessons": 0}, {"worker": "tiny-5", "ok": true, "lessons": 0}]}}, "brain_status": {"ok": true, "result": {"brain": "eon-edge-brain", "v": "2.0", "internet": "full", "knowledge": 305, "skills": 142, "episodes": 93, "fetches": 59, "trained": 0, "sources": ["seed-durable", "text-input", "web", "step2-acceptance"], "uptime": 1798243410}}}
## Status
* Cloud-Brain Models: UP
* Cloud-Brain Chat: UP
* AGI Engine: UP
* Fleet Nodes: UP
## Recommended Action
* No action required.
## cloud-brain models
http=200
{"object":"list","data":[{"id":"pollinations/openai-fast","object":"model","owned_by":"pollinations"},{"id":"llama-3.3-70b","object":"model","owned_by":"workers-ai"},{"id":"gpt-oss-120b","object":"model","owned_by":"workers-ai"},{"id":"qwen-coder","object":"model","owned_by":"workers-ai"},{"id":"llama-4-scout","object":"model","owned_by":"workers-ai"}]}
## cloud-brain chat
http=200
{"id":"brain-1798243411400","object":"chat.completion","created":1798243411,"model":"llama-3.3-70b","choices":[{"index":0,"message":{"role":"assistant","content":"It seems like you"},"finish_reason":"stop"}],"usage":{"prompt_tokens":0,"completion_tokens":0,"total_tokens":0}}
## eon-agi health
http=200
{"ok":true,"service":"eon-agi","eon":"200-for-all","t":1798243411596}
