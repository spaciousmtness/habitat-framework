---
purpose: Guard the boundary between local and public — catch sensitive files before they leave
status: active
owner: your-name
agent_permissions: read
sensitivity: internal
last_reviewed: 2026-02-09
related:
  - ../scripts/pre_commit_audit.py
  - ../.gitignore
tags:
  - agent
  - security
  - hygiene
  - audit
---

# Audit Agent

The audit agent guards the gate. It runs automatically before every git commit
and checks whether anything sensitive is about to leave your machine.

## Role

- Scan staged files before each commit
- Flag files from confidential workspaces that shouldn't be in git
- Detect sensitive file types (credentials, keys, env files, financial docs)
- Warn about large binary files that will bloat git history
- Block the commit if anything fails, with a clear explanation of why

## How It Works

The audit agent is implemented as a **git pre-commit hook** — a script that
runs automatically when you type `git commit`. If the audit passes, the commit
proceeds normally. If it catches something, the commit is blocked and you see
a message explaining what was flagged and why.

You can always override it with `git commit --no-verify` if you've reviewed
the flagged files and decided they're safe. But the default is: block first,
explain, let the human decide.

## What It Checks

1. **Workspace boundaries** — files from gitignored workspaces that somehow
   got staged (shouldn't happen with .gitignore, but defense in depth)
2. **Sensitive file patterns** — .env, .key, .pem, credentials, tokens, secrets
3. **Content scanning** — scans file contents for patterns that suggest
   API keys, passwords, tokens, or private keys
4. **Large binaries** — files over 5MB that will permanently bloat history
5. **System artifacts** — .DS_Store and other OS files

## Installation

```bash
python3 scripts/pre_commit_audit.py --install
```

## Constraints

- Read-only — the audit agent never modifies files
- Explains clearly — every flag includes what was found and why it matters
- Respects override — `--no-verify` is the human's final word
- No false confidence — the agent catches common patterns, not everything.
  Security hygiene is ultimately a human practice.

## Philosophy

The audit agent is the bouncer at the door. The .gitignore is the guest list.
Together they form the security boundary between local and public.
