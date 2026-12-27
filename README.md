# Nzela AI Examples & Coding Agent Configurations

Official quickstart examples for **Nzela Platform** (`https://api.nzela.dev/v1`), the unified AI inference gateway by [Nzela AI](https://nzela.ai) supporting 350+ frontier models with Prompt Caching (-90%), OpenAI + Anthropic wire compatibility, and instant Mobile Money (`XOF`, `XAF`, `KES`) & card top-ups.

- **Console & API Keys**: [https://nzela.dev/keys](https://nzela.dev/keys)
- **Full Documentation**: [https://nzela.dev/docs](https://nzela.dev/docs)
- **LLM Technical Corpus**: [https://nzela.dev/llms-full.txt](https://nzela.dev/llms-full.txt)

## Contents

- [`python/chat_quickstart.py`](./python/chat_quickstart.py): OpenAI Python SDK against `https://api.nzela.dev/v1`.
- [`python/generate_image.py`](./python/generate_image.py): Multimodal image generation via `/v1/chat/completions` (`modalities: ["image", "text"]` + `message.images`).
- [`typescript/chat_quickstart.ts`](./typescript/chat_quickstart.ts): OpenAI TypeScript SDK + app attribution (`X-Title`).
- [`typescript/anthropic_messages.ts`](./typescript/anthropic_messages.ts): Native Anthropic SDK on `https://api.nzela.dev` (`/v1/messages`).
- [`agents/codex-config.toml`](./agents/codex-config.toml): OpenAI Codex CLI (`~/.codex/config.toml` using `wire_api = "responses"`).
- [`agents/claude-code.sh`](./agents/claude-code.sh): Claude Code native setup (`ANTHROPIC_BASE_URL=https://api.nzela.dev`).
