---
name: habitat
description: |
  Operational memory substrate for your computing environment. Designs, builds, and
  maintains a file system where intent, execution, and outcomes remain distinguishable
  over time — legible to you, your collaborators, and your agents. Use this skill whenever
  someone asks about organizing files, managing their digital life, setting up folder
  structures, sorting files, auditing their system, or thinking about how their computing
  environment should work. Trigger on: "my files are a mess," "where should I put this,"
  "I need a system," "help me organize," "clean up my folders," "I started a new project,"
  or any mention of PIM, file management, digital organization, or computing environment.
  Also trigger when someone wants to make their file system navigable by AI agents.
---

# Habitat

A good filesystem doesn't store knowledge — it preserves the conditions for knowing.

The pioneers of computing — Engelbart, Kay, Victor — imagined the computer not as a
tool you use but as an environment you inhabit. A medium for thinking, creating, and
collaborating that augments what a human can do. We are entering the era where that
vision becomes real: computing environments shared between humans and their agents,
where files are not dead storage but living context, where structure makes thought
visible and action possible.

Habitat is the foundation for that environment. It is not a file manager. It is an
operational memory substrate — a system whose job is to make intent legible over time.
Most people's files are a mess because their tools treat files as things to be stored.
Habitat treats files as things to be understood: by you now, by you later, and by the
agents that work alongside you. It is the first room you build in a computing
environment that is truly yours.

## The Constitution

These are non-negotiable. Every recommendation this skill makes flows from these
principles. Understanding them matters more than memorizing any folder structure.

### 1. Files Are the Source of Truth

No hidden databases. No opaque indexes. Everything lives on disk. Everything is
inspectable with `ls`, `cat`, `grep`. If it can't survive `rsync`, it's not
constitutional. This means metadata lives in files (CONTEXT.md, frontmatter), not
in proprietary databases or app-specific storage.

### 2. Structure Over Intelligence

The system does not decide meaning. It enforces shape so meaning can emerge.
Directories encode intent. Filenames encode role. Metadata is explicit, not inferred.
Intelligence (AI agents, search, automation) consumes structure — it does not replace it.
A well-structured habitat works even without AI; AI just makes it sing.

### 3. Time Is First-Class

Nothing is static. Every artifact is either **in formation**, **in use**, or **retired**.
The system supports drafts, supersession, decay, promotion, and archival without
pretending anything is "final." A note can become knowledge. Knowledge can become a skill.
A skill can be archived. This lifecycle is not overhead — it's how thinking actually works.

Read `references/lifecycle.md` for the full promotion/decay model.

### 4. Executable Proximity

If something is about action, it lives near execution. Notes next to scripts. Plans
next to workflows. Specs next to code. Prompts next to agents. The distance between
thought and execution is technical debt. When deciding where something goes, ask:
"What will I be doing when I need this?" and put it there.

### 5. Consent and Provenance

Nothing changes without your knowledge. Agent permissions are explicit in every
CONTEXT.md. When agents create or modify files, they mark their work. The system
itself is documented — the README.md at the root is the constitution, readable by
any human or agent entering the space.

## The Shape

The habitat has two layers that work together:

**The Cognitive Layer** — cross-domain, system-level directories organized by the
question they answer. This is the operating system of your thinking.

**The Workspace Layer** — bounded domains where actual work happens, with clear
confidentiality and permission boundaries. This is where execution lives.

Plus lifecycle infrastructure: an Inbox for chaos and an Archive for retirement.

