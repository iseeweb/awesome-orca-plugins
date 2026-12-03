# Awesome Orca Plugins: full list [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**English** | [简体中文](ALL.zh-CN.md)

> A curated list of plugins, themes and resources for [Orca](https://github.com/stablyai/orca), the agent development environment by Stably.

Orca has a plugin system since 1.4: app and terminal themes, icon themes, syntaxes, language packs, custom editors, sidebar panels, commands and workers that react to agent events. This list collects **691 plugins** (43 official, 648 community) that pass Orca's catalog checks, grouped by what they do and sorted by GitHub stars.

Every plugin in Orca's official and community catalogs, regenerated weekly. **[← Back to the curated list](README.md)**

*Last updated: 2026-12-03. Not affiliated with Stably.* Note: this list is about Orca by Stably, not [Orca Note](https://github.com/sethyuan/awesome-orcanote), OrcaSlicer or the GNOME Orca screen reader.

## Contents

- [Getting started](#getting-started)
- [Agent monitoring & orchestration](#agent-monitoring--orchestration) (70)
- [Usage, quota & accounts](#usage-quota--accounts) (69)
- [Git, pull requests & code review](#git-pull-requests--code-review) (97)
- [Issues, tasks & project management](#issues-tasks--project-management) (42)
- [Prompts, skills & MCP](#prompts-skills--mcp) (19)
- [Databases, APIs & data](#databases-apis--data) (30)
- [Preview, docs & diagrams](#preview-docs--diagrams) (42)
- [System, terminal & environment](#system-terminal--environment) (26)
- [Notifications & integrations](#notifications--integrations) (11)
- [Other tools](#other-tools) (98)
- [Custom editors](#custom-editors) (5)
- [App themes](#app-themes) (98)
- [Terminal themes](#terminal-themes) (5)
- [Icon themes](#icon-themes) (9)
- [Language support & syntax](#language-support--syntax) (42)
- [UI translations (language packs)](#ui-translations-language-packs) (11)
- [Workspace VM recipes](#workspace-vm-recipes) (11)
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
- [Agent Profiles](https://github.com/erom/orca-plugin-agent-profiles) ★2 `erom.agent-profiles` - Launch Orca's agents with saved profiles: model, effort, extra arguments and, for Claude, a provider such as Ollama or OpenRouter.
- [Before / After](https://github.com/manasbhati24/orca-before-after) ★2 `manasbhati24.before-after` - Saves the Figma screens your agent changes and lets you blink between before and after versions.
- [Bot Inbox](https://github.com/ablause/orca-bot-inbox) ★2 `ablause.bot-inbox` - Every item your Orca bots wait on you for, in one sidebar panel, what needs you first. Answer a bot's question from the panel, snooze an item until tomorrow…
- [Bot Office](https://github.com/tornadodai/orca-bot-office) ★2 `tornadodai.bot-office` - 2.5D illustrated office tower + built-in Bot Talent Market (24 official templates, 1-click sanitized bundle sharing, upvotes & native hire), interactive…
- [Stream Deck Bridge](https://github.com/crilofer/orca-streamdeck) ★2 `crilofer.streamdeck-bridge` - Shows your agents and bots on an Elgato Stream Deck: their status on keys, and taps that open a workspace or a bot, go to an agent or start one.
- [WeChat ClawBot](https://github.com/lukechu88/orca-weixin) ★2 `lukechu88.weixin-clawbot` - Connect WeChat ClawBot (official Tencent iLink protocol) directly to your local Orca bots — QR login, multi-bot routing, and media transfer with zero cloud…
- [Agent Claude Managed](https://github.com/erom/orca-plugin-cma) ★1 `erom.agent-claude-managed` - Browse your Claude Managed Agents and drive their sessions from Orca.
- [Agent Headquarters](https://github.com/ozzy-e/agent-headquarters) ★1 `ozzy-e.agent-headquarters` - Your Orca agents at work in a 3D office. Every workspace becomes a person at a desk in one of twelve US tech hubs — New York, the Bay Area, Seattle, Austin…
- [Agent World for Orca](https://github.com/vdhoangson/orca-agent-world) ★1 `vdhoangson.agent-world` - Every agent on your Orca host as a little pixel creature: fish in an aquarium, farmers in a field or astronauts on a space station.
- [AhaKey Bridge](https://github.com/jake-101/ahakey-x1) ★1 `jake-101.ahakey` - MacOS only. Requires the separately installed and running ahakey-daemon on the same Mac. Mirrors Orca agent status onto the AhaKey X1 light bar: blue sweep…
- [Antigravity Swarm Hive](https://github.com/wujiahu/antigravity-swarm-hive) ★1 `wujiahu.antigravity-swarm-hive` - Read-only pixel-art honeycomb visualizer for Google Antigravity Swarms and subagent runs in Orca: animated Hive stage, thread overview, message board, SVG…
- [B-Side](https://github.com/icaceresc/b-side) ★1 `icaceresc.b-side` - Listen to and manage your own music collection from Orca while you build with agents. On your PC or in your OneDrive, with synced lyrics, three skins and a DJ…
- [Backdrop](https://github.com/irozuku/backdrop) ★1 `irozuku.backdrop` - Sets an image as a background (wallpaper) behind Orca's terminals and agent chats, tinted to match the light or dark theme. Installs from the directory show…
- [Bot Items Board](https://github.com/penguinwokrs/orca-items-board) ★1 `penguinwokrs.items-board` - A wide board of every Orca bot's Items by status, narrowed by request (chat), with each Needs you question, its history and the bot's suggested replies one…
- [Bot Mascots](https://github.com/manomilano/orca-mascots) ★1 `manomilano.mascots` - Twenty glossy marine mascots for your Orca bots. Pick one, choose a background and shape, and save it as a bot picture.
- [CodeGraph Index](https://github.com/and3r817/orca-codegraph) ★1 `and3r817.codegraph` - Unofficial. Builds the CodeGraph index of each new workspace and holds the agent until the index is ready.
- [Flightdeck for Orca](https://github.com/asterysk/orca-flightdeck) ★1 `asterysk.flightdeck` - Every Orca coding agent on one screen: see what is running, what needs you and what failed, answer agents in place, open a full-width view, and drive it all…
- [Muse Chat](https://github.com/ghoulghoulgo/orca-muse-chat) ★1 `ghoulghoulgo.muse-chat` - Chat with Muse, your personal agent, from Orca's sidebar — with live presence (connected + what Muse is doing) and two-way sync with the main chat.
- [Open Artifact](https://github.com/jimliu/open-artifact-orca) ★1 `jimliu.open-artifact` - Live, editable, commentable artifacts (slides, designs, whiteboards, docs, dashboards) from the agents in your Orca terminals: pages open in Orca's browser,…
- [Pipeline](https://github.com/augustovicente/orca-pipeline) ★1 `augustovicente.pipeline` - Staged workflows for your agents: plan, build, test and review chained in one agent session.
- [Plane for Orca](https://github.com/decadance-dance/orca-plane) ★1 `decadance-dance.plane` - Your open Plane work items in Orca's sidebar: see what is assigned to you, read an item, and start a coding agent on it in a new workspace. Plane Cloud or…
- [Pod](https://github.com/favasconcelos/ftools-orca-pod) ★1 `favasconcelos.pod` - A right-sidebar dashboard of every running agent: see what needs you, what is running and what is done, and jump to it in one click.
- [Power Sessions](https://github.com/rr235/orca-power-sessions) ★1 `rr235.power-sessions` - See what every Claude and Codex agent is doing and how much it has used, compact long terminal sessions, and run your dev scripts.
- [Sidebar Player](https://github.com/glaicer/orca-sidebar-player) ★1 `glaicer.sidebar-player` - Watch videos in Orca's sidebar while agents work: files from your own folders, or YouTube videos and playlists. Playback pauses when an agent finishes or…
- [Traffic Light](https://github.com/angelcrown24/orca-traffic-light) ★1 `angelcrown24.traffic-light` - Observe agent activity, sync shared capabilities, and connect agents on demand.
- [WakaTime for Orca](https://github.com/nknwns/orca-wakatime) ★1 `nknwns.wakatime` - Unofficial WakaTime integration: tracks time on focused files, saves, terminals, the built-in browser and AI agents while Orca is in focus. Data goes only to…
- [Agent CLI Permissions](https://github.com/klcd/agent-cli-permissions) `klcd.agent-permissions` - Inspect canonical .agents/permissions/*.yml CLI command rules (DENY > ASK > ALLOW), test commands against permission groups, and sync them into the native…
- [Agent Roster](https://github.com/balakumardev/orca-agent-roster) `balakumardev.agent-roster` - Orca's Activity view in its own sidebar pane, with real session titles and shortcuts to cycle between agents.
- [Agent Split](https://github.com/aminechr54/orca-agent-split) `aminechr54.agent-split` - One shortcut to split the focused terminal to the right and start your coding agent (claude, codex, or any command) in the new pane. Two configurable slots,…
- [Agent-queue-kit probe](https://github.com/yeleup/agent-queue-kit-probe) `yeleup.agent-queue-kit-probe` - Temporary probe: checks catalog install and auto-update for a future plugin. It only shows its version in the status bar.
- [Agents Director](https://github.com/kyino-pan/agents-director) `kyino-pan.agent-activity` - A rolling seven-day timeline of publicly observed Orca agent states and session summaries.
- [AgY Swarm Panel](https://github.com/437204933/orca-agy-swarm-panel) `437204933.agy-swarm-panel` - Live Google Antigravity (AgY) Swarm monitor in Orca's right sidebar with Overview, Members, Live Transcript, and Board.
- [AI Factory](https://github.com/websolutionfalcon/orca-aif) `websolutionfalcon.ai-factory` - AI Factory workflow in Orca: quick /aif commands for the workspace agent and live plan, roadmap and setup status in the status bar and the right sidebar.
- [Auto Collapse](https://github.com/rolottr/orca-collapse) `rolottr.auto-collapse` - Collapses sidebar projects you have already checked: nothing unread, no agent working or waiting, and not the workspace you are in. Projects open again when…
- [Bot Projects Board](https://github.com/aprilvkuo/bot-projects-board) `aprilvkuo.bot-projects-board` - Right-sidebar dashboard that follows the active Orca bot, discovers and takes over both Orca-managed and external (agy/claude/codex) sessions, and supports…
- [Colab GPU (Community) for Orca](https://github.com/vzxxbacq/orca-colab) `vzxxbacq.colab` - Give Claude Code, Codex and your other Orca agents a Google Colab GPU: launch T4, L4 or A100 runtimes, sync code, run training jobs and pull results back.
- [Coordinator Board](https://github.com/hseunghwan/orca-coordinator-board) `hseunghwan.coordinator-board` - Group agent sessions by project and answer the ones waiting for you, from a sidebar panel or a full-width dashboard tab.
- [Design canvas](https://github.com/lilykos/orca-design) `lilykos.design-canvas` - Where people and agents design together: HTML artboards on a canvas, with comments, edits and tweaks the agent revises.
- [Event Storming Modeler](https://github.com/miragon/orca-modelers) `miragon.event-storming-modeler` - Open .storm files as Event Storming boards: model with stickies, notes and arrows, and keep an agent's changes to the file merged with yours.
- [Island for Orca](https://github.com/leo-ni88/orca-island) `leo-ni88.agent-island` - A notch-style island for Orca on macOS: see which agents need you, finished or failed at a glance, and jump straight to them.
- [Jig](https://github.com/jig-harness/orca-plugin) `jig-harness.jig` - Wakes Jig's dispatcher when an agent stops for input or finishes in a repository that uses Jig, and shows what the tick did.
- [Kittens Arcade](https://github.com/angtdiaz/kittens-arcade) `angtdiaz.kittens-arcade` - Pixel art games played by kittens, for the wait between agents: Catching Kittens, Kitten Pairs and Kitten Maze. Coins from every game buy coats and hats for…
- [Luban Chat](https://github.com/eppen/luban-orca-plugin) `eppen.luban-chat` - Run the Luban coding agent in a sidebar panel over ACP — no terminal, no borrowed agent slot.
- [Orcaffein](https://github.com/canhta/orcaffein) `canhta.orcaffein` - Keeps your MacBook awake with the lid closed while Orca agents work. macOS only.
- [PI Workflow Status](https://github.com/dom8509/pi-workflow-status) `dom8509.pi-workflow-status` - Monitor Pi workflows powered by pi-agent-suite in Orca: an Activity list of agents with workflow chips, and the selected agent's pipeline with done, current…
- [Pixtuoid para Orca](https://github.com/icaceresc/pixtuoid-orca-windows) `icaceresc.pixtuoid-office` - Opens a floating pixel-art office on Windows where your Orca agents, their workers and subagents appear as coworkers: the official Pixtuoid office, or…
- [Pod](https://github.com/erlhon9/orca-pod) `erlhon9.pod` - See and steer every Orca workspace and agent session on one map
- [Project Board · 项目看板](https://github.com/l1155665/orca-project-board) `l1155665.project-board` - A local board for Orca Bot Items: scan project progress, filter cards, and read item activity.
- [Project Canvas](https://github.com/chiduk/orca-canvas) `chiduk.project-canvas` - See your projects as avatars on a free-form canvas: drag, group, and watch what each agent is doing.
- [Projects & Sessions](https://github.com/simplycreatecode/projects-sessions-sidebar) `simplycreatecode.projects-sessions-sidebar` - Your projects with every agent session under them, live or past: status, title and age, newest first. Click to jump to a live session or resume a closed one;…
- [Pulse](https://github.com/matteoeusebi/orca-pulse) `matteoeusebi.pulse` - What is happening in the project you are looking at: orchestration progress, agent chats, scheduled automations and an optional written plan.
- [Putt Request](https://github.com/aamonnaig4/orca-plugins) `aamonnaig4.putt-request` - Pixel-art mini golf in Orca's sidebar for the wait between agents. Offline and solo, with a private leaderboard.
- [Roundtable](https://github.com/yubinfengjjd/orca-roundtable) `yubinfengjjd.roundtable` - Native-chat roundtable meetings: invoke $roundtable in Orca chat. The host agent orchestrates independent proposals, cross-examination and explicit-version…
- [Seodraft](https://github.com/ch0rch/seodraft-orca) `ch0rch.seodraft` - Run your seodraft content pipeline from Orca: pipeline, content map, evidence, profile, agent routines and a feed of what your agents do in seodraft.
- [Session Board](https://github.com/yoshhiide/orca-plugin-session-board) `yoshhiide.session-board` - Track Bot work and regular Orca sessions together in the sidebar.
- [Talkback](https://github.com/callumjmac/orca-talkback-plugin) `callumjmac.talkback` - Hear your coding agents talk back. Forwards workspace focus and agent status to the local orca-talkback daemon, which speaks a short summary of each finished…
- [TAPD 待办](https://github.com/li363920783/orca-tapd-todo) `li363920783.tapd-todo` - 在 Orca 右栏查看指派给你的 TAPD 缺陷与需求，筛选、看详情，并一键派给 Orca agent。View TAPD bugs and stories assigned to you in Orca: filter, read details, and dispatch one to an agent.
- [Test Runner](https://github.com/h00ns/test-runner-for-orca) `h00ns.test-runner` - Run your workspace's tests from the sidebar, re-run the related ones when an agent finishes, and send failures back to the agent. Vitest, Jest, Playwright,…
- [Tilawa](https://github.com/abdelrahmanaboegela/orca-tilawa) `abdelrahmanaboegela.tilawa` - Quran recitation for Orca: hundreds of reciters or your own files, playing while your agents work.
- [Wardley Maps Modeler](https://github.com/miragon/orca-modelers) `miragon.wardley-maps-modeler` - Open .wmap and .owm files as Wardley maps: place components on the evolution axis, draw their dependencies, and keep an agent's changes to the file merged…
- [Workspace Namer](https://github.com/zifengjiang/orca-workspace-namer) `zifengjiang.workspace-namer` - Renames a conversation tab once its agent stops, using what that conversation was asked to do. Workspaces keep their names.
- [微信 ClawBot](https://github.com/loqiu/orca-wechat-bridge) `loqiu.wechat-binding` - 将本人微信的一对一对话连接到所选 Orca Bot。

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
- [Agent Accounts](https://github.com/anhvangiang/orca-agent-accounts) ★2 `anhvangiang.agent-accounts` - Pick which Claude Code and Codex account each repo, workspace or tab runs its agents on, using the accounts you added in Orca. Move a running Claude tab to…
- [Grazr](https://github.com/senadaruc/orca-grazr) ★2 `senadaruc.grazr` - Auto-rotates the System default Claude Code account across your hosts when a usage window is nearly spent (grazr engine), with OS toasts.
- [Painel de Trabalho](https://github.com/diegohonorio/orca-painel) ★2 `diegohonorio.painel-trabalho` - See what you worked on by day, week and month (Claude Code and Codex time, tokens, estimated cost, commits, pomodoro, to-dos), the chats open in each folder,…
- [Quota Panel](https://github.com/sleet1k/orca-quota-panel) ★2 `sleet1k.quota-panel` - Track OpenRouter free-tier RPD & live RPM pace plus paid USD balance, runway, and 30m–30d model analytics in Orca's sidebar and status bar. Works standalone…
- [Vapi Orca](https://github.com/atherrehan/orca-vapi) ★2 `atherrehan.vapi` - Unofficial, read-only Vapi console for Orca: browse assistants, calls, transcripts, tool calls and costs next to your code. Not affiliated with Vapi.
- [Worktree Load](https://github.com/gaspardmoindrot/orca-worktree-load) ★2 `gaspardmoindrot.worktree-load` - What each worktree costs your Mac: memory and CPU of its agents, MCP servers, dev servers and Docker containers, in Orca's right sidebar, with a Stop button…
- [Account Failover](https://github.com/mel0day/account-failover) ★1 `mel0day.account-failover` - Automatic zero-polling subscription account failover on 5-hour and weekly quota limits across Antigravity, Claude, Codex, OpenCode, and Devin.
- [Agy-dart Monitor for Orca](https://github.com/ghxxaqtv/agy-dart-monitor) ★1 `ghxxaqtv.agy-dart-monitor` - Unofficial Orca sidebar & status-bar monitor for Antigravity agy-dart (by zou172866): live context window, KV cache, estimated token cost, session performance…
- [Antigravity Auto-Switcher](https://github.com/syharipf/orca-agy-rotator) ★1 `syharipf.antigravity-rotator` - Account rotation and auto-resume for Antigravity on Orca ADE. Switches to lowest-usage account upon rate limits (429 / RESOURCE_EXHAUSTED).
- [Antigravity Flow](https://github.com/mqnoy/orca-antigravity-flow) ★1 `mqnoy.antigravity-flow` - Agile workflows, multi-agent pipelines, isolated account switching, customizable personas, feature usage monitoring, and Orca Workspace Board integration for…
- [Antigravity Usage](https://github.com/devdog-lab/antigravity_usage_plugin) ★1 `devdog-lab.antigravity-usage` - Unofficial macOS plugin that shows Antigravity CLI quota usage in Orca.
- [Bot Metrics](https://github.com/ngoclinh93qt/orca-bot-metrics) ★1 `ngoclinh93qt.bot-metrics` - See where your agents' tokens go: start-up context, tool output, re-reads and runs that found no work, per bot, station, PR and run, with a replay of every…
- [Bot Spend Tracker](https://github.com/guilhermehs2/bot-metrics) ★1 `guilhermehs2.bot-spend-tracker` - Cost, time and results of your Orca bots per week or month, where the money goes, and savings ideas, in any currency. Exact cost for Claude Code; token-based…
- [Claude Trajectory](https://github.com/chrisluo5311/orca-claude-trajectory) ★1 `chrisluo5311.claude-trajectory` - What a Claude Code session did, request by request: prompts, model requests, tool calls and subagents, with tokens and timing, in Orca's light and dark…
- [Cloudflare Relay](https://github.com/truongthanhquan/orca-cloudflare-relay-plugin) ★1 `truongthanhquan.cloudflare-relay` - Connect Orca Mobile to this desktop from anywhere through your free Cloudflare account. After installing, click "Set up relay" (cloud icon) in the status bar…
- [Mail Desk](https://github.com/nik45114/mail-desk) ★1 `nik45114.gmail-desk` - Multi-account mail panel for Gmail, Outlook and IMAP/SMTP, with a companion MCP server. Preview: Google test access or your own OAuth client; Outlook needs…
- [OpenRouter Usage](https://github.com/lilykos/orca-openrouter-usage) ★1 `lilykos.openrouter-usage` - Track OpenRouter credits and runway in your Orca sidebar: spend and tokens by day, model and token mix, a 26-week activity heatmap, spend and limits per API…
- [Quiet Usage](https://github.com/jiang-xiaoxing/orca-quiet-usage) ★1 `jiang-xiaoxing.quiet-usage` - Minimalist, Orca-native usage, segmented multi-account quota, and reference cost sidebar. Auto-detects bound Orca accounts and Pi, with a 70-day heatmap and…
- [Steno spec](https://github.com/rizanw/steno-spec) ★1 `rizanw.steno` - Shorthand specs in your agent panel: spec-driven development that is agent-agnostic and token-efficient.
- [Account Keys](https://github.com/brezzashen/brezzaorca) `brezzashen.account-keys` - Twelve account slots: Alt+F1 to Alt+F12, the palette or the sidebar panel open a new terminal tab in the focused workspace that runs the slot’s own command,…
- [Account Token Tracker](https://github.com/tksuns12/account-token-tracker) `tksuns12.account-token-tracker` - Track per-account quota % vs real API dollar value ($/mo), visualize model cost mix, and detect silent quota nerfs week-over-week.
- [Agent Pipeline](https://github.com/alexander-64/orca-pipeline) `alexander-64.agent-pipeline` - Plan coding tasks in YAML or on a visual map, run them across agents, and send changes to a second agent for review. If an agent hits its quota, a fallback…
- [Agent Token Monitor](https://github.com/shenkegs/orca-agent-token-monitor) `shenkegs.agent-token-monitor` - Live tokens/second for the current Orca agent session — opencode, pi, omp or any agent Orca tracks — with per-step rates, token breakdowns and list-price…
- [Agent Trace](https://github.com/jalarrea2/orca-agent-trace) `jalarrea2.agent-trace` - A live, animated run view of your agents: every active workspace as a tree of agents and subagents with state, model, tokens, estimated cost and duration, a…
- [AGY Usage](https://github.com/heycqing/orca-agy-usage) `heycqing.agy-usage-local` - Local lightweight Antigravity CLI (agy) quota monitor in the Orca status bar.
- [AI Token Ranking](https://github.com/quddlr9015/ai-token-ranking) `quddlr9015.ai-token-ranking` - Token usage, cost and leaderboards for every AI you code with (Claude, GPT, Gemini, Grok, DeepSeek, Qwen and more), by person and by country on a world map.…
- [AI 用量](https://github.com/zhanxiaogao/orca-ai-usage) `zhanxiaogao.ai-usage` - 统计本机 Claude Code、Codex、Antigravity 与 Gemini CLI 的 Token 用量、估算费用与生成速度。
- [Antigravity Usage](https://github.com/fbqweasd/orca-antigravity-usage) `fbqweasd.antigravity-usage` - Antigravity (agy) quota in Orca: a single status-bar chip and panel with quota cards, inline settings, used or remaining display, trends, and optional…
- [Antigravity Usage](https://github.com/marciusmcflay/antigravity-usage) `marciusmcflay.antigravity-usage` - Mostra a cota de uso do Antigravity no rodapé e em um painel lateral com grupos de modelos e tempo de reset.
- [Auto Compact](https://github.com/devopsfortunato/orca-auto-compact) `devopsfortunato.auto-compact` - Automatically compacts idle CLI agent terminal sessions when live context usage crosses a configurable threshold (default 200k) across all Orca harnesses.
- [Claude Auto-switch](https://github.com/ivanmunozruiz/orca-claude-autoswitch) `ivanmunozruiz.claude-autoswitch` - Switches Orca to another Claude account you added in Orca when the active one nears its 5-hour or weekly limit. It never reads or stores tokens: Orca signs in…
- [Claude Pin](https://github.com/tourbut/claude-pin) `tourbut.claude-pin` - Pin a Claude Code account to each project. Agents Orca launches in a pinned project start with that account. Unofficial; not affiliated with or endorsed by…
- [CLIProxy Usage](https://github.com/shumkov/orca-cliproxy-usage) `shumkov.cliproxy-usage` - Codex and Claude account usage, across local and SSH-connected CLIProxy hosts.
- [Command Code Usage](https://github.com/harsh97/command-code-usage) `harsh97.command-code-usage` - Shows Command Code subscription usage in Orca: one status bar item with your tightest limit, and a panel with the 5-hour window, the weekly window and your…
- [Droid Usage](https://github.com/111e111/orca-droid-usage) `111e111.droid-usage` - Factory Droid quota usage in the Orca status bar. Click to refresh the five-hour, weekly and monthly windows.
- [Droid Usage for Orca](https://github.com/houdunwang/orca-droid-usage) `houdunwang.droid-usage` - 在 Orca 状态栏查看 Droid 剩余额度和重置时间。
- [Durumari Context](https://github.com/durumari-cloud/orca-durumari-context) `durumari-cloud.durumari-context` - Browse and search your Durumari Context from the sidebar: clouds, spaces and documents. Sign in with your Durumari account in the browser.
- [GenCode Usage](https://github.com/flybywind2/gencode-usage) `flybywind2.gencode-usage` - Shows GenCode (Genspark) token/cost usage and credit pool tier (GREEN/YELLOW/RED/EXHAUSTED) in the Orca status bar and sidebar panel, locally or over SSH.
- [Go Quota](https://github.com/bawakul/orca-go-quota) `bawakul.go-quota` - Your OpenCode Go plan usage — rolling, weekly and monthly quota with reset times — in a sidebar panel and the status bar. Uses your API key, not the…
- [Live Usage](https://github.com/apple-ouyang/orca-live-usage) `apple-ouyang.live-usage` - Live decode speed (tok/s), cache-hit rate, TTFT, and recent turn cost across local AI coding agents (Claude Code, Codex, Pi, Grok, DSH, Droid) in Orca's…
- [LLM Router for Orca](https://github.com/addisflava/orca-llm-router) `addisflava.llm-router` - Use all your subscriptions and API credits from any provider and coding plan on any agent in Orca, in one place, without leaving Orca. Features multi-key…
- [Magpie Quotas](https://github.com/renhaha6/magpie-orca-quotas) `renhaha6.magpie-quotas` - 在 Orca 底部状态栏与侧边栏中实时显示 Magpie 配置的 AI 订阅配额与重置时间（支持本机与 Tailscale/局域网远程访问）。
- [Muse Usage](https://github.com/harsh97/muse-usage) `harsh97.muse-usage` - Shows your Muse subscription usage (window and weekly) in Orca's status bar — percent used and time to reset. It reads the local muse CLI, which must be…
- [NaN Credits](https://github.com/javierorp/orca-nan-credits) `javierorp.nan-credits` - Shows your NaN Cloud credit usage in Orca's status bar, with a panel for the billing period, remaining and pack credits, per-model usage and your API key.…
- [NeuralWatt Usage](https://github.com/rzkmak/orca-neuralwatt-usage) `rzkmak.neuralwatt-usage` - NeuralWatt quota, spend and credit balance in Orca's status bar.
- [OMP Usage](https://github.com/spgsroot/orca-usage-plugin) `spgsroot.omp-usage` - Token-usage dashboard for the local omp corpus: stacked daily chart with series toggles, per-model table, corpus totals, and a status-bar item with today's…
- [OpenCode TPS](https://github.com/reisen7/orca-tps) `reisen7.opencode-tps` - Shows how fast an agent is generating in Orca's status bar: tokens per second for the turn that just finished, or a live estimate while OpenCode writes.…
- [OpenRouter Key Usage](https://github.com/pepodev/orca-openrouter-key-usage) `pepodev.openrouter-key-usage` - See spend, budget limits, local history and individual request costs with a standard OpenRouter key.
- [OpenSpec Pulse](https://github.com/dos2locos/openspec-pulse) `dos2locos.openspec-pulse` - Track OpenSpec changes, tasks, specs and shared stores in Orca's sidebar and board. Review agent commands and local Claude/Codex usage, in English, Spanish or…
- [Orchina](https://github.com/davide97g/orchina) `davide97g.orchina` - Kawaii orca dials for your Claude, Codex and Cursor usage windows, your agent sessions and subagents in orbit, and what your subscription is worth at API…
- [Pi Token 用量](https://github.com/bourras6ue/orca-pi-token-usage) `bourras6ue.pi-token-usage` - 跟随当前 Orca 工作区（支持本机与已配对远端服务器）展示 Pi 会话总用量、活跃模型汇总、每轮与逐请求明细及折叠原文。
- [Pixel Office](https://github.com/lielinah/orca-pixel-office) `lielinah.pixel-office` - A pixel-art office where every Orca agent is a character and every project gets a room, with account badges and a usage limits board.
- [Quota Dashboard](https://github.com/gaket/orca-quota-dashboard) `gaket.quota-dashboard` - Read local quota, import snapshots, or refresh an explicitly configured private SSH quota feed. The worker runs with your OS access.
- [Straude for Orca](https://github.com/alexesprit/orca-straude) `alexesprit.straude` - Straude daily spend, token usage, profile and rankings in Orca.
- [Token Pulse](https://github.com/wilsonliu123/orca-token-used) `wilsonliu123.token-pulse` - Real-time token usage, generation TPS, live model cost, and 5h/weekly quota gauges across Claude Code, Codex, Gemini, and Antigravity. Reads local agent…
- [Tube](https://github.com/net-runners-com/tube) `net-runners-com.tube` - YouTube in Orca's sidebar: browse, search and watch videos, Shorts and live streams, with a Lofi music-player mode, captions, playlists and your account.…
- [Usage Companion](https://github.com/renanluiz/usage-companion) `renanluiz.limits-tracker` - Your Claude 5-hour and weekly limits, your pace through the week, skill use and daily tokens.
- [Usage Status Bar (Codex · Claude · AGY)](https://github.com/jajaspider/orca-usage-statusbar) `jajaspider.usage-statusbar` - Displays remaining Codex, Claude, and Antigravity (agy) usage limits in Orca's bottom status bar, card dashboard panel, and mobile web view.
- [Workflow-Fortschritt](https://github.com/patrickschababerle/orca-plugins) `patrickschababerle.workflow-progress` - Fortschritt laufender Claude-Code-Workflows nach Tasks statt Agent-Aufrufen: Phasen, Laufzeit, Restzeit, Modelle, Tokens, Mitlesen einzelner Agents und Sprung…
- [Worktree-Skills](https://github.com/allgorithm/worktree-skills) `allgorithm.worktree-skills` - Shows each worktree's skills, disk usage, and running agents. Unload renames SKILL.md to SKILL.md.unloaded and deletes nothing.
- [ZAI Usage](https://github.com/pinion05/coffinfish) `pinion05.zai-usage` - GLM Coding Plan usage and time until each limit resets, in the sidebar and the status bar.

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
- [Notes](https://github.com/eliasjnior/orca-worktree-notes) ★4 `eliasjnior.worktree-notes` - Notion-style Markdown notes for each worktree, in the right sidebar.
- [Rich Presence for Discord](https://github.com/jondmarien/orca-discord-presence) ★4 `jondmarien.discord-presence` - Shows your Orca workspace, branch and agent state on your Discord profile. Every field is opt-in. Not affiliated with Discord.
- [Artifacts](https://github.com/santii90/orca-plugin-artifact-viewer) ★3 `santii90.artifact-viewer` - Lists the claude.ai Artifacts and Orca chat visuals Claude made in this repo's worktrees, in the right sidebar, and opens them in Orca's browser with one click.
- [Diff Breakdown](https://github.com/adamthewilliam/orca-diff-breakdown) ★3 `adamthewilliam.diff-breakdown` - See a branch's changes broken down by kind: runtime, tests, contracts, DB migrations, CI/CD, config, dependencies and docs, with each kind's share of the…
- [Git Toolbox](https://github.com/serhii-f8/orca-gittoolbox) ★3 `serhii-f8.git-toolbox` - A full Git panel for Orca: commit graph with branch labels, branch tree with incoming and outgoing counts, commit details and diffs, staging and commits,…
- [Mobile Launchpad](https://github.com/juanpe/orca-mobile-launchpad) ★3 `juanpe.mobile-launchpad` - Build & Run the active worktree's iOS or Android app on a simulator, emulator or phone (cable or Wi-Fi), from Orca's status bar.
- [Assets Library](https://github.com/faisalmuhammad/orca-assets-library) ★2 `faisalmuhammad.assets-library` - Automatically discover agent-generated images, videos, SVGs, Markdown and HTML in your current Orca worktree and its associated chat folders.
- [Azure DevOps](https://github.com/kloppers-labs/orca-azure-devops) ★2 `kloppers-labs.azure-devops` - Unofficial. Azure DevOps in Orca: a board you can work in, one-click agents, and work items, pull requests, pipelines and wikis.
- [Line Blame](https://github.com/yeonjin1357/orca-line-blame) ★2 `yeonjin1357.line-blame` - Git blame for each line, GitLens style: click a line to see who changed it, when and why, then step back through the commits that changed it before.
- [Multi-Repo Git Overview](https://github.com/gino8080/orca-git-overview) ★2 `gino8080.git-overview` - For a folder of independent git repos, each with its own .git and no shared parent. See which have pending changes, are behind their remote or sit on a…
- [OpenSpec](https://github.com/cmdaltctr/orca-plugin-openspec) ★2 `cmdaltctr.openspec` - See your OpenSpec changes on one board inside Orca. Each change shows its stage, planning files and task progress, across the current worktree and its sibling…
- [PR Tour](https://github.com/adamthewilliam/orca-pr-tour) ★2 `adamthewilliam.pr-tour` - Understand a PR, then tour its diff in the order that explains it. For each PR waiting on you, your agent writes a guide: what, why and the impact, risk and…
- [Scripts](https://github.com/eliasjnior/orca-script-runner) ★2 `eliasjnior.script-runner` - Run your worktree's orca.yaml scripts from the right sidebar.
- [Task Launcher](https://github.com/rr235/orca-task-launcher) ★2 `rr235.task-launcher` - Run the GitHub issues from your projects using custom prompts. Start any open issue in its own branch and worktree with your default agent, right from a side…
- [Touch Bar for Orca](https://github.com/ricardogranar/orca-touch-bar) ★2 `ricardogranar.touch-bar` - Orca on the MacBook Pro Touch Bar: one tap for a new worktree, agent or terminal, search and dictation, and a bar that follows the tab on screen and tells you…
- [Agent Relay](https://github.com/carlosmanueldiaz/agent-relay) ★1 `carlosmanueldiaz.agent-relay` - Clean sequential handoff loop for coding agents using Git and short .relay.md contracts: Plan with edge cases, Implement in a clean session, Read-Only Review…
- [Claude Processes](https://github.com/naitsric/orca-claude-procesos) ★1 `naitsric.claude-procesos` - Monitor for Claude Code sessions, the processes they start and the ones left orphaned, and the Git worktrees left open, with a verdict on which to close. In…
- [Copilot CLI Chat (Community)](https://github.com/simplycreatecode/github-copilot-for-orca-ade) ★1 `simplycreatecode.copilot-chat-agent` - A chat panel for the official GitHub Copilot CLI, which you install and sign in to separately (needs a Copilot subscription). Independent project, not…
- [Forrrk](https://github.com/lazyjerry/orca-forrrk) ★1 `lazyjerry.forrrk` - 在 Orca 右側邊欄檢視 workspace 所在儲存庫的唯讀 git 資訊與忽略變更設定，並一鍵用 Fork 開啟。
- [Git Controls](https://github.com/jodac/orca-git-controls) ★1 `jodac.git-controls` - IDE-style Git controls for Orca: a branches panel and Git menu to switch, create, merge, rebase, compare and delete branches in the focused workspace, with…
- [Git Graph](https://github.com/ky1ezer0/orca-git-graph) ★1 `ky1ezer0.git-graph` - Searchable, auto-refreshing Git graph with confirmed Git actions and one-click remote fetch for local Orca workspaces.
- [GitHub Issues](https://github.com/niraj-khatiwada/orca-plugin-git) ★1 `niraj-khatiwada.github-issues` - See the current workspace's GitHub issues in Orca's right sidebar, using your GitHub CLI login.
- [GitHub Workbench](https://github.com/jamesjfoong/orca-plugin-github-workbench) ★1 `jamesjfoong.github-workbench` - Browse GitHub issue relationships, pull requests, Actions checks, and release status from an Orca sidebar panel.
- [HayBrains Git](https://github.com/omerfarukgzr/orca-git-plugin) ★1 `omerfarukgzr.git-panel` - IntelliJ IDEA-style Git: commit, Log graph, diffs and blame.
- [Kerjan](https://github.com/oddieradhie/orca-kerjan) ★1 `oddieradhie.kerjan` - Kerjan issue tracker sidebar panel, status bar counter, ticket updates, and worktree creation for Orca.
- [Multica](https://github.com/everlightlabs/orca-plugin-multica) ★1 `everlightlabs.multica` - Browse, filter, and update Multica work items, and launch Orca worktrees and agents directly from tickets.
- [OpenSpec Board](https://github.com/ibazylchuk/orca-plugin-openspec-board) ★1 `ibazylchuk.openspec-board` - Kanban board for OpenSpec spec-driven development: every change by stage with task progress, next step, ticket and GitHub pull requests. Apply and Finish send…
- [Pull Requests for GitHub](https://github.com/ablause/orca-github-pull-requests) ★1 `ablause.github-pull-requests` - The pull request of the focused workspace in Orca's sidebar: what blocks the merge, the conversation with its images, checks, files and commits. The pull…
- [SideNote for Orca](https://github.com/divlook/orca-sidenote) ★1 `divlook.sidenote` - A sidebar panel that automatically saves Markdown notes for each project and worktree
- [SVN](https://github.com/jameslatajan/orca-svn) ★1 `jameslatajan.svn` - Subversion in Orca: see a working copy's changes, then update, commit, revert, add, resolve and diff from a sidebar panel.
- [Unity Tools](https://github.com/vidosen/orca-unity-tools) ★1 `vidosen.unity-tools` - Unity integrations for Orca: worktree setup hooks that share Library with the primary checkout, and a Dev Drive guide for Windows.
- [Agent Config Sync](https://github.com/rodrigorodrigo/orca-agent-config-sync) `rodrigorodrigo.agent-config-sync` - Alpha: back up and restore AI-agent configuration through a git repository.
- [Agent Preflight](https://github.com/chilango74/orca-agent-preflight) `chilango74.agent-preflight` - Run a configurable preparation command before terminal agents start in local Git workspaces.
- [AGY Swarm Bridge](https://github.com/jozoko/orca-plugin-agy) `jozoko.agy-swarm` - Google Antigravity (/swarm) live dashboard, share/branch git worktree bridge, presets, Codex review launcher, and MCP server for Orca.
- [Backlog Tasks](https://github.com/ngxuancam/orca-backlog) `ngxuancam.backlog-tasks` - Nulab Backlog in Orca: your issues, filters, details with linked issues and pull requests, attachments, and one-click hand-off to an agent with a skill.
- [Bot Context Sync](https://github.com/acture/bot-context-sync) `acture.bot-context-sync` - Keeps a shared Git repository of bot context in sync across your computers, mounts each bot's role folder, marks every bot folder with the device it runs on,…
- [Bot Kanban Board](https://github.com/guilatrova/bot-kanban-board) `guilatrova.bot-kanban-board` - See every Orca bot's open Items and pull requests on one board, answer what needs you, and merge in one click.
- [Changes and PR](https://github.com/andypeters/orca-changes-and-pr) `andypeters.changes-and-pr-sidebar` - Git changes and GitHub pull requests for local and remote workspaces in one Orca sidebar tab.
- [ClickUp](https://github.com/gabrielalmir/orca-clickup) `gabrielalmir.clickup` - Tarefas do ClickUp, worktrees e sessões de agentes na sidebar do Orca.
- [Commit Review Tree](https://github.com/dwenking/commit-file-tree) `dwenking.commit-file-tree` - Review AI-generated commits like a PR: unpushed work as file trees (by commit, combined, or by dependencies), line comments, reviewed checkmarks, risk flags,…
- [Control Room](https://github.com/gusainhimanshu/orca-control-room-plugin) `gusainhimanshu.control-room` - Control room: who hands work to whom, what waits on you (decision gates answered after a confirm), every agent by product, each product's pull requests and…
- [CV Hub](https://github.com/lamtuanvu/cv-hub-orca-plugin) `lamtuanvu.cv-hub` - Browse CV Hub repositories and pull requests in Orca: read diffs, checks and review history, submit reviews, and search code. Signs in with CV Hub in your…
- [DESIGN.md](https://github.com/sotoru/orca-designmd) `sotoru.designmd` - Lint the workspace's DESIGN.md with Google's design.md linter, preview its colors, type, spacing and components, see what changed since the last commit, and…
- [Diff Viewer](https://github.com/phs0901/orca-diff-viewer) `phs0901.diff-viewer` - GitHub-style "Files changed" review of a Git branch in an Orca tab: file tree, unified or side-by-side diffs, the commit list, Viewed checkboxes, and a merge…
- [Finline](https://github.com/dennib/finline) `dennib.finline` - Git graph for the active worktree: branches, tags and remotes in colored lanes, commit details, and git actions from a right-click.
- [Folder Sessionizer](https://github.com/balakumardev/orca-folder-sessionizer) `balakumardev.folder-sessionizer` - Fuzzy-pick a project folder in a native floating picker and open it in Orca as a terminal, a Claude or Codex agent, or a new worktree.
- [Gh Focus](https://github.com/chimeyrock999/orca-github-plugins) `chimeyrock999.gh-focus` - For GitHub repos: the issue, pull request and Actions runs of the workspace you're in, beside your code. Read, comment, review and rerun without leaving the…
- [Git Graph](https://github.com/thanhtrung5763/orca-git-graph) `thanhtrung5763.git-graph` - View a graph of your Git history and run common Git actions from it. Based on neo-git-graph.
- [Git Graph](https://github.com/tuna-etech/gitgraph-orca) `tuna-etech.git-graph` - A commit graph for the focused workspace's Git repository: history, diffs, compare, and everyday Git actions.
- [Git Graph Diff](https://github.com/victorhmh18713/orca-git-graph-diff) `victorhmh18713.git-graph-diff` - Multi-repo Git Graph & Diff viewer for Orca (local & SSH): visualize branch commit graphs, auto-follow active workspaces, inspect working-tree diffs, and…
- [Git History](https://github.com/moseoh/orca-git-history) `moseoh.git-history` - Git history in an editor tab: commits, changed files and side-by-side diffs for your workspace or one file.
- [Git Insights](https://github.com/thriftykapila/git-insights) `thriftykapila.git-insights` - See who wrote each line of a file (git blame), with hover details and per-commit info.
- [Git Issues, PRs & Branches](https://github.com/nhangen/orca-plugins) `nhangen.git-issues` - Show GitHub issues, pull requests, and git branches for the currently loaded repository in Orca's sidebar.
- [Git Logs](https://github.com/tienne/orca-plugins) `tienne.git-logs` - Explore Git logs in a visual Git tree and commit graph. Compare changes in a read-only side-by-side diff and run confirmed Git actions in Orca.
- [Git Source Control](https://github.com/rekanara/git-source-control-orca-plugin) `rekanara.git-source-control` - VS Code-style Source Control for folders with many Git repositories: every repository's branch, changes and diff in Orca's sidebar, with commit, stage by…
- [GitHub Explorer](https://github.com/hds-vdomingos/orca-github-explorer) `hds-vdomingos.github-explorer` - Run GitHub Actions, review and merge pull requests, and manage issues from the Orca sidebar for your focused worktree.
- [GitHub Notifications](https://github.com/hsnils/orca-github-notifications) `hsnils.github-notifications` - Review requests, mentions and other unread GitHub notifications in an Orca sidebar panel.
- [GitHub Trending](https://github.com/cplog/trending-for-orca) `cplog.github-trending` - Discover trending GitHub repositories, save projects and copy their Git links.
- [GitScope](https://github.com/hackoak/gitscope) `hackoak.gitscope` - VS Code-style Source Control, GitLens-style history and GitHub pull requests in Orca's sidebar: stage single lines and hunks, browse a commit graph, manage…
- [Hostslot](https://github.com/ryusenkei-inc/hostslot) `ryusenkei-inc.hostslot` - Schedules what parallel agents share on one machine: heavy commands wait for free memory and CPU, each worktree's dev server gets its own port, and you see…
- [JB Git](https://github.com/mcxinyu/jb-git-orca-plugin) `mcxinyu.jb-git-panel` - IntelliJ IDEA-style Git: commit, Log graph, diffs and blame.
- [Jira Branch Link](https://github.com/danielcech/orcajiraplugin) `danielcech.jira-branch-link` - Finds the Jira issue key (e.g. PROJ-123) in the focused workspace's branch name, shows it in the status bar, opens it in Jira and shows the issue in a sidebar…
- [Jira Day Report](https://github.com/guraur/orca-jira-day-report) `guraur.jira-day-report` - Tracks which tickets you worked on from your Orca worktrees (git commits, focused workspace, agent activity) and shows them in a week calendar next to what is…
- [Kickoff](https://github.com/samfaina/orca-kickoff) `samfaina.kickoff` - Stop pasting tickets into your agent. Pick a GitHub, Jira or Linear task and Kickoff starts it in a fresh worktree, with a prompt filled from your template.
- [Markdown Themes](https://github.com/marcelofrau/orca-markdown-themes) `marcelofrau.markdown-themes` - Read-only Markdown preview in 42 page themes (Tinta's ten plus classics like GitHub, Solarized, Nord, Catppuccin), 260 code block themes and Mermaid diagrams…
- [Merge & Review](https://github.com/computerhof/orca-merge-review) `computerhof.merge-review` - Review branches and agent workspaces before you merge, predict conflicts, merge, resolve conflicts block by block in a wide tab, and hand reviews or conflicts…
- [No Worktrees](https://github.com/rolottr/orca-no-worktrees) `rolottr.no-worktrees` - Stops Orca from creating Git worktrees so you work in each project's main checkout. Folder workspaces are not affected.
- [Pinboard](https://github.com/namnameeroo/orca-pinboard) `namnameeroo.claude-pinboard` - The Claude pinboard pane for Orca: the focused workspace's latest Claude session as cards (branch, background tasks, intent tree, PRs and links, docs, prompt…
- [Pod](https://github.com/mrksoftware/orca-pod) `mrksoftware.pod` - Agent queue: dictate or type a task, Pod hands it to an agent (new worktree, folder or bot) and shows at a glance what is queued, running, waiting for you or…
- [PR Radar](https://github.com/ninjars/orca-pr-radar) `ninjars.pr-radar` - Your open pull requests and the reviews asked of you, across every repository, in a section per repository. Flags what needs you: failing checks, conflicts,…
- [PR Review](https://github.com/geromendez135/orca-pr-review) `geromendez135.pr-review` - Review a branch's PR changes in a file tree: mark files and single changes as viewed, see whole files, search with Cmd+F, and send line comments to your agent.
- [Project PRs](https://github.com/fladioarmandika/orca-gh-plugin) `fladioarmandika.project-prs` - Every open pull request of the GitHub repos inside an Orca project, grouped by task across repos: review with diffs, merge in order (backend first) or when…
- [PRs](https://github.com/shakechi/orca-prs) `shakechi.prs` - Shows your pull requests and the reviews requested from you, grouped by what to do next. Reads GitHub through the gh command.
- [PRs, Actions and Releases Status](https://github.com/cmdaltctr/orca-plugin-prs-actions-releases-status) `cmdaltctr.release-status` - Shows the pull requests, GitHub Actions checks and release state of the project in your focused Orca workspace. It is for developers who ship from GitHub.…
- [Review Desk](https://github.com/sheaguev/orca-review-desk) `sheaguev.review-desk` - PR reviews inside Orca: an AI walkthrough that groups the PR by idea, real diffs in your editor colours, inline comments, GitHub viewed sync, and a worktree…
- [S-Git](https://github.com/qobyn/s-git-extension) `qobyn.s-git` - Git client panel: multi-branch commit graph, hunk staging, side-by-side diff, merge/rebase and file log. Follows the focused workspace.
- [Session Check](https://github.com/brodesigns/orca-session-check) `brodesigns.session-check` - See at a glance which of your Orca worktrees still have uncommitted files, unpushed commits, stashes or a running agent, and which sessions are safe to close.…
- [Session Radar](https://github.com/vribeirocmp/session-radar) `vribeirocmp.session-radar` - Every recent worktree in one list: what needs you, what's running, where each one left off. Search every session, fork one, or attach it to the one you're in.
- [Session Status for Claude Code](https://github.com/estalions/claude-code-session-status) `estalions.claude-code-session-status` - Claude Code's statusline for Orca: folder, git state, model, effort, context, edits and the next /loop trigger of every conversation, in the status bar and a…
- [Session Tree](https://github.com/rmrfmybrain/orca-session-tree) `rmrfmybrain.session-tree` - Chats with or without a worktree, and every open agent session in one tree by project, native chats included: what is working, what waits for you, what…
- [Sleeping Worktrees](https://github.com/unisol1020/sleeping-worktrees) `unisol1020.sleeping-worktrees` - A sidebar tab listing only sleeping worktrees; click one to wake it.
- [Source Control](https://github.com/iamfaist/orca-source-control) `iamfaist.source-control` - Manage every Git repository in your workspace from one sidebar. Stage files, commit, switch branches, and pull or push. Follow merges in a resizable graph,…
- [Task Bridge (Linear, Jira & Notion)](https://github.com/carlosmanueldiaz/task-bridge) `carlosmanueldiaz.task-bridge` - Unified issue-to-worktree dispatcher for Linear, Jira, and Notion. Hydrates subtasks and Acceptance Criteria, auto-routes multi-repo workspaces via…
- [The Lobby](https://github.com/lilykos/orca-the-lobby) `lilykos.the-lobby` - See every agent in every worktree in one live view: pixel people in a room per project, who needs you or seems stuck, org charts of who started whom, and…
- [Wake](https://github.com/kennedytedesco/wake) `kennedytedesco.wake` - A Git panel that works like GitHub Desktop: commit exactly the lines you want, send review notes to your agent, read each commit like a pull request, and…
- [WeCom Bridge](https://github.com/wqliang/orca-wecom-bridge) `wqliang.wecom-bridge` - 企业微信智能机器人（API 长连接）× Orca worktree 双向桥：运行结果推送到企微，企微消息注入 agent 终端
- [Worklog: Timesheets](https://github.com/rekanara/worklog-timesheets-orca-plugin) `rekanara.worklog` - Timesheet and work log written by your coding agents: what was done each day, per project and area, collected automatically from agent notes and Git commits.…
- [Worktree Dashboard](https://github.com/thinkjson/orca-dashboard) `thinkjson.worktree-dashboard` - A dashboard for worktrees and their agent chats.
- [Worktree Kit Sync](https://github.com/balakumardev/orca-worktree-kit-sync) `balakumardev.worktree-kit-sync` - Copies your gitignored local files (CLAUDE.md, .claude, .mcp.json, or anything you list, such as .env) into every new worktree, in every repo, before the…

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
- [OpenProject MCP for Orca](https://github.com/ivanha-dev/mcp-openproject) ★2 `ivanha-dev.openproject` - Community-built Orca sidebar and Rust MCP integration for OpenProject CE, with guarded ticket writes.
- [Redmine](https://github.com/plozmun/orca-redmine) ★2 `plozmun.redmine-tasks` - Your Redmine tasks in Orca's sidebar, linked to workspaces and agents.
- [Backlog.md](https://github.com/ebrgr/backlog-md-orca) ★1 `ebrgr.backlog-md` - Browse and start Backlog.md tasks from Orca: tasks grouped by status for the focused workspace, search, and a status-bar counter.
- [Chat Board](https://github.com/santiagocaprile/orca-chat-board) ★1 `santiagocaprile.chat-board` - A kanban of your agent chats (Claude, Cursor, Codex tabs) across every workspace, with your own columns and live agent status.
- [Coordinator board](https://github.com/jdflament/orca-coordinator) ★1 `jdflament.coordinator-board` - Your coordinator agent in Orca: one click sets it up, then the board shows what needs you, work by ticket and running workers.
- [Multica Inbox](https://github.com/kaichenqu/orca-multica) ★1 `kaichenqu.multica-inbox` - Your Multica inbox as a tree, plus status tabs, search, filters, issue detail, comments and batch changes. The UI is in English and Simplified Chinese,…
- [Sentry Issues](https://github.com/vladislav009/orca-sentry-issues) ★1 `vladislav009.sentry-issues` - Просмотр Sentry Issues: поиск, фильтры и детали в боковой панели Orca.
- [Todo List](https://github.com/lazyjerry/todo-for-orca) ★1 `lazyjerry.todo-list` - A sidebar to-do list for the small tasks of your day: timed desktop reminders, repeats and durations, with the current and next to-do in the status bar.…
- [Agent Tasks](https://github.com/rickyking/orca-tasks) `rickyking.agent-tasks` - Scheduled bots collect tasks from your other apps into one board in Orca. From it, hand any task to a bot or start it in its project with a coding agent.
- [Asana Tasks](https://github.com/kawamura0807/orca-asana-tasks) `kawamura0807.asana-tasks` - 自分に割り当てられた Asana タスクをサイドバーに並べ、タスクからワークスペースを作って Claude に着手させる。
- [Beads Panel](https://github.com/maximechbt/beads-orca-ui) `maximechbt.beads-orca-ui` - Your beads tasks beside your agents, and full screen in the middle of Orca: see what moves, change any task in place, and hand one to an agent in one press.
- [Better Tasks](https://github.com/quocnt85/orca-better-tasks) `quocnt85.workspace-radar` - Cross-machine Orca command center (Mac & PC) in one scroll: auto-switch Work/Personal repos on schedule, catch Waiting/Asking agents fast, track Freshness…
- [Bot Todo Markdown](https://github.com/arvinho2020/bot-todo-md) `arvinho2020.bot-todo-md` - An inline, interactive editor for .todo.md files: click status badges, assign tasks to a bot's Home Chat, sync read-only Zentao bugs by ZT-number, and see…
- [Calendar](https://github.com/bautistapessagno/orca-calendar) `bautistapessagno.calendar` - Your Google Calendar in Orca's sidebar: today's agenda and the next days with your Google Tasks, the next meeting counting down in the status bar, a join…
- [Ensemble](https://github.com/duegin/orca-ensemble) `duegin.ensemble` - Run a request with a team of agents: a lead that does intake, a shared task board, plan approval, messages and file claims (team mode), or splits the work…
- [Grape Tasks](https://github.com/hu-qi/orca-grape-tasks) `hu-qi.grape-tasks` - Your Grape issues in an Orca sidebar panel: read the requirement, then dispatch it into the focused workspace as an agent prompt.
- [Hilbana](https://github.com/hilbana/orca-plugin) `hilbana.hilbana` - Your Hilbana issues inside Orca: list, filters, search, detail, state changes, comments, a status bar counter and a button that runs the Hilbana command in…
- [Jira Tasks](https://github.com/tienne/jira-tasks) `tienne.jira-tasks` - Keep Jira within reach in the Orca sidebar. Browse issues, follow parent and child tickets, and query children by status or assignee using your existing Jira…
- [Kanso](https://github.com/0xskars/todo-kanso) `0xskars.todo-kanso` - To-do list and kanban board for Orca, with projects, labels, priorities, markdown notes and tasks you can hand to your coding agents.
- [Linear Issues](https://github.com/bautistapessagno/orca-linear) `bautistapessagno.linear-issues` - Your Linear issues in Orca's sidebar: everything assigned to you grouped by status, the current cycle, the team's backlog and triage, with issue details,…
- [Multica](https://github.com/leo-ni88/orca-multica) `leo-ni88.multica` - Browse, filter and triage Multica issues from Orca: status tabs, multi-select filters, grouping, comments and batch status changes.
- [Octopus](https://github.com/steinlabz/octopus) `steinlabz.octopus` - Sidebar dashboard for round-based multi-agent runs: members, a live data-flow map, task board, plan approvals, team board and file claims. Ships with a demo…
- [Pigeon](https://github.com/zeiion/orca-pigeon) `zeiion.pigeon` - An HTTP inbox for agent mail, team chat and local communication over a LAN. Connect an A2A client to send tasks to Orca and read replies.…
- [Plasmid Viewer](https://github.com/luxiangze/plasmid-viewer) `luxiangze.plasmid-viewer` - View and edit GenBank (.gb, .gbk) and SnapGene (.dna) plasmid maps and DNA sequences with synchronized sequence & circular/linear views, inline sequence &…
- [Session Progress](https://github.com/dr-xjx/orca-session-progress) `dr-xjx.session-progress` - Shows what the focused workspace's agent is doing now, how long it has been running, and its own todo plan as a task tree, read from the session files it…
- [Spyhop](https://github.com/leeleelee3264/spyhop-orca) `leeleelee3264.spyhop-orca` - Every AI session on one list in the Orca sidebar: steps, TODO and whose turn it is. Needs the Spyhop app.
- [TAPD Sidebar for Orca](https://github.com/dbraum/tapd-for-orca) `dbraum.tapd-sidebar` - Browse TAPD work items and cross-project to-dos in Orca's sidebar.
- [Taskfile Runner](https://github.com/dimti/orca-plugin-taskfile) `dimti.taskfile-runner` - Панель со списком задач из Taskfile.yml фокусного воркспейса: клик по задаче запускает task в терминале-вкладке воркспейса, статусы, остановка и перезапуск —…
- [Todoist Viewer](https://github.com/pinion05/orca-todoist) `pinion05.todoist-viewer` - Todoist in Orca's sidebar: add, edit, complete and filter tasks in list, calendar and board views.
- [Todos](https://github.com/jonstuebe/orca-todos) `jonstuebe.todos` - A shared TODO.md task list between you and your agents: agents add and check off tasks, and when you check off one they asked you to do, the agent you pick…
- [Topology Dispatch](https://github.com/heartinsert/topology-dispatch) `heartinsert.topology-dispatch` - Visualize task-card dependencies, dispatch queues, and execution slots from local snapshots.
- [Workspace Scratchpad](https://github.com/thisisryanswift/orca-scratchpad) `thisisryanswift.scratchpad` - A small to-do list for each workspace, in the right sidebar. It lives in a plain Markdown file in a synced folder, so your agents can read and edit it too.
- [Yak](https://github.com/dustywusty/yak-orca) `dustywusty.yak` - Read tasks and follow conversations on your Yak board from the workspace sidebar.
- [YouTrack for Orca](https://github.com/maxfedorov/youtrack-for-orca) `maxfedorov.youtrack-for-orca` - Browse YouTrack issues in the right sidebar and start coding agents on them.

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
- [Agent Sounds](https://github.com/jookebawx/orca-agent-sounds) `jookebawx.agent-sounds` - Plays a sound of your choice when an agent picks up a prompt, needs you, finishes, fails, stops or launches, and when a workspace is created or removed.…
- [Alias](https://github.com/hmdrams-dev/orca-plugin-alias) `hmdrams-dev.alias` - Audit your agent skills across Claude Code, Codex and Gemini, clean up the ones you never use, and share a public profile of the ones you do.
- [Apple Reminders](https://github.com/ishubhoshaha/orca-apple-reminders) `ishubhoshaha.apple-reminders` - Apple Reminders in Orca’s sidebar. Claude Code and Codex commands are available through the Orca CLI in development mode; no separate MCP server required.
- [Bf16.ai](https://github.com/bf16-ai/bf16-orca-plugin) `bf16-ai.bf16` - Live uncensored 1M-context model catalog, OS-keyring API key check, one-click Claude Code / Codex / Hermes / OpenCode workspace setup, and built-in bf16 MCP…
- [Claude Caches](https://github.com/francisvega/claude-cache-panel) `francisvega.claude-cache-panel` - Live Claude Code sessions and how long each one's prompt cache has left, in a panel and in the status bar. Needs the cache-countdown mod for Claude Code, from…
- [Observability](https://github.com/caocuong2404/orca-observability) `caocuong2404.observability` - An audit trail for Orca: terminal output, text sent to terminals, agent prompts and tool calls, and workspace and agent events, streamed into a sidebar feed.
- [Prompt cache](https://github.com/ossianravn/orca-cache-expiry) `ossianravn.cache-expiry` - How long each Claude Code session's prompt cache has left, in the status bar and a sidebar panel. Needs the cache-expiry-handoff Claude Code mod.
- [Skill Tracker](https://github.com/robshox/skill-tracker) `robshox.skill-tracker` - Shows which skills agents load in each session, when, and how often.
- [Skills Update](https://github.com/and3r817/orca-skills-update) `and3r817.skills-update` - Unofficial. Shows when global npx skills or twg have updates and updates them on a click.
- [SVG Annotate](https://github.com/jolynestarchaser/orca-svg-annotate) `jolynestarchaser.svg-annotate` - Mark up an SVG exported from Figma (pins, pen, highlight, rectangles, ellipses, arrows, text), write what each mark means, and copy one prompt for your AI…
- [Taplio for LinkedIn](https://github.com/taplioofficial/taplio-orca-plugin) `taplioofficial.taplio-for-linkedin` - Gives the agents Orca launches the Taplio MCP server: draft, schedule and publish LinkedIn posts, find post ideas and leads, comment and like, and read your…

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
- [Ork DB](https://github.com/gdulamat/ork-db) ★1 `gdulamat.ork-db` - Browse, search and edit databases from Orca: DDEV and Docker Compose projects detected automatically, any other local or remote one (SSH, read-only) as a…
- [P-999K](https://github.com/lazy9sascha/p-999k) ★1 `lazy9sascha.p-999k` - Not an API key. A local SQLite mailbox into Dot (ChatGPT), Muse, GrokBot, Cue, Instinct (Messages), and A2A 1.0 agents, with atomic reply and ACK.
- [Purser](https://github.com/santigamo/orca-purser) ★1 `santigamo.purser` - Paste API keys into a masked field instead of the chat. Claude Code, Codex and other agents use them by name, per project, and never see the values.
- [3D Modeler](https://github.com/lifegood-acc/3d-modeler) `lifegood-acc.3d-modeler` - Build solid parts from numbers. A recipe file (.3dparam: parameters and steps as plain JSON) becomes a closed 3D model you can see, measure, check for 3D…
- [Activity Calendar](https://github.com/bhojanibilal24/orca-activity-calendar) `bhojanibilal24.activity-calendar` - A sidebar activity calendar for Codex and Claude: work blocks, parallel agents, Orca thread names, work recaps, and CSV timesheets. Reads local history; no…
- [Agent Auto-Recover](https://github.com/mel0day/agent-auto-recover) `mel0day.agent-auto-recover` - Zero-polling automatic recovery for stalled AI coding sessions: detects API disconnects and false-positive safety filter blocks across Gemini, Kimi, Claude,…
- [API Spec Viewer](https://github.com/sergei-popov/orca-api-spec-viewer) `sergei-popov.api-spec-viewer` - Browse OpenAPI 3.x, Swagger 2.0, AsyncAPI 2/3, Arazzo and Overlay files in Orca's tabs: operations, schemas, code samples, search and problems. Opens…
- [Context Maps Modeler](https://github.com/miragon/orca-modelers) `miragon.context-maps-modeler` - Open .cm and .cm.json files as context maps: model bounded contexts and their relationships, and keep an agent's changes to the file merged with yours.
- [DeepSeek Balance](https://github.com/gyach/orca-deepseek-balance) `gyach.deepseek-balance` - Your DeepSeek API balance in Orca's status bar: topped-up and granted split, low-balance warning, and a panel with a refresh button.
- [JSON Editor](https://github.com/hajubal/orca-json-editor) `hajubal.json-editor` - View and edit .json and .jsonl files pretty-printed.
- [Magpie Monitor](https://github.com/psaren/orca-magpie-monitor) `psaren.magpie-monitor` - 在 Orca 底部状态栏与侧边栏同时展示 Magpie 的订阅配额（5h/7d 窗口）与 API 余额（DeepSeek、Kimi、OpenAI 等）。
- [ObjectLens](https://github.com/gokul-kulkarni/objectlens) `gokul-kulkarni.objectlens` - Explore JSON, YAML and Python repr() files as a searchable tree or graph, beside Source.
- [OMLX](https://github.com/aywengo/orca-mlx-plugin) `aywengo.omlx` - Manage one or more oMLX servers from Orca’s sidebar: named connections with per-server API keys in encrypted secrets, load and unload models, watch memory and…
- [Omp stats](https://github.com/turingfx/omp-stats) `turingfx.omp-usage` - Native Orca sidebar embedding of omp's official telemetry dashboard (http://127.0.0.1:59127). Directly queries ~/.omp/stats.db in read-only mode via an…
- [OpenAPI Preview](https://github.com/tagliatti/orca-openapi) `tagliatti.openapi-preview` - OpenAPI/Swagger preview beside the YAML: endpoints by tag, colour-coded methods and schemas.
- [Orbit](https://github.com/iml885203/orca-orbit) `iml885203.orbit-status` - Read-only Orbit status: running instances, each instance's containers and services, SQL project sync, and logs in a terminal tab.
- [SeaQull](https://github.com/ias0nas/seaqull) `ias0nas.seaqull` - SQL Server client for Orca: browse databases, run queries in workbook tabs, copy and export results.
- [SQL Workbench](https://github.com/mz-jy/orca-sql-workbench) `mz-jy.sql-workbench` - Query Snowflake, ClickHouse, Postgres, DuckDB and SQLite from Orca: connections found in your dbt profiles, Snowflake config and workspace files added in one…
- [Team Topologies Modeler](https://github.com/miragon/orca-modelers) `miragon.team-topologies-modeler` - Open .tt and .ttm.json files as Team Topologies diagrams: model teams, their interactions and the flow of change, and keep an agent's changes to the file…
- [Value Chain Modeler](https://github.com/miragon/orca-modelers) `miragon.value-chain-modeler` - Open .vc and .vc.json files as value chain diagrams: model process steps, org units and their connections, and keep an agent's changes to the file merged with…
- [Version Lens](https://github.com/sotoru/versionlens) `sotoru.versionlens` - See newer npm versions for every package.json dependency, update them in place, read changelogs, and catch peer conflicts and known vulnerabilities.
- [账号额度](https://github.com/ccmax-ai/quota-monitor) `ccmax-ai.quota-monitor` - 状态栏按三色显示代理网关当前账号的 5h / 7d / Fable 额度；面板里查看全部账号、切换主席位；越过阈值时推送到桌面与已配对手机。适用于 /api/user/me 同款接口的代理，配置主域名 + SK 即可。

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
- [Markdown Colorize](https://github.com/hadisd/markdown-colorize) ★1 `hadisd.markdown-colorize` - A colorful, editable view for Markdown and MDX files: colored headings, code, math, diagrams, images, badges and an outline. Click a block to edit it.
- [Narrow Markdown](https://github.com/kolebayev/orca-md-layout) ★1 `kolebayev.narrow-markdown` - Read Markdown files in a narrow column instead of the full editor width. To open it, pick Narrow in the view toggle at the top right of a Markdown tab.
- [Scratchpad](https://github.com/erom/orca-plugin-human-scratchpad) ★1 `erom.human-scratchpad` - A sidebar panel to edit one global markdown scratchpad file. It runs as a trusted worker because it reads and writes a single markdown file chosen by the…
- [3D Model Viewer](https://github.com/lifegood-acc/model-viewer-3d) `lifegood-acc.model-viewer-3d` - View 3D models in Orca without leaving it: GLB, PLY (meshes and point clouds), OBJ, STL and 3MF. Orbit, zoom and pan, preset views, section plane, measuring,…
- [3D Viewer](https://github.com/momokun7/orca-3d-viewer) `momokun7.3d-viewer` - Preview 3D models in Orca's editor: GLB and glTF, STL, PLY, OBJ, FBX and USD. Orbit, zoom and pan, play animations, and check the model's real-world size on a…
- [Archive Viewer](https://github.com/sergei-popov/orca-archive-viewer) `sergei-popov.archive-viewer` - Browse archives in Orca's editor tabs: .zip, .jar, .apk, .whl, .epub and other ZIP files, .tar, .gz, .bz2, .xz and .zst, .tar.gz too. A file tree with sizes…
- [Audio Preview](https://github.com/tterumiimurett/orca-audio-preview) `tterumiimurett.audio-preview` - Play WAV, MP3 and FLAC files and inspect their waveform and spectrogram in Orca.
- [Capture Studio](https://github.com/bautistapessagno/orca-capture) `bautistapessagno.capture-studio` - Capture code or a conversation directly over your Orca window. Preview whole-window screenshots with detected chat and editor panes blurred on macOS.
- [Class File Viewer](https://github.com/sergei-popov/orca-class-viewer) `sergei-popov.class-viewer` - Read compiled .class files in Orca's editor tabs: declarations in Java syntax, bytecode listed like javap, the file's structure and a linked constant pool.…
- [Claude Subagent Viewer](https://github.com/nithinpaul1360/orca-plugins) `nithinpaul1360.claude-subagent-viewer` - See, message and drive your Claude Code subagents from Orca's sidebar. macOS and Linux; needs tmux and Claude Code's tmux teammate mode.
- [Confluence](https://github.com/marcelofrau/orca-confluence) `marcelofrau.confluence` - Search Confluence from Orca's sidebar, open pages as read-only Markdown tabs, and copy [Exact title](url) links. Data Center, Server and Cloud.
- [Everything Viewer](https://github.com/net-runners-com/everything-viewer) `net-runners-com.everything-viewer` - Opens files nothing else in Orca shows: legacy Office, OpenDocument, Pages/Numbers and PowerPoint as pages (LibreOffice), Blender scenes in 3D, JPEG 2000,…
- [Font Viewer](https://github.com/sergei-popov/orca-font-viewer) `sergei-popov.font-viewer` - Fonts in Orca's editor tabs: .ttf, .otf, .woff, .woff2, .ttc and .otc. Type your own sample at any size, move variable axes, switch OpenType features, browse…
- [HAR Viewer](https://github.com/sergei-popov/orca-har-viewer) `sergei-popov.har-viewer` - Shows .har and Playwright .har.zip files as a network log: request list, waterfall, filters and each request's headers, payload, response, cookies, timing and…
- [HWP Viewer](https://github.com/chabinhwang/orca-hwp-viewer) `chabinhwang.hwp-viewer` - Orca에서 한글 문서를 볼 수 있습니다. Read Hangul (.hwp, .hwpx) documents in Orca with their original page layout.
- [Image Viewer](https://github.com/sergei-popov/orca-image-viewer) `sergei-popov.image-viewer` - Image formats Orca can't show, in its editor tabs: TIFF, HEIC and HEIF, PSD and PSB, EXR, HDR, TGA, DDS, QOI, ICNS, and the embedded previews of camera RAW…
- [Jenkins](https://github.com/oddieradhie/orca-jenkins) `oddieradhie.jenkins` - Jenkins CI/CD monitoring sidebar panel, status bar counter, build queue, console log viewer, and build triggers for Orca.
- [Latest Artifacts / 最新产物](https://github.com/xuan666-lab/orca-latest-artifacts) `xuan666-lab.artifact-workbench` - Recent files from your current agent session. Local macOS preview release.
- [LaTeX Preview](https://github.com/shakedm100/orca-latex-preview) `shakedm100.latex-preview` - Adds PDF and Editor / PDF views to .tex files: the compiled document, or the source and the PDF side by side, rebuilt as you type, with source and PDF jumps,…
- [Mermaid Editor](https://github.com/pr1p/orca-mermaid-editor) `pr1p.mermaid-editor` - Editable Mermaid diagrams with live rendering: chart, split, and source views. Works with the Mermaid view toggle on .mmd files.
- [Mermaid Studio](https://github.com/dungnt95/mermaid-studio-orca) `dungnt95.mermaid-studio` - WYSIWYG visual editor for Mermaid diagrams: edit flowcharts, sequence, state and mindmap diagrams directly on the canvas, with code and canvas kept in sync.…
- [Notes](https://github.com/mathiassol/orca-notes) `mathiassol.notes` - A fast, minimal notes app in Orca's sidebar, styled after iPhone Notes. Plain Markdown files with an Obsidian-style live editor: checklists, #tags, [[links]],…
- [Office Preview](https://github.com/apple-ouyang/orca-office-preview) `apple-ouyang.office-preview` - Preview Word (.docx, .docm), Excel (.xlsx, .xlsm), and PowerPoint (.pptx, .pptm) files offline inside Orca editor tabs.
- [Parquet Viewer](https://github.com/juancruzc97/orca-parquet-viewer) `juancruzc97.parquet-viewer` - Browse Apache Parquet files in Orca's editor: a virtualized grid over millions of rows, with the file's schema, row groups and key-value metadata. Read-only.
- [Parquet Viewer](https://github.com/shakedm100/orca-parquet-viewer) `shakedm100.parquet-viewer` - Opens Apache Parquet files in the editor: a fast data grid with sort, filter and export, the schema, and file details with per-column statistics.
- [Read Aloud](https://github.com/ehesh/orca-read-aloud) `ehesh.read-aloud` - Reads the markdown, Quarto or text file you are working on out loud, with play, pause and section jumps. Kokoro voices in English and Spanish by default, any…
- [Rich TeX Editor](https://github.com/wooseungw/rich-tex-editor) `wooseungw.rich-tex-editor` - A rich LaTeX editor for .tex files: a visual mode that renders math, headings, tables, images and TikZ pictures (drawn by your own TeX) as you type, a split…
- [Richdown](https://github.com/structworks/richdown-orca) `structworks.richdown` - Edit Markdown with a rich inline preview, editable tables, colored Mermaid diagrams, Gherkin boards, and Markdown lint and formatting.
- [STEP Viewer 3D](https://github.com/lifegood-acc/step-viewer-3d) `lifegood-acc.step-viewer-3d` - View STEP CAD files (.step, .stp) in Orca: assemblies and parts as a part tree with color and visibility, surface or mesh view, mesh quality, size and unit…
- [Strange Life · 奇特的一生](https://github.com/kdb-wind/strange-life) `kdb-wind.strange-life` - Lyubishchev pure-time ledger & local Orca Bot analytics with daily/weekly Markdown reviews and one-click Bot handoff. 《奇特的一生》纯时间统计与本机 Bot 复盘。
- [Theme Studio](https://github.com/vale-c/orca-theme-studio) `vale-c.theme-studio` - Make an Orca theme inside Orca: pick a few colors, preview them live, fix contrast problems and export a theme plugin ready to publish.
- [Trace Viewer](https://github.com/pidack/orca-trace-viewer) `pidack.trace-viewer` - View PyTorch and Kineto Chrome traces as an offline CPU/GPU timeline.
- [Vaporview](https://github.com/heyfey/vaporview-orca) `heyfey.vaporview` - Waveform viewer for VCD, FST, and GHW files. A port of the VS Code extension vaporview.
- [Worklog](https://github.com/enostech-inc/orca-worklog) `enostech-inc.worklog` - Visualize human and AI agent activity timelines, active time, live tool traces, and daily/weekly Markdown reports inside Orca.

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
- [Agent Awake, Display Off](https://github.com/harsh97/agent-awake-display-off) `harsh97.agent-awake-display-off` - Keeps the machine awake while letting the display turn off: it holds a logind sleep inhibitor, not a display blocker. Linux only — it uses systemd-inhibit, so…
- [Agent Haptics](https://github.com/choihjin/orca-agent-haptics) `choihjin.agent-haptics` - Vibrates an MX Master 4, through the third-party HapticWeb plugin, when an Orca agent on this machine or over SSH finishes, fails or needs you, with a…
- [Bastion for Orca](https://github.com/jookebawx/orca-bastion) `jookebawx.bastion` - Unofficial port of opencode-bastion: the lead agent of your workspace with its subagents, their status, current activity and a lanes timeline.
- [Buttons](https://github.com/savenkosy/orca-buttons) `savenkosy.buttons` - Your own buttons in the status bar. Each button types keys into an agent terminal or runs a shell command.
- [Containers](https://github.com/choihjin/orca-containers) `choihjin.containers` - Lists and manages containers, images, volumes and networks on this computer (macOS or Linux) and on Linux or macOS SSH hosts from a sidebar panel: logs in the…
- [Context Meter](https://github.com/ellebam/orca-context-meter) `ellebam.context-meter` - How full each coding agent's context is: every live Claude Code and Codex agent in Orca's sidebar, on this machine and your paired Orcas, fullest first, with…
- [Docker Containers](https://github.com/ricardo-benicio/orca-docker-containers) `ricardo-benicio.docker-containers` - Docker containers in the Orca sidebar, grouped by Compose project: live status, logs, shell, start/stop/restart, status bar counter and crash notifications.
- [JB Containers](https://github.com/tazaq/jb-like-docker-service) `tazaq.jb-containers` - Manage Docker containers, Compose projects, images, networks and volumes in a JetBrains-inspired sidebar, with live logs and crash notifications. Independent…
- [Kubernetes](https://github.com/hlhr202/orca-kubernetes) `hlhr202.kubernetes` - Explore Kubernetes clusters, workloads, manifests, logs, events, container terminals, port forwards, and Helm repositories/releases directly from Orca.
- [LocalDock](https://github.com/incompletebiped/orca-localdock) `incompletebiped.localdock` - Pull WordPress sites from cPanel servers over SSH, run them locally with DDEV, and sync changes back like Source Control.
- [Remote Activity Monitor](https://github.com/weixijia/orca-remote-activity-monitor) `weixijia.remote-activity-monitor` - Live CPU cores, memory, network, disk, per-card GPUs and processes of a remote Linux machine over SSH, in Orca's sidebar. A fork of Activity Monitor for…
- [Reverse SSH for Orca](https://github.com/serjd1t/reverse-ssh-for-orca) `serjd1t.reverse-ssh` - Manage a reverse SSH tunnel from Orca on Windows to your own SSH server.
- [Server Endpoints](https://github.com/sks-other/orca-endpoint-editor) `sks-other.endpoint-editor` - Edit the host and port of saved Orca remote environments from a sidebar panel, with presets and reachability checks.
- [Server Stats](https://github.com/pinion05/orca-server-stats) `pinion05.server-stats` - CPU, RAM, temperature and GPU use in the status bar: of this computer, or of the machine hosting a workspace on a paired Orca server.
- [Server Status](https://github.com/wst-ki/orca-server-status) `wst-ki.server-status` - Multi-machine monitor for Orca: live CPU, RAM, multi-GPU, connection latency, pin/reorder overview cards, active-session status bar follow, bilingual UI, and…
- [SFCC Tools](https://github.com/moilolon/orca-sfcc-tools) `moilolon.sfcc-tools` - Salesforce Commerce Cloud work in Orca: ISML, cartridge upload, sandbox status and the new errors of its log, over the official b2c CLI.
- [Spyhop](https://github.com/crow-rojas/spyhop) `crow-rojas.spyhop` - Watch over the machines your coding agents run on: systemd units, timers and their logs.
- [Subagent Graph](https://github.com/chandraliuswanto/orca-subagent-graph) `chandraliuswanto.subagent-graph` - Counts your Orca orchestration subagents in the status bar and draws them as a nested graph, for this machine and paired Orca servers.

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
- [Grok Bot Notify](https://github.com/tourbut/orca-helm) `tourbut.grokbot-notify` - Hands Orca's agent alerts (done, waiting, blocked) from Orca's agent.status.changed hook to Grok Bot. The alert half of orca-helm.
- [Peon Ping](https://github.com/omar227/orca-peon-ping) `omar227.peonping` - Character voice lines when your agents finish, fail, or need you. 380+ sound packs from the OpenPeon registry. macOS only in this version.
- [Reminders](https://github.com/ronancodes/orca-reminders) `ronancodes.reminders` - Remind me later about this workspace or tab: a desktop notification when it is due, a count in the status bar, and snooze, move, open or tick off from a…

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
- [Flutter](https://github.com/tiagodanin/orca-flutter) ★3 `tiagodanin.flutter` - Flutter and Dart support for Orca
- [ShiftLens · 瞬搜](https://github.com/2589195970/orca-shiftlens) ★3 `2589195970.shiftlens` - 双击 Shift，搜文件、查内容、即刻预览。macOS 原生悬浮窗，支持源码高亮、图片和文档预览。
- [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) ★3 `narimanisakhanov-creator.xlsx-editor` - Open and edit Excel workbooks in Orca with their formatting: fills, fonts, borders, number formats, merged cells, frozen panes and every sheet. Insert or…
- [Fairway for Orca](https://github.com/spscream/orca-fairway) ★2 `spscream.fairway` - Choose an allowlisted Codex, Cursor, OpenCode Go or Pi profile with JEV, then explicitly launch it through Orca. Shadow mode by default.
- [Now Playing](https://github.com/bautistapessagno/orca-spotify) ★2 `bautistapessagno.now-playing` - Spotify or Apple Music in Orca's sidebar: Home, your library, search, queue and devices for Spotify, the Music app's player for Apple Music, plus a…
- [Obsidian for Orca](https://github.com/vrwolf1004/orca-obsidian) ★2 `vrwolf1004.obsidian-for-orca` - Browse and read your Obsidian vaults from the Orca sidebar.
- [PHP, Laravel, Symfony, WP](https://github.com/noppu-labs/orca-phpantom) ★2 `noppu-labs.phpantom` - Syntax highlighting, context and quick fixes on hover, completion and errors as you type, and go to definition for PHP and Blade. Understands Laravel,…
- [Buildkite](https://github.com/linkrjr/buildkite-orca-plugin) ★1 `linkrjr.buildkite-orca-plugin` - Buildkite builds for the active workspace, in a sidebar panel.
- [CodePulse](https://github.com/bwrong/codepulse) ★1 `bwrong.codepulse` - 在状态栏显示今日编码时长，面板里按项目查看编码时间分布与 AI 统计。
- [DoubleShift](https://github.com/singray/doubleshift) ★1 `singray.doubleshift` - 双击 Shift，搜文件、查内容、即刻预览。Windows Electron 悬浮窗，支持文件名与正文混合搜索、源码高亮和图片预览。
- [Orcarchy — Omarchy Sync](https://github.com/wilkywayre/orcarchy) ★1 `wilkywayre.orcarchy` - Live Omarchy color synchronization for Orca. Requires Orca 1.4.251+. Python 3.11+ required.
- [Walkthrough](https://github.com/felipemayerdev/orca-walkthrough) ★1 `felipemayerdev.walkthrough` - Read a change in the order it makes sense: steps grouped and ordered by purpose, each explained beside its code, with what no step covers.
- [Woodpecker Status](https://github.com/brodesigns/orca-woodpecker-status) ★1 `brodesigns.woodpecker-status` - Shows the status of all your Woodpecker CI projects in the sidebar, newest build first, with search, filter, error messages and a log excerpt of the failed…
- [ADB Helper](https://github.com/mcxinyu/adb-helper-orca-plugin) `mcxinyu.adb-helper` - Android ADB device management and live logcat inside Orca.
- [AI Tab Rename](https://github.com/apple-ouyang/orca-ai-tab-rename) `apple-ouyang.ai-tab-rename` - Auto-name new Orca chat tabs on their first message, manually retitle any tab from its conversation, switch models live, and undo renames.
- [Alma Console](https://github.com/mike666wq/orca-alma) `mike666wq.alma-console` - Browse Alma projects, read and continue chats, choose models and track runs in an Orca sidebar or editor tab.
- [Ancleto SDD](https://github.com/ancletoceo/orca-ancleto) `ancletoceo.ancleto-sdd` - Ancleto (@ancleto/spec) en Orca: panel de changes/specs, comandos SDD y memoria.
- [Argo CD](https://github.com/hlhr202/orca-argocd) `hlhr202.argocd` - Manage Argo CD applications, resource trees, logs, watches, and all 13 official Argo CD services directly from Orca.
- [ASCII Glyphscape](https://github.com/nanangprasetya/ascii-glyphscape) `nanangprasetya.ascii-themes` - Turn any picture or video into an ASCII-art wallpaper for Orca, with matching dark and light themes, terminal colours and sidebars. Fifteen character sets,…
- [Avari Glow Tweaks](https://github.com/ostkost/avari-glow-orca-tweaks) `ostkost.avari-glow-tweaks` - Optional macOS interface tweaks for Avari Glow. Builds a local tool with Go and modifies Orca.app after an explicit action.
- [AWS Explorer](https://github.com/pereiraemerson-afk/orca-aws-explorer) `pereiraemerson-afk.aws-explorer` - Browse and run actions on AWS S3, EMR, and SQS using your local authenticated AWS CLI (no credentials stored in the plugin).
- [Azure Boards](https://github.com/fabiopbarbieri/azure-boards-orca-plugin) `fabiopbarbieri.azure-boards` - Your Azure Boards work items (Azure DevOps Services) in Orca: what is assigned to you and your teams' boards. Search, move items between states and columns,…
- [Better Project Tree](https://github.com/woodfishhhh/better-project-tree) `woodfishhhh.better-project-tree` - Your Orca projects and workspaces as a VS Code-style tree, with indent guides that make every level easy to follow.
- [Brain Rot Premium](https://github.com/sanchman21/orca-brain-rot-premium) `sanchman21.brain-rot-premium` - Read Substack in a side panel: free posts in a clean reader, a For You feed, Explore by category, the newsletters you follow, and a Saved list. Optional…
- [Business Model Canvas Modeler](https://github.com/miragon/orca-modelers) `miragon.business-model-canvas-modeler` - Open .bmc files as a Business Model Canvas: fill the nine blocks, colour stickies by what matters to your team, write notes on what to test, and keep an…
- [Canvas View](https://github.com/wurenrumian/canvas-view) `wurenrumian.canvas-view` - Views images and SVGs on a canvas: drag to pan, wheel to zoom.
- [Care Lens](https://github.com/christinaxvg/care-lens) `christinaxvg.care-lens` - Review a screen for potential barriers across accessibility, clarity, sensory load, user control, and privacy.
- [CD Player for Spotify](https://github.com/rsedano/spotify-cd) `rsedano.spotify-cd` - Your Spotify music as a vinyl record on a turntable in Orca's sidebar, with a wave that moves to the bass and drums in the cover's colors, karaoke lyrics,…
- [Choice Pilot](https://github.com/devmrko/choice-pilot) `devmrko.choice-pilot` - 에이전트 세션마다 규칙을 정해 터미널의 번호 선택지에 자동 응답합니다.
- [Clock for Orca](https://github.com/alexesprit/orca-clock) `alexesprit.clock` - Current local time in the Orca status bar.
- [Cloudflare Access](https://github.com/shun-shobon/orca-cloudflare-access) `shun-shobon.cloudflare-access` - Relays Orca Remote Server connections through Cloudflare Access, signing in with Managed OAuth.
- [Code Explainer](https://github.com/orvillelim/orca-code-explainer) `orvillelim.code-explainer` - Highlight code and Claude Code or Codex explains it: a quick overview, a piece-by-piece breakdown, a call hierarchy, or an interactive flowchart you step…
- [CodeGraph workspace init](https://github.com/hubo1989/orca-codegraph-init) `hubo1989.codegraph-init` - Runs codegraph init --yes in newly created workspaces (observe-only hook, detached).
- [Codex Session Inspector](https://github.com/yoshhiide/orca-plugin-codex-session-inspector) `yoshhiide.codex-session-inspector` - Inspect Codex sessions, command failures, and associated runtime logs in the Orca sidebar.
- [Companion Chat](https://github.com/simplycreatecode/companion-chat) `simplycreatecode.companion-chat` - A chat companion for Orca. Talk to the coding CLI you choose (Claude Code, OpenCode, Kimi Code, Codex, Gemini CLI, Copilot CLI or your own) and let it start…
- [ConPort SDD](https://github.com/shaurgon/conport-orca) `shaurgon.conport-orca` - Controls a ConPort project from Orca by SDD stage: epics in work with their spec and plan, specs waiting for a plan, ideas and team proposals, and epics…
- [Craftar](https://github.com/llima/craftar-orca) `llima.craftar` - See which Forge a workspace follows, the surfaces craftar writes and the files coming and going, with the craftar you installed.
- [Dashboard OS](https://github.com/tonykey/orca-dashboard-os) `tonykey.dashboard-os` - A personal command centre in Orca: what you worked on last, where each project stands, what is outstanding, and an idea inbox. Split between day work and…
- [Design Direction](https://github.com/christinaxvg/orca-plugin-workshop) `christinaxvg.design-direction` - Turn an early product idea into a focused visual direction and prototype plan.
- [Document & Code Stats](https://github.com/valaciel/orca-plugins) `valaciel.doc-stats` - Displays prose word counts and code line counts in the bottom-right status bar with a structured Document & Code Stats panel.
- [Doop Design](https://github.com/evgarct/orca-doop-canvas) `evgarct.doop-canvas` - AI-native HTML/CSS design canvas for every Orca project (Doop Cloud or Self-hosted). Open live in right split and auto-connect Codex, Claude Code & Antigravity.
- [DSH Web](https://github.com/sks-other/orca-dsh-web) `sks-other.dsh-web` - Runs DeepSeek Harness Web in tmux and follows the profiles in $DSH_HOME/profiles.
- [Emoji Picker](https://github.com/amethystliang/orca-plugin) `amethystliang.emoji-picker` - A beautiful, fast emoji palette in your sidebar. Search 1,900+ emoji, save favorites, choose skin tones, and copy in a click. Works entirely offline.
- [Fallow](https://github.com/sotoru/orca-fallow) `sotoru.fallow` - Unused files, exports and dependencies, duplication, circular imports and complexity hotspots for JavaScript and TypeScript, from Fallow.
- [FinPulse](https://github.com/csic21/finpulse) `csic21.finpulse` - 多市场实时金融行情插件：支持 A 股、港股、美股、全球大盘指数及黄金原油，提供底部状态栏实时盯盘、自选管理与 K 线技术指标分析（MA / MACD / KDJ）。
- [FIRE board for specs.md](https://github.com/ctodarealpro/orca-specsmd) `ctodarealpro.specsmd-fire` - Painel não oficial para projetos specs.md no Orca: runs ativas e concluídas, intents e work items com progresso e visão geral do projeto FIRE (.specs-fire),…
- [Flutter & Dart Tools](https://github.com/eveetc/flutter-dart-orca-plugin) `eveetc.flutter-dart` - Dart syntax, Flutter run configurations, hot reload, widget inspector, builds, project checks and Android emulator management in Orca.
- [FVM Manager](https://github.com/rekanara/fvm-orca-plugin) `rekanara.fvm-manager` - Control FVM (Flutter Version Manager) from Orca's sidebar: see the Flutter SDK pinned by the focused workspace, switch it with fvm use, install, remove and…
- [Gallery Panel (demo)](https://github.com/jerrazuw/orca-gallery-panel) `jerrazuw.gallery-panel-demo` - Background images for Orca: a side panel that rotates through your pictures. This install shows sample images; the panel explains how to show a folder of your…
- [Gate Inbox](https://github.com/unitea1992/orca-extensions) `unitea1992.gate-inbox` - Orca の決定ゲート（確認待ち）を右サイドバーに積み、番号＋一言の回答行をまとめてコピーできるようにする。
- [Gray for Orca](https://github.com/gops132/gray-orca) `gops132.gray` - Launch the Gray CLI in the current Orca workspace.
- [Incognito Projects](https://github.com/dinhkarate/orca-incognito) `dinhkarate.incognito-projects` - Hide private projects from Orca behind a passcode, and bring them back when you need them.
- [Inside the Black Box](https://github.com/sofiacnm/orca-workshop-plugin) `sofiacnm.inside-the-black-box` - Learn the language of AI in daily bites: streaks, flashcards, quizzes and a dictionary for designers.
- [Inspo](https://github.com/alterdianne/orca-plugin) `alterdianne.inspo-board` - Drag screenshots into a sidebar board and keep your references beside your work.
- [Keep Awake](https://github.com/rickyoliva/keep-awake) `rickyoliva.keep-awake` - Shows whether macOS system sleep is disabled, and toggles it from the sidebar or the status bar.
- [Mint Chibi Responses](https://github.com/adiityaastr/mint-chibi-coding) `adiityaastr.mint-chibi-responses` - Pesan Mint Chibi untuk perubahan status agen di Orca.
- [Mongo Studio](https://github.com/leobessin/orca-mongo-studio) `leobessin.mongo-studio` - A full MongoDB client inside Orca: browse collections and edit documents, query with a query bar or the Query Builder, build aggregation pipelines stage by…
- [Narada](https://github.com/gokul-kulkarni/narada-orca) `gokul-kulkarni.narada` - Send your saved Narada and Postman collection requests from Orca's sidebar: pick a request and an environment, edit its params, headers and body, read the…
- [NextCode](https://github.com/zwbx/orca-nextcode) `zwbx.nextcode` - Read NextCode items using your private instance configuration and associate them with Orca workspaces.
- [NVM Manager](https://github.com/rekanara/nvm-orca-plugin) `rekanara.nvm-manager` - Control nvm (Node Version Manager) on macOS, Linux and Windows (nvm-windows) from Orca's sidebar: see the Node.js version pinned by the focused workspace's…
- [Obsidian Notes](https://github.com/moilolon/orca-obsidian-notes) `moilolon.notes` - Read the notes of an Obsidian vault in Orca's sidebar: folder tree, search, callouts and [[links]], with the open note filling the panel.
- [Omarchy Theme Sync](https://github.com/felipemayerdev/omarchy-theme-sync) `felipemayerdev.omarchy-sync` - Follow the current Omarchy palette across Orca's interface, editor and terminal.
- [Orchon](https://github.com/seanrobertwright/orchon) `seanrobertwright.orchon` - Archon's runs, workflows and chat inside Orca. Unofficial; not made or endorsed by the Archon or Orca projects.
- [Party Wave](https://github.com/rusharlabs/party-wave) `rusharlabs.party-wave` - Shows the House Party Protocol lane board of the focused workspace: its lanes with their heartbeat and the latest state of each item. Read-only.
- [Petting Friends](https://github.com/donghyun-git/petting-friends) `donghyun-git.petting-friends` - Pet cute friends by rubbing them with the mouse. Pick one of four, in English or Korean.
- [Ping Inbox](https://github.com/jeong-jae-hun/orca-ping-public) `jeong-jae-hun.ping-inbox` - 개인 수집기의 보고와 작업 제안을 모으고, 프로젝트별 작업 세션을 이어갑니다.
- [Post-it](https://github.com/gentilfp/orca-post-it) `gentilfp.post-it` - Colorful, local-first sticky notes for Orca. Capture now. Delegate later.
- [Prisjakt Tracker](https://github.com/mathiassol/prisjakt-tracker) `mathiassol.prisjakt-tracker` - Track Prisjakt and PriceSpy products from Orca's sidebar: search or paste a link, see every item's price history at a glance, set target prices and get…
- [Prism Ricochet](https://github.com/aorz/orca-prism-ricochet) `aorz.prism-ricochet` - Original optical physics roguelite ricochet game for the Orca sidebar. Aim glowing photons through geometric prisms, build synergies, and pause anytime.
- [PS Workbench](https://github.com/choihjin/orca-ps-workbench) `choihjin.ps-workbench` - 열어 둔 백준·프로그래머스 문제 탭을 기준으로 풀이 파일을 만들고 예제를 로컬에서 돌려 봅니다. 사이트에 요청을 보내거나 제출하지 않습니다. 백준 온라인 저지·프로그래머스가 제공하는 도구가 아닌 제3자 도구입니다.
- [Radio for Orca](https://github.com/vrwolf1004/orca-radio) `vrwolf1004.radio-for-orca` - Play internet radio from the Orca sidebar.
- [Read Aloud](https://github.com/shu-vro/orca-read-aloud) `shu-vro.read-aloud` - Read chat replies and any other text aloud with Microsoft Edge neural voices, highlighting each word as it is spoken.
- [Rojo Studio](https://github.com/realcat1st/orca-plugin-rojo-studio) `realcat1st.rojo-studio` - Rojo for Roblox in Orca: install Rojo, start and stop rojo serve with live logs and a connected-Studio indicator, build .rbxl/.rbxm files, generate sourcemaps…
- [Runspore](https://github.com/web-tree/orca-runspore) `web-tree.runspore` - See your Runspore workflow runs, get told when one needs you or fails, and answer, retry or cancel it without leaving Orca.
- [Session Enhance for Orca](https://github.com/zb4608656/orca-session-enhance) `zb4608656.session-organizer` - 按项目整理会话，在本机和已配对服务器之间同步项目、接续对话。
- [Shortcut for Orca](https://github.com/cartodb/orca-shortcut) `cartodb.shortcut-for-orca` - Your Shortcut stories in Orca's sidebar: start workspaces from stories, link them, and update state and comments.
- [Shortcut Studio](https://github.com/chingqaq/shortcut-studio) `chingqaq.shortcut-studio` - Eight configurable shortcut slots that run ordered Orca action macros.
- [Spaces](https://github.com/crsthn-slv/orca-spaces) `crsthn-slv.spaces` - Zen-style spaces for Orca: group projects and switch the sidebar between them.
- [Swampling](https://github.com/coffeepy/swampling) `coffeepy.swampling` - Shows the swamp workflows of the focused workspace's repo with each run's steps, logs, outputs and data; approves or rejects waiting gates; and hands a failed…
- [Terminal Clearup](https://github.com/nomadiction8991/terminal-clearup) `nomadiction8991.automation-terminal-cleanup` - Automatically close terminals tied to completed local automation runs.
- [Terminal Protocol](https://github.com/aorz/orca-terminal-protocol) `aorz.terminal-protocol` - Original bilingual cyber-terminal card-crawling roguelite for the Orca sidebar. Breach 15 system nodes, stack 16 kernel relics, and pause anytime.
- [Tesser](https://github.com/tesser-sh/orca-plugin) `tesser-sh.tesser` - The tesser box behind each workspace: whether it is awake, and the localhost link to its dev server. Your code stays in the workspace.
- [Tetris for Orca](https://github.com/vrwolf1004/orca-tetris) `vrwolf1004.tetris-for-orca` - Press F1 and a new world opens. Retro Tetris, Ladder, Snake and Minesweeper games in the Orca sidebar.
- [Toggle Light/Dark Theme](https://github.com/hasanalituran/orca-auto-dark-mode-windows) `hasanalituran.toggle-light-dark-theme` - Toggle Orca between light and dark themes from the status bar. Pick any installed theme for each mode in the Theme Picker panel; the status bar button…
- [Toris Neon · App Studio](https://github.com/toriskr/orca-toris-neon) `toriskr.toris-neon` - 앱 제작 그래프, 멀티 에이전트 수정 루프, Play Store 점검과 오늘 이어하기.
- [Wallpaper Studio](https://github.com/dohaidang/orca-wallpaper-studio) `dohaidang.wallpaper-studio` - Use your own pictures and videos as Orca wallpapers: crop, trim and adjust them, and Studio keeps the My Wallpaper themes up to date with them.
- [Waqt: Prayer Times](https://github.com/rekanara/waqt-prayer-times-orca-plugin) `rekanara.waqt` - Islamic prayer times in Orca's status bar: the next prayer, a countdown and desktop reminders. Calculated offline (Kemenag, JAKIM, MUIS, MWL, ISNA, Umm…
- [Workflowy](https://github.com/aoyamashou/workflowy-in-orca) `aoyamashou.workflowy-sidebar` - Browse and edit your Workflowy outline in the Orca sidebar.
- [Workspace Naming Guard](https://github.com/rem021/workspace-naming-guard) `rem021.workspace-naming-guard` - Keeps workspace names in a tidy 'Project｜Topic' form: adds the project prefix to the titles Orca gives new workspaces, fixes generic prefixes and suggests…
- [에뮬레이터](https://github.com/mingi6292/orca-emulator-panel) `mingi6292.emulator-panel` - 사이드바에서 Android 에뮬레이터를 켜고 끄는 패널 (Windows 전용). Android SDK와 AVD가 필요하다.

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
- [Nord for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/nord-theme) 🏅 `stablyai.orca-nord-theme` - A cool, low-contrast application theme inspired by arctic colors.
- [One Dark Pro for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/one-dark-pro-theme) 🏅 `stablyai.orca-one-dark-pro-theme` - Atom's iconic One Dark, in the One Dark Pro, Darker and Flat variants, with matching code and terminal colors.
- [Orca Midnight](https://github.com/stablyai/orca-plugins/tree/main/plugins/midnight-theme) 🏅 `stablyai.orca-midnight-theme` - A quiet dark theme tuned for long coding sessions.
- [Orca OLED](https://github.com/stablyai/orca-plugins/tree/main/plugins/oled-theme) 🏅 `stablyai.orca-oled-theme` - A true-black dark theme and terminal theme for OLED displays.
- [Rosé Pine for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/rose-pine-theme) 🏅 `stablyai.orca-rose-pine-theme` - All natural pine, faux fur and a bit of soho vibes: Rosé Pine and Moon for dark mode, Dawn for light mode.
- [Solarized Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/solarized-light-theme) 🏅 `stablyai.orca-solarized-light-theme` - A warm cream application theme based on Ethan Schoonover's Solarized Light palette, with matching terminal colors.
- [Tokyo Night for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/tokyo-night-theme) 🏅 `stablyai.orca-tokyo-night-theme` - Tokyo Night, Tokyo Night Storm and Tokyo Night Light app themes with matching code and terminal colors.
- [VS Code Default Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/vscode-default-themes) 🏅 `stablyai.orca-vscode-default-themes` - Unofficial ports of VS Code's default color themes: Dark Modern, Light Modern, Dark+ and Light+.
- [Monospace Themes](https://github.com/faisalmuhammad/orca-monospace-themes) ★10 `faisalmuhammad.monospace-themes` - Monospace Light and Dark themes for Orca, with app colors, editor syntax highlighting, and matching terminal palettes. Ported from Keksi’s VS Code themes.
- [ASCII Themes](https://github.com/dohaidang/orca-theme-plugin) ★3 `dohaidang.living-ascii-themes` - 20 animated ASCII wallpapers (15 dark, 5 light) with matching sidebar variants, terminal palettes and file icons. Video on Orca 1.4.254+, still image on older…
- [Claude Paper theme](https://github.com/gongxliang/claude-paper) ★3 `gongxliang.claude-paper` - Claude-inspired light and dark colors for Orca Chat and agent terminals, with 455 distinct file icons, calm honey-kraft folders and optional IBM Plex Mono.
- [Catppuccin for Orca](https://github.com/vale-c/orca-catppuccin) ★2 `vale-c.catppuccin` - Soothing pastel app and terminal themes in all four Catppuccin flavors, with matching syntax colors.
- [IntelliJ New UI Themes](https://github.com/xiaoclovemoney/idea-new-ui-themes) ★2 `xiaoclovemoney.idea-new-ui-themes` - IntelliJ IDEA New UI and Islands colors for Orca: app themes, code highlighting, terminal palettes, New UI and Symbols file icons, and JetBrains Mono.
- [Neon Horizon](https://github.com/yuribodo/neon-horizon) ★2 `yuribodo.neon-horizon` - A retro '80s neon dark theme for the app and terminal.
- [Borderless Mono](https://github.com/dimsedra/borderless-mono) ★1 `dimsedra.borderless-mono` - Borderless monochrome dark and light app and terminal themes for Orca.
- [Cyberpunk for Orca](https://github.com/vale-c/orca-cyberpunk) ★1 `vale-c.cyberpunk` - Neon Cyberpunk app, code and terminal colors for Orca, in three styles: Cyberpunk, Umbra and Scarlet.
- [Dracula Night](https://github.com/thailoc-dev/orca-dracula-night) ★1 `thailoc-dev.dracula-night` - Dracula on a deep indigo night for Orca: app, code editor and terminal colors with Dracula's pink, purple, cyan and green.
- [JumpLens · 代码导航](https://github.com/2589195970/jumplens) ★1 `2589195970.jumplens` - Java、Vue 与 JS/TS 代码导航、Java 语义着色和同版本 Git 提交阅读，提供 One Dark 与 IDEA 配色。
- [Moonlight for Orca](https://github.com/robmarcopolo/orca-moonlight-theme) ★1 `robmarcopolo.moonlight-theme` - Unofficial port of atomiks’ Moonlight II: a bubblegum-on-moonlit-navy dark theme (plus an italic variant) with matching code and terminal colors.
- [Phosphor Green](https://github.com/antsht/phosphor-green-orca) ★1 `antsht.phosphor-green` - An Orca app and terminal theme inspired by 1980s green-phosphor CRT displays.
- [Rosé Pine for Orca](https://github.com/thailoc-dev/orca-rose-pine) ★1 `thailoc-dev.rose-pine` - All natural pine, faux fur and a bit of soho vibes: Rosé Pine, Moon and Dawn as app and terminal themes, with matching syntax colors.
- [Solarized Plus](https://github.com/tiagodanin/orca-solarized-plus) ★1 `tiagodanin.solarized-plus` - Solarized Light for Orca with softer borders and higher-contrast text, in the app, editor and terminal.
- [Synthwave '2077](https://github.com/sachabigou/synthwave-2077-orca) ★1 `sachabigou.synthwave-2077` - Neon dark theme for the Orca interface, editor, and terminal.
- [Tokyo Night for Orca](https://github.com/vale-c/orca-tokyonight) ★1 `vale-c.tokyonight` - App and terminal themes in all four Tokyo Night styles, Night, Storm, Moon and Day, with matching syntax colors.
- [Arc Blueberry for Orca](https://github.com/vale-c/orca-arc-blueberry) `vale-c.arc-blueberry` - A deep blue dark app and terminal theme from Bearded Theme's Arc Blueberry, with matching syntax colors.
- [Arctic Night Theme](https://github.com/k22pr/arctic-night-theme) `k22pr.arctic-night-theme` - A minimal dark theme with cool blue accents, inspired by the Arctic night sky
- [Armada for Orca](https://github.com/davidseptimus/armada-theme-orca-plugin) `davidseptimus.armada-theme` - Dark and light color themes inspired by the themes of JetBrains Fleet and Air.
- [Aura for Orca](https://github.com/vale-c/orca-aura) `vale-c.aura` - Aura Dark as app, syntax and terminal themes for Orca.
- [Avari Glow](https://github.com/ostkost/avari-glow-orca-theme) `ostkost.avari-glow-theme` - Avari Glow dark theme inspired by @SIREN.UIX
- [Ayu for Orca](https://github.com/lkgilgamesh/orca-ayu) `lkgilgamesh.ayu` - Ayu Dark, Mirage and Light app and terminal themes, with ayu's syntax colors in the editor.
- [Carbon Indigo](https://github.com/hlhr202/orca-carbon-indigo) `hlhr202.carbon-indigo` - Carbon Indigo dark and light application, syntax, and terminal themes inspired by OpenChamber's OpenCode palette.
- [Catppuccin Exact for Orca](https://github.com/esykai/orca-catppuccin-exact) `esykai.catppuccin-exact` - Catppuccin for Orca: #1e1e2e canvas, #181825 panels and composer, without Orca's extra surface tint.
- [Claude Theme for Orca](https://github.com/jiangwanyutao/orca-claude-theme) `jiangwanyutao.claude-theme` - Authentic Claude Code aesthetic for Orca: warm charcoal and ivory canvases, midnight and pure white variants, signature terracotta accents, full chat suite,…
- [Cobalt2 for Orca](https://github.com/dawidwetzler/orca-cobalt2-theme) `dawidwetzler.cobalt2-theme` - Wes Bos’s Cobalt2: a deep blue app theme with yellow, orange and green code colors, plus matching terminal colors.
- [Cursor Dark (unofficial)](https://github.com/sheaguev/orca-cursor-dark-theme) `sheaguev.cursor-dark-theme` - An unofficial dark theme modelled on Cursor's default editor colors: teal keywords, orange types, pink strings on a #181818 editor.
- [Dark Purple](https://github.com/vibers-ai/orca-dark-purple-theme) `vibers-ai.dark-purple` - An unofficial Orca port of the Dark Purple theme for JetBrains IDEs: purple-gray panels, a deep editor background and the original code and console colors,…
- [Dim Sum Theme](https://github.com/dawidsok/dim-sum-orca) `dawidsok.dim-sum-theme` - Dim Sum themes for Orca: dim, Flexoki-inspired UI and terminal colors.
- [Everforest for Orca](https://github.com/ivo922/everforest-theme) `ivo922.everforest-theme` - Comfortable green-based dark and light application themes in hard, medium and soft contrast, with matching Everforest terminal colors.
- [Expo Theme](https://github.com/noripi10/orca-expo-themes) `noripi10.expo-themes` - Expo-inspired light and dark app themes, ported from expo/vscode-expo-theme.
- [Flexoki for Orca](https://github.com/dungnt95/orca-flexoki-theme) `dungnt95.flexoki-theme` - Unofficial port of Flexoki, the inky color scheme for prose and code by Steph Ango (stephango.com/flexoki): Light and Dark app themes, matching syntax and…
- [GitHub Dark for Orca](https://github.com/albuquerquesz/orca-github-dark-theme) `albuquerquesz.github-dark-theme` - A GitHub Dark theme for Orca with a lighter neutral gray interface and matching terminal colors.
- [Graphite](https://github.com/peterurban/orca-graphite-theme) `peterurban.graphite` - Graphite: a soft, low-glare dark theme for the Orca app and terminal, plus a darker variant.
- [Grok Themes](https://github.com/prabowosd/orca-grok-themes) `prabowosd.grok-themes` - Grok Night and Grok Day app and terminal themes, using the GrokNight palette from xai-org/grok-build.
- [Gruvbox Material](https://github.com/fang2hou/orca-gruvbox-material-theme) `fang2hou.gruvbox-material-theme` - All nine Gruvbox Material variants (hard, medium and soft backgrounds with the Material, Mix and Original foreground palettes) in dark and light, with…
- [Gruvbox Material for Orca](https://github.com/piter75/orca-gruvbox-material-theme) `piter75.gruvbox-material-theme` - Warm Gruvbox Material dark and light themes in Medium contrast, with uniform panel backgrounds, subtle dividers, and matching syntax and terminal colors.
- [Gruvbox Material Mix](https://github.com/fang2hou/orca-gruvbox-material-mix-theme) `fang2hou.gruvbox-material-mix-theme` - Gruvbox Material dark and light themes with the Mix foreground palette and Medium background contrast, with uniform panel backgrounds and matching syntax and…
- [Horizon Theme](https://github.com/flpcovre/horizon-theme) `flpcovre.horizon-theme` - A beautifully warm dual theme (Dark & Bright) for Orca, faithfully ported from Horizon Theme for VS Code.
- [Inkstone for Orca](https://github.com/wahaha1024/inkstone-orca) `wahaha1024.inkstone-theme` - 墨观 Inkstone — six Chinese-colour themes (three light, three dark) for the Orca interface, each with a matching terminal palette.
- [JetBrains Themes](https://github.com/cd3vane/jetbrains-orca) `cd3vane.jetbrains-themes` - Inspired by the JetBrains IDEs: Islands Dark, Islands Light and classic Dark colors, with matching editor syntax and terminal palettes. Not affiliated with…
- [Jinja Palettes](https://github.com/alvarovegaromero/orca-jinja-palettes) `alvarovegaromero.jinja-palettes` - Six classic color palettes (One Dark, Dracula, Monokai, Nord, GitHub Light, Solarized Light) tuned so Jinja delimiters, tags, variables and filters each stand…
- [Kanagawa](https://github.com/mike623/kanagawa-orca-theme) `mike623.kanagawa-theme` - Kanagawa Wave, Dragon and Lotus app, editor and terminal themes.
- [KTRZ Monokai for Orca](https://github.com/sasagar/orca-ktrz-monokai) `sasagar.ktrz-monokai` - A port of the KTRZ Monokai color scheme to Orca: flat Monokai themes (dark and light) with matching terminal themes and syntax colors.
- [Light Owl for Orca](https://github.com/wurenrumian/lightowl) `wurenrumian.night-owl-custom` - A clear, high-contrast Light Owl theme for Orca, based on Sarah Drasner's Night Owl Light.
- [Material Theme Ocean for Orca](https://github.com/said-zenhr/orca-material-ocean-theme) `said-zenhr.material-ocean-theme` - Material Theme Ocean for the Orca app, code editor and terminal.
- [Monokai](https://github.com/ehart004/orca-monokai-theme) `ehart004.monokai-theme` - Monokai for Orca's app, editor and terminal: the classic palette, plus a variant matching VS Code's built-in Monokai.
- [Monokai Midnight](https://github.com/sumonta056/orca-midnight-dev) `sumonta056.monokai-midnight` - Monokai-style dark theme with deeper backgrounds, a matching terminal, and rich syntax for Java, Vue, Go, Python, C and C++.
- [Monokai Pro (CE)](https://github.com/cuni0716/monokai-pro-orca) `cuni0716.monokai-pro-ce-theme` - Monokai Pro (CE), the community edition of Monokai Pro for Orca: application, syntax and terminal colors (default filter).
- [Neo Brutalism](https://github.com/feifeifeimoon/orca-neo-brutalism) `feifeifeimoon.neo-brutalism` - High-contrast Neo Brutalism and pop-art color themes for Orca: crisp ink borders, warm paper and dark ink canvases, a signal-yellow frame variant, and five…
- [Neon Glass](https://github.com/unz47/neon-glass-theme) `unz47.neon-glass` - Frosted glass themes for Orca, dark and light, lit by a neon pink accent. With matching terminal colors.
- [Nightwave](https://github.com/luckjokerwang/nightwave-theme) `luckjokerwang.nightwave-theme` - 赛博朋克深色主题：品红与紫色主导，覆盖应用、Chat、编辑器与终端。
- [NodeSource theme](https://github.com/nodesource/nodesource-orca-theme) `nodesource.nodesource-theme` - NodeSource brand themes for Orca: dark and light app themes with matching terminal palettes, plus Source Sans 3 and SauceCodePro Nerd Font Mono.
- [Nord Midnight](https://github.com/marco-calderon/nord-midnight-orca-theme) `marco-calderon.nord-midnight-theme` - Nord on a deeper, uniform #1C1E21 background that is easier on the eyes, plus a matching light theme.
- [Oceanic Custom](https://github.com/facundomalgieri/oceanic-orca) `facundomalgieri.oceanic-custom` - Oceanic-inspired dark theme with cyan accents. Same palette as the Oceanic Custom VS Code / Cursor and Warp themes.
- [OLED Pair](https://github.com/aamonnaig4/orca-plugins) `aamonnaig4.oled-pair` - True black and true white themes with matching terminal colors. The dark theme is an unchanged copy of the MIT-licensed Orca OLED theme.
- [One Dark Vivid](https://github.com/saltshakerlabs/orca-one-dark-vivid) `saltshakerlabs.one-dark-vivid-theme` - One Dark with the saturated palette of JetBrains' One Dark Vivid, in plain and italic variants, with a matching terminal palette.
- [Onyx](https://github.com/yyxxd/orca-theme-onyx) `yyxxd.onyx` - A dark and light theme suite for Orca: Obsidian and Ember for the dark slot, Crystal and Alabaster for the light one, each paired with a matching terminal…
- [OpenCode Theme](https://github.com/surferhalo/orcaopencodetheme) `surferhalo.opencode-theme` - OpenCode TUI's New and Classic dark palettes for Orca, tuned for the native Agent Chat: amber bold, green inline code, cyan links and OpenCode diff colors.
- [OrcaJ](https://github.com/juansarnaude/orcaj) `juansarnaude.orcaj` - Code navigation for Java, Vue and JS/TS, Java semantic coloring and same-version Git commit review, with One Dark and IDEA palettes.
- [Palenight](https://github.com/mrakofff/orca-palenight-theme-plugin) `mrakofff.palenight-theme` - Material Palenight: a dark app theme with matching editor code colors and terminal palette.
- [Palenight Theme for Orca](https://github.com/vann-dev/orca-palenight-theme) `vann-dev.palenight-theme` - Material Palenight for Orca: Palenight, Palenight Italic, Palenight Operator and Palenight (Mild Contrast) with matching code and terminal colors.
- [Phosphor Amber](https://github.com/antsht/phosphor-amber-orca) `antsht.phosphor-amber` - An Orca app and terminal theme inspired by 1980s amber-phosphor CRT displays.
- [PotiWave](https://github.com/eliomelo/orca-potiwave-theme) `eliomelo.potiwave-theme` - Neon synthwave themes for Orca: a near-black dark theme and a soft lavender light theme, with matching syntax and terminal colors. Inspired by SynthWave '84.
- [Quiet Pastel](https://github.com/hadisd/quiet-pastel) `hadisd.quiet-pastel` - Two dark, pale blue-violet themes with pastel accents and matching terminal themes: Quiet Pastel Moonlit (brighter) and Quiet Pastel Hush (dimmer).
- [Retro 98](https://github.com/ddoobyddooby/orca-retro-theme) `ddoobyddooby.retro-98-theme` - A retro 90s desktop look for Orca: silver panels, navy highlights, a teal night variant, a classic blue-editor variant, a black retro terminal and pixel-art…
- [Seasons](https://github.com/sjlee42/seasons) `sjlee42.seasons` - Four light themes, one for each season, with matching terminal palettes.
- [Shades of Purple for Orca](https://github.com/vale-c/orca-shades-of-purple) `vale-c.shades-of-purple` - Shades of Purple and its Super Dark style as app, syntax and terminal themes for Orca.
- [Signature Themes & Terminal Presets](https://github.com/gek0v/orca-signature-themes) `gek0v.signature-themes` - Curated dual-mode themes (Material 3, Dala, Discord, Dope Security, Raycast, zkPass, Miranda) with matching ANSI terminal palettes for Orca.
- [Solarized Dark for Orca](https://github.com/inody/orca-solarized-dark-theme) `inody.solarized-dark-theme` - An unofficial Solarized Dark application and editor theme with matching terminal colors.
- [Spacemacs for Orca](https://github.com/suside/spacemacs-orca-theme) `suside.spacemacs-orca-theme` - Classic Spacemacs Dark and Light themes for Orca, covering the application UI, syntax highlighting, and integrated terminal.
- [Stillwater](https://github.com/heath0xff/stillwater) `heath0xff.stillwater` - A quiet, dark theme for Orca's interface, code editor, and terminals. Blended from Nord and Dracula.
- [Superset Dark](https://github.com/mattguetta/orca-theme-superset-dark) `mattguetta.superset-dark-theme` - Thème sombre chaud (app + terminal) importé de Warp : fond #151110, accent orange #e07850.
- [T3 Code](https://github.com/unisol1020/orca-t3code-theme) `unisol1020.t3code-theme` - T3 Code's stock look for Orca: pure-black dark and zinc light app themes, Pierre code colors, and matching terminal palettes.
- [T3 Ocean for Orca](https://github.com/jason-shen2/t3-ocean-for-orca) `jason-shen2.t3-ocean-light` - An unofficial port of the T3 Code Ocean light and dark app themes for Orca.
- [Vesper for Orca](https://github.com/renanleonel/vesper-orca) `renanleonel.vesper-theme` - Unofficial port of Rauno Freiberg's Vesper: a black theme with peppermint and orange accents, with matching code and terminal colors.
- [Vesper++](https://github.com/arshvinw5/vesper-orca-theme) `arshvinw5.vesper-pp-theme` - Vesper++ for Orca: warm peach and mint on near-black, ported from the Vesper++ VS Code theme (based on Vesper by raunofreiberg).
- [Void Glow](https://github.com/duck1eee/void-glow) `duck1eee.void-glow` - A near-black deep-space theme with a realistic starfield and drifting cosmic dust wallpaper, plus a pure OLED black variant. To see the wallpaper, set…
- [Win 2000 Sky](https://github.com/hexmyn/orca-win-2000-theme) `hexmyn.service-pack-sky` - A Windows 2000-inspired light theme with sky-blue tabs, warm gray panels, classic editor inks and a midnight-blue console.
- [Xclas721-theme](https://github.com/xclas721/xclas721-theme) `xclas721.xclas721-theme` - A dark teal app theme with matching code and terminal colors.
- [Yotei](https://github.com/bzenky/yotei-orca) `bzenky.yotei-theme` - Dark theme inspired by a purple/red sky at dawn. Yotei, Yotei Midnight and Yotei Dawn, with matching syntax and terminal colors.
- [Zinc](https://github.com/monarchmaisuriya/zinc-orca-theme) `monarchmaisuriya.zinc` - Paseo's neutral Zinc dark palette adapted for Orca, with matching editor and terminal colors.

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
- [VS Code Icons](https://github.com/heibaige123/orca-vscode-icons) `heibaige123.vscode-icons` - VS Code Icons for Orca's file tree: 300 extensions, 131 special file names and 55 folder names, with expanded-folder variants, in a dark and a light flavour.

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
- [MATLAB Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/matlab) 🏅 `stablyai.orca-matlab` - Syntax highlighting, comment toggling and bracket matching for MATLAB .m files.
- [Nix Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/nix) 🏅 `stablyai.orca-nix` - Syntax highlighting and editor configuration for Nix files.
- [OCaml Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/ocaml) 🏅 `stablyai.orca-ocaml` - Syntax highlighting for OCaml implementations, interfaces and MLX files.
- [Prisma Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/prisma) 🏅 `stablyai.orca-prisma` - Prisma-aware highlighting for .prisma schema files: block keywords, model names, scalar types, attributes and built-in functions.
- [QML Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/qml) 🏅 `stablyai.orca-qml` - Syntax highlighting for Qt QML files and qmldir module files.
- [Systemd Unit Files](https://github.com/stablyai/orca-plugins/tree/main/plugins/systemd) 🏅 `stablyai.orca-systemd` - Syntax highlighting for systemd unit files and Podman Quadlet files.
- [Taxi Timesheets Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/taxi) 🏅 `stablyai.orca-taxi` - Syntax highlighting for Taxi timesheet (.tks) files.
- [VCL Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/vcl) 🏅 `stablyai.orca-vcl` - Syntax highlighting for Varnish and Fastly VCL files.
- [VHDL Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/vhdl) 🏅 `stablyai.orca-vhdl` - Syntax highlighting for VHDL design and testbench files.
- [Jsonnet Syntax](https://github.com/mars-crater/orca-jsonnet-syntax) ★2 `mars-crater.jsonnet-syntax` - Syntax highlighting, comment toggling and bracket matching for Jsonnet and Libsonnet files.
- [Nushell](https://github.com/christianlemer/orca-nushell-syntax) ★2 `christianlemer.nushell-syntax` - Syntax highlighting, comment toggling and bracket matching for Nushell scripts (.nu) and data files (.nuon).
- [Rails Syntax](https://github.com/ddantran/orca-rails-syntax) ★1 `ddantran.rails-syntax` - Ruby and ERB syntax highlighting for Rails, using the grammars of the Ruby LSP VS Code extension.
- [Textile](https://github.com/ruchkung/orca-textile) ★1 `ruchkung.textile` - Syntax highlighting and formatted previews for Textile files.
- [C# Syntax](https://github.com/gaoshang212/orca-csharp) `gaoshang212.csharp` - Syntax highlighting, comment toggling and bracket pairing for C# files.
- [C/C++ & CMake Kit](https://github.com/be0hhh/orca-cpp-kit) `be0hhh.cpp-kit` - C++ inline/template and module syntax with native-style colors, CMake scripts, and CMake cache highlighting.
- [CFML](https://github.com/cfmleditor/orca-cfml) `cfmleditor.cfml` - ColdFusion (CFML) highlighting for tag templates, script components and .cfs files, with embedded CSS, JavaScript and SQL.
- [D](https://github.com/ernlel/orca-d-syntax) `ernlel.d-syntax` - Syntax highlighting for the D programming language: .d and .di files, with attributes, template syntax, string interpolation and nested comments.
- [DBML](https://github.com/brian-rey-development/orca-dbml) `brian-rey-development.dbml` - DBML schemas as live ER diagrams: highlighting, diagnostics and completion, a split code and diagram view, and PNG or SVG export.
- [Dbt SQL](https://github.com/maximeberetvas/orca-dbt-syntax) `maximeberetvas.dbt-syntax` - Syntax highlighting for dbt SQL models (Analytics SQL + Jinja2).
- [Fizz](https://github.com/karazum/orca-fizz-syntax) `karazum.fizz-syntax` - Syntax highlighting for Fizz migration files (.fizz) from Buffalo's pop, with embedded SQL in sql(...) calls.
- [Fountain](https://github.com/davidtaboas/orca-fountain-plugin) `davidtaboas.fountain` - Fountain screenplay support: full-syntax highlighting, a Screenplay view to read your script as printed pages or write it with screenplay formatting as you…
- [Gherkin](https://github.com/j7-dev/orca-gherkin-syntax) `j7-dev.gherkin-syntax` - Syntax highlighting for Gherkin (.feature) files, with English and Chinese keywords.
- [Go Syntax](https://github.com/saltshakerlabs/orca-go-syntax) `saltshakerlabs.go-syntax` - Rich Go highlighting: types, functions, parameters, fields and constants each get their own color. Also highlights go.mod and go.work.
- [Jinja Syntax](https://github.com/alvarovegaromero/orca-jinja-syntax) `alvarovegaromero.jinja-syntax` - Jinja and Jinja2 template highlighting (.j2, .jinja, .jinja2) with VS Code's Better Jinja grammar: HTML templates with HTML, CSS and JavaScript colored, Jinja…
- [Laravel Blade Syntax](https://github.com/flpcovre/orca-blade-syntax) `flpcovre.blade-syntax` - Laravel Blade highlighting (.blade.php) with PHP, HTML, CSS, JavaScript and SQL support.
- [Liquid Syntax](https://github.com/ivo922/liquid-syntax) `ivo922.liquid-syntax` - Shopify Liquid highlighting for .liquid files, with HTML, CSS, JavaScript and {% schema %} JSON inside them.
- [Luau Syntax](https://github.com/kianxm/orca-luau) `kianxm.luau-syntax` - Luau highlighting for .luau and .lua files: type annotations, generics, string interpolation, attributes and the Roblox standard library.
- [Make](https://github.com/karazum/orca-make-syntax) `karazum.make-syntax` - Syntax highlighting for GNU Makefiles (Makefile, GNUmakefile, *.mk, *.make, *.mak), with shell highlighting in recipes.
- [PHP Syntax](https://github.com/4bdullatif/orca-php-syntax) `4bdullatif.php-syntax` - PHP highlighting with the HTML, CSS, JavaScript and SQL around and inside it, using VS Code's grammars.
- [Rego Syntax](https://github.com/royklo/orca-rego) `royklo.rego-syntax` - Syntax highlighting for Open Policy Agent Rego (.rego) files.
- [Rhai Syntax](https://github.com/thirstydevil/rhai-syntax) `thirstydevil.rhai-syntax` - Rhai syntax highlighting, adapted from rhaiscript/sublime-rhai for Orca.
- [SQL & Dataform SQLX Syntax](https://github.com/pereiraemerson-afk/orca-sql-syntax) `pereiraemerson-afk.sql-syntax` - Syntax highlighting for SQL (ANSI, PostgreSQL, T-SQL, PL/SQL, MySQL, BigQuery) and Dataform .sqlx files.
- [Svelte Syntax](https://github.com/gzimbron/svelte-syntax-orca) `gzimbron.svelte-syntax` - Self-contained syntax highlighting for Svelte components (.svelte).
- [Vue.js Syntax](https://github.com/gzimbron/vuejs-lang-orca) `gzimbron.vuejs-lang` - Self-contained syntax highlighting for Vue single-file components (.vue).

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
- [Ukrainian language pack](https://github.com/mancunianez/orca-ukrainian) `mancunianez.ukrainian` - Translates the Orca interface into Ukrainian.
- [日本語（補完）](https://github.com/x-taqu/orca-japanese) `x-taqu.japanese` - Orca の画面を日本語で表示します。内蔵の日本語訳にない文言を DeepL の機械翻訳で補う、非公式のコミュニティ翻訳です。
- [简体中文](https://github.com/jiaonang/orca-chinese) `jiaonang.zh-cn` - 完整的简体中文界面语言包：补全 Orca 内置中文缺失的条目，并统一 agent、tab 等术语的译法。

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
- [Microsandbox workspaces](https://github.com/hijiri-sec/microsandbox-workspaces) `hijiri-sec.microsandbox-workspaces` - Run each Orca workspace in its own microsandbox microVM: own kernel, own Docker Engine, deny-by-default network. No Docker needed on the host.
- [Prized Sandbox](https://github.com/prized-dev/orca-prized-plugin) `prized-dev.prized-sandbox` - Run each Orca workspace in its own Prized sandbox, reached over SSH. Sleeping the workspace pauses the sandbox with its memory and files, so a tmux session in…
- [Runzivo Sandboxes](https://github.com/runzivo/rzv-orca-plugin) `runzivo.runzivo-sandboxes` - Run each Orca workspace in its own Runzivo Firecracker microVM, reached over SSH with short-lived certificates. Billed in equivalent minutes from your Runzivo…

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
