#!/usr/bin/env python3
"""
habitat pulse — the heartbeat of your computing environment.

A health audit script that scans your habitat and reports what it finds.
Designed to run on a schedule (weekly) or on demand.

Inspired by cron (1975) — the most elegant Unix tool ever made.
Does one thing: looks at your habitat and tells you what's going on.

Usage:
    python habitat_pulse.py <habitat_root>
    python habitat_pulse.py ~/habitat
"""

import os
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict


# ─── Configuration ─────────────────────────────────────────────────────────

STALE_DAYS = 90          # Days before something is considered stale
INBOX_WARNING = 10       # Inbox item count that triggers a nudge
INBOX_ALERT = 20         # Inbox item count that triggers an alert
REPORT_FILENAME = "PULSE.md"

# Known cognitive directories
COGNITIVE_DIRS = {"intents", "knowledge", "skills", "agents", "workflows", "artifacts"}

# Known infrastructure directories
INFRA_DIRS = {"inbox", "archive", "scripts", "references"}

# Files to ignore in counts
IGNORE_FILES = {".DS_Store", ".gitkeep", "CONTEXT.md", "README.md", "INDEX.md", "PULSE.md"}
IGNORE_PREFIXES = (".", "_")


# ─── Scanning Functions ───────────────────────────────────────────────────

def count_items(directory):
    """Count meaningful items in a directory (not metadata files)."""
    if not os.path.isdir(directory):
        return 0
    count = 0
    for item in os.listdir(directory):
        if item in IGNORE_FILES:
            continue
        if item.startswith(IGNORE_PREFIXES):
            continue
        count += 1
    return count


def count_items_recursive(directory):
    """Count all meaningful files recursively."""
    if not os.path.isdir(directory):
        return 0
    count = 0
    for root, dirs, files in os.walk(directory):
        # Skip hidden directories
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f in IGNORE_FILES:
                continue
            if f.startswith(IGNORE_PREFIXES):
                continue
            count += 1
    return count


def find_stale_items(directory, days=STALE_DAYS):
    """Find items not modified in the given number of days."""
    stale = []
    if not os.path.isdir(directory):
        return stale
    cutoff = datetime.now() - timedelta(days=days)
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f in IGNORE_FILES:
                continue
            filepath = os.path.join(root, f)
            mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
            if mtime < cutoff:
                stale.append((filepath, mtime))
    return stale


def find_missing_context(root):
    """Find directories that should have a CONTEXT.md but don't."""
    missing = []
    for item in os.listdir(root):
        item_path = os.path.join(root, item)
        if not os.path.isdir(item_path):
            continue
        if item.startswith("."):
            continue
        if item in {"scripts", "references"}:  # skill meta-folders, not habitat dirs
            continue
        context_path = os.path.join(item_path, "CONTEXT.md")
        if not os.path.exists(context_path):
            missing.append(item)
        # Check subdirectories too
        for sub in os.listdir(item_path):
            sub_path = os.path.join(item_path, sub)
            if os.path.isdir(sub_path) and not sub.startswith("."):
                sub_context = os.path.join(sub_path, "CONTEXT.md")
                if not os.path.exists(sub_context) and count_items(sub_path) > 0:
                    missing.append(f"{item}/{sub}")
    return missing


def get_recent_activity(root, days=7):
    """Find files modified in the last N days."""
    recent = []
    cutoff = datetime.now() - timedelta(days=days)
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f in IGNORE_FILES or f.startswith("."):
                continue
            filepath = os.path.join(dirpath, f)
            mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
            if mtime > cutoff:
                recent.append((filepath, mtime))
    recent.sort(key=lambda x: x[1], reverse=True)
    return recent[:15]  # Top 15 most recent


def check_macos_landing_zones(home_dir):
    """Check Desktop and Downloads for items that might belong in the habitat."""
    zones = {}
    for zone_name in ["Desktop", "Downloads"]:
        zone_path = os.path.join(home_dir, zone_name)
        if os.path.isdir(zone_path):
            items = [f for f in os.listdir(zone_path)
                     if not f.startswith(".") and f != ".localized"]
            zones[zone_name] = items
    return zones


# ─── Report Generation ────────────────────────────────────────────────────

