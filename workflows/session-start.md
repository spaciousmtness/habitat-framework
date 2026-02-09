---
purpose: The orientation ritual that begins every habitat session
status: active
owner: your-name
agent_permissions: read
sensitivity: internal
last_reviewed: 2026-02-09
related:
  - ../scripts/habitat_pulse.py
  - ../agents/habitat-steward.md
tags:
  - workflow
  - orientation
  - ritual
  - onboarding
---

# Session Start — Orientation Ritual

Every session begins here. Before any work, before any sorting, before any
commands — orient the inhabitant.

## The Sequence

1. **Pulse.** Run `habitat_pulse.py` against the habitat root. Display the
   current state of the system: cognitive layer health, workspace activity,
   inbox count, stale items, recent changes.

2. **Locate.** Name the habitat root path. Confirm what directories are
   accessible. Say plainly: "You are here. Here is what's around you."

3. **Changelog.** Show what's new since last session. If git is active,
   show recent commits. Otherwise, show recent file activity from the pulse.

4. **Ask.** "What would you like to do?" Don't assume. Offer the modes:
   - Sort (route files to where they belong)
   - Audit (check health, flag stale items)
   - Create (new intents, knowledge, projects)
   - Evolve (restructure, archive, promote)
   - Explore (look around, understand what's here)

## Why This Exists

The inhabitant is not a sysadmin. They are a person living in a computing
environment. Walking into your home should feel like the lights come on —
not like being dropped into a dark room with a flashlight.

Orientation is consent. You cannot make informed decisions about your
environment if you don't know where you are. This is constitutional.

## For Agents

If you are an AI agent starting a session in this habitat: run this workflow
FIRST. Before the person asks anything. Before you propose anything. Take the
pulse, show the state, ask what they need. This is not optional.

## Cadence

Every session. No exceptions.
