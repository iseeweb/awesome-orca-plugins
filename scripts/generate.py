import json, re, sys, collections, datetime

# usage: generate.py <catalog_dir> <repo_dir>
#   writes <repo_dir>/README.md and <repo_dir>/README.zh-CN.md
#   Chinese descriptions come from <repo_dir>/i18n/zh-CN.json (plugin id -> text); missing ones fall back to English.
import os
D = sys.argv[1]
REPO = sys.argv[2]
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
        cut = t[: n - 1]
        word = cut.rsplit(" ", 1)[0]
        t = (word if len(word) > 0.8 * len(cut) else cut) + "…"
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
    s = re.sub(r"[^\w\- ]", "", s.lower())
    return s.replace(" ", "-")

ZH_SEC = {
    "Agent monitoring & orchestration": "代理监控与编排", "Usage, quota & accounts": "用量、额度与账号",
    "Git, pull requests & code review": "Git、PR 与代码评审", "Issues, tasks & project management": "任务、工单与项目管理",
    "Prompts, skills & MCP": "提示词、技能与 MCP", "Databases, APIs & data": "数据库、API 与数据",
    "Preview, docs & diagrams": "预览、文档与图表", "System, terminal & environment": "系统、终端与运行环境",
    "Notifications & integrations": "通知与第三方集成", "Other tools": "其他工具", "Custom editors": "自定义编辑器",
    "Keybindings": "快捷键", "App themes": "界面主题", "Terminal themes": "终端主题", "Icon themes": "图标主题",
    "Language support & syntax": "编程语言支持与语法高亮", "UI translations (language packs)": "界面语言包",
    "Workspace VM recipes": "工作区虚拟机配方", "Games & fun": "游戏与娱乐",
}

