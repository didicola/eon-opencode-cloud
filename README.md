# eon-opencode-cloud
Cloud CLI agent for the EON sovereign architecture ($0 stack).
- Model: Pollinations free `openai-fast` (no account, no API key, no card)
- Agent: `minimal` (bash only) because the anonymous tier caps prompts at ~16k chars
- Neural web: remote MCP `eon-mcp` is configured; its tools are disabled in the minimal agent to stay under the cap
- Trigger: hourly self-maintenance schedule + `workflow_dispatch` (custom task)
- Fallback: the `eon` (cloud-brain) provider is still in `opencode.json`; cloud-brain chat currently returns 503
Built from termux1 lane 2026-10-13.
