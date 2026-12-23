"""Flagship Pavrix Web UI — Original Sovereign Design with Centered Empty-State Composer."""

WEB_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pavrix — The Wind of Intelligence</title>
<link rel="icon" type="image/png" href="/favicon.png">
<style>
  :root {
    --bg: #faf9f6;
    --bg-soft: #f3f1ec;
    --surface: #ffffff;
    --surface-2: #eae7e0;
    --border: #e4e1da;
    --text: #1c1917;
    --muted: #78716c;
    --accent: #0284c7;
    --accent-soft: #e0f2fe;
    --saffron: #ea580c;
    --success: #059669;
    --shadow: 0 10px 32px rgba(28, 25, 23, 0.06);
  }
  body.dark {
    --bg: #0c0e14;
    --bg-soft: #131620;
    --surface: #161a26;
    --surface-2: #1f2433;
    --border: rgba(148, 163, 184, 0.15);
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-soft: rgba(56, 189, 248, 0.14);
    --success: #34d399;
    --shadow: 0 16px 40px rgba(0, 0, 0, 0.45);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    background: var(--bg);
    color: var(--text);
    height: 100vh;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }

  /* ── AUTH PAGE ─────────────────────────────────────────── */
  #auth-screen {
    display: flex;
    height: 100vh;
    width: 100%;
    background:
      radial-gradient(800px 450px at 14% 18%, rgba(2, 132, 199, 0.07), transparent 60%),
      radial-gradient(700px 450px at 86% 82%, rgba(234, 88, 12, 0.06), transparent 60%),
      var(--bg);
  }
  .auth-hero {
    flex: 1.1;
    padding: 56px 64px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border-right: 1px solid var(--border);
  }
  .brand-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    border-radius: 999px;
    background: var(--accent-soft);
    font-size: 12px;
    font-weight: 700;
    color: var(--accent);
    width: fit-content;
  }
  .hero-copy h1 {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: clamp(38px, 4.2vw, 54px);
    line-height: 1.08;
    letter-spacing: -0.02em;
    font-weight: 500;
    margin-bottom: 16px;
  }
  .hero-copy h1 span {
    background: linear-gradient(135deg, #0284c7 0%, #4f46e5 55%, #ea580c 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .hero-copy p { font-size: 16px; line-height: 1.65; color: var(--muted); max-width: 470px; margin-bottom: 28px; }
  .hero-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 220px)); gap: 12px; }
  .hero-stat { background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 14px 16px; }
  .hero-stat strong { display: block; font-size: 14px; margin-bottom: 2px; }
  .hero-stat span { font-size: 12px; color: var(--muted); }
  .hero-foot { font-size: 12px; color: var(--muted); }

  .auth-pane { flex: 0.9; display: flex; align-items: center; justify-content: center; padding: 32px; }
  .auth-card {
    width: 100%;
    max-width: 396px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 32px;
    box-shadow: var(--shadow);
  }
  .auth-tabs {
    display: grid;
    grid-template-columns: 1fr 1fr;
    background: var(--bg-soft);
    padding: 4px;
    border-radius: 10px;
    margin-bottom: 20px;
  }
  .auth-tab {
    padding: 8px;
    border: none;
    background: transparent;
    color: var(--muted);
    font-size: 13px;
    font-weight: 600;
    border-radius: 7px;
    cursor: pointer;
  }
  .auth-tab.active { background: var(--surface); color: var(--text); box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
  .oauth-btn {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 11px 14px;
    border-radius: 11px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    margin-bottom: 10px;
  }
  .oauth-btn:hover { background: var(--bg-soft); }
  .divider { display: flex; align-items: center; gap: 12px; margin: 14px 0; font-size: 12px; color: var(--muted); }
  .divider::before, .divider::after { content: ""; flex: 1; height: 1px; background: var(--border); }
  .field { margin-bottom: 12px; }
  .field label { display: block; font-size: 12px; font-weight: 500; color: var(--muted); margin-bottom: 5px; }
  .field input {
    width: 100%;
    padding: 10px 12px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--bg);
    color: var(--text);
    font-size: 14px;
    outline: none;
  }
  .field input:focus { border-color: var(--accent); background: var(--surface); }
  .primary-btn {
    width: 100%;
    padding: 11px;
    border-radius: 11px;
    border: none;
    background: var(--text);
    color: var(--bg);
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    margin-top: 6px;
  }
  .primary-btn:hover { opacity: 0.9; }
  .auth-err { color: #dc2626; font-size: 12.5px; min-height: 18px; margin-top: 6px; }
  .auth-note { font-size: 11.5px; color: var(--muted); margin-top: 14px; text-align: center; }

  .modal-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.42);
    backdrop-filter: blur(4px);
    align-items: center;
    justify-content: center;
    z-index: 60;
  }
  .modal-card {
    width: 390px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 24px;
    box-shadow: var(--shadow);
  }
  .modal-card h3 { font-size: 16px; margin-bottom: 6px; }
  .modal-card p { font-size: 13px; color: var(--muted); margin-bottom: 14px; }

  /* ── WORKSPACE ─────────────────────────────────────────── */
  #app-screen { display: none; height: 100vh; width: 100%; }
  .sidebar {
    width: 260px;
    background: var(--bg-soft);
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    padding: 14px 12px;
    gap: 8px;
    transition: width 0.2s, padding 0.2s;
    position: relative;
  }
  .sidebar.collapsed { width: 0; padding: 0; overflow: hidden; border-right: none; }
  .side-header { display: flex; align-items: center; justify-content: space-between; padding: 4px 6px 8px; }
  .logo-mark { font-weight: 700; font-size: 16px; letter-spacing: -0.02em; display: flex; align-items: center; gap: 7px; }
  .new-chat-btn {
    width: 100%;
    padding: 9px 12px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    font-size: 13.5px;
    font-weight: 500;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .new-chat-btn:hover { background: var(--surface-2); }
  .chat-filter {
    width: 100%;
    padding: 7px 10px;
    border-radius: 8px;
    border: 1px solid transparent;
    background: transparent;
    color: var(--text);
    font-size: 13px;
    outline: none;
  }
  .chat-filter:focus { background: var(--surface); border-color: var(--border); }
  .side-label { font-size: 11px; font-weight: 600; color: var(--muted); padding: 6px 8px 2px; }
  .history-list { flex: 1; overflow-y: auto; display: flex; flex-direction: column; gap: 2px; }
  .history-item {
    padding: 7px 8px;
    border-radius: 8px;
    font-size: 13px;
    color: var(--muted);
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
  }
  .history-title { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; flex: 1; }
  .history-del {
    border: none;
    background: transparent;
    color: var(--muted);
    cursor: pointer;
    font-size: 11.5px;
    padding: 2px 5px;
    border-radius: 5px;
    opacity: 0;
  }
  .history-item:hover .history-del { opacity: 0.7; }
  .history-del:hover { opacity: 1 !important; color: #dc2626; }
  .history-item:hover, .history-item.active { background: var(--surface-2); color: var(--text); }

  .user-trigger {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px;
    border-radius: 10px;
    cursor: pointer;
    border-top: 1px solid var(--border);
    margin-top: 4px;
  }
  .user-trigger:hover { background: var(--surface-2); }
  .user-meta { display: flex; align-items: center; gap: 9px; min-width: 0; }
  .avatar {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: linear-gradient(135deg, #0284c7, #ea580c);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 12px;
    color: #fff;
    flex-shrink: 0;
  }
  .user-name { font-size: 13px; font-weight: 600; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .user-prov { font-size: 11px; color: var(--muted); }

  .user-menu {
    display: none;
    position: absolute;
    bottom: 62px;
    left: 12px;
    right: 12px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 6px;
    box-shadow: var(--shadow);
    z-index: 30;
  }
  .menu-item {
    width: 100%;
    padding: 8px 10px;
    border: none;
    background: transparent;
    color: var(--text);
    font-size: 13px;
    text-align: left;
    border-radius: 8px;
    cursor: pointer;
    display: flex;
    justify-content: space-between;
  }
  .menu-item:hover { background: var(--bg-soft); }

  /* Main Stage */
  .workspace { flex: 1; display: flex; flex-direction: column; min-width: 0; background: var(--bg); }
  .topbar {
    height: 52px;
    padding: 0 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .icon-btn {
    padding: 6px 9px;
    border-radius: 8px;
    border: none;
    background: transparent;
    color: var(--muted);
    font-size: 14px;
    cursor: pointer;
  }
  .icon-btn:hover { background: var(--surface-2); color: var(--text); }
  .status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-radius: 999px;
    background: var(--surface);
    border: 1px solid var(--border);
    font-size: 11.5px;
    color: var(--muted);
  }
  .dot { width: 6px; height: 6px; border-radius: 50%; background: var(--success); }

  /* Centered Empty-State vs Active Chat State */
  .stage {
    flex: 1;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }
  .stage.is-empty {
    justify-content: center;
    align-items: center;
    padding-bottom: 6vh;
  }
  .chat-scroll {
    flex: 1;
    overflow-y: auto;
    padding: 20px 24px;
    width: 100%;
    display: none;
  }
  .stage:not(.is-empty) .chat-scroll { display: block; }
  .chat-container { max-width: 720px; width: 100%; margin: 0 auto; display: flex; flex-direction: column; gap: 22px; }

  .welcome-head {
    text-align: center;
    margin-bottom: 24px;
    padding: 0 20px;
  }
  .stage:not(.is-empty) .welcome-head { display: none; }
  .welcome-head h2 {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: clamp(28px, 3.2vw, 36px);
    font-weight: 500;
    letter-spacing: -0.02em;
    display: inline-flex;
    align-items: center;
    gap: 12px;
  }
  .emblem {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    background: linear-gradient(135deg, #0284c7, #ea580c);
    color: #fff;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
  }

  .composer-area {
    width: 100%;
    max-width: 720px;
    margin: 0 auto;
    padding: 0 20px 18px;
    position: relative;
  }
  .composer-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 14px 16px 10px;
    box-shadow: var(--shadow);
  }
  .composer-box:focus-within { border-color: #cbd5e1; }
  .attach-strip { display: none; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
  .attach-chip {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 5px 10px;
    border-radius: 10px;
    background: var(--bg-soft);
    border: 1px solid var(--border);
    font-size: 12px;
  }
  .attach-chip img { width: 28px; height: 28px; object-fit: cover; border-radius: 6px; }
  .attach-rm { border: none; background: transparent; color: var(--muted); cursor: pointer; font-weight: 700; }

  .composer-box textarea {
    width: 100%;
    background: transparent;
    border: none;
    color: var(--text);
    font-family: inherit;
    font-size: 15px;
    resize: none;
    outline: none;
    max-height: 160px;
    line-height: 1.5;
  }
  .composer-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 10px;
    gap: 8px;
  }
  .bar-left, .bar-right { display: flex; align-items: center; gap: 6px; }
  .plus-btn {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    border: 1px solid var(--border);
    background: transparent;
    color: var(--text);
    font-size: 17px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .plus-btn:hover { background: var(--bg-soft); }
  .attach-menu {
    display: none;
    position: absolute;
    bottom: 66px;
    left: 24px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 6px;
    box-shadow: var(--shadow);
    width: 210px;
    z-index: 35;
  }
  .mode-chip {
    padding: 5px 11px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: transparent;
    color: var(--muted);
    font-size: 12.5px;
    font-weight: 500;
    cursor: pointer;
  }
  .mode-chip.active { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 600; }
  .model-select {
    border: none;
    background: transparent;
    color: var(--muted);
    font-size: 12.5px;
    font-weight: 500;
    cursor: pointer;
    outline: none;
    padding: 4px 6px;
    border-radius: 8px;
  }
  .model-select:hover { background: var(--bg-soft); color: var(--text); }
  .send-btn {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    border: none;
    background: var(--text);
    color: var(--bg);
    font-size: 15px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .suggest-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    margin-top: 16px;
  }
  .stage:not(.is-empty) .suggest-row { display: none; }
  .suggest-pill {
    padding: 7px 14px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--muted);
    font-size: 13px;
    cursor: pointer;
  }
  .suggest-pill:hover { border-color: var(--accent); color: var(--text); }

  /* Messages */
  .msg-row { display: flex; gap: 14px; align-items: flex-start; }
  .msg-row.user { justify-content: flex-end; }
  .msg-avatar {
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background: linear-gradient(135deg, #0284c7, #ea580c);
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    flex-shrink: 0;
    margin-top: 2px;
  }
  .bubble-user {
    max-width: 78%;
    padding: 10px 16px;
    border-radius: 18px;
    border-bottom-right-radius: 4px;
    background: var(--surface-2);
    font-size: 14.5px;
    line-height: 1.55;
    white-space: pre-wrap;
  }
  .bubble-bot { flex: 1; font-size: 15px; line-height: 1.68; min-width: 0; }
  .code-block {
    background: var(--bg-soft);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 14px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 13px;
    overflow-x: auto;
    margin-top: 10px;
  }
  .search-card {
    padding: 12px 14px;
    border-radius: 12px;
    background: var(--surface);
    border: 1px solid var(--border);
    margin-top: 8px;
  }
  .search-card a { color: var(--accent); font-weight: 600; text-decoration: none; font-size: 14px; }
  .search-url { font-size: 11.5px; color: var(--success); margin: 2px 0 4px; }
  .rel-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
  .rel-chip {
    padding: 4px 10px;
    border-radius: 999px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    font-size: 12px;
    color: var(--accent);
    cursor: pointer;
  }
  @keyframes pulse { 0%,100%{opacity:.4} 50%{opacity:1} }
  .thinking { color: var(--muted); font-size: 13.5px; animation: pulse 1.2s infinite; }

  @media (max-width: 860px) {
    .auth-hero { display: none; }
    .sidebar { position: fixed; z-index: 40; height: 100vh; }
  }
</style>
</head>
<body>

<!-- ── AUTH SCREEN ────────────────────────────────────────── -->
<div id="auth-screen">
  <div class="auth-hero">
    <div class="brand-pill"><img src="/logo.png" alt="Pavrix" style="width:18px;height:18px;object-fit:contain"> PAVRIX · SOFTBENDERAI</div>
    <div class="hero-copy">
      <h1>The Wind of <span>Intelligence.</span></h1>
      <p>India's sovereign, from-scratch AI platform — unifying PaV-1/7/70, 22 scheduled Indian languages, native image synthesis, sovereign search, and multimodal vision.</p>
      <div class="hero-grid">
        <div class="hero-stat"><strong>PaV-1 → PaV-70</strong><span>Hybrid MoE + Selective SSM</span></div>
        <div class="hero-stat"><strong>PavTok 128K</strong><span>22 Indian Languages Native</span></div>
        <div class="hero-stat"><strong>PavSearch + Vision</strong><span>Web Search &amp; Lens Capture</span></div>
        <div class="hero-stat"><strong>Zero Telemetry</strong><span>100% Local &amp; Sovereign</span></div>
      </div>
    </div>
    <div class="hero-foot">Built from scratch by Pavan Kumar Dubey · v0.0.1-pre-alpha</div>
  </div>

  <div class="auth-pane">
    <div class="auth-card">
      <div class="auth-tabs">
        <button class="auth-tab active" id="tab-login" onclick="setAuthMode('login')">Sign In</button>
        <button class="auth-tab" id="tab-reg" onclick="setAuthMode('register')">Create Account</button>
      </div>

      <button class="oauth-btn" onclick="openOAuth('google')">
        <svg width="18" height="18" viewBox="0 0 48 48"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>
        Continue with Google
      </button>

      <button class="oauth-btn" onclick="openOAuth('apple')">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M16.365 1.43c0 1.14-.493 2.27-1.177 3.08-.744.9-1.99 1.57-2.987 1.57-.12 0-.23-.02-.3-.03-.01-.06-.04-.22-.04-.39 0-1.15.572-2.27 1.206-2.98.804-.94 2.142-1.64 3.248-1.68.03.13.05.28.05.43zm4.565 15.71c-.03.07-.463 1.58-1.518 3.12-.945 1.34-1.94 2.71-3.43 2.71-1.517 0-1.9-.88-3.63-.88-1.698 0-2.302.91-3.67.91-1.377 0-2.332-1.26-3.428-2.8-1.287-1.82-2.323-4.63-2.323-7.28 0-4.28 2.797-6.55 5.552-6.55 1.448 0 2.675.95 3.6.95.865 0 2.222-1.01 3.902-1.01.613 0 2.886.06 4.374 2.19-.13.09-2.383 1.37-2.383 4.19 0 3.26 2.854 4.42 2.955 4.45z"/></svg>
        Continue with Apple
      </button>

      <div class="divider">or continue with email</div>

      <div class="field">
        <label>Email or Username</label>
        <input id="email-in" type="text" placeholder="you@example.com">
      </div>
      <div class="field">
        <label>Password</label>
        <input id="pass-in" type="password" placeholder="••••••••" onkeydown="if(event.key==='Enter')submitEmailAuth()">
      </div>
      <div class="auth-err" id="auth-err"></div>
      <button class="primary-btn" id="auth-submit-btn" onclick="submitEmailAuth()">Sign In to Pavrix</button>
      <div class="auth-note">Persistent local sovereign authentication</div>
    </div>
  </div>
</div>

<!-- ── OAUTH MODAL ────────────────────────────────────────── -->
<div class="modal-backdrop" id="oauth-modal">
  <div class="modal-card">
    <h3 id="oauth-title">Continue with Google</h3>
    <p>Enter your email to sign in via local sovereign OAuth session.</p>
    <div class="field">
      <label>Email Address</label>
      <input id="oauth-email" type="email" placeholder="name@gmail.com" onkeydown="if(event.key==='Enter')confirmOAuth()">
    </div>
    <button class="primary-btn" onclick="confirmOAuth()">Continue</button>
    <button class="oauth-btn" style="margin-top:8px;margin-bottom:0" onclick="closeOAuth()">Cancel</button>
  </div>
</div>

<!-- ── CAMERA MODAL ───────────────────────────────────────── -->
<div class="modal-backdrop" id="cam-modal">
  <div class="modal-card" style="width:440px">
    <h3>📷 Pavrix Lens Capture</h3>
    <p>Capture a photo to ask Pavrix about it.</p>
    <video id="cam-video" autoplay playsinline style="width:100%;border-radius:12px;background:#000;margin-bottom:12px"></video>
    <canvas id="cam-canvas" style="display:none"></canvas>
    <button class="primary-btn" onclick="capturePhoto()">Capture &amp; Attach</button>
    <button class="oauth-btn" style="margin-top:8px;margin-bottom:0" onclick="closeCamera()">Cancel</button>
  </div>
</div>

<!-- ── WORKSPACE APP ──────────────────────────────────────── -->
<div id="app-screen">
  <aside class="sidebar" id="sidebar">
    <div class="side-header">
      <div class="logo-mark"><img src="/logo.png" alt="Pavrix" style="width:24px;height:24px;object-fit:contain"> Pavrix</div>
    </div>
    <button class="new-chat-btn" onclick="newChat()"><span>＋</span> New chat</button>
    <input class="chat-filter" id="chat-filter" oninput="renderHistory()" placeholder="🔍 Search chats...">
    <div class="side-label">Recents</div>
    <div class="history-list" id="history-list"></div>

    <div class="user-menu" id="user-menu">
      <button class="menu-item" onclick="toggleTheme()"><span>Appearance</span><span id="theme-label">Dark</span></button>
      <button class="menu-item" onclick="clearHistory()"><span>Clear all chats</span><span>🗑️</span></button>
      <button class="menu-item" onclick="logout()" style="color:#dc2626"><span>Log out</span><span>↪</span></button>
    </div>

    <div class="user-trigger" onclick="toggleUserMenu()">
      <div class="user-meta">
        <div class="avatar" id="u-avatar">P</div>
        <div style="min-width:0">
          <div class="user-name" id="u-name">User</div>
          <div class="user-prov" id="u-prov">Sovereign</div>
        </div>
      </div>
      <span style="color:var(--muted);font-size:12px">⋮</span>
    </div>
  </aside>

  <main class="workspace">
    <header class="topbar">
      <button class="icon-btn" onclick="document.getElementById('sidebar').classList.toggle('collapsed')" title="Toggle sidebar">☰</button>
      <div class="status-pill"><span class="dot"></span> Pavrix Local</div>
    </header>

    <div class="stage is-empty" id="stage">
      <div class="chat-scroll" id="chat-scroll">
        <div class="chat-container" id="chat-container"></div>
      </div>

      <div class="welcome-head">
        <h2><img src="/logo.png" alt="Pavrix" style="width:40px;height:40px;object-fit:contain"><span id="welcome-title">How can Pavrix help today?</span></h2>
      </div>

      <div class="composer-area">
        <div class="attach-menu" id="attach-menu">
          <button class="menu-item" onclick="triggerFile()"><span>📎 Upload image or file</span></button>
          <button class="menu-item" onclick="closeAttachMenu();openCamera()"><span>📷 Capture with camera</span></button>
        </div>
        <input type="file" id="file-in" multiple accept="image/*,.txt,.py,.md,.json,.csv,.pdf,.v,.rs" style="display:none" onchange="handleFiles(this.files)">

        <div class="composer-box">
          <div class="attach-strip" id="attach-strip"></div>
          <textarea id="prompt-in" rows="1" placeholder="How can I help you today?" onkeydown="if(event.key==='Enter'&&!event.shiftKey){event.preventDefault();sendPrompt();}"></textarea>
          <div class="composer-bar">
            <div class="bar-left">
              <button class="plus-btn" onclick="toggleAttachMenu()" title="Attach file, image, or camera">＋</button>
              <button class="mode-chip" id="btn-search" onclick="toggleTool('search')">🔍 Search</button>
              <button class="mode-chip" id="btn-image" onclick="toggleTool('image')">🎨 Image</button>
            </div>
            <div class="bar-right">
              <select class="model-select" id="model-tier">
                <option value="pav-1">PaV-1 (1B)</option>
                <option value="pav-7">PaV-7 (7B MoE)</option>
                <option value="pav-70">PaV-70 (70B)</option>
              </select>
              <button class="icon-btn" id="btn-voice" onclick="toggleVoice()" title="Voice input">🎙️</button>
              <button class="send-btn" onclick="sendPrompt()" title="Send">↑</button>
            </div>
          </div>
        </div>

        <div class="suggest-row">
          <button class="suggest-pill" onclick="quickAsk('chat','write a program in fibonacci series in php')"></> Code</button>
          <button class="suggest-pill" onclick="quickAsk('search','PavTok Hindi')">🔍 Search</button>
          <button class="suggest-pill" onclick="quickAsk('image','Futuristic Indian semiconductor fab at sunset')">🎨 Create Image</button>
          <button class="suggest-pill" onclick="quickAsk('chat','Design an 8-bit saturating adder in Verilog')">🖥️ Silicon</button>
          <button class="suggest-pill" onclick="quickAsk('chat','what is quantum computing')">🔬 Learn</button>
        </div>
      </div>
    </div>
  </main>
</div>

<script>
let authMode = 'login';
let activeMode = 'chat';
let oauthProvider = 'google';
let chats = JSON.parse(localStorage.getItem('pavrix_chats') || '[]');
let currentChatId = null;
let pendingAttachments = [];
let camStream = null;
let recognition = null;

function toggleTheme() {
  const isDark = document.body.classList.toggle('dark');
  document.getElementById('theme-label').textContent = isDark ? 'Light' : 'Dark';
  toggleUserMenu(false);
}

function toggleUserMenu(force) {
  const m = document.getElementById('user-menu');
  m.style.display = (force === false || m.style.display === 'block') ? 'none' : 'block';
}

function toggleAttachMenu() {
  const m = document.getElementById('attach-menu');
  m.style.display = m.style.display === 'block' ? 'none' : 'block';
}
function closeAttachMenu() { document.getElementById('attach-menu').style.display = 'none'; }
function triggerFile() { closeAttachMenu(); document.getElementById('file-in').click(); }

function setAuthMode(m) {
  authMode = m;
  document.getElementById('tab-login').classList.toggle('active', m === 'login');
  document.getElementById('tab-reg').classList.toggle('active', m === 'register');
  document.getElementById('auth-submit-btn').textContent = m === 'login' ? 'Sign In to Pavrix' : 'Create Pavrix Account';
  document.getElementById('auth-err').textContent = '';
}

function openOAuth(provider) {
  oauthProvider = provider;
  document.getElementById('oauth-title').textContent = provider === 'google' ? 'Continue with Google' : 'Continue with Apple';
  document.getElementById('oauth-email').placeholder = provider === 'google' ? 'you@gmail.com' : 'you@icloud.com';
  document.getElementById('oauth-modal').style.display = 'flex';
  document.getElementById('oauth-email').focus();
}
function closeOAuth() { document.getElementById('oauth-modal').style.display = 'none'; }

async function confirmOAuth() {
  const email = document.getElementById('oauth-email').value.trim();
  if (!email) return;
  const r = await fetch('/api/oauth', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({provider: oauthProvider, email})});
  if (r.ok) { closeOAuth(); await checkSession(); }
}

async function submitEmailAuth() {
  const username = document.getElementById('email-in').value.trim();
  const password = document.getElementById('pass-in').value;
  const url = authMode === 'login' ? '/api/login' : '/api/register';
  const r = await fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({username, password})});
  const d = await r.json();
  if (!r.ok) { document.getElementById('auth-err').textContent = d.error || 'Authentication failed'; return; }
  if (authMode === 'register') { authMode = 'login'; return submitEmailAuth(); }
  await checkSession();
}

async function checkSession() {
  const r = await fetch('/api/me');
  if (!r.ok) return;
  const d = await r.json();
  document.getElementById('auth-screen').style.display = 'none';
  document.getElementById('app-screen').style.display = 'flex';
  const shortName = d.username.split('@')[0];
  document.getElementById('welcome-title').textContent = `Namaste, ${shortName}. What's next?`;
  document.getElementById('u-name').textContent = d.username;
  document.getElementById('u-prov').textContent = (d.provider || 'email').toUpperCase();
  document.getElementById('u-avatar').textContent = (shortName[0] || 'P').toUpperCase();
  renderHistory();
}

async function logout() {
  await fetch('/api/logout', {method: 'POST'});
  location.reload();
}

function toggleTool(tool) {
  activeMode = (activeMode === tool) ? 'chat' : tool;
  document.getElementById('btn-search').classList.toggle('active', activeMode === 'search');
  document.getElementById('btn-image').classList.toggle('active', activeMode === 'image');
}

function toggleVoice() {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) { alert('Speech recognition is supported in Chrome / Edge.'); return; }
  const btn = document.getElementById('btn-voice');
  if (recognition) { recognition.stop(); recognition = null; btn.textContent = '🎙️'; return; }
  recognition = new SR();
  recognition.lang = 'en-IN';
  recognition.interimResults = true;
  btn.textContent = '🔴';
  recognition.onresult = (e) => {
    const transcript = Array.from(e.results).map(r => r[0].transcript).join('');
    document.getElementById('prompt-in').value = transcript;
    if (e.results[e.results.length - 1].isFinal) {
      recognition.stop(); recognition = null; btn.textContent = '🎙️'; sendPrompt();
    }
  };
  recognition.onerror = () => { recognition = null; btn.textContent = '🎙️'; };
  recognition.start();
}

function renderAttachments() {
  const strip = document.getElementById('attach-strip');
  if (!pendingAttachments.length) { strip.style.display = 'none'; strip.innerHTML = ''; return; }
  strip.style.display = 'flex';
  strip.innerHTML = pendingAttachments.map((a, i) => {
    const thumb = a.type.startsWith('image/') && a.data_url ? `<img src="${a.data_url}">` : '📄';
    return `<div class="attach-chip">${thumb}<span>${a.name.replace(/</g,'&lt;')}</span><button class="attach-rm" onclick="removeAttachment(${i})">×</button></div>`;
  }).join('');
}
function removeAttachment(i) { pendingAttachments.splice(i, 1); renderAttachments(); }

function handleFiles(fileList) {
  Array.from(fileList).forEach(file => {
    const reader = new FileReader();
    if (file.type.startsWith('image/')) {
      reader.onload = () => { pendingAttachments.push({name: file.name, type: file.type, data_url: reader.result}); renderAttachments(); };
      reader.readAsDataURL(file);
    } else {
      reader.onload = () => { pendingAttachments.push({name: file.name, type: file.type || 'text/plain', text: String(reader.result).slice(0, 4000)}); renderAttachments(); };
      reader.readAsText(file);
    }
  });
  document.getElementById('file-in').value = '';
}

async function openCamera() {
  try {
    camStream = await navigator.mediaDevices.getUserMedia({video: true});
    document.getElementById('cam-video').srcObject = camStream;
    document.getElementById('cam-modal').style.display = 'flex';
  } catch (e) { alert('Camera unavailable: ' + e.message); }
}
function closeCamera() {
  if (camStream) { camStream.getTracks().forEach(t => t.stop()); camStream = null; }
  document.getElementById('cam-modal').style.display = 'none';
}
function capturePhoto() {
  const v = document.getElementById('cam-video'), c = document.getElementById('cam-canvas');
  c.width = v.videoWidth || 640; c.height = v.videoHeight || 480;
  c.getContext('2d').drawImage(v, 0, 0, c.width, c.height);
  pendingAttachments.push({name: 'camera_capture.png', type: 'image/png', data_url: c.toDataURL('image/png')});
  renderAttachments(); closeCamera();
}

function newChat() {
  currentChatId = null;
  document.getElementById('chat-container').innerHTML = '';
  document.getElementById('stage').classList.add('is-empty');
  renderHistory();
}

function renderHistory() {
  const list = document.getElementById('history-list');
  const q = (document.getElementById('chat-filter')?.value || '').toLowerCase();
  list.innerHTML = chats.slice().reverse().filter(c => !q || c.title.toLowerCase().includes(q)).map(c =>
    `<div class="history-item ${c.id===currentChatId?'active':''}" onclick="loadChat('${c.id}')"><span class="history-title">${c.title.replace(/</g,'&lt;')}</span><button class="history-del" onclick="event.stopPropagation();deleteChat('${c.id}')" title="Delete">🗑️</button></div>`
  ).join('');
}

function deleteChat(id) {
  chats = chats.filter(c => c.id !== id);
  localStorage.setItem('pavrix_chats', JSON.stringify(chats));
  if (currentChatId === id) newChat(); else renderHistory();
}

function clearHistory() {
  chats = [];
  localStorage.removeItem('pavrix_chats');
  toggleUserMenu(false);
  newChat();
}

function loadChat(id) {
  const chat = chats.find(c => c.id === id);
  if (!chat) return;
  currentChatId = id;
  document.getElementById('stage').classList.remove('is-empty');
  const c = document.getElementById('chat-container');
  c.innerHTML = '';
  chat.messages.forEach(m => appendBubble(m.role, m.html));
  renderHistory();
}

function appendBubble(role, html) {
  document.getElementById('stage').classList.remove('is-empty');
  const c = document.getElementById('chat-container');
  const row = document.createElement('div');
  row.className = 'msg-row ' + role;
  row.innerHTML = role === 'user'
    ? `<div class="bubble-user">${html}</div>`
    : `<div class="msg-avatar" style="background:var(--surface);border:1px solid var(--border)"><img src="/logo.png" alt="P" style="width:20px;height:20px;object-fit:contain"></div><div class="bubble-bot">${html}</div>`;
  c.appendChild(row);
  const sc = document.getElementById('chat-scroll');
  sc.scrollTop = sc.scrollHeight;
}

function saveMessage(titleHint, role, html) {
  if (!currentChatId) {
    currentChatId = String(Date.now());
    chats.push({id: currentChatId, title: titleHint.slice(0, 34), messages: []});
  }
  const chat = chats.find(c => c.id === currentChatId);
  chat.messages.push({role, html});
  localStorage.setItem('pavrix_chats', JSON.stringify(chats.slice(-25)));
  renderHistory();
}

function quickAsk(mode, prompt) {
  activeMode = (mode === 'search' || mode === 'image') ? mode : 'chat';
  document.getElementById('btn-search').classList.toggle('active', activeMode === 'search');
  document.getElementById('btn-image').classList.toggle('active', activeMode === 'image');
  document.getElementById('prompt-in').value = prompt;
  sendPrompt();
}

function copyText(btn) {
  const txt = btn.parentElement.parentElement.innerText.replace(/Copy|🔊/g, '').trim();
  navigator.clipboard.writeText(txt);
  btn.textContent = 'Copied';
  setTimeout(() => { btn.textContent = 'Copy'; }, 1200);
}

function speakText(btn) {
  if (!window.speechSynthesis) return;
  const txt = btn.parentElement.parentElement.innerText.replace(/Copy|🔊/g, '').trim();
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(new SpeechSynthesisUtterance(txt));
}

function formatBotResponse(d) {
  if (d.image_url) {
    return `<div style="font-size:12px;font-weight:700;color:var(--muted);margin-bottom:6px">Pavrix · PavDiffusion</div><img src="${d.image_url}" style="max-width:300px;border-radius:12px;border:1px solid var(--border)">`;
  }
  if (d.results) {
    const cards = d.results.map(x => `<div class="search-card"><a href="${x.url}" target="_blank">${x.title}</a><div class="search-url">${x.url}</div><div>${x.snippet}</div></div>`).join('');
    const chips = (d.related_queries || []).map(q => `<span class="rel-chip" onclick="quickAsk('search','${q.replace(/'/g,'')}')">${q}</span>`).join('');
    return `<div style="font-size:12px;font-weight:700;color:var(--muted);margin-bottom:6px">Pavrix · PavSearch</div>${cards || '<div>No matches found.</div>'}` + (chips ? `<div class="rel-chips">${chips}</div>` : '');
  }
  if (d.response) {
    const htmlText = d.response
      .replace(/</g, '&lt;')
      .replace(/```(\w*)\n([\s\S]*?)```/g, '<div class="code-block"><div style="display:flex;justify-content:space-between;align-items:center;font-size:11px;color:var(--muted);margin-bottom:6px;padding-bottom:4px;border-bottom:1px solid var(--border)"><span>$1</span><button class="icon-btn" onclick="navigator.clipboard.writeText(this.parentElement.nextElementSibling.innerText);this.textContent=\'Copied\'" style="font-size:11px;padding:2px 6px">Copy code</button></div><pre style="margin:0;white-space:pre-wrap">$2</pre></div>')
      .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.+?)\*/g, '<em>$1</em>')
      .replace(/`([^`]+)`/g, '<code style="background:var(--surface-2);padding:2px 5px;border-radius:5px;font-size:13px">$1</code>')
      .replace(/\n/g, '<br>');
    return `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px"><span style="font-size:12px;font-weight:700;color:var(--muted)">Pavrix</span><div><button class="icon-btn" onclick="speakText(this)" title="Read aloud" style="font-size:12px">🔊</button><button class="icon-btn" onclick="copyText(this)" style="font-size:11px">Copy</button></div></div><div>${htmlText}</div>`;
  }
  return `<div class="code-block">${JSON.stringify(d, null, 2)}</div>`;
}

