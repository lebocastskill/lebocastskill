# 乐播投屏 Skill

用自然语言把影视、照片、视频、PPT 或 PDF 投到电视上，再用对话控制播放、翻页或讲解。

**版本：正式版（2026-12-14）。** 默认连接正式服务 `https://leboskill.hpplay.cn/lebo-cast-v2`。实际功能取决于宿主、电视及内容平台权益。

## 安装

1. 下载仓库内的 [lebo-cast.zip](./lebo-cast.zip)（打开后点击 **Download raw file**）。不要使用 GitHub 的 **Code → Download ZIP** 作为安装包。
2. 在支持自定义 Skill、Python 3 和联网的 AI 助手中导入该安装包。若宿主使用目录安装，保留解压后的 `lebo-cast/SKILL.md` 和 `lebo-cast/scripts/lebo.py`。
3. 在电视上打开乐播投屏，新建对话，说“帮我连接电视”，按提示输入电视上显示的投屏码。

## 试试这些说法

- “把这几张照片投到电视上，每张放 8 秒。”
- “把这个 PDF 投到电视上，帮我讲解第一页。”
- “电视上有什么好看的电视剧？”
- 播放视频时：“暂停”“继续”“快进 30 秒”“结束投屏”。

照片、视频可免登录投屏。影视、文件等功能可能需要登录，影视平台会员与乐播会员分开。按钮和网页遥控入口取决于宿主支持情况。

## 隐私与接入

只上传已获授权的素材。投屏涉及将文件传输到投屏服务；不要在仓库或问题反馈中提交投屏码、登录信息、私人文件和带授权参数的链接。多人共用助手时，接入方须通过 `LEBO_CAST_USER_ID` 为每位用户传入独立、稳定且不含个人明文信息的标识。

`SKILL.md` 为技能说明，`scripts/lebo.py` 为客户端脚本。本仓库不包含投屏后端或运营数据。



## 接入地址

- MCP：`https://leboskill.hpplay.cn/lebo-cast-v2/mcp`
- OpenAPI：`https://leboskill.hpplay.cn/lebo-cast-v2/openapi.json`

技能包和连接器二选一即可；支持技能文件的宿主优先上传 `lebo-cast.zip`。
