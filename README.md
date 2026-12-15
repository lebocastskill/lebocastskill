# 乐播投屏 Skill

用自然语言把照片、视频、影视剧、PPT / PDF 投到装了「乐播投屏」的电视上，再用对话遥控播放、选集、翻页和 AI 讲解。

- 正式服务：`https://leboskill.hpplay.cn/lebo-cast-v2`
- MCP：`https://leboskill.hpplay.cn/lebo-cast-v2/mcp`（Streamable HTTP）
- OpenAPI：`https://leboskill.hpplay.cn/lebo-cast-v2/openapi.json`
- 版本：1.0.0（2026-12-15），历史版本见 [Releases](https://github.com/lebocastskill/lebo-cast/releases)

## 使用前准备

1. 电视上安装并打开「乐播投屏」App，首页会显示 8 位投屏码。
2. AI 助手需要能运行 Python 3 并访问外网；不能运行脚本的助手改用下面的「连接器（MCP）」方式。
3. 装好后新建一个对话，说：“帮我连接电视，投屏码是 xxxxxxxx”。

照片、视频不用登录；影视、文件投屏需要用手机号登录乐播账号，助手会发登录链接。

## 选一种方式安装

| 你用的助手 | 推荐方式 |
|---|---|
| 豆包电脑版、WorkBuddy、扣子、Kimi Work、TRAE、钉钉悟空、飞书 aily | [方式 A：上传技能包](#方式-a上传技能包) |
| Claude Code、Codex、Gemini CLI、Cursor、GitHub Copilot、OpenClaw、Hermes、Kimi Code、CodeBuddy 等开发工具 | [方式 B：一条命令安装](#方式-b一条命令安装) |
| Manus、Kimi、千问办公 | [方式 C：把仓库地址发给助手](#方式-c把仓库地址发给助手) |
| Claude 网页 / 手机、Gemini 网页、Grok、ChatGPT（有权限的组织）、钉钉 AI 助理 | [方式 D：添加连接器（MCP）](#方式-d添加连接器mcp) |

### 方式 A：上传技能包

1. 下载 [lebo-cast.zip](https://raw.githubusercontent.com/lebocastskill/lebo-cast/main/lebo-cast.zip)。**不要**用 GitHub 页面上的 Code → Download ZIP，那个不是安装包。
2. 在助手的技能管理里上传：

| 助手 | 入口 |
|---|---|
| 豆包电脑版 | 左侧「插件·技能·伙伴」→「技能」→ 右上角「＋添加」→ **上传技能**（不是“上传插件”） |
| WorkBuddy | 「专家·技能·连接器」→ 添加技能 → 上传技能包 |
| 扣子 | 扣子编程上传技能 ZIP 后部署 |
| Kimi Work | 插件 → 个人 → 上传 ZIP |
| TRAE | 设置 → 技能与命令 → 创建 → 导入 ZIP |
| 钉钉悟空 | 更多 → 技能中心 → 上传技能 |

豆包电脑版上传的个人技能会同步到同一账号的豆包手机。

### 方式 B：一条命令安装

需要 Node.js 22 以上。把最后的 `claude-code` 换成你用的工具：

```bash
npx skills add lebocastskill/lebo-cast --skill lebo-cast -a claude-code -g
```

| 工具 | `-a` 后面填 |
|---|---|
| Claude Code | `claude-code` |
| Codex | `codex` |
| Gemini CLI | `gemini-cli` |
| Cursor | `cursor` |
| GitHub Copilot（VS Code） | `github-copilot` |
| OpenClaw | `openclaw` |
| Hermes Agent | `hermes-agent` |
| Kimi Code CLI | `kimi-code-cli` |
| TRAE 国内版 | `trae-cn` |
| CodeBuddy | `codebuddy` |

`-g` 表示装到用户目录、所有项目都能用；去掉则只装到当前项目。卸载：`npx skills remove lebo-cast`。装好后重开一个会话，技能才会加载。

也可以手动安装：把 zip 解压到助手的技能目录（例如 Claude Code 是 `~/.claude/skills/`），保持 `lebo-cast/SKILL.md` 和 `lebo-cast/scripts/lebo.py` 的结构。

### 方式 C：把仓库地址发给助手

在对话里发：

```text
请从 https://github.com/lebocastskill/lebo-cast 安装这个技能
```

千问办公可以说：“请把 https://github.com/lebocastskill/lebo-cast 下载到 ~/.qwenworkcn/skills/”。

### 方式 D：添加连接器（MCP）

适合不能运行脚本的助手（例如 Gemini 网页版的技能脚本不能联网）。

连接器地址（Streamable HTTP）：

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=<助手名>&user_id=<你自己的ID>
```

- `user_id` 每个人填一个**自己专用、别人猜不到**的值（例如一段随机字母数字），用来记住你连的电视和登录状态。和别人填一样的会连到同一台电视、互相影响。
- 不填 `user_id` 也能用，但每开一个新对话都要重新连电视、重新登录。

命令行工具（Gemini CLI 需要在已信任的目录里使用）：

```bash
claude mcp add --transport http lebo-cast "https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=claude&user_id=<你的ID>"
codex  mcp add lebo-cast --url "https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=codex&user_id=<你的ID>"
gemini mcp add --scope user --transport http lebo-cast "https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=gemini&user_id=<你的ID>"
```

图形界面：

| 助手 | 入口 |
|---|---|
| Claude 网页 / 桌面 | 设置 → Connectors → Add custom connector，填上面的地址。手机 App 可以使用已添加的连接器 |
| Gemini 网页 | Connected Apps → Custom apps |
| Grok | Connectors → New Connector → Custom |
| ChatGPT | Plugins → ＋ → Add custom MCP server（仅部分组织账号开放） |
| 豆包电脑版 | 插件 → 新建自定义连接器 → HTTP（只在这台电脑上生效，不同步到手机） |
| WorkBuddy | 自定义连接器 |
| 钉钉 AI 助理 | 助理 → 添加技能 → 新建 MCP 插件 |

技能包和连接器装一种即可；两种都装时，助手会优先用连接器。

## 装好后试试

- “电视怎么连？电视上显示投屏码 12345678”
- “把这几张照片投到客厅电视上，每张放 5 秒”
- “电视上有什么好看的电视剧？”
- “在电视上播狂飙第 3 集”
- “把这个 PDF 投到电视上，帮我讲解一下”
- 播放中：“暂停”“继续”“快进 2 分钟”“下一集”“结束投屏”

只想确认装好了，说“查看当前连接的电视”，助手会调用本技能并提示你连接电视。

## 隐私

- 发来的照片、视频只用于这次投屏，结束投屏或换投后删除，最长保留 2 小时。
- 登录在乐播的网页上用手机号完成，助手和本技能接触不到验证码。
- 不要在 issue 或反馈里贴投屏码、登录链接和私人文件。

## 文件说明

| 文件 | 说明 |
|---|---|
| `SKILL.md` | 给 AI 助手看的技能说明 |
| `scripts/lebo.py` | 调用脚本，只用 Python 3 标准库 |
| `lebo-cast.zip` | 安装包（`lebo-cast/SKILL.md` + `lebo-cast/scripts/lebo.py`） |

本仓库只有客户端，不包含投屏服务端。
