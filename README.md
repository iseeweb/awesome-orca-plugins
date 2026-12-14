# Awesome Orca Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**English** | [简体中文](README.zh-CN.md)

> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.

Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. This list collects **1066 plugins** (46 official, 1020 community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.

This page shows the top picks of each category: the 8 plugins with the most GitHub stars (all of them when a category has fewer), plus hand-picked ones. **[See the full list of 1066 plugins →](ALL.md)**

*Last updated: 2026-12-14. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.

## Contents

- [Getting started](#getting-started)
- [Agent monitoring & orchestration](#agent-monitoring--orchestration) (8 / 134)
- [Usage, quota & accounts](#usage-quota--accounts) (8 / 126)
- [Git, pull requests & code review](#git-pull-requests--code-review) (8 / 143)
- [Issues, tasks & project management](#issues-tasks--project-management) (8 / 61)
- [Prompts, skills & MCP](#prompts-skills--mcp) (8 / 43)
- [Databases, APIs & data](#databases-apis--data) (8 / 42)
- [Preview, docs & diagrams](#preview-docs--diagrams) (8 / 70)
- [System, terminal & environment](#system-terminal--environment) (8 / 46)
- [Notifications & integrations](#notifications--integrations) (8 / 14)
- [Other tools](#other-tools) (8 / 153)
- [Custom editors](#custom-editors) (5)
- [App themes](#app-themes) (8 / 124)
- [Terminal themes](#terminal-themes) (5)
- [Icon themes](#icon-themes) (8 / 12)
- [Language support & syntax](#language-support--syntax) (8 / 56)
- [UI translations (language packs)](#ui-translations-language-packs) (8 / 15)
- [Workspace VM recipes](#workspace-vm-recipes) (8 / 11)
- [Games & fun](#games--fun) (6)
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

- [Weixin Bot (Unofficial)](https://github.com/woyun520/orca-mira-plugins) ★48 `woyun520.weixin-bot` - 非官方社区插件（与腾讯微信官方无隶属关系）/ Unofficial community plugin (not affiliated with Tencent Weixin). 基于 MIT 开源 iLink Bot 协议，在 Orca 侧栏扫码登录实现手机微信与 Orca 双向对话、发图发文件、远程派发 Orca…
- [ChatStamp](https://github.com/iosrxwy/chatstamp) ★22 `iosrxwy.chatstamp` - 把 Orca 里各代理的会话标题收成 MMDD｜类型｜主题。Transcripts use orca agent read. When the opening user message is outside the newest 100 entries, this plugin read-only opens…
- [Agent Inbox](https://github.com/felix-lj-ct/orca-agent-inbox) ★19 `felix-lj-ct.agent-inbox` - What your agents and scripts wait on you for, in one sidebar panel: workspaces they parked on the board with the reason, and the messages they sent. They call…
- [Office Tycoon for Orca](https://github.com/palulabs/orca-tycoon) ★12 `palulabs.office-tycoon` - Every agent on your Orca host as a little pixel worker in a tycoon-style office.
- [Agent Deck for Orca](https://github.com/1am/orca-agent-deck) ★10 `1am.agent-deck` - See at a glance which Orca agent needs you. Each pane gets a Stream Deck key that shows its state and focuses the pane when pressed.
- [Agent Center](https://github.com/klausbegnis/agent-center) ★9 `klausbegnis.agent-center` - A tavern per project where your agents are characters acting out their work. Just watch them, or turn on the idle auto-battler: levels and loot, a settlement…
- [Bitlings](https://github.com/maartennieuwelink/bitlings) ★6 `maartennieuwelink.bitlings` - Your Orca bots as Bitlings: pixel-art characters on a plaza, earning accessories as they work.
- [Bot Inbox](https://github.com/ablause/orca-bot-inbox) ★6 `ablause.bot-inbox` - Every item your Orca bots wait on you for, in one sidebar panel, what needs you first. Answer a bot's question from the panel, snooze an item until tomorrow…

[→ All 134 in this category](ALL.md#agent-monitoring--orchestration)

**[⬆ back to top](#contents)**

## Usage, quota & accounts

- [Fleet Monitor](https://github.com/mswdev/orca-fleet-monitor) ★101 `mswdev.fleet-monitor` - System monitor for Orca: live CPU usage, per-core load and memory usage (RAM, swap, memory pressure) for this computer and all your paired remote servers.…
- [Pitwall](https://github.com/sonthh/orca-pitwall) ★16 `sonthh.pitwall` - A live pit wall for your coding agents: context, cost, subagents and every tool call, in Orca's right sidebar. Read-only, local, no network.
- [Claude Accounts](https://github.com/baroned1707/orca-claude-accounts) ★14 `baroned1707.claude-accounts` - Add, label, update, remove and switch Claude Code accounts (one-year `claude setup-token` tokens kept in your system secret store), with token checks and…
- [Agent Pool & Test Queue](https://github.com/victorstochero/orca-agent-pool) ★9 `victorstochero.agent-pool` - Spread agent work across your Claude, Codex and other accounts by the quota each one has left, and run every test through one machine-wide queue so parallel…
- [Bot Metrics](https://github.com/ngoclinh93qt/orca-bot-metrics) ★7 `ngoclinh93qt.bot-metrics` - See where your agents' tokens go: start-up context, tool output, re-reads and runs that found no work, per bot, station, PR and run, with a replay of every…
- [The Lobby](https://github.com/lilykos/orca-the-lobby) ★7 `lilykos.the-lobby` - See every agent in every worktree in one live view: a pixel room per project, compact Attention rows for results to review, org charts, context and tokens.…
- [Feishu Bots](https://github.com/yakwu/orca-feishu-bots) ★6 `yakwu.feishu-bots` - Bridge multiple Feishu/Lark self-built bots over persistent WebSocket to your local Orca Bots, with optional local-only token usage and cost attribution.
- [Usage Insights](https://github.com/etherll/orca-usage-insights) ★5 `etherll.usage-insights` - Charts of your Claude Code, Codex and OpenCode token use and estimated API cost by day, project, model and machine, plus a Breakdown of what the spend went…

[→ All 126 in this category](ALL.md#usage-quota--accounts)

**[⬆ back to top](#contents)**

## Git, pull requests & code review

- [Regia](https://github.com/cryptosecco/orca-regia-plugin) ★42 `cryptosecco.regia` - A control room for your Orca bots: what waits on you, the queue, who works on what and how work flows from bots to pull requests. An optional state file adds…
- [DB Studio](https://github.com/oscarbotteri/orca-db-studio) ★14 `oscarbotteri.db-studio` - Browse and query PostgreSQL, MySQL/MariaDB and SQLite from Orca. Reads each worktree's .env to offer its database.
- [Enhance Prompt](https://github.com/cattfan/orca-enhance-prompt) ★13 `cattfan.enhance-prompt` - Turn rough ideas into project-aware prompts for your coding agents: 5 context levels (rules, stack, git, relevant code), multiple models with fallback,…
- [Git Control](https://github.com/satangbudsai/orca-git-extension) ★10 `satangbudsai.git-control` - A Git client inside Orca, with AI: commit graph, commits, merges with a side-by-side conflict resolver, interactive rebase, stashes and worktrees; GitHub,…
- [Bot World](https://github.com/ddochi-nyang/bot-world-plugin) ★7 `ddochi-nyang.bot-world` - Virtual office, Boss Raid, Git History Theater & Pocket Pet visualizer for Orca bots and live sub-workers (read-only by default, opt-in Quick Send)
- [Rich Presence for Discord](https://github.com/jondmarien/orca-discord-presence) ★7 `jondmarien.discord-presence` - Shows your Orca workspace, branch and agent state on your Discord profile. Every field is opt-in. Not affiliated with Discord.
- [Beads](https://github.com/awallsr/orca-beads) ★6 `awallsr.beads` - Beads task tracking in Orca's sidebar: browse, create, claim, close and start tasks in their own worktrees.
- [Git Log](https://github.com/emamalet/orca-git-log-panel) ★6 `emamalet.git-log` - Git log: commit graph, branches, filters, details and file diffs, with multi-select squash, fixup, drop, reword, interactive rebase, cherry-pick, revert and…

[→ All 143 in this category](ALL.md#git-pull-requests--code-review)

**[⬆ back to top](#contents)**

## Issues, tasks & project management

- [Ensemble](https://github.com/duegin/orca-ensemble) ★122 `duegin.ensemble` - Run a request with a team of agents: a lead that does intake, a shared task board, plan approval, messages and file claims (team mode), or splits the work…
- [Beads Board](https://github.com/roflochinsky/beads-orca) ★36 `roflochinsky.beads` - Beads board, handoff previews, documents and personal history for local and explicitly mapped SSH workspaces.
- [Orchestra](https://github.com/joneszeng/orca-orchestra) ★5 `joneszeng.orchestra` - See and steer Orca orchestration runs on this computer or a saved server: a live task DAG, workers and decisions, with every write previewed before it is sent.
- [BMAD Tickets Viewer](https://github.com/ivanscm/bmad-tickets-viewer) ★4 `ivanscm.bmad-tickets-viewer` - Read-only viewer for BMAD tickets (initiatives, epics, stories) in the workspace's _bmad-output: a sidebar tree, a kanban board in an editor tab, planning…
- [OpenSpec](https://github.com/jameslatajan/orca-openspec) ★4 `jameslatajan.openspec` - OpenSpec in Orca: see a workspace's changes and specs (local or in a shared store), open a Kanban board, and start agents to explore, propose, apply, verify…
- [Simple Todo](https://github.com/csavur/simple-todo) ★3 `csavur.simple-todo` - A to-do list in the sidebar: Markdown to-dos with priorities, due days, tags, colors and lists, tagged with your Orca projects. Send one to an agent and it…
- [Todo Kanso](https://github.com/0xskars/todo-kanso) ★3 `0xskars.todo-kanso` - To-do list and kanban board for Orca, with projects, labels, priorities, markdown notes and tasks you can hand to your coding agents.
- [ToDos Board](https://github.com/uttam-gelot/orca-todos) ★3 `uttam-gelot.todos` - Personal to-dos with custom states, tags, priorities, due dates with reminders, projects, markdown notes, list and board views, and coding agents you start…

[→ All 61 in this category](ALL.md#issues-tasks--project-management)

**[⬆ back to top](#contents)**

## Prompts, skills & MCP

- [Unofficial pstack for Orca](https://github.com/posaune0423/pstack-orca) ★126 `posaune0423.pstack-orca` - Install pstack skills for Claude Code, Codex, Gemini CLI, and Antigravity, plus Claude Code subagents. Add bots to Orca.
- [Agent Config Manager](https://github.com/spatariurares/agent-config-manager) ★6 `spatariurares.agent-config-manager` - See your Claude Code setup in one place: plugins, skills, agents, MCP servers and hooks.
- [Pstack for Orca (Upstream Sync)](https://github.com/yohaneowo/pstack-orca-sync) ★5 `yohaneowo.pstack-orca-sync` - Independently maintained community build of pstack by Lauren Tan, with validated upstream updates. Installs skills for Claude Code, Codex, Antigravity,…
- [Pstack skills (community port)](https://github.com/tauri-epo/pstack-orca) ★5 `tauri-epo.pstack-orca` - Community port of pstack, Lauren Tan's skill pack for rigorous agent work, with five skills by Matt Pocock. Installs the skills for Claude Code, Codex,…
- [Agent Skills](https://github.com/erom/orca-plugin-agent-skills) ★3 `erom.agent-skills` - Manage the skills of the open project for every agent Orca runs: search skills.sh, add from a repo or a local folder, remove, see which agent reads which skill.
- [Fluxcut](https://github.com/flux-ai-agent/fluxcut-plugin) ★2 `flux-ai-agent.fluxcut` - Sets up Fluxcut's MCP server and maker skill for Claude Code or Codex in a dedicated Orca terminal. Your agent drives the video steps; you approve them and…
- [RabbitMQ Visualizer](https://github.com/slg1119/orca-rabbitmq-visualizer) ★2 `slg1119.rabbitmq-visualizer` - RabbitMQ and Amazon SQS in Orca: live status bar, queue monitoring, publishing, DLQ redrive, watchlist, alerts, broker profiles and an MCP server for agents.…
- [Strukt Dashboards](https://github.com/ianwelerson/strukt) ★2 `ianwelerson.strukt-dashboards` - Deploys, errors and incidents in an Orca tab, next to the code that causes them. Describe a dashboard and AI builds it on real data from your MCP servers and…

[→ All 43 in this category](ALL.md#prompts-skills--mcp)

**[⬆ back to top](#contents)**

## Databases, APIs & data

- [JSON Visualizer](https://github.com/faisalmuhammad/orca-json-visualizer) ★11 `faisalmuhammad.json-visualizer` - Explore JSON, JSONC, and YAML as interactive graphs beside editable source in Orca.
- [Datanoa Studio](https://github.com/thanhh2615/orca-datanoa) ★9 `thanhh2615.datanoa` - Database client & SQL studio for Orca: 12 built-in engines (PostgreSQL, MySQL, MariaDB, SQLite, CockroachDB, ClickHouse, MSSQL, Oracle, MongoDB, Redis,…
- [Autocomplete](https://github.com/actus7/orca-autocomplete) ★3 `actus7.autocomplete` - Gray inline suggestions as you type, powered by the AI provider you choose (OpenAI, Anthropic, OpenRouter, Mistral, Ollama or any compatible API), plus…
- [Dbt for Orca](https://github.com/mz-jy/orca-dbt) ★3 `mz-jy.dbt` - A data catalog for the dbt project in your workspace: explore models by folder, tag, schema or owner, read their docs, columns and tests, select with dbt…
- [Context Maps Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.context-maps-modeler` - Open .cm and .cm.json files as context maps: model bounded contexts and their relationships, and keep an agent's changes to the file merged with yours.
- [Kube Panel](https://github.com/bahachammakhi/kube-panel) ★2 `bahachammakhi.kube-panel` - Inspect Kubernetes beside your code: browse pods and deployments, search and filter container logs, expand JSON log fields, and inspect events and highlighted…
- [Ork DBclient](https://github.com/michelvelzr/ork-dbclient) ★2 `michelvelzr.ork-dbclient` - Explore and query PostgreSQL, MySQL, MariaDB, Percona, Microsoft SQL Server, SQLite and Redis from an Orca sidebar panel.
- [Team Topologies Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.team-topologies-modeler` - Open .tt and .ttm.json files as Team Topologies diagrams: model teams, their interactions and the flow of change, and keep an agent's changes to the file…

[→ All 42 in this category](ALL.md#databases-apis--data)

**[⬆ back to top](#contents)**

## Preview, docs & diagrams

- [N8n for Orca](https://github.com/faisalmuhammad/orca-n8n) ★14 `faisalmuhammad.n8n` - Open your local or Cloud n8n instance in Orca. Browse workflows, read-only previews, recent runs, and insights in the sidebar.
- [AsciiDoc Preview – PlantUML, Mermaid & Graphviz](https://github.com/schowave/orca-asciidoc-diagrams) ★4 `schowave.asciidoc-diagrams` - Live preview for AsciiDoc files with inline PlantUML, Mermaid and Graphviz diagrams, highlighted code and math. Renders fully offline: no server, no Java.
- [Draw.io](https://github.com/lindoo67/drawio-plugin) ★3 `lindoo67.drawio` - Create and edit draw.io flowcharts, architecture diagrams, and multi-page diagrams entirely offline in Orca, with an infinite canvas, collapsible sidebar,…
- [Better Markdown Preview](https://github.com/sumonta056/orca-better-markdown-preview) ★2 `sumonta056.better-markdown-preview` - Read and edit Markdown in one live preview: colored headings, organized lists, clean tables, highlighted code, callouts, front matter and Mermaid diagrams. To…
- [Markdown Colorize](https://github.com/hadisd/markdown-colorize) ★2 `hadisd.markdown-colorize` - A colorful, editable view for Markdown and MDX files: colored headings, code, math, diagrams, images, badges and an outline. Click a block to edit it.
- [MilkO Markdown](https://github.com/bigsy/milko) ★2 `bigsy.milko` - Edit Markdown directly in a rendered view, with local spelling and grammar checks powered by Harper. Includes Mermaid diagrams, maths, themes and recoverable…
- [Presentation Viewer](https://github.com/thailoc-dev/orca-pptx-viewer) ★2 `thailoc-dev.pptx-viewer` - Preview PowerPoint presentations (.pptx, .ppsx, .potx and macro-enabled forms) in Orca, with slide thumbnails, find, speaker notes, zoom and slide navigation.
- [3D Model Viewer](https://github.com/lifegood-acc/model-viewer-3d) ★1 `lifegood-acc.model-viewer-3d` - View 3D models in Orca without leaving it: GLB, PLY (meshes and point clouds), OBJ, STL, 3MF and Blender (.blend, read only). Orbit, zoom and pan, preset…

[→ All 70 in this category](ALL.md#preview-docs--diagrams)

**[⬆ back to top](#contents)**

## System, terminal & environment

- [OS Vitals](https://github.com/pblobp/orca-plugins) ★7 `pblobp.os-vitals` - A system monitor in the right sidebar and the status bar: live CPU, memory, network, disk, GPU, battery and processes.
- [Activity Monitor](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.activity-monitor` - Live CPU cores, memory, network, disk, GPU and processes in Orca's sidebar, with a health strip that warns before your computer locks up.
- [LocalDock](https://github.com/incompletebiped/orca-localdock) ★5 `incompletebiped.localdock` - Pull WordPress sites from cPanel servers over SSH, run them locally with DDEV, and sync changes back like Source Control.
- [SFTP Bridge](https://github.com/hygorfragas/sftp-bridge) ★4 `hygorfragas.sftp-bridge` - Dual-pane and tabbed SFTP browser for Orca SSH hosts and Remote Orca Servers with Remote-to-Remote streaming, pause/resume priority transfer queue,…
- [Agent Run Inspector Team](https://github.com/th-yong/agent-run-inspector) ★3 `th-yong.agent-run-inspector-team` - See which bot is doing what, who asked whom, and what is still waiting, on one timeline in Orca's sidebar, with this computer's CPU, memory and load read from…
- [Containers](https://github.com/rgarciade/orca-containers) ★2 `rgarciade.containers` - Manage your Docker engine (Colima, Docker Desktop, OrbStack, Podman, Rancher Desktop or any Docker context) and the Compose stacks, containers, ports and logs…
- [Feishu Agent Bridge](https://github.com/evanbiz08/feishu-agent-bridge) ★2 `evanbiz08.feishu-agent-bridge` - 在飞书 / Lark 里直接遥控本机与远程 SSH 的 Coding Agent！无需公网服务器，扫码一键创建机器人，支持流式卡片回复、安全确认、话题隔离与可插拔扩展。入口：主标签栏「+」→ Feishu Agent Bridge，或右上角机器人图标。
- [3D Modeler Precise](https://github.com/lifegood-acc/3d-modeler-precise) ★1 `lifegood-acc.3d-modeler-precise` - Solid parts from numbers: a .3dparam recipe becomes a closed 3D model, also as STEP. Fillets, chamfers and shells via OpenCascade (LGPL-2.1). Can be installed…

[→ All 46 in this category](ALL.md#system-terminal--environment)

**[⬆ back to top](#contents)**

## Notifications & integrations

- [Lark Bot Bridge](https://github.com/aliuda/orca-lark-bot) ★12 `aliuda.lark-bot-bridge` - Bridge a Feishu/Lark self-built bot over persistent WebSocket to your local Orca Bot.
- [Telegram Bridge](https://github.com/drecchia/orca-telegram-bridge) ★3 `drecchia.telegram-bridge` - Chat with your Orca bots from Telegram, on any device: one Telegram bot per Orca bot, access lists and roles, groups, voice messages, files both ways and an…
- [Telegram Bridge](https://github.com/henryma96/orca-telegram-bridge) ★3 `henryma96.telegram-bridge` - Two-way Telegram bot bridge that routes messages to your Orca bots and sends replies back.
- [Pomodoro](https://github.com/arnaudrinquin/orca-pomodoro) ★2 `arnaudrinquin.pomodoro` - A pomodoro timer in the status bar: click to start or pause, reset in one click, with a sound and a notification when a phase ends.
- [Bot Items Board](https://github.com/aliuda/orca-bot-items-board) ★1 `aliuda.bot-items-board` - Live right-sidebar workbench for Orca bots' Items: track open & needs-you items, inspect details, and act via secure per-bot webhook automation.
- [Pomodoro](https://github.com/fmcardoso/orca-pomodoro) ★1 `fmcardoso.pomodoro` - A pet tomato that counts your pomodoros: a status bar timer, an animated panel, a break after each focus, and a notification when each one ends.
- [Telegram Bridge](https://github.com/deaglepc/orca-telegram) ★1 `deaglepc.telegram-bridge` - Bind each Orca bot to its own Telegram bot, host multi-bot Telegram group chats, and sync conversations bidirectionally.
- [Agent Presence for Discord](https://github.com/aditya11201/orca-discord-agent-presence) `aditya11201.discord-presence` - Shows what your Orca agent fleet is doing on your Discord profile via local Rich Presence IPC, with privacy levels.

[→ All 14 in this category](ALL.md#notifications--integrations)

**[⬆ back to top](#contents)**

## Other tools

- [对话审查看板](https://github.com/ahang008/orca-review-board) ★76 `ahang008.review-board` - 把助手已回复的对话留在「待我审查」中间态，直到你回复或手动确认完成；支持按工作区筛选、快捷回复与底栏提醒，已完成模块默认隐藏。
- [Council](https://github.com/vukancekic/orca-council) ★17 `vukancekic.council` - Ask a question in the Council panel: Claude, GPT (Codex) and Gemini (agy) answer blind, a blind Claude chair judges, and you watch it live in an Orca tab.
- [Feeds](https://github.com/faisalmuhammad/orca-news-feeds) ★12 `faisalmuhammad.news-feeds` - A quiet place for RSS, Hacker News, and public Reddit feeds. Save what catches your eye and pick up where you left off.
- [GraphiQL for Orca](https://github.com/faisalmuhammad/orca-graphiql) ★10 `faisalmuhammad.graphiql` - A GraphiQL integration for Orca with saved sessions, named environments, schema exploration, and secure authentication.
- [Entire](https://github.com/petercr/orca-entire-extension) ★5 `petercr.entire` - Entire trails, findings and checkpoints for your Orca workspaces.
- [Now Playing](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.now-playing` - Control Spotify or Apple Music from Orca: now playing, controls, your library, search, queue and devices, in the sidebar. On a Mac it works with no setup;…
- [AtMem AI Architect](https://github.com/aetna000/atmem-ai-architect-orca) ★4 `aetna000.atmem-architect` - Explore a runnable AI example, create your own design and download project files inside Orca. Contact: hello@atmem.ai.
- [Claude Memory](https://github.com/pierreb40/claude-memory) ★4 `pierreb40.claude-memory` - What Claude Code remembers about the project in front of you, and what no longer holds: memories citing deleted code, broken links, entries Claude cannot see.…

[→ All 153 in this category](ALL.md#other-tools)

**[⬆ back to top](#contents)**

## Custom editors

- [Excalidraw](https://github.com/stablyai/orca-plugins/tree/main/plugins/excalidraw) 🏅 `stablyai.orca-excalidraw` - Draw and edit Excalidraw diagrams, Obsidian .excalidraw.md notes, and .excalidraw.svg and .excalidraw.png images in Orca.
- [Image Markup](https://github.com/stablyai/orca-plugins/tree/main/plugins/image-markup) 🏅 `stablyai.orca-image-markup` - Mark up images in Orca: pen, highlighter, arrow, box, ellipse, text, numbered steps and redaction. Save the markup into the image with the original kept…
- [Spreadsheet Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/spreadsheet) 🏅 `stablyai.orca-spreadsheet` - Open and edit Excel and OpenDocument spreadsheets in Orca's editor: cells, formulas, rows and columns, with undo. Saves .xlsx, .xlsm and .ods in place,…
- [SQLite Browser](https://github.com/stablyai/orca-plugins/tree/main/plugins/sqlite-browser) 🏅 `stablyai.orca-sqlite-browser` - Open SQLite databases in an editor tab: browse every table, view, index and trigger, and scroll or filter millions of rows. Read-only.
- [Word Document Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/docx) 🏅 `stablyai.orca-docx` - Read Word (.docx) documents in Orca: page layout, find, tracked changes, comments, links and zoom.

**[⬆ back to top](#contents)**

## App themes

- [Ayu for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/ayu-theme) 🏅 `stablyai.orca-ayu-theme` - Simple, bright and elegant: Ayu Light, Mirage and Dark app themes with matching code and terminal colors.
- [Catppuccin for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/catppuccin-theme) 🏅 `stablyai.orca-catppuccin-theme` - Soothing pastel themes for Orca: Mocha, Macchiato and Frappé for dark mode and Latte for light mode, covering the interface, code and terminal colors.
- [Dracula for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/dracula-theme) 🏅 `stablyai.orca-dracula-theme` - A dark application theme with Dracula’s vivid pink, purple, and green palette, plus matching terminal colors.
- [Dusk & Ember Themes](https://github.com/stablyai/orca-plugins/tree/main/plugins/dusk-ember) 🏅 `stablyai.orca-dusk-ember` - A violet dark theme and a warm light theme, with matching terminal colors.
- [GitHub Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-light-theme) 🏅 `stablyai.orca-github-light-theme` - A crisp white application theme inspired by GitHub's default light palette, with matching terminal colors.
- [GitHub Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-vscode-theme) 🏅 `stablyai.orca-github-vscode-theme` - GitHub's own VS Code themes: Light Default, Dark Default, Dark Dimmed and the high-contrast variants.
- [Gruvbox for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/gruvbox-theme) 🏅 `stablyai.orca-gruvbox-theme` - Retro warm dark and light application themes, with matching Gruvbox terminal colors.
- [Night Owl for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/night-owl-theme) 🏅 `stablyai.orca-night-owl-theme` - Sarah Drasner's Night Owl, tuned for late-night coding, and its Light Owl daytime companion.

[→ All 124 in this category](ALL.md#app-themes)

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
- [Media Viewer](https://github.com/sergei-popov/orca-media-viewer) ★3 `sergei-popov.media-viewer` - A media player in Orca's editor tabs: plays .mkv, .avi, .mka and .weba, which Orca cannot show (AVI is converted offline in the tab), and a full player view…
- [Catppuccin Icons](https://github.com/vincentferniot/catppuccin-orca-icons) `vincentferniot.catppuccin-icons` - Soothing pastel file and folder icons, in Catppuccin Latte (light) and Mocha (dark).
- [Im Material File Icons](https://github.com/im-adarsh/orca) `im-adarsh.im-material-icons` - Material file icons with shared assets and distinct light/dark mappings.
- [Im Studio File Icons](https://github.com/im-adarsh/orca) `im-adarsh.jetbrains-icons` - Pinned Apache-licensed JetBrains New UI and Classic file icons, with light/dark choices and clearly identified original fallbacks.
- [JetBrains Icons](https://github.com/arookieofc/jetbrains-icons) `arookieofc.jetbrains-icons` - Unofficial port of JetBrains file and folder icons for light and dark themes.

[→ All 12 in this category](ALL.md#icon-themes)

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

[→ All 56 in this category](ALL.md#language-support--syntax)

**[⬆ back to top](#contents)**

## UI translations (language packs)

- [Русский язык](https://github.com/kvdecvlt/orca-russian-language) ★3 `kvdecvlt.russian-language` - Полная русская локализация интерфейса Orca.
- [Українська](https://github.com/olegoliyar-cmd/orca-ukrainian) ★3 `olegoliyar-cmd.oliyar-uk` - Увесь інтерфейс Orca українською, кожна кнопка, меню і підказка. Оновлюється сам щодня: виходить нова версія Orca, і того ж дня переклад уже готовий. Зараз:…
- [Italiano](https://github.com/ebbop/orca-italiano) ★1 `ebbop.italiano` - JAI Studio · Spazi di lavoro, agenti e impostazioni di Orca nella tua lingua. 26.187 testi su 26.187 (100%), allineato a Orca 1.4.309. Pacchetto della…
- [Tiếng Việt cho Orca](https://github.com/dohaidang/orca-vietnamese-plugin) ★1 `dohaidang.vietnamese` - Dùng Orca bằng tiếng Việt: trò chuyện AI, cài đặt, Git, SSH và các công cụ làm việc. Gói ngôn ngữ cộng đồng, không chạy mã và không yêu cầu quyền truy cập.
- [繁體中文（台灣）完整修補](https://github.com/ainlee/orca_zh-hant) ★1 `ainlee.zh-hant-full-patch` - 以完整 zh-Hant catalog 提供 Orca 繁體中文（台灣）介面翻譯，作為 plugin 語系安裝（不修改內建語系檔）。
- [Bahasa Indonesia](https://github.com/vann-dev/orca-indonesian-plugin) `vann-dev.indonesian` - Antarmuka Orca dalam bahasa Indonesia.
- [Galician Language Pack (Galego)](https://github.com/galician-translators/orca-galician-language-pack) `galician-translators.galician-language-pack` - Complete Galician (gl) UI translation for Orca, following Proxecto Trasno and Real Academia Galega (RAG) conventions.
- [Italiano](https://github.com/matteoeusebi/orca-italiano) `matteoeusebi.italiano` - L’interfaccia di Orca in italiano: traduzione completa, glossario unico e controlli automatici. Allineata a Orca 1.4.309. Pacchetto della community, non…

[→ All 15 in this category](ALL.md#ui-translations-language-packs)

**[⬆ back to top](#contents)**

## Workspace VM recipes

- [Multipass VM Recipes](https://github.com/stablyai/orca-plugins/tree/main/plugins/multipass-recipes) 🏅 `stablyai.orca-multipass-recipes` - A reviewed starter lifecycle for disposable Multipass workspaces.
- [Docker VM](https://github.com/jargez/orca-recipes) ★7 `jargez.docker-vm` - Isolated development environments: each Orca workspace runs in its own Docker container on your machine, so toolchains, dependencies and the agents' work…
- [Fly.io Sprites](https://github.com/superfly/orca-sprites) ★5 `superfly.sprites` - Run each Orca workspace in its own Sprite, a persistent Linux VM from Fly.io. Adds Sprites under Run on > Per-Workspace Environment.
- [BoxCompute VMs](https://github.com/boxcompute/orca-plugin) ★1 `boxcompute.vm` - Run each Orca workspace on its own BoxCompute cloud VM, with Claude Code and Codex installed. Pick BoxCompute VM under Run on.
- [Lima VM Recipes](https://github.com/cemalkilic/lima-orca-vm-recipes) ★1 `cemalkilic.lima-recipes` - Disposable Lima VM workspaces: create, suspend, resume and destroy with limactl.
- [Upstash Box](https://github.com/upstash/box-orca-plugin) ★1 `upstash.upstash-box` - Experimental. Run each Orca workspace in its own Upstash Box, reached over SSH.
- [Anona Compute](https://github.com/anonalabs/anona-compute-orca) `anonalabs.anona-compute` - Run each Orca workspace in its own Anona Compute sandbox: a disposable cloud microVM that pauses when the workspace sleeps and is deleted with it.
- [Instabox](https://github.com/insforge/orca-instabox-plugin) `insforge.instabox` - Run each Orca workspace on its own Instabox cloud machine: created with the workspace, paused when it sleeps, deleted with it.

[→ All 11 in this category](ALL.md#workspace-vm-recipes)

**[⬆ back to top](#contents)**

## Games & fun

- [Orca Runner](https://github.com/stablyai/orca-plugins/tree/main/plugins/orca-runner) 🏅 `stablyai.orca-runner` - An offline endless runner game in Orca's sidebar, starring a little black-and-white orca.
- [Sidequest - Quick Games in Orca](https://github.com/faisalmuhammad/orca-sidequest) ★14 `faisalmuhammad.sidequest` - Refresh your mind with quick games while your agents work. One compact sidebar, with saved progress and room for more games.
- [Vinus Arcade](https://github.com/javiervinus/vinus-arcade-orca) ★2 `javiervinus.vinus-arcade` - Pixel art games for the wait between agents, in an office that is yours: your projects hang on the wall, your agents sit at the desks and call you when they…
- [DnB! Drop and Boom](https://github.com/thanut-suw-work/orca-dnb-plugin) `thanut-suw-work.dnb-drop-and-boom` - DnB!: Drop and Boom! falling-block puzzle game, playable offline in Orca's sidebar.
- [Orcatopia](https://github.com/tienne/orcatopia) `tienne.landmark-island` - A relaxing island-building game between tasks. Earn tickets from new worktrees, collect world landmarks, and decorate the land, rivers and sea.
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
