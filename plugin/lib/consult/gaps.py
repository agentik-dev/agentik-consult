"""`check`'s own rules, for the gaps no checker of the suite covers (packet c2-gaps R1 to R5).

Every row these rules give names the checker `consult`. No rule here repeats a figure or a test
another tool holds: a kind another tool reads keeps that tool's verdict, and a row here stands
beside it and never overrides it. The rules read the files of the kinds a host loads into a
session (LOADED) and write nothing.
"""

CHECKER = "consult"
# the kinds a host loads into a session's context, which these rules read and count (R4, R5)
LOADED = ("claude-md", "agents-md", "rule", "skill", "agent", "command")
AGENTS_MD = "AGENTS.md"
# this tool's own ceiling for an AGENTS.md at any depth (R2): a host loads the file every turn,
# as it does a CLAUDE.md, and 3,000 B is about 750 tokens by the estimate below
AGENTS_CEILING = 3000
# An estimate, never a count: about four bytes a token for English text; no tokenizer is run.
BYTES_PER_TOKEN = 4


def tokens(size):
    """ceil(size / BYTES_PER_TOKEN), the estimate of a file's tokens (R4)."""
    return -(-size // BYTES_PER_TOKEN)


def figure(n):
    return "{:,}".format(n)


def row(repo, f, status, detail, line=None, name=None):
    shown = f.shown if f is not None else "."
    return {"name": name or "%s %s" % (CHECKER, shown), "status": status, "detail": detail,
            "remedy": None, "repo": repo.top, "kind": f.kind if f is not None else None,
            "checker": CHECKER, "file": shown, "line": line, "command": None}


def loaded(repo):
    return [f for f in repo.files if f.kind in LOADED]


def read(f):
    """The bytes of `f`, or None where it cannot be read."""
    try:
        with open(f.path, "rb") as fh:
            return fh.read()
    except OSError:
        return None


def ceiling(repo, f, size):
    """R2: an AGENTS.md over this tool's ceiling is one fail row; at or under it, none."""
    if f.rel.split("/")[-1] != AGENTS_MD or size <= AGENTS_CEILING:
        return []
    return [row(repo, f, "fail", "AGENTS.md is %s B, over %s B by %s B"
                % (figure(size), figure(AGENTS_CEILING), figure(size - AGENTS_CEILING)))]


def check_repo(repo, ctx=None):
    """The rows of these rules for one repository; each file of a LOADED kind gains its counts
    (`bytes`, `tokens`) and `consult` among the checkers that read it."""
    rows = []
    for f in loaded(repo):
        data = read(f)
        if data is None:
            rows.append(row(repo, f, "unknown", "%s cannot be read, so it is not counted"
                            % f.shown))
            continue
        f.bytes, f.tokens = len(data), tokens(len(data))
        if CHECKER not in f.read:
            f.read.append(CHECKER)
        rows += ceiling(repo, f, f.bytes)
    return rows


def totals(files):
    """The counting line's words for the LOADED kinds (R4): `N B, ~T tokens in <kinds>`, or
    None where no file of those kinds was counted."""
    counted = [f for f in files if f.kind in LOADED and f.bytes is not None]
    if not counted:
        return None
    size = sum(f.bytes for f in counted)
    kinds = [k for k in LOADED if any(f.kind == k for f in counted)]
    return "%s B, ~%s tokens in %s" % (figure(size), figure(sum(f.tokens for f in counted)),
                                        ", ".join(kinds))
