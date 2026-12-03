import json, re, sys, collections, datetime

D = sys.argv[1]
OUT = sys.argv[2]
load = lambda f: json.load(open(f"{D}/{f}"))
comm, off, dirx, status = load("community.json"), load("official.json"), load("directory.json"), load("status.json")

stars = {p["id"]: p.get("stars") or 0 for p in dirx["plugins"]}
repo_of = {}
for repo, v in status["repos"].items():
    for p in v.get("plugins") or []:
        if isinstance(p, str):
            repo_of[p] = repo

def clean(t, n=160):
    t = re.sub(r"\s+", " ", (t or "").strip()).replace("|", "/")
    t = re.sub(r"^Orca plugin[:：]?\s*", "", t, flags=re.I)
    if len(t) > n:
        t = t[: n - 1].rsplit(" ", 1)[0] + "…"
    return t[:1].upper() + t[1:] if t else ""

TOPICS = [
    ("Usage, quota & accounts", r"usage|quota|\btokens?\b|cost|billing|accounts?\b|rate.?limit|spend|credits"),
    ("Git, pull requests & code review", r"\bgit\b|github|gitlab|pull request|\bprs?\b|\bdiffs?\b|commit|branch|code review|worktrees?"),
    ("Issues, tasks & project management", r"jira|linear|todo|to-do|tasks?\b|kanban|issues?\b|tickets?|openspec|beads|milestone"),
    ("Prompts, skills & MCP", r"prompt|skills?\b|\bmcp\b|claude\.md|agents\.md"),
    ("Databases, APIs & data", r"database|postgres|mysql|sqlite|redis|\bsql\b|\bhttp\b|\bapi\b|graphql|json|yaml|dbt|\bcsv\b|spreadsheet"),
    ("Preview, docs & diagrams", r"preview|markdown|mermaid|diagram|drawio|excalidraw|\bpdf\b|docx|latex|asciidoc|viewer"),
    ("System, terminal & environment", r"shell|process|\bports?\b|docker|\bcpu\b|\bssh\b|machine|sandbox|\bvm\b|container"),
    ("Notifications & integrations", r"notif|slack|discord|telegram|feishu|lark|webhook|email|calendar|sound|alert"),
    ("Agent monitoring & orchestration", r"\bagents?\b|\bbots?\b|orchestrat|workers?\b|supervis|dispatch|swarm|subagent"),
]
FIXED = [
    ("App themes", "themes"), ("Terminal themes", "terminal-themes"), ("Icon themes", "icons"),
    ("Language support & syntax", "languages"), ("Language support & syntax", "syntax"),
    ("UI translations (language packs)", "language-packs"), ("Workspace VM recipes", "vm-recipes"),
    ("Custom editors", "editors"), ("Games & fun", "games"), ("Keybindings", "keybindings"),
]
CODE_CATS = {"panels", "commands", "integrations"}

def section(p, text):
    cats = set(p.get("categories", [])) - {"official"}
    if "games" in cats:
        return "Games & fun"
    if "vm-recipes" in cats:
        return "Workspace VM recipes"
    if not (cats & CODE_CATS):
        for name, c in FIXED:
            if c in cats:
                return name
    if "editors" in cats and not (cats & {"panels"}):
        return "Custom editors"
    for name, rx in TOPICS:
        if re.search(rx, text, re.I):
            return name
    return "Other tools"

entries = []
for src, plist in (("official", off["plugins"]), ("community", comm["plugins"])):
    for p in plist:
        rel = (p.get("releases") or [{}])[-1]
        name = rel.get("name") or p["id"].split(".", 1)[-1]
        if src == "official":
            url = "https://github.com/stablyai/orca-plugins/tree/main/" + p["source"].get("path", "")
        else:
            url = "https://github.com/" + repo_of.get(p["id"], "")
        desc = clean(p.get("description"))
        entries.append(dict(id=p["id"], name=clean(name, 60), url=url, desc=desc, official=src == "official",
                            stars=stars.get(p["id"], 0), sec=section(p, f"{name} {desc}")))

ORDER = [TOPICS[-1][0]] + [t[0] for t in TOPICS[:-1]] + ["Other tools", "Custom editors", "Keybindings", "App themes", "Terminal themes",
         "Icon themes", "Language support & syntax", "UI translations (language packs)", "Workspace VM recipes", "Games & fun"]
by = collections.defaultdict(list)
for e in entries:
    by[e["sec"]].append(e)

def slug(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")

today = datetime.date.today().isoformat()
L = []
L += [
    "# Awesome Orca Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "",
    "> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.", "",
    f"Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. "
    f"This list collects **{len(entries)} plugins** ({sum(e['official'] for e in entries)} official, {sum(not e['official'] for e in entries)} community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.", "",
    f"*Last updated: {today}. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.", "",
    "## Contents", "",
    "- [Getting started](#getting-started)",
]
for s in ORDER:
    if by.get(s):
        L.append(f"- [{s}](#{slug(s)}) ({len(by[s])})")
L += ["- [Resources](#resources)", "- [Contributing](#contributing)", "",
      "## Getting started", "",
      "Install any plugin below from the command line or from **Settings → Plugins** in Orca:", "",
      "```sh", "orca plugin install <publisher.plugin-id>      # from a catalog", "orca plugin install owner/repo                 # straight from GitHub", "```", "",
      "Content-only plugins (themes, icons, syntaxes, translations) install without approval. Plugins that run code show the access they ask for and need `--approve <fingerprint>`. "
      "Community plugins are checked automatically, not reviewed, so read what a plugin asks for before approving it.", "",
      "To get the community catalog inside Orca: Settings → Plugins → Add marketplace, URL `https://github.com/stablyai/orca-community-plugins.git`, ref `main`.", "",
      "Legend: 🏅 official plugin from Stably · ★ GitHub stars of the source repository", ""]
for s in ORDER:
    es = sorted(by.get(s, []), key=lambda e: (-e["stars"], e["name"].lower()))
    if not es:
        continue
    L += [f"## {s}", ""]
    for e in es:
        badge = " 🏅" if e["official"] else ""
        st = f" ★{e['stars']}" if e["stars"] and not e["official"] else ""
        d = f" - {e['desc']}" if e["desc"] else ""
        L.append(f"- [{e['name']}]({e['url']}){badge}{st} `{e['id']}`{d}")
    L += ["", "**[⬆ back to top](#contents)**", ""]
L += ["## Resources", "",
      "- [stablyai/orca](https://github.com/stablyai/orca) - Orca itself.",
      "- [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins) - Official plugin catalog, with its contributing guide and review policy.",
      "- [stablyai/orca-community-plugins](https://github.com/stablyai/orca-community-plugins) - Generated catalog of community plugins.",
      "- [Add your plugin](https://onorca.dev/plugins/add/) - How to get listed in the community catalog (add the GitHub topic `orca-plugin` and push a version tag).",
      "- `orca skills get orca-plugin-authoring` - The bundled authoring guide: templates, `orca plugin create`, `dev watch`, `check`, `test`, publishing.", "",
      "## Contributing", "",
      "Contributions are welcome. Open a pull request that adds one line in the right section, in the form `- [Name](link) - Short description.` "
      "The plugin should be public, have a release tag and pass `orca plugin validate`. Plugins removed from the official or community catalog for safety reasons will be removed here too.", "",
      "This list is partly generated from the two public catalogs above and then edited by hand.", "",
      "## License", "", "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)", ""]
open(OUT, "w").write("\n".join(L))
print(len(entries), {s: len(by[s]) for s in ORDER if by.get(s)})