async function sendPrompt() {
  const inp = document.getElementById('prompt-in');
  const prompt = inp.value.trim();
  if (!prompt && !pendingAttachments.length) return;
  inp.value = '';
  const atts = pendingAttachments.slice();
  pendingAttachments = [];
  renderAttachments();

  const attHtml = atts.map(a =>
    a.type.startsWith('image/') && a.data_url
      ? `<div style="margin-bottom:6px"><img src="${a.data_url}" style="max-width:200px;border-radius:10px;display:block"></div>`
      : `<div style="font-size:12px;opacity:0.85;margin-bottom:4px">📄 ${a.name.replace(/</g,'&lt;')}</div>`
  ).join('');
  const safePrompt = attHtml + (prompt ? prompt.replace(/</g, '&lt;') : '');
  appendBubble('user', safePrompt);
  saveMessage(prompt || atts[0].name, 'user', safePrompt);

  const c = document.getElementById('chat-container');
  const thinkingRow = document.createElement('div');
  thinkingRow.className = 'msg-row bot';
  thinkingRow.innerHTML = `<div class="msg-avatar" style="background:var(--surface);border:1px solid var(--border)"><img src="/logo.png" alt="P" style="width:20px;height:20px;object-fit:contain"></div><div class="bubble-bot"><span class="thinking">Pavrix is thinking...</span></div>`;
  c.appendChild(thinkingRow);
  document.getElementById('chat-scroll').scrollTop = document.getElementById('chat-scroll').scrollHeight;

  const r = await fetch('/api/ask', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({prompt, mode: activeMode, model: document.getElementById('model-tier').value, attachments: atts})
  });
  const d = await r.json();
  thinkingRow.remove();
  const botHtml = formatBotResponse(d);
  appendBubble('bot', botHtml);
  saveMessage(prompt || atts[0].name, 'bot', botHtml);
}

checkSession();
</script>
</body>
</html>
"""
