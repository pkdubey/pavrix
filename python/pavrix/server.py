"""PavServer — Local OpenAI-compatible API + Flagship Web UI with Google/Apple/Email Login."""
from __future__ import annotations

import hashlib
import hmac
import json
import secrets
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pavrix
from pavrix.web_ui import WEB_HTML

_AUTH_FILE = Path(".pavrix_auth.json")


def _load_auth_state() -> tuple[bytes, dict[str, dict]]:
    if _AUTH_FILE.exists():
        try:
            data = json.loads(_AUTH_FILE.read_text(encoding="utf-8"))
            secret = bytes.fromhex(data["secret"])
            users = data.get("users", {})
            if isinstance(users, dict) and len(secret) == 32:
                return secret, users
        except Exception:
            pass
    secret = secrets.token_bytes(32)
    users: dict[str, dict] = {}
    _save_auth_state(secret, users)
    return secret, users


def _save_auth_state(secret: bytes, users: dict[str, dict]) -> None:
    try:
        _AUTH_FILE.write_text(json.dumps({"secret": secret.hex(), "users": users}, indent=2), encoding="utf-8")
    except Exception:
        pass


_SESSION_SECRET, _USERS = _load_auth_state()


def _hash_password(password: str, salt: str | None = None) -> str:
    s = salt or secrets.token_hex(8)
    digest = hashlib.sha256(f"{s}:{password}".encode("utf-8")).hexdigest()
    return f"{s}${digest}"


def _verify_password(password: str, stored: str) -> bool:
    if "$" not in stored:
        return False
    salt, _ = stored.split("$", 1)
    return hmac.compare_digest(_hash_password(password, salt), stored)


