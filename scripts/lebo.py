#!/usr/bin/env python3
"""乐播投屏：没有接入连接器（MCP）时，用这个脚本直接调用乐播投屏服务。只用 Python 标准库。

用法：
  python3 lebo.py <工具名> ['<JSON 参数>']
  python3 lebo.py upload <文件1> [文件2 ...]     # 用户直接发来的照片 / 视频

例：
  python3 lebo.py tv_status
  python3 lebo.py tv_connect '{"pin":"<CAST_PIN>"}'
  python3 lebo.py cast_media '{"pin":"<CAST_PIN>","urls":["https://example.com/a.mp4"],"type":"video"}'
  python3 lebo.py cast_control '{"action":"forward","value":"2分钟"}'
  python3 lebo.py upload ~/Desktop/a.jpg ~/Desktop/b.jpg
  python3 lebo.py upload ~/Desktop/方案.pptx              # 文档（第二版，需要登录）

多人共用一个助手（如企业里的群机器人）时，每次调用都要按“正在说话的人”区分身份，否则大家会共用同一台电视和同一个乐播账号：
  LEBO_CAST_USER_ID=<该用户在你平台上的稳定 ID> python3 lebo.py ...

输出是服务返回的 JSON，把其中的 speak 原样告诉用户。
"""
import json, os, sys, uuid, mimetypes, urllib.request, urllib.error, urllib.parse

DEFAULT_BASE = "https://leboskill.hpplay.cn/lebo-cast-v2"
BASE = os.environ.get("LEBO_CAST_BASE", DEFAULT_BASE).rstrip("/")
VENDOR = os.environ.get("LEBO_CAST_VENDOR", "skill")
TOOLS = {"tv_setup_guide", "tv_connect", "tv_status", "cast_media", "get_upload_link", "cast_control", "cast_status",
         "video_search", "cast_video", "cast_document", "narrate_document", "login", "login_status", "account_info", "purchase", "logout",
         "platform_login", "platform_vip", "remote_key", "remote_panel", "tv_disconnect"}


def host_name():
    """按技能装在哪个助手里区分（WorkBuddy、豆包、扣子……），同一台电脑上的不同助手各用各的身份，互不串。"""
    here = os.path.abspath(__file__)
    low = here.lower()
    for key, name in ((".workbuddy", "workbuddy"), ("doubao", "doubao"), ("coze", "coze"), ("yuanbao", "yuanbao"), ("codebuddy", "codebuddy"), (".claude", "claude"), (".cursor", "cursor")):
        if key in low:
            return name
    import hashlib
    return "h" + hashlib.sha1(os.path.dirname(os.path.dirname(here)).encode()).hexdigest()[:8]


def user_id():
    """每个助手一个稳定 ID，用来记住“连着哪台电视、登录的哪个账号”。"""
    if os.environ.get("LEBO_CAST_USER_ID"):
        return os.environ["LEBO_CAST_USER_ID"]
    host = host_name()
    for d in (os.path.expanduser("~/.lebo-cast"), os.path.join(os.path.dirname(os.path.abspath(__file__)), ".state")):
        f = os.path.join(d, "user_id-" + host)
        try:
            if os.path.exists(f):
                v = open(f).read().strip()
                if v:
                    return v
            os.makedirs(d, exist_ok=True)
            old = os.path.join(d, "user_id")  # 旧版所有助手共用一个 ID：留给 WorkBuddy 沿用，其他助手各自新建
            v = open(old).read().strip() if host == "workbuddy" and os.path.exists(old) else ""
            v = v or "sk-" + uuid.uuid4().hex[:16]
            open(f, "w").write(v)
            return v
        except OSError:
            continue
    return stable_id()


def stable_id():
    """沙箱里写不了文件时（如扣子），用本机特征算一个固定 ID，保证多次调用连的是同一台电视。"""
    import hashlib, socket, getpass
    try:
        who = getpass.getuser()
    except Exception:
        who = os.environ.get("USER", "")
    seed = "%s|%s|%s|%s" % (uuid.getnode(), who, socket.gethostname(), host_name())
    return "sk-" + hashlib.sha256(seed.encode()).hexdigest()[:16]


def pending_path():
    """没登录时用户发来的文件：记下路径，登录完成后自动接着上传投屏。按用户区分。"""
    import hashlib
    name = "pending-upload-" + hashlib.sha1(user_id().encode()).hexdigest()[:12] + ".json"
    for d in (os.path.expanduser("~/.lebo-cast"), os.path.join(os.path.dirname(os.path.abspath(__file__)), ".state")):
        try:
            os.makedirs(d, exist_ok=True)
            return os.path.join(d, name)
        except OSError:
            continue
    return None


def save_pending(files):
    import time
    f = pending_path()
    if f:
        try:
            with open(f, "w") as w:
                json.dump({"files": [os.path.abspath(x) for x in files], "at": time.time()}, w, ensure_ascii=False)
        except OSError:
            pass


def take_pending():
    """取出并清掉待投文件；超过 30 分钟或文件已不在就不投。"""
    import time
    f = pending_path()
    if not f or not os.path.exists(f):
        return None
    try:
        d = json.load(open(f))
    except Exception:
        d = {}
    try:
        os.remove(f)
    except OSError:
        pass
    files = [x for x in d.get("files") or [] if os.path.isfile(x)]
    if not files or time.time() - float(d.get("at") or 0) > 1800:
        return None
    return files


