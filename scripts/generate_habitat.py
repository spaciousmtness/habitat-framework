#!/usr/bin/env python3
"""
Generate a habitat folder structure with the constitutional two-layer model.

Usage:
    python generate_habitat.py <root_path> <config_json_or_file>

Config JSON structure:
{
    "owner": "your-name",
    "habitat_name": "system",
    "cognitive": ["intents", "knowledge", "skills", "agents", "workflows", "artifacts"],
    "workspaces": [
        {
            "name": "work",
            "purpose": "All company work — product, operations, fundraising",
            "status": "active",
            "sensitivity": "confidential",
            "agent_permissions": "suggest",
            "tags": ["company", "work"],
            "description": "Everything related to your company work.",
            "what_lives_here": "Product, operations, and fundraising materials.",
            "subfolders": ["product", "operations", "fundraising"]
        }
    ],
    "include_inbox": true,
    "include_archive": true
}
"""

import json
import os
import sys
from datetime import date


TODAY = date.today().isoformat()

# ─── Cognitive directory metadata ───────────────────────────────────────────

COGNITIVE_META = {
    "intents": {
        "purpose": "Goals, experiments, hypotheses, and directions",
        "description": (
            "What am I trying to do or become? This is the aspirational layer. "
            "Intents drive execution but are not themselves executable. They can "
            "be wrong, they can change, they can be abandoned."
        ),
        "what_lives_here": (
            "Big-picture goals, experimental directions, hypotheses about the "
            "future, questions worth pursuing, and aspirations that span across "
            "workspace domains."
        ),
        "tags": ["goals", "vision", "experiments", "direction"],
    },
    "knowledge": {
        "purpose": "Notes, models, references, and things believed to be true",
        "description": (
            "What do I currently believe? Knowledge can be wrong — it is versioned, "
            "not canonized. When you learn something that contradicts old knowledge, "
            "update it. This is your epistemic layer."
        ),
        "what_lives_here": (
            "Notes, mental models, reference material, research summaries, and "
            "accumulated understanding. Things you consult and trust (for now)."
        ),
        "tags": ["notes", "reference", "research", "models"],
    },
    "skills": {
        "purpose": "Repeatable capabilities with declared interfaces",
        "description": (
            "What can this system do repeatedly? Each skill is a folder with a "
            "contract: a README explaining what it does, defined inputs and outputs, "
            "permissions, and side effects. Skills are callable, inspectable, "
            "composable, and removable."
        ),
        "what_lives_here": (
            "Each subfolder is a skill with: README.md (what it does), contract "
            "(inputs/outputs/permissions), execution scripts, and evolving notes."
        ),
        "tags": ["skills", "capabilities", "tools", "processes"],
    },
    "agents": {
        "purpose": "Bounded actors with defined scope and authority",
        "description": (
            "Who acts? Agents are roles, not personalities. They are defined by "
            "scope, authority, and constraints. They use skills but don't contain "
            "them. This includes both AI agents and human collaborator roles."
        ),
        "what_lives_here": (
            "Agent definitions, role descriptions, scope and authority declarations, "
            "and constraint specifications."
        ),
        "tags": ["agents", "roles", "authority", "ai"],
    },
    "workflows": {
        "purpose": "Orchestrations that unfold over time",
        "description": (
            "What happens over time? This is where cognition becomes temporal. "
            "Weekly reviews, release cycles, creative rituals, automated pipelines — "
            "anything that unfolds across time rather than happening in a single moment."
        ),
        "what_lives_here": (
            "Process descriptions, schedules, ritual definitions, pipeline configs, "
            "and temporal orchestration plans."
        ),
        "tags": ["workflows", "rituals", "schedules", "pipelines"],
    },
    "artifacts": {
        "purpose": "Ground truth — logs, outputs, transcripts, traces",
        "description": (
            "What actually happened? When you need to know what occurred (as opposed "
            "to what you intended), this is where you look. The ground truth layer."
        ),
        "what_lives_here": (
            "Execution logs, meeting transcripts, decision records, output files, "
            "and traces of completed work."
        ),
        "tags": ["logs", "outputs", "transcripts", "history"],
    },
}


def make_context_md(name, purpose, status, owner, agent_perms, sensitivity,
                    tags, description, what_lives_here, conventions=None,
                    notes=None, related=None):
    """Generate a CONTEXT.md file."""
    lines = [
        "---",
        f"purpose: {purpose}",
        f"status: {status}",
        f"owner: {owner}",
        f"agent_permissions: {agent_perms}",
        f"sensitivity: {sensitivity}",
        f"last_reviewed: {TODAY}",
    ]
    if related:
        lines.append("related:")
        for r in related:
            lines.append(f"  - {r}")
    if tags:
        lines.append("tags:")
        for t in tags:
            lines.append(f"  - {t}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {name}")
    lines.append("")
    lines.append(description)
    lines.append("")
    lines.append("## What Lives Here")
    lines.append("")
    lines.append(what_lives_here)
    lines.append("")
    lines.append("## Conventions")
    lines.append("")
    lines.append(conventions or "[Define folder-specific patterns as they emerge.]")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append(notes or "[Add context, history, or decisions as they arise.]")
    lines.append("")
    return "\n".join(lines)


