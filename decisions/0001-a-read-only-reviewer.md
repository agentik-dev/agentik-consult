---
adr: 1
title: A read-only reviewer
status: accepted
area: Surface
date: 2026-12-09
source: the owner's answer of 2026-12-09 in the session's batch: accept as worded; statement 1.2 was split for the one-keyword rule with its meaning kept
---
# ADR 1: A read-only reviewer

## Context
agentik-consult reads the files agents load and keep in a repository: CLAUDE.md, AGENTS.md, skills, agent definitions and decision ledgers. Each kind of file already has a tool in the suite that owns its rules. A reviewer that edits the files it reads, or keeps its own copy of another tool's rules, would drift from those tools and change a repository no person asked it to change. Its two verbs are `check`, a report from the owning tools' checks, and `review`, a proposed rewrite that a person asks for.

## Decision
- 1.1 A verb MUST leave every file of the repo it reads unchanged.
- 1.2 `check` MUST get an existing rule's verdict by running the tool that owns the rule.
- 1.3 `check` MUST NOT hold a copy of a rule another tool owns.
- 1.4 `check` MUST NOT start a model.
- 1.5 `review` MUST start only on a person's command, never from a hook, a schedule or another tool.
- 1.6 `review` MUST write a proposed rewrite outside the repo under review.

## Consequences
A finding comes from the tool that owns the rule, so a rule changes in one place. `check` can run in a test queue or a hook at no model cost. A rewrite is a file the person reads and applies, never an edit in place.