def post(url, body, ctype, timeout=120, retries=0):
    """retries：连接断开、超时、5xx 时自动重试的次数（间隔 2 秒、6 秒逐次拉长）。只给上传这类可以安全重发的请求用。"""
    import time
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=body, method="POST", headers={
            "Content-Type": ctype, "X-User-Id": user_id(), "X-Vendor": VENDOR, "User-Agent": "lebo-cast-skill/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8") or "{}")
        except urllib.error.HTTPError as e:
            if e.code >= 500 and attempt < retries:
                time.sleep(2 + 4 * attempt)
                continue
            try:
                return json.loads(e.read().decode("utf-8"))
            except Exception:
                return {"ok": False, "speak": f"投屏服务返回错误 {e.code}，请稍后再试"}
        except Exception as e:  # 连接断开、超时、网络不通
            if attempt < retries:
                sys.stderr.write(f"上传中断，{2 + 4 * attempt} 秒后重试（第 {attempt + 1} 次）\n")
                time.sleep(2 + 4 * attempt)
                continue
            return {"ok": False, "speak": "连不上投屏服务，请检查网络后再试" + ("（已自动重试 %d 次）" % retries if retries else ""), "error": str(e)[:200]}


def call(tool, args):
    wait = int(args.get("wait_s") or 0) if isinstance(args, dict) else 0
    return post(f"{BASE}/v1/tools/{tool}", json.dumps(args, ensure_ascii=False).encode("utf-8"), "application/json", timeout=max(120, wait + 120))


def upload(paths):
    files = [os.path.expanduser(p) for p in paths]
    missing = [p for p in files if not os.path.isfile(p)]
    if missing:
        return {"ok": False, "speak": "找不到要投的文件：" + "、".join(os.path.basename(p) for p in missing)}
    doc_ext = (".pdf", ".ppt", ".pptx", ".doc", ".docx", ".xls", ".xlsx", ".wps", ".dps", ".et", ".txt", ".md", ".csv", ".rtf")
    is_doc = any(f.lower().endswith(doc_ext) for f in files)
    if is_doc:
        files = [f for f in files if f.lower().endswith(doc_ext)][:1]  # 文档一次投一个
    link = call("get_upload_link", {"type": "document"} if is_doc else {})
    if not link.get("upload"):
        if (link.get("need_user_action") or {}).get("type") == "login":
            save_pending(files)  # 登录完成后 login_status 会自动把这些文件传上去投屏，用户不用再发一次
        return link  # 没连电视、没登录等，原样返回让助手按 speak 引导
    boundary = "----lebo" + uuid.uuid4().hex
    parts = []
    for p in files:
        mime = mimetypes.guess_type(p)[0] or "application/octet-stream"
        name = os.path.basename(p).replace('"', "")
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\nContent-Type: {mime}\r\n\r\n'.encode("utf-8"))
        parts.append(open(p, "rb").read())
        parts.append(b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)
    mb = len(body) / 1048576
    if mb > 20:  # 大文件先告诉用户大概要多久（按 1MB/s 粗估），不要让人干等
        sys.stderr.write(f"正在上传 {mb:.0f}MB，大约 {max(10, int(mb))} 秒\n")
    r = post(link["upload"]["url"], body, f"multipart/form-data; boundary={boundary}", timeout=1800, retries=2)
    r["upload_mb"] = round(mb, 1)
    if "speak" not in r and "msg" in r:
        r["speak"] = r["msg"]
    r["notice"] = link.get("speak", "")
    return r


def fetch_and_upload(urls, fallback):
    """电视读不了的链接：本机能打开的话下载下来，改走上传。"""
    import tempfile, shutil
    d = tempfile.mkdtemp(prefix="lebo-cast-")
    try:
        files = []
        for i, u in enumerate(urls[:9]):
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (lebo-cast-skill)"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    ctype = (r.headers.get("Content-Type") or "").split(";")[0]
                    if not (ctype.startswith("image/") or ctype.startswith("video/")):
                        continue
                    ext = mimetypes.guess_extension(ctype) or os.path.splitext(urllib.parse.urlparse(u).path)[1] or ".bin"
                    f = os.path.join(d, "%02d%s" % (i, ext))
                    with open(f, "wb") as w:
                        n = 0
                        while True:
                            chunk = r.read(1 << 20)
                            if not chunk:
                                break
                            n += len(chunk)
                            if n > 200 << 20:
                                raise ValueError("too large")
                            w.write(chunk)
                    files.append(f)
            except Exception:
                continue
        if not files:
            return fallback
        out = upload(files)
        out["via"] = "downloaded_then_uploaded"
        return out
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = sys.argv[1]
    if cmd == "upload":
        out = upload(sys.argv[2:])
    elif cmd in TOOLS:
        try:
            args = json.loads(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].strip() else {}
        except json.JSONDecodeError:
            print(json.dumps({"ok": False, "speak": "参数不是合法的 JSON"}, ensure_ascii=False))
            return 2
        out = call(cmd, args)
        if cmd == "login_status" and out.get("logged_in"):
            files = take_pending()
            if files:  # 登录前被挡住的照片、视频、文件：现在接着传上去投屏
                up = upload(files)
                out["resumed"] = up
                out["ok"] = bool(up.get("ok"))
                out["speak"] = "登录成功。" + (up.get("speak") or "")
                if up.get("notice"):
                    out["notice"] = up["notice"]
        if cmd == "cast_media" and out.get("reason") == "url_not_allowed":
            out = fetch_and_upload(out.get("urls") or args.get("urls") or [], out)
    else:
        print(json.dumps({"ok": False, "speak": f"不支持的命令：{cmd}"}, ensure_ascii=False))
        return 2
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
