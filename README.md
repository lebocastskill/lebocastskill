# 乐播投屏 Skill

用自然语言把照片、视频、影视剧、PPT / PDF 投到装了「乐播投屏」的电视上，再用对话遥控播放、选集、翻页和 AI 讲解。

- 正式服务：`https://leboskill.hpplay.cn/lebo-cast-v2`
- MCP：`https://leboskill.hpplay.cn/lebo-cast-v2/mcp`
- OpenAPI：`https://leboskill.hpplay.cn/lebo-cast-v2/openapi.json`
- 当前版本：V2

## 使用前准备

1. 电视上安装并打开「乐播投屏」App，首页会显示 8 位投屏码。
2. AI 助手需要能运行 Python 3 并访问外网；不能运行脚本的助手可使用 MCP 连接器。
3. 安装后新建对话，说：“帮我连接电视，投屏码是 `<CAST_PIN>`”。
4. 照片、视频、影视和文件投屏前需要登录乐播账号；助手会在需要时给出登录链接。

## 国内平台怎么用

### 豆包电脑版 / 豆包手机

**推荐：上传技能包。**

1. 下载 [`lebo-cast.zip`](https://raw.githubusercontent.com/lebocastskill/lebocastskill/main/lebo-cast.zip)。
2. 豆包电脑版进入「插件·技能·伙伴」→「技能」→「添加」→ **上传技能**。
3. 上传完成后新建对话，直接说“帮我连接电视，投屏码是 `<CAST_PIN>`”。
4. 个人技能会同步到同一账号的豆包手机；连接器只对添加它的客户端生效。

**可选 MCP：**在豆包电脑版添加自定义 HTTP 连接器：

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=doubao&user_id=<你的稳定ID>
```

### WorkBuddy

**推荐：上传技能包。**进入「专家·技能·连接器」→「添加技能」→上传 `lebo-cast.zip`，重开会话后直接用自然语言操作。

也可以在自定义连接器中添加：

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=workbuddy&user_id=<你的稳定ID>
```

### 扣子、Kimi Work、TRAE、钉钉悟空、飞书 Aily

优先尝试平台的「个人技能 / 技能包 / 插件」上传入口，上传整个 `lebo-cast.zip`，不要上传 GitHub 的 Code → Download ZIP。

平台若不能运行技能包内的 Python 脚本，但支持自定义 MCP，则改用：

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=<平台名>&user_id=<你的稳定ID>
```

这些平台的入口名称、是否支持自定义脚本或自定义 MCP 受平台版本和账号权限影响，未在本仓库中统一宣称已验证；不能上传时不要去本机找源码或凭证，改用 MCP 或联系平台管理员。

## 国外平台怎么用

### Claude Code、Codex、Gemini CLI、Cursor、GitHub Copilot、OpenClaw、Hermes、Kimi Code、CodeBuddy

支持 Agent Skills 的工具可直接安装：

```bash
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a <宿主名> -g
```

例如：

```bash
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a claude-code -g
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a codex -g
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a gemini-cli -g
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a cursor -g
```

安装后新建会话。若宿主不支持 `npx skills`，把 ZIP 解压到它的技能目录，保持以下结构：

```text
lebo-cast/
├── SKILL.md
└── scripts/
    └── lebo.py
```

### Claude 网页 / 桌面、Gemini 网页、Grok、ChatGPT（有权限的组织账号）

这些产品通常使用自定义 MCP / Connector 入口。添加 Streamable HTTP 地址：

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=<平台名>&user_id=<你的稳定ID>
```

入口名称因产品和账号而异，例如 Settings / Connectors / Custom apps / MCP。平台没有开放自定义 MCP 时，不能用这条方式接入，也不要把它写成已支持。

## 两种接入方式的区别

| 方式 | 适用情况 | 需要什么 | 说明 |
|---|---|---|---|
| 技能包 | 宿主支持上传 Skill / ZIP，并允许运行 Python | `lebo-cast.zip` | 自带调用脚本，适合国内外桌面 Agent 和 CLI |
| MCP 连接器 | 宿主支持自定义 MCP，但不方便运行本地脚本 | MCP HTTPS 地址 | `user_id` 必须每个用户独立，不能共用 |
| HTTP / OpenAPI | 宿主只支持 HTTP 工具或 OpenAPI | `/openapi.json` 或 `/v1/tools/<name>` | 由平台按自身规范配置，未自动获得 Skill 触发能力 |

同一宿主不要同时安装多个旧版 `lebo-cast` 技能；如果同时配置技能包和 MCP，优先使用 MCP 的工具列表。修改配置后要新建会话。

## 已知验证边界

- 技能包目录、脚本、正式服务地址和 ZIP 内容已核对。
- 豆包、WorkBuddy 有既有接入经验；每次升级仍应在对应宿主新会话中复测。
- 其他国内外平台的具体入口、自动触发、手机端同步和 MCP 权限可能随平台版本变化，未逐个平台宣称通过。
- MCP / OpenAPI 能证明工具可配置，不等于宿主一定会自动选择本技能；要以该宿主的真实对话和服务端调用日志验收。

## 能做什么

- 连接电视、查询连接状态、断开电视；
- 投照片、视频、影视剧和 PPT / PDF / Word 等文件；
- 多张照片或视频按顺序播放；
- 暂停、继续、快进、快退、跳转、倍速、音量、选集、清晰度、弹幕和翻页；
- 逐页讲解文件或总结文件；
- 查询账号状态和打开会员开通页面。

用户直接发来的文件由技能上传到乐播投屏云端后再投到电视，按乐播投屏隐私政策处理。不要在 issue 或反馈中粘贴投屏码、登录链接或私人文件。

## 示例

```text
电视怎么连？电视上显示投屏码 <CAST_PIN>
把这几张照片投到客厅电视上，每张放 5 秒
电视上有什么好看的电视剧？
在电视上播狂飙第 3 集
把这个 PDF 投到电视上，帮我讲解一下
暂停
继续
快进 2 分钟
结束投屏
```

本仓库只包含客户端技能包，不包含投屏服务端源码。