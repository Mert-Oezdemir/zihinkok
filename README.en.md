# ZihinKök

**Your AI changes. Your memory stays yours.**

An independent, early-stage, Markdown-based memory system for AI agents. Python 3.10+ is required; no third-party Python packages are needed.

```sh
git clone https://github.com/Mert-Oezdemir/zihinkok.git
cd zihinkok
python3 zihinkok.py init
python3 zihinkok.py note "Example" "A durable project decision."
python3 zihinkok.py search "decision"
python3 zihinkok.py receipt "Setup" "Created the vault."
python3 zihinkok.py doctor
```

The default private working vault is ~/.zihinkok, outside the source repository. Open that folder as an Obsidian vault or agent workspace. Agent instruction files are provided for Codex, Claude Code and Gemini CLI; automatic hooks and model integrations are not yet implemented. Cloud models may transmit vault content to their providers.

Inspired by [Avenox Beyin](https://github.com/avenoxai/avenoxbeyin). Its original Core template and MIT license are preserved in third_party/avenox. See [NOTICE](NOTICE.md), [security](SECURITY.md) and the [roadmap](ROADMAP.md). [Türkçe](README.md).
