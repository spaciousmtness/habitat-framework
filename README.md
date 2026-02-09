# Habitat

**A personal operating system for your file system.**

A good filesystem doesn't store knowledge — it preserves the conditions for knowing.

Habitat is a framework for building a computing environment that is legible to you, your collaborators, and your AI agents. It treats your file system not as dead storage but as an operational memory substrate — a place where intent, execution, and outcomes remain distinguishable over time.

## What Is This?

Habitat gives you:

- **A two-layer structure** — a cognitive layer (how you think) and a workspace layer (where you work), designed to coexist
- **The CONTEXT.md convention** — every folder explains itself in both human-readable prose and machine-readable YAML
- **A lifecycle model** — files are in formation, in use, or retired. Nothing pretends to be final.
- **Agent-ready architecture** — AI agents can read your structure, understand permissions, and act with consent
- **A heartbeat** — the pulse script audits your environment's health and archives its own history
- **Confidential sidecars** — local-only workspaces for sensitive material that never touches git

## The Tradition

This project descends from a computing tradition that imagined the computer not as a tool you use but as an environment you inhabit — from Engelbart's augmentation of human intellect, to Kay's Dynabook, to Victor's work on seeing and understanding. Habitat is a Web 4.0 artifact: Read/Write/Own/Collaborate-with-agents.

See [references/lineage.md](references/lineage.md) for the full intellectual lineage.

## Quick Start

**1. Design your habitat.** Read [SKILL.md](SKILL.md) for the full philosophy, or [references/structure-guide.md](references/structure-guide.md) for the design methodology.

**2. Generate it.**

```bash
python3 scripts/generate_habitat.py ~/habitat '{
  "owner": "your-name",
  "cognitive": ["intents", "knowledge", "skills", "agents", "workflows", "artifacts"],
  "workspaces": [
    {
      "name": "work",
      "purpose": "Professional projects",
      "sensitivity": "private",
      "subfolders": ["current", "reference"]
    },
    {
      "name": "creative",
      "purpose": "Creative practice and explorations",
      "sensitivity": "private",
      "subfolders": ["writing", "visual"]
    }
  ],
  "include_inbox": true,
  "include_archive": true
}'
```

**3. Take your first pulse.**

```bash
python3 scripts/habitat_pulse.py ~/habitat
```

**4. Seed your first intent.** An empty habitat is a house with no one home. Create a file in `intents/` that answers: *what's the bigger thing you're working toward?*

## The Structure

```
~/habitat/
│
│   ── THE COGNITIVE LAYER ──
│
├── intents/              What am I trying to do or become?
├── knowledge/            What do I currently believe?
├── skills/               What can this system do repeatedly?
├── agents/               Who acts and with what authority?
├── workflows/            What happens over time?
├── artifacts/            What actually happened?
│
│   ── THE WORKSPACE LAYER ──
│
├── [workspace-1]/        Your first domain (e.g., work, company)
├── [workspace-2]/        Your second domain (e.g., creative, art)
├── [workspace-3]/        Your third domain (e.g., personal, life)
│
│   ── LIFECYCLE ──
│
├── inbox/                The guilt-free landing zone
└── archive/              Retired material, organized by year
```

## The Five Principles

1. **Files are the source of truth.** No hidden databases. Everything survives `rsync`.
2. **Structure over intelligence.** Directories encode intent. AI consumes structure, doesn't replace it.
3. **Time is first-class.** Everything is in formation, in use, or retired.
4. **Executable proximity.** Things that relate to action live near execution.
5. **Consent and provenance.** Nothing changes without knowledge. Agent permissions are explicit.

## What's Inside

| Path | What It Is |
|------|-----------|
| [SKILL.md](SKILL.md) | The full operating manual — philosophy, structure, and modes of operation |
| [references/](references/) | Design methodology, CONTEXT.md templates, lifecycle model, intellectual lineage |
| [scripts/](scripts/) | Habitat generator, pulse (health audit), and sidecar builder |
| [knowledge/](knowledge/) | Teaching artifacts — GitHub anatomy, computing tradition |
| [agents/](agents/) | Example agent definitions — steward and brain-dumps patterns |
| [workflows/](workflows/) | Example workflows — the session-start orientation ritual |
| [examples/](examples/) | Sample configs for different life patterns |

## For AI Agents

If you are an AI agent entering a habitat: read [SKILL.md](SKILL.md) first. Then read the README.md and INDEX.md at the habitat root. Read the CONTEXT.md of any directory before operating in it. Respect `agent_permissions`. Default is read-only. Mark your work. When unsure, ask.

## Contributing

This is a living framework. If you build a habitat and discover patterns worth sharing — agent definitions, workflow templates, cognitive structures — contributions are welcome.

## License

MIT

---

*Built by someone who wanted to know where things are and why they're there.*
