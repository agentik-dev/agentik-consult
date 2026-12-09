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

Version 0.2.0 checks. It has:

- `agentik consult check [PATH...] [--json]`: the suite's own checkers over each repository, one report (below);
- `agentik consult --help`, `--version` and `version`;
- `agentik consult describe --json`, the one object the suite's own commands read;
- `agentik consult doctor [--json]`: the interpreter at the 3.9 floor, the command on PATH, the marketplace and the plugin as `claude plugin` lists them, and the two suite tools whose checkers `check` runs; a row that cannot be read is unknown and exits 3;
- `agentik consult install-cli [--prefix P]`, which places the command on the terminal's PATH.

Not built: `review`, which a person starts and which writes a proposed rewrite outside the repository it reads.

## What check reads

Each PATH (`.` by default) answers the top of its git working tree, a linked worktree its own; a folder whose direct children are checkouts answers each of them. The files are what `git ls-files -co --exclude-standard` lists there, and in the repository's records folder where its records are kept outside the clone. Each file gets one kind by its path: `claude-md`, `agents-md`, `rule`, `ledger`, `backlog`, `charter`, `packet`, `design`, `skill`, `agent`, `command` or `readme`.

Each kind is read by the checker that owns its rules, and `check` holds none of those rules: the ledger tool's `render --lint --ceiling`, `render --check` and `audit` for the ledger and the CLAUDE.md beside it; its `backlog --check` for `HANDOFF.md`; the session tool's `charter check` for the newest charter; and the suite's scripts `recordlint`, `doclint`, `plugin-description-bytes`, `readme-top` and the public-hygiene scan, run from this plugin's own copies. A row's status is its checker's verdict; a checker that gives none, or whose command is not installed, is `unknown`, and a file of a kind no checker reads yet is a `note`. Nothing is written, and no model is started.

```
/work/widgets
  ✗  recordlint HANDOFF.md      HANDOFF.md:7: level: S9 is not S1 to S4
  ·  agents-md AGENTS.md        not checked: no checker reads agents-md yet
/work/widgets: 48 files (1 claude-md, 1 agents-md, 2 ledger, 1 backlog, 1 readme); 9 checkers run; 1 fail, 1 note, 8 ok
```

A clean repository prints its counting line alone. The exit is 1 on a fail, else 3 on an unknown, else 0; 2 is a PATH in no repository. `--json` prints one `agentik.doctor/1` object with every row and every file, and keeps the exit.

## Commands

| command | what it does |
|---|---|
| `/consult:check` | runs `agentik-consult check` over the current repo and reports the rows that are not ok |
| `/consult:doctor` | runs `agentik-consult doctor` from the plugin's own folder and reports the rows that are not ok |
| `/consult:install-cli` | freezes the plugin's code and writes `~/.local/bin/agentik-consult` |

## Tests

`make check` is the gate: the suite under the dev interpreter and again under `/usr/bin/python3`, the lint, the doc gate, the plugin's version and description checks, `claude plugin validate`, this README's top, the ledger's rendered blocks, and the hygiene scan. The tests use a temp home and a stub `claude`, and reach no network.

## Layout

- `plugin/`: the plugin; `plugin/lib/consult/` is the tool, on the Python standard library at a 3.9 floor, and `plugin/lib/consult/checkers/` its copies of the five script checkers, which `make checkers` writes from `scripts/`.
- `scripts/`: the gate's scripts, most of them copies kept by agentik-commons' `scripts/sync`.
- `tests/`: the suite.
- The ledger at the top and its folder: the repository's own recorded choices, kept by the agentik ledger tool.

## License

MIT; see `LICENSE`.