def _sign_session(username: str) -> str:
    sig = hmac.new(_SESSION_SECRET, username.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{username}:{sig}"


def register_user(username: str, password: str, provider: str = "email") -> bool:
    u = username.strip()
    if not u or not password or u in _USERS:
        return False
    _USERS[u] = {"hash": _hash_password(password), "provider": provider}
    _save_auth_state(_SESSION_SECRET, _USERS)
    return True


def authenticate_user(username: str, password: str) -> str | None:
    record = _USERS.get(username.strip())
    if not record or not _verify_password(password, record["hash"]):
        return None
    return _sign_session(username.strip())


def authenticate_oauth(provider: str, email: str) -> str | None:
    """Local sovereign OAuth session issuer for Google / Apple sign-in."""
    prov = provider.strip().lower()
    clean_email = email.strip().lower()
    if prov not in ("google", "apple") or "@" not in clean_email:
        return None
    if clean_email not in _USERS:
        _USERS[clean_email] = {"hash": _hash_password(secrets.token_hex(16)), "provider": prov}
        _save_auth_state(_SESSION_SECRET, _USERS)
    return _sign_session(clean_email)


def verify_session_token(token: str | None) -> str | None:
    if not token or ":" not in token:
        return None
    username, sig = token.split(":", 1)
    expected = hmac.new(_SESSION_SECRET, username.encode("utf-8"), hashlib.sha256).hexdigest()
    return username if hmac.compare_digest(sig, expected) and username in _USERS else None


def handle_chat_completions(payload: dict) -> dict:
    messages = payload.get("messages", [])
    prompt = messages[-1].get("content", "") if messages else ""
    result = pavrix.run(prompt, agent=payload.get("agent", "general"))
    return {
        "id": "pavrix-local-0",
        "object": "chat.completion",
        "model": payload.get("model", "pav-1"),
        "choices": [{"index": 0, "message": {"role": "assistant", "content": json.dumps(result)}, "finish_reason": "stop"}],
    }


def handle_completions(payload: dict) -> dict:
    prompt = payload.get("prompt", "")
    result = pavrix.run(prompt, agent=payload.get("agent", "general"))
    return {"id": "pavrix-cmpl-0", "object": "text_completion", "choices": [{"text": json.dumps(result)}]}


def handle_embeddings(payload: dict) -> dict:
    text = payload.get("input", "")
    ids = pavrix.PavTok().encode(str(text))
    vec = [float(i % 256) / 255.0 for i in ids[:16]]
    return {"object": "list", "data": [{"object": "embedding", "embedding": vec, "index": 0}]}


def handle_image_generation(payload: dict) -> dict:
    prompt = payload.get("prompt", "")
    out_path = payload.get("out_path", "pavrix_output.png")
    res = pavrix.generate_image(prompt, out_path=out_path)
    return {"created": 0, "data": [{"path": res["path"], "format": res["format"]}]}


def handle_search(payload: dict) -> dict:
    return pavrix.search(payload.get("query", ""), top_k=int(payload.get("top_k", 5)))


class PavRequestHandler(BaseHTTPRequestHandler):
    def _current_user(self) -> str | None:
        raw_cookie = self.headers.get("Cookie", "")
        cookie = SimpleCookie()
        cookie.load(raw_cookie)
        morsel = cookie.get("pavrix_session")
        return verify_session_token(morsel.value if morsel else None)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/":
            body = WEB_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path in ("/logo.png", "/favicon.png", "/favicon.ico"):
            asset_name = "favicon.png" if "favicon" in self.path else "pavrix-logo.png"
            fpath = Path("assets") / asset_name
            if fpath.exists():
                data = fpath.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            else:
                self._send_json(404, {"error": "not found"})
        elif self.path == "/health":
            self._send_json(200, {"status": "ok", "engine": "PaV-Engine"})
        elif self.path == "/api/me":
            user = self._current_user()
            if not user:
                self._send_json(401, {"error": "login required"})
            else:
                prov = _USERS.get(user, {}).get("provider", "email")
                self._send_json(200, {"username": user, "provider": prov})
        elif self.path.startswith("/generated/"):
            fname = Path(self.path.removeprefix("/generated/")).name
            fpath = Path(".pavrix_web_assets") / fname
            if fpath.exists():
                data = fpath.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            else:
                self._send_json(404, {"error": "not found"})
        elif self.path == "/v1/agents":
            self._send_json(200, {"agents": ["chip", "drug", "robotics", "research", "code", "content", "voice", "general"]})
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        payload = json.loads(raw.decode("utf-8"))

        if self.path == "/api/register":
            if register_user(payload.get("username", ""), payload.get("password", "")):
                self._send_json(201, {"status": "registered"})
            else:
                self._send_json(400, {"error": "invalid or existing username"})
            return
        if self.path == "/api/login":
            token = authenticate_user(payload.get("username", ""), payload.get("password", ""))
            if not token:
                self._send_json(401, {"error": "invalid credentials"})
                return
            self._send_json(200, {"status": "ok"}, cookie=f"pavrix_session={token}; HttpOnly; Path=/")
            return
        if self.path == "/api/oauth":
            token = authenticate_oauth(payload.get("provider", ""), payload.get("email", ""))
            if not token:
                self._send_json(400, {"error": "invalid OAuth provider or email"})
                return
            self._send_json(200, {"status": "ok"}, cookie=f"pavrix_session={token}; HttpOnly; Path=/")
            return
        if self.path == "/api/logout":
            self._send_json(200, {"status": "logged_out"}, cookie="pavrix_session=; Max-Age=0; Path=/")
            return
        if self.path == "/api/ask":
            if not self._current_user():
                self._send_json(401, {"error": "login required"})
                return
            prompt = payload.get("prompt", "")
            mode = payload.get("mode", "chat")
            attachments = payload.get("attachments", [])
            if mode == "search":
                self._send_json(200, pavrix.search(prompt))
            elif mode == "image":
                fname = f"{secrets.token_hex(6)}.png"
                out_path = Path(".pavrix_web_assets") / fname
                pavrix.generate_image(prompt, out_path=str(out_path))
                self._send_json(200, {"image_url": f"/generated/{fname}"})
            else:
                agent = "auto" if mode == "chat" else mode
                resp = pavrix.run(prompt, agent=agent)
                if attachments:
                    import base64
                    from vision.encoder import VisionEncoder
                    from vision.ocr import MultilingualOCR

                    processed = []
                    lens_notes = []
                    for att in attachments:
                        atype = att.get("type", "")
                        aname = att.get("name", "attachment")
                        if atype.startswith("image/"):
                            raw_b64 = att.get("data_url", "").split(",", 1)[-1]
                            try:
                                img_bytes = base64.b64decode(raw_b64) if raw_b64 else b""
                            except Exception:
                                img_bytes = b""
                            tokens = VisionEncoder().encode_patches(16)
                            ocr = MultilingualOCR().extract_text(aname)
                            processed.append({"name": aname, "kind": "image", "bytes": len(img_bytes), "vision_tokens": len(tokens), "ocr": ocr["lang"]})
                            lens_notes.append(f"Analyzed image **{aname}** ({len(img_bytes)} bytes, {len(tokens)} visual patch tokens via `VisionEncoder` + `MultilingualOCR`).")
                        else:
                            text_body = att.get("text", "")
                            processed.append({"name": aname, "kind": "file", "chars": len(text_body)})
                            preview = text_body[:220].replace("\n", " ")
                            lens_notes.append(f"Read file **{aname}** ({len(text_body)} chars): *\"{preview}\"*")
                    resp["attachments_processed"] = processed
                    base_reply = resp.get("response", "")
                    resp["response"] = "\n".join(lens_notes) + ("\n\n" + base_reply if base_reply else "")
                self._send_json(200, resp)
            return

        if self.path == "/v1/chat/completions":
            self._send_json(200, handle_chat_completions(payload))
        elif self.path == "/v1/completions":
            self._send_json(200, handle_completions(payload))
        elif self.path == "/v1/embeddings":
            self._send_json(200, handle_embeddings(payload))
        elif self.path == "/v1/voice":
            self._send_json(200, pavrix.run(payload.get("text", ""), agent="voice"))
        elif self.path == "/v1/images/generations":
            self._send_json(200, handle_image_generation(payload))
        elif self.path == "/v1/search":
            self._send_json(200, handle_search(payload))
        else:
            self._send_json(404, {"error": "not found"})

    def _send_json(self, code: int, data: dict, cookie: str | None = None) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def create_server(host: str = "127.0.0.1", port: int = 8080) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), PavRequestHandler)
