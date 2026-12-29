"""Write the website's data files from the database. Run after phase 4.

Usage:  python scripts/build_site.py
"""

import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import site  # noqa: E402
from hcap.config import load_config  # noqa: E402


def main() -> None:
    cfg = load_config()
    with duckdb.connect(str(ROOT / cfg["data"]["db_path"]), read_only=True) as con:
        matches = con.execute("SELECT * FROM matches").df()
        years = con.execute("SELECT * FROM metrics_history").df()
    folder = ROOT / "docs" / "data"
    history = site.history(years, cfg["capital_ladder"]["hud_bank"]["years"])
    for name, content in {"hospitals.json": site.hospitals(matches), "history.json": history,
                          "settings.json": site.settings(cfg)}.items():
        path = site.write(folder, name, content)
        print(f"Wrote {path.relative_to(ROOT)} ({path.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
