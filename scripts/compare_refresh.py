"""List what changed in the results since the last commit, to review before publishing new CMS data.

Usage:  python scripts/compare_refresh.py [COMMIT]

Run it after build_site.py and before committing. COMMIT is what to compare with (default: HEAD, the last commit).
"""

import io
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import refresh  # noqa: E402
from hcap.config import load_config  # noqa: E402

MATCHES, HISTORY = "reports/phase4_matches.csv", "docs/data/history.json"


def committed(commit: str, path: str) -> str:
    """A file's text as it was in `commit`."""
    done = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=ROOT, capture_output=True, check=True)
    return done.stdout.decode("utf-8")


def on_disk(path: str) -> str:
    """A file's text as it is now."""
    return (ROOT / path).read_text(encoding="utf-8")


def read_matches(text: str) -> pd.DataFrame:
    """The matches table, with Medicare numbers as text so they keep their leading zeros."""
    return pd.read_csv(io.StringIO(text), dtype={"ccn": str}, low_memory=False)


def main() -> None:
    commit, cfg = sys.argv[1] if len(sys.argv) > 1 else "HEAD", load_config()
    old, new = read_matches(committed(commit, MATCHES)), read_matches(on_disk(MATCHES))
    history = tuple(pd.DataFrame(json.loads(text)) for text in (committed(commit, HISTORY), on_disk(HISTORY)))
    out = ROOT / "data" / "refresh_changes.md"
    out.write_text(refresh.report(old, new, history, cfg["refresh"], date.today()), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)}, compared with {commit}.")
    for line in refresh.warnings(old, new, refresh.pair(old, new), cfg["refresh"], date.today()):
        print(f"STOP: {line}")


if __name__ == "__main__":
    main()
