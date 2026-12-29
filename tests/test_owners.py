"""Hospital owners from CMS's enrollment files: organizations only, ownership roles only."""

import pandas as pd
import pytest

from hcap import columns, owners, quality

DIRECT, INDIRECT = columns.OWNERSHIP_ROLES


def enrollments(*rows: tuple[str, str | None, str, str]) -> pd.DataFrame:
    """Enrollment file from (enrollment ID, CCN, organization ID, organization name) rows."""
    return pd.DataFrame(rows, columns=["ENROLLMENT ID", "CCN", "ASSOCIATE ID", "ORGANIZATION NAME"], dtype=object)


def owner_rows(*rows: tuple[str, str, str, str, str | None, str | None]) -> pd.DataFrame:
    """Owners file from (enrollment ID, owner ID, type, role, organization name, percentage) rows."""
    df = pd.DataFrame(rows, columns=["ENROLLMENT ID", "ASSOCIATE ID - OWNER", "TYPE - OWNER", "ROLE TEXT - OWNER",
                                     "ORGANIZATION NAME - OWNER", "PERCENTAGE OWNERSHIP"], dtype=object)
    return df.assign(**{"LAST NAME - OWNER": "SMITH"})


def owned(*rows: tuple[str, str, str, str, str | None, str | None]) -> pd.DataFrame:
    """Owner rows of hospital 010001, where every owner in `rows` also owns a second hospital."""
    second = [("E2", *row[1:]) for row in rows]
    out = owners.hospital_owners(owner_rows(*rows, *second), enrollments(
        ("E1", "010001", "900", "ONE HOSPITAL INC"), ("E2", "010002", "901", "TWO HOSPITAL INC")))
    return out[(out["relation"] == owners.OWNER) & (out["ccn"] == "010001")].reset_index(drop=True)


def test_ccns_keep_leading_zeros_and_lose_campus_suffixes() -> None:
    ccns = pd.Series([" 10001 ", "390142A", "22016301", "330125001", "22S163", "45U1234"])
    assert owners.enrolled_ccn(ccns).tolist() == ["010001", "390142", "220163", "330125", "22S163", "45U1234"]


def test_a_legal_entity_behind_two_hospitals_is_kept_and_one_behind_a_single_hospital_is_not() -> None:
    out = owners.hospital_owners(owner_rows(), enrollments(
        ("E1", "10001", "900", "TWO CAMPUS INC"), ("E2", "10002", "900", "TWO CAMPUS INC"),
        ("E3", "10003", "901", "ALONE INC"), ("E4", "010003A", "901", "ALONE INC"), ("E5", None, "900", "TWO CAMPUS INC")))
    assert out[["ccn", "owner_id", "relation"]].values.tolist() == [
        ["010001", "900", owners.LEGAL_ENTITY], ["010002", "900", owners.LEGAL_ENTITY]]
    assert out["ownership_percent"].isna().all()


def test_enrolled_as_keeps_clear_answers_only() -> None:
    rows = [("10001", "P"), ("010001A", "P"), ("010002", "N"), ("010003", "P"), ("010003", "N"), ("010004", "D"), ("010005", None), (None, "P")]
    out = owners.enrolled_as(pd.DataFrame(rows, columns=["CCN", "PROPRIETARY NONPROFIT"], dtype=object))
    assert out.values.tolist() == [["010001", "P"], ["010002", "N"]]


def test_people_and_family_trusts_are_dropped_and_no_personal_column_survives() -> None:
    out = owned(("E1", "1", "I", DIRECT, None, "100"), ("E1", "2", "O", DIRECT, "PARENT INC", "100"),
                ("E1", "3", "O", DIRECT, "JANE SMITH REVOCABLE TRUST", "60"), ("E1", "4", "O", DIRECT, "Smith Family LP", "60"),
                ("E1", "5", "O", DIRECT, "JANE SMITH MD PLLC", "60"))
    assert out["owner_id"].tolist() == ["2"] and out.columns.tolist() == owners.COLUMNS


def test_institutions_with_similar_words_in_their_name_are_kept() -> None:
    names = ["TRUSTEES OF ACME UNIVERSITY", "HOLY FAMILY HEALTH INC", "ACME REAL ESTATE LLC"]
    assert owned(*[("E1", str(i), "O", DIRECT, name, "100") for i, name in enumerate(names)])["owner_name"].tolist() == names
    out = owners.hospital_owners(owner_rows(), enrollments(
        ("E1", "010001", "900", "PUBLIC HEALTH TRUST"), ("E2", "010002", "900", "PUBLIC HEALTH TRUST")))
    assert len(out) == 2


@pytest.mark.parametrize("role", [
    "OPERATIONAL/MANAGERIAL CONTROL", "5% OR GREATER MORTGAGE INTEREST", "5% OR GREATER SECURITY INTEREST",
    "GENERAL PARTNERSHIP INTEREST", "OTHER"])
def test_roles_that_are_not_ownership_are_left_out(role: str) -> None:
    assert owned(("E1", "2", "O", role, "MANAGER LLC", "100")).empty


def test_direct_and_indirect_owners_count_once_at_their_largest_share() -> None:
    out = owned(("E1", "2", "O", INDIRECT, "PARENT INC", "20.5"), ("E1", "2", "O", DIRECT, "PARENT INC", "60"),
                ("E1", "3", "O", INDIRECT, "TOP INC", None))
    assert out["owner_id"].tolist() == ["2", "3"]
    assert out["ownership_percent"].iloc[0] == 60 and pd.isna(out["ownership_percent"].iloc[1])


def test_an_owner_of_one_hospital_only_is_not_kept() -> None:
    rows = owner_rows(("E1", "2", "O", DIRECT, "PARENT INC", "100"), ("E9", "2", "O", DIRECT, "PARENT INC", "100"))
    assert owners.hospital_owners(rows, enrollments(("E1", "010001", "900", "ONE HOSPITAL INC"))).empty


def test_owner_coverage_counts_hospitals_linked_either_way() -> None:
    table = pd.DataFrame({"ccn": ["1", "2", "2"], "relation": [owners.LEGAL_ENTITY, owners.LEGAL_ENTITY, owners.OWNER]})
    out = quality.owner_coverage(pd.DataFrame({"ccn": ["1", "1", "2", "3"]}), table)
    assert out.iloc[0].tolist() == [3, 2, 1]


def test_a_renamed_column_fails_loudly() -> None:
    with pytest.raises(KeyError, match="Hospital All Owners"):
        owners.hospital_owners(owner_rows().drop(columns="PERCENTAGE OWNERSHIP"), enrollments())