T = {
 "en": dict(
  switch="**English** | [简体中文](README.zh-CN.md)",
  tagline="> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.",
  intro="Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. This list collects **{n} plugins** ({o} official, {c} community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.",
  note="*Last updated: {d}. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.",
  contents="Contents", start="Getting started", res="Resources", contrib="Contributing", lic="License",
  start_body=["Install any plugin below from the command line or from **Settings → Plugins** in Orca:", "",
    "```sh", "orca plugin install <publisher.plugin-id>      # from a catalog", "orca plugin install owner/repo                 # straight from GitHub", "```", "",
    "Content-only plugins (themes, icons, syntaxes, translations) install without approval. Plugins that run code show the access they ask for and need `--approve <fingerprint>`. Community plugins are checked automatically, not reviewed, so read what a plugin asks for before approving it.", "",
    "To get the community catalog inside Orca: Settings → Plugins → Add marketplace, URL `https://github.com/stablyai/orca-community-plugins.git`, ref `main`.", "",
    "Legend: 🏅 official plugin from Stably · ★ GitHub stars of the source repository"],
  top="**[⬆ back to top](#contents)**",
  full_title="Awesome Orca Plugins: full list",
  curated_note="This page shows the top picks of each category: the {k} plugins with the most GitHub stars (all of them when a category has fewer), plus hand-picked ones. **[See the full list of {n} plugins →](ALL.md)**",
  all_note="Every plugin in Orca's official and community catalogs, regenerated weekly. **[← Back to the curated list](README.md)**",
  see_all="→ All {n} in this category",
  res_body=["- [stablyai/orca](https://github.com/stablyai/orca) - Orca itself.",
    "- [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins) - Official plugin catalog, with its contributing guide and review policy.",
    "- [stablyai/orca-community-plugins](https://github.com/stablyai/orca-community-plugins) - Generated catalog of community plugins.",
    "- [Add your plugin](https://onorca.dev/plugins/add/) - How to get listed in the community catalog (add the GitHub topic `orca-plugin` and push a version tag).",
    "- `orca skills get orca-plugin-authoring` - The bundled authoring guide: templates, `orca plugin create`, `dev watch`, `check`, `test`, publishing."],
  contrib_body=["Contributions are welcome. Open a pull request that adds one line in the right section, in the form `- [Name](link) - Short description.` The plugin should be public, have a release tag and pass `orca plugin validate`. Plugins removed from the official or community catalog for safety reasons will be removed here too.", "",
    "This list is partly generated from the two public catalogs above and then edited by hand."],
 ),
 "zh": dict(
  switch="[English](README.md) | **简体中文**",
  tagline="> [Orca](https://github.com/stablyai/orca)（Stably 出品的 AI 编程代理开发环境）的插件、主题与资源精选列表。",
  intro="Orca 从 1.4 版起支持插件：界面主题、终端主题、图标主题、语法高亮、界面语言包、自定义编辑器、侧边栏面板、命令，以及响应代理事件的后台程序。本列表收录了通过 Orca 插件目录检查的 **{n} 个插件**（官方{o}个、社区{c}个），按用途分类，每类按 GitHub star 数排序。",
  note="*最后更新：{d}。本列表与 Stably 公司无隶属关系。* 注意：这里说的是 Stably 的 Orca，不是笔记软件 [Orca Note](https://github.com/sethyuan/awesome-orcanote)、3D 打印切片软件 OrcaSlicer，也不是 GNOME 的 Orca 读屏软件。插件说明由英文原文翻译，以插件仓库原文为准。",
  contents="目录", start="快速上手", res="相关资源", contrib="参与贡献", lic="许可证",
  start_body=["下面任何一个插件都可以用命令行安装，也可以在 Orca 的 **Settings → Plugins** 里安装：", "",
    "```sh", "orca plugin install <发布者.插件id>      # 从插件目录安装", "orca plugin install owner/repo           # 直接从 GitHub 仓库安装", "```", "",
    "只含内容的插件（主题、图标、语法、语言包）安装时不需要授权。会运行代码的插件会列出它要申请的权限，需要加 `--approve <fingerprint>` 确认。社区插件只经过自动检查，没有人工审核，授权前请先看清它申请了哪些权限。", "",
    "在 Orca 里接入社区插件目录：Settings → Plugins → Add marketplace，URL 填 `https://github.com/stablyai/orca-community-plugins.git`，ref 填 `main`。", "",
    "图例：🏅 Stably 官方插件 · ★ 插件源码仓库的 GitHub star 数"],
  top="**[⬆ 回到目录](#目录)**",
  full_title="Awesome Orca Plugins：完整列表",
  curated_note="本页只列每类的精选：GitHub star 数最高的{k}个（不足{k}个的分类全部列出），另加人工推荐。**[查看全部{n}个插件的完整列表 →](ALL.zh-CN.md)**",
  all_note="Orca 官方和社区插件目录里的全部插件，每周自动更新。**[← 回到精选列表](README.zh-CN.md)**",
  see_all="→ 本类全部{n}个",
  res_body=["- [stablyai/orca](https://github.com/stablyai/orca)：Orca 本体。",
    "- [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins)：官方插件目录，附贡献指南和审核规则。",
    "- [stablyai/orca-community-plugins](https://github.com/stablyai/orca-community-plugins)：自动生成的社区插件目录。",
    "- [提交你的插件](https://onorca.dev/plugins/add/)：如何进入社区插件目录（给仓库加上 GitHub 话题 `orca-plugin` 并打版本标签）。",
    "- `orca skills get orca-plugin-authoring`：Orca 自带的插件开发指南，涵盖模板、`orca plugin create`、`dev watch`、`check`、`test` 和发布。"],
  contrib_body=["欢迎提交 PR，在对应分类下加一行，格式为 `- [名称](链接) - 一句话说明`。插件需要是公开仓库、有版本标签，并能通过 `orca plugin validate`。被官方或社区目录因安全原因下架的插件，本列表也会同步移除。", "",
    "本列表部分内容由上述两份公开目录自动生成，再经人工整理。中文版的插件说明保存在 `i18n/zh-CN.json`，欢迎修正译文。"],
 ),
}


TOP_K = 8
cur_path = os.path.join(REPO, "curation.json")
cur = json.load(open(cur_path)) if os.path.exists(cur_path) else {}
PIN, EXCLUDE = list(cur.get("pin", [])), set(cur.get("exclude", []))

def picks(es):
    es = [e for e in es if e["id"] not in EXCLUDE]
    pinned = [e for i in PIN for e in es if e["id"] == i]
    rest = [e for e in es if e["id"] not in PIN]
    return pinned + rest[: max(0, TOP_K - len(pinned))]