def make_readme(owner, config):
    """Generate the root README.md (constitution)."""
    workspaces = config.get("workspaces", [])
    cognitive = config.get("cognitive", [])

    ws_table = "\n".join(
        f"| {w['name']}/ | {w.get('purpose', 'TBD')} | {w.get('sensitivity', 'private')} |"
        for w in workspaces
    )

    cog_table = "\n".join(
        f"| {c}/ | {COGNITIVE_META[c]['purpose']} |"
        for c in cognitive if c in COGNITIVE_META
    )

    return f"""# {owner}'s Habitat

An operational memory substrate — a computing environment where intent, execution,
and outcomes remain distinguishable over time.

## The Structure

**Cognitive Layer** — cross-domain directories organized by the question they answer:

| Directory | What Lives Here |
|-----------|-----------------|
{cog_table}

**Workspace Layer** — bounded domains where work happens:

| Workspace | Purpose | Sensitivity |
|-----------|---------|-------------|
{ws_table}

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
directory before operating in it. Respect `agent_permissions` in each CONTEXT.md.
Default is read-only. Mark your work with `_agent` suffix. When unsure, ask.

## Conventions

- Naming: lowercase-with-hyphens
- Dates: YYYY-MM-DD
- Agent files: `_agent` suffix before extension
- Max depth: 3 levels (domain/category/file)
"""


def make_index(owner, config):
    """Generate the root INDEX.md (navigation map)."""
    cognitive = config.get("cognitive", [])
    workspaces = config.get("workspaces", [])

    cog_lines = "\n".join(
        f"- **{c}/** — {COGNITIVE_META[c]['purpose']}"
        for c in cognitive if c in COGNITIVE_META
    )

    ws_lines = "\n".join(
        f"- **{w['name']}/** — {w.get('purpose', 'TBD')} (sensitivity: {w.get('sensitivity', 'private')})"
        for w in workspaces
    )

    return f"""# Habitat Index

Quick reference for navigating this system. For philosophy and principles, see README.md.

## Cognitive Layer

{cog_lines}

## Workspaces

{ws_lines}

## Lifecycle

- **inbox/** — Unsorted incoming files
- **archive/** — Retired material by year

## Recent Activity

- {TODAY}: Initial habitat setup
"""


