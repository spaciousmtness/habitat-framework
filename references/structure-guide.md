# Structure Design Guide

How to design a habitat for someone's computing environment. This is the deeper
methodology behind the "Setting Up a New Habitat" section in SKILL.md.

## The Design Conversation

You can't design a good structure without understanding the person's life. Here's
how to approach it.

### Step 1: Discover Workspace Domains

Ask naturally: "What are the main things you use your computer for? Think about the
different hats you wear."

Listen for natural groupings. Common patterns:

- **Company builder**: company, creative, personal
- **Freelancer**: clients, personal-projects, admin, personal
- **Student**: school, work, personal, projects
- **Creative professional**: client-work, studio, life
- **Multi-hat**: day-job, side-project, creative, personal

Aim for 2-5 workspace domains. Fewer than 2 means things are being mixed that
shouldn't be. More than 5 means some should be nested.

### Step 2: Identify Cognitive Needs

Most people starting out won't have explicit cognitive directories. That's fine.
But ask about what drives their work:

- "Do you have big-picture goals you're working toward?" → intents/
- "Do you keep notes or references you consult regularly?" → knowledge/
- "Do you have repeatable processes or tools?" → skills/
- "Do you work with AI agents or collaborators who need defined roles?" → agents/
- "Do you have regular routines or pipelines?" → workflows/
- "Do you want to keep logs of what you've done?" → artifacts/

Start with what's natural. Most people begin with intents/ and knowledge/ and
add the others as the system matures.

### Step 3: Identify Boundaries

Some boundaries are practical (company IP stays local), emotional (journal separate
from work), or legal (tax documents separate from general files). Ask:

- "Is there anything that absolutely needs to stay separate?"
- "Any security concerns — files that shouldn't sync to certain places?"
- "Anything currently mixed together that you wish wasn't?"

### Step 4: Design the Structure

Propose the full shape. Walk through each element:

```
Here's what I'm thinking for your habitat:

~/system/
├── README.md                  The constitution
├── INDEX.md                   Quick navigation

├── intents/                   Your goals and directions
├── knowledge/                 Notes and references you trust
├── skills/                    Your repeatable capabilities
├── artifacts/                 Logs and outputs

├── work/                      Company work (confidential)
│   ├── product/
│   ├── operations/
│   └── fundraising/
├── creative/                  Creative practice (private)
│   ├── writing/
│   └── design/
├── personal/                  Life admin (private)
│   ├── health/
│   └── finance/

├── inbox/                     Landing zone for unsorted files
└── archive/                   Retired work, by year
```

Explain the reasoning for each element. Don't just show the tree — walk through
why each directory exists and what question it answers.

### Step 5: Get Consent and Refine

Present the structure and ask: "Does this feel right?"

Common adjustments:
- Renaming domains ("studio" instead of "creative")
- Adding or removing cognitive directories
- Adjusting nesting within workspaces
- Adding domain-specific subfolders

### Step 6: Choose the Root Location

Options:
- **~/system/** — Dedicated folder, clean separation from OS defaults
- **~/Documents/system/** — Inside Documents (works well with iCloud sync)
- **~/habitat/** — Simple, visible
- **A custom name** — Let the person name their own space

For macOS + iCloud users: `~/Documents/` syncs automatically, which is convenient
but may not be appropriate for confidential company files. Discuss this — some
domains might need to stay off cloud sync.

### Step 7: Generate

Once approved:
1. Create all folders
2. Generate CONTEXT.md for each significant directory
3. Generate README.md (constitution) and INDEX.md (navigation map)
4. If there are existing files to migrate, propose a migration plan

Use `scripts/generate_habitat.py` with a JSON config.

## The Workspace vs. Cognitive Decision

When someone asks "where does this go?", the key question is:

**Is this about action within a specific domain?** → Workspace.
A product roadmap for your company → `work/product/`
Tax receipts → `personal/finance/`
A client deliverable → `clients/acme/`

**Is this about thinking that spans domains?** → Cognitive layer.
Your vision for the future of computing → `intents/`
A mental model of how startups work → `knowledge/`
A weekly review process → `workflows/`

**Is it unclear?** → Inbox. Sort it later.

The most common mistake is overthinking. Most files clearly belong in a workspace
domain. The cognitive layer is smaller and grows organically over time.

## Common Patterns

### The Startup Founder

```
system/
├── intents/                     Vision, experiments, hypotheses
├── knowledge/                   Market research, technical notes
├── skills/                      Repeatable processes
├── workflows/                   Weekly reviews, release cycles
├── artifacts/                   Board meeting notes, decisions log

├── [company-name]/              Confidential company work
│   ├── product/
│   ├── engineering/
│   ├── operations/
│   └── fundraising/
├── creative/                    Side projects, writing
├── personal/                    Health, finance, relationships

├── inbox/
└── archive/
```

### The Creative Professional

```
system/
├── intents/                     Creative directions, project ideas
├── knowledge/                   Craft notes, inspiration, research
├── skills/                      Tools, techniques, processes
├── artifacts/                   Portfolio pieces, project archives

├── client-work/                 Client projects (by client)
├── studio/                      Personal creative work
├── business/                    Invoicing, marketing, legal
├── personal/                    Life admin

├── inbox/
└── archive/
```

### The Minimal Start

For someone overwhelmed by the full structure:

```
system/
├── README.md
├── INDEX.md
├── intents/                     Just your top 3 goals
├── knowledge/                   Start dumping notes here

├── [primary-workspace]/         Your main domain
├── personal/                    Everything else

├── inbox/                       The landing zone
└── archive/
```

Start with this. Add cognitive directories and workspace domains as they become
natural. The system grows with you.

## Migration Strategy

When someone has existing files:

1. **Don't try to sort everything at once.** Move things in waves.
2. **Start with the obvious.** Files that clearly belong in one domain.
3. **Use the Inbox.** Anything ambiguous goes there for later sorting.
4. **Keep the old structure temporarily.** Rename old folders with `_old-` prefix.
5. **Archive completed projects.** Old project folders go to archive/ with CONTEXT.md.

## Common Pitfalls

**Over-engineering**: If it takes more than 5 seconds to decide where a file goes,
the system is too complex. Simplify.

**Empty cognitive layer**: Don't force it. If you don't have explicit intents or
knowledge notes yet, don't create empty directories. Add them when you need them.

**Trying to be perfect**: The Inbox exists because perfection is paralyzing.

**Too many workspace domains**: More than 5 top-level domains — consider nesting.

**Ignoring the Archive**: Old files accumulate. Archive with context, or the system
gets cluttered.

**Forgetting to update CONTEXT.md**: A stale CONTEXT.md is misleading. Build the
habit of updating on major changes. The audit function catches what you miss.
