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

## 0.2: Context, approved lessons and import

```sh
python3 zihinkok.py context "project decisions" --limit 5
python3 zihinkok.py promote receipts/example.md "Lesson" "Reviewed lesson" --approve
python3 zihinkok.py import-avenox /path/to/old-vault
python3 zihinkok.py import-avenox /path/to/old-vault --apply
```

Use an actual receipt path. Context uses lexical ranking, not semantic search. Import defaults to a preview, copies Markdown only on explicit approval, skips hidden paths, symlinks, common agent instruction files and notes over 256 KiB, and marks imported text as untrusted reference data. It is not a full Avenox configuration migration. Review sensitive content before import. Existing vaults remain compatible.

## Upstream candidates

See the [repository and security screening register (Turkish)](docs/upstream-security-review.md) for project links, licensing, risks and mandatory integration checks. No candidate is installed or security-approved.
