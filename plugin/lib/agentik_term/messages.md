# Messages

This catalogue is the tool's own, not a vendored copy: scripts/sync wrote it once and never writes it again. Each message the tool prints through term is one item here, by its id (GUIDE section 10).

- `err.next`: next: `{command}`
- `usage.none`: agentik-consult: name a verb; agentik consult --help lists them
- `usage.verb`: agentik-consult: no verb '{word}'; agentik consult --help lists the verbs
- `usage.verb_shape`: agentik-consult: no verb by that name; agentik consult --help lists the verbs
- `usage.option`: agentik-consult: {verb} takes no option '{word}'; agentik consult {verb} --help
- `usage.option_shape`: agentik-consult: {verb} takes no such option; agentik consult {verb} --help
- `usage.describe`: agentik-consult: describe takes `describe --json` alone
- `usage.prefix`: agentik-consult: install-cli --prefix wants a folder
- `usage.help`: agentik-consult: help takes at most one verb; agentik consult --help
- `usage.top_option`: agentik-consult: no option '{word}' here; agentik consult --help
- `usage.top_option_shape`: agentik-consult: no such option here; agentik consult --help
- `usage.check_path`: agentik-consult: check: {path} is in no git repository and holds no checkout; nothing was run
- `usage.version`: agentik-consult: version takes no word; agentik consult --help
- `check.repo`: {path}
- `check.count`: {path}: {files} files ({kinds}); {checkers} checkers run; {rows}
