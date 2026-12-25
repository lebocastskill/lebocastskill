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

## 安装

### 上传技能包

下载 [lebo-cast.zip](https://raw.githubusercontent.com/lebocastskill/lebocastskill/main/lebo-cast.zip)，在助手的技能管理中选择“上传技能”。不要使用 GitHub 的 Code → Download ZIP，它不是安装包。

安装包内包含：

- `lebo-cast/SKILL.md`
- `lebo-cast/scripts/lebo.py`

### 使用 skills CLI

需要 Node.js 22 以上：

```bash
npx skills add lebocastskill/lebocastskill --skill lebo-cast -a claude-code -g
```

安装后请新建会话，使技能重新加载。

### 使用 MCP 连接器

```text
https://leboskill.hpplay.cn/lebo-cast-v2/mcp?vendor=<助手名>&user_id=<你自己的稳定ID>
```

同一个 `user_id` 会记住该用户连接的电视和登录状态；不要与其他用户共用。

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