"""Build dashboard/main.js from dashboard/source.html.

FlexiFunnels rewrites inline <script> code when it saves a page (it collapses whitespace and has
broken identifiers), so the page only embeds dashboard/dashboard.html (two lines). That loads dashboard/app.js,
a small fixed loader, which looks up the newest commit and loads main.js for exactly that commit from jsDelivr
(jsDelivr and browsers cache @main for up to 7 days, a commit-pinned URL is always current).
source.html is the editable source and also works as a standalone page.

Run after editing source.html:  python scripts/build_dashboard.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "dashboard/source.html", ROOT / "dashboard/main.js"


def build() -> str:
    html = SRC.read_text()
    font = re.search(r'<link href="(https://fonts\.googleapis\.com/[^"]+)" rel="stylesheet">', html).group(1)
    start = html.index('<div id="cad-app">') + len('<div id="cad-app">')
    script_at = html.index("<script>", start)
    markup = html[start:script_at].strip()
    script = html[script_at + len("<script>"): html.rindex("</script>")].strip()
    out = f"""/* Commitment Dashboard. GENERATED from dashboard/source.html by scripts/build_dashboard.py: do not edit. */
(function () {{
  if (window.__cadDashboard) return;
  window.__cadDashboard = true;
  var host = document.getElementById("cad-app");
  if (!host) {{
    host = document.createElement("div"); host.id = "cad-app";
    var s = document.currentScript;
    if (s && s.parentNode) s.parentNode.insertBefore(host, s); else document.body.appendChild(host);
  }}
  if (!document.getElementById("cad-font")) {{
    var l = document.createElement("link"); l.id = "cad-font"; l.rel = "stylesheet"; l.href = {json.dumps(font)};
    document.head.appendChild(l);
  }}
  host.innerHTML = {json.dumps(markup)};
}})();
if (window.__cadDashboard === true) {{
  window.__cadDashboard = "running";
{script}
}}
"""
    assert all(ord(c) < 128 for c in out), "keep dashboard ASCII-only"
    return out


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        sys.exit(0 if OUT.exists() and OUT.read_text() == text else "dashboard/main.js is out of date: run python scripts/build_dashboard.py")
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text)} bytes)")