def create_habitat(root_path, config):
    """Create the full habitat structure."""
    owner = config.get("owner", "owner")
    created = []

    os.makedirs(root_path, exist_ok=True)
    created.append(root_path)

    # Root README.md
    readme_path = os.path.join(root_path, "README.md")
    with open(readme_path, "w") as f:
        f.write(make_readme(owner, config))
    created.append(readme_path)

    # Root INDEX.md
    index_path = os.path.join(root_path, "INDEX.md")
    with open(index_path, "w") as f:
        f.write(make_index(owner, config))
    created.append(index_path)

    # Cognitive directories
    for cog_name in config.get("cognitive", []):
        if cog_name not in COGNITIVE_META:
            continue
        meta = COGNITIVE_META[cog_name]
        cog_path = os.path.join(root_path, cog_name)
        os.makedirs(cog_path, exist_ok=True)
        created.append(cog_path)

        ctx = make_context_md(
            name=cog_name,
            purpose=meta["purpose"],
            status="active",
            owner=owner,
            agent_perms="read",
            sensitivity="internal",
            tags=meta["tags"],
            description=meta["description"],
            what_lives_here=meta["what_lives_here"],
        )
        ctx_path = os.path.join(cog_path, "CONTEXT.md")
        with open(ctx_path, "w") as f:
            f.write(ctx)
        created.append(ctx_path)

    # Workspace domains
    for ws in config.get("workspaces", []):
        ws_path = os.path.join(root_path, ws["name"])
        os.makedirs(ws_path, exist_ok=True)
        created.append(ws_path)

        ctx = make_context_md(
            name=ws["name"],
            purpose=ws.get("purpose", "TBD"),
            status=ws.get("status", "active"),
            owner=owner,
            agent_perms=ws.get("agent_permissions", "read"),
            sensitivity=ws.get("sensitivity", "private"),
            tags=ws.get("tags", []),
            description=ws.get("description", f"Workspace for {ws['name']}."),
            what_lives_here=ws.get("what_lives_here", "[Describe contents.]"),
            conventions=ws.get("conventions"),
            notes=ws.get("notes"),
        )
        ctx_path = os.path.join(ws_path, "CONTEXT.md")
        with open(ctx_path, "w") as f:
            f.write(ctx)
        created.append(ctx_path)

        # Subfolders within workspace
        for sub_name in ws.get("subfolders", []):
            if isinstance(sub_name, str):
                sub_path = os.path.join(ws_path, sub_name)
                os.makedirs(sub_path, exist_ok=True)
                created.append(sub_path)
            elif isinstance(sub_name, dict):
                sub_path = os.path.join(ws_path, sub_name["name"])
                os.makedirs(sub_path, exist_ok=True)
                created.append(sub_path)
                sub_ctx = make_context_md(
                    name=sub_name["name"],
                    purpose=sub_name.get("purpose", "TBD"),
                    status=sub_name.get("status", "active"),
                    owner=owner,
                    agent_perms=sub_name.get("agent_permissions",
                                             ws.get("agent_permissions", "read")),
                    sensitivity=sub_name.get("sensitivity",
                                             ws.get("sensitivity", "private")),
                    tags=sub_name.get("tags", []),
                    description=sub_name.get("description", f"Subfolder for {sub_name['name']}."),
                    what_lives_here=sub_name.get("what_lives_here", "[Describe contents.]"),
                )
                sub_ctx_path = os.path.join(sub_path, "CONTEXT.md")
                with open(sub_ctx_path, "w") as f:
                    f.write(sub_ctx)
                created.append(sub_ctx_path)

    # Inbox
    if config.get("include_inbox", True):
        inbox_path = os.path.join(root_path, "inbox")
        os.makedirs(inbox_path, exist_ok=True)
        ctx = make_context_md(
            name="inbox",
            purpose="Landing zone for unsorted files",
            status="active",
            owner=owner,
            agent_perms="organize",
            sensitivity="varies",
            tags=["inbox", "unsorted", "temporary"],
            description=(
                "The guilt-free landing zone. Files arrive here and get sorted later."
            ),
            what_lives_here=(
                "Anything not yet sorted — downloads, screenshots, quick saves, "
                "email attachments. No conventions needed here."
            ),
            notes=(
                "Sort weekly or when count exceeds ~20 items. Agents with 'organize' "
                "permission can propose sorting plans."
            ),
        )
        ctx_path = os.path.join(inbox_path, "CONTEXT.md")
        with open(ctx_path, "w") as f:
            f.write(ctx)
        created.extend([inbox_path, ctx_path])

    # Archive
    if config.get("include_archive", True):
        archive_path = os.path.join(root_path, "archive")
        os.makedirs(archive_path, exist_ok=True)
        year_path = os.path.join(archive_path, str(date.today().year))
        os.makedirs(year_path, exist_ok=True)
        ctx = make_context_md(
            name="archive",
            purpose="Retired material, preserved with context",
            status="archive",
            owner=owner,
            agent_perms="read",
            sensitivity="varies",
            tags=["archive", "completed", "history"],
            description=(
                "Where finished projects and past work come to rest. Organized by year."
            ),
            what_lives_here=(
                "Completed projects, old documents, and retired work — each with a "
                "CONTEXT.md explaining what happened and why it matters."
            ),
            conventions=(
                "Organize by year, then by project name. Always include a CONTEXT.md "
                "with a 'What Happened' section when archiving."
            ),
            notes=(
                "Good archiving preserves why something mattered. Don't just dump "
                "files here — add context."
            ),
        )
        ctx_path = os.path.join(archive_path, "CONTEXT.md")
        with open(ctx_path, "w") as f:
            f.write(ctx)
        created.extend([archive_path, year_path, ctx_path])

    return created


def main():
    if len(sys.argv) < 3:
        print("Usage: generate_habitat.py <root_path> <config_json_or_file>")
        print()
        print("  root_path:           Where to create the habitat")
        print("  config_json_or_file: JSON string or path to JSON config file")
        sys.exit(1)

    root_path = sys.argv[1]
    config_arg = sys.argv[2]

    if os.path.isfile(config_arg):
        with open(config_arg) as f:
            config = json.load(f)
    else:
        config = json.loads(config_arg)

    owner = config.get("owner", "owner")
    cognitive = config.get("cognitive", [])
    workspaces = [w["name"] for w in config.get("workspaces", [])]

    print(f"Generating habitat at: {root_path}")
    print(f"Owner: {owner}")
    print(f"Cognitive layer: {', '.join(cognitive)}")
    print(f"Workspaces: {', '.join(workspaces)}")
    print()

    created = create_habitat(root_path, config)

    print(f"Created {len(created)} files and folders:")
    for item in sorted(created):
        rel = os.path.relpath(item, root_path)
        is_file = os.path.isfile(item)
        icon = "  📄" if is_file else "📁"
        print(f"  {icon} {rel}")

    print()
    print("Habitat generated successfully.")


if __name__ == "__main__":
    main()
