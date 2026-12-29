"""Who owns each hospital, from what hospitals report to Medicare.

Source: CMS "Hospital All Owners" and "Hospital Enrollments" (from PECOS, Medicare's enrollment system).
CMS's data guidance says to find owners of several hospitals by the owner's ID, which is what
systems.add_owner_links does with the table built here.

The owners file also names individual directors, officers and shareholders. Those rows are dropped as
soon as the file is read. So are trusts, estates, family companies and doctors' practices, often named
after a person, and any organization behind one hospital only, which cannot link it to another.
"""

import pandas as pd

from hcap import columns, ingest

COLUMNS = ["ccn", "owner_id", "owner_name", "relation", "ownership_percent"]
LEGAL_ENTITY = "legal entity"
OWNER = "owner"
# Owners such as "JANE SMITH REVOCABLE TRUST", "SMITH FAMILY LP" or "JANE SMITH MD PLLC"
# ("TRUSTEES OF ... UNIVERSITY" does not match).
PERSONAL = r"\b(?:TRUSTS?|(?<!REAL )ESTATE|(?<!HOLY )FAMILY|REVOCABLE|IRREVOCABLE|(?:MD|DO),? (?:PLLC|LLC|PC|PA|INC))\b"


def enrolled_ccn(ccn: pd.Series) -> pd.Series:
    """Six-character CCN. Some enrollments add a suffix for a campus or unit ("390142A", "22016301"): it is cut off."""
    text = ingest.normalize_ccn(ccn)
    return text.where(~text.str.match(r"\d{6}."), text.str[:6])


def legal_entities(enrollments: pd.DataFrame) -> pd.DataFrame:
    """One row per hospital: the organization enrolled in Medicare under its CCN."""
    out = enrollments.rename(columns={v: k for k, v in columns.ENROLLMENTS.items()})
    out = out.dropna(subset=["ccn", "owner_id"])
    out = out.assign(ccn=enrolled_ccn(out["ccn"]), relation=LEGAL_ENTITY, ownership_percent=float("nan"))
    return out[[*COLUMNS, "enrollment_id"]]


def enrolled_as(enrollments: pd.DataFrame) -> pd.DataFrame:
    """Whether each hospital enrolled in Medicare as for-profit (P) or nonprofit (N). See ownership.py.

    A hospital is left out if the file does not say, if it says "disregarded entity" (D), or if its enrollments disagree.
    """
    ingest.check_columns(enrollments, [columns.ENROLLMENTS["ccn"], columns.ENROLLED_AS], "Hospital Enrollments")
    known = enrollments[enrollments[columns.ENROLLMENTS["ccn"]].notna() & enrollments[columns.ENROLLED_AS].isin(["P", "N"])]
    out = pd.DataFrame({"ccn": enrolled_ccn(known[columns.ENROLLMENTS["ccn"]]), "enrolled_as": known[columns.ENROLLED_AS]}).drop_duplicates()
    return out[~out["ccn"].duplicated(keep=False)].sort_values("ccn", ignore_index=True)


def owning_organizations(owners: pd.DataFrame) -> pd.DataFrame:
    """Organizations with a direct or indirect ownership interest, by enrollment.

    Left out: people, and organizations whose only role is operational or managerial control (often a
    contracted management company), a mortgage or security interest, or a partnership interest.
    """
    out = owners.rename(columns={v: k for k, v in columns.OWNERS.items()})
    out = out[(out["owner_type"] == "O") & out["role"].isin(columns.OWNERSHIP_ROLES)]
    return out.assign(relation=OWNER, ownership_percent=pd.to_numeric(out["ownership_percent"], errors="coerce"))


def behind_several_hospitals(links: pd.DataFrame) -> pd.DataFrame:
    """Rows of organizations that stand behind at least two hospitals, without owners named after a person."""
    personal = (links["relation"] == OWNER) & links["owner_name"].fillna("").str.upper().str.contains(PERSONAL)
    kept = links[~personal]
    return kept[kept.groupby("owner_id")["ccn"].transform("nunique") > 1]


def hospital_owners(owners: pd.DataFrame, enrollments: pd.DataFrame) -> pd.DataFrame:
    """Organizations behind several hospitals: one row per hospital, organization and relation (legal entity or owner).

    An organization listed twice for a hospital (say directly and indirectly) keeps its largest percentage.
    """
    ingest.check_columns(owners, list(columns.OWNERS.values()), "Hospital All Owners")
    ingest.check_columns(enrollments, list(columns.ENROLLMENTS.values()), "Hospital Enrollments")
    entities = legal_entities(enrollments)
    owned = owning_organizations(owners).merge(entities[["enrollment_id", "ccn"]], on="enrollment_id")
    both = behind_several_hospitals(pd.concat([entities[COLUMNS], owned[COLUMNS]], ignore_index=True))
    both = both.sort_values(["ccn", "relation", "owner_id", "ownership_percent"], ascending=[True, True, True, False])
    return both.drop_duplicates(["ccn", "relation", "owner_id"]).reset_index(drop=True)