```
~/system/                        (or wherever the root lives)
├── README.md                    The constitution (you are reading it)
├── INDEX.md                     How to navigate this system
│
│   ── THE COGNITIVE LAYER ──
│
├── intents/                     What am I trying to do or become?
│   └── CONTEXT.md               Goals, experiments, hypotheses, directions
│
├── knowledge/                   What do I currently believe?
│   └── CONTEXT.md               Notes, models, references, summaries
│
├── skills/                      What can this system do repeatedly?
│   └── CONTEXT.md               Each skill = folder with contract
│
├── agents/                      Who acts? (add when needed)
│   └── CONTEXT.md               Bounded roles with scope and authority
│
├── workflows/                   What happens over time?
│   └── CONTEXT.md               Sequences, schedules, rituals, pipelines
│
├── artifacts/                   What actually happened?
│   └── CONTEXT.md               Logs, outputs, transcripts, traces
│
│   ── THE WORKSPACE LAYER ──
│
├── [domain-1]/                  e.g., "work" — professional projects
│   ├── CONTEXT.md               Defines boundary, permissions, scope
│   └── [projects and areas]
│
├── [domain-2]/                  e.g., "creative" — creative practice
│   ├── CONTEXT.md
│   └── ...
│
├── [domain-3]/                  e.g., "personal" — life admin
│   ├── CONTEXT.md
│   └── ...
│
│   ── LIFECYCLE INFRASTRUCTURE ──
│
├── inbox/                       Unprocessed inputs (guilt-free landing zone)
│   └── CONTEXT.md
│
└── archive/                     Retired material, organized by time
    ├── CONTEXT.md
    └── [year]/
```

### How the Two Layers Work Together

The cognitive layer answers universal questions: what do I want? what do I know? what
can I do? These are cross-domain — a single intent might span company work and personal
growth. A piece of knowledge might serve both creative and professional purposes.

The workspace layer is where you actually DO things, within bounded contexts. Product
roadmaps live in the work workspace. Personal tax documents live in the
personal workspace. Each workspace has its own confidentiality boundary.

**The rule**: If something is *about action within a specific domain*, it lives in the
workspace. If something is *about thinking across domains*, it lives in the cognitive
layer. A product spec is workspace. Your vision for what computing should become
is an intent.

**Cross-referencing**: Use the `related:` field in CONTEXT.md frontmatter to link across
layers. An intent can point to the workspace projects that embody it. A piece of knowledge
can reference the workspace where it's applied.

### What Each Cognitive Directory Holds

