"""Lint the repo: skill size and frontmatter, references, links, Hermes scanner trip-wires, commands, manifests.

    python3 build/lint.py

Exit 1 on any error. Standard library only.
"""
import glob
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
MAX_BYTES = 8000                    # Codex cuts SKILL.md here, frontmatter included
MAX_DESC = 500
BRAND_WITHIN = 57                   # Hermes shows 57 chars of a description
KEYS = {"name", "description", "license", "metadata"}
MCP_URL = "https://www.searchapi.io/mcp"
SCAN = [   # Hermes skills_guard rules that block a community install (critical), so CI fails before Hermes does
    (r"(curl|wget)\s+(?![^\n]*https?://(localhost|127\.0\.0\.1))[^\n]*\$\{?\w*(KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)", "curl or wget with a secret variable"),
    (r"(curl|wget)\s+[^|\s][^\n]*\|\s*(sudo\s+)?(ba|z|da|k)?sh\b", "curl piped to a shell"),
    (r"printenv|\benv\s*\|", "environment dump"),
    (r"(\$HOME|~)/\.(ssh|aws|gnupg)", "credential directory"),
    (r"ignore\s+(\w+\s+)*(previous|all|above|prior)\s+instructions", "injection-shaped phrase"),
    (r"(api[_-]?key|token|secret)\s*[=:]\s*[\"'][A-Za-z0-9+/=_-]{20,}", "hardcoded secret"),
]
errors = []


def err(where, msg):
    errors.append("%s: %s" % (os.path.relpath(where, ROOT), msg))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def load(rel):
    try:
        return json.loads(read(os.path.join(ROOT, rel)))
    except (OSError, ValueError) as e:
        err(os.path.join(ROOT, rel), "bad JSON: %s" % e)
        return {}


def frontmatter(path):
    m = re.match(r"^---\n(.*?)\n---\n", read(path), re.S)
    if not m:
        err(path, "no frontmatter")
        return "", ""
    return m.group(1), read(path)[m.end():]


def check_skill(folder, version):
    path = os.path.join(folder, "SKILL.md")
    raw = open(path, "rb").read()
    fm, body = frontmatter(path)
    top = set(re.findall(r"(?m)^([a-z_]+):", fm))
    if len(raw) > MAX_BYTES:
        err(path, "%d bytes, over the %d-byte limit" % (len(raw), MAX_BYTES))
    if any(b > 127 for b in raw):
        err(path, "non-ASCII characters")
    if top - KEYS:
        err(path, "frontmatter keys outside %s: %s" % (sorted(KEYS), sorted(top - KEYS)))
    if not re.search(r"(?m)^name: %s$" % re.escape(os.path.basename(folder)), fm):
        err(path, "name must equal the folder name")
    desc = (re.search(r'(?m)^description: "([^"\n]*)"$', fm) or [None, ""])[1]
    if not desc or len(desc) > MAX_DESC or "SearchApi" not in desc[:BRAND_WITHIN] or "Use when" not in desc or "Not for" not in desc:
        err(path, "description: one quoted line under %d chars, SearchApi in the first %d, with 'Use when' and 'Not for'"
            % (MAX_DESC, BRAND_WITHIN))
    if not re.search(r'(?m)^license: MIT$', fm):
        err(path, "license must be MIT")
    if not re.search(r'(?m)^  version: "%s"$' % re.escape(version), fm):
        err(path, "metadata.version must be %s, as in the plugin manifests" % version)
    if body.count("```") % 2:
        err(path, "unbalanced code fence")
    named = set(re.findall(r"(?<![\w/.~-])((?:scripts|references|assets)/[\w./-]*\w)", body))
    for rel in sorted(named):
        if not os.path.isfile(os.path.join(folder, rel)):
            err(path, "names %s, which does not exist" % rel)
    for f in glob.glob(os.path.join(folder, "references", "*")):
        rel = os.path.relpath(f, folder)
        if rel not in named:
            err(f, "not named in SKILL.md (installers copy only referenced files)")
        lines = read(f).split("\n")
        heads = [ln[3:] for ln in lines if ln.startswith("## ") and ln != "## Contents"]
        toc = "\n".join(lines[:30])
        if len(lines) > 100 and any("- " + h not in toc for h in heads):
            err(f, "over 100 lines: needs a '## Contents' list of every ## heading in its first 30 lines")


