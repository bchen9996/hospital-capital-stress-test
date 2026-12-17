"""Phase 2 formulas. Each function is one metric and nothing else.

All inputs are pandas Series aligned on the same index (one row per hospital).
A missing input gives a missing result; nothing is imputed here.
"""

import numpy as np
import pandas as pd


def _ratio(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """Divide, returning missing where the denominator is zero or negative."""
    return numerator / denominator.where(denominator > 0)


def operating_margin(operating_revenue: pd.Series, operating_expenses: pd.Series) -> pd.Series:
    """(operating revenue - operating expenses) / operating revenue."""
    return _ratio(operating_revenue - operating_expenses, operating_revenue)


def ebida(net_income: pd.Series, interest_expense: pd.Series, depreciation: pd.Series) -> pd.Series:
    """Earnings before interest, depreciation and amortization: net income + interest + depreciation."""
    return net_income + interest_expense + depreciation


def days_cash_on_hand(
    cash: pd.Series,
    short_term_investments: pd.Series,
    total_expenses: pd.Series,
    depreciation: pd.Series,
    days_in_year: int = 365,
) -> pd.Series:
    """(cash + short-term investments) / daily cash expenses.

    Daily cash expenses = (total expenses - depreciation) / days in year.
    """
    return _ratio(cash + short_term_investments, (total_expenses - depreciation) / days_in_year)


def average_age_of_plant(accumulated_depreciation: pd.Series, depreciation: pd.Series) -> pd.Series:
    """Accumulated depreciation / annual depreciation expense, in years."""
    return _ratio(accumulated_depreciation, depreciation)


def debt_to_capitalization(long_term_debt: pd.Series, net_assets: pd.Series) -> pd.Series:
    """Long-term debt / (long-term debt + net assets). Missing if capitalization is not positive."""
    return _ratio(long_term_debt, long_term_debt + net_assets)


def existing_debt_service(interest_expense: pd.Series, current_portion_ltd: pd.Series) -> pd.Series:
    """APPROXIMATION: interest expense + current portion of long-term debt.

    True debt service is interest plus scheduled principal. The cost report has no
    principal-payment line, so the current-portion proxy stands in for it.
    """
    return interest_expense + current_portion_ltd


def debt_service_coverage(ebida: pd.Series, debt_service: pd.Series) -> pd.Series:
    """EBIDA / existing debt service, as HUD Section 242 defines coverage.

    With no debt service: +inf when EBIDA is positive, -inf otherwise. Missing if either input is.
    """
    no_debt = pd.Series(np.where(ebida > 0, np.inf, -np.inf), index=ebida.index)
    has_debt = debt_service > 0
    out = (ebida / debt_service.where(has_debt)).where(has_debt, no_debt)
    return out.where(ebida.notna() & debt_service.notna())


def payer_share(payer_days: pd.Series, total_days: pd.Series) -> pd.Series:
    """One payer's share of inpatient days (payer-mix proxy)."""
    return _ratio(payer_days, total_days)
