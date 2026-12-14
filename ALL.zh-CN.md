# Awesome Orca Plugins：完整列表 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[English](ALL.md) | **简体中文**

> [Orca](https://github.com/stablyai/orca)（Stably 出品的 AI 编程代理开发环境）的插件、主题与资源精选列表。

Orca 从 1.4 版起支持插件：界面主题、终端主题、图标主题、语法高亮、界面语言包、自定义编辑器、侧边栏面板、命令，以及响应代理事件的后台程序。本列表收录了通过 Orca 插件目录检查的 **1066 个插件**（官方46个、社区1020个），按用途分类，每类按 GitHub star 数排序。

Orca 官方和社区插件目录里的全部插件，每周自动更新。**[← 回到精选列表](README.zh-CN.md)**

*最后更新：2026-12-14。本列表与 Stably 公司无隶属关系。* 注意：这里说的是 Stably 的 Orca，不是笔记软件 [Orca Note](https://github.com/sethyuan/awesome-orcanote)、3D 打印切片软件 OrcaSlicer，也不是 GNOME 的 Orca 读屏软件。插件说明由英文原文翻译，以插件仓库原文为准。

## 目录

- [快速上手](#快速上手)
- [代理监控与编排](#代理监控与编排) (134)
- [用量、额度与账号](#用量额度与账号) (126)
- [Git、PR 与代码评审](#gitpr-与代码评审) (143)
- [任务、工单与项目管理](#任务工单与项目管理) (61)
- [提示词、技能与 MCP](#提示词技能与-mcp) (43)
- [数据库、API 与数据](#数据库api-与数据) (42)
- [预览、文档与图表](#预览文档与图表) (70)
- [系统、终端与运行环境](#系统终端与运行环境) (46)
- [通知与第三方集成](#通知与第三方集成) (14)
- [其他工具](#其他工具) (153)
- [自定义编辑器](#自定义编辑器) (5)
- [界面主题](#界面主题) (124)
- [终端主题](#终端主题) (5)
- [图标主题](#图标主题) (12)
- [编程语言支持与语法高亮](#编程语言支持与语法高亮) (56)
- [界面语言包](#界面语言包) (15)
- [工作区虚拟机配方](#工作区虚拟机配方) (11)
- [游戏与娱乐](#游戏与娱乐) (6)
- [相关资源](#相关资源)
- [参与贡献](#参与贡献)

## 快速上手

下面任何一个插件都可以用命令行安装，也可以在 Orca 的 **Settings → Plugins** 里安装：

```sh
orca plugin install <发布者.插件id>      # 从插件目录安装
orca plugin install owner/repo           # 直接从 GitHub 仓库安装
```

只含内容的插件（主题、图标、语法、语言包）安装时不需要授权。会运行代码的插件会列出它要申请的权限，需要加 `--approve <fingerprint>` 确认。社区插件只经过自动检查，没有人工审核，授权前请先看清它申请了哪些权限。

在 Orca 里接入社区插件目录：Settings → Plugins → Add marketplace，URL 填 `https://github.com/stablyai/orca-community-plugins.git`，ref 填 `main`。

图例：🏅 Stably 官方插件 · ★ 插件源码仓库的 GitHub star 数

## 代理监控与编排

- [Weixin Bot (Unofficial)](https://github.com/woyun520/orca-mira-plugins) ★48 `woyun520.weixin-bot` - 非官方社区插件（与腾讯微信官方无隶属关系）/ Unofficial community plugin (not affiliated with Tencent Weixin). 基于 MIT 开源 iLink Bot 协议，在 Orca 侧栏扫码登录实现手机微信与 Orca 双向对话、发图发文件、远程派发 Orca…
- [ChatStamp](https://github.com/iosrxwy/chatstamp) ★22 `iosrxwy.chatstamp` - Orca 里各个代理的会话结束时，把标题收成 MMDD｜类型｜主题。
- [Agent Inbox](https://github.com/felix-lj-ct/orca-agent-inbox) ★19 `felix-lj-ct.agent-inbox` - 你的代理和脚本在等你处理的事项，集中在一个侧边栏面板里：它们在看板上搁置的工作区及原因，以及它们发来的消息。它们会在你工作流中需要你的节点调用同一个CLI。
- [Office Tycoon for Orca](https://github.com/palulabs/orca-tycoon) ★12 `palulabs.office-tycoon` - 你Orca主机上的每个代理，都是大亨经营风格办公室里的一个像素小员工。
- [Agent Deck for Orca](https://github.com/1am/orca-agent-deck) ★10 `1am.agent-deck` - 一眼看出哪个Orca代理需要你。每个窗格对应一个Stream Deck按键，显示其状态，按下即可聚焦该窗格。
- [Agent Center](https://github.com/klausbegnis/agent-center) ★9 `klausbegnis.agent-center` - 每个项目一间酒馆，你的代理是演绎自己工作的角色。可以只是看着它们，也可以开启放置自动战斗：等级和战利品、不断成长的聚落和城市、特质、成就、每日任务、图鉴和Boss地牢。
- [Bitlings](https://github.com/maartennieuwelink/bitlings) ★6 `maartennieuwelink.bitlings` - Your Orca bots as Bitlings: pixel-art characters on a plaza, earning accessories as they work.
- [Bot Inbox](https://github.com/ablause/orca-bot-inbox) ★6 `ablause.bot-inbox` - 把所有Orca机器人在等你处理的事项集中到一个侧边栏面板，最需要你的排在最前。可直接在面板里回答机器人的问题，把事项推迟到明天或下周，查看相关PR，并在状态栏统计需要你处理的数量。
- [Colab GPU (Community) for Orca](https://github.com/vzxxbacq/orca-colab) ★6 `vzxxbacq.colab` - 为Claude Code、Codex和你其他的Orca代理提供Google Colab GPU：启动T4、L4或A100运行时，同步代码，运行训练任务并取回结果。
- [Open Source Health](https://github.com/eddiejaoude/orca-plugin-oss-health) ★6 `eddiejaoude.oss-health` - Audit your repository's open-source health and get prioritised fixes you can hand to a coding agent.
- [Agent Context Bridge](https://github.com/jjgouveia/agent-context-bridge) ★4 `jjgouveia.agent-context-bridge` - Injects your canonical context (bootstrap, napkins, rules) into every agent Orca launches — any harness, one source of truth.
- [WeChat ClawBot](https://github.com/lukechu88/orca-weixin) ★4 `lukechu88.weixin-clawbot` - 把微信ClawBot（腾讯官方iLink协议）直接连接到你本地的Orca机器人：扫码登录、多机器人路由，以及零云中转的媒体传输。
- [Agent Inbox](https://github.com/anthony-fp/orca-agent-inbox) ★3 `anthony-fp.agent-inbox` - 在右侧边栏新增Agent Inbox标签页。它提供工作区计划的整体视图、等你决定的问题，以及代理读你的代码时发现的bug，还列出需要你自己完成的后续任务，免得遗漏。支持Claud…
- [Bot Office](https://github.com/tornadodai/orca-bot-office) ★3 `tornadodai.bot-office` - 2.5D插画风办公大楼，加内置的机器人人才市场（24个官方模板、一键分享脱敏包、点赞和原生雇用）、交互式决策回复，以及SVG团队分析仪表盘。
- [Goals for Orca](https://github.com/omarshahine/orca-goals) ★3 `omarshahine.goals` - Gives your Orca bots a background mind: cited memory, people pages, daily Ideas, nightly reflection and goal research, kept as plain files you can read, edit…
- [GTA 6 AutoClipper Agent (Unofficial)](https://github.com/maliot100x/gta6-autoclipper-agent) ★3 `maliot100x.gta6-autoclipper-agent` - Unofficial GTA 6 clipping desk for Orca agents, not affiliated with or endorsed by Rockstar Games or Take-Two Interactive: installs the repo, its Python venv…
- [Omni Annotator](https://github.com/jackxu3111/orca-omni-annotator) ★3 `jackxu3111.omni-annotator` - Universal file annotation plugin for Orca — box & pin annotations with multi-comment threads and one-click send to Orca Chat or Terminal agents. Currently…
- [Pixel Base](https://github.com/chantawatthanyaphattharin/pixel-base) ★3 `chantawatthanyaphattharin.pixel-base` - 为你的AI代理打造的等距像素风虚拟办公室。在Orca里运行的每个代理都变成一个小办公室员工：工作时坐在桌前，等你时举起“?”，被阻塞时喊出“!”，空闲时溜达到休息区。点击角色可查…
- [Agent Advisor](https://github.com/aeldi/orca-agent-advisor) ★2 `aeldi.agent-advisor` - Two-tier second-opinion advisor for Orca agents with invisible headless routing (Claude Code /advisor style), live model & effort selection, persistent…
- [Agent Network](https://github.com/erom/orca-plugin-agent-network) ★2 `erom.agent-network` - 让Orca工作区里的编码代理互相发消息：为每个harness安装队友说明，并显示每个工作区的代理及其最新消息。
- [Agent Profiles](https://github.com/erom/orca-plugin-agent-profiles) ★2 `erom.agent-profiles` - 用保存的配置启动Orca的代理：模型、推理强度、额外参数，对Claude还可指定Ollama或OpenRouter等提供商。
- [Before / After](https://github.com/manasbhati24/orca-before-after) ★2 `manasbhati24.before-after` - 保存你的代理修改过的Figma界面，并让你在修改前后版本之间来回对比。
- [Bot 指挥台](https://github.com/backtthefuture/orca-bot-center) ★2 `backtthefuture.bot-command-center` - 右侧边栏多节点 Bot 指挥台：按群组与独立分区实时总览本机与远端 Bot 状态，支持宫格/列表切换与一键直达会话。
- [Event Storming Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.event-storming-modeler` - 把.storm文件作为事件风暴看板打开：用便签、备注和箭头建模，并让代理对文件的修改与你的合并在一起。
- [Harness Switchboard](https://github.com/pawelkiszczak/harness-switchboard) ★2 `pawelkiszczak.harness-switchboard` - Route local inference engines (oMLX, Ollama, LM Studio, llama.cpp, vLLM, MLX) into 18 coding agent harnesses (including Freehand), Orca Bots, and Native Chat…
- [Oxolotl](https://github.com/bollekski/oxolotl) ★2 `bollekski.oxolotl` - A software factory that takes you from idea to solution. Shape your stories and follow every agent on a live map as they build, test and review your software.
- [Project Brain](https://github.com/bogusweb/orca-project-brain) ★2 `bogusweb.project-brain` - Projects for Orca: shared instructions, file-based memory and project context for every agent Orca launches. Opt-in per project.
- [Stream Deck Bridge](https://github.com/crilofer/orca-streamdeck) ★2 `crilofer.streamdeck-bridge` - 在Elgato Stream Deck上显示你的代理和机器人：按键上显示其状态，点按可打开工作区或机器人，跳转到某个代理或启动一个代理。
- [Strukt Editor](https://github.com/ianwelerson/strukt) ★2 `ianwelerson.strukt-editor` - Full VS Code for the workspace you’re in, one shortcut away. ⌘⌥E opens it in an Orca tab beside your agents, in Orca’s theme, with extensions from Open VSX.…
- [Wardley Maps Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.wardley-maps-modeler` - 把.wmap和.owm文件作为Wardley地图打开：把组件放在演化轴上，画出它们的依赖，并让代理对文件的修改与你的合并在一起。
- [Agent Board](https://github.com/0xnicholasy/orca-agent-board) ★1 `0xnicholasy.agent-board` - Every agent chat across all your projects in one sidebar list, grouped by project or by Needs you, Failed, Working and Done. Keyboard shortcuts jump to the…
- [Agent Claude Managed](https://github.com/erom/orca-plugin-cma) ★1 `erom.agent-claude-managed` - 在Orca里浏览你的Claude Managed Agents并操控它们的会话。
- [Agent CLI Permissions](https://github.com/klcd/agent-cli-permissions) ★1 `klcd.agent-permissions` - 查看规范的.agents/permissions/*.yml CLI命令规则（DENY > ASK > ALLOW），按权限组测试命令，并把它们同步到兼容的AI编码代理（Clau…
- [Agent World for Orca](https://github.com/vdhoangson/orca-agent-world) ★1 `vdhoangson.agent-world` - 你Orca主机上的每个代理都是一个小像素生物：水族箱里的鱼、田野里的农夫或空间站里的宇航员。
- [AhaKey Bridge](https://github.com/jake-101/ahakey-x1) ★1 `jake-101.ahakey` - 仅限macOS。需要在同一台Mac上单独安装并运行ahakey-daemon。把Orca代理状态映射到AhaKey X1灯条：工作时蓝色扫动，代理需要你时红色闪烁，完成时青色警笛。
- [AI Factory](https://github.com/websolutionfalcon/orca-aif) ★1 `websolutionfalcon.ai-factory` - Orca里的AI Factory工作流：为工作区代理提供快捷的/aif命令，并在状态栏和右侧边栏显示实时的计划、路线图和设置状态。
- [Antigravity Swarm Hive](https://github.com/wujiahu/antigravity-swarm-hive) ★1 `wujiahu.antigravity-swarm-hive` - 在Orca里以只读像素风蜂巢可视化Google Antigravity Swarm和子代理运行：动画蜂巢舞台、线程概览、留言板、带时间回溯重放的SVG图、GIF导出，以及实时成员…
- [B-Side](https://github.com/icaceresc/b-side) ★1 `icaceresc.b-side` - 在用代理构建时，在Orca里收听和管理你自己的音乐收藏。来自你的电脑或OneDrive，带同步歌词、三种皮肤，以及任何代理都能操控的DJ；仅限Windows，通过AIMP（免费）…
- [Backdrop](https://github.com/irozuku/backdrop) ★1 `irozuku.backdrop` - 把一张图片设为Orca终端和代理聊天背后的背景（壁纸），并按浅色或深色主题着色。从目录安装会显示内置图片；要使用你自己的图片，请从文件夹加载Backdrop。
- [Bot Items Board](https://github.com/penguinwokrs/orca-items-board) ★1 `penguinwokrs.items-board` - 一块宽看板，按状态列出每个Orca机器人的事项，可按请求（聊天）缩小范围，每个“需要你”的问题、其历史和机器人建议的回复都在一键之内。支持英语和日语。
- [Bot Tabs](https://github.com/catalinatcore/orca-bot-tabs) ★1 `catalinatcore.bot-tabs` - Quiet monochrome right-sidebar manager for Orca Bot tabs: custom icon & color groups, cross-group drag-and-drop, recent-activity filter, inline message…
- [CodeGraph Index](https://github.com/and3r817/orca-codegraph) ★1 `and3r817.codegraph` - 非官方。为每个新工作区构建CodeGraph索引，并让代理等到索引就绪后再开始。
- [Dungeon Guild for Orca](https://github.com/whitepage/dungeon-guild) ★1 `whitepage.dungeon-guild` - Every Orca bot and agent as a pixel RPG hero: while they work, they fight orcs, skeletons and slimes.
- [Flightdeck for Orca](https://github.com/asterysk/orca-flightdeck) ★1 `asterysk.flightdeck` - 所有Orca编码代理集中在一个屏幕上：看哪些在运行、哪些需要你、哪些失败了，就地回答代理，打开全宽视图，并通过与任何Stream Deck相匹配的屏幕虚拟面板操控一切（硬件可选）。
- [Mission Control](https://github.com/sartorijr92/orca-mission-control) ★1 `sartorijr92.mission-control` - One dense panel for every bot chat and agent chat: live status, filters, and a key to jump to what needs you.
- [Muse Chat](https://github.com/ghoulghoulgo/orca-muse-chat) ★1 `ghoulghoulgo.muse-chat` - 在Orca侧边栏与你的个人代理Muse聊天，带实时在线状态（已连接以及Muse正在做什么），并与主聊天双向同步。
- [Orukai](https://github.com/shimabox/orukai) ★1 `shimabox.orukai` - Never miss an agent session waiting for your reply. Lists agent sessions across all workspaces, jumps to the tab on click, and starts new requests.
- [Pipeline](https://github.com/augustovicente/orca-pipeline) ★1 `augustovicente.pipeline` - 为代理准备的分阶段工作流：规划、构建、测试和评审，在一次代理会话中串联完成。
- [Plane for Orca](https://github.com/decadance-dance/orca-plane) ★1 `decadance-dance.plane` - 在Orca侧边栏查看你未完成的Plane工作项：看分配给你的事项，阅读某个事项，并在新工作区里为它启动一个编码代理。支持Plane Cloud或自托管（API…
- [Pod](https://github.com/favasconcelos/ftools-orca-pod) ★1 `favasconcelos.pod` - 右侧边栏仪表盘，显示每个正在运行的代理：看哪些需要你、哪些在运行、哪些已完成，一键跳转过去。
- [Scheduled Scripts](https://github.com/prakashmaheshwaran/scheduled-scripts) ★1 `prakashmaheshwaran.scheduled-scripts` - Schedule Python scripts on macOS by Orca project and bot. Switch scopes, bulk add jobs, write a custom cron expression, and inspect status and output for…
- [Sidebar Player](https://github.com/glaicer/orca-sidebar-player) ★1 `glaicer.sidebar-player` - 在代理工作时，在Orca侧边栏看视频：来自你自己文件夹的文件，或YouTube视频和播放列表。代理完成或需要你时播放会暂停。
- [Talkback](https://github.com/callumjmac/orca-talkback-plugin) ★1 `callumjmac.talkback` - 听你的编码代理开口回话。把工作区焦点和代理状态转发给本地的orca-talkback守护进程，由它朗读每条已完成回复的简短摘要。
- [Traffic Light](https://github.com/angelcrown24/orca-traffic-light) ★1 `angelcrown24.traffic-light` - 观察代理活动，同步共享能力，并按需连接代理。
- [WakaTime for Orca](https://github.com/nknwns/orca-wakatime) ★1 `nknwns.wakatime` - 非官方WakaTime集成：在Orca处于焦点时，跟踪聚焦文件、保存、终端、内置浏览器和AI代理上花费的时间。数据只会发送到你自己的WakaTime账号。
- [Worker Explorer](https://github.com/atoy0m0/orca-worker-explorer) ★1 `atoy0m0.worker-explorer` - An Explorer-style file browser for the Bot screen sidebar: folder tabs with pins, back/forward/up, a path bar, the OS folder picker, a right-click menu with…
- [微信 ClawBot](https://github.com/loqiu/orca-wechat-bridge) ★1 `loqiu.wechat-binding` - 将本人微信的一对一对话连接到所选 Orca Bot。
- [Agent Headquarters](https://github.com/ozzy-e/agent-headquarters) `ozzy-e.agent-headquarters` - 让你的Orca代理在3D办公室里工作。每个工作区变成美国十二个科技中心之一（纽约、湾区、西雅图、奥斯汀等）里坐在工位上的一个人，并体现其状态：工作中的代理在敲键盘，被阻塞的坐着等…
- [Agent Roster](https://github.com/balakumardev/orca-agent-roster) `balakumardev.agent-roster` - 把Orca的Activity视图放进独立的侧边栏窗格，显示真实的会话标题，并提供在代理之间循环切换的快捷键。
- [Agent Split](https://github.com/aminechr54/orca-agent-split) `aminechr54.agent-split` - 一个快捷键即可把当前终端向右拆分，并在新窗格里启动你的编码代理（claude、codex或任何命令）。可配置两个槽位，另有状态栏按钮。
- [Agent Supervisor](https://github.com/juanikitro/orca-agent-supervisor) `juanikitro.agent-supervisor` - Supervise every coding agent across every Orca project: a board per project (Needs attention, Working, Completed), a needs-me queue, a graph of projects,…
- [Agent-hub](https://github.com/staixbwlb/ahub-orca) `staixbwlb.agent-hub-companion` - Optional. Picks an Orca workspace by its exact id, host and real folder, then opens the existing agent-hub console, dashboard or family console for it. It…
- [Agents Director](https://github.com/kyino-pan/agents-director) `kyino-pan.agent-activity` - 滚动七天的时间线，展示公开可观察到的Orca代理状态和会话摘要。
- [AgentVault](https://github.com/xbsheng/agentvault) `xbsheng.agentvault` - 本机 Bot 快照、审阅恢复与私有技能共享
- [AgY Swarm Panel](https://github.com/437204933/orca-agy-swarm-panel) `437204933.agy-swarm-panel` - 在Orca右侧边栏实时监控Google Antigravity（AgY）Swarm，含概览、成员、实时记录和看板。
- [Anti-hall](https://github.com/talas9/orca-anti-hall) `talas9.anti-hall` - A read-only window onto your local anti-hall engine in Orca's sidebar: health, what needs you, agents, guard blocks, mesh inbox and settings. It runs only the…
- [Auto Collapse](https://github.com/rolottr/orca-collapse) `rolottr.auto-collapse` - 自动折叠你已查看过的侧边栏项目：没有未读内容，没有代理在工作或等待，且不是你当前所在的工作区。有事需要你时项目会重新展开。
- [Auto-name agent tabs](https://github.com/cynosure159/orca-tab-auto-rename) `cynosure159.tab-auto-rename` - Automatically summarizes completed agent turns and renames local Chat and single-pane Terminal tabs without stealing focus, with manual-rename protection,…
- [Board Pro](https://github.com/chaoc2624/board-pro) `chaoc2624.board-pro` - Board Pro — 4-in-1 Agent Command Center: Review Board (inline Needs You decisions, dynamic timestamps & background AI titling), Command Room (live Bot…
- [Board status](https://github.com/diwakersurya/orca-board-status) `diwakersurya.board-status` - Posts each Orca agent's status to a Vercel Board (a local `board serve` by default): one thread per agent session in its project's channel, a reply when it…
- [Bot Bell](https://github.com/mhkang25/orca-bot-bell) `mhkang25.bot-bell` - A desktop bell for your Orca bots. Collects the questions your bots wait on you for and the messages they send, including bots on paired PCs, and serves them…
- [Bot Garden](https://github.com/renzheng0415/orca-bot-garden) `renzheng0415.bot-garden` - A handcrafted papercraft diorama garden for your Orca bots: track unread finished chats, reviewed memos, live workshops, and sunny picnic idle bots in one…
- [Bot Mascots](https://github.com/manomilano/orca-mascots) `manomilano.mascots` - 为你的Orca机器人准备的二十只光亮海洋吉祥物。选一只，选好背景和形状，保存为机器人头像。
- [Bot Projects](https://github.com/byoungholee0821/orca-bot-projects) `byoungholee0821.bot-projects` - Browse every project linked to your Orca Bot in per-project collapsible dropdowns in the right sidebar. Auto-discovers attached projects (plus manual…
- [Bot Projects Board](https://github.com/aprilvkuo/bot-projects-board) `aprilvkuo.bot-projects-board` - 右侧边栏看板，跟随当前活动的Orca机器人，发现并接管Orca托管和外部（agy/claude/codex）的会话，支持自动或手动会话分类、分组视图，以及结构化JSON分析导出。
- [Bot 工作台](https://github.com/silaswei-io/orca-bot-radar) `silaswei-io.bot-radar` - 跨平台（macOS/Windows/Linux）Orca 多 Bot 任务层级管理、新完成提醒、异常重试与实时关系图谱工作台。
- [Bot 市场](https://github.com/aorz/bot-market) `aorz.bot-market` - 在侧边栏浏览、筛选 Orca Bot 市场，一键复制可粘贴给任意 bot 执行的安装指引。
- [Bot 雷达](https://github.com/jerryul/orca-bot-radar) `jerryul.bot-board` - 列出所有 bot 及其对话，显示每个对话的状态。
- [Company HQ](https://github.com/jealousgx/orca-plugins) `jealousgx.company-hq` - Company HQ runs a company of Orca bots: a dashboard, decisions inbox, work tracker, projects, memory, personnel register and signed mandates, with Bot Brain…
- [Coordinator Board](https://github.com/hseunghwan/orca-coordinator-board) `hseunghwan.coordinator-board` - 按项目对代理会话分组，并回答在等你的那些，可在侧边栏面板或全宽仪表盘标签页中进行。
- [Crew](https://github.com/akitokunnn/crew-board) `akitokunnn.crew-board` - See every agent you dispatched from Orca at a glance: Orca bot workers, Crew-War dispatches and Claude Code / Codex subagents (read-only). / 一眼看清所有派出去的…
- [Decision Queue](https://github.com/pghoya2956/decision-queue) `pghoya2956.decision-queue` - Shows the human decisions an agent hub has queued, one card at a time in the sidebar, and submits your choice straight to the queue tool. The panel of the…
- [Design canvas](https://github.com/lilykos/orca-design) `lilykos.design-canvas` - 人和代理共同设计的地方：画布上的HTML画板，带评论、编辑和微调，由代理修订。
- [Dorca](https://github.com/nurollinsiii/dorca) `nurollinsiii.dorca` - Plan, implement, and review changes with separate coding agents. Use .relay.md contracts to approve plans, verify changes, and send review findings back to…
- [Files](https://github.com/pharosdigital/orca-files) `pharosdigital.file-browser` - Browse all your drives (server, Google Drive, kDrive, OneDrive, Dropbox, Koofr, Nextcloud, SFTP, S3 and 50+ via rclone) and attach files to your agent's next…
- [Foundry Hosted Agents (Unofficial)](https://github.com/haxudev/orca-foundry-hosted-agent) `haxudev.foundry-hosted-agents` - Unofficial community plugin (not affiliated with Microsoft): connect Orca to Microsoft Foundry Hosted Agents with Entra ID auth, dynamic discovery, and an…
- [Grok Bot (Unofficial)](https://github.com/ccyet/orca-grok-muse-plugins) `ccyet.grok-bot-direct` - Unofficial community plugin; not affiliated with or endorsed by Grok, xAI or Cursor. Dual-engine (grok-bot-sdk direct + GBA fallback) sidebar panel,…
- [Grok Bot (Unofficial)](https://github.com/woyun520/orca-mira-plugins) `woyun520.grok-bot-direct` - Unofficial community plugin (not affiliated with Grok, xAI, or Cursor). Dual-engine (grok-bot-sdk direct + GBA fallback) sidebar panel, full-width workbench…
- [Image Canvas Editor](https://github.com/igorgsduarte/orca-draw-plugin) `igorgsduarte.image-canvas` - Draw on images: pen, pencil, lines, arrows, rectangles, circles and text, with a color palette. Copy the result, or send it straight to an agent terminal.
- [Inplain](https://github.com/io-oi-ai/inplain-orca) `io-oi-ai.inplain` - Create decks, documents, and dashboards with the agents in Orca, then open and share them from an Inplain sidebar.
- [Intake Factory](https://github.com/fvambi/orca-intake-factory) `fvambi.intake-factory` - Agents analyse the project, ask you how a new project or feature should be built, then deliver it through an orchestrated pipeline: plan, parallel lanes that…
- [Island for Orca](https://github.com/leo-ni88/orca-island) `leo-ni88.agent-island` - MacOS上Orca的刘海风格灵动岛：一眼看出哪些代理需要你、已完成或失败，并直接跳转过去。
- [Jig](https://github.com/jig-harness/orca-plugin) `jig-harness.jig` - 当使用Jig的仓库里某个代理停下来等待输入或完成时，唤醒Jig的调度器，并显示这次触发做了什么。
- [Kittens Arcade](https://github.com/angtdiaz/kittens-arcade) `angtdiaz.kittens-arcade` - 小猫玩的像素风游戏，在等待代理时玩：Catching Kittens、Kitten Pairs和Kitten Maze。每局游戏获得的金币可为你的小猫买外套和帽子，为它的家买家具…
- [Local-decider](https://github.com/ziptie-soft/local-decider) `ziptie-soft.local-decider` - Refuses risky Claude Code tool calls and terminal sends in Orca, routes new agents to a model tier and flags turns that need you, using a deterministic guard…
- [Looknme Dam](https://github.com/meteorpark/looknmedam) `meteorpark.looknmedam` - See which agent sessions across all Orca workspaces need your approval, stopped on a failure or just finished, as character chips in the sidebar (Dam, or your…
- [Luban Chat](https://github.com/eppen/luban-orca-plugin) `eppen.luban-chat` - 通过ACP在侧边栏面板里运行Luban编码代理，无需终端，也不占用借来的代理槽位。
- [MIST Pet](https://github.com/crunchysoul/mist-pet) `crunchysoul.mist-pet` - A floating Pantheon-inspired MIST companion in your Orca sidebar. Pet her, feed her light, and watch her react live to your workspace agents.
- [Needs Review](https://github.com/j-nack/orca-needs-review) `j-nack.needs-review` - Moves Work Board cards for you: to Needs Review when an agent's reply needs you, back to In Progress when work starts, and to Done when it is closed out. A…
- [Needs You Inbox](https://github.com/zhucl1006/orca-needs-you-inbox) `zhucl1006.needs-you-inbox` - 跨 Bot 协同指挥塔与统一审批收件箱：同屏掌控「待拍板 · 正在执行 · 已完成」三区态势，带 Bot 头图的完整串行派单接力链、点击节点就地查看交付详情与 Worker 现场，支持分区折叠、顶栏秒级调频与一键安全批复。
- [OpenRig for Orca](https://github.com/hyein-cbio/openrig-on-orca) `hyein-cbio.openrig-for-orca` - Inspect tmux-backed OpenRig agent fleets, follow live sessions, and review team operations from an Orca sidebar.
- [Orbit](https://github.com/bdjohnson72/orbit-panel) `bdjohnson72.orbit-panel` - A calm night-sky view of your Orca agents: a planet per project, a dot per agent, an optional sun in the middle. Anything waiting on you pulses amber.
- [Orcaffein](https://github.com/canhta/orcaffein) `canhta.orcaffein` - 在Orca代理工作期间，让你的MacBook合盖后保持唤醒。仅限macOS。
- [Oxi Slides](https://github.com/ryujiyasu/orca-oxi-slides) `ryujiyasu.oxi-slides` - Read .pptx decks in Orca as slides, and play them full screen. Made for decks your agents write: the tab redraws when the file changes. Laid out by the Oxi…
- [PI Workflow Status](https://github.com/dom8509/pi-workflow-status) `dom8509.pi-workflow-status` - 在Orca里监控由pi-agent-suite驱动的Pi工作流：带工作流标签的代理活动列表，以及所选代理的流水线，显示已完成、当前和待处理的阶段。
- [Pixtuoid para Orca](https://github.com/icaceresc/pixtuoid-orca-windows) `icaceresc.pixtuoid-office` - 在Windows上打开一个悬浮的像素风办公室，你的Orca代理、它们的worker和子代理都以同事形象出现：可选官方Pixtuoid办公室，或Dungeons &…
- [Pod](https://github.com/erlhon9/orca-pod) `erlhon9.pod` - 在一张地图上查看并掌控每个Orca工作区和代理会话
- [Project Board · 项目看板](https://github.com/l1155665/orca-project-board) `l1155665.project-board` - 面向Orca机器人事项的本地看板：浏览项目进度，筛选卡片，查看事项活动。
- [Project Canvas](https://github.com/chiduk/orca-canvas) `chiduk.project-canvas` - 在自由画布上以头像形式查看你的项目：拖动、分组，并观察每个代理正在做什么。
- [Projects & Sessions](https://github.com/simplycreatecode/projects-sessions-sidebar) `simplycreatecode.projects-sessions-sidebar` - 你的项目及其名下的每个代理会话，在线的或过往的：状态、标题和时长，最新的在前。点击可跳转到在线会话或恢复已关闭的会话；+ 可在项目中启动新会话。
- [Putt Request](https://github.com/aamonnaig4/orca-plugins) `aamonnaig4.putt-request` - Orca侧边栏里的像素风迷你高尔夫，在等待代理时玩。离线单人，带私人排行榜。
- [Roundtable](https://github.com/yubinfengjjd/orca-roundtable) `yubinfengjjd.roundtable` - 原生聊天圆桌会议：在Orca聊天里调用$roundtable。主持代理通过原生调度组织独立提案、交叉质询和明确版本的共识；这个受信任的worker只负责注册技能并自检。没有面板界…
- [RPGameMenu](https://github.com/kamiyusense/rpgame-menu) `kamiyusense.rpgame-menu` - Your Orca bots as an RPG party in a big screen tab and the side panel, kept in sync. Answer them from a game menu. The phone view starts a local server only…
- [Seodraft](https://github.com/ch0rch/seodraft-orca) `ch0rch.seodraft` - 在Orca里运行你的seodraft内容流水线：流水线、内容地图、证据、档案、代理例程，以及你的代理在seodraft中所做操作的动态流。
- [Session Board](https://github.com/yoshhiide/orca-plugin-session-board) `yoshhiide.session-board` - 在侧边栏同时跟踪机器人的工作和常规Orca会话。
- [Session Deck](https://github.com/moyf/orca-session-deck) `moyf.session-deck` - See live agent session lights and status-bar counts. Focus terminal sessions or open the workspace for a chat. Windows desktop.
- [Smart Chat Namer](https://github.com/fireworkofsummer/smart-chat-namer) `fireworkofsummer.smart-chat-namer` - AI-powered conversation naming for Orca native chats and terminal agents. Supports OpenAI, DeepSeek, OpenRouter, Gemini, Anthropic, Ollama, and local agent…
- [Speak to Me for Orca](https://github.com/impinethanku/speak-to-me) `impinethanku.speak-to-me` - Hear your agents' replies read aloud as soon as they finish, from every chat, even with the sidebar closed. Offline Windows voices or Edge's online voices.…
- [Swarm Graph](https://github.com/purp1le/orca-swarm-graph) `purp1le.swarm-graph` - One canvas for a swarm of agents: who works on what on every computer, who waits for you, and where the work is heading. A live console on every agent, one…
- [Swarm Visualiser](https://github.com/nikolasgannon/orca-swarm-visualiser) `nikolasgannon.swarm-visualiser` - Real-time visualiser and control bridge for multi-agent swarms in Orca.
- [TAPD 待办](https://github.com/li363920783/orca-tapd-todo) `li363920783.tapd-todo` - 在 Orca 右栏查看指派给你的 TAPD 缺陷与需求，筛选、看详情，并一键派给 Orca agent。
- [Terminal Session Title](https://github.com/zl-liu713/orca-terminal-session-title) `zl-liu713.terminal-session-title` - Automatically keeps Orca terminal tab and pane titles synced with the active AI agent session name across Antigravity, Codex, Claude Code, Trae, and all other…
- [Test Runner](https://github.com/h00ns/test-runner-for-orca) `h00ns.test-runner` - 在侧边栏运行工作区的测试，代理完成后重新运行相关测试，并把失败结果反馈给代理。自动识别Vitest、Jest、Playwright、Cypress、Gradle、Maven和py…
- [Thread Card](https://github.com/thes1ngularity/thread-card) `thes1ngularity.thread-card` - A compact sidebar card for the chat thread you have selected: its state, its plan and earlier plans, what you last asked, what the agent last said, and any…
- [Threadbrief](https://github.com/naqswell/orca-threadbrief) `naqswell.session-summary` - Pick up where your agent left off. Read its last reply or a saved handoff with the goal, result and next step.
- [Tilawa](https://github.com/abdelrahmanaboegela/orca-tilawa) `abdelrahmanaboegela.tilawa` - Orca里的古兰经诵读：数百位诵读者或你自己的文件，在代理工作时播放。
- [Vault Secrets](https://github.com/fernando24164/vault-secrets) `fernando24164.vault-secrets` - Secret management: an encrypted vault, private 24-hour hand-offs to agents, and opt-in env injection into agent launches.
- [Video Annotator](https://github.com/batprem/orca-video-annotator) `batprem.video-annotator` - Open a local video in an Orca sidebar panel, scrub it, and attach timestamped notes (cut / keep / subtitle / effect) that an AI agent can read to edit the…
- [Walkie Talkie for Orca](https://github.com/icaceresc/orca-walkie-talkie) `icaceresc.walkie` - Talk to your Orca Bots with your voice: pick a bot, dictate (local Whisper, Spanish or English), send, and hear the answer read aloud. Windows; a game…
- [Whalesong](https://github.com/adamski93/whalesong-for-orca) `adamski93.whalesong` - Whalesong gives agent replies a play button: hear chat and terminal replies read aloud with natural voices, with code, links and IDs summarised instead of…
- [Workspace Guard](https://github.com/matteoeusebi/workspace-guard) `matteoeusebi.workspace-guard` - Blocks Claude Code file edits outside the workspace in Orca terminals, and reports other outside writes by agents. Community plugin, unofficial.
- [Workspace Namer](https://github.com/zifengjiang/orca-workspace-namer) `zifengjiang.workspace-namer` - 代理停止后，根据该对话被要求做的事重命名对话标签页。工作区保留原名。
- [会话资源](https://github.com/geq1fan/orca-chat-reclaim) `geq1fan.chat-reclaim` - 按工作区列出 agent 会话，只回收页签已关的空闲会话，覆盖所有工作区，补上 Orca 资源面板缺失的关闭按钮。
- [办公室平面图](https://github.com/li363920783/orca-office-panel) `li363920783.office-panel` - 把 Orca 的 bot 和会话画成一张办公室平面图：一级看每个 bot 的状态、进行中会话数和需要我数，点开看会话，点会话直接回复并读上下文。

**[⬆ 回到目录](#目录)**

## 用量、额度与账号

- [Fleet Monitor](https://github.com/mswdev/orca-fleet-monitor) ★101 `mswdev.fleet-monitor` - Orca的系统监控：显示本机和所有已配对远程服务器的实时CPU使用率、每核负载和内存使用情况（RAM、swap、内存压力）。就像为你所有机器准备的活动监视器或任务管理器：性能监控…
- [Pitwall](https://github.com/sonthh/orca-pitwall) ★16 `sonthh.pitwall` - 为你的编码代理打造的实时维修站：在Orca右侧边栏显示上下文、成本、子代理和每次工具调用。只读，本地运行，不联网。
- [Claude Accounts](https://github.com/baroned1707/orca-claude-accounts) ★14 `baroned1707.claude-accounts` - 添加、标注、更新、删除和切换Claude Code账号（一年有效期的`claude setup-token`令牌保存在系统密钥存储中），带令牌检查和各账号用量。侧边栏面板可用于桌…
- [Agent Pool & Test Queue](https://github.com/victorstochero/orca-agent-pool) ★9 `victorstochero.agent-pool` - 按各账号剩余的额度，把代理工作分摊到你的Claude、Codex和其他账号上，并让所有测试走同一个全机器范围的队列，避免并行worktree让机器过载或共用测试数据库。
- [Bot Metrics](https://github.com/ngoclinh93qt/orca-bot-metrics) ★7 `ngoclinh93qt.bot-metrics` - 查看你代理的令牌花到了哪里：启动上下文、工具输出、重复读取，以及没找到活干的运行，按机器人、工位、PR和运行统计，并可回放每一次模型调用。读取本机上的Claude…
- [The Lobby](https://github.com/lilykos/orca-the-lobby) ★7 `lilykos.the-lobby` - 在一个实时视图里查看每个worktree里的每个代理：每个项目一个房间里的像素人物，谁需要你或似乎卡住了，谁启动了谁的组织架构图，以及每个代理的上下文和令牌。一切都在你的机器上读…
- [Feishu Bots](https://github.com/yakwu/orca-feishu-bots) ★6 `yakwu.feishu-bots` - Bridge multiple Feishu/Lark self-built bots over persistent WebSocket to your local Orca Bots, with optional local-only token usage and cost attribution.
- [Usage Insights](https://github.com/etherll/orca-usage-insights) ★5 `etherll.usage-insights` - 按日、项目、模型和机器查看你的Claude Code、Codex和OpenCode令牌用量及估算API成本图表，另有费用去向明细，细到文件或命令，并附带可让代理解释高成本模式的提…
- [Dev Toolbox](https://github.com/thailoc-dev/orca-dev-toolbox) ★4 `thailoc-dev.dev-toolbox` - Orca侧边栏里的49款离线开发者工具：JWT、证书、Docker run转Compose、JSON diff、TOML、密钥脱敏、LLM令牌计数器、ANSI日志清理、cron、…
- [Skill Usage](https://github.com/brodesigns/orca-skill-usage) ★4 `brodesigns.skill-usage` - 按项目查看你在Claude Code、Codex和Gemini中真正用到了哪些技能、MCP服务器、代理和插件，以及未使用的那些占用了多少上下文令牌。支持英语、德语和西班牙语。仅限…
- [QuotaMax](https://github.com/desk36hq/quotamax) ★3 `desk36hq.quotamax` - 实时额度节奏、带“应用”按钮的模型与思考推荐，以及你各个AI编码订阅按API价格折算的成本估算。
- [Agent Accounts](https://github.com/anhvangiang/orca-agent-accounts) ★2 `anhvangiang.agent-accounts` - 为每个仓库、工作区或标签页选择运行代理所用的Claude Code和Codex账号，使用你在Orca里添加的账号。可把正在运行的Claude标签页切换到另一个账号。仅限macOS。
- [Antigravity & Agent Quotas](https://github.com/dastyx-t/antigravity-quotas) ★2 `dastyx-t.antigravity-quotas` - Safe, on-demand Antigravity 5-hour and weekly quota tracker (via official agy /usage) with customizable widgets and cross-agent session stats.
- [Antigravity Flow](https://github.com/mqnoy/orca-antigravity-flow) ★2 `mqnoy.antigravity-flow` - 面向Antigravity（agy）的敏捷工作流、多代理流水线、隔离的账号切换、可自定义的角色、功能使用监控，以及与Orca工作区看板的集成。
- [Claude Balancer](https://github.com/dayinji/orca-claude-balancer) ★2 `dayinji.claude-balancer` - Balance quota across several Claude accounts in Orca: usage in the status bar, the freest account picked automatically. 多个 Claude 账号，额度自动均衡。
- [Cloudflare Relay](https://github.com/truongthanhquan/orca-cloudflare-relay-plugin) ★2 `truongthanhquan.cloudflare-relay` - 通过你的免费Cloudflare账号，从任何地方把Orca Mobile连接到这台桌面。安装后，点击状态栏里的“设置中继”（云图标）（或运行“设置/打开面板”）并按三步操作。手机…
- [Grazr](https://github.com/senadaruc/orca-grazr) ★2 `senadaruc.grazr` - 当使用额度窗口快用完时，在你的各台主机之间自动轮换系统默认的Claude Code账号（grazr引擎），并带系统弹出提示。
- [Painel de Trabalho](https://github.com/diegohonorio/orca-painel) ★2 `diegohonorio.painel-trabalho` - 按日、周、月查看你做了什么（Claude Code和Codex的时长、令牌、估算成本、提交、番茄钟、待办），每个文件夹里打开的聊天，另有轻量的系统视图：CPU、GPU、内存、占用…
- [Quota Panel](https://github.com/sleet1k/orca-quota-panel) ★2 `sleet1k.quota-panel` - 在Orca侧边栏和状态栏跟踪OpenRouter免费层的RPD和实时RPM节奏，以及付费美元余额、可用时长和30分钟到30天的模型分析。可独立使用（英文/俄文/中文）。
- [TPS Plugin](https://github.com/jecyxyf/orca-tps-plugin) ★2 `jecyxyf.tps-plugin` - Track tokens and speed in an adaptive sidebar. Usage is stored in local SQLite. SSH sync (passwordless keys only) and the itps8.com leaderboard are optional.
- [Turn Metrics · 对话速率与用量](https://github.com/lciop123/orca-turn-metrics) ★2 `lciop123.turn-metrics` - Live status bar & companion panel for per-session tokens, cache hit rate, reasoning share, turns, TTFT & tok/s, with Minimal/Standard/Full/Custom status bar…
- [Vapi Orca](https://github.com/atherrehan/orca-vapi) ★2 `atherrehan.vapi` - 非官方的只读Vapi控制台：在代码旁边浏览助手、通话、转录、工具调用和费用。与Vapi无关联。
- [Worktree Load](https://github.com/gaspardmoindrot/orca-worktree-load) ★2 `gaspardmoindrot.worktree-load` - 每个worktree占用你Mac多少资源：它的代理、MCP服务器、开发服务器和Docker容器的内存和CPU，显示在Orca右侧边栏，每个worktree带一个停止按钮。本地运行…
- [Account Failover](https://github.com/mel0day/account-failover) ★1 `mel0day.account-failover` - 在Antigravity、Claude、Codex、OpenCode和Devin上，遇到5小时和每周额度限制时自动切换订阅账号，无需轮询。
- [Agent Monitor Mimamori](https://github.com/0xskars/agent-monitor-mimamori) ★1 `0xskars.agent-monitor-mimamori` - Agent monitor for Orca: status, RAM, CPU, tokens and subagents of every session, with charts, alerts and a quick close for stale ones.
- [Agent Pipeline](https://github.com/alexander-64/orca-pipeline) ★1 `alexander-64.agent-pipeline` - 用YAML或可视化地图规划编码任务，在多个代理间运行，并把改动交给第二个代理评审。如果某个代理用完额度，可由备用代理接手。
- [AGY Usage](https://github.com/heycqing/orca-agy-usage) ★1 `heycqing.agy-usage-local` - 在Orca状态栏显示的本地轻量Antigravity CLI（agy）额度监控。
- [AGY 用量统计](https://github.com/520kurumi/orca-agy-usage-monitor) ★1 `520kurumi.agy-usage-monitor` - 直接以只读方式扫描 Orca 独立隔离槽位（agy-sessions）、默认 Antigravity CLI 与 Antigravity 桌面端的本地 SQLite 会话数据库，实时统计请求明细、模型分布、输入输出 Token、缓存命中率、估算费用、首字耗时、总耗时与输出速度，并在状态栏实时展示。
- [Agy-dart Monitor for Orca](https://github.com/ghxxaqtv/agy-dart-monitor) ★1 `ghxxaqtv.agy-dart-monitor` - 非官方的Orca侧边栏和状态栏监控，面向Antigravity agy-dart（作者zou172866）：实时上下文窗口、KV缓存、估算令牌成本、会话性能（TTFT和tok/s…
- [Antigravity Auto-Switcher](https://github.com/syharipf/orca-agy-rotator) ★1 `syharipf.antigravity-rotator` - 为Orca ADE上的Antigravity提供账号轮换和自动恢复。遇到速率限制（429 / RESOURCE_EXHAUSTED）时切换到用量最低的账号。
- [Antigravity Usage](https://github.com/devdog-lab/antigravity_usage_plugin) ★1 `devdog-lab.antigravity-usage` - 非官方macOS插件，在Orca里显示Antigravity CLI的额度用量。
- [Bot Spend Tracker](https://github.com/guilhermehs2/bot-metrics) ★1 `guilhermehs2.bot-spend-tracker` - 按周或按月查看你的Orca机器人的成本、耗时和成果，钱花在哪里，以及节省思路，支持任意币种。Claude Code为精确成本，其他代理为基于令牌的估算。
- [Claude Limits](https://github.com/kslive/orca-claude-limits) ★1 `kslive.claude-limits` - Track five-hour and weekly Claude usage windows in Orca. See the next reset and get notified when a profile is available again.
- [Claude Trajectory](https://github.com/chrisluo5311/orca-claude-trajectory) ★1 `chrisluo5311.claude-trajectory` - 逐个请求查看一次Claude Code会话做了什么：提示词、模型请求、工具调用和子代理，附带令牌数和耗时，适配Orca的浅色和深色主题。在本地读取记录，只读。
- [Cswap](https://github.com/cedarloom/orca-cswap) ★1 `cedarloom.cswap` - Shows the active Claude account and its 5-hour, weekly and per-model usage from claude-swap (cswap).
- [DeepSeek Credit](https://github.com/hanyscz/orca-deepseek-credit) ★1 `hanyscz.deepseek-credit` - 在Orca状态栏显示你剩余的DeepSeek额度。支持捷克语和英语。只会向api.deepseek.com发送余额请求。
- [Doctor for Orca](https://github.com/n9896027/orca-doctor) ★1 `n9896027.doctor` - Companion SRE bay for Orca v1.4.308+ multi-bot fleets: zero-token diagnostics, lost group-reply recovery, Home Chat text-vs-zstd sizing, dual-skin HUD, and…
- [Magpie](https://github.com/seigann/orca-magpie-usage) ★1 `seigann.magpie-usage` - See the latest request's model, output speed, cache hit rate, and latency in Orca's status bar. Open the sidebar to switch servers for model usage, quotas,…
- [Magpie Router (Unofficial)](https://github.com/dong4j/orca-magpie) ★1 `dong4j.magpie-router` - Unofficial, independently maintained Magpie gateway routing, request history and usage viewer for Orca. Not affiliated with Magpie or Orca.
- [Mail Desk](https://github.com/nik45114/mail-desk) ★1 `nik45114.gmail-desk` - 面向Gmail、Outlook和IMAP/SMTP的多账号邮件面板，附带配套MCP服务器。预览版：Google测试访问或你自己的OAuth客户端；Outlook需要你自己的Mic…
- [OpenCodex Usage](https://github.com/onaries/orca-opencodex-usage) ★1 `onaries.opencodex-usage` - Remaining quota for Codex, Claude, and two Antigravity Gemini accounts via OpenCodex over SSH.
- [OpenRouter Usage](https://github.com/lilykos/orca-openrouter-usage) ★1 `lilykos.openrouter-usage` - 在Orca侧边栏跟踪OpenRouter额度和可用时长：按日、模型和令牌构成的花费与令牌数，26周活动热力图，每个API密钥的花费和限额，带可关闭警告的预算，CSV导出，以及状态…
- [Power Sessions](https://github.com/rr235/orca-power-sessions) ★1 `rr235.power-sessions` - 查看每个Claude和Codex代理在做什么、用了多少，压缩过长的终端会话，并运行你的开发脚本。
- [Quiet Usage](https://github.com/jiang-xiaoxing/orca-quiet-usage) ★1 `jiang-xiaoxing.quiet-usage` - 极简、原生于Orca的用量、分段多账号额度和参考成本侧边栏。自动检测已绑定的Orca账号和Pi，带70天热力图和列对齐的额度块。支持英文和中文。
- [Steno spec](https://github.com/rizanw/steno-spec) ★1 `rizanw.steno` - 代理面板里的速记规格：与代理无关、节省令牌的规格驱动开发。
- [Token Pulse](https://github.com/wilsonliu123/orca-token-used) ★1 `wilsonliu123.token-pulse` - 在Claude Code、Codex、Gemini和Antigravity上实时显示令牌用量、生成TPS、实时模型成本，以及5小时/每周额度仪表。读取本地代理记录和Orca元数据…
- [Token Usage](https://github.com/pippirium/orca-token-usage) ★1 `pippirium.token-usage` - Local-first token usage dashboard powered by Tokscale CLI reports.
- [Account Keys](https://github.com/brezzashen/brezzaorca) `brezzashen.account-keys` - 十二个账号槽位：通过Alt+F1到Alt+F12、命令面板或侧边栏面板，在当前工作区新开一个终端标签页，运行该槽位自己的命令，例如使用独立账号配置的代理CLI。
- [Account relay for Claude](https://github.com/vprichar/claude-account-relay) `vprichar.claude-account-relay` - When Claude Code shows its usage-limit message, switches new chats to your other managed Claude account in Orca and shows a notice. Dry run by default; never…
- [Account Token Tracker](https://github.com/tksuns12/account-token-tracker) `tksuns12.account-token-tracker` - 跟踪每个账号的额度百分比与真实API美元价值（每月美元），可视化模型成本构成，并逐周发现悄悄缩水的额度。
- [Agent Ledger](https://github.com/facundopri/agent-ledger) `facundopri.agent-ledger` - Measures local coding-agent token, cost, and plan-window usage.
- [Agent River](https://github.com/vyacheslav-voloshyn/orca-agent-river) `vyacheslav-voloshyn.agent-river` - Every live Orca orchestration run as a tree of coordinator, workers and subagents, with status, current step and tokens.
- [Agent Token Monitor](https://github.com/shenkegs/orca-agent-token-monitor) `shenkegs.agent-token-monitor` - 当前Orca代理会话（opencode、pi、omp或Orca跟踪的任何代理）的实时每秒令牌数，带每步速率、令牌明细和可配置的标价成本计算。
- [Agent Trace](https://github.com/jalarrea2/orca-agent-trace) `jalarrea2.agent-trace` - 代理的实时动画运行视图：每个活动工作区显示为代理和子代理的树，带状态、模型、令牌、估算成本和耗时，另有代理之间消息的时序图、追踪时间线和事件日志。Orca运行的任何代理都会显示其…
- [AI Billing](https://github.com/stuccw/orca-ai-billing) `stuccw.ai-billing` - Unified multi-provider AI balance and billing monitor for Volcengine (Seedream/Seedance/Ark), Tripo, GLM, DeepSeek, OpenRouter, and Jimeng credits.
- [AI Token Monitor](https://github.com/zosea231/ai-token-monitor) `zosea231.ai-token-monitor` - Zero-risk local read-only AI token telemetry, real-time RPM intensity, tiered API pricing & relay multiplier billing with automatic API-vs-account detection,…
- [AI 用量](https://github.com/zhanxiaogao/orca-ai-usage) `zhanxiaogao.ai-usage` - 统计本机 Claude Code、Codex、Antigravity 与 Gemini CLI 的 Token 用量、估算费用与生成速度。
- [Antigravity Quota](https://github.com/kakashisenpai-hi/orca-antigravity-quota) `kakashisenpai-hi.macbook-antigravity-meter` - Shows the local Antigravity five-hour and weekly usage on macOS, including while working on a remote host.
- [Antigravity Usage](https://github.com/marciusmcflay/antigravity-usage) `marciusmcflay.antigravity-usage` - 在底部栏和侧边面板显示Antigravity的使用额度，含模型分组和重置时间。
- [Antigravity Usage for Windows](https://github.com/sunm233/antigravity-usage-win) `sunm233.antigravity-usage-win` - Antigravity CLI quotas in the Windows Orca status bar.
- [API 用量分析](https://github.com/taoxiaonj/orca-plugins) `taoxiaonj.api-usage-panel` - 把本机经 magpie 网关发出的每一次大模型调用按 Orca workspace（worktree / folder）聚合：TTFT 与输出速率、单次耗时分布、成功率、限流与上游过载归因，以及每个 worktree 的全时段累计 token（入 / 出 / 缓存）。默认 30 分钟窗口，可选 1–5 小时、24…
- [Bot Timeline](https://github.com/qtssuisz/orca-bot-timeline) `qtssuisz.bot-timeline` - When each bot and its workers were busy or waiting on you, as a horizontal timeline, with model and token use. Covers this computer and paired Orca servers.
- [BotStack](https://github.com/ricardo121380/botstack) `ricardo121380.botstack` - Track token budgets, compare blind reviews and check evidence across Orca Bots.
- [Ccusage-watch](https://github.com/kimnt93/ccusage-watch) `kimnt93.ccusage-watch` - Token use and ccusage's cost estimate per host, by day, week, month and session, with a multi-select legend, host filter and ranges. Runs ccusage only when…
- [Chat Gauge](https://github.com/flylink-code/chat-gauge) `flylink-code.chat-gauge` - Context usage and token throughput for local agent chats in Orca. 本机 Agent 对话的上下文用量与 token 吞吐。
- [Claude accounts](https://github.com/salatmaster/orca-claude-account-manager) `salatmaster.claude-accounts` - Pick which Claude Code account each project or workspace uses, and open a one-off Claude tab on any account. macOS.
- [Claude Auto-switch](https://github.com/ivanmunozruiz/orca-claude-autoswitch) `ivanmunozruiz.claude-autoswitch` - 当当前活动的Claude账号接近5小时或每周限额时，把Orca切换到你在Orca里添加的另一个Claude账号。它从不读取或存储令牌：由Orca完成登录和切换。
- [Claude Usage Miner](https://github.com/mgj96/orca-claude-usage-miner) `mgj96.claude-usage-miner` - Claude 계정별 사용량·전환, 쓴 만큼 캐는 도트 광부, 그리고 작업 중·확인 필요 에이전트 모아보기. / Per-account Claude usage and switching, a pixel miner, and a board of running and finished agents.
- [CLIProxy Usage](https://github.com/shumkov/orca-cliproxy-usage) `shumkov.cliproxy-usage` - 跨本地和SSH连接的CLIProxy主机，查看Codex和Claude账号用量。
- [CLIProxyAPI Usage Bar](https://github.com/reddiedev/orca-cliproxyapi-usage) `reddiedev.cliproxyapi-usage-bar` - Each CLIProxyAPI Claude account's 5-hour and weekly quota in Orca's status bar.
- [Command Code Usage](https://github.com/harsh97/command-code-usage) `harsh97.command-code-usage` - 在Orca里显示Command Code订阅用量：一个状态栏项显示你最紧的限额，面板里并排显示5小时窗口、每周窗口和每月额度余额。读取`commandcode…
- [Droid Usage](https://github.com/111e111/orca-droid-usage) `111e111.droid-usage` - 在Orca状态栏显示Factory Droid的额度用量。点击可刷新5小时、每周和每月的额度窗口。
- [Droid Usage for Orca](https://github.com/houdunwang/orca-droid-usage) `houdunwang.droid-usage` - 在 Orca 状态栏查看 Droid 剩余额度和重置时间。
- [Durumari Context](https://github.com/durumari-cloud/orca-durumari-context) `durumari-cloud.durumari-context` - 在侧边栏浏览和搜索你的Durumari Context：云、空间和文档。在浏览器中用你的Durumari账号登录。
- [FaFa](https://github.com/elonzh/orca-fafa) `elonzh.fafa` - Local-first Markdown publishing toolbox for WeChat Official Account drafts: preview, check, export, and push drafts directly from Orca.
- [Fishbone API Usage](https://github.com/lilykos/fishbone-api-usage) `lilykos.fishbone-api-usage` - Coding-harness spend and provider balances in Orca's sidebar: Claude Code, Codex, OpenCode, OMP, Pi and Antigravity usage, plus OpenRouter and DeepSeek…
- [Gemini Quota](https://github.com/sim0nj/orca-gemini-quota) `sim0nj.gemini-quota` - Live Antigravity Gemini 5-hour and weekly quota in Orca's status bar, powered by agy usage.
- [GenCode Usage](https://github.com/flybywind2/gencode-usage) `flybywind2.gencode-usage` - 在Orca状态栏和侧边栏面板显示GenCode（Genspark）的令牌/成本用量和额度池等级（GREEN/YELLOW/RED/EXHAUSTED），支持本地或SSH。
- [Go Quota](https://github.com/bawakul/orca-go-quota) `bawakul.go-quota` - 在侧边栏面板和状态栏查看你的OpenCode Go套餐用量：滚动、每周和每月额度及重置时间。使用你的API密钥，无需折腾浏览器Cookie。
- [LiteLLM Usage](https://github.com/anhvangiang/orca-litellm-usage) `anhvangiang.litellm-usage` - Budget and usage for your LiteLLM virtual keys, in a sidebar panel and the status bar.
- [Live Usage](https://github.com/apple-ouyang/orca-live-usage) `apple-ouyang.live-usage` - 在Orca状态栏和侧边栏面板中显示本地AI编码代理（Claude Code、Codex、Pi、Grok、DSH、Droid）的实时解码速度（tok/s）、缓存命中率、TTFT和近…
- [LLM Router for Orca](https://github.com/addisflava/orca-llm-router) `addisflava.llm-router` - 在Orca里集中使用你所有的订阅和API额度，让任何提供商、任何编码套餐都能用在任何代理上，无需离开Orca。功能包括：多密钥凭据池与平滑加权轮换、优先级分层、把不同提供商路由到…
- [Magpie Quotas](https://github.com/renhaha6/magpie-orca-quotas) `renhaha6.magpie-quotas` - 在 Orca 底部状态栏与侧边栏中实时显示 Magpie 配置的 AI 订阅配额与重置时间（支持本机与 Tailscale/局域网远程访问）。
- [Monid](https://github.com/aniket-508/monid-orca-plugin) `aniket-508.monid` - Quote cards, a spend guard, Flow boards, Studio model comparison and a balance chip for Monid's pay-per-call tool catalog, for the agents Orca runs.
- [Muse Usage](https://github.com/harsh97/muse-usage) `harsh97.muse-usage` - 在Orca状态栏显示你的Muse订阅用量（窗口和每周）：已用百分比和距重置的时间。它读取本地muse CLI，该CLI必须已安装并登录，且不发出任何网络请求。
- [NaN Credits](https://github.com/javierorp/orca-nan-credits) `javierorp.nan-credits` - 在Orca状态栏显示你的NaN Cloud额度用量，面板里有计费周期、剩余额度和额度包、各模型用量以及你的API密钥。本项目与NaN无关联。
- [NeuralWatt Usage](https://github.com/rzkmak/orca-neuralwatt-usage) `rzkmak.neuralwatt-usage` - 在Orca状态栏显示NeuralWatt的额度、花费和额度余额。
- [Ollama Cloud Usage](https://github.com/wy3388/orca-ollama-usage) `wy3388.ollama-usage` - 在 Orca 底部状态栏与侧边栏实时查看 Ollama Cloud 剩余额度、重置周期与 Token 用量统计。
- [OMP Usage](https://github.com/spgsroot/orca-usage-plugin) `spgsroot.omp-usage` - 本地omp语料库的令牌用量仪表盘：可切换系列的每日堆叠图、按模型的表格、语料库总计，以及显示今日花费的状态栏项。
- [OpenClaw Chat](https://github.com/ghoulghoulgo/orca-openclaw-chat) `ghoulghoulgo.openclaw-chat` - Chat with your local OpenClaw agent from Orca's sidebar. The panel uses its own dedicated session (switchable in the Sessions tab), with a live model/usage…
- [OpenCode TPS](https://github.com/reisen7/orca-tps) `reisen7.opencode-tps` - 在Orca状态栏显示代理的生成速度：刚结束那一轮的每秒令牌数，或OpenCode写作时的实时估算。跟随最近活跃的OpenCode或pi。
- [OpenSpec Pulse](https://github.com/dos2locos/openspec-pulse) `dos2locos.openspec-pulse` - 在Orca侧边栏和看板中跟踪OpenSpec变更、任务、规格和共享存储。查看代理命令和本地Claude/Codex用量，支持英语、西班牙语或简体中文。
- [Orchina](https://github.com/davide97g/orchina) `davide97g.orchina` - 可爱风的虎鲸表盘，显示你的Claude、Codex和Cursor用量窗口、轨道上的代理会话和子代理，以及按API价格折算你的订阅值多少钱。
- [Paced Usage](https://github.com/moiz-imran/paced-usage) `moiz-imran.paced-usage` - Track remaining 5-hour and weekly quota for Codex, Claude, and Antigravity in one sidebar panel, with even-pace ticks and pooled capacity across Claude…
- [Pi Token 用量](https://github.com/bourras6ue/orca-pi-token-usage) `bourras6ue.pi-token-usage` - 跟随当前 Orca 工作区（支持本机与已配对远端服务器）展示 Pi 会话总用量、活跃模型汇总、每轮与逐请求明细及折叠原文。
- [Pixel Office](https://github.com/lielinah/orca-pixel-office) `lielinah.pixel-office` - 像素风办公室，每个Orca代理是一个角色，每个项目有一个房间，并带账号徽章和用量限额看板。
- [Pod Watch](https://github.com/kimnt93/pod-watch) `kimnt93.pod-watch` - A live picture of your bots, sessions and workers: what depends on what, what happened, and Claude token use. It runs with your user account's access, reads…
- [PR Rail](https://github.com/sgerner/orca-pr-rail) `sgerner.pr-rail` - Open pull requests and issues for your GitHub account, grouped by repository.
- [Project Budget](https://github.com/minjae9010/weekly-project-budget) `minjae9010.weekly-project-budget` - Set weekly per-project quota budgets and automatic enforcement limits for Codex, Claude Code, and Antigravity. Track each local project's estimated share…
- [Provider Quota](https://github.com/syharipf/provider-quota) `syharipf.provider-quota` - Quota windows, reset times and session activity for every connected provider account, with opt-in auto-switch to a spare account at a usage threshold.
- [Provider Usage](https://github.com/syharipf/provider-usage) `syharipf.provider-usage` - Every provider you run — Codex, Claude, OpenCode, Devin, Antigravity — with what its sessions spent: 7/30/90-day token totals by harness, model and project,…
- [Quota Dashboard](https://github.com/gaket/orca-quota-dashboard) `gaket.quota-dashboard` - 读取本地额度，导入快照，或刷新明确配置的私有SSH额度源。worker以你的系统权限运行。
- [Quota Forecast](https://github.com/isquyet/orca-quota-forecast) `isquyet.quota-forecast` - Codex, Claude, and Antigravity quota monitoring, capacity recovery forecast, and Direct CPA management for Orca.
- [RSI Experiments Board](https://github.com/aprilvkuo/rsi-experiments-board) `aprilvkuo.rsi-experiments-board` - Read-only cross-account RSI experiments sidebar board over SSH loopback API snapshots (<200 KiB), featuring a 2-layer Linear-style collapsible header, 3-cell…
- [Session Cockpit](https://github.com/sorasukiawa/orca-session-cockpit) `sorasukiawa.session-cockpit` - Focused Orca sidebar & status-bar cockpit for Claude Code, Codex, and Antigravity: live context window bar, real-time tok/s, session/today/7d token usage,…
- [Session Insights](https://github.com/arifirdaus3/session-insights) `arifirdaus3.session-insights` - See what Codex and OpenCode are doing and understand token and context usage without leaving your Orca workspace.
- [Session Tokens](https://github.com/stuccw/orca-session-tokens) `stuccw.session-tokens` - Monitor live TPS, token usage, context fill, and today's workspace totals across local coding agent sessions.
- [Straude for Orca](https://github.com/alexesprit/orca-straude) `alexesprit.straude` - 在Orca里查看Straude的每日花费、令牌用量、个人资料和排名。
- [Subagent Canvas](https://github.com/erywim/orca-subagent-canvas) `erywim.subagent-canvas` - A live canvas of the subagents in the agent chats on screen: one root per visible chat tab, split panes included. See who is working, models, tokens and the…
- [TeamClaude](https://github.com/commarla/orca-teamclaude) `commarla.teamclaude` - Monitors TeamClaude / TeamRouter proxy pool status, active accounts, and 5-hour, weekly, and per-model usage.
- [Theme Studio](https://github.com/tmauc/theme-studio) `tmauc.theme-studio` - Customize installed Orca themes (UI tokens, terminal palette, wallpaper opacity/size/position) without losing animated wallpapers: edits go to a generated…
- [Tiny Crew](https://github.com/gouz/tiny-crew) `gouz.tiny-crew` - A tiny 3D diorama of your project: each agent is a Kenney Mini character at work, with what it is doing and its token use.
- [Token Lens](https://github.com/woshiniudun6084-jpg/token-lens) `woshiniudun6084-jpg.token-lens` - Local-first daily AI token analytics across projects, workspaces, agents, and scheduled automations vs. interactive chats (每日项目/工作区/定时与主动对话 Token 消耗透视).
- [Token Monitor](https://github.com/ccyet/orca-token-monitor) `ccyet.token-monitor` - Live output tok/s, token and cache breakdown, and per-agent usage for the agents in your workspace. Reads local transcripts only; no network.…
- [TokenLens for Orca](https://github.com/themountaintree/tokenlens-for-orca) `themountaintree.agy-codex-powertools` - Monitor Codex and Antigravity sessions in Orca with estimated context composition, KV cache diagnostics, request timing, quotas and usage trends.
- [Tube](https://github.com/net-runners-com/tube) `net-runners-com.tube` - 在Orca侧边栏使用YouTube：浏览、搜索和观看视频、Shorts和直播，带Lofi音乐播放器模式、字幕、播放列表和你的账号。需要yt-dlp。
- [Usage Companion](https://github.com/renanluiz/usage-companion) `renanluiz.limits-tracker` - 你的Claude 5小时和每周限额、一周内的使用节奏、技能使用情况和每日令牌数。
- [Usage Governor](https://github.com/mculp/orca-usage-governor) `mculp.usage-governor` - Route agent launches by task, subscription quota and available slots. Preview policy changes and review measured usage.
- [Usage Meter](https://github.com/wangdf-x/orca-usage-meter) `wangdf-x.usage-meter` - Track tokens, context usage and estimated API costs for Claude Code, Codex, OpenCode and Antigravity CLI. Inspect a session or compare usage by day, project,…
- [Usage Status Bar (Codex · Claude · AGY)](https://github.com/jajaspider/orca-usage-statusbar) `jajaspider.usage-statusbar` - 在Orca底部状态栏、卡片仪表盘面板和移动网页视图中显示Codex、Claude和Antigravity（agy）的剩余用量限额。
- [Utilix](https://github.com/thanhh2615/orca-utilix) `thanhh2615.utilix` - Workspace command center, live terminal and task inspector, Side Questions, and interactive Usage analytics for Orca.
- [War-room](https://github.com/zaneway/war-room) `zaneway.war-room` - Dynamic multi-bot war room: visual orchestration graph, human-in-the-loop controls, token-saving file-handoff playbooks, and multi-dimensional token usage…
- [Worker Model Console](https://github.com/lwwtl/orca-worker-model-console) `lwwtl.worker-model` - Quota-aware visual console for Orca Bot sub-worker models, with custom model groups, a zero-dependency built-in MCP server, managed Skill/SOUL routing, and…
- [Workflow-Fortschritt](https://github.com/patrickschababerle/orca-plugins) `patrickschababerle.workflow-progress` - 按任务而非代理调用来显示运行中的Claude Code工作流进度：阶段、运行时间、剩余时间、模型、令牌、旁观单个代理，以及跳转到会话。
- [ZAI Usage](https://github.com/pinion05/coffinfish) `pinion05.zai-usage` - 在侧边栏和状态栏显示GLM Coding Plan的用量以及距各项限额重置的时间。
- [模型速度 tok/s](https://github.com/li363920783/orca-tok-speed) `li363920783.tok-speed` - 在 Orca 右栏和状态栏实时显示每个大模型请求的生成速度（tok/s），并显示网关统计的用量（今日/7 天/30 天的花费、调用数、token、Top 模型、配额）。数据来自 magpie 网关（可填多个地址，多机器汇总）：进行中请求按运行中的 token 估计计算实时速率，完成的请求用精确输出 token ÷…

**[⬆ 回到目录](#目录)**

## Git、PR 与代码评审

- [Regia](https://github.com/cryptosecco/orca-regia-plugin) ★42 `cryptosecco.regia` - 你的Orca机器人的控制室：哪些在等你、队列、谁在做什么，以及工作如何从机器人流向PR。可选的状态文件可加入上下文窗口使用情况。只读，除非你选择一个机器人来接收你点击的回答。已配…
- [DB Studio](https://github.com/oscarbotteri/orca-db-studio) ★14 `oscarbotteri.db-studio` - 在Orca里浏览和查询PostgreSQL、MySQL/MariaDB和SQLite。读取每个worktree的.env来提供其数据库。
- [Enhance Prompt](https://github.com/cattfan/orca-enhance-prompt) ★13 `cattfan.enhance-prompt` - 把粗略的想法变成感知项目的提示词，交给你的编码代理：5个上下文层级（规则、技术栈、git、相关代码），多模型带回退，历史记录，并可直接发送到代理终端。
- [Git Control](https://github.com/satangbudsai/orca-git-extension) ★10 `satangbudsai.git-control` - Orca里带AI的Git客户端：提交图、提交、带并排冲突解决器的合并、交互式rebase、stash和worktree；GitHub、GitLab和Bitbucket…
- [Bot World](https://github.com/ddochi-nyang/bot-world-plugin) ★7 `ddochi-nyang.bot-world` - 为Orca机器人和实时子工作者打造的虚拟办公室与Pocket Pet可视化（默认只读，可选开启快速发送）
- [Rich Presence for Discord](https://github.com/jondmarien/orca-discord-presence) ★7 `jondmarien.discord-presence` - 在你的Discord个人资料上显示你的Orca工作区、分支和代理状态。每个字段都需主动开启。与Discord无关联。
- [Beads](https://github.com/awallsr/orca-beads) ★6 `awallsr.beads` - 在Orca侧边栏中进行Beads任务跟踪：浏览、创建、认领、关闭任务，并在各自的worktree里启动任务。
- [Git Log](https://github.com/emamalet/orca-git-log-panel) ★6 `emamalet.git-log` - Git日志：提交图、分支、筛选、详情和文件diff，右键菜单支持多选squash、fixup、drop、reword、交互式rebase、cherry-pick、revert和r…
- [Pit Wall](https://github.com/juanpe/orca-pit-wall) ★6 `juanpe.pit-wall` - 只读面板：谁在等你、谁在工作、每个worktree的状态，以及需要你处理的PR。每种代理状态都有各自的图标，只有需要你的才会动。
- [MattWorkflow](https://github.com/cnzgray/orca-mattpocock-workflow) ★5 `cnzgray.mattpocock-workflow` - Matt Pocock工作流面板：工单分诊、待办概览、环境检查、一键复制提示词，以及创建Orca worktree。
- [Notes](https://github.com/eliasjnior/orca-worktree-notes) ★5 `eliasjnior.worktree-notes` - 在右侧边栏为每个worktree提供Notion风格的Markdown笔记。
- [Task Launcher](https://github.com/rr235/orca-task-launcher) ★5 `rr235.task-launcher` - 用自定义提示词运行你项目里的GitHub议题。直接从显示你的看板字段、筛选和运行中代理的侧边面板，用默认代理在独立分支和worktree里启动任何未关闭的议题。
- [Agent Flow](https://github.com/sokpisethnhoeun/agent-flow) ★4 `sokpisethnhoeun.agent-flow` - Live n8n-style canvas of your agents, subagents, orchestration tasks, handoffs and worktrees, with controls.
- [Multi-Repo Git Overview](https://github.com/gino8080/orca-git-overview) ★4 `gino8080.git-overview` - 适用于由互相独立的git仓库组成的文件夹，各有自己的.git，没有共同的父仓库。查看哪些有待处理的改动、落后于远程或停在不同分支，并一键全部fetch。Orca原生的源代码管理覆…
- [Terminal Lens](https://github.com/faisalmuhammad/orca-terminal-lens) ★4 `faisalmuhammad.running-terminals` - Find processes running in your Orca terminals and jump directly to the terminal running them. Search across projects and worktrees.
- [Agent Board](https://github.com/robithyusuf/orca-agent-board) ★3 `robithyusuf.agent-board` - Every agent session on this Mac and your paired Orca servers on one kanban board: live status, the device on every card, CPU and RAM per device, and git…
- [Artifacts](https://github.com/santii90/orca-plugin-artifact-viewer) ★3 `santii90.artifact-viewer` - 在右侧边栏列出Claude在本仓库worktree里生成的claude.ai Artifacts和Orca聊天可视化内容，一键在Orca浏览器中打开。
- [Azure DevOps](https://github.com/kloppers-labs/orca-azure-devops) ★3 `kloppers-labs.azure-devops` - 非官方。在Orca里使用Azure DevOps：可直接操作的看板、一键代理，以及工作项、PR、流水线和wiki。
- [Diff Breakdown](https://github.com/adamthewilliam/orca-diff-breakdown) ★3 `adamthewilliam.diff-breakdown` - 按类型查看分支的改动：运行时、测试、契约、数据库迁移、CI/CD、配置、依赖和文档，并显示每类占改动行数的比例。读取本机上的仓库，暂不支持远程工作区。
- [Finline](https://github.com/dennib/finline) ★3 `dennib.finline` - 当前worktree的Git图：分支、标签和远程以彩色泳道显示，提供提交详情，右键即可执行git操作。
- [Git Toolbox](https://github.com/serhii-f8/orca-gittoolbox) ★3 `serhii-f8.git-toolbox` - Orca的完整Git面板：带分支标签的提交图、显示进出数量的分支树、提交详情和diff、暂存和提交、并排合并冲突解决、项目和worktree切换器、状态栏分支指示，以及后台fet…
- [Mobile Launchpad](https://github.com/juanpe/orca-mobile-launchpad) ★3 `juanpe.mobile-launchpad` - 从Orca状态栏在模拟器、仿真器或手机（有线或Wi-Fi）上构建并运行当前worktree的iOS或Android应用。
- [OpenSpec Board](https://github.com/ibazylchuk/orca-plugin-openspec-board) ★3 `ibazylchuk.openspec-board` - 面向OpenSpec规格驱动开发的看板：每项变更按阶段显示，带任务进度、下一步、工单和GitHub PR。“应用”和“完成”会把/opsx:apply、完成检查或你自己的命令发送…
- [Scripts](https://github.com/eliasjnior/orca-script-runner) ★3 `eliasjnior.script-runner` - 在右侧边栏运行你的worktree里的orca.yaml脚本。
- [Assets Library](https://github.com/faisalmuhammad/orca-assets-library) ★2 `faisalmuhammad.assets-library` - 自动发现代理在当前Orca worktree及其关联聊天文件夹中生成的图片、视频、SVG、Markdown和HTML。
- [GitHub Issues](https://github.com/niraj-khatiwada/orca-plugin-git) ★2 `niraj-khatiwada.github-issues` - 使用你的GitHub CLI登录，在Orca右侧边栏查看当前工作区的GitHub议题。
- [Line Blame](https://github.com/yeonjin1357/orca-line-blame) ★2 `yeonjin1357.line-blame` - GitLens风格的逐行Git blame：点击某一行查看是谁、何时、为何修改的，再回溯此前修改过它的各个提交。
- [Multica](https://github.com/everlightlabs/orca-plugin-multica) ★2 `everlightlabs.multica` - 浏览、筛选和更新Multica工作项，并直接从工单启动Orca worktree和代理。
- [OpenSpec](https://github.com/cmdaltctr/orca-plugin-openspec) ★2 `cmdaltctr.openspec` - 在Orca里的一块看板上查看你的OpenSpec变更。每项变更显示其阶段、规划文件和任务进度，覆盖当前worktree及其同级worktree。点击“应用”可把变更发送给正在运行…
- [PR Tour](https://github.com/adamthewilliam/orca-pr-tour) ★2 `adamthewilliam.pr-tour` - 先理解PR，再按最能说明问题的顺序浏览它的diff。对每个等你处理的PR，你的代理会写一份导览：改了什么、为什么改、影响、风险和发现，逐站浏览，以及一份可发布到GitHub的评审。
- [SVN](https://github.com/jameslatajan/orca-svn) ★2 `jameslatajan.svn` - 在Orca里使用Subversion：查看工作副本的改动，然后在侧边栏面板里执行更新、提交、还原、添加、解决冲突和diff。
- [Touch Bar for Orca](https://github.com/ricardogranar/orca-touch-bar) ★2 `ricardogranar.touch-bar` - MacBook Pro触控栏上的Orca：一键新建worktree、代理或终端，搜索和听写，并有一条跟随屏幕上标签页的栏，告诉你哪些代理需要你。
- [Agent Relay](https://github.com/carlosmanueldiaz/agent-relay) ★1 `carlosmanueldiaz.agent-relay` - 用Git和简短的.relay.md约定实现的干净顺序交接循环：带边界情况的规划、在干净会话中实现、带范围漂移检测和结构化反例的只读评审、完成后可选的自动评审、有上限的一键修复，以…
- [Agent Report Umlando](https://github.com/0xskars/agent-report-umlando) ★1 `0xskars.umlando` - Agent report and work log for your coding agents: what each session changed, in which project, branch and hour, with a calendar, timeline, filters and…
- [Bot Context Sync](https://github.com/acture/bot-context-sync) ★1 `acture.bot-context-sync` - 在你的多台电脑之间同步机器人上下文的共享Git仓库，挂载每个机器人的角色文件夹，在每个机器人文件夹上标明其运行的设备，并提供一个读写该上下文的小型MCP服务器。
- [Claude Processes](https://github.com/naitsric/orca-claude-procesos) ★1 `naitsric.claude-procesos` - 监控Claude Code会话、它们启动的进程和被遗弃的孤儿进程，以及遗留未关闭的Git worktree，并给出哪些该关闭的判断。支持英语和西班牙语。
- [Commit Review Tree](https://github.com/dwenking/commit-file-tree) ★1 `dwenking.commit-file-tree` - 像评审PR一样评审AI生成的提交：未推送的工作以文件树呈现（按提交、合并或按依赖），支持行评论、已评审勾选、风险标记，并可一键导出给代理的反馈。
- [Copilot CLI Chat (Community)](https://github.com/simplycreatecode/github-copilot-for-orca-ade) ★1 `simplycreatecode.copilot-chat-agent` - 官方GitHub Copilot CLI的聊天面板，需要你另行安装并登录（需要Copilot订阅）。独立项目，与GitHub或Microsoft无关联，也未获其认可；GitHub…
- [Forrrk](https://github.com/lazyjerry/orca-forrrk) ★1 `lazyjerry.forrrk` - 在 Orca 右側邊欄檢視 workspace 所在儲存庫的唯讀 git 資訊與忽略變更設定，並一鍵用 Fork 開啟。
- [Git Controls](https://github.com/jodac/orca-git-controls) ★1 `jodac.git-controls` - Orca的IDE风格Git控制：分支面板和Git菜单，可在当前聚焦的工作区里切换、创建、合并、rebase、比较和删除分支，带Smart Checkout和感知worktree的…
- [Git Graph](https://github.com/ky1ezer0/orca-git-graph) ★1 `ky1ezer0.git-graph` - 可搜索、自动刷新的Git图，带需确认的Git操作，并为本地Orca工作区提供一键远程fetch。
- [Git Graph](https://github.com/tuna-etech/gitgraph-orca) ★1 `tuna-etech.git-graph` - 当前聚焦工作区Git仓库的提交图：历史、diff、比较和日常Git操作。
- [Git Graph Diff](https://github.com/victorhmh18713/orca-git-graph-diff) ★1 `victorhmh18713.git-graph-diff` - 面向Orca（本地和SSH）的多仓库Git图与Diff查看器：可视化分支提交图，自动跟随活动工作区，查看工作树diff，并比较提交或分支。
- [Git Trace](https://github.com/git-trace/git-trace) ★1 `git-trace.git-trace` - Git inside an Orca sidebar panel: a commit graph that stays fast on long histories, a branch tree, staging and committing, stashes, a project and worktree…
- [GitHub Workbench](https://github.com/jamesjfoong/orca-plugin-github-workbench) ★1 `jamesjfoong.github-workbench` - 在Orca侧边栏面板浏览GitHub议题关系、PR、Actions检查和发布状态。
- [HayBrains Git](https://github.com/omerfarukgzr/orca-git-plugin) ★1 `omerfarukgzr.git-panel` - IntelliJ IDEA风格的Git：提交、日志图、diff和blame。
- [Kerjan](https://github.com/oddieradhie/orca-kerjan) ★1 `oddieradhie.kerjan` - 为Orca提供的Kerjan议题跟踪侧边栏面板、状态栏计数、工单更新和worktree创建。
- [Kickoff](https://github.com/samfaina/orca-kickoff) ★1 `samfaina.kickoff` - 别再把工单粘贴给你的代理了。选一个GitHub、Jira或Linear任务，Kickoff会在新的worktree里启动它，提示词由你的模板填充。
- [Pawprint Board](https://github.com/yuipan0611/pawprint-board) ★1 `yuipan0611.pawprint-board` - See what blocks your next change. Map Git worktrees, sticky notes, and dependencies on a local canvas, and explore branches and changed files in a cat-paw Git…
- [Pawprint GitGraph](https://github.com/yuipan0611/pawprint-git-graph) ★1 `yuipan0611.pawprint-git-graph` - Follow Git branches as cat paws in the Orca sidebar. Pick a commit to read its message and see which files changed.
- [Pull Requests for GitHub](https://github.com/ablause/orca-github-pull-requests) ★1 `ablause.github-pull-requests` - 在Orca侧边栏显示当前聚焦工作区的PR：阻碍合并的原因、带图片的讨论、检查、文件和提交。你的代理和机器人提到或询问的PR会在列表中标出，“交给代理修复”可把失败的检查或评审交给…
- [Session & Issue Dashboard](https://github.com/jkaae93/orca-session-hub) ★1 `jkaae93.session-issue-dashboard` - Standalone Orca sidebar dashboard tracking workspaces and multi-agent sessions alongside linked Jira tickets, GitHub issues/PRs, Confluence pages, and…
- [Session Backup](https://github.com/vietnguyen1103/orca-session-backup) ★1 `vietnguyen1103.session-backup` - Back up Codex and Claude transcripts to a private GitHub repository.
- [Session Check](https://github.com/brodesigns/orca-session-check) ★1 `brodesigns.session-check` - 一眼看出你的Orca worktree里哪些还有未提交的文件、未推送的提交、stash或正在运行的代理，以及哪些会话可以放心关闭。提供状态栏计数，代理留下未完成工作时发出通知，并…
- [SideNote for Orca](https://github.com/divlook/orca-sidenote) ★1 `divlook.sidenote` - 一个侧边栏面板，自动为每个项目和worktree保存Markdown笔记。
- [Stacked PRs](https://github.com/j-hernandezinzunza/orca-stacked-prs) ★1 `j-hernandezinzunza.stacked-prs` - Stacked branches in Orca's sidebar: each branch on its parent, with its PR and CI from GitHub or Bitbucket. Restack, update from develop, push with a lease,…
- [Task Bridge (Linear, Jira & Notion)](https://github.com/carlosmanueldiaz/task-bridge) ★1 `carlosmanueldiaz.task-bridge` - 面向Linear、Jira和Notion的统一议题到worktree分发器。填充子任务和验收标准，通过ticketPrefixes自动路由多仓库工作区，读取CLAUDE.md/A…
- [Ticket Board](https://github.com/dixitram/orca-ticket-board) ★1 `dixitram.ticket-board` - A kanban ticket board in Orca. Move a ticket to In Progress and its agent starts in a fresh worktree; the agent reports back on the ticket (comments,…
- [Tidekeeper](https://github.com/ronal2do/tidekeeper) ★1 `ronal2do.tidekeeper` - A Beekeeper-style database client: Postgres, MySQL, MariaDB, SQL Server, CockroachDB and SQLite, with SSH tunnels, found from each worktree's .env.
- [Unity Tools](https://github.com/vidosen/orca-unity-tools) ★1 `vidosen.unity-tools` - Orca的Unity集成：与主检出共享Library的worktree设置钩子，以及Windows的Dev Drive指南。
- [Agent Board](https://github.com/henriquefps/orca-agent-board-plugin) `henriquefps.agent-board` - Your coding agents across every machine Orca reaches, in one sidebar list: what needs you first, parents and their children, one project per Git remote.
- [Agent Config Sync](https://github.com/rodrigorodrigo/orca-agent-config-sync) `rodrigorodrigo.agent-config-sync` - Alpha版：通过git仓库备份和恢复AI代理配置。
- [Agent Preflight](https://github.com/chilango74/orca-agent-preflight) `chilango74.agent-preflight` - 在本地Git工作区里终端代理启动之前，运行一条可配置的准备命令。
- [Agent Queue](https://github.com/yeleup/agent-queue-kit) `yeleup.agent-queue` - Очередь агентов в Orca: задачи — issues GitHub, каждую делает один агент. Agent queue in Orca: GitHub issues, each done by one agent.
- [AGY Swarm Bridge](https://github.com/jozoko/orca-plugin-agy) `jozoko.agy-swarm` - Google Antigravity（/swarm）实时仪表盘、共享/分支git worktree桥接、预设、Codex评审启动器，以及面向Orca的MCP服务器。
- [API Spec Viewer](https://github.com/sergei-popov/orca-api-spec-viewer) `sergei-popov.api-spec-viewer` - 在Orca标签页里浏览OpenAPI 3.x、Swagger 2.0、AsyncAPI 2/3、Arazzo和Overlay文件：操作、schema、代码示例、搜索和问题。自动打…
- [Autopilot for Orca](https://github.com/lukkaz/orcaautopilot) `lukkaz.autopilot` - Track agent progress, coordinate GitHub work and automatically clean up eligible merged branches.
- [Backlog Tasks](https://github.com/ngxuancam/orca-backlog) `ngxuancam.backlog-tasks` - 在Orca里使用Nulab Backlog：你的议题、筛选、带关联议题和PR的详情、附件，以及带技能一键交给代理。
- [Bot Kanban Board](https://github.com/guilatrova/bot-kanban-board) `guilatrova.bot-kanban-board` - 在一块看板上查看每个Orca机器人的未完成事项和PR，回答需要你处理的问题，并一键合并。
- [Branch Map](https://github.com/janiceho96/orca-plugin-branch-map) `janiceho96.branch-map` - Live collaborative Mind Map and safe TLA+ state-space explorer for brainstorming with Orca agents.
- [Changes and PR](https://github.com/andypeters/orca-changes-and-pr) `andypeters.changes-and-pr-sidebar` - 在Orca的一个侧边栏标签页里查看本地和远程工作区的Git改动与GitHub PR。
- [ClickUp](https://github.com/gabrielalmir/orca-clickup) `gabrielalmir.clickup` - 在Orca侧边栏中查看ClickUp任务、worktree和代理会话。
- [Codex import cleanup](https://github.com/sloweyyy/orca-codex-import-cleanup) `sloweyyy.codex-import-cleanup` - When Orca removes a worktree, archive the Codex chats that Codex desktop imported from it and remove its Codex project entry. Runs after the removal and never…
- [Control Room](https://github.com/gusainhimanshu/orca-control-room-plugin) `gusainhimanshu.control-room` - 控制室：谁把工作交给谁，哪些在等你（决策关卡确认后作答），按产品查看每个代理，每个产品的PR和CI，你列出的网站的探测结果，以及一个全页的密钥仪表盘。
- [CV Hub](https://github.com/lamtuanvu/cv-hub-orca-plugin) `lamtuanvu.cv-hub` - 在Orca里浏览CV Hub仓库和PR：阅读diff、检查和评审历史，提交评审，并搜索代码。通过浏览器用CV Hub登录。
- [DESIGN.md](https://github.com/sotoru/orca-designmd) `sotoru.designmd` - 用Google的design.md检查器检查工作区的DESIGN.md，预览其中的颜色、字体、间距和组件，查看自上次提交以来的变化，并把token导出为Tailwind或DTCG…
- [Diff Viewer](https://github.com/phs0901/orca-diff-viewer) `phs0901.diff-viewer` - 在Orca标签页里以GitHub风格的“Files changed”方式评审Git分支：文件树、统一或并排diff、提交列表、已查看勾选，以及显示我方、对方和结果的合并冲突视图。
- [English Branch Names](https://github.com/fatjyc/orca-english-branches) `fatjyc.english-branches` - Creates typed English Git branch names from Chinese titles with optional OpenAI and offline translation.
- [Fishbone Progress](https://github.com/lilykos/fishbone-progress) `lilykos.fishbone-progress` - A live progress dashboard for each worktree: tasks, questions for you, what's stuck and finished work. Inspired by Paseo Progress by Steve Castaneda. Website…
- [Folder Sessionizer](https://github.com/balakumardev/orca-folder-sessionizer) `balakumardev.folder-sessionizer` - 在原生悬浮选择器中模糊选取项目文件夹，并在Orca里以终端、Claude或Codex代理，或新worktree的方式打开。
- [Gh Focus](https://github.com/chimeyrock999/orca-github-plugins) `chimeyrock999.gh-focus` - 面向GitHub仓库：在代码旁边显示你所在工作区的议题、PR和Actions运行。无需离开编辑器去任务页面，即可阅读、评论、评审和重新运行。使用gh CLI；与GitHub无关联。
- [GIF Proof](https://github.com/matercomus/gif-proof) `matercomus.agent-gif-proof` - Record captioned GIF walkthroughs of agent work and browse them in the GIF Proofs panel for the focused worktree.
- [Git Atlas](https://github.com/apple-ouyang/orca-git-atlas) `apple-ouyang.git-atlas` - GitLens-style Source Control, Commit Graph, File History, Line Blame, Search & Compare, Stashes, Worktrees, and GitHub Pull Requests for Orca — bilingual (EN…
- [Git Graph](https://github.com/cfqlilei/orca-git-graph-plugin) `cfqlilei.git-graph-panel` - A GitLens-style commit graph panel: multi-repo discovery, branch topology, change list and file diffs opened in Orca's editor, with fetch, pull and branch…
- [Git Graph](https://github.com/thanhtrung5763/orca-git-graph) `thanhtrung5763.git-graph` - 查看Git历史图，并从中执行常用Git操作。基于neo-git-graph。
- [Git Graph for Orca](https://github.com/coderhyh/orca-git-graph) `coderhyh.git-graph` - 以图形方式查看仓库的 Git 提交历史,并查看提交详情与文件差异。(Git Graph for Orca)
- [Git History](https://github.com/moseoh/orca-git-history) `moseoh.git-history` - 在编辑器标签页里查看Git历史：为你的工作区或单个文件显示提交、改动的文件和并排diff。
- [Git History](https://github.com/xiaoan19/git-history) `xiaoan19.workspace-commit-graph` - Browse a read-only Git commit graph for the active Orca workspace, or the most recent Git workspace while using a Bot.
- [Git Insights](https://github.com/thriftykapila/git-insights) `thriftykapila.git-insights` - 查看文件的每一行是谁写的（git blame），带悬停详情和单个提交的信息。
- [Git Issues, PRs & Branches](https://github.com/nhangen/orca-plugins) `nhangen.git-issues` - 在Orca侧边栏显示当前加载仓库的GitHub议题、PR和git分支。
- [Git Logs](https://github.com/tienne/orca-plugins) `tienne.git-logs` - 在可视化Git树和提交图中浏览Git日志。在只读并排diff中比较改动，并在Orca里执行需确认的Git操作。
- [Git Source Control](https://github.com/rekanara/git-source-control-orca-plugin) `rekanara.git-source-control` - 面向包含大量Git仓库的文件夹的VS Code风格源代码管理：在Orca侧边栏显示每个仓库的分支、改动和diff，支持提交、按代码块暂存、同步、分支、stash、标签、历史、bl…
- [Git Sync](https://github.com/v1cferr/orca-git-sync) `v1cferr.git-sync` - VS Code's sync indicator for Orca: the focused workspace's branch, the commits to pull and to push, and uncommitted files, in the status bar.
- [Git Workbench](https://github.com/mustafakylmz/orca-git-workbench) `mustafakylmz.git-workbench` - Run several AI agents in parallel worktrees and see where each one is: which worktree has an agent working, which files another worktree also changed, and ask…
- [Gitee 工作台](https://github.com/jonah-chan/orca-gitee) `jonah-chan.gitee` - 在 Orca 侧栏浏览当前 Gitee 仓库的 Issue 和 Pull Request，支持公开与私有仓库。
- [GitHub Explorer](https://github.com/hds-vdomingos/orca-github-explorer) `hds-vdomingos.github-explorer` - 在Orca侧边栏针对当前聚焦的worktree运行GitHub Actions，评审并合并PR，管理议题。
- [GitHub Trending](https://github.com/cplog/trending-for-orca) `cplog.github-trending` - 发现GitHub热门仓库，收藏项目并复制其Git链接。
- [GitScope](https://github.com/hackoak/gitscope) `hackoak.gitscope` - 在Orca侧边栏提供VS Code风格的源代码管理、GitLens风格的历史和GitHub PR：暂存单行和代码块，浏览提交图，管理stash和worktree，创建或评审PR。
- [Hostslot](https://github.com/ryusenkei-inc/hostslot) `ryusenkei-inc.hostslot` - 调度并行代理在一台机器上共享的资源：重量级命令等待空闲内存和CPU，每个worktree的开发服务器获得各自的端口，你能看到哪些在运行、哪些在等待以及原因。
- [I wanna see the issues! (unofficial)](https://github.com/a-runshine/orca-github-board) `a-runshine.github-board` - 非官方社区插件，与 GitHub 无隶属或背书关系。把 GitHub issue 与 PR 的显式关系画出来。
- [JB Git](https://github.com/mcxinyu/jb-git-orca-plugin) `mcxinyu.jb-git-panel` - IntelliJ IDEA风格的Git：提交、日志图、diff和blame。
- [Jira Branch Link](https://github.com/danielcech/orcajiraplugin) `danielcech.jira-branch-link` - 从当前聚焦工作区的分支名里找出Jira议题编号（如PROJ-123），显示在状态栏，在Jira中打开，并在侧边栏面板里显示该议题。
- [Jira Day Report](https://github.com/guraur/orca-jira-day-report) `guraur.jira-day-report` - 跟踪你在Orca worktree中处理了哪些工单（git提交、聚焦的工作区、代理活动），在周日历里与已登记的工时并排显示，再作为工时记录提交，支持Jira和Tempo。
- [Markdown Diff](https://github.com/blaylock1988/orca-markdown-diff) `blaylock1988.markdown-diff` - Shows a workspace branch's changed Markdown files rendered, with removed text in red and added text in green.
- [Markdown Themes](https://github.com/marcelofrau/orca-markdown-themes) `marcelofrau.markdown-themes` - 只读Markdown预览，提供42套页面主题（Tinta的十套，加上GitHub、Solarized、Nord、Catppuccin等经典）、260套代码块主题，以及使用独立主题…
- [Matriarch](https://github.com/verifiedorganic/orca-matriarch) `verifiedorganic.matriarch` - A supervisor, workers and a read-only review crew across several models drive every PR through CI, review, fixes and merge. Starts in dry run.
- [Merge & Review](https://github.com/computerhof/orca-merge-review) `computerhof.merge-review` - 在合并前评审分支和代理工作区，预测冲突，执行合并，在宽标签页里逐块解决冲突，并把评审或冲突交给代理处理。
- [Neovim](https://github.com/anhvangiang/orca-neovim) `anhvangiang.neovim` - One-hotkey persistent Neovim per Orca program tree, with RPC socket worktree switching, cross-tree sidebar switcher, status bar indicator, and fast switching…
- [No Worktrees](https://github.com/rolottr/orca-no-worktrees) `rolottr.no-worktrees` - 阻止Orca创建Git worktree，让你在每个项目的主检出中工作。文件夹工作区不受影响。
- [Origin Sync](https://github.com/arieladasme/orca-git-sync) `arieladasme.git-sync` - Inspired by GitHub Desktop: a smart sync button in Orca's status bar and sidebar for one-click Fetch, Push, Pull and Publish across local workspaces, inline…
- [Pinboard](https://github.com/namnameeroo/orca-pinboard) `namnameeroo.claude-pinboard` - Orca的Claude便签板窗格：把当前聚焦工作区最新的Claude会话显示为卡片（分支、后台任务、意图树、PR和链接、文档、提示词历史），并为每个工作区提供一份备忘。
- [Pod](https://github.com/mrksoftware/orca-pod) `mrksoftware.pod` - 代理队列：口述或输入一个任务，Pod会把它交给代理（新worktree、文件夹或机器人），并一眼显示哪些在排队、运行、等你或已完成。支持英语、意大利语、西班牙语。
- [PR Author](https://github.com/alienriquebm/orca-pr-author) `alienriquebm.pr-author` - Shows the current worktree's PR author in the status bar and full PR details (branch, diff stats, labels, CI, reviews) in a sidebar panel.
- [PR Radar](https://github.com/ninjars/orca-pr-radar) `ninjars.pr-radar` - 你所有仓库里未合并的PR和别人请你评审的PR，每个仓库一个分区。标出需要你处理的：失败的检查、冲突、等你回复的评论、再次请求的评审，以及对你评审的回复。通过gh命令读取GitHu…
- [PR Review](https://github.com/geromendez135/orca-pr-review) `geromendez135.pr-review` - 在文件树里评审分支的PR改动：把文件和单项改动标记为已查看，查看完整文件，用Cmd+F搜索，并把行评论发送给你的代理。
- [Project PRs](https://github.com/fladioarmandika/orca-gh-plugin) `fladioarmandika.project-prs` - Orca项目里所有GitHub仓库的未合并PR，按跨仓库的任务分组：带diff评审，按顺序（先后端）或在检查通过时合并，在每个仓库里检出同一任务，打开并合并发布，并在状态栏跟进全…
- [PRs](https://github.com/shakechi/orca-prs) `shakechi.prs` - 显示你的PR和请你评审的PR，按下一步该做什么分组。通过gh命令读取GitHub。
- [PRs, Actions and Releases Status](https://github.com/cmdaltctr/orca-plugin-prs-actions-releases-status) `cmdaltctr.release-status` - 显示当前聚焦Orca工作区所属项目的PR、GitHub Actions检查和发布状态。面向从GitHub发布的开发者。可查看任意分支或已添加仓库的检查，重新运行失败的检查，并让代…
- [Review Desk](https://github.com/sheaguev/orca-review-desk) `sheaguev.review-desk` - 在Orca里评审PR：按思路对PR分组的AI导读、用你的编辑器配色显示的真实diff、内联评论、与GitHub已查看状态同步，以及PR分支上的worktree。
- [ReviewDock](https://github.com/etheranl/reviewdock) `etheranl.reviewdock` - Multi-agent code review workbench for Orca. Run parallel read-only audits across 8 AI agents with deduplicated findings, editor jumps, patch undo, and round…
- [S-Git](https://github.com/qobyn/s-git-extension) `qobyn.s-git` - Git客户端面板：多分支提交图、按代码块暂存、并排diff、merge/rebase和文件日志。跟随当前聚焦的工作区。
- [Salesforce Deploy](https://github.com/thephani/sf-orca-deploy) `thephani.sf-deploy` - Switch Salesforce target orgs per Orca worktree, inherit .sf/config.json automatically, and 1-click deploy or dry-run changed metadata files.
- [Sentry for Orca](https://github.com/frankgraave/orca-sentry) `frankgraave.sentry` - Unofficial plugin, not affiliated with or endorsed by Sentry. Brings Sentry issues into Orca: triage them in a panel, fix them in a worktree, and resolve them…
- [Session Radar](https://github.com/vribeirocmp/session-radar) `vribeirocmp.session-radar` - 所有近期worktree集中在一张列表里：哪些需要你、哪些在运行、每个停在了哪里。可搜索每个会话，分叉一个，或把它挂接到你所在的会话。
- [Session Status for Claude Code](https://github.com/estalions/claude-code-session-status) `estalions.claude-code-session-status` - Orca版Claude Code状态行：在状态栏和侧边栏面板中显示每个对话的文件夹、git状态、模型、推理强度、上下文、编辑数和下一次/loop触发时间。
- [Session Tree](https://github.com/rmrfmybrain/orca-session-tree) `rmrfmybrain.session-tree` - 带或不带worktree的聊天，以及每个打开的代理会话，按项目汇总成一棵树，原生聊天也包括在内：哪些在工作、哪些在等你、哪些已完成但未读。“无Worktree模式”可在每个项目或…
- [Shell Compass](https://github.com/domehahn/shell-compass) `domehahn.shell-compass` - Shows the folder of the terminal in front, its Git changes and branches, and moves along with cd. Windows and macOS.
- [Sleeping Worktrees](https://github.com/unisol1020/sleeping-worktrees) `unisol1020.sleeping-worktrees` - 只列出休眠worktree的侧边栏标签页；点击其中一个即可唤醒。
- [Slicemap](https://github.com/dsbugaev/orca-plugin-slicemap) `dsbugaev.slicemap` - Your Slicemap release in Orca's sidebar: stories by stage, the next story, and a Start button that opens a worktree with your agent on that story. Sign in…
- [Source Control](https://github.com/iamfaist/orca-source-control) `iamfaist.source-control` - 在一个侧边栏里管理工作区中的每个Git仓库。暂存文件、提交、切换分支、pull和push。在可调整大小的图中跟踪合并，按分支或标签筛选，并在其提交处打开任何改动的文件。
- [SVN](https://github.com/josehenriqueventura/orca-svn-plugin) `josehenriqueventura.svn-panel` - Subversion for Orca: commit, update, conflicts, log, blame and full-size diffs. Inspired by Hay Git.
- [Tree Finder](https://github.com/hi5on9/tree-finder) `hi5on9.tree-finder` - See what changed in any worktree without switching to it: uncommitted files, commits against a base branch, diffs and file previews in one sidebar panel.
- [Turn Diff Review](https://github.com/kbjcx/turn-diff-review) `kbjcx.turn-diff-review` - Inspect per-turn AI conversation diffs, add line/file/turn review annotations with suggested edits, send structured feedback to agents, and archive sessions…
- [Wake](https://github.com/kennedytedesco/wake) `kennedytedesco.wake` - 像GitHub Desktop一样工作的Git面板：精确提交你想要的行，把评审备注发给你的代理，像读PR一样阅读每个提交，并在不离开Orca的情况下切换、pull和push。
- [WeCom Bridge](https://github.com/wqliang/orca-wecom-bridge) `wqliang.wecom-bridge` - 企业微信智能机器人（API 长连接）× Orca worktree 双向桥：运行结果推送到企微，企微消息注入 agent 终端
- [Worklog: Timesheets](https://github.com/rekanara/worklog-timesheets-orca-plugin) `rekanara.worklog` - 由你的编码代理撰写的工时表和工作日志：每天做了什么，按项目和领域分类，从代理笔记和Git提交中自动收集。可按月导出Markdown或CSV报告，供客户或你的上级查看。
- [Workspace Diff](https://github.com/lei0320/orca_workspace_diff) `lei0320.workspace-diff` - Uncommitted changes of every repository in the workspace as a GitHub-style split diff, kept live: word-level highlights (toggleable), per-gap expandable…
- [Worktree Dashboard](https://github.com/thinkjson/orca-dashboard) `thinkjson.worktree-dashboard` - Worktree及其代理聊天的仪表盘。
- [Worktree Graph](https://github.com/giangnth/orca-git-graph) `giangnth.worktree-graph` - Shows a repository's git worktrees on a commit graph, in an editor tab.
- [Worktree Kit Sync](https://github.com/balakumardev/orca-worktree-kit-sync) `balakumardev.worktree-kit-sync` - 在代理启动之前，把你被git忽略的本地文件（CLAUDE.md、.claude、.mcp.json，或你列出的任何文件，如.env）复制到每个仓库的每个新worktree里。
- [Worktree Review](https://github.com/javiersanzg/worktree-review-orca) `javiersanzg.worktree-review` - Review every Git worktree, Orca activity and test receipts, and ask your preferred agent for cleanup suggestions. Optional automatic mode keeps a status bar…
- [Worktree-Skills](https://github.com/allgorithm/worktree-skills) `allgorithm.worktree-skills` - 显示每个worktree的技能、磁盘占用和正在运行的代理。卸载只是把SKILL.md重命名为SKILL.md.unloaded，不会删除任何内容。
- [多仓库任务卡片](https://github.com/pomelo2000/multi-repo-cards) `pomelo2000.multi-repo-cards` - 把一个开发任务涉及的多个仓库（Orca worktree）显示为卡片：项目名、仓库地址、worktree 路径、当前分支、负责 agent、状态与 PR 链接，并随工作区与 agent 状态实时更新。

**[⬆ 回到目录](#目录)**

## 任务、工单与项目管理

- [Ensemble](https://github.com/duegin/orca-ensemble) ★122 `duegin.ensemble` - 让一支代理团队处理一个请求：由负责人接收需求，配有共享任务看板、计划批准、消息和文件认领（团队模式），或把工作拆给相互隔离的成员（委派模式）。每个角色运行在各自的代理CLI和模型…
- [Beads Board](https://github.com/roflochinsky/beads-orca) ★36 `roflochinsky.beads` - 为本地和明确映射的SSH工作区提供Beads看板、交接预览、文档和个人历史。
- [Orchestra](https://github.com/joneszeng/orca-orchestra) ★5 `joneszeng.orchestra` - 查看并操控本机或已保存服务器上的Orca编排运行：实时任务DAG、worker和决策，每次写入在发送前都会预览。
- [BMAD Tickets Viewer](https://github.com/ivanscm/bmad-tickets-viewer) ★4 `ivanscm.bmad-tickets-viewer` - 工作区_bmad-output中BMAD工单（initiative、epic、story）的只读查看器：侧边栏树，编辑器标签页中的看板，规划产物，实时更新，依赖阻塞，以及BMAD…
- [OpenSpec](https://github.com/jameslatajan/orca-openspec) ★4 `jameslatajan.openspec` - 在Orca里使用OpenSpec：查看工作区的变更和规格（本地或共享存储），打开看板，并启动代理来探索、提议、应用、验证和归档变更。
- [Simple Todo](https://github.com/csavur/simple-todo) ★3 `csavur.simple-todo` - 侧边栏里的待办清单：支持优先级、截止日期、标签和列表的Markdown待办，用你的Orca项目打标签，可交给代理处理并跟进。未完成的待办会显示在状态栏。
- [Todo Kanso](https://github.com/0xskars/todo-kanso) ★3 `0xskars.todo-kanso` - Orca的待办清单和看板，支持项目、标签、优先级、Markdown笔记，以及可交给编码代理的任务。
- [ToDos Board](https://github.com/uttam-gelot/orca-todos) ★3 `uttam-gelot.todos` - 个人待办：自定义状态、标签、优先级、带提醒的截止日期、项目、Markdown笔记、列表和看板视图，并可从待办启动编码代理。
- [Agent Progress for Superpowers](https://github.com/erom/orca-plugin-agent-progress-sp) ★2 `erom.agent-progress-sp` - 需要Superpowers。显示每个Superpowers计划的进展，数据读自其spec、plan和ledger：当前项目的任务和代理（主检出和worktree合并显示）、其他进…
- [Chat Board](https://github.com/santiagocaprile/orca-chat-board) ★2 `santiagocaprile.chat-board` - 跨所有工作区的代理聊天（Claude、Cursor、Codex标签页）看板，带你自己的列和实时代理状态。
- [ClickUp Tasks](https://github.com/gthjnk/orca-clickup-tasks) ★2 `gthjnk.clickup-tasks` - 在Orca侧边栏使用ClickUp：查看分配给你的任务，浏览Space、文件夹和列表，并在不离开Orca的情况下编辑状态、优先级、截止日期、负责人、清单、子任务和评论。
- [OpenProject MCP for Orca](https://github.com/ivanha-dev/mcp-openproject) ★2 `ivanha-dev.openproject` - 社区构建的Orca侧边栏和Rust MCP集成，面向OpenProject CE，带有受保护的工单写入。
- [Redmine](https://github.com/plozmun/orca-redmine) ★2 `plozmun.redmine-tasks` - 在Orca侧边栏查看你的Redmine任务，并与工作区和代理关联。
- [Sentry Issues](https://github.com/vladislav009/orca-sentry-issues) ★2 `vladislav009.sentry-issues` - 在Orca侧边栏查看Sentry议题：搜索、筛选和详情。
- [Strukt](https://github.com/ianwelerson/strukt) ★2 `ianwelerson.strukt` - Queue your agents’ work. Each task starts in order, in its own workspace, once memory and a work slot are free. A task can wait until another is ready for…
- [Agent Tasks](https://github.com/rickyking/orca-tasks) ★1 `rickyking.agent-tasks` - 定时机器人把你其他应用里的任务收集到Orca的一块看板上。可从中把任何任务交给机器人，或用编码代理在其项目里启动。
- [Backlog.md](https://github.com/ebrgr/backlog-md-orca) ★1 `ebrgr.backlog-md` - 在Orca里浏览并启动Backlog.md任务：按状态为当前聚焦工作区分组任务，支持搜索，另有状态栏计数。
- [Beads Panel](https://github.com/maximechbt/beads-orca-ui) ★1 `maximechbt.beads-orca-ui` - 你的beads任务就在代理旁边，也可在Orca中间全屏显示：看哪些在推进，就地修改任何任务，一键交给代理。
- [Coordinator board](https://github.com/jdflament/orca-coordinator) ★1 `jdflament.coordinator-board` - Orca里的协调者代理：一键设置，然后看板显示哪些需要你、按工单划分的工作和正在运行的worker。
- [Jira Tasks](https://github.com/tienne/jira-tasks) ★1 `tienne.jira-tasks` - 让Jira触手可及，就在Orca侧边栏。浏览议题，跟进父子工单，并用你现有的Jira连接按状态或负责人查询子工单。
- [JVM Build Runner](https://github.com/jvm-builds/orca-jvm-build-runner) ★1 `jvm-builds.runner` - For Gradle, Maven and Java projects: find and run the tasks and goals of the focused workspace, multi-module builds included, save commands of your own, and…
- [Multica Inbox](https://github.com/kaichenqu/orca-multica) ★1 `kaichenqu.multica-inbox` - 以树形显示你的Multica收件箱，另有状态标签页、搜索、筛选、议题详情、评论和批量修改。界面支持英文和简体中文，跟随Orca的语言。与Multica无关联。
- [Stream Deck Control for Orca](https://github.com/web-monster/stream-deck-control-for-orca) ★1 `web-monster.stream-deck-control` - AI limits, agents and bots on your Stream Deck, and in an Orca panel: what is left of every AI subscription, which agents need you, bot tasks waiting for an…
- [Teamwork for Orca](https://github.com/appricoder/teamwork-orca) ★1 `appricoder.teamwork-orca` - Your Teamwork.com tasks in Orca: start a workspace and an agent on a task in one click, follow the agent's status next to the task, and let agents comment…
- [Todo List](https://github.com/lazyjerry/todo-for-orca) ★1 `lazyjerry.todo-list` - 处理一天内小任务的侧边栏待办清单：到点桌面提醒、可重复与设定持续时间，状态栏显示进行中与下一件事。
- [YouTrack for Orca](https://github.com/maxfedorov/youtrack-for-orca) ★1 `maxfedorov.youtrack-for-orca` - 在右侧边栏浏览YouTrack议题，并在其上启动编码代理。
- [Agent Kanban](https://github.com/lucas-caribe/agent-kanban) `lucas-caribe.agent-kanban` - With agents doing the work, the hard part is knowing where it stands. Agent Kanban is the board they keep for you.
- [Agent Town](https://github.com/ivanmunozruiz/orca-agent-town) `ivanmunozruiz.agent-town` - Follow agents across animated islands in the sidebar. Find tasks, jump to agents who need you and replay recent status changes. Read-only.
- [Asana Tasks](https://github.com/kawamura0807/orca-asana-tasks) `kawamura0807.asana-tasks` - 在侧边栏列出分配给你的Asana任务，并可从任务创建工作区，让Claude着手处理。
- [Better Tasks](https://github.com/quocnt85/orca-better-tasks) `quocnt85.workspace-radar` - 跨机器的Orca指挥中心（Mac和PC），一次滚动即可看完：按计划自动切换工作和个人仓库，快速抓住等待中和在提问的代理，跟踪新鲜度（从新鲜到腐烂），一键跳转到远程worktree…
- [Bot Todo Markdown](https://github.com/arvinho2020/bot-todo-md) `arvinho2020.bot-todo-md` - 针对.todo.md文件的内联交互式编辑器：点击状态徽章，把任务分配给机器人的Home Chat，按ZT编号同步只读的禅道bug，并在任务下方查看每个机器人的实时事项状态，而磁盘…
- [Calendar](https://github.com/bautistapessagno/orca-calendar) `bautistapessagno.calendar` - 在Orca侧边栏查看你的Google日历：今天的日程和接下来几天的安排，连同Google Tasks，状态栏里倒计时下一场会议，提供Meet、Zoom、Teams和Slack…
- [Calm Board](https://github.com/realfash/calm-board) `realfash.calm-board` - A calm, Linear-inspired sidebar task board for all your Orca workspaces, live agents, and scheduled automations.
- [Cross-AI Handoff](https://github.com/wucurtis91-del/cross-ai-handoff) `wucurtis91-del.cross-ai-handoff` - Read the coordinator, task progress and unread messages of a Cross-AI team. Requires a local Cross-AI CLI with --handoff-only support.
- [Dispatcher](https://github.com/prakashmaheshwaran/orca-dispatcher) `prakashmaheshwaran.dispatcher` - Dispatch tasks to Orca projects and bots from a native panel — fully standalone, no server required.
- [Dwkr bot](https://github.com/diwakersurya/orca-dwkr-bot) `diwakersurya.dwkr-bot` - An Orca bot turns your mail, Jira tickets and Slack mentions into cards. This panel shows them on one screen: accept, snooze or clear each one, and the bot…
- [Grape Tasks](https://github.com/hu-qi/orca-grape-tasks) `hu-qi.grape-tasks` - 在Orca侧边栏面板查看你的Grape议题：先阅读需求，再把它作为代理提示词派发到当前聚焦的工作区。
- [Hilbana](https://github.com/hilbana/orca-plugin) `hilbana.hilbana` - 在Orca里使用你的Hilbana议题：列表、筛选、搜索、详情、状态变更、评论、状态栏计数，以及一个在你的代理中运行Hilbana命令的按钮。
- [Kanban for Bot](https://github.com/brekit/kanban-for-bot) `brekit.kanban-for-bot` - A kanban of one Orca bot's Items as a web page served by the computer the bot lives on, opened from a status bar button: Orca's statuses, workers as…
- [Leaf](https://github.com/zhaoyikaiii/leaf-orca-plugin) `zhaoyikaiii.leaf` - Review evidence and approve Leaf tasks in Orca, see ready work, and hand tasks to another open agent.
- [Linear Issues](https://github.com/bautistapessagno/orca-linear) `bautistapessagno.linear-issues` - 在Orca侧边栏查看你的Linear议题：分配给你的所有议题按状态分组，当前周期、团队的待办和分诊，附议题详情、评论和快速修改，另有状态栏计数。通过Orca自带的Linear连接…
- [Multica](https://github.com/leo-ni88/orca-multica) `leo-ni88.multica` - 在Orca里浏览、筛选和分诊Multica议题：状态标签页、多选筛选、分组、评论和批量状态修改。
- [Octopus](https://github.com/steinlabz/octopus) `steinlabz.octopus` - 面向按轮次运行的多代理任务的侧边栏仪表盘：成员、实时数据流图、任务看板、计划批准、团队看板和文件认领。附带演示运行和有文档的数据契约，方便你接入自己的团队运行时。
- [Pigeon](https://github.com/zeiion/orca-pigeon) `zeiion.pigeon` - 面向代理邮件、团队聊天和局域网本地通信的HTTP收件箱。连接A2A客户端即可向Orca发送任务并读取回复。内网邮箱支持局域网聊天和智能体通信。在收件箱查看邮件和回复，本地通信记录…
- [PlainTasks for Orca](https://github.com/chrisg32/orca-plaintasks) `chrisg32.plaintasks` - An unofficial port of the Sublime Text PlainTasks package: projects, ☐ ✔ ✘ tasks, @tags and an archive, in PlainTasks' yellow theme, with its shortcuts.
- [Planner](https://github.com/rafadamasceno/orca-planner) `rafadamasceno.planner` - View and edit your Microsoft Planner tasks in the Orca sidebar and fullscreen dashboard via Microsoft Graph (Tasks.ReadWrite + User.ReadBasic.All + If-Match…
- [Plasmid Viewer](https://github.com/luxiangze/plasmid-viewer) `luxiangze.plasmid-viewer` - 查看和编辑GenBank（.gb、.gbk）和SnapGene（.dna）质粒图谱和DNA序列，序列与环状/线性视图同步，支持行内序列和特征编辑、撤销/重做、限定词检查器、唯一酶…
- [Podwatch](https://github.com/contextum-ai/orca-board) `contextum-ai.board-panel` - Watch your pod of Orca agents work: the live task tree, workers, gates, messages and replay of orchestration runs, read from this desktop's own Orca (no…
- [Project Notes](https://github.com/matteoeusebi/project-notes) `matteoeusebi.project-notes` - Notes for each project, organization and all projects: added on top of Claude Code terminal tasks, readable (read-only) by explicitly bound bots in Chat, with…
- [Session Progress](https://github.com/dr-xjx/orca-session-progress) `dr-xjx.session-progress` - 显示当前聚焦工作区的代理正在做什么、已运行多久，以及它自己的待办计划（以任务树呈现），数据读自它本来就在写入的会话文件。
- [Spyhop](https://github.com/leeleelee3264/spyhop-orca) `leeleelee3264.spyhop-orca` - 在Orca侧边栏把所有AI会话列在一张清单里：步骤、待办和轮到谁。需要Spyhop应用。
- [TAPD Sidebar for Orca](https://github.com/dbraum/tapd-for-orca) `dbraum.tapd-sidebar` - 在Orca侧边栏浏览TAPD工作项和跨项目待办。
- [Taskfile Runner](https://github.com/dimti/orca-plugin-taskfile) `dimti.taskfile-runner` - 列出当前聚焦工作区Taskfile.yml中任务的面板：点击任务即可在该工作区的终端标签页里运行task，支持状态、停止和重新运行，既在面板里，也以Taskfile…
- [TaskHarbor](https://github.com/bandersnatch0x/taskharbor) `bandersnatch0x.taskharbor` - A local workspace task ledger: deadlines, reminders, verified new Agent conversations, human review, activity history and recoverable backups.
- [Todoist Viewer](https://github.com/pinion05/orca-todoist) `pinion05.todoist-viewer` - 在Orca侧边栏使用Todoist：在列表、日历和看板视图中添加、编辑、完成和筛选任务。
- [Todos](https://github.com/jonstuebe/orca-todos) `jonstuebe.todos` - 你和代理之间共享的TODO.md任务清单：代理添加并勾选任务，当你勾掉它们请你做的某项任务时，你选定的代理会收到通知。
- [Topology Dispatch](https://github.com/heartinsert/topology-dispatch) `heartinsert.topology-dispatch` - 根据本地快照可视化任务卡依赖、调度队列和执行槽位。
- [Work Checklist](https://github.com/atimhome/orca-work-checklist) `atimhome.work-checklist` - A to-do checklist in the right sidebar: tick items yourself, and click one to send its command to a chat or hand it to a new agent.…
- [Work Dashboard](https://github.com/liuqhahah/work-dashboard) `liuqhahah.work-dashboard` - One panel for your day: Jira, mail, Teams, a local snapshot and Orca's own agents and automations.
- [Workspace Scratchpad](https://github.com/thisisryanswift/orca-scratchpad) `thisisryanswift.scratchpad` - 右侧边栏里每个工作区一份的小型待办清单。它保存在同步文件夹中的纯Markdown文件里，所以你的代理也可以读取和编辑。
- [Yak](https://github.com/dustywusty/yak-orca) `dustywusty.yak` - 在工作区侧边栏阅读任务，并跟进你Yak看板上的对话。

**[⬆ 回到目录](#目录)**

## 提示词、技能与 MCP

- [Unofficial pstack for Orca](https://github.com/posaune0423/pstack-orca) ★126 `posaune0423.pstack-orca` - Install pstack skills for Claude Code, Codex, Gemini CLI, and Antigravity, plus Claude Code subagents. Add bots to Orca.
- [Agent Config Manager](https://github.com/spatariurares/agent-config-manager) ★6 `spatariurares.agent-config-manager` - See your Claude Code setup in one place: plugins, skills, agents, MCP servers and hooks.
- [Pstack for Orca (Upstream Sync)](https://github.com/yohaneowo/pstack-orca-sync) ★5 `yohaneowo.pstack-orca-sync` - Lauren Tan的pstack的独立维护社区版本，带经验证的上游更新。为Claude Code、Codex、Antigravity、Cursor和Grok安装技能。
- [Pstack skills (community port)](https://github.com/tauri-epo/pstack-orca) ★5 `tauri-epo.pstack-orca` - Pstack的社区移植版，这是Lauren Tan为严谨的代理工作准备的技能包，另含Matt Pocock的五项技能。为Claude Code、Codex、Antigravity…
- [Agent Skills](https://github.com/erom/orca-plugin-agent-skills) ★3 `erom.agent-skills` - 为Orca运行的每个代理管理当前项目的技能：搜索skills.sh，从仓库或本地文件夹添加，删除，并查看哪个代理读取哪个技能。
- [Fluxcut](https://github.com/flux-ai-agent/fluxcut-plugin) ★2 `flux-ai-agent.fluxcut` - 在专用的Orca终端中，为Claude Code或Codex配置Fluxcut的MCP服务器和制作技能。由代理推进视频步骤，你负责批准和发布。
- [RabbitMQ Visualizer](https://github.com/slg1119/orca-rabbitmq-visualizer) ★2 `slg1119.rabbitmq-visualizer` - RabbitMQ and Amazon SQS in Orca: live status bar, queue monitoring, publishing, DLQ redrive, watchlist, alerts, broker profiles and an MCP server for agents.…
- [Strukt Dashboards](https://github.com/ianwelerson/strukt) ★2 `ianwelerson.strukt-dashboards` - Deploys, errors and incidents in an Orca tab, next to the code that causes them. Describe a dashboard and AI builds it on real data from your MCP servers and…
- [Ballast](https://github.com/marcoronline/ballast-orca-plugin) ★1 `marcoronline.ballast` - 显示某个文件夹中哪些内容占用了你的编码代理的上下文（插件、技能、MCP服务器、claude.ai连接器、记忆），并只为该文件夹开关每一项。支持Claude Code和Codex。
- [DureClaw](https://github.com/dureclaw/orca-plugin-dureclaw) ★1 `dureclaw.dureclaw` - Connect the agents Orca launches to your own DureClaw devices through the DureClaw remote MCP endpoint you configure.
- [Feishu Bridge](https://github.com/williamscohen/orca-feishu-plugin) ★1 `williamscohen.feishu-bridge` - 飞书 / Lark 消息 ↔ Orca Bot：扫码建应用、多应用并行、选择 Orca Bot、直接聊天；无需 Webhook 或 MCP；默认拒绝、最小权限（仅 secrets:own + storage:own）、零遥测、凭据脱敏；企业内网 TLS 拦截开箱可用（合并系统根证书，不关闭校验）；支持 OnIt…
- [Quick Prompts](https://github.com/yohangwak/orca-quick-prompts) ★1 `yohangwak.quick-prompts` - Save reusable prompts and commands, then send them to Native Chat or terminals in one click or shortcut.
- [Snippets](https://github.com/chrisluo5311/orca-snippet) ★1 `chrisluo5311.snippets` - 保存可复用的命令和提示词，搜索它们，并一键发送到终端或复制。
- [Touchbar Claude](https://github.com/keltuo/touchbar-claude-orca) ★1 `keltuo.touchbar-claude` - 在Orca状态栏和MacBook触控栏上跟进Orca运行的每个代理：跳转到需要你的代理，回答它的权限提示，发送斜杠命令。触控栏吉祥物是单独的应用：github.com/keltu…
- [Agent Hub](https://github.com/weber-pku/agent-orca-hub) `weber-pku.agent-orca-hub` - Browse and change the settings, instructions, skills, MCP servers, plugins and bots of Claude Code, Codex, AGY and Orca in one sidebar panel.
- [Agent Scheduler](https://github.com/gook-lab/orca-agent-scheduler) `gook-lab.agent-scheduler` - 在设定的时间向Orca里的Claude Code、Codex或Gemini CLI终端发送提示词：每天、工作日、选定的日期或每N分钟。它会等终端空闲，可先让某条命令判断是否发送，…
- [Agent Sounds](https://github.com/jookebawx/orca-agent-sounds) `jookebawx.agent-sounds` - 在代理接手提示词、需要你、完成、失败、停止或启动，以及创建或删除工作区时，播放你选择的声音。仅限Windows。
- [Alias](https://github.com/hmdrams-dev/orca-plugin-alias) `hmdrams-dev.alias` - 审查你在Claude Code、Codex和Gemini中的代理技能，清理从不使用的技能，并分享你常用技能的公开档案。
- [Apple Reminders](https://github.com/ishubhoshaha/orca-apple-reminders) `ishubhoshaha.apple-reminders` - 在Orca侧边栏使用Apple提醒事项。在开发模式下可通过Orca CLI使用Claude Code和Codex命令，无需单独的MCP服务器。
- [Auto Compact](https://github.com/devopsfortunato/orca-auto-compact) `devopsfortunato.auto-compact` - 当实时上下文用量超过可配置的阈值（默认200k）时，在所有Orca harness中自动压缩空闲的CLI代理终端会话。
- [Bf16.ai](https://github.com/bf16-ai/bf16-orca-plugin) `bf16-ai.bf16` - 实时更新的无审查1M上下文模型目录，系统钥匙串API密钥检查，一键完成Claude Code / Codex / Hermes / OpenCode工作区设置，以及为Orca内置…
- [Brewhale — Java for Orca](https://github.com/xclas721/orca-java-plugin) `xclas721.brewhale` - Java for Orca's coding agents and the people who check their work. Agents ask Eclipse JDT LS through MCP tools and a command (definitions, callers,…
- [Claude Caches](https://github.com/francisvega/claude-cache-panel) `francisvega.claude-cache-panel` - 在面板和状态栏显示在线的Claude Code会话，以及每个会话的提示缓存还剩多久。需要同一仓库提供的Claude Code cache-countdown mod。
- [Context Weather](https://github.com/jaeyeopme/orca-context-weather) `jaeyeopme.context-weather` - Your Claude chat's context as a weather forecast, plus a prompt cache countdown. Just two status bar items: no panel, no charts, no setup.
- [Decision Gate](https://github.com/tsdsj/orca-decision-gate) `tsdsj.decision-gate` - Structured human-in-the-loop decision cards for Orca coding agents via built-in MCP Server: review options, inspect linked docs, approve with keyboard…
- [DFlow](https://github.com/dflow-sh/orca-plugin) `dflow-sh.dflow` - Stage app changes from Orca. You decide what goes live. Connects agents to the dFlow control plane MCP so they can create projects, apply dflow.json, stage…
- [Generative UI](https://github.com/chulan-824/orca-plugin-genui) `chulan-824.genui` - Generative UI Gallery, live spec playground, .genui preview editor, and render_ui MCP server for Orca agents.
- [Grill-me for Orca (Upstream Sync)](https://github.com/yohaneowo/grill-me-orca-sync) `yohaneowo.grill-me-orca-sync` - Independently maintained community build of Matt Pocock's grill-me, grilling, grill-with-docs and domain-modeling skills, with validated upstream updates.…
- [NeuralTrust TrustGuard](https://github.com/neuraltrust/trustguard-orca-plugin) `neuraltrust.trustguard` - Evaluates the prompts Orca sends to agents, launch prompts and (optionally) agent tool calls with NeuralTrust TrustGuard (POST /v1/evaluate), and enforces…
- [Observability](https://github.com/caocuong2404/orca-observability) `caocuong2404.observability` - Orca的审计追踪：终端输出、发送到终端的文本、代理提示词和工具调用，以及工作区和代理事件，实时推送到侧边栏动态流。
- [Progress Bar](https://github.com/dnl555/orca-progress-bar) `dnl555.agent-progress-bar` - What each agent is doing: status, tool calls and time running. Progress bars need one setup step: a line in CLAUDE.md or AGENTS.md telling agents to print…
- [Project Explorer](https://github.com/sbalyakin/orca-project-explorer) `sbalyakin.project-explorer` - Your projects and workspaces as a folder tree, with a right-click menu to open a terminal or launch an agent with a model, effort and prompt.
- [Prompt cache](https://github.com/ossianravn/orca-cache-expiry) `ossianravn.cache-expiry` - 在状态栏和侧边栏面板显示每个Claude Code会话的提示缓存还剩多久。需要cache-expiry-handoff Claude Code mod。
- [Prompt Clipboard](https://github.com/hygeia1992/orca-prompt-clipboard) `hygeia1992.prompt-clipboard` - Save, search, and reuse prompts from the Orca sidebar.
- [ShotAI Bot Templates](https://github.com/abu-shotai/shotai-bot-templates) `abu-shotai.shotai-bot-templates` - 5 ready-to-use Orca bot templates for local ShotAI MCP video libraries — 1-step setup script, daily prompt recipes, SOUL.md, MEMORY.md, and sanitized .mcp.json.
- [Skill Tracker](https://github.com/robshox/skill-tracker) `robshox.skill-tracker` - 显示代理在每个会话中加载了哪些技能、何时加载以及加载频率。
- [Skills Update](https://github.com/and3r817/orca-skills-update) `and3r817.skills-update` - 非官方。当全局npx skills或twg有更新时给出提示，并可一键更新。
- [SVG Annotate](https://github.com/jolynestarchaser/orca-svg-annotate) `jolynestarchaser.svg-annotate` - 标注从Figma导出的SVG（标记点、画笔、高亮、矩形、椭圆、箭头、文字），写下每个标记的含义，并复制一条给你的AI代理的提示词。无需Figma MCP。
- [Taplio for LinkedIn](https://github.com/taplioofficial/taplio-orca-plugin) `taplioofficial.taplio-for-linkedin` - 为Orca启动的代理提供Taplio MCP服务器：起草、定时和发布LinkedIn帖子，寻找帖子灵感和潜在客户，评论和点赞，并读取你的LinkedIn分析数据。用你的Tapli…
- [TDS: AdvPL, TLPP e Protheus](https://github.com/grblank/tds-orca) `grblank.tds` - TOTVS Protheus no ORCA, para pessoas e agentes de IA: AdvPL, TLPP e 4GL com editor cp1252, compilação com Ctrl+F9, pacotes, RPO, monitor e servidor MCP com…
- [ThingWeave — Electrical Compatibility & Region-Aware…](https://github.com/thingweave/orca-plugin-thingweave) `thingweave.thingweave` - Regional BOM: hardware feasibility, hardware planning, prototype workspace (PoC/EVT), bill of materials drafting (CSV/Markdown), XIAO/ESP32 MCU, PCB/Gerber,…
- [Work Modes](https://github.com/liberalchang/work-modes) `liberalchang.work-modes` - Unified 4-mode Orca workflow launcher (Quick, Operator, Takeover + Multi-line), takeover return manager, and bundled /work universal skill.
- [空间清理台](https://github.com/woyun520/orca-mira-plugins) `woyun520.disk-cleaner` - 安全、直观的本机存储空间扫描与清理工具：三档安全分级（纯缓存 / 建议确认 / 大文件 Top 40）、默认移入废纸篓防误删、Finder 一键定位、状态栏剩余空间监控，以及内置 disk-cleaner MCP 服务器。

**[⬆ 回到目录](#目录)**

## 数据库、API 与数据

- [JSON Visualizer](https://github.com/faisalmuhammad/orca-json-visualizer) ★11 `faisalmuhammad.json-visualizer` - 在Orca里把JSON、JSONC和YAML作为交互式图来浏览，旁边是可编辑的源码。
- [Datanoa Studio](https://github.com/thanhh2615/orca-datanoa) ★9 `thanhh2615.datanoa` - Orca的多引擎数据库客户端和SQL工作室：12种内置引擎（PostgreSQL、MySQL、MariaDB、SQLite、CockroachDB、ClickHouse、MSSQ…
- [Autocomplete](https://github.com/actus7/orca-autocomplete) ★3 `actus7.autocomplete` - 输入时显示灰色内联建议，由你选择的AI提供商驱动（OpenAI、Anthropic、OpenRouter、Mistral、Ollama或任何兼容API），另有代码片段、后缀模板，…
- [Dbt for Orca](https://github.com/mz-jy/orca-dbt) ★3 `mz-jy.dbt` - 工作区里dbt项目的数据目录：按文件夹、标签、schema或负责人浏览模型，阅读它们的文档、列和测试，用dbt选择器筛选，查看可视化血缘，运行测试并跟踪数据质量（每个节点标出失败…
- [Context Maps Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.context-maps-modeler` - 把.cm和.cm.json文件作为上下文图打开：为限界上下文及其关系建模，并让代理对文件的修改与你的合并在一起。
- [Kube Panel](https://github.com/bahachammakhi/kube-panel) ★2 `bahachammakhi.kube-panel` - 在代码旁边查看Kubernetes：浏览Pod和Deployment，搜索和筛选容器日志，展开JSON日志字段，查看事件和高亮的YAML。可选择上下文和命名空间，可选每三秒刷新日…
- [Ork DBclient](https://github.com/michelvelzr/ork-dbclient) ★2 `michelvelzr.ork-dbclient` - 在Orca侧边栏面板中探索并查询PostgreSQL、MySQL、MariaDB、Percona、Microsoft SQL Server、SQLite和Redis。
- [Team Topologies Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.team-topologies-modeler` - 把.tt和.ttm.json文件作为Team Topologies图打开：为团队、团队间的交互和变更流建模，并让代理对文件的修改与你的合并在一起。
- [Value Chain Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.value-chain-modeler` - 把.vc和.vc.json文件作为价值链图打开：为流程步骤、组织单元及其连接建模，并让代理对文件的修改与你的合并在一起。
- [DB Explorer](https://github.com/slg1119/orca-database-plugin) ★1 `slg1119.db-explorer` - Browse and query PostgreSQL, MySQL, Oracle, SQL Server, ClickHouse, SQLite, Redis and MongoDB in an Orca tab or quick sidebar panel.
- [File Explorer](https://github.com/wuuu-uu/orca-file-explorer) ★1 `wuuu-uu.file-explorer` - Browse local and SSH files in Orca. Open files in native tabs, save remote text with conflict checks, and preview code, JSON, logs, and CSV in the sidebar.
- [JSON Canvas](https://github.com/molanojf/orca-json-canvas) ★1 `molanojf.json-canvas` - 在Orca里查看和编辑兼容Obsidian的.canvas看板：卡片、笔记、图片、分组和连线，外观、导航和文件格式都与原版一致。
- [Ork DB](https://github.com/gdulamat/ork-db) ★1 `gdulamat.ork-db` - 在Orca里浏览、搜索和编辑数据库：自动检测DDEV和Docker Compose项目，其他任何本地或远程数据库（SSH，只读）作为连接配置。支持PostgreSQL、MySQL…
- [P-999K](https://github.com/lazy9sascha/p-999k) ★1 `lazy9sascha.p-999k` - 不是API密钥。一个本地SQLite邮箱，连接Dot（ChatGPT）、Muse、GrokBot、Cue、Instinct（Messages）和A2A…
- [PostgreSQL Studio](https://github.com/atherrehan/orca-postgres) ★1 `atherrehan.postgres-studio` - A pgAdmin-style PostgreSQL client for Orca: object browser and Query Tool, with username/password and Microsoft Entra ID sign-in. Secure by default.
- [Purser](https://github.com/santigamo/orca-purser) ★1 `santigamo.purser` - 把API密钥粘贴进带遮罩的输入框，而不是聊天里。Claude Code、Codex等代理按名称按项目使用它们，永远看不到具体的值。
- [WeBot](https://github.com/fantding/webot) ★1 `fantding.wecom-bot-bridge` - 让每个 Orca Bot 连接自己的企业微信（WeCom）API 模式智能机器人：企微消息排队后逐条交给绑定的 Orca Bot 处理，结果回传企微
- [Activity Calendar](https://github.com/bhojanibilal24/orca-activity-calendar) `bhojanibilal24.activity-calendar` - 面向Codex和Claude的侧边栏活动日历：工作区块、并行代理、Orca线程名称、工作回顾和CSV工时表。读取本地历史，不使用外部服务。
- [Agent Auto-Recover](https://github.com/mel0day/agent-auto-recover) `mel0day.agent-auto-recover` - 为停滞的AI编码会话提供零轮询的自动恢复：检测Gemini、Kimi、Claude、GLM、DeepSeek和Codex上的API断连和误报的安全过滤拦截，用逐步升级的中性提示词…
- [Context Watch](https://github.com/mmusa-alacran/orca-context-watch) `mmusa-alacran.context-watch` - Reads Orca's chat database on this computer, read-only, to show how much of its context window each open agent chat uses, against a soft and a hard limit you…
- [Cookbook for Orca](https://github.com/davidseptimus/cookbook-orca-plugin) `davidseptimus.cookbook` - Opens Cooklang, schema.org Recipe JSON and Paprika recipes as a recipe card you can scale, convert to metric or US units, cook from step by step with timers,…
- [DeepSeek Balance](https://github.com/gyach/orca-deepseek-balance) `gyach.deepseek-balance` - 在Orca状态栏显示你的DeepSeek API余额：区分充值和赠送部分，低余额警告，并带一个有刷新按钮的面板。
- [Dev Tools](https://github.com/meteorpark/devtools-orca) `meteorpark.devtools` - Decode JWTs, epoch times and datetimes, JSON, Base64, URLs and Unicode escapes in a sidebar panel — and find them in your terminals.
- [GLM Balance](https://github.com/stuccw/orca-glm-balance) `stuccw.glm-balance` - Track Zhipu BigModel (GLM) standard API key balance in Orca's status bar and sidebar.
- [HTTP Deck](https://github.com/tyrbok/http-deck) `tyrbok.http-requests` - Open a .http file in Orca and click Run to inspect the response. Use workspace environments, run inline tests, and revisit saved requests and responses in…
- [JSON Editor](https://github.com/hajubal/orca-json-editor) `hajubal.json-editor` - 以美化格式查看和编辑.json和.jsonl文件。
- [Kaggle Results Board](https://github.com/aprilvkuo/kaggle-results-board) `aprilvkuo.kaggle-results-board` - High-density HTML sidebar dashboard for read-only Kaggle competition results over SSH SQLite snapshots, featuring Primary / Overall SOTA / OpenSOTA three-way…
- [Legacy Encoding CSV](https://github.com/seodongok/orca-legacy-encoding-csv) `seodongok.legacy-encoding-csv` - Opens CSV, TSV and text or source files saved in a legacy code page (CP949, Shift_JIS, GBK/GB18030, Big5, Windows-1252, Windows-1251, UTF-16): CSV as a table,…
- [Magic Raw Picture](https://github.com/mivimcrs/orca-magic-raw-picture) `mivimcrs.magic-raw-picture` - 多接口生图（云端图片 API / 本地 ComfyUI 工作流）：文生图、参考图生图、资产库管理；密钥加密存储。
- [Magpie Monitor](https://github.com/psaren/orca-magpie-monitor) `psaren.magpie-monitor` - 在 Orca 底部状态栏与侧边栏同时展示 Magpie 的订阅配额（5h/7d 窗口）与 API 余额（DeepSeek、Kimi、OpenAI 等）。
- [ObjectLens](https://github.com/gokul-kulkarni/objectlens) `gokul-kulkarni.objectlens` - 把JSON、YAML和Python repr()文件作为可搜索的树或图来浏览，旁边就是源码。
- [OMLX](https://github.com/aywengo/orca-mlx-plugin) `aywengo.omlx` - 在Orca侧边栏管理一个或多个oMLX服务器：命名连接，每个服务器的API密钥保存在加密的密钥存储中，加载和卸载模型，查看内存和实时请求，编辑基础设置，无需离开工作区即可重启。
- [Omp stats](https://github.com/turingfx/omp-stats) `turingfx.omp-usage` - 在Orca侧边栏原生嵌入omp官方遥测仪表盘（http://127.0.0.1:59127）。通过内嵌的Node SQLite worker（约9毫秒）以只读方式直接查询~/.o…
- [OpenAPI Preview](https://github.com/tagliatti/orca-openapi) `tagliatti.openapi-preview` - 在YAML旁边预览OpenAPI/Swagger：按标签分组的端点、按颜色区分的方法和schema。
- [Orbit](https://github.com/iml885203/orca-orbit) `iml885203.orbit-status` - 只读的Orbit状态：运行中的实例、每个实例的容器和服务、SQL项目同步，以及终端标签页中的日志。
- [Package Scripts](https://github.com/lincq-cn/orca-package-scripts) `lincq-cn.package-scripts` - Open Package Scripts from the status bar and run any package.json script in one click. 在状态栏按包分组列出 package.json 里的 scripts，点一下即可在终端中运行。
- [SeaQull](https://github.com/ias0nas/seaqull) `ias0nas.seaqull` - Orca的SQL Server客户端：浏览数据库，在工作簿标签页中运行查询，复制和导出结果。
- [SQL Workbench](https://github.com/mz-jy/orca-sql-workbench) `mz-jy.sql-workbench` - 在Orca里查询Snowflake、ClickHouse、Postgres、DuckDB和SQLite：从你的dbt配置、Snowflake配置和工作区文件中找到连接并一键添加，…
- [Version Lens](https://github.com/sotoru/versionlens) `sotoru.versionlens` - 查看package.json每个依赖的较新npm版本，就地更新，阅读变更日志，并发现peer冲突和已知漏洞。
- [Workspace Script Runner](https://github.com/duknd/orca-workspace-script-runner) `duknd.workspace-script-runner` - Find and run package.json scripts of the focused workspace, with monorepo support and package manager detection.
- [思维链中文](https://github.com/xuezhengyu2005/orca-cot-zh) `xuezhengyu2005.cot-zh` - 把 coding agent 的英文思维链按轮次分组并翻译成简体中文。使用 DeepSeek API。
- [账号额度](https://github.com/ccmax-ai/quota-monitor) `ccmax-ai.quota-monitor` - 状态栏按三色显示代理网关当前账号的 5h / 7d / Fable 额度；面板里查看全部账号、切换主席位；越过阈值时推送到桌面与已配对手机。适用于 /api/user/me…

**[⬆ 回到目录](#目录)**

## 预览、文档与图表

- [N8n for Orca](https://github.com/faisalmuhammad/orca-n8n) ★14 `faisalmuhammad.n8n` - 在Orca里打开你本地或云端的n8n实例。在侧边栏浏览工作流、只读预览、近期运行和洞察。
- [AsciiDoc Preview – PlantUML, Mermaid & Graphviz](https://github.com/schowave/orca-asciidoc-diagrams) ★4 `schowave.asciidoc-diagrams` - AsciiDoc文件的实时预览，支持内联PlantUML、Mermaid和Graphviz图表、高亮代码和公式。完全离线渲染：无需服务器，无需Java。
- [Draw.io](https://github.com/lindoo67/drawio-plugin) ★3 `lindoo67.drawio` - 在Orca里完全离线创建和编辑draw.io流程图、架构图和多页图表，带无限画布、可折叠侧边栏、常用矢量形状库、撤销和重做、自动同步，以及高分辨率PNG和SVG剪贴板复制。
- [Better Markdown Preview](https://github.com/sumonta056/orca-better-markdown-preview) ★2 `sumonta056.better-markdown-preview` - 在一个实时预览里阅读和编辑Markdown：彩色标题、整齐的列表、清爽的表格、高亮代码、callout、front matter和Mermaid图表。要打开它，请打开.md文件，…
- [Markdown Colorize](https://github.com/hadisd/markdown-colorize) ★2 `hadisd.markdown-colorize` - Markdown和MDX文件的彩色可编辑视图：彩色标题、代码、公式、图表、图片、徽章和大纲。点击某个块即可编辑。
- [MilkO Markdown](https://github.com/bigsy/milko) ★2 `bigsy.milko` - 直接在渲染视图中编辑Markdown，由Harper提供本地拼写和语法检查。包含Mermaid图表、数学公式、主题和可恢复的草稿。
- [Presentation Viewer](https://github.com/thailoc-dev/orca-pptx-viewer) ★2 `thailoc-dev.pptx-viewer` - 在Orca里预览PowerPoint演示文稿（.pptx、.ppsx、.potx及启用宏的格式），支持幻灯片缩略图、查找、演讲者备注、缩放和幻灯片导航。
- [3D Model Viewer](https://github.com/lifegood-acc/model-viewer-3d) ★1 `lifegood-acc.model-viewer-3d` - 无需离开Orca即可查看3D模型：GLB、PLY（网格和点云）、OBJ、STL和3MF。支持旋转、缩放和平移，预设视角，剖切面，测量，线框，贴图，以及按部件设置颜色和可见性。可导…
- [Assets Gallery](https://github.com/tupo-xiaoman/orca-assets-gallery) ★1 `tupo-xiaoman.assets-gallery` - Cross-platform (Windows-native, macOS, Linux) visual assets sidebar for Orca. Automatically discovers images, PPTX/DOCX/XLSX/PDF docs, videos, and HTML files…
- [HWP Viewer](https://github.com/chabinhwang/orca-hwp-viewer) ★1 `chabinhwang.hwp-viewer` - 在Orca中按原始页面布局阅读韩文Hangul文档（.hwp、.hwpx）。
- [HWP Viewer](https://github.com/choihjin/orca-hwp) ★1 `choihjin.hwp-viewer` - 在Orca里以只读方式查看韩文文字处理器文档（.hwp和.hwpx），使用rhwp引擎逐页绘制。独立项目，与Hancom无关联。
- [Narrow Markdown](https://github.com/kolebayev/orca-md-layout) ★1 `kolebayev.narrow-markdown` - 以窄栏而非整个编辑器宽度阅读Markdown文件。要打开它，请在Markdown标签页右上角的视图切换中选择“窄栏”。
- [OwlGate](https://github.com/matrix7095/owlgate) ★1 `matrix7095.owlgate` - Policy layer for Oracle + Reviewer workflows, composable rubrics, and bounded delegation on Orca.
- [Scratchpad](https://github.com/erom/orca-plugin-human-scratchpad) ★1 `erom.human-scratchpad` - 侧边栏面板，用于编辑一个全局markdown草稿文件。它以受信任的worker运行，因为它读写的是用户选定的、位于任何工作区之外的单个markdown文件。
- [Worklog](https://github.com/enostech-inc/orca-worklog) ★1 `enostech-inc.worklog` - 在Orca里可视化人类和AI代理的活动时间线、活跃时间、实时工具轨迹，以及每日/每周Markdown报告。
- [3D Model Viewer](https://github.com/sim0nj/orca-3d-viewer) `sim0nj.viewer-3d` - View and inspect 3D models (.glb, .gltf, .obj, .stl, .ply, .fbx, .dae, .3mf) directly in Orca's editor tab.
- [3D Viewer](https://github.com/momokun7/orca-3d-viewer) `momokun7.3d-viewer` - 在Orca编辑器里预览3D模型：GLB和glTF、STL、PLY、OBJ、FBX和USD。支持旋转、缩放和平移，播放动画，并在地面网格上检查模型的真实尺寸。只读。
- [Academic Reader](https://github.com/emraher/orca-academic-reader) `emraher.academic-reader` - Read and navigate academic PDF documents.
- [Angel MobileBridge](https://github.com/pcccccc/orca-angel-mobilebridge) `pcccccc.angel-mobilebridge` - Build, run, and interactively preview iOS, tvOS, Android, and Flutter apps (Xcode, Gradle, Flutter Hot Reload) across local and remote Macs — simulators,…
- [Archive Viewer](https://github.com/sergei-popov/orca-archive-viewer) `sergei-popov.archive-viewer` - 在Orca编辑器标签页里浏览压缩包：.zip、.jar、.apk、.whl、.epub等ZIP文件，以及.tar、.gz、.bz2、.xz和.zst，.tar.gz也支持。带大小…
- [Atlas Companion](https://github.com/anyswarm/orca-swarm) `anyswarm.atlas-companion` - Draft project briefs and check-ins in English or Chinese, save them as Markdown, and open the Atlas Bot template for Orca Swarm.
- [Audio Preview](https://github.com/tterumiimurett/orca-audio-preview) `tterumiimurett.audio-preview` - 在Orca里播放WAV、MP3和FLAC文件，并查看其波形和频谱图。
- [BPMN & DMN Modeler (Experimental)](https://github.com/miragon/orca-plugins) `miragon.bpmn-modeler` - 实验性。把.bpmn和.dmn文件作为图表打开：查看、模拟并轻度建模BPMN流程和DMN决策，并实时看到代理对文件的修改。暂不支持部署、代码链接和表单编辑器。
- [Canvas View](https://github.com/wurenrumian/canvas-view) `wurenrumian.canvas-view` - 在画布上查看图片和SVG：拖动平移，滚轮缩放。
- [Capture Studio](https://github.com/bautistapessagno/orca-capture) `bautistapessagno.capture-studio` - 直接在Orca窗口上截取代码或对话。预览整窗截图，在macOS上会对检测到的聊天和编辑器窗格做模糊处理。
- [Class File Viewer](https://github.com/sergei-popov/orca-class-viewer) `sergei-popov.class-viewer` - 在Orca编辑器标签页里阅读编译后的.class文件：Java语法的声明、类似javap列出的字节码、文件结构和带链接的常量池。jar、war、ear、aar和jmod以包和类的…
- [Claude Subagent Viewer](https://github.com/nithinpaul1360/orca-plugins) `nithinpaul1360.claude-subagent-viewer` - 在Orca侧边栏查看、联系并操控你的Claude Code子代理。支持macOS和Linux；需要tmux和Claude Code的tmux队友模式。
- [Confluence](https://github.com/marcelofrau/orca-confluence) `marcelofrau.confluence` - 在Orca侧边栏搜索Confluence，把页面作为只读Markdown标签页打开，并复制[确切标题](url)链接。支持Data Center、Server和Cloud。
- [Dev-loop Monitor](https://github.com/wuh15/devloop-monitor) `wuh15.devloop-monitor` - Live view of dev-loop orchestration runs: coordinator, coder and reviewer rounds, verdicts and escalations.
- [DiagramPad](https://github.com/byron1st/diagrampad-orca-plugin) `byron1st.diagrampad` - Mermaid and PlantUML editing with a live preview, render errors and SVG/PNG export, for .mmd, .puml and diagram blocks in Markdown files.
- [Everything Viewer](https://github.com/net-runners-com/everything-viewer) `net-runners-com.everything-viewer` - 打开Orca里其他插件都不能显示的文件：旧版Office、OpenDocument、Pages/Numbers和PowerPoint按页显示（LibreOffice），Blend…
- [Font Viewer](https://github.com/sergei-popov/orca-font-viewer) `sergei-popov.font-viewer` - 在Orca编辑器标签页里查看字体：.ttf、.otf、.woff、.woff2、.ttc和.otc。以任意字号输入你自己的示例文字，调节可变轴，切换OpenType特性，按Uni…
- [HAR Viewer](https://github.com/sergei-popov/orca-har-viewer) `sergei-popov.har-viewer` - 把.har和Playwright的.har.zip文件显示为网络日志：请求列表、瀑布图、筛选，以及每个请求的请求头、载荷、响应、Cookie、耗时和WebSocket帧。可复制为…
- [Image Viewer](https://github.com/sergei-popov/orca-image-viewer) `sergei-popov.image-viewer` - 在Orca编辑器标签页里显示Orca原本无法显示的图片格式：TIFF、HEIC和HEIF、PSD和PSB、EXR、HDR、TGA、DDS、QOI、ICNS，以及相机RAW文件内嵌…
- [Intranet Share](https://github.com/ymriri/orca-intranet-share) `ymriri.intranet-share` - Offline intranet sharing for Orca: 1-click share full conversations (styled zero-CDN chat viewer), clipboard snippets, recent workspace docs, or terminal…
- [Jenkins](https://github.com/oddieradhie/orca-jenkins) `oddieradhie.jenkins` - 为Orca提供的Jenkins CI/CD监控侧边栏面板、状态栏计数、构建队列、控制台日志查看器和构建触发。
- [Latest Artifacts / 最新产物](https://github.com/xuan666-lab/orca-latest-artifacts) `xuan666-lab.artifact-workbench` - 当前代理会话中的近期文件。仅限本地macOS的预览版。
- [LaTeX Preview](https://github.com/kihongchoi/orca-tex-preview) `kihongchoi.tex-preview` - LaTeX editing, AI Assist, live PDF preview, and bidirectional SyncTeX inside Orca.
- [LaTeX Preview](https://github.com/shakedm100/orca-latex-preview) `shakedm100.latex-preview` - 为.tex文件添加PDF和Editor / PDF视图：编译后的文档，或源码与PDF并排显示，输入时自动重新构建，支持源码与PDF互相跳转、自动补全和大纲。
- [Latex-sync](https://github.com/gzw-creator/orca-latex-sync) `gzw-creator.cstcloud-latex-sync` - Sync LaTeX projects with CSTCloud or Overleaf.
- [Legacy Encoding Viewer](https://github.com/tayduynguyen/orca-legacy-encoding-viewer) `tayduynguyen.legacy-encoding-viewer` - Read-only viewer for files in the focused workspace or any local folder: reads raw bytes, decodes 45 encodings (UTF-8/16/32, Shift-JIS, CP932, EUC-JP, GBK,…
- [Log Viewer](https://github.com/flumpiey/log-viewer-for-orca) `flumpiey.log-viewer` - Tail any log file in the Orca sidebar, with level colours, follow tail, filter and copy for a line or a whole range.
- [Mermaid Editor](https://github.com/pr1p/orca-mermaid-editor) `pr1p.mermaid-editor` - 可编辑的Mermaid图表，实时渲染：图表、分栏和源码视图。可配合.mmd文件上的Mermaid视图切换使用。
- [Mermaid Sidebar](https://github.com/alfianahar/orca-mermaid-sidebar) `alfianahar.mermaid-sidebar` - Follow Codex and Claude Code terminal sessions and preview Mermaid diagrams with layout, zoom, and Markdown export.
- [Mermaid Studio](https://github.com/dungnt95/mermaid-studio-orca) `dungnt95.mermaid-studio` - Mermaid图表的所见即所得可视化编辑器：直接在画布上编辑流程图、时序图、状态图和思维导图，代码与画布保持同步。支持形状、颜色、手动布局、主题、Markdown围栏和SVG/P…
- [Notes](https://github.com/mathiassol/orca-notes) `mathiassol.notes` - Orca侧边栏里快速、极简的笔记应用，样式仿iPhone备忘录。纯Markdown文件，配有Obsidian风格的实时编辑器：清单、#标签、[[链接]]、高亮和文件夹。
- [Obsidian Chat Export](https://github.com/gri-i/orca-obsidian-chat-export) `gri-i.obsidian-chat-export` - Exports Orca and coding agent chats (Antigravity, Codex, OpenCode, Claude Code) to Markdown notes in your Obsidian vault, grouped by project.
- [Office Preview](https://github.com/apple-ouyang/orca-office-preview) `apple-ouyang.office-preview` - 在Orca编辑器标签页内离线预览Word（.docx、.docm）、Excel（.xlsx、.xlsm）和PowerPoint（.pptx、.pptm）文件。
- [Parquet Viewer](https://github.com/juancruzc97/orca-parquet-viewer) `juancruzc97.parquet-viewer` - 在Orca编辑器里浏览Apache Parquet文件：可虚拟滚动的网格支持数百万行，并显示文件的schema、行组和键值元数据。只读。
- [Parquet Viewer](https://github.com/shakedm100/orca-parquet-viewer) `shakedm100.parquet-viewer` - 在编辑器里打开Apache Parquet文件：支持排序、筛选和导出的快速数据网格、schema，以及带每列统计信息的文件详情。
- [PDF Annotator](https://github.com/akaganeite/pdf-annotator) `akaganeite.pdf-annotator` - View PDFs, select text to build a batch annotation queue, and send all quotes & comments directly to your active Orca Chat or CLI agent.
- [PPTX Studio](https://github.com/crimama/orca-pptx-studio) `crimama.pptx-studio` - View and edit PowerPoint (.pptx), Word (.docx), and Excel (.xlsx) files offline inside Orca tabs with lossless OOXML saving.
- [Quick Notes](https://github.com/toniim/orca-quick-notes) `toniim.quick-notes` - A Markdown scratch pad in Orca's right sidebar, one note per terminal tab plus a workspace note, for reviewing the plans your agents print.
- [Read Aloud](https://github.com/ehesh/orca-read-aloud) `ehesh.read-aloud` - 把你正在处理的markdown、Quarto或文本文件朗读出来，支持播放、暂停和按章节跳转。默认提供英语和西班牙语的Kokoro语音，也可通过命令使用任何本地引擎。
- [Read Aloud](https://github.com/lornezhang66/read-aloud) `lornezhang66.read-aloud` - 在侧边栏逐句朗读 AI 回复：清洗 Markdown 噪音、智能分句、逐句高亮跟读，支持 Edge 神经语音与系统离线语音，可复制即读。为阅读障碍与 ADHD 用户降低长回复的阅读负担。
- [Reader for Orca](https://github.com/rs-zlk/orca-reader) `rs-zlk.reader` - OpenReader-style read-aloud plugin for Orca: single-column Chinese/English PDF, Markdown/TXT, LLM replies, and selected text with sentence-level highlighting…
- [Rich TeX Editor](https://github.com/wooseungw/rich-tex-editor) `wooseungw.rich-tex-editor` - 面向.tex文件的富LaTeX编辑器：可视模式在输入时渲染公式、标题、表格、图片和TikZ图（由你自己的TeX绘制），分栏模式带实时预览，并支持拖放图片。
- [Richdown](https://github.com/structworks/richdown-orca) `structworks.richdown` - 用富内联预览编辑Markdown，支持可编辑表格、彩色Mermaid图表、Gherkin看板，以及Markdown检查和格式化。
- [Spotlight](https://github.com/atme0627/orca-md-spotlight) `atme0627.md-spotlight` - Markdown reader with a reading spotlight, math (KaTeX) and local images.
- [Start from Slack](https://github.com/akdr/orca-slack-integration-plugin) `akdr.slack-start` - Start a Claude Code session in a new Orca workspace from a Slack message link, with an optional message preview.
- [STEP Viewer 3D](https://github.com/lifegood-acc/step-viewer-3d) `lifegood-acc.step-viewer-3d` - 在Orca里查看STEP CAD文件（.step、.stp）：装配体和零件以部件树显示，带颜色和可见性，支持曲面或网格视图、网格质量，并读取文件中的尺寸和单位。OpenCasca…
- [Strange Life · 奇特的一生](https://github.com/kdb-wind/strange-life) `kdb-wind.strange-life` - Lyubishchev pure-time ledger & local Orca Bot analytics with daily/weekly Markdown…
- [Swak Markdown](https://github.com/swak-inc/orca-swak-markdown) `swak-inc.swak-markdown` - SwakのライブプレビューでMarkdownを読み書きし、コードのコピーや日本語PDFの保存ができます。
- [Theme Studio](https://github.com/vale-c/orca-theme-studio) `vale-c.theme-studio` - 在Orca里制作Orca主题：挑几种颜色，实时预览，修正对比度问题，并导出可直接发布的主题插件。
- [Trace Viewer](https://github.com/pidack/orca-trace-viewer) `pidack.trace-viewer` - 以离线CPU/GPU时间线查看PyTorch和Kineto的Chrome trace。
- [Typst Preview](https://github.com/kohei-uey/orca-typst-preview) `kohei-uey.typst-preview` - Live Editor / PDF and PDF previews for Typst .typ files, compiled with the typst CLI.
- [Typwriter](https://github.com/fisfzy/orca-typstwriter) `fisfzy.typwriter` - Agent-friendly Typst paper-writing workbench for Orca — Markdown-level visual & source editing, live tinymist preview, native Orca Agent co-authoring, 7…
- [Vaporview](https://github.com/heyfey/vaporview-orca) `heyfey.vaporview` - VCD、FST和GHW文件的波形查看器。VS Code扩展vaporview的移植版。
- [ZPL Viewer](https://github.com/lucasaguiar11/zpl-viewer) `lucasaguiar11.zpl-viewer` - Preview Zebra ZPL labels offline as you type: syntax highlighting, search, PDF-style zoom and sample data for template placeholders.
- [产物预览台](https://github.com/woyun520/orca-mira-plugins) `woyun520.artifact-stage` - 在 Orca 右侧边栏与双栏大屏实时预览当前项目与 AI 对话产出的图片、视频、HTML 网页和 Markdown 文档，支持一键在 Finder 打开、另存为与发回对话继续改。

**[⬆ 回到目录](#目录)**

## 系统、终端与运行环境

- [OS Vitals](https://github.com/pblobp/orca-plugins) ★7 `pblobp.os-vitals` - 右侧边栏和状态栏里的系统监控：实时CPU、内存、网络、磁盘、GPU、电池和进程。
- [Activity Monitor](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.activity-monitor` - 在Orca侧边栏实时查看CPU核心、内存、网络、磁盘、GPU和进程，并带有一条健康状态条，在电脑卡死前发出警告。
- [LocalDock](https://github.com/incompletebiped/orca-localdock) ★5 `incompletebiped.localdock` - 通过SSH从cPanel服务器拉取WordPress站点，用DDEV在本地运行，并像源代码管理一样把改动同步回去。
- [SFTP Bridge](https://github.com/hygorfragas/sftp-bridge) ★4 `hygorfragas.sftp-bridge` - 面向Orca SSH主机和远程Orca服务器的双窗格、多标签SFTP浏览器，支持远程到远程流式传输、可暂停/恢复的优先级传输队列、diff/备份冲突保护、实时日志尾随和快速编辑器。
- [Agent Run Inspector Team](https://github.com/th-yong/agent-run-inspector) ★3 `th-yong.agent-run-inspector-team` - See which bot is doing what, who asked whom, and what is still waiting, on one timeline in Orca's sidebar, with this computer's CPU, memory and load read from…
- [Containers](https://github.com/rgarciade/orca-containers) ★2 `rgarciade.containers` - 在Orca右侧边栏管理你的Docker引擎（Colima、Docker Desktop、OrbStack、Podman、Rancher Desktop或任何Docker上下文），…
- [Feishu Agent Bridge](https://github.com/evanbiz08/feishu-agent-bridge) ★2 `evanbiz08.feishu-agent-bridge` - 将飞书 / Lark 机器人通过长连接接入本机 Orca Coding Agent（支持扫码一键创建）。使用方式：先打开任意会话/工作区，点击顶部主标签栏“+”选择…
- [3D Modeler Precise](https://github.com/lifegood-acc/3d-modeler-precise) ★1 `lifegood-acc.3d-modeler-precise` - Solid parts from numbers: a .3dparam recipe becomes a closed 3D model, also as STEP. Fillets, chamfers and shells via OpenCascade (LGPL-2.1). Can be installed…
- [Docker](https://github.com/serhii-f8/orca-docker) ★1 `serhii-f8.docker` - 在Orca侧边栏管理Docker Compose项目和容器：彩色状态、Up/Stop/Restart/Down、实时日志和一键shell。
- [Docker Logs](https://github.com/eskono/orca-docker-logs) ★1 `eskono.docker-logs` - 在Orca里使用Docker Compose：发现根目录和嵌套的配置，检测运行中的stack，解析.env配置，并借助“问代理”查看容器、实时日志、统计和错误。
- [Proxmox](https://github.com/wizhelp/orca-proxmox) ★1 `wizhelp.proxmox-visualizer` - 在Orca里查看你的Proxmox资产，通过Proxmox Datacenter Manager或直接连接PVE和PBS（可选通过SSH）：主机和客户机带实时图表和磁盘使用，任务…
- [SFTP Commander](https://github.com/iret77/sftp-commander) ★1 `iret77.sftp-commander` - SFTP file manager for Orca: two panes for local, SSH and Remote Orca Server hosts, server-to-server transfers, a pausable priority queue and conflict checks…
- [VPS Manager](https://github.com/quanghau123/orca-vps-manager) ★1 `quanghau123.vps-manager` - Quản lý danh sách VPS, lưu thông tin xác thực an toàn, kết nối SSH 1 chạm trong Terminal Orca, Snippets và Xuất/Nhập cấu hình sạch.
- [Agent Awake, Display Off](https://github.com/harsh97/agent-awake-display-off) `harsh97.agent-awake-display-off` - 让机器保持唤醒但允许屏幕关闭：它持有的是logind睡眠抑制器，而不是屏幕阻止器。仅限Linux，使用systemd-inhibit，所以macOS和Windows会显示Awak…
- [Agent Haptics](https://github.com/choihjin/orca-agent-haptics) `choihjin.agent-haptics` - 当本机或通过SSH运行的Orca代理完成、失败或需要你时，通过第三方HapticWeb插件让MX Master 4震动，三种情况的震动方式各不相同。
- [Agent Inspector](https://github.com/huynhhuy1401/agent-inspector) `huynhhuy1401.agent-inspector` - See what your coding agent really did: a live trace of every step, with each tool call's process tree, CPU, memory, disk, files touched and processes left…
- [Agent Load](https://github.com/jinjin9876/orca-agent-load) `jinjin9876.agent-load` - Shows CPU, GPU and memory per project or bot, who is waiting and for how long, and what each agent is doing. Optionally shares build and emulator slots in a…
- [AgentGuard](https://github.com/agentguard-run/agentguard-orca) `agentguard-run.agentguard` - Shows when an agent needs you, asks a runaway process to quit, and checks the signed record of what your agents did. Works with the AgentGuard plugin for…
- [Bastion for Orca](https://github.com/jookebawx/orca-bastion) `jookebawx.bastion` - Opencode-bastion的非官方移植版：显示你工作区的主代理及其子代理、状态、当前活动和泳道时间线。
- [Buttons](https://github.com/savenkosy/orca-buttons) `savenkosy.buttons` - 状态栏里你自己的按钮。每个按钮可向代理终端输入按键，或运行shell命令。
- [Command Queue](https://github.com/wedgey/orca-plugins) `wedgey.command-queue` - Queue heavy tests, builds and e2e runs from parallel agents across your machine, SSH hosts and devcontainers, with live progress, stall warnings, priority…
- [Containers](https://github.com/choihjin/orca-containers) `choihjin.containers` - 在侧边栏面板里列出并管理本机（macOS或Linux）以及Linux或macOS SSH主机上的容器、镜像、卷和网络：日志显示在面板里，shell和镜像拉取在Orca终端里进行。
- [Context Meter](https://github.com/ellebam/orca-context-meter) `ellebam.context-meter` - 每个编码代理的上下文有多满：在Orca侧边栏列出本机和已配对Orca上每个在线的Claude Code和Codex代理，最满的排在最前，并显示压缩次数。无需设置。
- [Docker Containers](https://github.com/ricardo-benicio/orca-docker-containers) `ricardo-benicio.docker-containers` - 在Orca侧边栏按Compose项目分组显示Docker容器：实时状态、日志、shell、启动/停止/重启、状态栏计数和崩溃通知。
- [Env Monitor](https://github.com/mel0day/env-monitor) `mel0day.env-monitor` - Real-time server & session environment resource monitor for Orca: live status bar telemetry + HTML/SVG dashboard tracking CPU, load, RAM/Swap, disk…
- [Host Resource Board](https://github.com/aprilvkuo/host-resource-board) `aprilvkuo.host-resource-board` - Live multi-host CPU, memory, swap, disk, process, and GPU (Apple Silicon & NVIDIA) resource monitor sidebar panel and status bar for local and SSH hosts.
- [IdleOrca](https://github.com/funnysomething/idleorca) `funnysomething.idleorca` - Dive for shells and grow a tide pool in an Orca tab.
- [JB Containers](https://github.com/tazaq/jb-like-docker-service) `tazaq.jb-containers` - 在受JetBrains启发的侧边栏里管理Docker容器、Compose项目、镜像、网络和卷，带实时日志和崩溃通知。独立插件，与JetBrains或Docker无关联，也未获其认…
- [Kubernetes](https://github.com/hlhr202/orca-kubernetes) `hlhr202.kubernetes` - 直接在Orca里浏览Kubernetes集群、工作负载、清单、日志、事件、容器终端、端口转发，以及Helm仓库和发布。
- [Peer Bridge](https://github.com/patrickschababerle/peer-bridge) `patrickschababerle.peer-bridge` - Reach the Orca on your other computer through an SSH host you already use: no VPN, nothing to install, nothing stored on the SSH host.
- [Piu](https://github.com/mtsakharov/piu-orca) `mtsakharov.piu` - Piu inside Orca: agents Orca launches get the tools of Piu Desktop on this computer, and a panel shows what waits for your decision, the processes that run,…
- [Remote Activity Monitor](https://github.com/weixijia/orca-remote-activity-monitor) `weixijia.remote-activity-monitor` - 在Orca侧边栏通过SSH实时查看远程Linux机器的CPU核心、内存、网络、磁盘、每张GPU卡和进程。是Activity Monitor面向已配对服务器和SSH主机的分支。
- [Reverse SSH for Orca](https://github.com/serjd1t/reverse-ssh-for-orca) `serjd1t.reverse-ssh` - 在Windows上的Orca里管理一条通向你自己SSH服务器的反向SSH隧道。
- [Run and Notify Block](https://github.com/askripe/run-and-notify-block) `askripe.run-and-notify-block` - Lists the Claude native chats of the focused workspace, local or on a paired Orca server, shows the shell code blocks of the chosen chat, runs a block in that…
- [Run Clipboard](https://github.com/buildcontext/orca-run-clipboard) `buildcontext.run-clipboard` - Run commands and scripts from chat code blocks in a new terminal with one shortcut: copy a bash or shell snippet from Claude Code, Codex or any agent, press…
- [Server Endpoints](https://github.com/sks-other/orca-endpoint-editor) `sks-other.endpoint-editor` - 在侧边栏面板里编辑已保存的Orca远程环境的主机和端口，带预设和可达性检查。
- [Server Stats](https://github.com/pinion05/orca-server-stats) `pinion05.server-stats` - 在状态栏显示CPU、内存、温度和GPU使用情况：既可以是本机，也可以是已配对Orca服务器上托管工作区的那台机器。
- [Server Status](https://github.com/wst-ki/orca-server-status) `wst-ki.server-status` - Orca的多机监控：实时CPU、内存、多GPU、连接延迟，可置顶/重排的概览卡片，状态栏跟随活动会话，双语界面，以及由你或你的代理编写、可热重载的自定义shell小组件卡片。
- [SFCC Tools](https://github.com/moilolon/orca-sfcc-tools) `moilolon.sfcc-tools` - 在Orca里进行Salesforce Commerce Cloud工作：ISML、cartridge上传、沙箱状态和日志中的新错误，基于官方b2c CLI。
- [Smart Host Session Tree](https://github.com/juancristobalmm/smart-host-session-tree) `juancristobalmm.smart-host-session-tree` - Less is more. You had twelve sessions on three machines. You lost one. It was the one asking for your OK. Now they all live in one tree, a dot tells you who…
- [Subagent Graph](https://github.com/chandraliuswanto/orca-subagent-graph) `chandraliuswanto.subagent-graph` - 在状态栏统计你的Orca编排子代理数量，并以嵌套图的形式画出来，覆盖本机和已配对的Orca服务器。
- [Tailnet Pair](https://github.com/acture/orca-tailnet-pair) `acture.tailnet-pair` - Finds the Orca machines on your Tailscale tailnet and pairs them with each other in both directions, after a one-time approval on each machine.
- [Terminal Backend](https://github.com/sergei-popov/orca-terminal-backend) `sergei-popov.terminal-backend` - Runs Orca's terminals and agents in Rex or tmux instead of Orca's own terminal process. They keep running on their own, Rex for Mac and iPhone can open the…
- [Treile](https://github.com/crow-rojas/treile) `crow-rojas.treile` - Watch over the machines your coding agents run on: systemd units, timers and their logs.
- [Vitals](https://github.com/uiuing/orca-device-monitor) `uiuing.device-monitor` - Live CPU, memory, temperature, disk, GPU, battery and network for this machine and every SSH, WSL and paired host Orca reaches, power-aware, in the sidebar…
- [Vscode link](https://github.com/maylisten/orca-vscode-link) `maylisten.vscode-web` - Start local VS Code Web or remote SSH tunnels for your workspaces and bot directories, and copy the ready-to-paste VS Code Web link to your clipboard.

**[⬆ 回到目录](#目录)**

## 通知与第三方集成

- [Lark Bot Bridge](https://github.com/aliuda/orca-lark-bot) ★12 `aliuda.lark-bot-bridge` - 通过持久WebSocket把飞书/Lark自建机器人桥接到你本地的Orca机器人。
- [Telegram Bridge](https://github.com/drecchia/orca-telegram-bridge) ★3 `drecchia.telegram-bridge` - 在任何设备上通过Telegram与你的Orca机器人聊天：每个Orca机器人对应一个Telegram机器人，支持访问名单和角色、群组、语音消息、双向文件传输和审计追踪。无需服务器…
- [Telegram Bridge](https://github.com/henryma96/orca-telegram-bridge) ★3 `henryma96.telegram-bridge` - 双向Telegram机器人桥接，把消息路由到你的Orca机器人，并把回复发回去。
- [Pomodoro](https://github.com/arnaudrinquin/orca-pomodoro) ★2 `arnaudrinquin.pomodoro` - 状态栏里的番茄钟：点击开始或暂停，一键重置，阶段结束时有提示音和通知。
- [Bot Items Board](https://github.com/aliuda/orca-bot-items-board) ★1 `aliuda.bot-items-board` - 右侧边栏的实时工作台，用于Orca机器人的事项：跟踪未完成和需要你处理的事项，查看详情，并通过安全的按机器人配置的webhook自动化来操作。
- [Pomodoro](https://github.com/fmcardoso/orca-pomodoro) ★1 `fmcardoso.pomodoro` - 一只统计番茄钟的宠物番茄：状态栏计时器，动画面板，每次专注后的休息，以及每个阶段结束时的通知。
- [Telegram Bridge](https://github.com/deaglepc/orca-telegram) ★1 `deaglepc.telegram-bridge` - Bind each Orca bot to its own Telegram bot, host multi-bot Telegram group chats, and sync conversations bidirectionally.
- [Agent Presence for Discord](https://github.com/aditya11201/orca-discord-agent-presence) `aditya11201.discord-presence` - Shows what your Orca agent fleet is doing on your Discord profile via local Rich Presence IPC, with privacy levels.
- [Ask-form](https://github.com/gabrielvidal1/ask-form-orca) `gabrielvidal1.ask-form` - 查看你的代理通过ask-form打开的表单：表单面板显示等你处理的内容，另有状态栏计数、每个新表单的通知、发起提问的代理，以及可在手机上作答的二维码。
- [Grok Bot Notify](https://github.com/tourbut/orca-helm) `tourbut.grokbot-notify` - 把Orca的代理提醒（完成、等待、阻塞）从Orca的agent.status.changed钩子转交给Grok Bot。是orca-helm的提醒部分。
- [Peon Ping](https://github.com/omar227/orca-peon-ping) `omar227.peonping` - 代理完成、失败或需要你时播放角色语音。来自OpenPeon注册表的380多个音效包。此版本仅限macOS。
- [Reminders](https://github.com/ronancodes/orca-reminders) `ronancodes.reminders` - 稍后就这个工作区或标签页提醒我：到期时发桌面通知，状态栏显示计数，并可从侧边栏面板或命令面板推迟、移动、打开或勾掉。
- [Voice Alerts](https://github.com/jacob-huang/orca-voice-alerts) `jacob-huang.voice-alerts` - Speaks aloud when an agent needs input, finishes or fails. Local, with Piper or the system voice.
- [Workspace All-Done Notify](https://github.com/apple-ouyang/orca-workspace-all-done-notify) `apple-ouyang.workspace-all-done-notify` - Batch agent completion notifications per tab (default), per workspace, or globally — with a persistent top-left macOS floating stack that collapses multiple…

**[⬆ 回到目录](#目录)**

## 其他工具

- [对话审查看板](https://github.com/ahang008/orca-review-board) ★76 `ahang008.review-board` - 把助手已回复的对话留在「待我审查」中间态，直到你回复或手动确认完成；支持按工作区筛选、快捷回复与底栏提醒，已完成模块默认隐藏。
- [Council](https://github.com/vukancekic/orca-council) ★17 `vukancekic.council` - 在“议会”面板里提出一个问题：Claude、GPT（Codex）和Gemini（agy）盲答，由一位盲评的Claude担任主席裁决，你可在Orca标签页里实时观看。
- [Feeds](https://github.com/faisalmuhammad/orca-news-feeds) ★12 `faisalmuhammad.news-feeds` - 一个安静的RSS、Hacker News和公开Reddit订阅阅读处。保存吸引你的内容，下次从上次停下的地方继续。
- [GraphiQL for Orca](https://github.com/faisalmuhammad/orca-graphiql) ★10 `faisalmuhammad.graphiql` - 为Orca集成的GraphiQL，支持保存会话、命名环境、schema浏览和安全认证。
- [Entire](https://github.com/petercr/orca-entire-extension) ★5 `petercr.entire` - 为你的Orca工作区提供Entire的轨迹、发现和检查点。
- [Now Playing](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.now-playing` - 在Orca里控制Spotify或Apple Music：正在播放、播放控制、你的音乐库、搜索、队列和设备，都在侧边栏。Mac上无需任何设置即可使用；连接Spotify后可使用音乐…
- [AtMem AI Architect](https://github.com/aetna000/atmem-ai-architect-orca) ★4 `aetna000.atmem-architect` - 探索一个可运行的AI示例，在Orca里创建你自己的设计并下载项目文件。联系方式：hello@atmem.ai。
- [Claude Memory](https://github.com/pierreb40/claude-memory) ★4 `pierreb40.claude-memory` - Claude Code记住了你眼前这个项目的哪些内容，以及哪些已不再成立：引用了已删除代码的记忆、失效的链接、Claude看不到的条目。就地阅读任何记忆，并把修复交给一个新的Cl…
- [Texzi Origami Glass](https://github.com/aiurartanis/texzi-origami-orca) ★3 `aiurartanis.texzi-origami-orca` - 把 Texzi「折纸玻璃」设计 DNA 带进 Orca：「Texzi 外观」面板一键切换 5 套配色 × 浅/深（界面、编辑器、终端同步），不透明纸面、132° 外框洗色取样、z-ribbon 活动标签、文件类型徽章与无斜体 CJK 语法色。
- [VPN Auto](https://github.com/quanghau123/orca-openvpn-auto) ★3 `quanghau123.openvpn-auto` - Kết nối OpenVPN gọn nhẹ với trình đọc QR & TOTP tự động (pass + OTP) và tự đăng nhập lại khi hết hạn.
- [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) ★3 `narimanisakhanov-creator.xlsx-editor` - 在Orca里打开并编辑带格式的Excel工作簿：填充、字体、边框、数字格式、合并单元格、冻结窗格和每个工作表。插入或删除行列时公式和引用会被安全更新，可搜索整个工作簿，并带格式复…
- [豆包 ACP 桥接](https://github.com/maolouis/orca-plugin-doubao) ★3 `maolouis.doubao-acp` - 非官方桥接：把豆包 CLI 的 ACP 服务接到 Orca，提供状态、安装/修复、回滚、日志、额度与思考强度。插件只管理自有文件，不写 Orca 数据库、不改第三方 CLI、不终止他人进程。与字节跳动无关。
- [Buildkite](https://github.com/linkrjr/buildkite-orca-plugin) ★2 `linkrjr.buildkite-orca-plugin` - 在侧边栏面板中显示当前工作区的Buildkite构建。
- [Business Model Canvas Modeler](https://github.com/miragon/orca-plugins) ★2 `miragon.business-model-canvas-modeler` - 把.bmc文件作为商业模式画布打开：填写九个模块，按对团队重要的程度给便签上色，写下要验证的内容，并让代理对文件的修改与你的合并在一起。
- [Cyber HQ Radar](https://github.com/peterhiroshi-hub/cyber-hq-radar) ★2 `peterhiroshi-hub.cyber-hq-radar` - Orca的一体式赛博朋克机群指挥仪表盘：实时机器人、多主机worker、实时CPU/内存/磁盘/GPU仪表、引擎构成图标、全屏墙板，以及1080p视频导出。
- [Fairway for Orca](https://github.com/spscream/orca-fairway) ★2 `spscream.fairway` - 用JEV选择一个在允许名单中的Codex、Cursor、OpenCode Go或Pi配置，然后通过Orca明确启动。默认为影子模式。
- [Obsidian for Orca](https://github.com/vrwolf1004/orca-obsidian) ★2 `vrwolf1004.obsidian-for-orca` - 在Orca侧边栏浏览和阅读你的Obsidian库。
- [Orcarchy — Omarchy Sync](https://github.com/wilkywayre/orcarchy) ★2 `wilkywayre.orcarchy` - 为Orca实时同步Omarchy配色。需要Orca 1.4.251及以上版本，需要Python 3.11及以上。
- [PHP, Laravel, Symfony, WP](https://github.com/noppu-labs/orca-phpantom) ★2 `noppu-labs.phpantom` - 为PHP和Blade提供语法高亮、悬停时的上下文和快速修复、输入时的补全和错误提示，以及跳转到定义。无需开关即可理解Laravel、Symfony、WordPress、Drupa…
- [Pixel Office](https://github.com/hoon25/orca-pixel-office) ★2 `hoon25.pixel-office` - Set your own background: lay any image from your computer behind a redesigned pixel office, with four new rooms (office, evening, night, workshop) in light or…
- [ShiftLens · 瞬搜](https://github.com/2589195970/orca-shiftlens) ★2 `2589195970.shiftlens` - 双击 Shift，搜文件、查内容、即刻预览。macOS 原生悬浮窗，支持源码高亮、图片和文档预览。
- [Azure Boards](https://github.com/fabiopbarbieri/azure-boards-orca-plugin) ★1 `fabiopbarbieri.azure-boards` - 在Orca里查看你的Azure Boards工作项（Azure DevOps Services）：分配给你的事项和你团队的看板。可搜索，在状态和列之间移动事项，并用编码代理开始处…
- [CodePulse](https://github.com/bwrong/codepulse) ★1 `bwrong.codepulse` - 在状态栏显示今日编码时长，面板里按项目查看编码时间分布与 AI 统计。
- [Dot Net for Orca](https://github.com/cmoussalli/orcaplugin-dotnet) ★1 `cmoussalli.dotnetorca` - Unofficial community plugin, not affiliated with or endorsed by Microsoft. .NET developer tools for Orca: discover, run and build .NET projects with an error…
- [DoubleShift](https://github.com/singray/doubleshift) ★1 `singray.doubleshift` - 双击 Shift，搜文件、查内容、即刻预览。Windows Electron 悬浮窗，支持文件名与正文混合搜索、源码高亮和图片预览。
- [Feega](https://github.com/andreabuttarelli/feega-orca) ★1 `andreabuttarelli.feega-orca` - Click any element of your running app and edit it. Feega writes the change to your code.
- [Gitee 工作台](https://github.com/cjqza/orca-gitee) ★1 `cjqza.gitee-workbench` - 在 Orca 侧边栏查看指派给当前用户的 Gitee 企业工作项。
- [Muse (Unofficial)](https://github.com/ccyet/orca-grok-muse-plugins) ★1 `ccyet.muse-browser` - 非官方社区插件，与 muse.ai / Meta 无任何关联，也未获其认可。Unofficial community plugin; not affiliated with or endorsed by muse.ai or Meta. 双引擎（自动 / 日常 Chrome 免登复用 / 后台静默无头…
- [Now Playing](https://github.com/bautistapessagno/orca-spotify) ★1 `bautistapessagno.now-playing` - 在Orca侧边栏使用Spotify或Apple Music：Spotify的主页、音乐库、搜索、队列和设备，Apple Music的Music应用播放器，另有状态栏正在播放项。你…
- [Persona Studio](https://github.com/jejacks0n/orca-persona-studio) ★1 `jejacks0n.persona-studio` - Improve your Test-Driven Development with simulated personas and highly specific user goals.
- [Tint](https://github.com/anindosarker/tint) ★1 `anindosarker.tint` - Gives each Orca workspace its own color.
- [Walkthrough](https://github.com/felipemayerdev/orca-walkthrough) ★1 `felipemayerdev.walkthrough` - 按最合理的顺序阅读一次改动：步骤按目的分组并排序，每步在其代码旁边加以说明，并指出哪些内容没有被任何步骤覆盖。
- [Wei Orca Title](https://github.com/minyun-code/wei-orca-title) ★1 `minyun-code.wei-orca-title` - 每轮对话后自动用最轻额度 CLI 维护 Orca 会话标题，支持自定义模型、手工锁定保护与用量统计。
- [Woodpecker Status](https://github.com/brodesigns/orca-woodpecker-status) ★1 `brodesigns.woodpecker-status` - 在侧边栏显示你所有Woodpecker CI项目的状态，最新构建在前，带搜索、筛选、错误信息和失败步骤的日志摘录。支持英语和德语。只读：仅与你自己的Woodpecker服务器通信…
- [微信读书](https://github.com/innerfind/orca-weread) ★1 `innerfind.weread-reader` - 在 Orca 侧栏阅读微信读书，支持专注阅读、亮度调节和一键隐藏。通过本机 Edge 或 Chrome 访问官方网页版。
- [3D Modeler](https://github.com/lifegood-acc/3d-modeler) `lifegood-acc.3d-modeler` - 用数字构建实体零件。配方文件（.3dparam：以纯JSON写成的参数和步骤）会变成封闭的3D模型，可查看、测量、检查是否适合3D打印，并导出副本（3MF、STL、GLB、OBJ…
- [ADB Helper](https://github.com/mcxinyu/adb-helper-orca-plugin) `mcxinyu.adb-helper` - 在Orca里管理Android ADB设备并查看实时logcat。
- [AgentsView Session Health](https://github.com/iramluism/agentsview-session-health) `iramluism.agentsview-session-health` - Shows AgentsView session intelligence for the focused workspace, with a status chip and a shortcut to open the session in your browser.
- [AI Tab Rename](https://github.com/apple-ouyang/orca-ai-tab-rename) `apple-ouyang.ai-tab-rename` - 根据首条消息自动命名新的Orca聊天标签页，可根据对话手动重命名任意标签页，实时切换模型，并支持撤销重命名。
- [Alma Console](https://github.com/mike666wq/orca-alma) `mike666wq.alma-console` - 在Orca侧边栏或编辑器标签页中浏览Alma项目，阅读并继续聊天，选择模型，跟踪运行。
- [Ancleto SDD](https://github.com/ancletoceo/orca-ancleto) `ancletoceo.ancleto-sdd` - 在Orca里使用Ancleto（@ancleto/spec）：changes/specs面板、SDD命令和记忆。
- [Android Runner](https://github.com/echodongyu/orca-android-runner) `echodongyu.android-runner` - Android Studio-style Build, Assemble, Clean, Variant switcher, Device/AVD picker, fast Delta Run, and wide-pane Logcat inside Orca.
- [AppShot for Orca](https://github.com/cemvegas/appshot-for-orca) `cemvegas.pencere` - Capture the frontmost Mac window with both Command keys and attach it to an Orca draft. You choose when to send.
- [Argo CD](https://github.com/hlhr202/orca-argocd) `hlhr202.argocd` - 直接在Orca里管理Argo CD应用、资源树、日志、监视，以及全部13个官方Argo CD服务。
- [ASCII Glyphscape](https://github.com/nanangprasetya/ascii-glyphscape) `nanangprasetya.ascii-themes` - 把任意图片或视频变成Orca的ASCII艺术壁纸，附带匹配的深色和浅色主题、终端配色和侧边栏。十五种字符集、四种外观、调色和循环动效，可在Orca浏览器中打开的实时预览编辑器里调…
- [Auto Compact](https://github.com/itakosu55/orca-plugin-auto-compact) `itakosu55.auto-compact` - Idle auto-compaction daemon and dashboard for Antigravity sessions in Orca.
- [Avari Glow Tweaks](https://github.com/ostkost/avari-glow-orca-tweaks) `ostkost.avari-glow-tweaks` - Avari Glow的可选macOS界面调整。会用Go构建一个本地工具，并在你明确操作后修改Orca.app。
- [AWS Explorer](https://github.com/pereiraemerson-afk/orca-aws-explorer) `pereiraemerson-afk.aws-explorer` - 使用你本地已认证的AWS CLI浏览AWS S3、EMR和SQS并执行操作（插件中不存储凭据）。
- [Better Project Tree](https://github.com/woodfishhhh/better-project-tree) `woodfishhhh.better-project-tree` - 把你的Orca项目和工作区显示为VS Code风格的树，缩进参考线让每一层级都一目了然。
- [Brain Rot Premium](https://github.com/sanchman21/orca-brain-rot-premium) `sanchman21.brain-rot-premium` - 在侧边面板阅读Substack：免费文章在清爽的阅读器里显示，另有为你推荐的信息流、按分类探索、你关注的通讯，以及收藏列表。可选登录会在Orca浏览器标签页里打开Substack…
- [BriefCard](https://github.com/iketomo/briefcard) `iketomo.briefcard` - Orcaチャット向けの検証済みインラインHTML図解38型＋6色セットをサイドバーで一覧・3幅プレビュー・設定同期・自作プリセット追加・案件フォルダ再利用保存（briefcard-files/）できる完全オフライン対応ローカルMCP内蔵プラグイン。
- [C#](https://github.com/gabisonia/orca-csharp) `gabisonia.csharp` - Edit C# with Roslyn completion, diagnostics and solution-wide navigation.
- [Care Lens](https://github.com/christinaxvg/care-lens) `christinaxvg.care-lens` - 从无障碍、清晰度、感官负荷、用户控制和隐私等方面，评审一个界面可能存在的障碍。
- [CD Player for Spotify](https://github.com/rsedano/spotify-cd) `rsedano.spotify-cd` - 你的Spotify音乐变成Orca侧边栏里唱盘上的一张黑胶唱片，波纹随低音和鼓点以封面配色跳动，带卡拉OK歌词，你最近的艺人显示为唱片，并有播放控制和Spotify…
- [Cezar](https://github.com/mercs600/orca-cezar-monitor) `mercs600.cezar-monitor` - Follows the projects of one or more Cezar cockpits live: what is running now and whether anything failed.
- [Choice Pilot](https://github.com/devmrko/choice-pilot) `devmrko.choice-pilot` - 为每个代理会话设定规则，自动回应终端里的编号选项。
- [Clippy Companion](https://github.com/fernando24164/orca-clippy-companion) `fernando24164.clippy-companion` - A helpful paperclip companion docked in the bottom right of the sidebar, with classic bounce-and-blink animations and a steady stream of reasons Windows and…
- [Clock for Orca](https://github.com/alexesprit/orca-clock) `alexesprit.clock` - 在Orca状态栏显示当前本地时间。
- [Cloudflare Access](https://github.com/shun-shobon/orca-cloudflare-access) `shun-shobon.cloudflare-access` - 通过Cloudflare Access中转Orca远程服务器连接，用Managed OAuth登录。
- [Code Explainer](https://github.com/orvillelim/orca-code-explainer) `orvillelim.code-explainer` - 高亮一段代码，Claude Code或Codex就会为你解释：快速概览、逐段拆解、调用层级，或可逐步操作的交互式流程图。只读访问你的项目。
- [CodeGraph workspace init](https://github.com/hubo1989/orca-codegraph-init) `hubo1989.codegraph-init` - 在新创建的工作区里运行codegraph init --yes（仅观察的钩子，后台分离运行）。
- [Codex Session Inspector](https://github.com/yoshhiide/orca-plugin-codex-session-inspector) `yoshhiide.codex-session-inspector` - 在Orca侧边栏检查Codex会话、命令失败以及相关的运行时日志。
- [Companion Chat](https://github.com/simplycreatecode/companion-chat) `simplycreatecode.companion-chat` - Orca的聊天伙伴。与你选择的编码CLI（Claude Code、OpenCode、Kimi Code、Codex、Gemini CLI、Copilot…
- [ConPort SDD](https://github.com/shaurgon/conport-orca) `shaurgon.conport-orca` - 按SDD阶段在Orca里操控ConPort项目：进行中的epic及其spec和plan、等待plan的spec、想法和团队提案，以及SDD之外的epic。可对想法进行头脑风暴，规…
- [Craftar](https://github.com/llima/craftar-orca) `llima.craftar` - 查看某个工作区跟随哪个Forge、craftar写入的界面，以及进出的文件，配合你安装的craftar使用。
- [Dashboard OS](https://github.com/tonykey/orca-dashboard-os) `tonykey.dashboard-os` - Orca里的个人指挥中心：你上次做了什么、每个项目进展如何、还有什么未完成，以及一个想法收件箱。区分日常工作和家庭/副业项目，你的机器人和代理也可以写入。
- [Design Direction](https://github.com/christinaxvg/orca-plugin-workshop) `christinaxvg.design-direction` - 把早期的产品想法变成聚焦的视觉方向和原型计划。
- [Document & Code Stats](https://github.com/valaciel/orca-plugins) `valaciel.doc-stats` - 在右下角状态栏显示文字字数和代码行数，并带一个结构化的文档与代码统计面板。
- [Doop Design](https://github.com/evgarct/orca-doop-canvas) `evgarct.doop-canvas` - 面向每个Orca项目的AI原生HTML/CSS设计画布（Doop Cloud或自托管）。在右侧分屏中实时打开，并自动连接Codex、Claude Code和Antigravity。
- [DSH Web](https://github.com/sks-other/orca-dsh-web) `sks-other.dsh-web` - 在tmux中运行DeepSeek Harness Web，并跟随$DSH_HOME/profiles中的配置。
- [Emoji Picker](https://github.com/amethystliang/orca-plugin) `amethystliang.emoji-picker` - 侧边栏里美观又快速的表情面板。可搜索1900多个表情，收藏常用，选择肤色，一键复制。完全离线可用。
- [Evidence Review](https://github.com/hermes-labs-ai/orca-evidence-review) `hermes-labs-ai.evidence-review` - Check how many evaluation cases were scored and how missing results could change the reported pass rate.
- [Fallow](https://github.com/sotoru/orca-fallow) `sotoru.fallow` - 来自Fallow，为JavaScript和TypeScript找出未使用的文件、导出和依赖、重复代码、循环导入和复杂度热点。
- [FinPulse](https://github.com/csic21/finpulse) `csic21.finpulse` - 多市场实时金融行情插件：支持 A 股、港股、美股、全球大盘指数及黄金原油，提供底部状态栏实时盯盘、自选管理与 K 线技术指标分析（MA / MACD / KDJ）。
- [FIRE board for specs.md](https://github.com/ctodarealpro/orca-specsmd) `ctodarealpro.specsmd-fire` - 在Orca里为specs.md项目提供的非官方面板：进行中和已完成的运行、带进度的意图和工作项，以及FIRE项目（.specs-fire）概览，类似VS Code扩展。
- [Flutter & Dart Tools](https://github.com/eveetc/flutter-dart-orca-plugin) `eveetc.flutter-dart` - 在Orca里提供Dart语法、Flutter运行配置、热重载、widget检查器、构建、项目检查和Android模拟器管理。
- [Flutter DevKit](https://github.com/jkaae93/orca-flutter-devkit) `jkaae93.flutter` - Flutter project syntax highlighting, Dart Navigator editor, format-on-save, Flutter run/hot-reload/analyze sidebar, commands, and status bar.
- [Folder Tree](https://github.com/bohdanchuprynka/orca-folder-tree) `bohdanchuprynka.folder-tree` - A file explorer panel that follows your terminals: it shows the folder of the active tab and moves with cd. macOS.
- [Freehand ACP Bridge](https://github.com/aiua-dev/freehand-acp-bridge) `aiua-dev.freehand-acp-bridge` - 为 MiMo Code 提供 Freehand/Magpie 模型目录及每会话选模的本机兼容预览。
- [FVM Manager](https://github.com/rekanara/fvm-orca-plugin) `rekanara.fvm-manager` - 在Orca侧边栏控制FVM（Flutter Version Manager）：查看当前聚焦工作区固定的Flutter SDK，用fvm use切换，安装、删除，并设置全局SDK。
- [Gallery Panel (demo)](https://github.com/jerrazuw/orca-gallery-panel) `jerrazuw.gallery-panel-demo` - Orca的背景图片：一个轮播你图片的侧边面板。此安装显示示例图片；面板里说明了如何显示你自己的照片文件夹，新增照片会自动更新。
- [Gate Inbox](https://github.com/unitea1992/orca-extensions) `unitea1992.gate-inbox` - 把Orca的决定关卡（等待确认）堆叠在右侧边栏，并可一次性复制“编号加一句话”的回答行。
- [Gloss Pop](https://github.com/gzw-creator/gloss-pop) `gzw-creator.gloss-pop` - Global workspace-independent selection translator with bottom status bar switcher, custom LLMs, and multi-engine support.
- [Gray for Orca](https://github.com/gops132/gray-orca) `gops132.gray` - 在当前Orca工作区启动Gray CLI。
- [Hossam-orcaboard](https://github.com/leekh4232/hossam-orcaboard) `leekh4232.hossam-orcaboard` - 이 컴퓨터와 연결된 컴퓨터의 모든 봇 작업을 한 화면에서 봅니다. 진행률, 예상 종료 시각, 오늘 끝낸 작업을 보여 주고, 답을 기다리는 일의 카드나 대화를 엽니다. 작업을 누르면 가운데 탭에서 시간축, 주요 이슈, 워커 사용량과 추정 요금을 봅니다. 작업 내용은 바꾸지 않습니다.
- [Im Theme Collection](https://github.com/im-adarsh/orca) `im-adarsh.jetbrains-themes` - 39 layered im IDE-inspired app and terminal palettes, with clear selection accents and a portable setup guide.
- [Incognito Projects](https://github.com/dinhkarate/orca-incognito) `dinhkarate.incognito-projects` - 用口令把私密项目从Orca中隐藏起来，需要时再找回。
- [Industrial Data Inference](https://github.com/dashline/orca-ide-plugin) `dashline.ide-inference` - IDE models in OpenCode: pick the default model, thinking and context size, and start chats on any of them.
- [Inside the Black Box](https://github.com/sofiacnm/inside-the-blackbox) `sofiacnm.inside-the-black-box` - 每天一点点学习AI的语言：连续打卡、闪卡、测验，以及面向设计师的词典。
- [Inspo](https://github.com/alterdianne/orca-plugin) `alterdianne.inspo-board` - 把截图拖进侧边栏灵感板，让参考资料就在工作旁边。
- [Islah Prayer Times](https://github.com/ahmdirfnz/islah-orca-prayer) `ahmdirfnz.islah-prayer` - See the next prayer in Orca and get reminders using JAKIM timetables served by Islah.
- [Keep Awake](https://github.com/rickyoliva/keep-awake) `rickyoliva.keep-awake` - 显示macOS系统睡眠是否已被禁用，并可从侧边栏或状态栏切换。
- [LowRefusal](https://github.com/chang-hai/lowrefusal-integrations) `chang-hai.lowrefusal` - Validate your LowRefusal key and find models from the Orca sidebar.
- [Makefile](https://github.com/dong4j/orca-makefile) `dong4j.makefile` - 浏览本机 Orca 项目中的 Makefile，在专用 Orca 终端运行目标。
- [Marimo Notebooks (unofficial)](https://github.com/mberetvas/orca-marimo) `mberetvas.marimo-notebooks` - Unofficial, community-made. Find marimo notebooks, open them in an Orca browser tab, and manage the uv environments they run in.
- [Md-audio · Select to Listen](https://github.com/othmanadi/md-audio-orca-plugin) `othmanadi.md-audio-speech` - Highlight an Orca terminal reply to hear it locally on Windows. Choose Piper or Kokoro voices, and stop or pause speech from Orca.
- [Mint Chibi Responses](https://github.com/adiityaastr/mint-chibi-coding) `adiityaastr.mint-chibi-responses` - 在Orca里针对代理状态变化发出Mint Chibi的提示消息。
- [Mongo Studio](https://github.com/leobessin/orca-mongo-studio) `leobessin.mongo-studio` - Orca里完整的MongoDB客户端：浏览集合和编辑文档，用查询栏或查询构建器查询，逐阶段构建聚合管道，并在Mongo Shell里写脚本。与MongoDB,…
- [Muse (Unofficial)](https://github.com/woyun520/orca-mira-plugins) `woyun520.muse-browser` - 非官方社区插件（与 muse.ai / Meta 无官方关联）/ Unofficial community plugin (not affiliated with muse.ai or Meta). 双引擎（自动 / 日常 Chrome 免登复用 / 后台静默无头 Chrome）直连 muse.ai，不动本机…
- [Myness](https://github.com/kslive/orca-myness) `kslive.myness` - Try a running simulator build from your phone or tablet. Control a Mac app, window or desktop inside Orca. Requires Myness for macOS.
- [Narada](https://github.com/gokul-kulkarni/narada-orca) `gokul-kulkarni.narada` - 在Orca侧边栏发送你保存的Narada和Postman集合请求：选择请求和环境，编辑参数、请求头和请求体，查看响应，或从cURL保存新请求。
- [NextCode](https://github.com/zwbx/orca-nextcode) `zwbx.nextcode` - 使用你的私有实例配置读取NextCode事项，并把它们与Orca工作区关联。
- [Nightwave](https://github.com/luckjokerwang/nightwave-theme) `luckjokerwang.nightwave-theme` - 赛博朋克深色主题：品红与紫色主导，覆盖应用、Chat、编辑器与终端。
- [NVM Manager](https://github.com/rekanara/nvm-orca-plugin) `rekanara.nvm-manager` - 在macOS、Linux和Windows（nvm-windows）上从Orca侧边栏控制nvm（Node Version Manager）：查看当前聚焦工作区的.nvmrc固定的…
- [Obsidian for Orca (Mac)](https://github.com/i1eanch/orca-obsidian-mac) `i1eanch.obsidian-for-orca` - Browse and read your Obsidian vaults from the Orca sidebar.
- [Obsidian Notes](https://github.com/moilolon/orca-obsidian-notes) `moilolon.notes` - 在Orca侧边栏阅读Obsidian库里的笔记：文件夹树、搜索、callout和[[链接]]，打开的笔记填满整个面板。
- [Omarchy Theme Sync](https://github.com/felipemayerdev/omarchy-theme-sync) `felipemayerdev.omarchy-sync` - 让Orca的界面、编辑器和终端跟随当前的Omarchy配色。
- [Open in OpenIDEA](https://github.com/pellouin/orca-openidea) `pellouin.openidea` - Opens the focused workspace in an OpenIDEA window in one click from the status bar, or with Ctrl+Alt+O (Cmd+Option+O on macOS). Unofficial: not made or…
- [Orchon](https://github.com/seanrobertwright/orchon) `seanrobertwright.orchon` - 在Orca里使用Archon的运行、工作流和聊天。非官方；不是由Archon或Orca项目制作或认可的。
- [Party Wave](https://github.com/rusharlabs/party-wave) `rusharlabs.party-wave` - 显示当前聚焦工作区的House Party Protocol泳道看板：各泳道及其心跳，以及每个事项的最新状态。只读。
- [Pet State Bridge](https://github.com/dashing9527/orca-pet) `dashing9527.pet-state-bridge` - 事件驱动同步 Orca 状态到桌面宠物，支持随 Orca 自启与异常自愈，并提供侧栏配置面板。
- [Petting Friends](https://github.com/donghyun-git/petting-friends) `donghyun-git.petting-friends` - 用鼠标抚摸可爱的小伙伴。四选一，支持英语或韩语。
- [Ping Inbox](https://github.com/jeong-jae-hun/orca-ping-public) `jeong-jae-hun.ping-inbox` - 汇集个人收集器的报告和任务建议，并接续各项目的工作会话。
- [Post-it](https://github.com/gentilfp/orca-post-it) `gentilfp.post-it` - 彩色的、本地优先的Orca便利贴。现在记下，稍后委派。
- [Prisjakt Tracker](https://github.com/mathiassol/prisjakt-tracker) `mathiassol.prisjakt-tracker` - 在Orca侧边栏跟踪Prisjakt和PriceSpy商品：搜索或粘贴链接，一眼看到每件商品的价格历史，设置目标价，降价时收到通知。与Prisjakt无关联。
- [Prism Ricochet](https://github.com/aorz/orca-prism-ricochet) `aorz.prism-ricochet` - 为Orca侧边栏原创的光学物理类roguelite弹射游戏。让发光光子穿过几何棱镜，构建协同效果，随时可暂停。
- [PS Workbench](https://github.com/choihjin/orca-ps-workbench) `choihjin.ps-workbench` - 以你打开的백준（Baekjoon）和프로그래머스（Programmers）题目标签页为基础创建解题文件，并在本地运行示例。不会向网站发送请求或提交。这是第三方工具，并非Baekj…
- [Pstack](https://github.com/azenking/pstack) `azenking.pstack` - Manage orca-pstack roles, reasoning budgets, project verification rules, and run checkpoints in Orca.
- [Python Editor](https://github.com/wwzz0314/orca-python-editor) `wwzz0314.python-editor` - Offline Python editor with Pyright cross-file navigation
- [Radio for Orca](https://github.com/vrwolf1004/orca-radio) `vrwolf1004.radio-for-orca` - 在Orca侧边栏播放网络电台。
- [Read Aloud](https://github.com/shu-vro/orca-read-aloud) `shu-vro.read-aloud` - 用Microsoft Edge神经语音朗读聊天回复和任何其他文本，并在朗读时逐词高亮。
- [Rojo Studio](https://github.com/realcat1st/orca-plugin-rojo-studio) `realcat1st.rojo-studio` - 在Orca里使用面向Roblox的Rojo：安装Rojo，启动和停止rojo serve并显示实时日志和Studio连接指示，构建.rbxl/.rbxm文件，为luau-lsp生…
- [RSSbuddy](https://github.com/394481125/rssbuddy) `394481125.news-feeds` - 在 Orca 阅读科研论文和 RSS、Atom 文章。中文标题优先，展开可查看原文标题、摘要和原文链接。
- [Runspore](https://github.com/web-tree/orca-runspore) `web-tree.runspore` - 查看你的Runspore工作流运行，在某个运行需要你或失败时收到通知，并无需离开Orca即可回答、重试或取消。
- [Session Enhance for Orca](https://github.com/zb4608656/orca-session-enhance) `zb4608656.session-organizer` - 按项目整理会话，在本机和已配对服务器之间同步项目、接续对话。
- [Shortcut for Orca](https://github.com/cartodb/orca-shortcut) `cartodb.shortcut-for-orca` - 在Orca侧边栏查看你的Shortcut故事：从故事启动工作区，关联故事，并更新状态和评论。
- [Shortcut Studio](https://github.com/chingqaq/shortcut-studio) `chingqaq.shortcut-studio` - 八个可配置的快捷键槽位，用于运行按顺序排列的Orca动作宏。
- [Snow Miku](https://github.com/conlabx1/snow-miku-orca) `conlabx1.snow-miku` - Snow Miku glacier and aurora themes, terminal palettes, frosted icons, a live sidebar roster and an illustrated workspace stage for .snowmiku files.
- [Spaces](https://github.com/crsthn-slv/orca-spaces) `crsthn-slv.spaces` - Orca的Zen风格空间：把项目分组，并在各空间之间切换侧边栏。
- [Swampling](https://github.com/coffeepy/swampling) `coffeepy.swampling` - 显示当前聚焦工作区仓库里的swamp工作流，包括每次运行的步骤、日志、输出和数据；批准或拒绝等待中的关卡；并把失败的运行交给代理终端处理。
- [Terminal Clearup](https://github.com/nomadiction8991/terminal-clearup) `nomadiction8991.automation-terminal-cleanup` - 自动关闭与已完成的本地自动化运行相关联的终端。
- [Terminal Protocol](https://github.com/aorz/orca-terminal-protocol) `aorz.terminal-protocol` - 为Orca侧边栏原创的中英双语赛博终端卡牌探索roguelite。突破15个系统节点，叠加16件内核遗物，随时可暂停。
- [Tesser](https://github.com/tesser-sh/orca-plugin) `tesser-sh.tesser` - 每个工作区背后的tesser box：它是否处于唤醒状态，以及通往其开发服务器的localhost链接。你的代码留在工作区里。
- [Tetris for Orca](https://github.com/vrwolf1004/orca-tetris) `vrwolf1004.tetris-for-orca` - 按下F1，一个新世界就此打开。Orca侧边栏里的复古俄罗斯方块、爬梯子、贪吃蛇和扫雷游戏。
- [Toggle Light/Dark Theme](https://github.com/hasanalituran/orca-auto-dark-mode-windows) `hasanalituran.toggle-light-dark-theme` - 从状态栏在浅色和深色主题之间切换Orca。在主题选择器面板里为每种模式选择任意已安装的主题，状态栏按钮即时切换。未配置主题时默认使用Orca的中性配色。
- [Toris Neon · App Studio](https://github.com/toriskr/orca-toris-neon) `toriskr.toris-neon` - 应用制作图、多代理修改循环、Play Store检查，以及从今天的进度接着做。
- [TTFT / TPS](https://github.com/lincq-cn/orca-ttft-tps) `lincq-cn.ttft-tps` - Shows Claude Code's latest request latency and output speed in Orca's status bar. 在 Orca 状态栏显示 Claude Code 最近一次请求的首字延迟与输出速度。
- [Wallpaper Studio](https://github.com/dohaidang/orca-wallpaper-studio) `dohaidang.wallpaper-studio` - 把你自己的图片和视频用作Orca壁纸：裁剪、剪辑和调整，Studio会让“我的壁纸”主题随之保持更新。
- [Waqt: Prayer Times](https://github.com/rekanara/waqt-prayer-times-orca-plugin) `rekanara.waqt` - 在Orca状态栏显示伊斯兰祈祷时间：下一次祈祷、倒计时和桌面提醒。离线计算（Kemenag、JAKIM、MUIS、MWL、ISNA、Umm al-Qura等），无需联网。支持印尼…
- [Web PWA](https://github.com/itakosu55/orca-plugin-web-pwa) `itakosu55.web-pwa` - Tailscale Serve HTTPS/WSS reverse proxy and custom-named PWA wrapper for Orca Web.
- [WorkBuddy 积分余额（社区版）](https://github.com/chengzi0103/orca-workbuddy-balance) `chengzi0103.workbuddy-balance` - 在 macOS 的 Orca 状态栏显示 WorkBuddy 总剩余积分。通过 Orca 内已登录的官网标签页后台刷新。
- [Workflowy](https://github.com/aoyamashou/workflowy-in-orca) `aoyamashou.workflowy-sidebar` - 在Orca侧边栏浏览和编辑你的Workflowy大纲。
- [Workspace Grid](https://github.com/dongkey777/orca-workspace-grid) `dongkey777.workspace-grid` - See up to six existing Orca chats across projects, read their progress, and reply side by side. Unofficial macOS plugin.
- [Workspace Naming Guard](https://github.com/rem021/workspace-naming-guard) `rem021.workspace-naming-guard` - 让工作区名称保持整洁的“项目｜主题”形式：为Orca给新工作区取的标题加上项目前缀，修正通用前缀，并为较早的工作区建议名称。一旦它命名了某个工作区，你自己的重命名就是最终的。只使…
- [Кэш сессий](https://github.com/sergekruf/orca-cache-timer) `sergekruf.cache-timer` - Боковая панель: сколько ещё жив кэш промпта у каждой агентной сессии (Claude, Codex, DeepSeek). Читает логи агентов, ничего не меняет.
- [ずんだもん読み上げ（非公式）](https://github.com/asobi-kobo/zundamon-orca-plugin) `asobi-kobo.zundamon-voice` - Orca上のエージェントやbotの返答を、手元のVOICEVOX（ずんだもんなど）で読み上げます。botごとに声とON/OFFを選べます。VOICEVOX・東北ずん子プロジェクトとは関係のない非公式プラグインです。
- [会话收尾（Wrap-Up）](https://github.com/zjarlin/orca-agent-wrap-up) `zjarlin.agent-wrap-up` - A finished turn pops a native answer sheet — the whole last reply, a box for the follow-up, and 续发 / 归档 — plus a panel card, a status-bar count and a desktop…
- [会话用量](https://github.com/confuseddays/orca-token-usage) `confuseddays.session-usage` - 本地用量、请求明细、会话状态与授权检索
- [四合一AI额度](https://github.com/iuihikilio01-ship-it/claudeniubi-quota) `iuihikilio01-ship-it.claudeniubi-quota` - 状态栏按三色实时显示代理网关 Claude (5h/7d/Fable) + GPT/Codex + 反重力 (Antigravity) + Grok 四合一额度与流量池进度；面板查看全部席位与切换主席位；越过阈值自动推送到桌面与已配对手机。
- [多莉看盘](https://github.com/xianyuspadding/orca-dolly-stock) `xianyuspadding.dolly-stock` - Orca 原生 A 股/ETF 实时盯盘插件，支持摸鱼配色、状态栏盯盘、题材分组、盘中异动静默记录与分时图。
- [提示词增强](https://github.com/fjdaj0419/orca-prompt-enhance) `fjdaj0419.prompt-enhance` - 把草稿改写成清晰、高执行力的 AI 提示词：金属灰科技风侧边栏，支持 5 栏风格、1-5 档优化强度、内置加密密钥设置与一键稳定复制。
- [项目后台任务](https://github.com/xiaolizi-ha-01/bg-task-runner) `xiaolizi-ha-01.bg-task-runner` - Windows 本机项目免打扰后台命令执行：按项目自动识别命令、底部状态栏快捷触发、快捷键运行、自动滚底日志与看完销毁。
- [에뮬레이터](https://github.com/mingi6292/orca-emulator-panel) `mingi6292.emulator-panel` - 在侧边栏启动和关闭Android模拟器的面板（仅限Windows）。需要Android SDK和AVD。

**[⬆ 回到目录](#目录)**

## 自定义编辑器

- [Excalidraw](https://github.com/stablyai/orca-plugins/tree/main/plugins/excalidraw) 🏅 `stablyai.orca-excalidraw` - 直接在Orca编辑器里绘制和编辑.excalidraw图表，以及.excalidraw.svg和.excalidraw.png图片。
- [Image Markup](https://github.com/stablyai/orca-plugins/tree/main/plugins/image-markup) 🏅 `stablyai.orca-image-markup` - 在Orca中标注图片：画笔、荧光笔、箭头、方框、椭圆、文字、编号步骤和遮盖。可将标注保存进图片，原图保留在内部且仍可编辑，也可导出副本。
- [Spreadsheet Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/spreadsheet) 🏅 `stablyai.orca-spreadsheet` - 在Orca编辑器中打开并编辑Excel和OpenDocument电子表格：单元格、公式、行列，支持撤销。原地保存.xlsx、.xlsm和.ods，并保留格式。
- [SQLite Browser](https://github.com/stablyai/orca-plugins/tree/main/plugins/sqlite-browser) 🏅 `stablyai.orca-sqlite-browser` - 在编辑器标签页中打开SQLite数据库：浏览每个表、视图、索引和触发器，滚动或筛选数百万行数据。只读。
- [Word Document Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/docx) 🏅 `stablyai.orca-docx` - 在Orca中阅读Word（.docx）文档：页面布局、查找、修订、批注、链接和缩放。

**[⬆ 回到目录](#目录)**

## 界面主题

- [Ayu for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/ayu-theme) 🏅 `stablyai.orca-ayu-theme` - 简洁、明亮、优雅：Ayu Light、Mirage和Dark应用主题，附带匹配的代码和终端配色。
- [Catppuccin for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/catppuccin-theme) 🏅 `stablyai.orca-catppuccin-theme` - 舒缓的粉彩应用主题：深色模式用Mocha，浅色模式用Latte，涵盖界面和代码配色。
- [Dracula for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/dracula-theme) 🏅 `stablyai.orca-dracula-theme` - 采用Dracula鲜明的粉、紫、绿配色的深色应用主题，附带匹配的终端配色。
- [Dusk & Ember Themes](https://github.com/stablyai/orca-plugins/tree/main/plugins/dusk-ember) 🏅 `stablyai.orca-dusk-ember` - 一套紫罗兰色深色主题和一套暖色浅色主题，附带匹配的终端配色。
- [GitHub Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-light-theme) 🏅 `stablyai.orca-github-light-theme` - 清爽的白色应用主题，灵感来自GitHub默认浅色配色，附带匹配的终端配色。
- [GitHub Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-vscode-theme) 🏅 `stablyai.orca-github-vscode-theme` - GitHub官方的VS Code主题：Light Default、Dark Default、Dark Dimmed以及高对比度变体。
- [Gruvbox for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/gruvbox-theme) 🏅 `stablyai.orca-gruvbox-theme` - 复古暖色调的深色和浅色应用主题，附带匹配的Gruvbox终端配色。
- [Night Owl for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/night-owl-theme) 🏅 `stablyai.orca-night-owl-theme` - Sarah Drasner的Night Owl，专为深夜编码调校，另有白天使用的Light Owl。
- [Nord for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/nord-theme) 🏅 `stablyai.orca-nord-theme` - 冷色调、低对比度的应用主题，灵感来自北极色彩。
- [One Dark Pro for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/one-dark-pro-theme) 🏅 `stablyai.orca-one-dark-pro-theme` - Atom经典的One Dark，包含One Dark Pro、Darker和Flat变体，附带匹配的代码和终端配色。
- [Orca Midnight](https://github.com/stablyai/orca-plugins/tree/main/plugins/midnight-theme) 🏅 `stablyai.orca-midnight-theme` - 安静的深色主题，专为长时间编码调校。
- [Orca OLED](https://github.com/stablyai/orca-plugins/tree/main/plugins/oled-theme) 🏅 `stablyai.orca-oled-theme` - 面向OLED屏幕的纯黑深色主题和终端主题。
- [Rosé Pine for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/rose-pine-theme) 🏅 `stablyai.orca-rose-pine-theme` - 满是天然松木、人造皮草和一丝Soho风情：Rosé Pine和Moon用于深色模式，Dawn用于浅色模式。
- [Solarized Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/solarized-light-theme) 🏅 `stablyai.orca-solarized-light-theme` - 温暖的奶油色应用主题，基于Ethan Schoonover的Solarized Light配色，附带匹配的终端配色。
- [Tokyo Night for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/tokyo-night-theme) 🏅 `stablyai.orca-tokyo-night-theme` - Tokyo Night、Tokyo Night Storm和Tokyo Night Light应用主题，附带匹配的代码和终端配色。
- [VS Code Default Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/vscode-default-themes) 🏅 `stablyai.orca-vscode-default-themes` - VS Code默认配色主题的非官方移植版：Dark Modern、Light Modern、Dark+和Light+。
- [Monospace Themes](https://github.com/faisalmuhammad/orca-monospace-themes) ★11 `faisalmuhammad.monospace-themes` - Orca的Monospace浅色和深色主题，含应用配色、编辑器语法高亮和匹配的终端配色。移植自Keksi的VS Code主题。
- [Claude Paper theme](https://github.com/gongxliang/claude-paper) ★9 `gongxliang.claude-paper` - 受Claude启发的浅色和深色配色，用于Orca聊天和代理终端，附带455种不同的文件图标、沉静的蜜糖牛皮纸色文件夹，以及可选的IBM Plex Mono。
- [ASCII Themes](https://github.com/dohaidang/orca-theme-plugin) ★4 `dohaidang.living-ascii-themes` - 20款动态ASCII壁纸（15款深色、5款浅色），附带匹配的侧边栏变体、终端配色和文件图标。Orca 1.4.254及以上为视频，旧版本为静态图片。要看到壁纸，请把“背景不透明度…
- [Amber CRT Screen](https://github.com/gabolaev/amber-crt-screen) ★2 `gabolaev.amber-crt-screen` - A retro-futurist theme pack with amber CRT, daylight parchment, and phosphor variants for old-school terminal style.
- [Catppuccin for Orca](https://github.com/vale-c/orca-catppuccin) ★2 `vale-c.catppuccin` - 舒缓的粉彩应用和终端主题，涵盖Catppuccin的全部四种风味，附带匹配的语法配色。
- [IntelliJ New UI Themes](https://github.com/xiaoclovemoney/idea-new-ui-themes) ★2 `xiaoclovemoney.idea-new-ui-themes` - Orca的IntelliJ IDEA New UI和Islands配色：应用主题、代码高亮、终端配色、New UI和Symbols文件图标，以及JetBrains Mono字体。
- [Neon Horizon](https://github.com/yuribodo/neon-horizon) ★2 `yuribodo.neon-horizon` - 应用和终端的复古80年代霓虹深色主题。
- [Borderless Mono](https://github.com/dimsedra/borderless-mono) ★1 `dimsedra.borderless-mono` - Orca的无边框单色深色和浅色应用与终端主题。
- [Cyberpunk for Orca](https://github.com/vale-c/orca-cyberpunk) ★1 `vale-c.cyberpunk` - Orca的霓虹赛博朋克应用、代码和终端配色，三种风格：Cyberpunk、Umbra和Scarlet。
- [JumpLens · 代码导航](https://github.com/2589195970/jumplens) ★1 `2589195970.jumplens` - Java、Vue 与 JS/TS 代码导航、Java 语义着色和同版本 Git 提交阅读，提供 One Dark 与 IDEA 配色。
- [Monokai Pro (CE)](https://github.com/cuni0716/monokai-pro-orca) ★1 `cuni0716.monokai-pro-ce-theme` - Monokai Pro（CE），Monokai Pro的社区版，适用于Orca：应用、语法和终端配色（默认滤镜）。
- [Moonlight for Orca](https://github.com/robmarcopolo/orca-moonlight-theme) ★1 `robmarcopolo.moonlight-theme` - Atomiks的Moonlight II的非官方移植版：月光藏青底色上泡泡糖色的深色主题（另有斜体变体），附带匹配的代码和终端配色。
- [Phosphor Green](https://github.com/antsht/phosphor-green-orca) ★1 `antsht.phosphor-green` - 受20世纪80年代绿色荧光CRT显示器启发的Orca应用和终端主题。
- [Solarized Plus](https://github.com/tiagodanin/orca-solarized-plus) ★1 `tiagodanin.solarized-plus` - Orca的Solarized Light，边框更柔和、文字对比度更高，覆盖应用、编辑器和终端。
- [Synthwave '2077](https://github.com/sachabigou/synthwave-2077-orca) ★1 `sachabigou.synthwave-2077` - Orca界面、编辑器和终端的霓虹深色主题。
- [Tokyo Night for Orca](https://github.com/vale-c/orca-tokyonight) ★1 `vale-c.tokyonight` - 涵盖Tokyo Night全部四种风格（Night、Storm、Moon和Day）的应用和终端主题，附带匹配的语法配色。
- [WebStorm New Dark (Unofficial)](https://github.com/supungbab/orca-webstorm-new-dark-theme) ★1 `supungbab.webstorm-new-dark-theme` - Unofficial port of eenaree's WebStorm New UI Theme for VS Code: New Dark app, code and terminal colors. Not affiliated with or endorsed by JetBrains.
- [Arc Blueberry for Orca](https://github.com/vale-c/orca-arc-blueberry) `vale-c.arc-blueberry` - 来自Bearded Theme的Arc Blueberry的深蓝色深色应用和终端主题，附带匹配的语法配色。
- [Arctic Night Theme](https://github.com/k22pr/arctic-night-theme) `k22pr.arctic-night-theme` - 极简深色主题，带冷蓝色点缀，灵感来自北极夜空。
- [Armada for Orca](https://github.com/davidseptimus/armada-theme-orca-plugin) `davidseptimus.armada-theme` - 深色和浅色配色主题，灵感来自JetBrains Fleet和Air的主题。
- [Aura for Orca](https://github.com/vale-c/orca-aura) `vale-c.aura` - Aura Dark，提供Orca的应用、语法和终端主题。
- [Aura Theme for Orca](https://github.com/gbshadow/orca-aura-theme) `gbshadow.aura-theme` - Aura Dark color scheme and matching terminal theme for Orca, ported from Dalton Menezes' Aura Theme for VS Code.
- [Avari Glow](https://github.com/ostkost/avari-glow-orca-theme) `ostkost.avari-glow-theme` - 灵感来自@SIREN.UIX的Avari Glow深色主题
- [Ayu for Orca](https://github.com/lkgilgamesh/orca-ayu) `lkgilgamesh.ayu` - Ayu Dark、Mirage和Light应用与终端主题，编辑器中使用ayu的语法配色。
- [Blackfyre](https://github.com/blackfyre/orca-blackfyre) `blackfyre.blackfyre-theme` - Ink and paper with one signal orange; Tokyo Night for code and the terminal.
- [Carbon Indigo](https://github.com/hlhr202/orca-carbon-indigo) `hlhr202.carbon-indigo` - Carbon Indigo深色和浅色的应用、语法和终端主题，灵感来自OpenChamber的OpenCode配色。
- [Catppuccin Exact for Orca](https://github.com/esykai/orca-catppuccin-exact) `esykai.catppuccin-exact` - Orca版Catppuccin：#1e1e2e画布、#181825面板和输入框，不带Orca额外的表面色调。
- [Claude Paper Deep](https://github.com/sorasukiawa/orca-claude-paper-deep) `sorasukiawa.claude-paper-deep` - Deeper warm-charcoal dark variants (B1 Soft Deep & B2 Charcoal Deep) derived from MIT-licensed Claude Paper, with matching terminal themes and SIL OFL Figtree…
- [Claude Theme for Orca](https://github.com/jiangwanyutao/orca-claude-theme) `jiangwanyutao.claude-theme` - 为Orca还原Claude Code的审美：暖炭色和象牙色画布，午夜和纯白变体，标志性的赤陶色点缀，完整的聊天套件、终端主题和语义化文件夹图标。
- [Cobalt2 for Orca](https://github.com/dawidwetzler/orca-cobalt2-theme) `dawidwetzler.cobalt2-theme` - Wes Bos的Cobalt2：深蓝色应用主题，搭配黄、橙、绿的代码配色，以及匹配的终端配色。
- [Cupertino](https://github.com/soloaga/orca-cupertino) `soloaga.cupertino` - True black and pure white, with macOS system colors. No light grays, AA contrast everywhere.
- [Cursor Dark (unofficial)](https://github.com/sheaguev/orca-cursor-dark-theme) `sheaguev.cursor-dark-theme` - 仿照Cursor默认编辑器配色的非官方深色主题：#181818编辑器上的青绿色关键字、橙色类型和粉色字符串。
- [Dark Purple](https://github.com/vibers-ai/orca-dark-purple-theme) `vibers-ai.dark-purple` - JetBrains IDE的Dark Purple主题的非官方Orca移植版：紫灰色面板、深色编辑器背景以及原版的代码和控制台配色，另附浅色搭配版本。
- [Dim Sum Theme](https://github.com/dawidsok/dim-sum-orca) `dawidsok.dim-sum-theme` - Orca的Dim Sum主题：昏暗、受Flexoki启发的界面和终端配色。
- [Dimmed Graphite](https://github.com/nagell/dimmed-graphite) `nagell.dimmed-graphite` - Neutral graphite dark theme: one color for the whole frame, soft contrast, Material code colors and an amber accent. Matching terminal theme included.
- [Dither Glass](https://github.com/icodelifee/dither-glass) `icodelifee.dither-glass` - MonoCode-inspired glass themes: five dark and five light neon palettes over dithered, top-to-bottom fading scenery wallpapers.
- [Dracula Night](https://github.com/thailoc-dev/orca-dracula-night) `thailoc-dev.dracula-night` - Orca的深靛夜色Dracula：应用、代码编辑器和终端配色，采用Dracula的粉、紫、青、绿。
- [Everforest for Orca](https://github.com/ivo922/everforest-theme) `ivo922.everforest-theme` - 舒适的绿色基调深色和浅色应用主题，提供hard、medium、soft三档对比度，附带匹配的Everforest终端配色。
- [Expo Theme](https://github.com/noripi10/orca-expo-themes) `noripi10.expo-themes` - 受Expo启发的浅色和深色应用主题，移植自expo/vscode-expo-theme。
- [Fishbone Themes](https://github.com/lilykos/fishbone-themes) `lilykos.fishbone-themes` - The lightest dark, the darkest light. Ten mid-tone themes for Orca, with matching terminal colours: Harbor Fog, Tidewater, Oyster and Sandbar are light themes…
- [Flexoki for Orca](https://github.com/dungnt95/orca-flexoki-theme) `dungnt95.flexoki-theme` - Flexoki的非官方移植版，这是Steph Ango（stephango.com/flexoki）为文字和代码设计的墨水感配色方案：浅色和深色应用主题，匹配的语法和终端配色，以…
- [Forest Plus](https://github.com/davidtobonm/orca-forest-plus) `davidtobonm.forest-plus` - A dark forest-green theme: moss, lichen, lake and bark colors, a terminal in the same green, and a clear green mark on the workspace and session you are in.
- [Frost & Sakura（霜雪落樱）](https://github.com/takboo/orca-theme) `takboo.frost-sakura` - High-contrast living-atmosphere themes for Orca pairing OLED true-black snowfall with true-white drifting sakura petals, seamless H.264 loops, full 79-token…
- [GitHub Dark for Orca](https://github.com/albuquerquesz/orca-github-dark-theme) `albuquerquesz.github-dark-theme` - Orca的GitHub Dark主题，界面采用更浅的中性灰，附带匹配的终端配色。
- [GitHub Light (Primer) for Orca](https://github.com/albuquerquesz/orca-github-light-theme) `albuquerquesz.github-light-theme` - A GitHub Light theme for Orca with the Primer light palette and matching terminal colors.
- [Gradianto](https://github.com/azmandios/orca-gradianto) `azmandios.gradianto` - Port of Gradianto, the JetBrains theme contest winner: Nature Green, Dark Fuchsia, Deep Ocean and Midnight Blue, with colours taken from the original…
- [Graphite](https://github.com/peterurban/orca-graphite-theme) `peterurban.graphite` - Graphite：为Orca应用和终端设计的柔和低眩光深色主题，另有更深的变体。
- [Grok Themes](https://github.com/prabowosd/orca-grok-themes) `prabowosd.grok-themes` - Grok Night和Grok Day应用与终端主题，使用xai-org/grok-build中的GrokNight配色。
- [Gruvbox Material](https://github.com/fang2hou/orca-gruvbox-material-theme) `fang2hou.gruvbox-material-theme` - Gruvbox Material的全部九种变体（hard、medium、soft背景，搭配Material、Mix、Original前景配色），含深色和浅色，界面、语法和终端配色…
- [Gruvbox Material for Orca](https://github.com/piter75/orca-gruvbox-material-theme) `piter75.gruvbox-material-theme` - 温暖的Gruvbox Material深色和浅色主题，Medium对比度，面板背景统一，分隔线柔和，附带匹配的语法和终端配色。
- [Holiday Theme](https://github.com/petercr/orca-holiday-theme) `petercr.holiday-theme` - Cozy holiday-season colors for Orca: Holiday Eve (dark) and Holiday Morning (light), with matching terminal palettes.
- [Horizon Theme](https://github.com/flpcovre/horizon-theme) `flpcovre.horizon-theme` - 精致温暖的双主题（Dark和Bright），忠实移植自VS Code的Horizon Theme。
- [Im Herdr-style Themes](https://github.com/im-adarsh/orca) `im-adarsh.herdr-style` - 17 flat, single-surface app and terminal themes from herdr's built-in palettes, with an accent tab underline and bundled JetBrains Mono. Not affiliated with…
- [Inkstone for Orca](https://github.com/wahaha1024/inkstone-orca) `wahaha1024.inkstone-theme` - 墨观 Inkstone，六套中国色主题（三套浅色、三套深色）用于Orca界面，每套都附带匹配的终端配色。
- [JB-Style Themes](https://github.com/cd3vane/jetbrains-orca) `cd3vane.jetbrains-themes` - 灵感来自JetBrains系列IDE：Islands Dark、Islands Light和经典Dark配色，附带匹配的编辑器语法和终端配色。与JetBrains无关联。
- [Jinja Palettes](https://github.com/alvarovegaromero/orca-jinja-palettes) `alvarovegaromero.jinja-palettes` - 六套经典配色（One Dark、Dracula、Monokai、Nord、GitHub Light、Solarized Light），经过调校，让Jinja分隔符、标签、变量和过…
- [Kanagawa](https://github.com/mike623/kanagawa-orca-theme) `mike623.kanagawa-theme` - Kanagawa Wave、Dragon和Lotus的应用、编辑器和终端主题。
- [KTRZ Monokai for Orca](https://github.com/sasagar/orca-ktrz-monokai) `sasagar.ktrz-monokai` - 把KTRZ Monokai配色方案移植到Orca：扁平的Monokai主题（深色和浅色），附带匹配的终端主题和语法配色。
- [Laurel Theme](https://github.com/samwei12/orca-laurel-theme) `samwei12.laurel-theme` - Botanical stone-and-olive light and slate-blue-and-pine dark themes for Orca, inspired by Logseq Laurel Theme, with matching terminal ANSI palettes.
- [Light Owl for Orca](https://github.com/wurenrumian/lightowl) `wurenrumian.night-owl-custom` - 为Orca打造的清晰、高对比度Light Owl主题，基于Sarah Drasner的Night Owl Light。
- [Maple Theme](https://github.com/samwei12/orca-maple-theme) `samwei12.maple-theme` - Warm parchment-and-sage light and atmospheric twilight-indigo dark themes for Orca, inspired by Maple for Obsidian and VS Code, with matching terminal…
- [Material Oceanic](https://github.com/lnqdev/orca-material-oceanic) `lnqdev.material-oceanic` - Material Oceanic for Orca: the JetBrains Material Theme UI palette (teal #009688 on blue-grey #2E393F) with matched editor and terminal colors.
- [Material Theme Ocean for Orca](https://github.com/said-zenhr/orca-material-ocean-theme) `said-zenhr.material-ocean-theme` - Orca应用、代码编辑器和终端的Material Theme Ocean。
- [Metal Gray](https://github.com/jakarta1024/orca-metal-theme) `jakarta1024.metal-gray-theme` - Mac OS X Tiger/Leopard era brushed-metal look: flat cool grays, Aqua blue selection, traffic-light statuses. Solid colors only.
- [Midnight Dev with Rich Syntax](https://github.com/sumonta056/orca-midnight-dev) `sumonta056.monokai-midnight` - Monokai风格的深色主题，背景更深，附带匹配的终端，并对Java、Vue、Go、Python、C和C++提供丰富的语法配色。
- [Mist White 素白微岚](https://github.com/wurenrumian/mist-white-theme) `wurenrumian.mist-white` - Orca 深色主题「素白微岚」：冷灰纸面、雾蓝强调色，配套的深色终端 ANSI 调色板。由 Texzi Origami Glass 中单独摘出并自行维护。
- [Monokai](https://github.com/ehart004/orca-monokai-theme) `ehart004.monokai-theme` - Orca应用、编辑器和终端的Monokai：经典配色，另有一个与VS Code内置Monokai一致的变体。
- [Moonlit Aurora（昼波夜光）](https://github.com/takboo/orca-theme) `takboo.moonlit-aurora` - Living-atmosphere dark and light themes for Orca featuring seamless-looping H.264 northern lights and silky water ripples, full 79-token UI coverage, syntax…
- [Moth](https://github.com/flymuxdotdev/orca-moth-theme) `flymuxdotdev.moth-theme` - Moth: 10 dark color families (standard and High Contrast), each with a matching terminal palette and filled or outlined file & folder icons.
- [Nem Obsidian](https://github.com/davidkellogg032290-collab/nem-obsidian-orca) `davidkellogg032290-collab.nem-obsidian` - Dark and light themes with syntax, terminals, and file icons.
- [Neo Brutalism](https://github.com/feifeifeimoon/orca-neo-brutalism) `feifeifeimoon.neo-brutalism` - Orca的高对比度Neo Brutalism和波普艺术配色主题：利落的墨色边框，暖纸色和深墨色画布，信号黄边框变体，以及五种鲜艳的信号强调色（黄、薄荷、天蓝、珊瑚、薰衣草），附带…
- [Neon Glass](https://github.com/unz47/neon-glass-theme) `unz47.neon-glass` - Orca的磨砂玻璃主题，深色和浅色，由霓虹粉色强调色点亮。附带匹配的终端配色。
- [Noctis for Orca](https://github.com/brezinben/orca-noctis) `brezinben.noctis` - The eleven Noctis color themes by Liviu Schera, with matching syntax and terminal colors.
- [NodeSource theme](https://github.com/nodesource/nodesource-orca-theme) `nodesource.nodesource-theme` - Orca的NodeSource品牌主题：深色和浅色应用主题，附带匹配的终端配色，以及Source Sans 3和SauceCodePro Nerd Font Mono字体。
- [Nord Midnight](https://github.com/marco-calderon/nord-midnight-orca-theme) `marco-calderon.nord-midnight-theme` - Nord搭配更深、更统一的#1C1E21背景，对眼睛更友好，另附匹配的浅色主题。
- [Oceanic Custom](https://github.com/facundomalgieri/oceanic-orca) `facundomalgieri.oceanic-custom` - 受Oceanic启发的深色主题，带青色点缀。配色与Oceanic Custom的VS Code / Cursor和Warp主题相同。
- [OLED Pair](https://github.com/aamonnaig4/orca-plugins) `aamonnaig4.oled-pair` - 纯黑和纯白主题，附带匹配的终端配色。深色主题原样复制自MIT许可的Orca OLED主题。
- [One Dark Vivid](https://github.com/saltshakerlabs/orca-one-dark-vivid) `saltshakerlabs.one-dark-vivid-theme` - 采用JetBrains的One Dark Vivid高饱和配色的One Dark，提供常规和斜体变体，附带匹配的终端配色。
- [Onyx](https://github.com/yyxxd/orca-theme-onyx) `yyxxd.onyx` - Orca的深色和浅色主题套件：Obsidian和Ember用于深色位，Crystal和Alabaster用于浅色位，每套都配有匹配的终端配色。配色是Obsidian…
- [OpenCode Theme](https://github.com/surferhalo/orcaopencodetheme) `surferhalo.opencode-theme` - OpenCode TUI的New和Classic深色配色，为Orca原生代理聊天调校：琥珀色粗体、绿色行内代码、青色链接和OpenCode的diff配色。
- [Orange Robot](https://github.com/ianluo/orca-orange-robot-theme) `ianluo.orange-robot` - Orange Robot themes in cream and charcoal with a signal orange accent, a bundled IBM Plex Mono family, and matching terminal palettes.
- [OrcaJ](https://github.com/juansarnaude/orcaj) `juansarnaude.orcaj` - Java、Vue 与 JS/TS 代码导航、Java 语义着色和同版本 Git 提交评审，提供 One Dark 与 IDEA 配色。
- [Palenight](https://github.com/mrakofff/orca-palenight-theme-plugin) `mrakofff.palenight-theme` - Material Palenight：深色应用主题，附带匹配的编辑器代码配色和终端配色。
- [Palenight Theme for Orca](https://github.com/vann-dev/orca-palenight-theme) `vann-dev.palenight-theme` - Orca的Material Palenight：Palenight、Palenight Italic、Palenight Operator和Palenight（柔和对比度），附带…
- [Phosphor Amber](https://github.com/antsht/phosphor-amber-orca) `antsht.phosphor-amber` - 受20世纪80年代琥珀色荧光CRT显示器启发的Orca应用和终端主题。
- [Plastic](https://github.com/nivaldomcj/orca-plastic-theme) `nivaldomcj.plastic-theme` - A community port of Will Stone’s Plastic theme and palette for VS Code, including Hadi Alqattan’s Plastic Legacy variant. Both include matching terminal colors.
- [PotiWave](https://github.com/eliomelo/orca-potiwave-theme) `eliomelo.potiwave-theme` - Orca的霓虹合成波主题：近乎纯黑的深色主题和柔和的薰衣草色浅色主题，附带匹配的语法和终端配色。灵感来自SynthWave '84。
- [Primordial Theme](https://github.com/amalhanaja/orca-primordial-theme) `amalhanaja.primordial-theme` - Calm, modern light and dark themes for Orca with soft violet-tinted surfaces and a yellow accent, plus matching terminal palettes.
- [Quiet Pastel](https://github.com/hadisd/quiet-pastel) `hadisd.quiet-pastel` - 两套深色、淡蓝紫色主题，带粉彩点缀和匹配的终端主题：Quiet Pastel Moonlit（更亮）和Quiet Pastel Hush（更暗）。
- [Retro 98](https://github.com/ddoobyddooby/orca-retro-theme) `ddoobyddooby.retro-98-theme` - Orca的90年代复古桌面风格：银色面板、藏青色高亮、青绿色夜间变体、经典蓝底编辑器变体、黑色复古终端和像素风文件图标。
- [Rosé Pine for Orca](https://github.com/thailoc-dev/orca-rose-pine) `thailoc-dev.rose-pine` - 满是天然松木、人造皮草和一丝Soho风情：Rosé Pine、Moon和Dawn应用与终端主题，附带匹配的语法配色。
- [Seasons](https://github.com/sjlee42/seasons) `sjlee42.seasons` - 四套浅色主题，每个季节一套，附带匹配的终端配色。
- [Shades of Purple for Orca](https://github.com/vale-c/orca-shades-of-purple) `vale-c.shades-of-purple` - Shades of Purple及其Super Dark风格，提供Orca的应用、语法和终端主题。
- [Signature Themes & Terminal Presets](https://github.com/gek0v/orca-signature-themes) `gek0v.signature-themes` - 精选的双模式主题（Material 3、Dala、Discord、Dope Security、Raycast、zkPass、Miranda），为Orca附带匹配的ANSI终端配色。
- [Solarized Dark for Orca](https://github.com/inody/orca-solarized-dark-theme) `inody.solarized-dark-theme` - 非官方的Solarized Dark应用和编辑器主题，附带匹配的终端配色。
- [Spacemacs for Orca](https://github.com/suside/spacemacs-orca-theme) `suside.spacemacs-orca-theme` - Orca的经典Spacemacs Dark和Light主题，涵盖应用界面、语法高亮和集成终端。
- [Stillwater](https://github.com/heath0xff/stillwater) `heath0xff.stillwater` - 为Orca界面、代码编辑器和终端打造的安静深色主题，融合了Nord和Dracula。
- [Superset Dark](https://github.com/mattguetta/orca-theme-superset-dark) `mattguetta.superset-dark-theme` - 从Warp导入的暖色深色主题（应用加终端）：背景#151110，强调色橙色#e07850。
- [T3 Code](https://github.com/unisol1020/orca-t3code-theme) `unisol1020.t3code-theme` - Orca版T3 Code原装外观：纯黑深色和锌灰浅色应用主题、Pierre代码配色，以及匹配的终端配色。
- [T3 Ocean for Orca](https://github.com/jason-shen2/t3-ocean-for-orca) `jason-shen2.t3-ocean-light` - T3 Code Ocean浅色和深色应用主题在Orca上的非官方移植版。
- [Vesper for Orca](https://github.com/renanleonel/vesper-orca) `renanleonel.vesper-theme` - Rauno Freiberg的Vesper的非官方移植版：带薄荷和橙色点缀的黑色主题，附带匹配的代码和终端配色。
- [Vesper++](https://github.com/arshvinw5/vesper-orca-theme) `arshvinw5.vesper-pp-theme` - Orca版Vesper++：近黑底色上的暖桃色与薄荷色，移植自Vesper++ VS Code主题（基于raunofreiberg的Vesper）。
- [Void Glow](https://github.com/duck1eee/void-glow) `duck1eee.void-glow` - 近乎纯黑的深空主题，配有逼真的星空和漂移的宇宙尘埃壁纸，另有纯OLED黑色变体。要看到壁纸，请把“背景不透明度”设为低于1，并关闭“减少视觉效果”。
- [Win 2000 Sky](https://github.com/hexmyn/orca-win-2000-theme) `hexmyn.service-pack-sky` - 受Windows 2000启发的浅色主题，带天蓝色标签页、暖灰色面板、经典编辑器配色和午夜蓝控制台。
- [Xclas721-theme](https://github.com/xclas721/xclas721-theme) `xclas721.xclas721-theme` - 深青色应用主题，附带匹配的代码和终端配色。
- [Xcode Dark](https://github.com/sooster910/orca-xcode-dark) `sooster910.xcode-theme` - Xcode Dark app, editor, and terminal theme for Orca
- [Yotei](https://github.com/bzenky/yotei-orca) `bzenky.yotei-theme` - 灵感来自黎明时紫红色天空的深色主题。包含Yotei、Yotei Midnight和Yotei Dawn，附带匹配的语法和终端配色。
- [Zinc](https://github.com/monarchmaisuriya/zinc-orca-theme) `monarchmaisuriya.zinc` - 把Paseo的中性Zinc深色配色适配到Orca，附带匹配的编辑器和终端配色。

**[⬆ 回到目录](#目录)**

## 终端主题

- [Solarized Terminal](https://github.com/stablyai/orca-plugins/tree/main/plugins/solarized-terminal) 🏅 `stablyai.orca-solarized-terminal` - 为Orca打包的Solarized Dark终端配色。
- [Agent ANSI Palettes](https://github.com/arthurlaucs/agent-ansi-palettes) `arthurlaucs.agent-ansi-palettes` - 为只使用ANSI主题的编码代理调校的终端配色，例如深色或浅色模式下的Claude Code（仅ANSI颜色）。
- [Doki Dark Terminal Themes 1](https://github.com/shelmecha/doki-orca-dark-1) `shelmecha.doki-terminal-dark-1` - 受Doki Theme、termcn等配色项目启发的终端配色主题。完整致谢见README。
- [Doki Dark Terminal Themes 2](https://github.com/shelmecha/doki-orca-dark-2) `shelmecha.doki-terminal-dark-2` - 受Doki Theme、termcn等配色项目启发的终端配色主题。完整致谢见README。
- [Doki Light Terminal Themes](https://github.com/shelmecha/doki-orca-light) `shelmecha.doki-terminal-light` - 受Doki Theme、termcn等配色项目启发的终端配色主题。完整致谢见README。

**[⬆ 回到目录](#目录)**

## 图标主题

- [Material Icon Theme for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/material-icons) 🏅 `stablyai.orca-material-icons` - 彩色Material文件图标，覆盖约450种文件类型和文件名，并提供适配浅色主题的变体。
- [Orca Minimal Icons](https://github.com/stablyai/orca-plugins/tree/main/plugins/minimal-icons) 🏅 `stablyai.orca-minimal-icons` - 紧凑、以单色为主的图标主题，覆盖常见源文件、C++、汇编和编译后的二进制文件。
- [Monospace Icons](https://github.com/faisalmuhammad/orca-monospace-icons) ★11 `faisalmuhammad.monospace-icons` - Orca的等宽风格文件图标，覆盖编程语言、文档、图片、数据文件和配置文件。
- [Media Viewer](https://github.com/sergei-popov/orca-media-viewer) ★3 `sergei-popov.media-viewer` - Orca编辑器标签页里的媒体播放器：播放Orca无法显示的.mkv、.avi、.mka和.weba（AVI在标签页内离线转换），并为.mp4、.mov、.webm、.mp3、.f…
- [Catppuccin Icons](https://github.com/vincentferniot/catppuccin-orca-icons) `vincentferniot.catppuccin-icons` - 舒缓的粉彩文件和文件夹图标，提供Catppuccin Latte（浅色）和Mocha（深色）。
- [Im Material File Icons](https://github.com/im-adarsh/orca) `im-adarsh.im-material-icons` - Material file icons with shared assets and distinct light/dark mappings.
- [Im Studio File Icons](https://github.com/im-adarsh/orca) `im-adarsh.jetbrains-icons` - Pinned Apache-licensed JetBrains New UI and Classic file icons, with light/dark choices and clearly identified original fallbacks.
- [JetBrains Icons](https://github.com/arookieofc/jetbrains-icons) `arookieofc.jetbrains-icons` - JetBrains文件和文件夹图标的非官方移植版，适用于浅色和深色主题。
- [JetBrains Icons Universal](https://github.com/undevun/orca-jetbrains-icons) `undevun.jetbrains-icons` - An unofficial pack of JetBrains New UI file and folder icons, not made or supported by JetBrains. One set of icons reads well in both light and dark themes…
- [Symbols](https://github.com/vectorflight/symbols-orca-icon-theme) `vectorflight.symbols-icons` - Miguel Solorio设计的Symbols文件图标主题，从VS Code移植到Orca。
- [Unfancy file icons](https://github.com/alexesprit/orca-unfancy-file-icons) `alexesprit.unfancy-file-icons` - 采用Octicons、Codicons和Lucide的通用分类文件图标，一套均衡配色同时适配浅色和深色背景。
- [VS Code Icons](https://github.com/heibaige123/orca-vscode-icons) `heibaige123.vscode-icons` - Orca文件树的VS Code Icons：300种扩展名、131个特殊文件名和55个文件夹名，带展开文件夹的变体，提供深色和浅色两种风格。

**[⬆ 回到目录](#目录)**

## 编程语言支持与语法高亮

- [ArkTS Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/arkts) 🏅 `stablyai.orca-arkts` - Syntax highlighting, comment toggling and bracket matching for ArkTS (.ets, .d.ets) files.
- [Erlang Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/erlang) 🏅 `stablyai.orca-erlang` - 为Erlang源文件、头文件和escript提供语法高亮、注释切换和括号匹配。
- [Gleam Language](https://github.com/stablyai/orca-plugins/tree/main/plugins/gleam) 🏅 `stablyai.orca-gleam` - 为Gleam文件提供语法高亮、注释切换和括号匹配。
- [Godot Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/godot) 🏅 `stablyai.orca-godot` - 为GDScript、Godot资源和着色器提供语法高亮。
- [Haskell Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/haskell) 🏅 `stablyai.orca-haskell` - 为Haskell、Literate Haskell和Cabal文件提供语法高亮。
- [HTTP Request Files](https://github.com/stablyai/orca-plugins/tree/main/plugins/http) 🏅 `stablyai.orca-http` - 为.http和.rest请求文件提供语法高亮，包括JSON请求体。
- [Jinja Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/jinja) 🏅 `stablyai.orca-jinja` - Syntax highlighting for Jinja templates (.j2, .jinja, .jinja2) and HTML Jinja templates (.html.j2, .html.jinja, .html.jinja2).
- [JSP Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/jsp) 🏅 `stablyai.orca-jsp` - JavaServer Pages高亮：脚本片段、表达式、指令、JSTL标签，以及HTML中的EL。
- [Julia Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/julia) 🏅 `stablyai.orca-julia` - 完整的Julia .jl文件高亮：宏、字符串插值、类型和文档字符串。
- [LaTeX Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/latex) 🏅 `stablyai.orca-latex` - 为LaTeX文档和宏包提供语法高亮。
- [MATLAB Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/matlab) 🏅 `stablyai.orca-matlab` - 为MATLAB .m文件提供语法高亮、注释切换和括号匹配。
- [Nix Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/nix) 🏅 `stablyai.orca-nix` - 为Nix文件提供语法高亮和编辑器配置。
- [OCaml Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/ocaml) 🏅 `stablyai.orca-ocaml` - 为OCaml实现文件、接口文件和MLX文件提供语法高亮。
- [Odin Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/odin) 🏅 `stablyai.orca-odin` - Syntax highlighting, comment toggling and bracket matching for Odin (.odin) files.
- [Prisma Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/prisma) 🏅 `stablyai.orca-prisma` - 面向.prisma schema文件的Prisma高亮：块关键字、模型名、标量类型、属性和内置函数。
- [QML Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/qml) 🏅 `stablyai.orca-qml` - 为Qt QML文件和qmldir模块文件提供语法高亮。
- [Systemd Unit Files](https://github.com/stablyai/orca-plugins/tree/main/plugins/systemd) 🏅 `stablyai.orca-systemd` - 为systemd单元文件和Podman Quadlet文件提供语法高亮。
- [Taxi Timesheets Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/taxi) 🏅 `stablyai.orca-taxi` - 为Taxi工时表（.tks）文件提供语法高亮。
- [VCL Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/vcl) 🏅 `stablyai.orca-vcl` - 为Varnish和Fastly VCL文件提供语法高亮。
- [VHDL Syntax](https://github.com/stablyai/orca-plugins/tree/main/plugins/vhdl) 🏅 `stablyai.orca-vhdl` - 为VHDL设计文件和测试平台文件提供语法高亮。
- [Elixir Language](https://github.com/hongsw/orca-elixir) ★2 `hongsw.elixir` - Syntax highlighting for Elixir, EEx and HEEx (Phoenix) files, plus starter templates for a module, a GenServer, an ExUnit test and a HEEx component.
- [Jsonnet Syntax](https://github.com/mars-crater/orca-jsonnet-syntax) ★2 `mars-crater.jsonnet-syntax` - 为Jsonnet和Libsonnet文件提供语法高亮、注释切换和括号匹配。
- [Nushell](https://github.com/christianlemer/orca-nushell-syntax) ★2 `christianlemer.nushell-syntax` - 为Nushell脚本（.nu）和数据文件（.nuon）提供语法高亮、注释切换和括号匹配。
- [C/C++ & CMake Kit](https://github.com/be0hhh/orca-cpp-kit) ★1 `be0hhh.cpp-kit` - C++内联/模板和模块语法的原生风格配色，以及CMake脚本和CMake缓存高亮。
- [HCL](https://github.com/jxd-ltd/orca-hcl) ★1 `jxd-ltd.hcl` - Syntax highlighting for Terraform and OpenTofu files, and for plain HCL, using HashiCorp's grammars.
- [Rails Syntax](https://github.com/ddantran/orca-rails-syntax) ★1 `ddantran.rails-syntax` - 面向Rails的Ruby和ERB语法高亮，使用Ruby LSP VS Code扩展的语法文件。
- [Textile](https://github.com/ruchkung/orca-textile) ★1 `ruchkung.textile` - 为Textile文件提供语法高亮和格式化预览。
- [1C (BSL) Syntax](https://github.com/1c-syntax/orca-language-1c-bsl) `1c-syntax.language-1c-bsl` - Syntax highlighting for 1C:Enterprise 8 (BSL), OneScript and 1C query language files.
- [C# Syntax](https://github.com/gaoshang212/orca-csharp) `gaoshang212.csharp` - 为C#文件提供语法高亮、注释切换和括号配对。
- [Carve Preview](https://github.com/markup-carve/orca-carve) `markup-carve.carve-preview` - Adds a Preview view to Carve (.crv) files: the rendered document, updated as you type, with the standard Carve extensions.
- [CFML](https://github.com/cfmleditor/orca-cfml) `cfmleditor.cfml` - ColdFusion（CFML）高亮，覆盖标签模板、脚本组件和.cfs文件，并支持嵌入的CSS、JavaScript和SQL。
- [D](https://github.com/ernlel/orca-d-syntax) `ernlel.d-syntax` - D编程语言的语法高亮：.d和.di文件，支持属性、模板语法、字符串插值和嵌套注释。
- [DBML](https://github.com/brian-rey-development/orca-dbml) `brian-rey-development.dbml` - 把DBML schema变成实时ER图：高亮、诊断和补全，代码与图表分栏视图，以及PNG或SVG导出。
- [Dbt SQL](https://github.com/maximeberetvas/orca-dbt-syntax) `maximeberetvas.dbt-syntax` - 为dbt SQL模型（Analytics SQL加Jinja2）提供语法高亮。
- [Dbt SQL](https://github.com/mberetvas/orca-dbt-syntax) `mberetvas.dbt-syntax` - Unofficial community syntax highlighting for dbt SQL models (Analytics SQL + Jinja2). Not affiliated with dbt Labs.
- [Dbt Syntax Highlighting](https://github.com/danisoronellas/orca-dbt-syntax-highlighting) `danisoronellas.dbt-syntax` - Highlighting for dbt: SQL with Jinja for 11 warehouses, and YAML with Jinja (dbt property files, dbt_project.yml, profiles.yml). Also Databricks metric views.…
- [Fizz](https://github.com/karazum/orca-fizz-syntax) `karazum.fizz-syntax` - 为Buffalo pop的Fizz迁移文件（.fizz）提供语法高亮，sql(...)调用中的SQL同样支持。
- [Fountain](https://github.com/davidtaboas/orca-fountain-plugin) `davidtaboas.fountain` - Fountain剧本支持：完整语法高亮，剧本视图可按打印页阅读剧本，或在输入时按剧本格式书写，另有页数和角色统计，以及新建剧本模板。
- [Gherkin](https://github.com/j7-dev/orca-gherkin-syntax) `j7-dev.gherkin-syntax` - 为Gherkin（.feature）文件提供语法高亮，支持英文和中文关键字。
- [Go Syntax](https://github.com/saltshakerlabs/orca-go-syntax) `saltshakerlabs.go-syntax` - 丰富的Go高亮：类型、函数、参数、字段和常量各有各的颜色。同时高亮go.mod和go.work。
- [HarmonyOS ArkTS](https://github.com/charleypeng/orca-arkts) `charleypeng.arkts` - Bring HarmonyOS ArkTS to life in Orca with syntax highlighting for .ets files, including decorators, struct declarations, and TypeScript syntax.
- [Jinja Syntax](https://github.com/alvarovegaromero/orca-jinja-syntax) `alvarovegaromero.jinja-syntax` - Jinja和Jinja2模板高亮（.j2、.jinja、.jinja2），使用VS Code的Better Jinja语法：HTML模板中的HTML、CSS和JavaScript…
- [Jupyter Notebook](https://github.com/timdinh/orca-jupyter-notebook-plugin) `timdinh.jupyter-notebook` - Jupyter Notebook (.ipynb) custom cell editor and syntax highlighting for Orca.
- [Laravel Blade Syntax](https://github.com/flpcovre/orca-blade-syntax) `flpcovre.blade-syntax` - Laravel Blade高亮（.blade.php），支持PHP、HTML、CSS、JavaScript和SQL。
- [Liquid Syntax](https://github.com/ivo922/liquid-syntax) `ivo922.liquid-syntax` - 为.liquid文件提供Shopify Liquid高亮，文件内的HTML、CSS、JavaScript和{% schema %} JSON同样支持。
- [Luau Syntax](https://github.com/kianxm/orca-luau) `kianxm.luau-syntax` - 为.luau和.lua文件提供Luau高亮：类型注解、泛型、字符串插值、属性和Roblox标准库。
- [Make](https://github.com/karazum/orca-make-syntax) `karazum.make-syntax` - 为GNU Makefile（Makefile、GNUmakefile、*.mk、*.make、*.mak）提供语法高亮，配方中的shell同样高亮。
- [PHP Syntax](https://github.com/4bdullatif/orca-php-syntax) `4bdullatif.php-syntax` - PHP高亮，同时覆盖其周围和内部嵌入的HTML、CSS、JavaScript和SQL，使用VS Code的语法文件。
- [Python Rich Syntax](https://github.com/nagell/python-rich-syntax) `nagell.python-rich-syntax` - Full Python highlighting from VS Code's MagicPython grammar: functions, calls, parameters, attributes, self, decorators, f-strings and docstrings each get…
- [RDF, OWL & SPARQL Syntax](https://github.com/kimrotti/orca-rdf-syntax) `kimrotti.rdf-syntax` - Syntax highlighting for Turtle, TriG, N-Triples, N-Quads, Notation3, SPARQL, RDF/XML and OWL (RDF/XML, Functional and Manchester syntax).
- [Rego Syntax](https://github.com/royklo/orca-rego) `royklo.rego-syntax` - 为Open Policy Agent Rego（.rego）文件提供语法高亮。
- [Rhai Syntax](https://github.com/thirstydevil/rhai-syntax) `thirstydevil.rhai-syntax` - Rhai语法高亮，为Orca改编自rhaiscript/sublime-rhai。
- [SQL & Dataform SQLX Syntax](https://github.com/pereiraemerson-afk/orca-sql-syntax) `pereiraemerson-afk.sql-syntax` - 为SQL（ANSI、PostgreSQL、T-SQL、PL/SQL、MySQL、BigQuery）和Dataform .sqlx文件提供语法高亮。
- [Stata Syntax](https://github.com/emraher/orca-stata-syntax) `emraher.stata-syntax` - Syntax highlighting, comment toggling and bracket matching for Stata do-files and ado-files.
- [Svelte Syntax](https://github.com/gzimbron/svelte-syntax-orca) `gzimbron.svelte-syntax` - 为Svelte组件（.svelte）提供独立完整的语法高亮。
- [Vue.js Syntax](https://github.com/gzimbron/vuejs-lang-orca) `gzimbron.vuejs-lang` - 为Vue单文件组件（.vue）提供独立完整的语法高亮。

**[⬆ 回到目录](#目录)**

## 界面语言包

- [Русский язык](https://github.com/kvdecvlt/orca-russian-language) ★3 `kvdecvlt.russian-language` - Полная русская локализация интерфейса Orca.
- [Українська](https://github.com/olegoliyar-cmd/orca-ukrainian) ★3 `olegoliyar-cmd.oliyar-uk` - 乌克兰语的Orca界面：完整翻译Orca 1.4.282的字符串（26125个键）。
- [Italiano](https://github.com/ebbop/orca-italiano) ★1 `ebbop.italiano` - JAI Studio · 在你的语言中使用Orca的工作区、代理和设置。23959条文本全部覆盖（100%），与Orca 1.4.287对齐。社区包，非官方。
- [Tiếng Việt cho Orca](https://github.com/dohaidang/orca-vietnamese-plugin) ★1 `dohaidang.vietnamese` - 用越南语使用Orca：AI聊天、设置、Git、SSH和各种工作工具。社区语言包，不运行代码，也不需要任何访问权限。
- [繁體中文（台灣）完整修補](https://github.com/ainlee/orca_zh-hant) ★1 `ainlee.zh-hant-full-patch` - 以完整 zh-Hant catalog 提供 Orca 繁體中文（台灣）介面翻譯，作為 plugin 語系安裝（不修改內建語系檔）。
- [Bahasa Indonesia](https://github.com/vann-dev/orca-indonesian-plugin) `vann-dev.indonesian` - 印度尼西亚语的Orca界面。
- [Galician Language Pack (Galego)](https://github.com/galician-translators/orca-galician-language-pack) `galician-translators.galician-language-pack` - Complete Galician (gl) UI translation for Orca, following Proxecto Trasno and Real Academia Galega (RAG) conventions.
- [Italiano](https://github.com/matteoeusebi/orca-italiano) `matteoeusebi.italiano` - 意大利语的Orca界面：完整翻译并使用统一术语表，与Orca 1.4.287对齐。社区包，非官方。
- [Polski](https://github.com/eszetael/orca-polski) `eszetael.polski` - Orca界面的波兰语翻译，适配1.4.263版本（100%覆盖）。社区包（Eszetael_Lab）。
- [Thai Language Pack (ภาษาไทย)](https://github.com/ohthanasak/orca-thai-language-pack) `ohthanasak.thai-language-pack` - Thai (th) UI translation for Orca: 100% of translatable strings at Orca 1.4.309. Dates show in the Buddhist calendar (พ.ศ.).
- [Tiếng Việt cho Orca](https://github.com/miinwan/orca-vietnamese) `miinwan.vietnamese` - Gói giao diện tiếng Việt cho Orca.
- [Ukrainian language pack](https://github.com/mancunianez/orca-ukrainian) `mancunianez.ukrainian` - 把Orca界面翻译成乌克兰语。
- [Vietnamese for Orca](https://github.com/longnm2704/orca-language-pack-vi) `longnm2704.vietnamese` - Trải nghiệm Orca bằng tiếng Việt, thuật ngữ lập trình vẫn giữ nguyên tiếng Anh. ✨ Dịch trọn vẹn hơn 25.000 chuỗi giao diện, văn phong tự nhiên dành cho…
- [日本語（補完）](https://github.com/x-taqu/orca-japanese) `x-taqu.japanese` - 以日语显示Orca界面。用DeepL机器翻译补足内置日语翻译中缺少的文案，属于非官方的社区翻译。
- [简体中文](https://github.com/jiaonang/orca-chinese) `jiaonang.zh-cn` - 完整的简体中文界面语言包：补全 Orca 内置中文缺失的条目，并统一 agent、tab 等术语的译法。

**[⬆ 回到目录](#目录)**

## 工作区虚拟机配方

- [Multipass VM Recipes](https://github.com/stablyai/orca-plugins/tree/main/plugins/multipass-recipes) 🏅 `stablyai.orca-multipass-recipes` - 经过审阅的入门生命周期方案，用于一次性Multipass工作区。
- [Docker VM](https://github.com/jargez/orca-recipes) ★7 `jargez.docker-vm` - 隔离的开发环境：每个Orca工作区运行在你机器上各自的Docker容器里，工具链、依赖和代理的工作不会在宿主机留下痕迹。针对单个仓库的细粒度git令牌，无特权容器，内部使用无ro…
- [Fly.io Sprites](https://github.com/superfly/orca-sprites) ★5 `superfly.sprites` - 让每个Orca工作区运行在各自的Sprite里，即Fly.io的持久Linux虚拟机。在“运行位置 > 每工作区环境”下添加Sprites。
- [BoxCompute VMs](https://github.com/boxcompute/orca-plugin) ★1 `boxcompute.vm` - 让每个Orca工作区运行在各自的BoxCompute云虚拟机上，预装Claude Code和Codex。在“运行位置”下选择BoxCompute VM。
- [Lima VM Recipes](https://github.com/cemalkilic/lima-orca-vm-recipes) ★1 `cemalkilic.lima-recipes` - 一次性Lima虚拟机工作区：用limactl创建、挂起、恢复和销毁。
- [Upstash Box](https://github.com/upstash/box-orca-plugin) ★1 `upstash.upstash-box` - 实验性。让每个Orca工作区运行在各自的Upstash Box里，通过SSH连接。
- [Anona Compute](https://github.com/anonalabs/anona-compute-orca) `anonalabs.anona-compute` - 让每个Orca工作区运行在各自独立的Anona Compute沙箱里：一台一次性的云端microVM，工作区休眠时暂停，工作区删除时一并删除。
- [Instabox](https://github.com/insforge/orca-instabox-plugin) `insforge.instabox` - 让每个Orca工作区运行在各自的Instabox云机器上：随工作区创建，休眠时暂停，随之删除。
- [Microsandbox workspaces](https://github.com/hijiri-sec/microsandbox-workspaces) `hijiri-sec.microsandbox-workspaces` - 让每个Orca工作区运行在各自的microsandbox microVM里：独立内核、独立Docker Engine、默认拒绝的网络。宿主机无需安装Docker。
- [Prized Sandbox](https://github.com/prized-dev/orca-prized-plugin) `prized-dev.prized-sandbox` - 让每个Orca工作区运行在各自的Prized沙箱里，通过SSH连接。工作区休眠时，沙箱会连同内存和文件一起暂停，所以其中的tmux会话在你唤醒时会继续运行。
- [Runzivo Sandboxes](https://github.com/runzivo/rzv-orca-plugin) `runzivo.runzivo-sandboxes` - 让每个Orca工作区运行在各自的Runzivo Firecracker microVM里，通过SSH和短期证书连接。按你的Runzivo工作区额度折算的分钟数计费。

**[⬆ 回到目录](#目录)**

## 游戏与娱乐

- [Orca Runner](https://github.com/stablyai/orca-plugins/tree/main/plugins/orca-runner) 🏅 `stablyai.orca-runner` - Orca侧边栏里的离线无尽跑酷游戏，主角是一只黑白小虎鲸。
- [Sidequest - Quick Games in Orca](https://github.com/faisalmuhammad/orca-sidequest) ★14 `faisalmuhammad.sidequest` - 在代理工作时用快节奏小游戏放松一下。一个紧凑的侧边栏，保存进度，并留有加入更多游戏的空间。
- [Vinus Arcade](https://github.com/javiervinus/vinus-arcade-orca) ★2 `javiervinus.vinus-arcade` - 在代理之间等待时玩的像素风游戏，场景是属于你的办公室：你的项目挂在墙上，你的代理坐在工位上，需要你时会叫你，全球排行榜为本周最佳成绩加冕。Blip是第一款游戏，更多游戏即将推出。…
- [DnB! Drop and Boom](https://github.com/thanut-suw-work/orca-dnb-plugin) `thanut-suw-work.dnb-drop-and-boom` - DnB!：Drop and Boom!落块益智游戏，可在Orca侧边栏离线游玩。
- [Orcatopia](https://github.com/tienne/orcatopia) `tienne.landmark-island` - 任务间隙的休闲造岛游戏。通过新建worktree赚取门票，收集世界地标，并装饰陆地、河流和海洋。
- [SnakAI](https://github.com/gentilfp/orca-snakai) `gentilfp.snakai` - Orca面板里的像素风贪吃蛇。在海洋里游动，抓取编码代理，躲开bug。

**[⬆ 回到目录](#目录)**

## 相关资源

- [stablyai/orca](https://github.com/stablyai/orca)：Orca 本体。
- [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins)：官方插件目录，附贡献指南和审核规则。
- [stablyai/orca-community-plugins](https://github.com/stablyai/orca-community-plugins)：自动生成的社区插件目录。
- [提交你的插件](https://onorca.dev/plugins/add/)：如何进入社区插件目录（给仓库加上 GitHub 话题 `orca-plugin` 并打版本标签）。
- `orca skills get orca-plugin-authoring`：Orca 自带的插件开发指南，涵盖模板、`orca plugin create`、`dev watch`、`check`、`test` 和发布。

## 参与贡献

欢迎提交 PR，在对应分类下加一行，格式为 `- [名称](链接) - 一句话说明`。插件需要是公开仓库、有版本标签，并能通过 `orca plugin validate`。被官方或社区目录因安全原因下架的插件，本列表也会同步移除。

本列表部分内容由上述两份公开目录自动生成，再经人工整理。中文版的插件说明保存在 `i18n/zh-CN.json`，欢迎修正译文。

## 许可证

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)
