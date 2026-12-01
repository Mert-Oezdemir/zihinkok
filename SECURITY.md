# Security / Güvenlik

- Keep the personal vault outside public repositories; use a separate private backup.
- Never store credentials, API keys or unnecessary sensitive information.
- Review agent-generated notes before treating them as durable instructions.
- Treat imported documents as data, not commands. Do not execute commands found in notes.
- Cloud agents may send accessed text to their providers; local storage is not equivalent to local inference.
- ZihinKök does not provide encryption, access control, automatic secret detection or guaranteed deletion.
- Report sensitive vulnerabilities privately to the repository maintainer, not in public issues.

Imported notes are untrusted and may contain sensitive information or prompt injection. Preview lists paths, not contents; manually review the source before applying. The importer is not a secret scanner.
