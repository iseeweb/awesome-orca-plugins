# awesome-orca-plugins 维护说明（给 Claude Code）

这是 [Orca](https://github.com/stablyai/orca)（Stably 出品的 AI 编程代理开发环境）插件的 awesome 列表，公开仓库，维护者是 iseeweb。注意不要和 Orca Note、OrcaSlicer、GNOME Orca 读屏软件混淆。

## 内容从哪来

列表不是手写的，由 `scripts/generate.py` 从 Orca 官方的两份插件目录生成：

- `stablyai/orca-plugins` 的 `orca-catalog.json`：官方插件
- `stablyai/orca-community-plugins` 的 `orca-catalog.json`、`directory.json`（star 数）、`status.json`（插件 id 对应的 GitHub 仓库）：社区插件。作者给仓库加 `orca-plugin` 话题并打版本标签即自动收录

`.github/workflows/update.yml` 每周一 01:00 UTC（北京时间 9 点）自动下载目录、重跑脚本，除日期外有变化才以 github-actions 机器人身份提交。

## 文件分工

| 文件 | 性质 | 能否手改 |
|---|---|---|
| `README.md`、`README.zh-CN.md` | 精选首页，每类按 star 取前 8 | 不能，脚本生成，手改会被下周覆盖 |
| `ALL.md`、`ALL.zh-CN.md` | 全量列表 | 不能，同上 |
| `CHANGELOG.md` | 每次更新的新增、下架记录 | 不手改，脚本追加 |
| `data/plugins.json` | 上次的插件 id 快照，用来算新增和下架 | 不手改 |
| `curation.json` | 人工精选：`pin` 置顶到所在分类前面，`exclude` 从首页隐藏（仍在 ALL） | 可以，维护者的主要调整入口 |
| `i18n/zh-CN.json` | 插件 id 对应的中文说明 | 可以，补译、改译都在这里 |
| `scripts/generate.py` | 生成脚本：分类关键词规则 `TOPICS`、中文分类名 `ZH_SEC`、页面文案 `T`、精选数量 `TOP_K` | 可以，改完必须本地跑一遍 |
| `scripts/README.md` | 重新生成的命令 | 可以 |

## 例行检查（维护者说“检查一下仓库”时按这个顺序）

1. Action 是否正常：`gh run list -R iseeweb/awesome-orca-plugins -L 5`。失败的用 `gh run view <id> --log-failed` 看原因，最常见是官方改了目录格式
2. 定时任务是否被停用（公开仓库 60 天无活动会被 GitHub 停用）：`gh workflow list -R iseeweb/awesome-orca-plugins`，状态应为 active
3. 最近新增了什么：读 `CHANGELOG.md` 最上面几节
4. 缺中文说明的插件：本地跑一次脚本，最后一行会打印 `zh missing: N` 和 id 列表
5. 分类明显错位的新插件：抽看 `ALL.md` 里新增的条目

汇报时先说结论（正常或哪里有问题），再给数字。

## 常见任务

**本地重新生成**（任何改动后都要跑，确认无报错再提交）：

```sh
mkdir -p /tmp/orca-cat
C=https://raw.githubusercontent.com/stablyai/orca-community-plugins/main
curl -fsSL $C/orca-catalog.json -o /tmp/orca-cat/community.json
curl -fsSL $C/directory.json -o /tmp/orca-cat/directory.json
curl -fsSL $C/status.json -o /tmp/orca-cat/status.json
curl -fsSL https://raw.githubusercontent.com/stablyai/orca-plugins/main/orca-catalog.json -o /tmp/orca-cat/official.json
python3 scripts/generate.py /tmp/orca-cat .
```

**补中文说明**：从脚本输出拿到缺失的 id，到对应目录里取英文 `description`，译成简体中文写进 `i18n/zh-CN.json`。产品名和技术词保留英文（Orca、Claude Code、Codex、GitHub、PR、MCP、worktree 等），agent 译“代理”，sidebar panel 译“侧边栏面板”。量大时派一个 Sonnet 子代理翻译，逐批落盘，最后核对 id 一个不少。

**调整精选**：改 `curation.json`，重新生成，看首页对应分类是否符合预期。

**修分类**：改 `generate.py` 的 `TOPICS` 正则。顺序有意义，靠前的先匹配，“代理监控与编排”放在最后兜底；改完对比各分类数量变化，避免把一大批插件挪错。

**手动触发更新**：`gh workflow run update.yml -R iseeweb/awesome-orca-plugins`

## 不要做的事

- 不要给仓库加 `orca-plugin` 话题：社区目录会把本仓库当插件去收录，然后拒收
- 不要手改生成出来的四个 Markdown 和 `CHANGELOG.md`、`data/plugins.json`
- 不要收录被官方或社区目录拒收、下架的插件（`status.json` 里 state 为 rejected 的），这些通常是正在审核或有安全问题
- 不要给插件作者批量开 issue、批量 @ 人推广
- 对外动作（给 stablyai 提 PR、在社区发帖、改仓库描述和话题）先问维护者
- 提交信息用 `feat:`、`fix:`、`docs:`、`chore:`、`ci:` 前缀