def generate_pulse(root):
    """Generate the full pulse report."""
    now = datetime.now()
    home_dir = str(Path.home())

    lines = []
    lines.append(f"# Habitat Pulse")
    lines.append(f"")
    lines.append(f"*Generated: {now.strftime('%A, %B %d, %Y at %I:%M %p')}*")
    lines.append(f"")

    # ── Overall Health ──
    total_files = count_items_recursive(root)
    lines.append(f"## Overview")
    lines.append(f"")
    lines.append(f"Total meaningful files: **{total_files}**")
    lines.append(f"")

    # ── Cognitive Layer ──
    lines.append(f"## Cognitive Layer")
    lines.append(f"")
    lines.append(f"| Directory | Items | Status |")
    lines.append(f"|-----------|-------|--------|")

    empty_cognitive = []
    for cog in sorted(COGNITIVE_DIRS):
        cog_path = os.path.join(root, cog)
        if os.path.isdir(cog_path):
            count = count_items_recursive(cog_path)
            if count == 0:
                status = "Empty — waiting for its first seed"
                empty_cognitive.append(cog)
            else:
                status = f"Active ({count} files)"
            lines.append(f"| {cog}/ | {count} | {status} |")

    lines.append(f"")

    if empty_cognitive:
        lines.append(f"*Suggestion: Your cognitive layer has room to grow. Consider seeding "
                     f"{', '.join(empty_cognitive)} with your first entries.*")
        lines.append(f"")

    # ── Workspace Layer ──
    lines.append(f"## Workspaces")
    lines.append(f"")
    lines.append(f"| Workspace | Items | Subfolders |")
    lines.append(f"|-----------|-------|------------|")

    for item in sorted(os.listdir(root)):
        item_path = os.path.join(root, item)
        if not os.path.isdir(item_path):
            continue
        if item in COGNITIVE_DIRS or item in INFRA_DIRS or item.startswith("."):
            continue
        if item in {"scripts", "references"}:
            continue
        count = count_items_recursive(item_path)
        subs = [s for s in os.listdir(item_path)
                if os.path.isdir(os.path.join(item_path, s)) and not s.startswith(".")]
        lines.append(f"| {item}/ | {count} | {', '.join(subs) if subs else 'none'} |")

    lines.append(f"")

    # ── Inbox ──
    inbox_path = os.path.join(root, "inbox")
    if os.path.isdir(inbox_path):
        inbox_count = count_items(inbox_path)
        lines.append(f"## Inbox")
        lines.append(f"")

        if inbox_count == 0:
            lines.append(f"Inbox is clear. Nothing waiting to be sorted.")
        elif inbox_count < INBOX_WARNING:
            lines.append(f"**{inbox_count} items** in inbox. Looking manageable.")
        elif inbox_count < INBOX_ALERT:
            lines.append(f"**{inbox_count} items** in inbox. Getting full — consider a sort session.")
        else:
            lines.append(f"**{inbox_count} items** in inbox. Time to sort! "
                         f"That's past the {INBOX_ALERT}-item threshold.")

        if inbox_count > 0:
            lines.append(f"")
            inbox_items = [f for f in os.listdir(inbox_path)
                          if f not in IGNORE_FILES and not f.startswith(".")]
            for item in sorted(inbox_items)[:10]:
                lines.append(f"- {item}")
            if inbox_count > 10:
                lines.append(f"- ... and {inbox_count - 10} more")

        lines.append(f"")

    # ── Stale Items ──
    stale = find_stale_items(root, STALE_DAYS)
    if stale:
        lines.append(f"## Stale Items")
        lines.append(f"")
        lines.append(f"These files haven't been touched in {STALE_DAYS}+ days. "
                     f"Consider archiving or refreshing them:")
        lines.append(f"")
        for filepath, mtime in stale[:10]:
            rel = os.path.relpath(filepath, root)
            days_ago = (now - mtime).days
            lines.append(f"- `{rel}` — {days_ago} days ago")
        if len(stale) > 10:
            lines.append(f"- ... and {len(stale) - 10} more stale items")
        lines.append(f"")

    # ── Missing CONTEXT.md ──
    missing = find_missing_context(root)
    if missing:
        lines.append(f"## Missing CONTEXT.md")
        lines.append(f"")
        lines.append(f"These directories have content but no CONTEXT.md — they need context:")
        lines.append(f"")
        for m in missing:
            lines.append(f"- `{m}/`")
        lines.append(f"")

    # ── macOS Landing Zones ──
    zones = check_macos_landing_zones(home_dir)
    if zones:
        lines.append(f"## macOS Landing Zones")
        lines.append(f"")
        for zone_name, items in zones.items():
            if items:
                lines.append(f"**~/{zone_name}/** has {len(items)} items that might belong in your habitat:")
                lines.append(f"")
                for item in sorted(items)[:8]:
                    lines.append(f"- {item}")
                if len(items) > 8:
                    lines.append(f"- ... and {len(items) - 8} more")
                lines.append(f"")
            else:
                lines.append(f"**~/{zone_name}/** is clean.")
                lines.append(f"")

    # ── Recent Activity ──
    recent = get_recent_activity(root, days=7)
    if recent:
        lines.append(f"## Recent Activity (Last 7 Days)")
        lines.append(f"")
        for filepath, mtime in recent:
            rel = os.path.relpath(filepath, root)
            lines.append(f"- `{rel}` — {mtime.strftime('%b %d, %I:%M %p')}")
        lines.append(f"")

    # ── Closing ──
    lines.append(f"---")
    lines.append(f"")
    lines.append(f"*This pulse was generated by habitat_pulse.py. "
                 f"Next suggested pulse: {(now + timedelta(days=7)).strftime('%A, %B %d, %Y')}.*")
    lines.append(f"")

    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: habitat_pulse.py <habitat_root>")
        print("  Example: python habitat_pulse.py ~/habitat")
        sys.exit(1)

    root = os.path.expanduser(sys.argv[1])

    if not os.path.isdir(root):
        print(f"Error: {root} is not a directory")
        sys.exit(1)

    print(f"Taking the pulse of: {root}")
    print()

    report = generate_pulse(root)

    # Write the latest pulse to the habitat root (always current)
    report_path = os.path.join(root, REPORT_FILENAME)
    with open(report_path, "w") as f:
        f.write(report)
    print(f"Pulse written to: {report_path}")

    # Archive a timestamped copy in artifacts/pulses/
    # Time is first-class — every pulse leaves a trail.
    now = datetime.now()
    pulses_dir = os.path.join(root, "artifacts", "pulses")
    os.makedirs(pulses_dir, exist_ok=True)
    timestamp = now.strftime("%Y-%m-%d_%H%M")
    archive_path = os.path.join(pulses_dir, f"pulse-{timestamp}.md")
    with open(archive_path, "w") as f:
        f.write(report)
    print(f"Archived to: {archive_path}")

    # Also print to stdout
    print()
    print(report)


if __name__ == "__main__":
    main()
