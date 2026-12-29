"""Load config.yaml."""

from collections.abc import Collection
from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
# The settings that list hospitals by Medicare number, each checked by hand.
HAND_LISTS = [("systems", "confirmed_members"), ("systems", "not_members"), ("systems", "wrong_chain_numbers"),
              ("ownership", "checked"), ("older_report", "sold_since"), ("medicare_status", "replaced_by")]


def load_config(path: Path | None = None) -> dict[str, Any]:
    """Return the parsed config.yaml (project root by default)."""
    with open(path or PROJECT_ROOT / "config.yaml", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def newest_file_years(data: dict[str, Any]) -> list[int]:
    """The CMS file years that a hospital's newest report may come from, latest first. `data` is config's `data`."""
    return sorted(data["cost_reports"], reverse=True)[:data["newest_report_years"]]


def unused_entries(cfg: dict[str, Any], judged: Collection[str], older: Collection[str], filed: Collection[str]
                   ) -> list[dict[str, str]]:
    """The entries of HAND_LISTS that no hospital fits, so they change nothing with the data now loaded.

    `judged` holds every hospital nationwide. An entry in sold_since also needs the hospital to be in `older` (judged on
    an older report, for want of a newer one). An old number in replaced_by needs only a report in `filed`, any file year.
    """
    needs = {"sold_since": older, "replaced_by": filed}
    return [{"setting": f"{section}.{name}", "ccn": ccn, "entry": str(entry)}
            for section, name in HAND_LISTS for ccn, entry in (cfg[section][name] or {}).items()
            if ccn not in needs.get(name, judged)]
