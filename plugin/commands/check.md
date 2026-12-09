---
description: "Run the suite's own checkers over this repo and report the rows that are not ok"
allowed-tools: [Bash(*/bin/agentik-consult check*)]
disable-model-invocation: true
---

!`${CLAUDE_PLUGIN_ROOT}/bin/agentik-consult check`

The plugin's own launcher runs this over the current repo. Each row is the owning checker's
verdict: fail, warn, note or unknown; a row that is not ok holds the checker's own line, and an
unknown row whose command is absent names the line that installs it. Report the rows that are
not ok, grouped by file, and the exit code: 0 all pass, 1 a check failed, 3 a check could not
be read. Do not edit a file unless the user asks.
