# AI Knowledge Hub

[简体中文](README.md) · v1.0.1

A reusable Agent Skill for long-term AI collaboration: selective knowledge retrieval, task continuity, incremental archiving, model routing and quality governance. The core instructions and templates are currently in Chinese.

## Getting started

Download or clone the repository. On a platform supporting Agent Skills, import the directory using its documented installation mechanism, preserving SKILL.md and relative dependencies. For ChatGPT, follow the [adapter](adapters/chatgpt.md); uploading a ZIP alone does not guarantee global activation.

Ask your assistant to initialize your knowledge hub, audit existing resources and permissions, reuse existing structures, and run acceptance tests. For existing hubs, request incremental optimization rather than rebuilding.

The skill defines K0–K3 knowledge layers, L0–L3 task complexity levels, decision lifecycle states, task handoffs, tool-first verification and root-cause analysis. It does not grant access, switch models automatically, or provide a background service. Persistence and automation depend on the host platform and authorization.

See [acceptance tests](tests/acceptance.md). Target-platform deployment is not yet validated. Never commit private knowledge or credentials. This is an independent project, not affiliated with OpenAI or Google.

## Installation options
- Native ChatGPT skills: only if your account offers an import mechanism; preserve all relative dependencies and test activation.
- Manual ChatGPT configuration: merge the global and project templates and attach accessible knowledge sources; see the [adapter](adapters/chatgpt.md).
- Codex CLI: if supported by your installed version, run `git clone https://github.com/ymq6666/ai-knowledge-hub.git ~/.agents/skills/ai-knowledge-hub`, then restart and verify discovery.
- Run `python -m pip install PyYAML` and `python scripts/validate.py` for static validation. Use the [fixtures](tests/fixtures/) for behavioral tests. Static validation is not deployment certification.