**intents/** — "What am I trying to do?"
Goals, experiments, hypotheses, questions, directions. These drive execution but are not
themselves executable. They are your aspirational layer. They can be wrong, they can
change, they can be abandoned. That's fine — intents are alive.

**knowledge/** — "What do I currently believe?"
Notes, models, references, summaries. Knowledge can be wrong. It is versioned, not
canonized. When you learn something new that contradicts old knowledge, update it. This
is your epistemic layer — what you think is true right now.

**skills/** — "What can this system do repeatedly?"
Each skill is a folder with a declared interface. A README.md explaining what it does.
A contract (inputs, outputs, permissions, side effects). Execution scripts if applicable.
Evolving notes. Skills are callable, inspectable, composable, and removable.

**agents/** — "Who acts?"
Agent definitions: scope, authority, constraints. Agents are roles, not personalities.
They use skills, they don't contain them. This is where you define what AI agents (and
human collaborators) can do in your system.

**workflows/** — "What happens over time?"
Sequences, schedules, rituals, pipelines. This is where cognition becomes temporal.
Weekly review processes, automated pipelines, creative rituals — anything that unfolds
across time rather than happening in a single moment.

**artifacts/** — "What actually happened?"
Logs, outputs, transcripts, traces. This is the ground truth layer. When you need to
know what actually occurred (as opposed to what you intended), this is where you look.

## The CONTEXT.md Convention

Every significant directory gets a CONTEXT.md. It uses YAML frontmatter for machines
and prose for humans. This is the soul of the system — it makes every folder
self-documenting.

Read `references/context-template.md` for the full template and field definitions.

Key frontmatter fields:
- `purpose`: What this space is for (one sentence)
- `status`: in-formation | active | on-hold | archived | evergreen
- `owner`: Who is responsible
- `agent_permissions`: read | suggest | organize | full
- `sensitivity`: public | internal | private | confidential
- `last_reviewed`: ISO date
- `related`: Links to related directories
- `tags`: Keywords for discovery

The status field reflects the lifecycle: `in-formation` for things still taking shape,
`active` for things in use, `on-hold` for things paused but alive, `archived` for things
retired, `evergreen` for ongoing areas with no end date.

## How This Skill Operates

### Orientation First — Every Time

Before doing ANYTHING else in a session, orient the inhabitant. The person using
this system is not a power user being dropped into a terminal — they are someone
inhabiting a computing environment that should feel like home. Lights on when you
walk in the room.

**Every session begins with:**

1. **Take the pulse.** Run `scripts/habitat_pulse.py` against the habitat root.
   Show the current state: what's active, what's empty, what's stale, what's
   in the inbox. This is the "where am I right now" moment.

2. **Name where we are.** Say the habitat root path plainly. Confirm what's
   mounted, what's accessible. No assumptions.

3. **Show what changed.** If there's git history, show what's new since the last
   session. If not, show recent file activity from the pulse.

4. **Ask what they want to do.** Don't assume. The habitat supports many modes:
   sorting, auditing, evolving, creating, archiving, exploring. Let the person
   choose their entry point.

**Why this matters:** The inhabitant said it clearly — "you gotta make sure I am
set up in the right orientation." This is not a preference. It is constitutional.
Consent requires awareness. You cannot consent to action in a space you don't
understand. Orientation IS the first act of respect.

**For novice inhabitants:** Never use placeholder paths like `/path/to/habitat`.
Never assume they know which directory they're in. Give exact commands. Verify
each step. One command at a time, with what-to-expect after each one. The goal
is that the person always knows exactly where they are.

### Setting Up a New Habitat

When helping someone build from scratch:

1. **Understand their life.** What are the major domains they operate in? What's the
   nature of their work — building a company, creative practice, freelancing? What needs
   clear boundaries? Ask naturally, not with jargon.

2. **Identify the cognitive needs.** Do they have explicit goals (intents)? A body of
   accumulated knowledge? Existing skills or workflows? Or are they starting fresh?
   Most people starting out will have workspace domains but thin cognitive layers —
   that's fine. The cognitive layer grows organically.

3. **Design the structure.** Propose the full shape: which workspace domains, which
   cognitive directories to start with (you don't need all six on day one), and the
   lifecycle infrastructure. Walk through each piece and explain why it exists.

4. **Get consent and generate.** Present the plan. Get explicit approval. Then create
   the folder structure, all CONTEXT.md files, and the root README.md and INDEX.md.
   Use `scripts/generate_habitat.py` with a JSON config.

5. **Seed the intents.** A habitat born with an empty intents/ folder feels dead.
   Before finishing setup, help the person articulate at least one real intent — the
   thing that makes all their domains cohere. Ask: "What's the bigger thing you're
   working toward that spans across all of this?" Write it down as the first file in
   intents/. It doesn't have to be polished — intents are in-formation by nature.
   This single seed makes the entire system feel alive from day one.

6. **Teach the system.** Walk through: how to decide where something goes (workspace
   vs. cognitive), the naming conventions, the Inbox workflow, and how CONTEXT.md
   files stay alive. Keep it conversational.

7. **Address macOS integration.** The habitat doesn't replace ~/Desktop, ~/Downloads,
   or ~/Documents — those are OS-level defaults that aren't going away. Help the
   person decide how they coexist. Common patterns: treat ~/Downloads as a secondary
   inbox (sort from there into habitat/inbox/ or directly into workspaces), keep
   ~/Desktop clean (nothing lives there permanently), and place the habitat root
   inside ~/Documents if they want iCloud sync or as a standalone ~/system if they
   want it separate. Discuss cloud sync boundaries — some workspace domains (like
   confidential company work) may need to stay off iCloud.

Read `references/structure-guide.md` for the full design methodology and common patterns.

### Sorting Files

When helping sort files into an existing habitat:

1. **Orient first.** Read the README.md and INDEX.md at the root. Read CONTEXT.md files
   in the relevant workspaces. Understand the system before proposing placements.

2. **Analyze the files.** Look at names, types, dates, and content if accessible.
   For each file, determine: is this workspace material (domain-specific action) or
   cognitive material (cross-domain thinking)?

3. **Propose placements with reasoning.** Format clearly:
   ```
   product-roadmap-2026.md → work/product/
     (Active working document — executable proximity to other product files)

   what-computing-should-become.md → intents/
     (Cross-domain aspiration — this drives work across multiple domains)

   thai-curry-recipe.md → personal/cooking/
     (Personal reference material)
   ```

4. **Never move without consent.** Full plan first, approval second, execution third.

### Auditing System Health

When checking an existing habitat:

1. **Read all CONTEXT.md files** and check `last_reviewed` dates.
2. **Flag stale contexts** — anything not reviewed in 3+ months.
3. **Check the Inbox** — more than ~20 items suggests a sorting session.
4. **Look for structural drift** — folders that don't match their CONTEXT.md, domains
   that have grown unwieldy, cognitive directories that are empty or overfull.
5. **Check lifecycle** — any `in-formation` items that have been that way for months?
   Any `active` items that seem dormant? Propose status updates.
6. **Produce a health report** with specific, actionable suggestions.

### Evolving the System

When someone's life has changed:

1. **Listen first.** What changed? New project, new job, new direction, ended project?
2. **Map to structure.** Does this mean a new workspace domain? A new intent? Archiving
   an entire section? Splitting a workspace that grew too large?
3. **Propose changes.** Show current vs. proposed structure side by side.
4. **Execute with care.** Archive retired material with proper CONTEXT.md updates (add
   a "What Happened" section). Create new spaces with fresh CONTEXT.md files. Update
   the root INDEX.md.

### Promotion and Decay

The lifecycle principle from the constitution. Read `references/lifecycle.md` for detail.

Key patterns:
- **Inbox → Workspace**: Unsorted file finds its domain home
- **Note → Knowledge**: A rough note gets refined into something you believe
- **Knowledge → Skill**: A repeated pattern becomes a formalized capability
- **Skill → Archive**: A capability you no longer need gets retired
- **Intent → Archive**: A goal achieved or abandoned gets archived with context
- **Active → On-hold → Archive**: The natural lifecycle of projects

## Naming Conventions

- **Directories**: lowercase-with-hyphens (`product-roadmap`, `tax-2025`)
  Top-level workspace domains may use the natural name (`work`, `creative`)
- **Files**: descriptive, lowercase-with-hyphens, dates when temporal
  (`board-deck-2026-q1.pptx`, `user-research-summary.md`)
- **Date format**: YYYY-MM-DD (sorts chronologically, unambiguous)
- **Agent-created files**: `_agent` suffix before extension (`summary_agent.md`)
- **Avoid**: `v1`/`v2`/`final`, abbreviations, generic names (`misc`, `stuff`, `temp`)
- **Depth**: Maximum 3 levels (domain/category/file). If deeper, restructure.

## For AI Agents Entering a Habitat

If you are an AI agent operating inside a habitat:

1. **Read README.md** at the root — this is the constitution.
2. **Read INDEX.md** — this is your map.
3. **Read the CONTEXT.md** of any directory before operating in it.
4. **Respect `agent_permissions`** — `read` is the default. Ask before exceeding.
5. **Respect `sensitivity`** — `confidential` means extra caution.
6. **Mark your work** — use `_agent` naming and `created_by: agent` in frontmatter.
7. **When unsure, ask.** Consent-first is constitutional.

## Reference Files

- `references/context-template.md` — Full CONTEXT.md template with field explanations
- `references/structure-guide.md` — Design methodology and common patterns
- `references/habitat-files.md` — Templates for root meta files (README, INDEX, AGENTS)
- `references/lifecycle.md` — The promotion/decay model for artifact lifecycle
- `references/lineage.md` — The tradition this system belongs to: Engelbart, Kay, Victor, and the path to Web 4.0
