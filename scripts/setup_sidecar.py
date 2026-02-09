#!/usr/bin/env python3
"""
Generate a confidential sidecar workspace — a local-only companion to your habitat.

A sidecar is a workspace that uses habitat conventions (CONTEXT.md, naming,
structure) but stays completely outside of git and cloud sync. Use it for
any domain where confidentiality requires air-gapping from version control.

Usage:
    python setup_sidecar.py <destination> <config_json_or_file>

Example:
    python setup_sidecar.py ~/Desktop/my-workspace '{
        "name": "my-workspace",
        "owner": "me",
        "purpose": "Confidential project work",
        "domains": [
            {"name": "research", "purpose": "Research and analysis", "subfolders": ["notes", "references"]},
            {"name": "deliverables", "purpose": "Finished outputs", "subfolders": ["reports", "presentations"]}
        ],
        "include_archive": true,
        "include_cloud_staging": true,
        "cloud_service": "google-drive"
    }'

The config is intentionally minimal. The sidecar knows its shape but
not your secrets. Folder names describe function, not content.
"""

import json
import os
import sys
from datetime import date

TODAY = date.today().isoformat()


def write_file(path, content):
    """Write content to a file, creating directories as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def make_context(name, purpose, owner, tags=None, notes=None):
    """Generate a CONTEXT.md for a sidecar directory."""
    tag_lines = ""
    if tags:
        tag_lines = "tags:\n" + "\n".join(f"  - {t}" for t in tags)

    return f"""---
purpose: {purpose}
status: active
owner: {owner}
agent_permissions: suggest
sensitivity: confidential
last_reviewed: {TODAY}
{tag_lines}
---

# {name.replace('-', ' ').title()}

{purpose}

{notes or ''}
""".strip() + "\n"


def create_sidecar(root, config):
    """Create the full sidecar structure from config."""
    owner = config.get("owner", "owner")
    name = config.get("name", os.path.basename(root))
    purpose = config.get("purpose", "Confidential workspace")
    created = []

    os.makedirs(root, exist_ok=True)
    created.append(root)

    # Root CONTEXT.md
    root_context = make_context(
        name=name,
        purpose=f"{purpose} — LOCAL ONLY",
        owner=owner,
        tags=["confidential", "local-only"],
        notes=f"""This folder lives outside of git and cloud sync.
Nothing here leaves this machine without explicit consent.

## Security Rules

- Never committed to git
- Never synced to cloud services without explicit action
- Agent permissions: suggest only
- When in doubt, it stays here"""
    )
    write_file(os.path.join(root, "CONTEXT.md"), root_context)
    created.append(os.path.join(root, "CONTEXT.md"))

    # Domain folders
    for domain in config.get("domains", []):
        domain_name = domain["name"]
        domain_path = os.path.join(root, domain_name)
        os.makedirs(domain_path, exist_ok=True)
        created.append(domain_path)

        ctx = make_context(
            name=domain_name,
            purpose=domain.get("purpose", f"Work related to {domain_name}"),
            owner=owner,
            tags=domain.get("tags", [domain_name]),
        )
        write_file(os.path.join(domain_path, "CONTEXT.md"), ctx)
        created.append(os.path.join(domain_path, "CONTEXT.md"))

        for sub in domain.get("subfolders", []):
            sub_path = os.path.join(domain_path, sub)
            os.makedirs(sub_path, exist_ok=True)
            created.append(sub_path)

    # Archive
    if config.get("include_archive", False):
        archive_path = os.path.join(root, "archive")
        os.makedirs(archive_path, exist_ok=True)
        created.append(archive_path)

        for sub in config.get("archive_subfolders", ["decks", "templates"]):
            os.makedirs(os.path.join(archive_path, sub), exist_ok=True)

        ctx = make_context(
            name="archive",
            purpose="Curated, presentation-ready materials",
            owner=owner,
            tags=["archive", "presentations"],
            notes="""Only finished, polished work belongs here. Not drafts.
Things that are dated, titled, and ready to share at a moment's notice."""
        )
        write_file(os.path.join(archive_path, "CONTEXT.md"), ctx)
        created.append(os.path.join(archive_path, "CONTEXT.md"))

    # Cloud staging portal
    if config.get("include_cloud_staging", False):
        service = config.get("cloud_service", "cloud")
        staging_path = os.path.join(root, f"{service}-staging")
        os.makedirs(os.path.join(staging_path, "inbound"), exist_ok=True)
        os.makedirs(os.path.join(staging_path, "outbound"), exist_ok=True)
        created.append(staging_path)

        ctx = make_context(
            name=f"{service} staging",
            purpose=f"Intentional portal between local and {service}",
            owner=owner,
            tags=[service, "staging", "portal"],
            notes=f"""## How It Works

**Sending to {service}:** Place in outbound/ → Upload → Verify → Delete local copy.

**Receiving from {service}:** Download to inbound/ → Review → Move to domain folder → Clean up.

Nothing syncs automatically. You always know what's moving and where."""
        )
        write_file(os.path.join(staging_path, "CONTEXT.md"), ctx)
        created.append(os.path.join(staging_path, "CONTEXT.md"))

    return created


def main():
    if len(sys.argv) < 3:
        print("Usage: setup_sidecar.py <destination> <config_json_or_file>")
        print()
        print("  destination:          Where to create the sidecar")
        print("  config_json_or_file:  JSON string or path to JSON config file")
        sys.exit(1)

    dest = os.path.expanduser(sys.argv[1])
    config_arg = sys.argv[2]

    if os.path.isfile(config_arg):
        with open(config_arg) as f:
            config = json.load(f)
    else:
        config = json.loads(config_arg)

    name = config.get("name", os.path.basename(dest))

    if os.path.exists(dest):
        print(f"Sidecar already exists at: {dest}")
        print("Checking for missing files and folders...")
    else:
        print(f"Creating sidecar '{name}' at: {dest}")

    created = create_sidecar(dest, config)

    print(f"\nSidecar ready at: {dest}")
    print(f"  {len([c for c in created if os.path.isdir(c)])} folders")
    print(f"  {len([c for c in created if os.path.isfile(c)])} files")
    print(f"\nThis folder is LOCAL ONLY. It will never touch git or cloud sync.")


if __name__ == "__main__":
    main()
