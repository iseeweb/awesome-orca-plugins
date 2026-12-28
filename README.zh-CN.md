# Awesome Orca Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[English](README.md) | **简体中文**

> [Orca](https://github.com/stablyai/orca)（Stably 出品的 AI 编程代理开发环境）的插件、主题与资源精选列表。

Orca 从 1.4 版起支持插件：界面主题、终端主题、图标主题、语法高亮、界面语言包、自定义编辑器、侧边栏面板、命令，以及响应代理事件的后台程序。本列表收录了通过 Orca 插件目录检查的 **1697 个插件**（官方50个、社区1647个），按用途分类，每类按 GitHub star 数排序。

本页只列每类的精选：GitHub star 数最高的8个（不足8个的分类全部列出），另加人工推荐。**[查看全部1697个插件的完整列表 →](ALL.zh-CN.md)**

*最后更新：2026-12-28。本列表与 Stably 公司无隶属关系。* 注意：这里说的是 Stably 的 Orca，不是笔记软件 [Orca Note](https://github.com/sethyuan/awesome-orcanote)、3D 打印切片软件 OrcaSlicer，也不是 GNOME 的 Orca 读屏软件。插件说明由英文原文翻译，以插件仓库原文为准。

## 目录

- [快速上手](#快速上手)
- [代理监控与编排](#代理监控与编排) (8 / 234)
- [用量、额度与账号](#用量额度与账号) (8 / 216)
- [Git、PR 与代码评审](#gitpr-与代码评审) (8 / 229)
- [任务、工单与项目管理](#任务工单与项目管理) (8 / 113)
- [提示词、技能与 MCP](#提示词技能与-mcp) (8 / 77)
- [数据库、API 与数据](#数据库api-与数据) (8 / 59)
- [预览、文档与图表](#预览文档与图表) (8 / 100)
- [系统、终端与运行环境](#系统终端与运行环境) (8 / 70)
- [通知与第三方集成](#通知与第三方集成) (8 / 24)
- [其他工具](#其他工具) (8 / 270)
- [自定义编辑器](#自定义编辑器) (5)
- [界面主题](#界面主题) (8 / 181)
- [终端主题](#终端主题) (5)
- [图标主题](#图标主题) (8 / 16)
- [编程语言支持与语法高亮](#编程语言支持与语法高亮) (8 / 58)
- [界面语言包](#界面语言包) (8 / 13)
- [工作区虚拟机配方](#工作区虚拟机配方) (8 / 19)
- [游戏与娱乐](#游戏与娱乐) (8)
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

- [Grok Bot (Unofficial)](https://github.com/woyun520/orca-mira-plugins) ★56 `woyun520.grok-bot-direct` - Unofficial community plugin (not affiliated with Grok, xAI, or Cursor). Dual-engine (grok-bot-sdk direct + GBA fallback) sidebar panel, full-width workbench…
- [ChatStamp](https://github.com/iosrxwy/chatstamp) ★24 `iosrxwy.chatstamp` - Orca 里各个代理的会话结束时，把标题收成 MMDD｜类型｜主题。
- [Podpost](https://github.com/evoverse-lab/podpost) ★23 `evoverse-lab.podpost` - Hand off context cards to teammates, Bots, and coding agents inside Orca. Follow their replies in one self-hosted team workspace.
- [Agent Inbox](https://github.com/felix-lj-ct/orca-agent-inbox) ★21 `felix-lj-ct.agent-inbox` - 你的代理和脚本在等你处理的事项，集中在一个侧边栏面板里：它们在看板上搁置的工作区及原因，以及它们发来的消息。它们会在你工作流中需要你的节点调用同一个CLI。
- [OwlGate](https://github.com/matrix7095/owlgate) ★17 `matrix7095.owlgate` - You set the direction, agents make the improvements. OwlGate reviews each plan before coding, then has another agent review the code. For Claude Code, Codex…
- [Agent Deck for Orca](https://github.com/1am/orca-agent-deck) ★13 `1am.agent-deck` - 一眼看出哪个Orca代理需要你。每个窗格对应一个Stream Deck按键，显示其状态，按下即可聚焦该窗格。
- [Office Tycoon for Orca](https://github.com/palulabs/orca-tycoon) ★13 `palulabs.office-tycoon` - 你Orca主机上的每个代理，都是大亨经营风格办公室里的一个像素小员工。
- [WeChat ClawBot](https://github.com/lukechu88/orca-weixin) ★12 `lukechu88.weixin-clawbot` - 把微信ClawBot（腾讯官方iLink协议）直接连接到你本地的Orca机器人：扫码登录、多机器人路由，以及零云中转的媒体传输。

[→ 本类全部234个](ALL.zh-CN.md#代理监控与编排)

**[⬆ 回到目录](#目录)**

## 用量、额度与账号

- [Fleet Monitor](https://github.com/mswdev/orca-fleet-monitor) ★324 `mswdev.fleet-monitor` - Orca的系统监控：显示本机和所有已配对远程服务器的实时CPU使用率、每核负载和内存使用情况（RAM、swap、内存压力）。就像为你所有机器准备的活动监视器或任务管理器：性能监控…
- [CodeRabbit](https://github.com/coderabbitai/skills) ★271 `coderabbitai.coderabbit` - Ask your Orca agents about CodeRabbit pull request reviews, account details and usage through hosted MCP.
- [LLM Router for Orca](https://github.com/addisflava/orca-llm-router) ★19 `addisflava.llm-router` - 在Orca里集中使用你所有的订阅和API额度，让任何提供商、任何编码套餐都能用在任何代理上，无需离开Orca。功能包括：多密钥凭据池与平滑加权轮换、优先级分层、把不同提供商路由到…
- [Pitwall](https://github.com/sonthh/orca-pitwall) ★16 `sonthh.pitwall` - 为你的编码代理打造的实时维修站：在Orca右侧边栏显示上下文、成本、子代理和每次工具调用。只读，本地运行，不联网。
- [Claude Accounts](https://github.com/baroned1707/orca-claude-accounts) ★15 `baroned1707.claude-accounts` - 添加、标注、更新、删除和切换Claude Code账号（一年有效期的`claude setup-token`令牌保存在系统密钥存储中），带令牌检查和各账号用量。侧边栏面板可用于桌…
- [Bot Metrics: Token Usage and Cost](https://github.com/ngoclinh93qt/orca-bot-metrics) ★13 `ngoclinh93qt.bot-metrics` - 查看你代理的令牌花到了哪里：启动上下文、工具输出、重复读取，以及没找到活干的运行，按机器人、工位、PR和运行统计，并可回放每一次模型调用。读取本机上的Claude…
- [Agent Pool & Test Queue](https://github.com/victorstochero/orca-agent-pool) ★9 `victorstochero.agent-pool` - 按各账号剩余的额度，把代理工作分摊到你的Claude、Codex和其他账号上，并让所有测试走同一个全机器范围的队列，避免并行worktree让机器过载或共用测试数据库。
- [The Lobby](https://github.com/lilykos/orca-the-lobby) ★9 `lilykos.the-lobby` - 在一个实时视图里查看每个worktree里的每个代理：每个项目一个房间里的像素人物，谁需要你或似乎卡住了，谁启动了谁的组织架构图，以及每个代理的上下文和令牌。一切都在你的机器上读…

[→ 本类全部216个](ALL.zh-CN.md#用量额度与账号)

**[⬆ 回到目录](#目录)**

## Git、PR 与代码评审

- [Fresh File Explorer](https://github.com/frehu/vscode-fresh-file-explorer) ★184 `frehu.fresh-file-explorer` - What changed lately, across every git repository in your workspace folder: files changed since any ref or in the last hours or days, with diffs and each…
- [Git Graph Plus](https://github.com/the0807/git-graph-plus) ★144 `the0807.git-graph-plus` - A modern, full-featured Git GUI: commit graph, branches, diffs, interactive rebase and more
- [Regia](https://github.com/cryptosecco/orca-regia-plugin) ★57 `cryptosecco.regia` - 你的Orca机器人的控制室：哪些在等你、队列、谁在做什么，以及工作如何从机器人流向PR。可选的状态文件可加入上下文窗口使用情况。只读，除非你选择一个机器人来接收你点击的回答。已配…
- [Bot Factory: AI Agent Team](https://github.com/ngoclinh93qt/orca-bot-factory) ★37 `ngoclinh93qt.bot-factory` - Set up and run a team of AI coding agents that build, review, test and ship your app from GitHub issues. One panel installs the factory into a repository,…
- [Legion](https://github.com/elourenco/legion-orca-bots) ★34 `elourenco.legion` - Uma equipe de agentes de IA que combina o resultado com você, prova o que entregou e acompanha o PR até o merge. Você aprova o plano e a publicação no Orca.
- [Git Control](https://github.com/satangbudsai/orca-git-extension) ★20 `satangbudsai.git-control` - Orca里带AI的Git客户端：提交图、提交、带并排冲突解决器的合并、交互式rebase、stash和worktree；GitHub、GitLab和Bitbucket…
- [DB Studio](https://github.com/oscarbotteri/orca-db-studio) ★18 `oscarbotteri.db-studio` - 在Orca里浏览和查询PostgreSQL、MySQL/MariaDB和SQLite。读取每个worktree的.env来提供其数据库。
- [Enhance Prompt](https://github.com/cattfan/orca-enhance-prompt) ★16 `cattfan.enhance-prompt` - 把粗略的想法变成感知项目的提示词，交给你的编码代理：5个上下文层级（规则、技术栈、git、相关代码），多模型带回退，历史记录，并可直接发送到代理终端。

[→ 本类全部229个](ALL.zh-CN.md#gitpr-与代码评审)

**[⬆ 回到目录](#目录)**

## 任务、工单与项目管理

- [Ensemble](https://github.com/duegin/orca-ensemble) ★158 `duegin.ensemble` - 让一支代理团队处理一个请求：由负责人接收需求，配有共享任务看板、计划批准、消息和文件认领（团队模式），或把工作拆给相互隔离的成员（委派模式）。每个角色运行在各自的代理CLI和模型…
- [Beads Board](https://github.com/roflochinsky/beads-orca) ★38 `roflochinsky.beads` - 为本地和明确映射的SSH工作区提供Beads看板、交接预览、文档和个人历史。
- [任务看板](https://github.com/dadadedahuamao/orca-tasks) ★7 `dadadedahuamao.task-center` - Orca Tasks（orca-tasks）：把多个项目的任务交给 Agent 执行，在一块看板上查看进度、处理提问并验收结果。
- [MCP Bridge for Orca](https://github.com/nyrest/orca-mcp-plugin) ★6 `nyrest.mcp-bridge` - Start coding tasks, check progress and read results from ChatGPT or another MCP client.
- [Todo Kanso](https://github.com/0xskars/todo-kanso) ★6 `0xskars.todo-kanso` - Orca的待办清单和看板，支持项目、标签、优先级、Markdown笔记，以及可交给编码代理的任务。
- [ToDos Board](https://github.com/uttam-gelot/orca-todos) ★5 `uttam-gelot.todos` - 个人待办：自定义状态、标签、优先级、带提醒的截止日期、项目、Markdown笔记、列表和看板视图，并可从待办启动编码代理。
- [BMAD Tickets Viewer](https://github.com/ivanscm/bmad-tickets-viewer) ★4 `ivanscm.bmad-tickets-viewer` - 工作区_bmad-output中BMAD工单（initiative、epic、story）的只读查看器：侧边栏树，编辑器标签页中的看板，规划产物，实时更新，依赖阻塞，以及BMAD…
- [OpenSpec](https://github.com/jameslatajan/orca-openspec) ★4 `jameslatajan.openspec` - 在Orca里使用OpenSpec：查看工作区的变更和规格（本地或共享存储），打开看板，并启动代理来探索、提议、应用、验证和归档变更。

[→ 本类全部113个](ALL.zh-CN.md#任务工单与项目管理)

**[⬆ 回到目录](#目录)**

## 提示词、技能与 MCP

- [Unofficial pstack for Orca](https://github.com/posaune0423/pstack-orca) ★172 `posaune0423.pstack-orca` - Install pstack skills for Claude Code, Codex, Gemini CLI, and Antigravity, plus Claude Code subagents. Add bots to Orca.
- [CCL Skills](https://github.com/ccoalm/ccl-skills) ★9 `ccoalm.ccl-skills` - Adds engineering skills and their hooks to the Claude Code terminals Orca starts on this computer: plan, build, debug, test, review and release software.
- [Agent Config Manager](https://github.com/spatariurares/agent-config-manager) ★7 `spatariurares.agent-config-manager` - See your Claude Code setup in one place: plugins, skills, agents, MCP servers and hooks.
- [Pstack skills (community port)](https://github.com/tauri-epo/pstack-orca) ★6 `tauri-epo.pstack-orca` - Pstack的社区移植版，这是Lauren Tan为严谨的代理工作准备的技能包，另含Matt Pocock的五项技能。为Claude Code、Codex、Antigravity…
- [Agent Skills](https://github.com/erom/orca-plugin-agent-skills) ★5 `erom.agent-skills` - 为Orca运行的每个代理管理当前项目的技能：搜索skills.sh，从仓库或本地文件夹添加，删除，并查看哪个代理读取哪个技能。
- [Pstack for Orca (Upstream Sync)](https://github.com/yohaneowo/pstack-orca-sync) ★5 `yohaneowo.pstack-orca-sync` - Lauren Tan的pstack的独立维护社区版本，带经验证的上游更新。为Claude Code、Codex、Antigravity、Cursor和Grok安装技能。
- [Pstack for Orca](https://github.com/parkth1026/pstack-orca) ★4 `parkth1026.parkth1026-pstack-orca` - Minimal Orca-native multi-CLI orchestration, editable prompt launcher, visual guide, and pure Markdown skill sync for pstack.
- [Feishu Bridge](https://github.com/williamscohen/orca-feishu-plugin) ★3 `williamscohen.feishu-bridge` - 飞书 / Lark 消息 ↔ Orca Bot：扫码建应用、多应用并行、选择 Orca Bot、直接聊天；无需 Webhook 或 MCP；默认拒绝、最小权限（仅 secrets:own + storage:own）、零遥测、凭据脱敏；企业内网 TLS 拦截开箱可用（合并系统根证书，不关闭校验）；机器人真实头像同步与…

[→ 本类全部77个](ALL.zh-CN.md#提示词技能与-mcp)

**[⬆ 回到目录](#目录)**

## 数据库、API 与数据

- [Datanoa Studio](https://github.com/thanhh2615/orca-datanoa) ★12 `thanhh2615.datanoa` - Orca的多引擎数据库客户端和SQL工作室：12种内置引擎（PostgreSQL、MySQL、MariaDB、SQLite、CockroachDB、ClickHouse、MSSQ…
- [JSON Visualizer](https://github.com/faisalmuhammad/orca-json-visualizer) ★11 `faisalmuhammad.json-visualizer` - 在Orca里把JSON、JSONC和YAML作为交互式图来浏览，旁边是可编辑的源码。
- [Autocomplete](https://github.com/actus7/orca-autocomplete) ★3 `actus7.autocomplete` - 输入时显示灰色内联建议，由你选择的AI提供商驱动（OpenAI、Anthropic、OpenRouter、Mistral、Ollama或任何兼容API），另有代码片段、后缀模板，…
- [Dbt for Orca](https://github.com/mz-jy/orca-dbt) ★3 `mz-jy.dbt` - 工作区里dbt项目的数据目录：按文件夹、标签、schema或负责人浏览模型，阅读它们的文档、列和测试，用dbt选择器筛选，查看可视化血缘，运行测试并跟踪数据质量（每个节点标出失败…
- [JSON Canvas](https://github.com/molanojf/orca-json-canvas) ★2 `molanojf.json-canvas` - 在Orca里查看和编辑兼容Obsidian的.canvas看板：卡片、笔记、图片、分组和连线，外观、导航和文件格式都与原版一致。
- [Kube Panel](https://github.com/bahachammakhi/kube-panel) ★2 `bahachammakhi.kube-panel` - 在代码旁边查看Kubernetes：浏览Pod和Deployment，搜索和筛选容器日志，展开JSON日志字段，查看事件和高亮的YAML。可选择上下文和命名空间，可选每三秒刷新日…
- [Ork DBclient](https://github.com/michelvelzr/ork-dbclient) ★2 `michelvelzr.ork-dbclient` - 在Orca侧边栏面板中探索并查询PostgreSQL、MySQL、MariaDB、Percona、Microsoft SQL Server、SQLite和Redis。
- [Arbitrary UI](https://github.com/frehu/arbitrary-ui) ★1 `frehu.arbitrary-ui` - Shows data files as tables, charts and pages: JSON, YAML, TOML, CSV, XML, logs and markdown.

[→ 本类全部59个](ALL.zh-CN.md#数据库api-与数据)

**[⬆ 回到目录](#目录)**

## 预览、文档与图表

- [云端任务进度](https://github.com/kingkk469/orca-cloud-progress) ★15 `kingkk469.cloud-progress` - Orca 常驻状态栏与右侧边栏云端任务进度看板：实时心跳、同项目多版本合并、关键产出物中文解释、HTML/视频/图片/Markdown 直开 Orca 内置标签页、持久化确认已审、一键跳回原对话，以及底部「Orca 消息与提醒」聚合栏（支持单条 × 瞬时消掉、全部已读与一键清空）。
- [N8n for Orca](https://github.com/faisalmuhammad/orca-n8n) ★14 `faisalmuhammad.n8n` - 在Orca里打开你本地或云端的n8n实例。在侧边栏浏览工作流、只读预览、近期运行和洞察。
- [Intelligent UI](https://github.com/lyh20073/orca-intelligent-ui) ★6 `lyh20073.intelligent-ui` - Interactive diagrams in Orca chat with independent inline figures beside each explanation. Compose 44 reusable components, try 10 demos and share local…
- [AsciiDoc Preview – PlantUML, Mermaid & Graphviz](https://github.com/schowave/orca-asciidoc-diagrams) ★4 `schowave.asciidoc-diagrams` - AsciiDoc文件的实时预览，支持内联PlantUML、Mermaid和Graphviz图表、高亮代码和公式。完全离线渲染：无需服务器，无需Java。
- [Draw.io](https://github.com/lindoo67/drawio-plugin) ★3 `lindoo67.drawio` - 在Orca里完全离线创建和编辑draw.io流程图、架构图和多页图表，带无限画布、可折叠侧边栏、常用矢量形状库、撤销和重做、自动同步，以及高分辨率PNG和SVG剪贴板复制。
- [XLSX Editor](https://github.com/narimanisakhanov-creator/orca-xlsx-editor) ★3 `narimanisakhanov-creator.xlsx-editor` - 在Orca里打开并编辑带格式的Excel工作簿：填充、字体、边框、数字格式、合并单元格、冻结窗格和每个工作表。插入或删除行列时公式和引用会被安全更新，可搜索整个工作簿，并带格式复…
- [Beta Hub](https://github.com/a97652216-oss/beta-for-orca) ★2 `a97652216-oss.regia-beta` - Beta Hub · Orca 机器人与 Worker 实时看板。查看任务标题、运行时长、限额和阻塞提示。审稿台支持原图缩放、并排与滑块对比、视频截帧、逐条复制批注给 Agent、按勾选范围导出本地 Markdown 返修包。保留免审规则、批量撤销、验收标准导出和 Mac 悬浮球。
- [Better Markdown Preview](https://github.com/sumonta056/orca-better-markdown-preview) ★2 `sumonta056.better-markdown-preview` - 在一个实时预览里阅读和编辑Markdown：彩色标题、整齐的列表、清爽的表格、高亮代码、callout、front matter和Mermaid图表。要打开它，请打开.md文件，…

[→ 本类全部100个](ALL.zh-CN.md#预览文档与图表)

**[⬆ 回到目录](#目录)**

## 系统、终端与运行环境

- [OS Vitals](https://github.com/pblobp/orca-plugins) ★7 `pblobp.os-vitals` - 右侧边栏和状态栏里的系统监控：实时CPU、内存、网络、磁盘、GPU、电池和进程。
- [LocalDock](https://github.com/incompletebiped/orca-localdock) ★6 `incompletebiped.localdock` - 通过SSH从cPanel服务器拉取WordPress站点，用DDEV在本地运行，并像源代码管理一样把改动同步回去。
- [Activity Monitor](https://github.com/aamonnaig4/orca-plugins) ★5 `aamonnaig4.activity-monitor` - 在Orca侧边栏实时查看CPU核心、内存、网络、磁盘、GPU和进程，并带有一条健康状态条，在电脑卡死前发出警告。
- [Feishu Agent Bridge](https://github.com/evanbiz08/feishu-agent-bridge) ★5 `evanbiz08.feishu-agent-bridge` - 将飞书 / Lark 机器人通过长连接接入本机 Orca Coding Agent（支持扫码一键创建）。使用方式：先打开任意会话/工作区，点击顶部主标签栏“+”选择…
- [SFTP Bridge](https://github.com/hygorfragas/sftp-bridge) ★4 `hygorfragas.sftp-bridge` - 面向Orca SSH主机和远程Orca服务器的双窗格、多标签SFTP浏览器，支持远程到远程流式传输、可暂停/恢复的优先级传输队列、diff/备份冲突保护、实时日志尾随和快速编辑器。
- [Agent Run Inspector Team](https://github.com/th-yong/agent-run-inspector) ★3 `th-yong.agent-run-inspector-team` - See which bot is doing what, who asked whom, and what is still waiting, on one timeline in Orca's sidebar, with this computer's CPU, memory and load read from…
- [3D Modeler Precise](https://github.com/lifegood-acc/3d-modeler-precise) ★2 `lifegood-acc.3d-modeler-precise` - Solid parts from numbers: a .3dparam recipe becomes a closed 3D model, also as STEP. Fillets, chamfers and shells via OpenCascade (LGPL-2.1). Can be installed…
- [Bot Hub for Orca](https://github.com/ningzimu/orca-bot-hub) ★2 `ningzimu.bot-hub` - Browse bot chats and project sessions across paired machines. Triage replies in one inbox or monitor live status in the courtyard.

[→ 本类全部70个](ALL.zh-CN.md#系统终端与运行环境)

**[⬆ 回到目录](#目录)**

## 通知与第三方集成

- [Lark Bot Bridge](https://github.com/aliuda/orca-lark-bot) ★15 `aliuda.lark-bot-bridge` - 通过持久WebSocket把飞书/Lark自建机器人桥接到你本地的Orca机器人。
- [Telegram Bridge](https://github.com/drecchia/orca-telegram-bridge) ★5 `drecchia.telegram-bridge` - 在任何设备上通过Telegram与你的Orca机器人聊天：每个Orca机器人对应一个Telegram机器人，支持访问名单和角色、群组、语音消息、双向文件传输和审计追踪。无需服务器…
- [Telegram Bridge](https://github.com/henryma96/orca-telegram-bridge) ★3 `henryma96.telegram-bridge` - 双向Telegram机器人桥接，把消息路由到你的Orca机器人，并把回复发回去。
- [Messenger Relay](https://github.com/jonasbpa/orca-messenger-relay) ★2 `jonasbpa.messenger-relay` - Talk to an Orca bot from WhatsApp and Telegram. Sets up and runs a relay on your computer and lets you choose who may talk. Unofficial: not affiliated with…
- [Pomodoro](https://github.com/arnaudrinquin/orca-pomodoro) ★2 `arnaudrinquin.pomodoro` - 状态栏里的番茄钟：点击开始或暂停，一键重置，阶段结束时有提示音和通知。
- [ActivitySmith](https://github.com/activitysmithhq/activitysmith-orca) ★1 `activitysmithhq.activitysmith` - AI agents and scripts reporting back to your iPhone with Push Notifications and Live Activities. Get a Push Notification when an Orca agent finishes or waits…
- [Bot Items Board](https://github.com/aliuda/orca-bot-items-board) ★1 `aliuda.bot-items-board` - 右侧边栏的实时工作台，用于Orca机器人的事项：跟踪未完成和需要你处理的事项，查看详情，并通过安全的按机器人配置的webhook自动化来操作。
- [Feishu Notify](https://github.com/neoagentman/orca-feishu-notify) ★1 `neoagentman.feishu-notify` - Send important reminders to yourself on Feishu / Lark (plain cards, in-app urgent, phone urgent) and reply to Orca Needs you items directly from Feishu.

[→ 本类全部24个](ALL.zh-CN.md#通知与第三方集成)

**[⬆ 回到目录](#目录)**

## 其他工具

- [ReviewDock](https://github.com/etheranl/reviewdock) ★101 `etheranl.reviewdock` - Run Codex, Claude, Gemini, Devin & Cursor together to review your code and plans in Orca — catch real bugs, confirm fix plans, apply reversible patches, 100%…
- [对话审查看板](https://github.com/ahang008/orca-review-board) ★90 `ahang008.review-board` - 把助手已回复的对话留在「待我审查」中间态，直到你回复或手动确认完成；支持按工作区筛选、快捷回复与底栏提醒，已完成模块默认隐藏。
- [Italiano](https://github.com/stablyai/orca-plugins/tree/main/plugins/italian) 🏅 `stablyai.italian` - Official Italian interface translations for Orca.
- [Polski](https://github.com/stablyai/orca-plugins/tree/main/plugins/polish) 🏅 `stablyai.polish` - Official Polish interface translations for Orca.
- [Tiếng Việt](https://github.com/stablyai/orca-plugins/tree/main/plugins/vietnamese) 🏅 `stablyai.orca-vietnamese` - Official Vietnamese interface translations for Orca.
- [Українська](https://github.com/stablyai/orca-plugins/tree/main/plugins/ukrainian) 🏅 `stablyai.ukrainian` - Official Ukrainian interface translations for Orca.
- [Council](https://github.com/vukancekic/orca-council) ★18 `vukancekic.council` - 在“议会”面板里提出一个问题：Claude、GPT（Codex）和Gemini（agy）盲答，由一位盲评的Claude担任主席裁决，你可在Orca标签页里实时观看。
- [Feeds](https://github.com/faisalmuhammad/orca-news-feeds) ★12 `faisalmuhammad.news-feeds` - 一个安静的RSS、Hacker News和公开Reddit订阅阅读处。保存吸引你的内容，下次从上次停下的地方继续。

[→ 本类全部270个](ALL.zh-CN.md#其他工具)

**[⬆ 回到目录](#目录)**

## 自定义编辑器

- [Excalidraw](https://github.com/stablyai/orca-plugins/tree/main/plugins/excalidraw) 🏅 `stablyai.orca-excalidraw` - 直接在Orca编辑器里绘制和编辑.excalidraw图表，以及.excalidraw.svg和.excalidraw.png图片。
- [Image Markup](https://github.com/stablyai/orca-plugins/tree/main/plugins/image-markup) 🏅 `stablyai.orca-image-markup` - 在Orca中标注图片：画笔、荧光笔、箭头、方框、椭圆、文字、编号步骤和遮盖。可将标注保存进图片，原图保留在内部且仍可编辑，也可导出副本。
- [Spreadsheet Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/spreadsheet) 🏅 `stablyai.orca-spreadsheet` - 在Orca编辑器中打开并编辑Excel和OpenDocument电子表格：单元格、公式、行列，支持撤销。原地保存.xlsx、.xlsm和.ods，并保留格式。
- [SQLite Browser](https://github.com/stablyai/orca-plugins/tree/main/plugins/sqlite-browser) 🏅 `stablyai.orca-sqlite-browser` - 在编辑器标签页中打开SQLite数据库：浏览每个表、视图、索引和触发器，滚动或筛选数百万行数据。只读。
- [Word Document Viewer](https://github.com/stablyai/orca-plugins/tree/main/plugins/docx) 🏅 `stablyai.orca-docx` - 在Orca中阅读Word（.docx）文档：页面布局、查找、修订、批注、链接和缩放。

**[⬆ 回到目录](#目录)**

## 界面主题

- [Prismantis](https://github.com/nahumlitvin/prismantis) ★592 `nahumlitvin.prismantis` - 19 matching themes for the app, chat, code and terminal: 13 dark and 6 light, from Catppuccin and Dracula to Tokyo Night. The same palettes the prismantis mod…
- [Ayu for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/ayu-theme) 🏅 `stablyai.orca-ayu-theme` - 简洁、明亮、优雅：Ayu Light、Mirage和Dark应用主题，附带匹配的代码和终端配色。
- [Catppuccin for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/catppuccin-theme) 🏅 `stablyai.orca-catppuccin-theme` - 舒缓的粉彩应用主题：深色模式用Mocha，浅色模式用Latte，涵盖界面和代码配色。
- [Dracula for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/dracula-theme) 🏅 `stablyai.orca-dracula-theme` - 采用Dracula鲜明的粉、紫、绿配色的深色应用主题，附带匹配的终端配色。
- [Dusk & Ember Themes](https://github.com/stablyai/orca-plugins/tree/main/plugins/dusk-ember) 🏅 `stablyai.orca-dusk-ember` - 一套紫罗兰色深色主题和一套暖色浅色主题，附带匹配的终端配色。
- [GitHub Light for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-light-theme) 🏅 `stablyai.orca-github-light-theme` - 清爽的白色应用主题，灵感来自GitHub默认浅色配色，附带匹配的终端配色。
- [GitHub Themes for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/github-vscode-theme) 🏅 `stablyai.orca-github-vscode-theme` - GitHub官方的VS Code主题：Light Default、Dark Default、Dark Dimmed以及高对比度变体。
- [Gruvbox for Orca](https://github.com/stablyai/orca-plugins/tree/main/plugins/gruvbox-theme) 🏅 `stablyai.orca-gruvbox-theme` - 复古暖色调的深色和浅色应用主题，附带匹配的Gruvbox终端配色。

[→ 本类全部181个](ALL.zh-CN.md#界面主题)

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
- [Charmed Icons](https://github.com/davidabou/charmed-icons-browser-extension) ★3 `davidabou.charmed-icons` - Charmed Icons for Orca's files and folders, in four variants: Base, Light, Soft and Warm. Unofficial port of littensy's VS Code theme.
- [Media Viewer](https://github.com/sergei-popov/orca-media-viewer) ★3 `sergei-popov.media-viewer` - Orca编辑器标签页里的媒体播放器：播放Orca无法显示的.mkv、.avi、.mka和.weba（AVI在标签页内离线转换），并为.mp4、.mov、.webm、.mp3、.f…
- [Catppuccin Icons](https://github.com/vincentferniot/catppuccin-orca-icons) `vincentferniot.catppuccin-icons` - 舒缓的粉彩文件和文件夹图标，提供Catppuccin Latte（浅色）和Mocha（深色）。
- [Easy Icons](https://github.com/janvier-s/easy-icons-orca) `janvier-s.easy-icons` - Crisp, colorful file and folder icons for everyday projects and AI coding files.
- [Easy Icons Extra](https://github.com/janvier-s/easy-icons-extra-orca) `janvier-s.easy-icons-extra` - The Easy Icons set with wider file type coverage, including niche and modern languages.

[→ 本类全部16个](ALL.zh-CN.md#图标主题)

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

[→ 本类全部58个](ALL.zh-CN.md#编程语言支持与语法高亮)

**[⬆ 回到目录](#目录)**

## 界面语言包

- [Українська (Ukrainian)](https://github.com/olegoliyar-cmd/orca-ukrainian) ★4 `olegoliyar-cmd.oliyar-uk` - 乌克兰语的Orca界面：完整翻译Orca 1.4.282的字符串（26125个键）。
- [简体中文](https://github.com/jiaonang/orca-chinese) ★2 `jiaonang.zh-cn` - 完整的简体中文界面语言包：补全 Orca 内置中文缺失的条目，并统一 agent、tab 等术语的译法。
- [繁體中文（台灣）完整修補](https://github.com/ainlee/orca_zh-hant) ★2 `ainlee.zh-hant-full-patch` - 以完整 zh-Hant catalog 提供 Orca 繁體中文（台灣）介面翻譯，作為 plugin 語系安裝（不修改內建語系檔）。
- [Tiếng Việt cho Orca](https://github.com/chuccv/orca-vietnamese) ★1 `chuccv.vietnamese` - Gói ngôn ngữ tiếng Việt cho Orca: giao diện tự nhiên cho lập trình viên, giữ nguyên thuật ngữ kỹ thuật. Chỉ dữ liệu, không chạy mã và không cần quyền truy cập.
- [Tiếng Việt cho Orca](https://github.com/dohaidang/orca-vietnamese-plugin) ★1 `dohaidang.vietnamese` - 用越南语使用Orca：AI聊天、设置、Git、SSH和各种工作工具。社区语言包，不运行代码，也不需要任何访问权限。
- [Bahasa Indonesia](https://github.com/vann-dev/orca-indonesian-plugin) `vann-dev.indonesian` - 印度尼西亚语的Orca界面。
- [Italiano](https://github.com/matteoeusebi/orca-italiano) `matteoeusebi.italiano` - 意大利语的Orca界面：完整翻译并使用统一术语表，与Orca 1.4.287对齐。社区包，非官方。
- [Polski](https://github.com/eszetael/orca-polski) `eszetael.polski` - Orca界面的波兰语翻译，适配1.4.263版本（100%覆盖）。社区包（Eszetael_Lab）。

[→ 本类全部13个](ALL.zh-CN.md#界面语言包)

**[⬆ 回到目录](#目录)**

## 工作区虚拟机配方

- [Multipass VM Recipes](https://github.com/stablyai/orca-plugins/tree/main/plugins/multipass-recipes) 🏅 `stablyai.orca-multipass-recipes` - 经过审阅的入门生命周期方案，用于一次性Multipass工作区。
- [Docker VM](https://github.com/jargez/orca-recipes) ★8 `jargez.docker-vm` - 隔离的开发环境：每个Orca工作区运行在你机器上各自的Docker容器里，工具链、依赖和代理的工作不会在宿主机留下痕迹。针对单个仓库的细粒度git令牌，无特权容器，内部使用无ro…
- [Fly.io Sprites](https://github.com/superfly/orca-sprites) ★5 `superfly.sprites` - 让每个Orca工作区运行在各自的Sprite里，即Fly.io的持久Linux虚拟机。在“运行位置 > 每工作区环境”下添加Sprites。
- [Control Plane Sandboxes](https://github.com/controlplane-com/templates) ★3 `controlplane-com.controlplane-sandbox` - Run each Orca workspace in its own Control Plane sandbox, as the identity the orca template creates.
- [Microsandbox workspaces](https://github.com/hijiri-sec/microsandbox-workspaces) ★2 `hijiri-sec.microsandbox-workspaces` - 让每个Orca工作区运行在各自的microsandbox microVM里：独立内核、独立Docker Engine、默认拒绝的网络。宿主机无需安装Docker。
- [BoxCompute VMs](https://github.com/boxcompute/orca-plugin) ★1 `boxcompute.vm` - 让每个Orca工作区运行在各自的BoxCompute云虚拟机上，预装Claude Code和Codex。在“运行位置”下选择BoxCompute VM。
- [BoxLite Cloud for Orca](https://github.com/chloebian-cyber/orca-boxlite) ★1 `chloebian-cyber.boxlite-cloud` - Community beta. Run each workspace in its own BoxLite Cloud microVM over SSH. Stop, restart and delete from Orca. Local helper required. Cloud usage is billed…
- [Lima VM Recipes](https://github.com/cemalkilic/lima-orca-vm-recipes) ★1 `cemalkilic.lima-recipes` - 一次性Lima虚拟机工作区：用limactl创建、挂起、恢复和销毁。

[→ 本类全部19个](ALL.zh-CN.md#工作区虚拟机配方)

**[⬆ 回到目录](#目录)**

## 游戏与娱乐

- [Orca Runner](https://github.com/stablyai/orca-plugins/tree/main/plugins/orca-runner) 🏅 `stablyai.orca-runner` - Orca侧边栏里的离线无尽跑酷游戏，主角是一只黑白小虎鲸。
- [Sidequest - Quick Games in Orca](https://github.com/faisalmuhammad/orca-sidequest) ★14 `faisalmuhammad.sidequest` - 在代理工作时用快节奏小游戏放松一下。一个紧凑的侧边栏，保存进度，并留有加入更多游戏的空间。
- [Vinus Arcade](https://github.com/javiervinus/vinus-arcade-orca) ★2 `javiervinus.vinus-arcade` - 在代理之间等待时玩的像素风游戏，场景是属于你的办公室：你的项目挂在墙上，你的代理坐在工位上，需要你时会叫你，全球排行榜为本周最佳成绩加冕。Blip是第一款游戏，更多游戏即将推出。…
- [Orcatopia](https://github.com/tienne/orcatopia) ★1 `tienne.landmark-island` - 任务间隙的休闲造岛游戏。通过新建worktree赚取门票，收集世界地标，并装饰陆地、河流和海洋。
- [SideHoldem](https://github.com/y0ungsavage/orca-sideholdem) ★1 `y0ungsavage.sideholdem` - Zero-token solo Texas Hold'em in Orca's sidebar while waiting for AI agents — with a 4-color Dynamic Island agent status capsule, adaptive Shark AI, and…
- [DnB! Drop and Boom](https://github.com/thanut-suw-work/orca-dnb-plugin) `thanut-suw-work.dnb-drop-and-boom` - DnB!：Drop and Boom!落块益智游戏，可在Orca侧边栏离线游玩。
- [Orcade](https://github.com/humanbydefinition/orcade) `humanbydefinition.orcade` - An Orca-nized home for your retro games. Play beside your agents or test your own ROM builds right in Orca.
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
