"""The 50 states and DC: postal code, Census FIPS code and name.

Reference data, not a setting. Puerto Rico and the island areas are deliberately absent:
the Census city/town population file and (for the island areas) the Census geocoder do
not cover them, so they cannot be run through the location steps.
"""

STATES: dict[str, tuple[str, str]] = {
    "AL": ("01", "Alabama"), "AK": ("02", "Alaska"), "AZ": ("04", "Arizona"), "AR": ("05", "Arkansas"),
    "CA": ("06", "California"), "CO": ("08", "Colorado"), "CT": ("09", "Connecticut"),
    "DE": ("10", "Delaware"), "DC": ("11", "District of Columbia"), "FL": ("12", "Florida"),
    "GA": ("13", "Georgia"), "HI": ("15", "Hawaii"), "ID": ("16", "Idaho"), "IL": ("17", "Illinois"),
    "IN": ("18", "Indiana"), "IA": ("19", "Iowa"), "KS": ("20", "Kansas"), "KY": ("21", "Kentucky"),
    "LA": ("22", "Louisiana"), "ME": ("23", "Maine"), "MD": ("24", "Maryland"),
    "MA": ("25", "Massachusetts"), "MI": ("26", "Michigan"), "MN": ("27", "Minnesota"),
    "MS": ("28", "Mississippi"), "MO": ("29", "Missouri"), "MT": ("30", "Montana"),
    "NE": ("31", "Nebraska"), "NV": ("32", "Nevada"), "NH": ("33", "New Hampshire"),
    "NJ": ("34", "New Jersey"), "NM": ("35", "New Mexico"), "NY": ("36", "New York"),
    "NC": ("37", "North Carolina"), "ND": ("38", "North Dakota"), "OH": ("39", "Ohio"),
    "OK": ("40", "Oklahoma"), "OR": ("41", "Oregon"), "PA": ("42", "Pennsylvania"),
    "RI": ("44", "Rhode Island"), "SC": ("45", "South Carolina"), "SD": ("46", "South Dakota"),
    "TN": ("47", "Tennessee"), "TX": ("48", "Texas"), "UT": ("49", "Utah"), "VT": ("50", "Vermont"),
    "VA": ("51", "Virginia"), "WA": ("53", "Washington"), "WV": ("54", "West Virginia"),
    "WI": ("55", "Wisconsin"), "WY": ("56", "Wyoming"),
}


def resolve_states(setting: str | list[str]) -> list[str]:
    """Postal codes to analyse. "all" means the 50 states and DC; a list is checked."""
    if isinstance(setting, str):
        if setting.strip().lower() != "all":
            raise ValueError(f"states must be 'all' or a list of postal codes, not {setting!r}")
        return list(STATES)
    codes = [str(code).strip().upper() for code in setting]
    unknown = [code for code in codes if code not in STATES]
    if unknown:
        raise ValueError(f"Not a state this tool covers (50 states + DC only): {', '.join(unknown)}")
    return codes


def fips(code: str | None) -> str | None:
    """Two-digit Census FIPS code for a postal code. None if it is not a covered state."""
    return STATES[code][0] if code in STATES else None


def name(code: str | None) -> str | None:
    """Full state name for a postal code. None if it is not a covered state."""
    return STATES[code][1] if code in STATES else None
