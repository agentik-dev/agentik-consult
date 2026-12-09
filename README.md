# agentik-consult

agentik-consult is a Claude Code plugin that checks the files agents load and keep (CLAUDE.md, AGENTS.md, skills, agent definitions, decision ledgers) with the suite's own checkers, one report a repository, and never edits them.
Use it when the instructions your sessions read have grown and you want each checked by the tool that owns its rules.

Install it in a terminal, then type the second line in a new Claude Code session:

```
claude plugin marketplace add agentik-dev/agentik-commons; claude plugin install consult@agentik
/consult:doctor
```

Needs Claude Code and Python 3.9 or newer, on the standard library alone.
One of the agentik tools: [github.com/agentik-dev](https://github.com/agentik-dev).

## Status

Version 0.1.0 is the repository and its command surface, and checks nothing yet. It has:

- `agentik consult --help` and `--version`;
- `agentik consult describe --json`, the one object the suite's own commands read;
- `agentik consult doctor [--json]`: the interpreter at the 3.9 floor, the command on PATH, and the marketplace and the plugin as `claude plugin` lists them; a row that cannot be read is unknown and exits 3;
- `agentik consult install-cli [--prefix P]`, which places the command on the terminal's PATH.

Not built: `check`, which runs each file's own checker and prints one report, and `review`, which a person starts and which writes a proposed rewrite outside the repository it reads. The agentik marketplace lists the plugin from its first release with `check`; until then the install line above names a plugin the marketplace does not hold.

## Commands

| command | what it does |
|---|---|
| `/consult:doctor` | runs `agentik-consult doctor` from the plugin's own folder and reports the rows that are not ok |
| `/consult:install-cli` | freezes the plugin's code and writes `~/.local/bin/agentik-consult` |

## Tests

`make check` is the gate: the suite under the dev interpreter and again under `/usr/bin/python3`, the lint, the doc gate, the plugin's version and description checks, `claude plugin validate`, this README's top, the ledger's rendered blocks, and the hygiene scan. The tests use a temp home and a stub `claude`, and reach no network.

## Layout

- `plugin/`: the plugin; `plugin/lib/consult/` is the tool, on the Python standard library at a 3.9 floor.
- `scripts/`: the gate's scripts, most of them copies kept by agentik-commons' `scripts/sync`.
- `tests/`: the suite.
- The ledger at the top and its folder: the repository's own recorded choices, kept by the agentik ledger tool.

## License

MIT; see `LICENSE`.
