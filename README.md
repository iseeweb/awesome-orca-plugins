# Awesome Orca Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**English** | [简体中文](README.zh-CN.md)

> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.

Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. This list collects **691 plugins** (43 official, 648 community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.

This page shows the top picks of each category: the 8 plugins with the most GitHub stars (all of them when a category has fewer), plus hand-picked ones. **[See the full list of 691 plugins →](ALL.md)**

*Last updated: 2026-12-03. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.

## Contents

- [Getting started](#getting-started)
- [Agent monitoring & orchestration](#agent-monitoring--orchestration) (8 / 70)
- [Usage, quota & accounts](#usage-quota--accounts) (8 / 69)
- [Git, pull requests & code review](#git-pull-requests--code-review) (8 / 97)
- [Issues, tasks & project management](#issues-tasks--project-management) (8 / 42)
- [Prompts, skills & MCP](#prompts-skills--mcp) (8 / 19)
- [Databases, APIs & data](#databases-apis--data) (8 / 30)
- [Preview, docs & diagrams](#preview-docs--diagrams) (8 / 42)
- [System, terminal & environment](#system-terminal--environment) (8 / 26)
- [Notifications & integrations](#notifications--integrations) (8 / 11)
- [Other tools](#other-tools) (8 / 98)
- [Custom editors](#custom-editors) (5)
- [App themes](#app-themes) (8 / 98)
- [Terminal themes](#terminal-themes) (5)
- [Icon themes](#icon-themes) (8 / 9)
- [Language support & syntax](#language-support--syntax) (8 / 42)
- [UI translations (language packs)](#ui-translations-language-packs) (8 / 11)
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

- [Agent Inbox](https://github.com/felix-lj-ct/orca-agent-inbox) ★16 `felix-lj-ct.agent-inbox` - What your agents and scripts wait on you for, in one sidebar panel: workspaces they parked on the board with the reason, and the messages they sent. They call…
- [Office Tycoon for Orca](https://github.com/palulabs/orca-tycoon) ★10 `palulabs.office-tycoon` - Every agent on your Orca host as a little pixel worker in a tycoon-style office.
- [Agent Center](https://github.com/klausbegnis/agent-center) ★8 `klausbegnis.agent-center` - A tavern per project where your agents are characters acting out their work. Just watch them, or turn on the idle auto-battler: levels and loot, a settlement…
- [Agent Deck for Orca](https://github.com/1am/orca-agent-deck) ★8 `1am.agent-deck` - See at a glance which Orca agent needs you. Each pane gets a Stream Deck key that shows its state and focuses the pane when pressed.
- [Bot World](https://github.com/ddochi-nyang/bot-world-plugin) ★7 `ddochi-nyang.bot-world` - Virtual office & Pocket Pet visualizer for Orca bots and live sub-workers (read-only by default, opt-in Quick Send)
- [Pixel Base](https://github.com/chantawatthanyaphattharin/pixel-base) ★3 `chantawatthanyaphattharin.pixel-base` - An isometric pixel-art virtual office for your AI agents. Every agent running in Orca becomes a little office worker: it sits at a desk while it works, raises…
- [Agent Inbox](https://github.com/anthony-fp/orca-agent-inbox) ★2 `anthony-fp.agent-inbox` - Adds an Agent Inbox tab to the right sidebar. It gives a high-level view of the workspace plan, the questions waiting on your decision, and the bugs your…
- [Agent Network](https://github.com/erom/orca-plugin-agent-network) ★2 `erom.agent-network` - Let coding agents in an Orca workspace message each other: installs the teammate instructions for each harness and shows the agents of every workspace and…

[→ All 70 in this category](ALL.md#agent-monitoring--orchestration)

**[⬆ back to top](#contents)**

## Usage, quota & accounts

- [Fleet Monitor](https://github.com/mswdev/orca-fleet-monitor) ★49 `mswdev.fleet-monitor` - System monitor for Orca: live CPU usage, per-core load and memory usage (RAM, swap, memory pressure) for this computer and all your paired remote servers.…
- [Claude Accounts](https://github.com/baroned1707/orca-claude-accounts) ★13 `baroned1707.claude-accounts` - Add, label, update, remove and switch Claude Code accounts (one-year `claude setup-token` tokens kept in your system secret store), with token checks and…
- [Pitwall](https://github.com/sonthh/orca-pitwall) ★12 `sonthh.pitwall` - A live pit wall for your coding agents: context, cost, subagents and every tool call, in Orca's right sidebar. Read-only, local, no network.
- [Agent Pool & Test Queue](https://github.com/victorstochero/orca-agent-pool) ★8 `victorstochero.agent-pool` - Spread agent work across your Claude, Codex and other accounts by the quota each one has left, and run every test through one machine-wide queue so parallel…
- [Dev Toolbox](https://github.com/thailoc-dev/orca-dev-toolbox) ★5 `thailoc-dev.dev-toolbox` - 49 offline developer tools in Orca's sidebar: JWT, certificates, Docker run to Compose, JSON diff, TOML, secret redaction, LLM token counter, ANSI log…
- [Usage Insights](https://github.com/etherll/orca-usage-insights) ★5 `etherll.usage-insights` - Charts of your Claude Code, Codex and OpenCode token use and estimated API cost by day, project, model and machine, plus a Breakdown of what the spend went…
- [Skill Usage](https://github.com/brodesigns/orca-skill-usage) ★4 `brodesigns.skill-usage` - See which skills, MCP servers, agents and plugins of Claude Code, Codex and Gemini you really use, per project, and what the unused ones cost in context…
- [QuotaMax](https://github.com/desk36hq/quotamax) ★3 `desk36hq.quotamax` - Live quota pacing, model + thinking recommendations with Apply, and API-equivalent cost estimates across your AI coding subscriptions.

[→ All 69 in this category](ALL.md#usage-quota--accounts)

**[⬆ back to top](#contents)**

## Git, pull requests & code review

- [Regia](https://github.com/cryptosecco/orca-regia-plugin) ★27 `cryptosecco.regia` - A control room for your Orca bots: what waits on you, the queue, who works on what and how work flows from bots to pull requests. An optional state file adds…
- [DB Studio](https://github.com/oscarbotteri/orca-db-studio) ★14 `oscarbotteri.db-studio` - Browse and query PostgreSQL, MySQL/MariaDB and SQLite from Orca. Reads each worktree's .env to offer its database.
- [Enhance Prompt](https://github.com/cattfan/orca-enhance-prompt) ★9 `cattfan.enhance-prompt` - Turn rough ideas into project-aware prompts for your coding agents: 5 context levels (rules, stack, git, relevant code), multiple models with fallback,…
- [Git Control](https://github.com/satangbudsai/orca-git-extension) ★8 `satangbudsai.git-control` - A Git client inside Orca, with AI: commit graph, commits, merges with a side-by-side conflict resolver, interactive rebase, stashes and worktrees; GitHub,…
- [Beads](https://github.com/awallsr/orca-beads) ★5 `awallsr.beads` - Beads task tracking in Orca's sidebar: browse, create, claim, close and start tasks in their own worktrees.
- [MattWorkflow](https://github.com/cnzgray/orca-mattpocock-workflow) ★5 `cnzgray.mattpocock-workflow` - Matt Pocock workflow panel: ticket triage, backlog overview, environment checks, one-click prompt copy, and Orca worktree creation.
- [Pit Wall](https://github.com/juanpe/orca-pit-wall) ★5 `juanpe.pit-wall` - Read-only panel: who is waiting on you, who is working, the state of every worktree and the PRs that need you. Each agent state has its own icon, and only…
- [Git Log](https://github.com/emamalet/orca-git-log-panel) ★4 `emamalet.git-log` - Git log: commit graph, branches, filters, details and file diffs, with multi-select squash, fixup, drop, reword, interactive rebase, cherry-pick, revert and…

[→ All 97 in this category](ALL.md#git-pull-requests--code-review)

**[⬆ back to top](#contents)**

## Issues, tasks & project management

- [Beads Board](https://github.com/roflochinsky/beads-orca) ★36 `roflochinsky.beads` - Beads board, handoff previews, documents and personal history for local and explicitly mapped SSH workspaces.
- [Orchestra](https://github.com/joneszeng/orca-orchestra) ★5 `joneszeng.orchestra` - See and steer Orca orchestration runs on this computer or a saved server: a live task DAG, workers and decisions, with every write previewed before it is sent.
- [BMAD Tickets Viewer](https://github.com/ivanscm/bmad-tickets-viewer) ★4 `ivanscm.bmad-tickets-viewer` - Read-only viewer for BMAD tickets (initiatives, epics, stories) in the workspace's _bmad-output: a sidebar tree, a kanban board in an editor tab, planning…
- [OpenSpec](https://github.com/jameslatajan/orca-openspec) ★4 `jameslatajan.openspec` - OpenSpec in Orca: see a workspace's changes and specs (local or in a shared store), open a Kanban board, and start agents to explore, propose, apply, verify…
- [Simple Todo](https://github.com/csavur/simple-todo) ★3 `csavur.simple-todo` - A to-do list in the sidebar: Markdown to-dos with priorities, due days, tags and lists, tagged with your Orca projects, that you can hand to an agent and…
- [ToDos Board](https://github.com/uttam-gelot/orca-todos) ★3 `uttam-gelot.todos` - Personal to-dos with custom states, tags, priorities, due dates with reminders, projects, markdown notes, list and board views, and coding agents you start…
- [Agent Progress for Superpowers](https://github.com/erom/orca-plugin-agent-progress-sp) ★2 `erom.agent-progress-sp` - Requires Superpowers. Shows where each Superpowers plan stands, read from its spec, plan and ledger: the current project's tasks and agents, main checkout and…
- [ClickUp Tasks](https://github.com/gthjnk/orca-clickup-tasks) ★2 `gthjnk.clickup-tasks` - ClickUp in Orca's sidebar: see the tasks assigned to you, browse Spaces, Folders and Lists, and edit status, priority, due dates, assignees, checklists,…

[→ All 42 in this category](ALL.md#issues-tasks--project-management)

**[⬆ back to top](#contents)**

## Prompts, skills & MCP

- [Pstack for Orca (Upstream Sync)](https://github.com/yohaneowo/pstack-orca-sync) ★5 `yohaneowo.pstack-orca-sync` - Independently maintained community build of pstack by Lauren Tan, with validated upstream updates. Installs skills for Claude Code, Codex, Antigravity,…
- [Agent Skills](https://github.com/erom/orca-plugin-agent-skills) ★3 `erom.agent-skills` - Manage the skills of the open project for every agent Orca runs: search skills.sh, add from a repo or a local folder, remove, see which agent reads which skill.
- [Fluxcut](https://github.com/flux-ai-agent/fluxcut-plugin) ★3 `flux-ai-agent.fluxcut` - Sets up Fluxcut's MCP server and maker skill for Claude Code or Codex in a dedicated Orca terminal. Your agent drives the video steps; you approve them and…
- [Ballast](https://github.com/marcoronline/ballast-orca-plugin) ★1 `marcoronline.ballast` - Shows what weighs on your coding agent's context in a folder (plugins, skills, MCP servers, claude.ai connectors, memory) and turns each item on or off for…
- [Pstack skills (community port)](https://github.com/tauri-epo/pstack-orca) ★1 `tauri-epo.pstack-orca` - Community port of pstack, Lauren Tan's skill pack for rigorous agent work, with five skills by Matt Pocock. Installs the skills for Claude Code, Codex,…
- [Snippets](https://github.com/chrisluo5311/orca-snippet) ★1 `chrisluo5311.snippets` - Save reusable commands and prompts, search them, and send them to a terminal or copy them in one click.
- [Touchbar Claude](https://github.com/keltuo/touchbar-claude-orca) ★1 `keltuo.touchbar-claude` - Follow every agent Orca runs from Orca's status bar, and from the MacBook Touch Bar: jump to the agent that needs you, answer its permission prompt, send…
- [Agent Scheduler](https://github.com/gook-lab/orca-agent-scheduler) `gook-lab.agent-scheduler` - Sends a prompt to a Claude Code, Codex or Gemini CLI terminal in Orca at set times — every day, on weekdays, on picked days or dates, or every N minutes. It…

[→ All 19 in this category](ALL.md#prompts-skills--mcp)

**[⬆ back to top](#contents)**

## Databases, APIs & data

- [JSON Visualizer](https://github.com/faisalmuhammad/orca-json-visualizer) ★10 `faisalmuhammad.json-visualizer` - Explore JSON, JSONC, and YAML as interactive graphs beside editable source in Orca.
- [Datanoa Studio](https://github.com/thanhh2615/datanoa) ★7 `thanhh2615.datanoa` - Multi-engine database client & SQL studio for Orca: 12 built-in engines (PostgreSQL, MySQL, MariaDB, SQLite, CockroachDB, ClickHouse, MSSQL, Oracle, MongoDB,…
- [Dbt for Orca](https://github.com/mz-jy/orca-dbt) ★3 `mz-jy.dbt` - A data catalog for the dbt project in your workspace: explore models by folder, tag, schema or owner, read their docs, columns and tests, select with dbt…
- [Autocomplete](https://github.com/actus7/orca-autocomplete) ★2 `actus7.autocomplete` - Gray inline suggestions as you type, powered by the AI provider you choose (OpenAI, Anthropic, OpenRouter, Mistral, Ollama or any compatible API), plus…
- [Kube Panel](https://github.com/bahachammakhi/kube-panel) ★2 `bahachammakhi.kube-panel` - Inspect Kubernetes beside your code: browse pods and deployments, search and filter container logs, expand JSON log fields, and inspect events and highlighted…
- [Ork DBclient](https://github.com/michelvelzr/ork-dbclient) ★2 `michelvelzr.ork-dbclient` - Explore and query PostgreSQL, MySQL, MariaDB, Percona, Microsoft SQL Server, SQLite and Redis from an Orca sidebar panel.
- [DeepSeek Credit](https://github.com/hanyscz/orca-deepseek-credit) ★1 `hanyscz.deepseek-credit` - Shows your remaining DeepSeek credit in Orca's status bar. Czech and English. Only sends a balance request to api.deepseek.com.
- [JSON Canvas](https://github.com/molanojf/orca-json-canvas) ★1 `molanojf.json-canvas` - View and edit Obsidian-compatible .canvas boards in Orca: cards, notes, images, groups and connections, with the same look, navigation and file format.

[→ All 30 in this category](ALL.md#databases-apis--data)

**[⬆ back to top](#contents)**

## Preview, docs & diagrams

- [N8n for Orca](https://github.com/faisalmuhammad/orca-n8n) ★13 `faisalmuhammad.n8n` - Open your local or Cloud n8n instance in Orca. Browse workflows, read-only previews, recent runs, and insights in the sidebar.
- [AsciiDoc Preview – PlantUML, Mermaid & Graphviz](https://github.com/schowave/orca-asciidoc-diagrams) ★4 `schowave.asciidoc-diagrams` - Live preview for AsciiDoc files with inline PlantUML, Mermaid and Graphviz diagrams, highlighted code and math. Renders fully offline: no server, no Java.
- [Better Markdown Preview](https://github.com/sumonta056/orca-better-markdown-preview) ★2 `sumonta056.better-markdown-preview` - Read and edit Markdown in one live preview: colored headings, organized lists, clean tables, highlighted code, callouts, front matter and Mermaid diagrams. To…
- [Draw.io](https://github.com/lindoo67/drawio-plugin) ★2 `lindoo67.drawio` - Create and edit draw.io flowcharts, architecture diagrams, and multi-page diagrams entirely offline in Orca, with an infinite canvas, collapsible sidebar,…
- [MilkO Markdown](https://github.com/bigsy/milko) ★2 `bigsy.milko` - Edit Markdown directly in a rendered view, with local spelling and grammar checks powered by Harper. Includes Mermaid diagrams, maths, themes and recoverable…
- [Presentation Viewer](https://github.com/thailoc-dev/orca-pptx-viewer) ★2 `thailoc-dev.pptx-viewer` - Preview PowerPoint presentations (.pptx, .ppsx, .potx and macro-enabled forms) in Orca, with slide thumbnails, find, speaker notes, zoom and slide navigation.
- [BPMN & DMN Modeler (Experimental)](https://github.com/miragon/orca-modelers) ★1 `miragon.bpmn-modeler` - Experimental. Open .bpmn and .dmn files as diagrams: view, simulate and lightly model BPMN processes and DMN decisions, and see an agent's changes to the file…
- [HWP Viewer](https://github.com/choihjin/orca-hwp) ★1 `choihjin.hwp-viewer` - Read-only viewer for Hangul word processor documents (.hwp and .hwpx) inside Orca, drawn page by page with the rhwp engine. An independent project, not…

[→ All 42 in this category](ALL.md#preview-docs--diagrams)

**[⬆ back to top](#contents)**

## System, terminal & environment

- [OS Vitals](https://github.com/pblobp/orca-plugins) ★6 `pblobp.os-vitals` - A system monitor in the right sidebar and the status bar: live CPU, memory, network, disk, GPU, battery and processes.
- [Activity Monitor](https://github.com/aamonnaig4/orca-plugins) ★4 `aamonnaig4.activity-monitor` - Live CPU cores, memory, network, disk, GPU and processes in Orca's sidebar, with a health strip that warns before your computer locks up.
- [SFTP Bridge](https://github.com/hygorfragas/sftp-bridge) ★3 `hygorfragas.sftp-bridge` - Dual-pane and tabbed SFTP browser for Orca SSH hosts and Remote Orca Servers with Remote-to-Remote streaming, pause/resume priority transfer queue,…
- [Containers](https://github.com/rgarciade/orca-containers) ★2 `rgarciade.containers` - Manage your Docker engine (Colima, Docker Desktop, OrbStack, Podman, Rancher Desktop or any Docker context) and the Compose stacks, containers, ports and logs…
- [Cyber HQ Radar](https://github.com/peterhiroshi-hub/cyber-hq-radar) ★2 `peterhiroshi-hub.cyber-hq-radar` - All-in-one cyberpunk fleet command dashboard for Orca: live Bots, multi-host workers, real-time CPU/RAM/Disk/GPU gauges, engine mix icons, fullscreen…
- [Docker](https://github.com/serhii-f8/orca-docker) ★1 `serhii-f8.docker` - Manage Docker Compose projects and containers from Orca's sidebar: colour-coded status, Up/Stop/Restart/Down, live logs and a one-click shell.
- [Docker Logs](https://github.com/eskono/orca-docker-logs) ★1 `eskono.docker-logs` - Docker Compose inside Orca: discover root and nested configs, detect running stacks, resolve .env profiles, and inspect containers, live logs, stats and…
- [Proxmox](https://github.com/wizhelp/orca-proxmox) ★1 `wizhelp.proxmox-visualizer` - A Proxmox estate in Orca, through Proxmox Datacenter Manager or PVE and PBS directly (optionally over SSH): hosts and guests with live charts and disk use,…

[→ All 26 in this category](ALL.md#system-terminal--environment)

**[⬆ back to top](#contents)**

## Notifications & integrations

- [Lark Bot Bridge](https://github.com/aliuda/orca-lark-bot) ★6 `aliuda.lark-bot-bridge` - Bridge a Feishu/Lark self-built bot over persistent WebSocket to your local Orca Bot.
- [Telegram Bridge](https://github.com/henryma96/orca-telegram-bridge) ★3 `henryma96.telegram-bridge` - Two-way Telegram bot bridge that routes messages to your Orca bots and sends replies back.
- [Pomodoro](https://github.com/arnaudrinquin/orca-pomodoro) ★2 `arnaudrinquin.pomodoro` - A pomodoro timer in the status bar: click to start or pause, reset in one click, with a sound and a notification when a phase ends.
- [Telegram Bridge](https://github.com/drecchia/orca-telegram-bridge) ★2 `drecchia.telegram-bridge` - Chat with your Orca bots from Telegram, on any device: one Telegram bot per Orca bot, access lists and roles, groups, voice messages, files both ways and an…
- [Bot Items Board](https://github.com/aliuda/orca-bot-items-board) ★1 `aliuda.bot-items-board` - Live right-sidebar workbench for Orca bots' Items: track open & needs-you items, inspect details, and act via secure per-bot webhook automation.
- [Pomodoro](https://github.com/fmcardoso/orca-pomodoro) ★1 `fmcardoso.pomodoro` - A pet tomato that counts your pomodoros: a status bar timer, an animated panel, a break after each focus, and a notification when each one ends.
- [Ask-form](https://github.com/gabrielvidal1/ask-form-orca) `gabrielvidal1.ask-form` - See the forms your agents open with ask-form: a Forms panel with what waits for you, a status bar count, a notification per new form, the agent that asked,…
- [Feishu Agent Bridge](https://github.com/evanbiz08/feishu-agent-bridge) `evanbiz08.feishu-agent-bridge` - 将飞书 / Lark 机器人通过长连接接入本机 Orca Coding Agent（支持扫码一键创建）。使用方式：先打开任意会话/工作区，点击顶部主标签栏「+」选择 Feishu Agent Bridge，或展开右上角右侧布局选择机器人图标。

[→ All 11 in this category](ALL.md#notifications--integrations)

**[⬆ back to top](#contents)**

## Other tools

- [ChatStamp](https://github.com/iosrxwy/chatstamp) ★17 `iosrxwy.chatstamp` - Orca 里各个代理的会话结束时，把标题收成 MMDD｜类型｜主题。
- [Council](https://github.com/vukancekic/orca-council) ★16 `vukancekic.council` - Ask a question in the Council panel: Claude, GPT (Codex) and Gemini (agy) answer blind, a blind Claude chair judges, and you watch it live in an Orca tab.
- [Feeds](https://github.com/faisalmuhammad/orca-news-feeds) ★10 `faisalmuhammad.news-feeds` - A quiet place for RSS, Hacker News, and public Reddit feeds. Save what catches your eye and pick up where you left off.
- [GraphiQL for Orca](https://github.com/faisalmuhammad/orca-graphiql) ★9 `faisalmuhammad.graphiql` - A GraphiQL integration for Orca with saved sessions, named environments, schema exploration, and secure authentication.
- [Entire](https://github.com/petercr/orca-entire-extension) ★5 `petercr.entire` - Entire trails, findings and checkpoints for your Orca workspaces.
- [Claude Memory](https://github.com/pierreb40/claude-memory) ★4 `pierreb40.claude-memory` - What Claude Code remembers about the project in front of you, and what no longer holds: memories citing deleted code, broken links, entries Claude cannot see.…
- [Now Playing](https://github.com/aamonnaig4/orca-plugins) ★4 `aamonnaig4.now-playing` - Control Spotify or Apple Music from Orca: now playing, controls, your library, search, queue and devices, in the sidebar. On a Mac it works with no setup;…
- [AtMem AI Architect](https://github.com/aetna000/atmem-ai-architect-orca) ★3 `aetna000.atmem-architect` - Explore a runnable AI example, create your own design and download project files inside Orca. Contact: hello@atmem.ai.

[→ All 98 in this category](ALL.md#other-tools)

**[⬆ back to top](#contents)**

## Custom editors

- [Excalidraw](https://github.com/stablyai/orca-plugins/tree/main/plugins/excalidraw) 🏅 `stablyai.orca-excalidraw` - Draw and edit .excalidraw diagrams, and .excalidraw.svg and .excalidraw.png images, right in Orca's editor.
- [Image Markup](https://github.com/stablyai/orca-plugins/tree/main/plugins/image-markup) 🏅 `stablyai.orca-image-markup` - Mark up images in Orca: pen, highlighter, arrow, box, ellipse, text, numbered steps and redaction. Save the markup into the image with the original kept…
- [Spreadsheet Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/spreadsheet) 🏅 `stablyai.orca-spreadsheet` - Open and edit Excel and OpenDocument spreadsheets in Orca's editor: cells, formulas, rows and columns, with undo. Saves .xlsx, .xlsm and .ods in place,…
- [SQLite Browser](https://github.com/stablyai/orca-plugins/tree/main/plugins/sqlite-browser) 🏅 `stablyai.orca-sqlite-browser` - Open SQLite databases in an editor tab: browse every table, view, index and trigger, and scroll or filter millions of rows. Read-only.
- [Word Document Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/docx) 🏅 `stablyai.orca-docx` - Read Word (.docx) documents in Orca: page layout, find, tracked changes, comments, links and zoom.

**[⬆ back to top](#contents)**

## App themes

- [Ayu for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/ayu-theme) 🏅 `stablyai.orca-ayu-theme` - Simple, bright and elegant: Ayu Light, Mirage and Dark app themes with matching code and terminal colors.
- [Catppuccin for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/catppuccin-theme) 🏅 `stablyai.orca-catppuccin-theme` - Soothing pastel app themes for Orca: Mocha for dark mode and Latte for light mode, covering the interface and code colors.
- [Dracula for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/dracula-theme) 🏅 `stablyai.orca-dracula-theme` - A dark application theme with Dracula’s vivid pink, purple, and green palette, plus matching terminal colors.
- [Dusk & Ember Themes](https://github.com/stablyai/orca-plugins/tree/main/plugins/dusk-ember) 🏅 `stablyai.orca-dusk-ember` - A violet dark theme and a warm light theme, with matching terminal colors.
- [GitHub Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-light-theme) 🏅 `stablyai.orca-github-light-theme` - A crisp white application theme inspired by GitHub's default light palette, with matching terminal colors.
- [GitHub Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-vscode-theme) 🏅 `stablyai.orca-github-vscode-theme` - GitHub's own VS Code themes: Light Default, Dark Default, Dark Dimmed and the high-contrast variants.
- [Gruvbox for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/gruvbox-theme) 🏅 `stablyai.orca-gruvbox-theme` - Retro warm dark and light application themes, with matching Gruvbox terminal colors.
- [Night Owl for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/night-owl-theme) 🏅 `stablyai.orca-night-owl-theme` - Sarah Drasner's Night Owl, tuned for late-night coding, and its Light Owl daytime companion.

[→ All 98 in this category](ALL.md#app-themes)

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
- [Monospace Icons](https://github.com/faisalmuhammad/orca-monospace-icons) ★10 `faisalmuhammad.monospace-icons` - Monospace file icons for Orca, covering programming languages, documents, images, data files, and configuration files.
- [Media Viewer](https://github.com/sergei-popov/orca-media-viewer) ★2 `sergei-popov.media-viewer` - A media player in Orca's editor tabs: plays .mkv, .avi, .mka and .weba, which Orca cannot show (AVI is converted offline in the tab), and a full player view…
- [Catppuccin Icons](https://github.com/vincentferniot/catppuccin-orca-icons) `vincentferniot.catppuccin-icons` - Soothing pastel file and folder icons, in Catppuccin Latte (light) and Mocha (dark).
- [JetBrains Icons](https://github.com/arookieofc/jetbrains-icons) `arookieofc.jetbrains-icons` - Unofficial port of JetBrains file and folder icons for light and dark themes.
- [Symbols](https://github.com/vectorflight/symbols-orca-icon-theme) `vectorflight.symbols-icons` - The Symbols file icon theme by Miguel Solorio, ported from VS Code to Orca.
- [Unfancy file icons](https://github.com/alexesprit/orca-unfancy-file-icons) `alexesprit.unfancy-file-icons` - Generic category file icons in Octicons, Codicons, and Lucide, with one balanced palette for light and dark backgrounds.

[→ All 9 in this category](ALL.md#icon-themes)

**[⬆ back to top](#contents)**

## Language support & syntax

- [Erlang Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/erlang) 🏅 `stablyai.orca-erlang` - Syntax highlighting, comment toggling and bracket matching for Erlang source, headers and escripts.
- [Gleam Language](https://github.com/stablyai/orca-plugins/tree/main/plugins/gleam) 🏅 `stablyai.orca-gleam` - Syntax highlighting, comment toggling and bracket matching for Gleam files.
- [Godot Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/godot) 🏅 `stablyai.orca-godot` - Syntax highlighting for GDScript, Godot resources and shaders.
- [Haskell Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/haskell) 🏅 `stablyai.orca-haskell` - Syntax highlighting for Haskell, Literate Haskell and Cabal files.
- [HTTP Request Files](https://github.com/stablyai/orca-plugins/tree/main/plugins/http) 🏅 `stablyai.orca-http` - Syntax highlighting for .http and .rest request files, including JSON bodies.
- [JSP Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/jsp) 🏅 `stablyai.orca-jsp` - JavaServer Pages highlighting: scriptlets, expressions, directives, JSTL tags and EL inside HTML.
- [Julia Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/julia) 🏅 `stablyai.orca-julia` - Full Julia highlighting for .jl files: macros, string interpolation, types and docstrings.
- [LaTeX Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/latex) 🏅 `stablyai.orca-latex` - Syntax highlighting for LaTeX documents and packages.

[→ All 42 in this category](ALL.md#language-support--syntax)

**[⬆ back to top](#contents)**

## UI translations (language packs)

- [Українська](https://github.com/olegoliyar-cmd/orca-ukrainian) ★3 `olegoliyar-cmd.oliyar-uk` - Інтерфейс Orca українською: повний переклад рядків Orca 1.4.282 (26 125 ключів).
- [Italiano](https://github.com/ebbop/orca-italiano) ★1 `ebbop.italiano` - JAI Studio · Spazi di lavoro, agenti e impostazioni di Orca nella tua lingua. 23.959 testi su 23.959 (100%), allineato a Orca 1.4.287. Pacchetto della…
- [繁體中文（台灣）完整修補](https://github.com/ainlee/orca_zh-hant) ★1 `ainlee.zh-hant-full-patch` - 以完整 zh-Hant catalog 提供 Orca 繁體中文（台灣）介面翻譯，作為 plugin 語系安裝（不修改內建語系檔）。
- [Bahasa Indonesia](https://github.com/vann-dev/orca-indonesian-plugin) `vann-dev.indonesian` - Antarmuka Orca dalam bahasa Indonesia.
- [Italiano](https://github.com/matteoeusebi/orca-italiano) `matteoeusebi.italiano` - L'interfaccia di Orca in italiano: traduzione completa con glossario unico, allineata a Orca 1.4.287. Pacchetto della community, non ufficiale.
- [Polski](https://github.com/eszetael/orca-polski) `eszetael.polski` - Polskie tłumaczenie interfejsu Orca, dopasowane do wersji 1.4.263 (100% pokrycia). Pakiet społecznościowy (Eszetael_Lab).
- [Tiếng Việt cho Orca](https://github.com/dohaidang/orca-vietnamese-plugin) `dohaidang.vietnamese` - Dùng Orca bằng tiếng Việt: trò chuyện AI, cài đặt, Git, SSH và các công cụ làm việc. Gói ngôn ngữ cộng đồng, không chạy mã và không yêu cầu quyền truy cập.
- [Türkçe (English)](https://github.com/husrevkorpe/orca-turkce) `husrevkorpe.turkce` - Turkish translation of the Orca interface. Short labels also show the original English in parentheses, so menus stay easy to match with English docs.

[→ All 11 in this category](ALL.md#ui-translations-language-packs)

**[⬆ back to top](#contents)**

## Workspace VM recipes

- [Multipass VM Recipes](https://github.com/stablyai/orca-plugins/tree/main/plugins/multipass-recipes) 🏅 `stablyai.orca-multipass-recipes` - A reviewed starter lifecycle for disposable Multipass workspaces.
- [Docker VM](https://github.com/jargez/orca-recipes) ★5 `jargez.docker-vm` - Isolated development environments: each Orca workspace runs in its own Docker container on your machine, so toolchains, dependencies and the agents' work…
- [Fly.io Sprites](https://github.com/superfly/orca-sprites) ★4 `superfly.sprites` - Run each Orca workspace in its own Sprite, a persistent Linux VM from Fly.io. Adds Sprites under Run on > Per-Workspace Environment.
- [BoxCompute VMs](https://github.com/boxcompute/orca-plugin) ★1 `boxcompute.vm` - Run each Orca workspace on its own BoxCompute cloud VM, with Claude Code and Codex installed. Pick BoxCompute VM under Run on.
- [Lima VM Recipes](https://github.com/cemalkilic/lima-orca-vm-recipes) ★1 `cemalkilic.lima-recipes` - Disposable Lima VM workspaces: create, suspend, resume and destroy with limactl.
- [Upstash Box](https://github.com/upstash/box-orca-plugin) ★1 `upstash.upstash-box` - Experimental. Run each Orca workspace in its own Upstash Box, reached over SSH.
- [Anona Compute](https://github.com/anonalabs/anona-compute-orca) `anonalabs.anona-compute` - Run each Orca workspace in its own Anona Compute sandbox: a disposable cloud microVM that pauses when the workspace sleeps and is deleted with it.
- [Instabox](https://github.com/insforge/orca-instabox-plugin) `insforge.instabox` - Run each Orca workspace on its own Instabox cloud machine: created with the workspace, paused when it sleeps, deleted with it.

[→ All 11 in this category](ALL.md#workspace-vm-recipes)

**[⬆ back to top](#contents)**

## Games & fun

- [Orca Runner](https://github.com/stablyai/orca-plugins/tree/main/plugins/orca-runner) 🏅 `stablyai.orca-runner` - An offline endless runner game in Orca's sidebar, starring a little black-and-white orca.
- [Sidequest - Quick Games in Orca](https://github.com/faisalmuhammad/orca-sidequest) ★13 `faisalmuhammad.sidequest` - Refresh your mind with quick games while your agents work. One compact sidebar, with saved progress and room for more games.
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
