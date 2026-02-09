# The Lifecycle: Promotion and Decay

Nothing in a habitat is static. Every artifact is somewhere in a lifecycle — being
formed, being used, or being retired. Understanding this lifecycle is what separates
a living system from a filing cabinet.

## The Three States

Every artifact (file, folder, project, skill) exists in one of three fundamental states:

**In Formation** — Taking shape. Drafts, experiments, rough notes, early-stage projects.
Not yet reliable, not yet complete, but alive with potential. Don't judge things in
formation — they're supposed to be messy.

**In Use** — Active, relied upon, referenced, executed. This is the productive state.
Documents being updated, skills being called, knowledge being applied, projects being
worked on.

**Retired** — Done. Either completed successfully, abandoned deliberately, or superseded
by something better. Retired doesn't mean deleted — it means preserved with context in
the archive.

## Promotion Paths

Artifacts naturally promote from lower to higher levels of formalization:

```
inbox → workspace file     A downloaded PDF finds its domain home
rough note → knowledge     A scattered thought becomes something you believe
knowledge → skill          A repeated pattern becomes a formalized capability
experiment → workflow      A one-off process becomes a repeatable sequence
question → intent          A curiosity becomes a direction you're pursuing
```

**Promotion is not automatic.** It happens when you (or an agent with permission)
recognize that something has graduated. A note becomes knowledge when you've verified
it and trust it. A pattern becomes a skill when you've formalized its interface.

**How to promote**: Move or copy the artifact to its new home. Update both CONTEXT.md
files (the source and destination). If the artifact has evolved significantly, rewrite
it in its new form rather than just moving the old file.

## Decay Paths

Things also naturally decay — and that's healthy:

```
active → on-hold           You're not working on this right now
on-hold → archived         It's been on hold long enough; let it rest
skill → archived           You no longer need this capability
intent → archived          Goal achieved or abandoned
in-formation → deleted     Some experiments don't pan out; that's fine
```

**Decay is not failure.** Archiving a project that didn't work out is a sign of a
healthy system. The alternative — keeping dead projects in active directories — is
what creates the mess people are trying to escape.

**How to decay**: Update the `status` in CONTEXT.md. If archiving, move to
`archive/[year]/` and add a "What Happened" section to the CONTEXT.md explaining
what this was and why it's done.

## Supersession

Sometimes a new version replaces an old one. The old version isn't deleted — it's
superseded:

- A new product roadmap supersedes the old one
- An updated knowledge note replaces an outdated belief
- A v2 workflow replaces a v1

**How to handle supersession**: Keep the old artifact with a note in its frontmatter:
`superseded_by: path/to/new-version.md`. The new version can reference the old one
with `supersedes: path/to/old-version.md`. This preserves the chain of reasoning.

For minor updates, simply edit the file in place — not everything needs version
preservation. Reserve supersession for significant changes where the old version
has independent value (e.g., you might want to understand what you used to believe).

## The Inbox as Formation Zone

The Inbox is special: it's a space where nothing is expected to be organized. It's
the formation zone for the entire habitat. Files arrive here and their status is
implicitly "in formation" — they haven't found their home yet.

A healthy Inbox cycle:
1. Files arrive (downloads, attachments, quick saves, screenshots)
2. Periodically (weekly, or when it feels full), sort through
3. Each file either gets promoted (moved to its proper home) or deleted
4. The Inbox returns to empty or near-empty

Agents with `organize` permission on the Inbox can propose sorting plans, but should
never auto-sort without consent.

## Lifecycle Signals in CONTEXT.md

The `status` field is the primary lifecycle signal:

| Status | Meaning | Action |
|--------|---------|--------|
| `in-formation` | Taking shape, not yet reliable | Review periodically, nurture or prune |
| `active` | In use, being updated | The healthy default for working material |
| `on-hold` | Paused but may resume | Review quarterly — promote back to active or archive |
| `archived` | Retired, preserved for reference | Add "What Happened" context, move to archive/ |
| `evergreen` | Ongoing, no end date | Review periodically to confirm still relevant |

## The Audit Cycle

Lifecycle health requires periodic attention. The audit function checks:

1. **Stale `in-formation`**: Anything in formation for 3+ months — either promote or prune
2. **Dormant `active`**: Active items not touched in 2+ months — should they be on-hold?
3. **Lingering `on-hold`**: On-hold for 6+ months — time to archive?
4. **Outdated `last_reviewed`**: CONTEXT.md not reviewed in 3+ months — still accurate?
5. **Overgrown Inbox**: More than ~20 items — time for a sorting session

These thresholds are guidelines, not laws. The point is to keep the system alive by
noticing when things have silently changed state without being updated.
