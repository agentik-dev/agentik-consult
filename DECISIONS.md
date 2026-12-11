---
format: 2
---
# Decisions

<!-- Generated from decisions/ by `agentik decisions render`; never edit this file. -->

## In force

### Surface

#### ADR 1: A read-only reviewer

agentik-consult reviews the files agents load and changes none of them: no verb writes in the repo it reads. `check` gets each existing rule's verdict by running the tool that owns the rule; it holds no copy of such a rule and starts no model. `review` starts only on a person's command, never from a hook, a schedule or another tool, and writes its proposed rewrite outside the repo under review.
