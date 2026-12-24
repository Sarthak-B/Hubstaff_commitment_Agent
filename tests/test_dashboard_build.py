import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_app_js_is_built_from_dashboard_html():
    r = subprocess.run([sys.executable, str(ROOT / "scripts/build_dashboard.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr or r.stdout