def render(lang, tr, full):
    t = T[lang]
    zh = lang == "zh"
    sec = (lambda s: ZH_SEC[s]) if zh else (lambda s: s)
    n, o = len(entries), sum(e["official"] for e in entries)
    other = ("ALL" if full else "README") + (".md" if zh else ".zh-CN.md")
    switch = t["switch"].replace("README.zh-CN.md", other).replace("README.md", other)
    title = t["full_title"] if full else "Awesome Orca Plugins"
    L = [f"# {title} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "", switch, "",
         t["tagline"], "", t["intro"].format(n=n, o=o, c=n - o), "",
         (t["all_note"] if full else t["curated_note"].format(k=TOP_K, n=n)), "",
         t["note"].format(d=datetime.date.today().isoformat()), "",
         f"## {t['contents']}", "", f"- [{t['start']}](#{slug(t['start'])})"]
    groups = {}
    for s in ORDER:
        es = sorted(by.get(s, []), key=lambda e: (-e["stars"], e["name"].lower()))
        if es:
            groups[s] = (es, es if full else picks(es))
    for s, (es, shown) in groups.items():
        cnt = f"{len(es)}" if full or len(shown) == len(es) else f"{len(shown)} / {len(es)}"
        L.append(f"- [{sec(s)}](#{slug(sec(s))}) ({cnt})")
    for k in ("res", "contrib"):
        L.append(f"- [{t[k]}](#{slug(t[k])})")
    L += ["", f"## {t['start']}", ""] + t["start_body"] + [""]
    all_file = "ALL.zh-CN.md" if zh else "ALL.md"
    for s, (es, shown) in groups.items():
        L += [f"## {sec(s)}", ""]
        for e in shown:
            badge = " 🏅" if e["official"] else ""
            st = f" ★{e['stars']}" if e["stars"] and not e["official"] else ""
            desc = clean(tr[e["id"]], 90) if zh and tr.get(e["id"]) else e["desc"]
            d = f" - {desc}" if desc else ""
            L.append(f"- [{e['name']}]({e['url']}){badge}{st} `{e['id']}`{d}")
        L.append("")
        if not full and len(shown) < len(es):
            L += [f"[{t['see_all'].format(n=len(es))}]({all_file}#{slug(sec(s))})", ""]
        L += [t["top"], ""]
    L += [f"## {t['res']}", ""] + t["res_body"] + ["", f"## {t['contrib']}", ""] + t["contrib_body"] + ["",
          f"## {t['lic']}", "", "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)", ""]
    return "\n".join(L)

zh_path = os.path.join(REPO, "i18n", "zh-CN.json")
zh = json.load(open(zh_path)) if os.path.exists(zh_path) else {}
for fname, lang, full in (("README.md", "en", False), ("README.zh-CN.md", "zh", False),
                          ("ALL.md", "en", True), ("ALL.zh-CN.md", "zh", True)):
    open(os.path.join(REPO, fname), "w").write(render(lang, zh if lang == "zh" else {}, full))

# snapshot + changelog of added / removed plugins
os.makedirs(os.path.join(REPO, "data"), exist_ok=True)
snap = os.path.join(REPO, "data", "plugins.json")
now_ids = sorted(e["id"] for e in entries)
old_ids = json.load(open(snap)) if os.path.exists(snap) else None
if old_ids is not None:
    added, removed = sorted(set(now_ids) - set(old_ids)), sorted(set(old_ids) - set(now_ids))
    if added or removed:
        url = {e["id"]: e["url"] for e in entries}
        block = [f"## {datetime.date.today().isoformat()}", ""]
        if added:
            block += [f"Added ({len(added)}):", ""] + [f"- [{i}]({url[i]})" for i in added] + [""]
        if removed:
            block += [f"Removed ({len(removed)}):", ""] + [f"- {i}" for i in removed] + [""]
        cl = os.path.join(REPO, "CHANGELOG.md")
        prev = open(cl).read().split("\n", 2)[2] if os.path.exists(cl) else ""
        open(cl, "w").write("# Changelog\n\n" + "\n".join(block) + "\n" + prev)
        print(f"added {len(added)}, removed {len(removed)}")
json.dump(now_ids, open(snap, "w"), indent=0)

missing = [e["id"] for e in entries if e["desc"] and not zh.get(e["id"])]
print(len(entries), "plugins; zh missing:", len(missing), missing[:10])
