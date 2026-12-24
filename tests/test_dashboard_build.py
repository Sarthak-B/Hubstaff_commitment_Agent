import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_main_js_is_built_from_source_html():
    r = subprocess.run([sys.executable, str(ROOT / "scripts/build_dashboard.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr or r.stdout


def test_loader_is_plain_and_small():
    js = (ROOT / "dashboard/app.js").read_text()
    assert len(js) < 3000 and "/dashboard/main.js" in js and all(ord(c) < 128 for c in js)
