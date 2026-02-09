# Root Meta Files

The root of a habitat contains two key files and an optional hidden directory for
system metadata. Together they make the habitat self-documenting and navigable.

## README.md — The Constitution

The README.md at the root is the constitution of the habitat. It's the first thing
any human or agent reads when entering the space. It should explain the philosophy,
the structure, and the rules of engagement.

```markdown
# [Owner]'s Habitat

[1-2 sentences about what this computing environment is for and who it serves.]

## The Structure

This habitat has two layers:

**Cognitive Layer** — cross-domain directories organized by the question they answer:

| Directory | Question | What Lives Here |
|-----------|----------|-----------------|
| intents/ | What am I trying to do? | Goals, experiments, hypotheses |
| knowledge/ | What do I believe? | Notes, models, references |
| skills/ | What can the system do? | Repeatable capabilities |
| agents/ | Who acts? | Bounded roles and authorities |
| workflows/ | What happens over time? | Sequences, schedules, rituals |
| artifacts/ | What actually happened? | Logs, outputs, traces |

**Workspace Layer** — bounded domains where work happens:

| Workspace | Purpose | Sensitivity |
|-----------|---------|-------------|
| [domain]/ | [description] | [level] |

**Lifecycle Infrastructure:**

| Directory | Purpose |
|-----------|---------|
| inbox/ | Unprocessed inputs — the landing zone |
| archive/ | Retired material, organized by year |

## Principles

1. **Files are the source of truth.** No hidden databases. Everything survives `rsync`.
2. **Structure over intelligence.** Directories encode intent. AI consumes structure, doesn't replace it.
3. **Time is first-class.** Everything is in formation, in use, or retired.
4. **Executable proximity.** Things that relate to action live near execution.
5. **Consent and provenance.** Nothing changes without knowledge. Agent permissions are explicit.

## For AI Agents

Read this file first. Then read INDEX.md for navigation. Read the CONTEXT.md of any
directory before operating in it. Respect `agent_permissions`. When unsure, ask.

## Conventions

- Naming: lowercase-with-hyphens
- Dates: YYYY-MM-DD
- Agent files: `_agent` suffix
- Max depth: 3 levels
```

## INDEX.md — The Navigation Map

The INDEX.md is a practical quick-reference for navigating the habitat. It's less
philosophical than the README and more operational — think of it as the table of
contents.

```markdown
# Habitat Index

Quick reference for navigating this system. For philosophy and principles, see README.md.

## Cognitive Layer

- **intents/** — Current goals and directions ([N] items, last updated [date])
- **knowledge/** — Notes, models, references ([N] items)
- **skills/** — System capabilities ([N] skills)
- **agents/** — Agent definitions and roles
- **workflows/** — Temporal processes and rituals
- **artifacts/** — Execution logs and outputs

## Workspaces

- **[domain]/** — [Brief description] (sensitivity: [level])
  - [key subfolder]: [what's there]
  - [key subfolder]: [what's there]

## Lifecycle

- **inbox/** — [N] items awaiting sorting
- **archive/** — Retired material by year

## Recent Activity

- [date]: [what changed]
- [date]: [what changed]
```

The INDEX.md should be updated when the structure changes significantly. It doesn't
need to list every file — just the major landmarks and current state.

## .habitat/ — System Metadata (Optional)

For more complex habitats, a hidden `.habitat/` directory can hold system-level
configuration. This is optional for simple setups — the README.md and INDEX.md
at the root are sufficient for most people starting out.

If used, `.habitat/` might contain:
- `AGENTS.md` — Detailed agent permission model (if README's section isn't enough)
- `CONVENTIONS.md` — Expanded naming and organizational rules
- `CHANGELOG.md` — Detailed structural change history

For most habitats, the README.md covers agents and conventions sufficiently, and
the INDEX.md's "Recent Activity" section serves as a lightweight changelog. Only
break these out into `.habitat/` if the habitat grows complex enough to warrant it.
