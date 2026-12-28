# Awesome Orca Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**English** | [简体中文](README.zh-CN.md)

> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.

Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. This list collects **1697 plugins** (50 official, 1647 community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.

This page shows the top picks of each category: the 8 plugins with the most GitHub stars (all of them when a category has fewer), plus hand-picked ones. **[See the full list of 1697 plugins →](ALL.md)**

*Last updated: 2026-12-28. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.

## Contents

- [Getting started](#getting-started)
- [Agent monitoring & orchestration](#agent-monitoring--orchestration) (8 / 234)
- [Usage, quota & accounts](#usage-quota--accounts) (8 / 216)
- [Git, pull requests & code review](#git-pull-requests--code-review) (8 / 229)
- [Issues, tasks & project management](#issues-tasks--project-management) (8 / 113)
- [Prompts, skills & MCP](#prompts-skills--mcp) (8 / 77)
- [Databases, APIs & data](#databases-apis--data) (8 / 59)
- [Preview, docs & diagrams](#preview-docs--diagrams) (8 / 100)
- [System, terminal & environment](#system-terminal--environment) (8 / 70)
- [Notifications & integrations](#notifications--integrations) (8 / 24)
- [Other tools](#other-tools) (8 / 270)
- [Custom editors](#custom-editors) (5)
- [App themes](#app-themes) (8 / 181)
- [Terminal themes](#terminal-themes) (5)
- [Icon themes](#icon-themes) (8 / 16)
- [Language support & syntax](#language-support--syntax) (8 / 58)
- [UI translations (language packs)](#ui-translations-language-packs) (8 / 13)
- [Workspace VM recipes](#workspace-vm-recipes) (8 / 19)
- [Games & fun](#games--fun) (8)
- [Resources](#resources)
- [Contributing](#contributing)

## Getting started

Install any plugin below from the command line or from **Settings → Plugins** in Orca:

```sh
orca plugin install <publisher.plugin-id>      # from a catalog
orca plugin install owner/repo                 # straight from GitHub
```

Content-only plugins (themes, icons, syntaxes, translations) install without approval. Plugins that run code show the access they ask for and need `--approve <fingerprint>`. Community plugins are checked automatically, not reviewed, so read what a plugin asks for before approving it.

To get the community catalog inside Orca: Settings → Plugins → Add marketplace, URL `https://github.com/stablyai/orca-community-plugins.git`, ref `main`.

Legend: 🏅 official plugin from Stably · ★ GitHub stars of the source repository

## Agent monitoring & orchestration

- [Grok Bot (Unofficial)](https://github.com/woyun520/orca-mira-plugins) ★56 `woyun520.grok-bot-direct` - Unofficial community plugin (not affiliated with Grok, xAI, or Cursor). Dual-engine (grok-bot-sdk direct + GBA fallback) sidebar panel, full-width workbench…
- [ChatStamp](https://github.com/iosrxwy/chatstamp) ★24 `iosrxwy.chatstamp` - 把 Orca 里各代理的会话标题收成 MMDD｜类型｜主题。Transcripts use orca agent read. When the opening user message is outside the newest 100 entries, this plugin read-only opens…
- [Podpost](https://github.com/evoverse-lab/podpost) ★23 `evoverse-lab.podpost` - Hand off context cards to teammates, Bots, and coding agents inside Orca. Follow their replies in one self-hosted team workspace.
- [Agent Inbox](https://github.com/felix-lj-ct/orca-agent-inbox) ★21 `felix-lj-ct.agent-inbox` - What your agents and scripts wait on you for, in one sidebar panel: workspaces they parked on the board with the reason, and the messages they sent. They call…
- [OwlGate](https://github.com/matrix7095/owlgate) ★17 `matrix7095.owlgate` - You set the direction, agents make the improvements. OwlGate reviews each plan before coding, then has another agent review the code. For Claude Code, Codex…
- [Agent Deck for Orca](https://github.com/1am/orca-agent-deck) ★13 `1am.agent-deck` - See at a glance which Orca agent needs you. Each pane gets a Stream Deck key that shows its state and focuses the pane when pressed.
- [Office Tycoon for Orca](https://github.com/palulabs/orca-tycoon) ★13 `palulabs.office-tycoon` - Every agent on your Orca host as a little pixel worker in a tycoon-style office.
- [WeChat ClawBot](https://github.com/lukechu88/orca-weixin) ★12 `lukechu88.weixin-clawbot` - Connect WeChat ClawBot (official Tencent iLink protocol) directly to your local Orca bots — QR login, multi-bot routing, and media transfer with zero cloud…

[→ All 234 in this category](ALL.md#agent-monitoring--orchestration)

**[⬆ back to top](#contents)**

## Usage, quota & accounts

- [Fleet Monitor](https://github.com/mswdev/orca-fleet-monitor) ★324 `mswdev.fleet-monitor` - System monitor for Orca: live CPU usage, per-core load and memory usage (RAM, swap, memory pressure) for this computer and all your paired remote servers.…
- [CodeRabbit](https://github.com/coderabbitai/skills) ★271 `coderabbitai.coderabbit` - Ask your Orca agents about CodeRabbit pull request reviews, account details and usage through hosted MCP.
- [LLM Router for Orca](https://github.com/addisflava/orca-llm-router) ★19 `addisflava.llm-router` - Use all your subscriptions and API credits from any provider and coding plan on any agent in Orca, in one place, without leaving Orca. Features multi-key…
- [Pitwall](https://github.com/sonthh/orca-pitwall) ★16 `sonthh.pitwall` - A live pit wall for your coding agents: context, cost, subagents and every tool call, in Orca's right sidebar. Read-only, local, no network.
- [Claude Accounts](https://github.com/baroned1707/orca-claude-accounts) ★15 `baroned1707.claude-accounts` - Add, label, update, remove and switch Claude Code accounts (one-year `claude setup-token` tokens kept in your system secret store), with token checks and…
- [Bot Metrics: Token Usage and Cost](https://github.com/ngoclinh93qt/orca-bot-metrics) ★13 `ngoclinh93qt.bot-metrics` - Token usage and cost dashboard for your AI agents and bots: see where Claude Code, Codex and omp tokens go per bot, station, PR and run, which runs found no…
- [Agent Pool & Test Queue](https://github.com/victorstochero/orca-agent-pool) ★9 `victorstochero.agent-pool` - Spread agent work across your Claude, Codex and other accounts by the quota each one has left, and run every test through one machine-wide queue so parallel…
- [The Lobby](https://github.com/lilykos/orca-the-lobby) ★9 `lilykos.the-lobby` - See every agent in every worktree in one live view: a pixel room per project, compact Attention rows for results to review, org charts, context and tokens.…

[→ All 216 in this category](ALL.md#usage-quota--accounts)

**[⬆ back to top](#contents)**

## Git, pull requests & code review

- [Fresh File Explorer](https://github.com/frehu/vscode-fresh-file-explorer) ★184 `frehu.fresh-file-explorer` - What changed lately, across every git repository in your workspace folder: files changed since any ref or in the last hours or days, with diffs and each…
- [Git Graph Plus](https://github.com/the0807/git-graph-plus) ★144 `the0807.git-graph-plus` - A modern, full-featured Git GUI: commit graph, branches, diffs, interactive rebase and more
- [Regia](https://github.com/cryptosecco/orca-regia-plugin) ★57 `cryptosecco.regia` - A control room for your Orca bots: one queue of what waits on you, teams, who reports to whom and how work flows to pull requests. An optional state file adds…
- [Bot Factory: AI Agent Team](https://github.com/ngoclinh93qt/orca-bot-factory) ★37 `ngoclinh93qt.bot-factory` - Set up and run a team of AI coding agents that build, review, test and ship your app from GitHub issues. One panel installs the factory into a repository,…
- [Legion](https://github.com/elourenco/legion-orca-bots) ★34 `elourenco.legion` - Uma equipe de agentes de IA que combina o resultado com você, prova o que entregou e acompanha o PR até o merge. Você aprova o plano e a publicação no Orca.
- [Git Control](https://github.com/satangbudsai/orca-git-extension) ★20 `satangbudsai.git-control` - A Git client inside Orca, with AI: commit graph, commits, merges with a side-by-side conflict resolver, interactive rebase, stashes and worktrees; GitHub,…
- [DB Studio](https://github.com/oscarbotteri/orca-db-studio) ★18 `oscarbotteri.db-studio` - Browse and query PostgreSQL, MySQL/MariaDB and SQLite from Orca. Reads each worktree's .env to offer its database.
- [Enhance Prompt](https://github.com/cattfan/orca-enhance-prompt) ★16 `cattfan.enhance-prompt` - Turn rough ideas into project-aware prompts for your coding agents: 5 context levels (rules, stack, git, relevant code), multiple models with fallback,…

[→ All 229 in this category](ALL.md#git-pull-requests--code-review)

**[⬆ back to top](#contents)**

## Issues, tasks & project management

- [Ensemble](https://github.com/duegin/orca-ensemble) ★158 `duegin.ensemble` - Run a request with a team of agents: a lead that does intake, a shared task board, plan approval, messages and file claims (team mode); splits the work across…
- [Beads Board](https://github.com/roflochinsky/beads-orca) ★38 `roflochinsky.beads` - Beads board, handoff previews, documents and personal history for local and explicitly mapped SSH workspaces.
- [任务看板](https://github.com/dadadedahuamao/orca-tasks) ★7 `dadadedahuamao.task-center` - Orca Tasks（orca-tasks）：把多个项目的任务交给 Agent 执行，在一块看板上查看进度、处理提问并验收结果。
- [MCP Bridge for Orca](https://github.com/nyrest/orca-mcp-plugin) ★6 `nyrest.mcp-bridge` - Start coding tasks, check progress and read results from ChatGPT or another MCP client.
- [Todo Kanso](https://github.com/0xskars/todo-kanso) ★6 `0xskars.todo-kanso` - To-do list and kanban board for Orca, with projects, labels, priorities, markdown notes and tasks you can hand to your coding agents.
- [ToDos Board](https://github.com/uttam-gelot/orca-todos) ★5 `uttam-gelot.todos` - Personal to-dos with custom states, tags, priorities, due dates with reminders, projects, markdown notes, list and board views, and coding agents you start…
- [BMAD Tickets Viewer](https://github.com/ivanscm/bmad-tickets-viewer) ★4 `ivanscm.bmad-tickets-viewer` - Read-only viewer for BMAD tickets (initiatives, epics, stories) in the workspace's _bmad-output: a sidebar tree, a kanban board in an editor tab, planning…
- [OpenSpec](https://github.com/jameslatajan/orca-openspec) ★4 `jameslatajan.openspec` - OpenSpec in Orca: see a workspace's changes and specs (local or in a shared store), open a Kanban board, and start agents to explore, propose, apply, verify…

[→ All 113 in this category](ALL.md#issues-tasks--project-management)

**[⬆ back to top](#contents)**

## Prompts, skills & MCP

- [Unofficial pstack for Orca](https://github.com/posaune0423/pstack-orca) ★172 `posaune0423.pstack-orca` - Install pstack skills for Claude Code, Codex, Gemini CLI, and Antigravity, plus Claude Code subagents. Add bots to Orca.
- [CCL Skills](https://github.com/ccoalm/ccl-skills) ★9 `ccoalm.ccl-skills` - Adds engineering skills and their hooks to the Claude Code terminals Orca starts on this computer: plan, build, debug, test, review and release software.
- [Agent Config Manager](https://github.com/spatariurares/agent-config-manager) ★7 `spatariurares.agent-config-manager` - See your Claude Code setup in one place: plugins, skills, agents, MCP servers and hooks.
- [Pstack skills (community port)](https://github.com/tauri-epo/pstack-orca) ★6 `tauri-epo.pstack-orca` - Community port of pstack, Lauren Tan's skill pack for rigorous agent work, with five skills by Matt Pocock. Installs the skills for Claude Code, Codex,…
- [Agent Skills](https://github.com/erom/orca-plugin-agent-skills) ★5 `erom.agent-skills` - Manage the skills of the open project for every agent Orca runs: search skills.sh, add from a repo or a local folder, remove, see which agent reads which skill.
- [Pstack for Orca (Upstream Sync)](https://github.com/yohaneowo/pstack-orca-sync) ★5 `yohaneowo.pstack-orca-sync` - Independently maintained community build of pstack by Lauren Tan, with validated upstream updates. Installs skills for Claude Code, Codex, Antigravity,…
- [Pstack for Orca](https://github.com/parkth1026/pstack-orca) ★4 `parkth1026.parkth1026-pstack-orca` - Minimal Orca-native multi-CLI orchestration, editable prompt launcher, visual guide, and pure Markdown skill sync for pstack.
- [Feishu Bridge](https://github.com/williamscohen/orca-feishu-plugin) ★3 `williamscohen.feishu-bridge` - 飞书 / Lark 消息 ↔ Orca Bot：扫码建应用、多应用并行、选择 Orca Bot、直接聊天；无需 Webhook 或 MCP；默认拒绝、最小权限（仅 secrets:own + storage:own）、零遥测、凭据脱敏；企业内网 TLS 拦截开箱可用（合并系统根证书，不关闭校验）；机器人真实头像同步与…

[→ All 77 in this category](ALL.md#prompts-skills--mcp)

**[⬆ back to top](#contents)**

## Databases, APIs & data

- [Datanoa Studio](https://github.com/thanhh2615/orca-datanoa) ★12 `thanhh2615.datanoa` - Database client & SQL studio for Orca: 12 built-in engines (PostgreSQL, MySQL, MariaDB, SQLite, CockroachDB, ClickHouse, MSSQL, Oracle, MongoDB, Redis,…
- [JSON Visualizer](https://github.com/faisalmuhammad/orca-json-visualizer) ★11 `faisalmuhammad.json-visualizer` - Explore JSON, JSONC, and YAML as interactive graphs beside editable source in Orca.
- [Autocomplete](https://github.com/actus7/orca-autocomplete) ★3 `actus7.autocomplete` - Gray inline suggestions as you type, powered by the AI provider you choose (OpenAI, Anthropic, OpenRouter, Mistral, Ollama or any compatible API), plus…
- [Dbt for Orca](https://github.com/mz-jy/orca-dbt) ★3 `mz-jy.dbt` - A data catalog for the dbt project in your workspace: explore models by folder, tag, schema or owner, read their docs, columns and tests, select with dbt…
- [JSON Canvas](https://github.com/molanojf/orca-json-canvas) ★2 `molanojf.json-canvas` - View and edit Obsidian-compatible .canvas boards in Orca: cards, notes, images, groups and connections, with the same look, navigation and file format.
- [Kube Panel](https://github.com/bahachammakhi/kube-panel) ★2 `bahachammakhi.kube-panel` - Inspect Kubernetes beside your code: browse pods and deployments, search and filter container logs, expand JSON log fields, and inspect events and highlighted…
- [Ork DBclient](https://github.com/michelvelzr/ork-dbclient) ★2 `michelvelzr.ork-dbclient` - Explore and query PostgreSQL, MySQL, MariaDB, Percona, Microsoft SQL Server, SQLite and Redis from an Orca sidebar panel.
- [Arbitrary UI](https://github.com/frehu/arbitrary-ui) ★1 `frehu.arbitrary-ui` - Shows data files as tables, charts and pages: JSON, YAML, TOML, CSV, XML, logs and markdown.

[→ All 59 in this category](ALL.md#databases-apis--data)

**[⬆ back to top](#contents)**

## Preview, docs & diagrams

- [云端任务进度](https://github.com/kingkk469/orca-cloud-progress) ★15 `kingkk469.cloud-progress` - Orca 常驻状态栏与右侧边栏云端任务进度看板：实时心跳、同项目多版本合并、关键产出物中文解释、HTML/视频/图片/Markdown 直开 Orca 内置标签页、持久化确认已审、一键跳回原对话，以及底部「Orca 消息与提醒」聚合栏（支持单条 × 瞬时消掉、全部已读与一键清空）。
- [N8n for Orca](https://github.com/faisalmuhammad/orca-n8n) ★14 `faisalmuhammad.n8n` - Open your local or Cloud n8n instance in Orca. Browse workflows, read-only previews, recent runs, and insights in the sidebar.
- [Intelligent UI](https://github.com/lyh20073/orca-intelligent-ui) ★6 `lyh20073.intelligent-ui` - Interactive diagrams in Orca chat with independent inline figures beside each explanation. Compose 44 reusable components, try 10 demos and share local…
- [AsciiDoc Preview – PlantUML, Mermaid & Graphviz](https://github.com/schowave/orca-asciidoc-diagrams) ★4 `schowave.asciidoc-diagrams` - Live preview for AsciiDoc files with inline PlantUML, Mermaid and Graphviz diagrams, highlighted code and math. Renders fully offline: no server, no Java.
- [Draw.io](https://github.com/lindoo67/drawio-plugin) ★3 `lindoo67.drawio` - Create and edit draw.io flowcharts, architecture diagrams, and multi-page diagrams entirely offline in Orca, with an infinite canvas, collapsible sidebar,…
- [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) ★3 `narimanisakhanov-creator.xlsx-editor` - Edit XLSX and XLSM files in Orca. Search across sheets, insert rows or columns, and copy a range as Markdown.
- [Beta Hub](https://github.com/a97652216-oss/beta-for-orca) ★2 `a97652216-oss.regia-beta` - Beta Hub · Orca 机器人与 Worker 实时看板。查看任务标题、运行时长、限额和阻塞提示。审稿台支持原图缩放、并排与滑块对比、视频截帧、逐条复制批注给 Agent、按勾选范围导出本地 Markdown 返修包。保留免审规则、批量撤销、验收标准导出和 Mac 悬浮球。
- [Better Markdown Preview](https://github.com/sumonta056/orca-better-markdown-preview) ★2 `sumonta056.better-markdown-preview` - Read and edit Markdown in one live preview: colored headings, organized lists, clean tables, highlighted code, callouts, front matter and Mermaid diagrams. To…

[→ All 100 in this category](ALL.md#preview-docs--diagrams)

**[⬆ back to top](#contents)**

## System, terminal & environment

- [OS Vitals](https://github.com/pblobp/orca-plugins) ★7 `pblobp.os-vitals` - A system monitor in the right sidebar and the status bar: live CPU, memory, network, disk, GPU, battery and processes.
- [LocalDock](https://github.com/incompletebiped/orca-localdock) ★6 `incompletebiped.localdock` - Pull WordPress sites from cPanel servers over SSH, run them locally with DDEV, and sync changes back like Source Control.
- [Activity Monitor](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.activity-monitor` - Live CPU cores, memory, network, disk, GPU and processes in Orca's sidebar, with a health strip that warns before your computer locks up.
- [Feishu Agent Bridge](https://github.com/evanbiz08/feishu-agent-bridge) ★5 `evanbiz08.feishu-agent-bridge` - 在飞书 / Lark 里直接遥控本机与远程 SSH 的 Coding Agent！无需公网服务器，扫码一键创建机器人，支持流式卡片回复、安全确认、话题隔离与可插拔扩展。入口：主标签栏「+」→ Feishu Agent Bridge，或右上角机器人图标。
- [SFTP Bridge](https://github.com/hygorfragas/sftp-bridge) ★4 `hygorfragas.sftp-bridge` - Dual-pane and tabbed SFTP browser for Orca SSH hosts and Remote Orca Servers with Remote-to-Remote streaming, pause/resume priority transfer queue,…
- [Agent Run Inspector Team](https://github.com/th-yong/agent-run-inspector) ★3 `th-yong.agent-run-inspector-team` - See which bot is doing what, who asked whom, and what is still waiting, on one timeline in Orca's sidebar, with this computer's CPU, memory and load read from…
- [3D Modeler Precise](https://github.com/lifegood-acc/3d-modeler-precise) ★2 `lifegood-acc.3d-modeler-precise` - Solid parts from numbers: a .3dparam recipe becomes a closed 3D model, also as STEP. Fillets, chamfers and shells via OpenCascade (LGPL-2.1). Can be installed…
- [Bot Hub for Orca](https://github.com/ningzimu/orca-bot-hub) ★2 `ningzimu.bot-hub` - Browse bot chats and project sessions across paired machines. Triage replies in one inbox or monitor live status in the courtyard.

[→ All 70 in this category](ALL.md#system-terminal--environment)

**[⬆ back to top](#contents)**

## Notifications & integrations

- [Lark Bot Bridge](https://github.com/aliuda/orca-lark-bot) ★15 `aliuda.lark-bot-bridge` - Bridge a Feishu/Lark self-built bot over persistent WebSocket to your local Orca Bot.
- [Telegram Bridge](https://github.com/drecchia/orca-telegram-bridge) ★5 `drecchia.telegram-bridge` - Chat with your Orca bots from Telegram, on any device: one Telegram bot per Orca bot, access lists and roles, groups, voice messages, files both ways and an…
- [Telegram Bridge](https://github.com/henryma96/orca-telegram-bridge) ★3 `henryma96.telegram-bridge` - Two-way Telegram bot bridge that routes messages to your Orca bots and sends replies back.
- [Messenger Relay](https://github.com/jonasbpa/orca-messenger-relay) ★2 `jonasbpa.messenger-relay` - Talk to an Orca bot from WhatsApp and Telegram. Sets up and runs a relay on your computer and lets you choose who may talk. Unofficial: not affiliated with…
- [Pomodoro](https://github.com/arnaudrinquin/orca-pomodoro) ★2 `arnaudrinquin.pomodoro` - A pomodoro timer in the status bar: click to start or pause, reset in one click, with a sound and a notification when a phase ends.
- [ActivitySmith](https://github.com/activitysmithhq/activitysmith-orca) ★1 `activitysmithhq.activitysmith` - AI agents and scripts reporting back to your iPhone with Push Notifications and Live Activities. Get a Push Notification when an Orca agent finishes or waits…
- [Bot Items Board](https://github.com/aliuda/orca-bot-items-board) ★1 `aliuda.bot-items-board` - Live right-sidebar workbench for Orca bots' Items: track open & needs-you items, inspect details, and act via secure per-bot webhook automation.
- [Feishu Notify](https://github.com/neoagentman/orca-feishu-notify) ★1 `neoagentman.feishu-notify` - Send important reminders to yourself on Feishu / Lark (plain cards, in-app urgent, phone urgent) and reply to Orca Needs you items directly from Feishu.

[→ All 24 in this category](ALL.md#notifications--integrations)

**[⬆ back to top](#contents)**

## Other tools

- [ReviewDock](https://github.com/etheranl/reviewdock) ★101 `etheranl.reviewdock` - Run Codex, Claude, Gemini, Devin & Cursor together to review your code and plans in Orca — catch real bugs, confirm fix plans, apply reversible patches, 100%…
- [对话审查看板](https://github.com/ahang008/orca-review-board) ★90 `ahang008.review-board` - 把助手已回复的对话留在「待我审查」中间态，直到你回复或手动确认完成；支持按工作区筛选、快捷回复与底栏提醒，已完成模块默认隐藏。
- [Italiano](https://github.com/stablyai/orca-plugins/tree/main/plugins/italian) 🏅 `stablyai.italian` - Official Italian interface translations for Orca.
- [Polski](https://github.com/stablyai/orca-plugins/tree/main/plugins/polish) 🏅 `stablyai.polish` - Official Polish interface translations for Orca.
- [Tiếng Việt](https://github.com/stablyai/orca-plugins/tree/main/plugins/vietnamese) 🏅 `stablyai.orca-vietnamese` - Official Vietnamese interface translations for Orca.
- [Українська](https://github.com/stablyai/orca-plugins/tree/main/plugins/ukrainian) 🏅 `stablyai.ukrainian` - Official Ukrainian interface translations for Orca.
- [Council](https://github.com/vukancekic/orca-council) ★18 `vukancekic.council` - Ask a question in the Council panel: Claude, GPT (Codex) and Gemini (agy) answer blind, a blind Claude chair judges, and you watch it live in an Orca tab.
- [Feeds](https://github.com/faisalmuhammad/orca-news-feeds) ★12 `faisalmuhammad.news-feeds` - A quiet place for RSS, Hacker News, and public Reddit feeds. Save what catches your eye and pick up where you left off.

[→ All 270 in this category](ALL.md#other-tools)

**[⬆ back to top](#contents)**

## Custom editors

- [Excalidraw](https://github.com/stablyai/orca-plugins/tree/main/plugins/excalidraw) 🏅 `stablyai.orca-excalidraw` - Draw and edit Excalidraw diagrams, Obsidian .excalidraw.md notes, and .excalidraw.svg and .excalidraw.png images in Orca.
- [Image Markup](https://github.com/stablyai/orca-plugins/tree/main/plugins/image-markup) 🏅 `stablyai.orca-image-markup` - Mark up images in Orca: pen, highlighter, arrow, box, ellipse, text, numbered steps and redaction. Save the markup into the image with the original kept…
- [Spreadsheet Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/spreadsheet) 🏅 `stablyai.orca-spreadsheet` - Open and edit Excel and OpenDocument spreadsheets in Orca's editor: cells, formulas, rows and columns, with undo. Saves .xlsx, .xlsm and .ods in place,…
- [SQLite Browser](https://github.com/stablyai/orca-plugins/tree/main/plugins/sqlite-browser) 🏅 `stablyai.orca-sqlite-browser` - Open SQLite databases in an editor tab: browse every table, view, index and trigger, and scroll or filter millions of rows. Read-only.
- [Word Document Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/docx) 🏅 `stablyai.orca-docx` - Read Word (.docx) documents in Orca: page layout, find, tracked changes, comments, links and zoom.

**[⬆ back to top](#contents)**

## App themes

- [Prismantis](https://github.com/nahumlitvin/prismantis) ★592 `nahumlitvin.prismantis` - 19 matching themes for the app, chat, code and terminal: 13 dark and 6 light, from Catppuccin and Dracula to Tokyo Night. The same palettes the prismantis mod…
- [Ayu for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/ayu-theme) 🏅 `stablyai.orca-ayu-theme` - Simple, bright and elegant: Ayu Light, Mirage and Dark app themes with matching code and terminal colors.
- [Catppuccin for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/catppuccin-theme) 🏅 `stablyai.orca-catppuccin-theme` - Soothing pastel themes for Orca: Mocha, Macchiato and Frappé for dark mode and Latte for light mode, covering the interface, code and terminal colors.
- [Dracula for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/dracula-theme) 🏅 `stablyai.orca-dracula-theme` - A dark application theme with Dracula’s vivid pink, purple, and green palette, plus matching terminal colors.
- [Dusk & Ember Themes](https://github.com/stablyai/orca-plugins/tree/main/plugins/dusk-ember) 🏅 `stablyai.orca-dusk-ember` - A violet dark theme and a warm light theme, with matching terminal colors.
- [GitHub Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-light-theme) 🏅 `stablyai.orca-github-light-theme` - A crisp white application theme inspired by GitHub's default light palette, with matching terminal colors.
- [GitHub Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-vscode-theme) 🏅 `stablyai.orca-github-vscode-theme` - GitHub's own VS Code themes: Light Default, Dark Default, Dark Dimmed and the high-contrast variants.
- [Gruvbox for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/gruvbox-theme) 🏅 `stablyai.orca-gruvbox-theme` - Retro warm dark and light application themes, with matching Gruvbox terminal colors.

[→ All 181 in this category](ALL.md#app-themes)

**[⬆ back to top](#contents)**

## Terminal themes

- [Solarized Terminal](https://github.com/stablyai/orca-plugins/tree/main/plugins/solarized-terminal) 🏅 `stablyai.orca-solarized-terminal` - Solarized Dark terminal colors packaged for Orca.
- [Agent ANSI Palettes](https://github.com/arthurlaucs/agent-ansi-palettes) `arthurlaucs.agent-ansi-palettes` - Terminal palettes tuned for coding agents that use ANSI-only themes, such as Claude Code in Dark or Light mode (ANSI colors only).
- [Doki Dark Terminal Themes 1](https://github.com/shelmecha/doki-orca-dark-1) `shelmecha.doki-terminal-dark-1` - Terminal color themes inspired by Doki Theme, termcn and other palette projects. Full credits in the README.
- [Doki Dark Terminal Themes 2](https://github.com/shelmecha/doki-orca-dark-2) `shelmecha.doki-terminal-dark-2` - Terminal color themes inspired by Doki Theme, termcn and other palette projects. Full credits in the README.
- [Doki Light Terminal Themes](https://github.com/shelmecha/doki-orca-light) `shelmecha.doki-terminal-light` - Terminal color themes inspired by Doki Theme, termcn and other palette projects. Full credits in the README.

**[⬆ back to top](#contents)**

## Icon themes

- [Material Icon Theme for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/material-icons) 🏅 `stablyai.orca-material-icons` - Colorful Material file icons for about 450 file types and names, with a variant for light themes.
- [Orca Minimal Icons](https://github.com/stablyai/orca-plugins/tree/main/plugins/minimal-icons) 🏅 `stablyai.orca-minimal-icons` - A compact, mostly monochrome icon theme for common source files, C++, assembly and compiled binaries.
- [Monospace Icons](https://github.com/faisalmuhammad/orca-monospace-icons) ★11 `faisalmuhammad.monospace-icons` - Monospace file icons for Orca, covering programming languages, documents, images, data files, and configuration files.
- [Charmed Icons](https://github.com/davidabou/charmed-icons-browser-extension) ★3 `davidabou.charmed-icons` - Charmed Icons for Orca's files and folders, in four variants: Base, Light, Soft and Warm. Unofficial port of littensy's VS Code theme.
- [Media Viewer](https://github.com/sergei-popov/orca-media-viewer) ★3 `sergei-popov.media-viewer` - A media player in Orca's editor tabs: plays .mkv, .avi, .mka and .weba, which Orca cannot show (AVI is converted offline in the tab), and a full player view…
- [Catppuccin Icons](https://github.com/vincentferniot/catppuccin-orca-icons) `vincentferniot.catppuccin-icons` - Soothing pastel file and folder icons, in Catppuccin Latte (light) and Mocha (dark).
- [Easy Icons](https://github.com/janvier-s/easy-icons-orca) `janvier-s.easy-icons` - Crisp, colorful file and folder icons for everyday projects and AI coding files.
- [Easy Icons Extra](https://github.com/janvier-s/easy-icons-extra-orca) `janvier-s.easy-icons-extra` - The Easy Icons set with wider file type coverage, including niche and modern languages.

[→ All 16 in this category](ALL.md#icon-themes)

**[⬆ back to top](#contents)**

## Language support & syntax

- [ArkTS Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/arkts) 🏅 `stablyai.orca-arkts` - Syntax highlighting, comment toggling and bracket matching for ArkTS (.ets, .d.ets) files.
- [Erlang Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/erlang) 🏅 `stablyai.orca-erlang` - Syntax highlighting, comment toggling and bracket matching for Erlang source, headers and escripts.
- [Gleam Language](https://github.com/stablyai/orca-plugins/tree/main/plugins/gleam) 🏅 `stablyai.orca-gleam` - Syntax highlighting, comment toggling and bracket matching for Gleam files.
- [Godot Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/godot) 🏅 `stablyai.orca-godot` - Syntax highlighting for GDScript, Godot resources and shaders.
- [Haskell Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/haskell) 🏅 `stablyai.orca-haskell` - Syntax highlighting for Haskell, Literate Haskell and Cabal files.
- [HTTP Request Files](https://github.com/stablyai/orca-plugins/tree/main/plugins/http) 🏅 `stablyai.orca-http` - Syntax highlighting for .http and .rest request files, including JSON bodies.
- [Jinja Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/jinja) 🏅 `stablyai.orca-jinja` - Syntax highlighting for Jinja templates (.j2, .jinja, .jinja2) and HTML Jinja templates (.html.j2, .html.jinja, .html.jinja2).
- [JSP Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/jsp) 🏅 `stablyai.orca-jsp` - JavaServer Pages highlighting: scriptlets, expressions, directives, JSTL tags and EL inside HTML.

[→ All 58 in this category](ALL.md#language-support--syntax)

**[⬆ back to top](#contents)**

## UI translations (language packs)

- [Українська (Ukrainian)](https://github.com/olegoliyar-cmd/orca-ukrainian) ★4 `olegoliyar-cmd.oliyar-uk` - Увесь інтерфейс Orca українською, кожна кнопка, меню і підказка. Оновлюється сам щодня: виходить нова версія Orca, і того ж дня переклад уже готовий. Зараз:…
- [简体中文](https://github.com/jiaonang/orca-chinese) ★2 `jiaonang.zh-cn` - 完整的简体中文界面语言包：补全 Orca 内置中文缺失的条目，并统一 agent、tab 等术语的译法。
- [繁體中文（台灣）完整修補](https://github.com/ainlee/orca_zh-hant) ★2 `ainlee.zh-hant-full-patch` - 以完整 zh-Hant catalog 提供 Orca 繁體中文（台灣）介面翻譯，作為 plugin 語系安裝（不修改內建語系檔）。
- [Tiếng Việt cho Orca](https://github.com/chuccv/orca-vietnamese) ★1 `chuccv.vietnamese` - Gói ngôn ngữ tiếng Việt cho Orca: giao diện tự nhiên cho lập trình viên, giữ nguyên thuật ngữ kỹ thuật. Chỉ dữ liệu, không chạy mã và không cần quyền truy cập.
- [Tiếng Việt cho Orca](https://github.com/dohaidang/orca-vietnamese-plugin) ★1 `dohaidang.vietnamese` - Dùng Orca bằng tiếng Việt: trò chuyện AI, cài đặt, Git, SSH và các công cụ làm việc. Gói ngôn ngữ cộng đồng, không chạy mã và không yêu cầu quyền truy cập.
- [Bahasa Indonesia](https://github.com/vann-dev/orca-indonesian-plugin) `vann-dev.indonesian` - Antarmuka Orca dalam bahasa Indonesia.
- [Italiano](https://github.com/matteoeusebi/orca-italiano) `matteoeusebi.italiano` - L’interfaccia di Orca in italiano: traduzione completa, glossario unico e controlli automatici. Allineata a Orca 1.4.324. Pacchetto della community, non…
- [Polski](https://github.com/eszetael/orca-polski) `eszetael.polski` - Polskie tłumaczenie interfejsu Orca, dopasowane do wersji 1.4.323 (100% pokrycia, pełna polska odmiana liczby mnogiej). Pakiet społecznościowy (Eszetael_Lab).

[→ All 13 in this category](ALL.md#ui-translations-language-packs)

**[⬆ back to top](#contents)**

## Workspace VM recipes

- [Multipass VM Recipes](https://github.com/stablyai/orca-plugins/tree/main/plugins/multipass-recipes) 🏅 `stablyai.orca-multipass-recipes` - A reviewed starter lifecycle for disposable Multipass workspaces.
- [Docker VM](https://github.com/jargez/orca-recipes) ★8 `jargez.docker-vm` - Isolated development environments: each Orca workspace runs in its own Docker container on your machine, so toolchains, dependencies and the agents' work…
- [Fly.io Sprites](https://github.com/superfly/orca-sprites) ★5 `superfly.sprites` - Run each Orca workspace in its own Sprite, a persistent Linux VM from Fly.io. Adds Sprites under Run on > Per-Workspace Environment.
- [Control Plane Sandboxes](https://github.com/controlplane-com/templates) ★3 `controlplane-com.controlplane-sandbox` - Run each Orca workspace in its own Control Plane sandbox, as the identity the orca template creates.
- [Microsandbox workspaces](https://github.com/hijiri-sec/microsandbox-workspaces) ★2 `hijiri-sec.microsandbox-workspaces` - Run each Orca workspace in its own microsandbox microVM: own kernel, own Docker Engine, deny-by-default network. No Docker needed on the host.
- [BoxCompute VMs](https://github.com/boxcompute/orca-plugin) ★1 `boxcompute.vm` - Run each Orca workspace on its own BoxCompute cloud VM, with Claude Code and Codex installed. Pick BoxCompute VM under Run on.
- [BoxLite Cloud for Orca](https://github.com/chloebian-cyber/orca-boxlite) ★1 `chloebian-cyber.boxlite-cloud` - Community beta. Run each workspace in its own BoxLite Cloud microVM over SSH. Stop, restart and delete from Orca. Local helper required. Cloud usage is billed…
- [Lima VM Recipes](https://github.com/cemalkilic/lima-orca-vm-recipes) ★1 `cemalkilic.lima-recipes` - Disposable Lima VM workspaces: create, suspend, resume and destroy with limactl.

[→ All 19 in this category](ALL.md#workspace-vm-recipes)

**[⬆ back to top](#contents)**

## Games & fun

- [Orca Runner](https://github.com/stablyai/orca-plugins/tree/main/plugins/orca-runner) 🏅 `stablyai.orca-runner` - An offline endless runner game in Orca's sidebar, starring a little black-and-white orca.
- [Sidequest - Quick Games in Orca](https://github.com/faisalmuhammad/orca-sidequest) ★14 `faisalmuhammad.sidequest` - Refresh your mind with quick games while your agents work. One compact sidebar, with saved progress and room for more games.
- [Vinus Arcade](https://github.com/javiervinus/vinus-arcade-orca) ★2 `javiervinus.vinus-arcade` - Pixel art games for the wait between agents, in an office that is yours: your projects hang on the wall, your agents sit at the desks and call you when they…
- [Orcatopia](https://github.com/tienne/orcatopia) ★1 `tienne.landmark-island` - A relaxing island-building game between tasks. Earn tickets from new worktrees, collect world landmarks, and decorate the land, rivers and sea.
- [SideHoldem](https://github.com/y0ungsavage/orca-sideholdem) ★1 `y0ungsavage.sideholdem` - Zero-token solo Texas Hold'em in Orca's sidebar while waiting for AI agents — with a 4-color Dynamic Island agent status capsule, adaptive Shark AI, and…
- [DnB! Drop and Boom](https://github.com/thanut-suw-work/orca-dnb-plugin) `thanut-suw-work.dnb-drop-and-boom` - DnB!: Drop and Boom! falling-block puzzle game, playable offline in Orca's sidebar.
- [Orcade](https://github.com/humanbydefinition/orcade) `humanbydefinition.orcade` - An Orca-nized home for your retro games. Play beside your agents or test your own ROM builds right in Orca.
- [SnakAI](https://github.com/gentilfp/orca-snakai) `gentilfp.snakai` - A pixel art Snake for the Orca panel. Swim through the ocean, catch coding agents and dodge the bugs.

**[⬆ back to top](#contents)**

## Resources

- [stablyai/orca](https://github.com/stablyai/orca) - Orca itself.
- [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins) - Official plugin catalog, with its contributing guide and review policy.
- [stablyai/orca-community-plugins](https://github.com/stablyai/orca-community-plugins) - Generated catalog of community plugins.
- [Add your plugin](https://onorca.dev/plugins/add/) - How to get listed in the community catalog (add the GitHub topic `orca-plugin` and push a version tag).
- `orca skills get orca-plugin-authoring` - The bundled authoring guide: templates, `orca plugin create`, `dev watch`, `check`, `test`, publishing.

## Contributing

Contributions are welcome. Open a pull request that adds one line in the right section, in the form `- [Name](link) - Short description.` The plugin should be public, have a release tag and pass `orca plugin validate`. Plugins removed from the official or community catalog for safety reasons will be removed here too.

This list is partly generated from the two public catalogs above and then edited by hand.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)