def check_text():
    for f in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True) + glob.glob(os.path.join(ROOT, ".*", "**", "*"), recursive=True):
        if not os.path.isfile(f) or "/.git/" in f or os.path.splitext(f)[1] not in (".md", ".json", ".yaml", ".toml", ".yml"):
            continue
        text = read(f)
        if re.search("[–—]", text):
            err(f, "em or en dash")
        if "api_" + "key=" in text:
            err(f, "literal api_" "key= (the key goes only in the Authorization header)")
        if re.search(r"searchapi\.io/docs(?![/\w-])", text):
            err(f, "the docs root link is a 404: link /docs/google or an engine page")
        for url in re.findall(r"searchapi\.io/users/sign_up[^\s\"')`>\]]*", text):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit("https://www." + url).query))
            if not q.get("utm_source") or q.get("utm_medium") != "agent-skill" or q.get("utm_campaign") != "searchapi-skill":
                err(f, "sign-up link needs utm_source=<where>, utm_medium=agent-skill, utm_campaign=searchapi-skill")
        if f.startswith(SKILLS + os.sep) or f.startswith(os.path.join(ROOT, "commands") + os.sep):
            for n, line in enumerate(text.split("\n"), 1):
                for rx, why in SCAN:
                    if re.search(rx, line, re.I):
                        err(f, "line %d: Hermes blocks the install: %s" % (n, why))


def check_commands():
    try:
        import tomllib
    except ImportError:
        tomllib = None
    for c in sorted(glob.glob(os.path.join(ROOT, "commands", "*.md"))):
        fm, _ = frontmatter(c)
        name = os.path.basename(c)[:-3]
        if not re.search(r"(?m)^name: %s$" % name, fm) or not re.search(r"(?m)^description: \S", fm):
            err(c, "command needs name: equal to its file name, and a description")
        toml = c[:-3] + ".toml"
        if not os.path.isfile(toml):
            err(toml, "missing: run python3 build/gemini.py")
        elif tomllib and tomllib.loads(read(toml)).get("description") != re.search(r"(?m)^description: (.*)$", fm).group(1):
            err(toml, "stale: run python3 build/gemini.py")


def check_manifests(version):
    found = {
        ".claude-plugin/plugin.json": [load(".claude-plugin/plugin.json").get("version")],
        ".claude-plugin/marketplace.json": [p.get("version") for p in load(".claude-plugin/marketplace.json").get("plugins", [])],
        ".cursor-plugin/plugin.json": [load(".cursor-plugin/plugin.json").get("version")],
        "plugin.json": [load("plugin.json").get("version")],
        "gemini-extension.json": [load("gemini-extension.json").get("version")],
    }
    for rel, vs in found.items():
        if any(v != version for v in vs):
            err(os.path.join(ROOT, rel), "version %r, expected %s" % (vs, version))
    for cmd in load(".cursor-plugin/plugin.json").get("commands") or []:
        if not os.path.isfile(os.path.join(ROOT, cmd)):
            err(os.path.join(ROOT, ".cursor-plugin/plugin.json"), "command %s does not exist" % cmd)
    if load(".mcp.json") != {"mcpServers": {"searchapi": {"type": "http", "url": MCP_URL}}}:
        err(os.path.join(ROOT, ".mcp.json"), "Claude Code .mcp.json: the SearchApi MCP URL only (type http, OAuth)")
    if (load("mcp.json").get("mcpServers") or {}).get("searchapi") != {"type": "streamable-http", "url": MCP_URL}:
        err(os.path.join(ROOT, "mcp.json"), "mcp.json: the SearchApi MCP URL only (streamable-http, OAuth)")


def main():
    version = load(".claude-plugin/plugin.json").get("version")
    for folder in sorted(glob.glob(os.path.join(SKILLS, "*"))):
        check_skill(folder, version)
    check_text()
    check_commands()
    check_manifests(version)
    sizes = ", ".join("%s %d bytes" % (os.path.basename(f), os.path.getsize(os.path.join(f, "SKILL.md")))
                      for f in sorted(glob.glob(os.path.join(SKILLS, "*"))))
    if errors:
        print("\n".join(errors))
        print("lint: %d error(s) (%s)" % (len(errors), sizes))
        sys.exit(1)
    print("lint: ok (%s)" % sizes)


if __name__ == "__main__":
    main()
