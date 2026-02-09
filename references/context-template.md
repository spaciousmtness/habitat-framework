# CONTEXT.md Template and Specification

The CONTEXT.md file is the core convention of the habitat system. Every significant folder
gets one. It serves both humans (via readable prose) and AI agents (via structured frontmatter).

## Template

```markdown
---
purpose: [One sentence describing what this folder is for]
status: in-formation | active | on-hold | archived | evergreen
owner: [Name of the person responsible]
agent_permissions: read | suggest | organize | full
sensitivity: public | internal | private | confidential
last_reviewed: YYYY-MM-DD
related:
  - ../other-folder
  - ../another-folder
tags:
  - [relevant keywords for search/discovery]
---

# [Folder Name]

[1-3 sentences explaining what this space is for, in your own words. Write as if
explaining to a trusted collaborator who's seeing this for the first time.]

## What Lives Here

[Brief description of the kinds of files and subfolders found here. Not an exhaustive
inventory — just enough to orient someone.]

## Conventions

[Any folder-specific patterns: naming rules, file types expected, how things are
organized within this folder.]

## Notes

[Optional: anything worth knowing — context, history, decisions, warnings.]
```

## Field Definitions

### Frontmatter Fields

**purpose** (required)
A single sentence. Should complete the phrase "This folder exists to..."
Examples:
- "Hold all product strategy documents and roadmaps for your company"
- "Track personal health data, appointments, and wellness research"
- "Collect design inspiration, mood boards, and visual references"

**status** (required)
- `in-formation` — Taking shape, not yet reliable (drafts, experiments, early-stage)
- `active` — Currently in use, being updated regularly
- `on-hold` — Paused but may resume; don't archive yet
- `archived` — Work is complete or abandoned; preserved for reference
- `evergreen` — Ongoing, no end date, always relevant (good for Areas)

**owner** (required)
The person responsible for this space. Usually the habitat owner, but could be
a collaborator for shared spaces.

**agent_permissions** (required)
What AI agents are allowed to do in this space without asking:
- `read` — Agents can read files but must ask before any changes (default)
- `suggest` — Agents can read and propose changes (but not execute them)
- `organize` — Agents can sort, rename, and move files within this folder
- `full` — Agents can create, modify, and organize freely

Even with `full` permissions, agents should still log their actions.

**sensitivity** (required)
How carefully this content should be handled:
- `public` — Fine to share openly
- `internal` — Share within your team/collaborators but not publicly
- `private` — Personal; don't share without explicit request
- `confidential` — Sensitive business/legal/financial; extra caution required

**last_reviewed** (required)
ISO date of when this CONTEXT.md was last reviewed for accuracy. Helps the audit
function identify stale folders. Update this whenever you confirm the CONTEXT.md
still reflects reality.

**related** (optional)
Relative paths to related folders. Helps agents and humans understand connections
between different parts of the habitat.

**tags** (optional)
Keywords for search and discovery. Especially useful for agents trying to find
the right folder for a file.

### Body Sections

**What Lives Here**: Orient someone quickly. "This folder contains quarterly board
decks, investor communications, and cap table documents." Not a file listing —
a description of what kinds of things live here.

**Conventions**: Folder-specific rules. Maybe files here follow a specific naming
pattern, or there's a subfolder structure that matters. Example: "Board decks are
named `board-deck-YYYY-QN.pptx`. Meeting notes go in the `notes/` subfolder."

**Notes**: The human layer. Anything that matters but doesn't fit the structured
fields. History, decisions, warnings, personality. "This folder used to be called
'fundraising' but we renamed it when we closed our Series A."

## Examples

### A Company Domain

```markdown
---
purpose: All company work — product, operations, fundraising, team
status: active
owner: your-name
agent_permissions: suggest
sensitivity: confidential
last_reviewed: 2026-02-08
tags:
  - company
  - work
---

# Work

Everything related to your company work. This is the professional heartbeat
of the habitat.

## What Lives Here

Subfolders for each major function: product (roadmaps, specs, research), operations
(hiring, finance, legal), and fundraising (decks, investor relations, cap table).

## Conventions

- Each subfolder has its own CONTEXT.md
- Documents follow the naming pattern: description-YYYY-MM.ext
- Agent access is suggest-only — nothing changes without my review

## Notes

Some materials here are confidential. When in doubt about sharing
anything from this folder, ask first.
```

### A Personal Area

```markdown
---
purpose: Personal health tracking, medical records, and wellness research
status: evergreen
owner: your-name
agent_permissions: read
sensitivity: private
last_reviewed: 2026-01-15
tags:
  - health
  - medical
  - wellness
  - personal
---

# Health

My health information and wellness practice.

## What Lives Here

Medical records, appointment notes, workout logs, nutrition research,
and insurance documents.

## Conventions

- Medical records: scan-YYYY-MM-description.pdf
- Appointment notes: appt-YYYY-MM-DD-doctor-name.md
- Insurance docs go in the insurance/ subfolder

## Notes

This is deeply personal. Agents should only access this when I specifically ask
about health-related things. Never summarize or share health information
unless explicitly requested.
```

### An Archived Project

```markdown
---
purpose: Website redesign project — completed January 2026
status: archived
owner: your-name
agent_permissions: read
sensitivity: internal
last_reviewed: 2026-01-20
tags:
  - website
  - design
  - completed
---

# Website Redesign 2025

The full redesign of yourcompany.com, from research through launch.

## What Lives Here

Design mockups, copy drafts, developer handoff specs, analytics reports,
and the post-launch retrospective.

## What Happened

We redesigned the site to better communicate our company's vision. Launched
December 2025. The retro is in retrospective.md — key learning was that
we should have involved the community earlier in the process.

## Notes

The final design files are also in Figma (linked in the retro doc).
This folder is the canonical archive.
```

## CONTEXT.md Lifecycle

1. **Created** when a folder is established (during setup or when a new project starts)
2. **Updated** when the folder's purpose, status, or conventions change
3. **Reviewed** periodically — update `last_reviewed` even if nothing changed
4. **Enriched** over time — add notes, context, and wisdom as you learn
5. **Archived** when the folder moves to Archive — add a "What Happened" section
