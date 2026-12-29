// The stress test and the capital ladder, in the browser. This is a port of src/hcap/stress.py,
// src/hcap/matcher.py and the notes in src/hcap/dashboard.py, function by function and in the same order.
// tests/test_site.py runs both versions on every hospital and fails if a number, match or sentence differs.
// Nothing here touches the page.

// ---------------------------------------------------------------- loading

// Rows from the column lists in docs/data. Missing numbers become NaN, so that comparisons with them are
// false, as they are in Python (null would count as zero).
export function toRows(table, textColumns) {
  const names = Object.keys(table), text = new Set(textColumns), rows = [];
  // Every row is a copy of one blank row. Browsers work much faster with objects that share a layout.
  const blank = JSON.parse(JSON.stringify(Object.fromEntries(names.map((name) => [name, null]))));
  for (let i = 0; i < table.ccn.length; i++) {
    const row = { ...blank };
    for (const name of names) row[name] = text.has(name) ? table[name][i] : readNumber(table[name][i]);
    rows.push(row);
  }
  return rows;
}

function readNumber(value) {
  if (value === null) return NaN;
  return value === "inf" ? Infinity : value === "-inf" ? -Infinity : value;
}

export const HOSPITAL_TEXT = ["ccn", "hospital_name", "state", "fy_end", "system_name", "system_source", "flags",
  "older_report", "older_report_note", "medicare_status", "medicare_note", "ownership_note", "principal_source",
  "interest_source", "tract_geoid", "town_name", "town_source"];
export const HISTORY_TEXT = ["ccn", "filed_ccn", "fy_end", "interest_source"];

// ---------------------------------------------------------------- numbers as text

// A number with a fixed count of decimals. An exact half rounds to the even digit, as in Python; toFixed rounds it up.
export function fixed(value, digits) {
  const text = value.toFixed(digits), shifted = Math.abs(value) * 10 ** digits;
  if (shifted % 1 !== 0.5) return text;
  const exact = Math.abs(value).toFixed(Math.min(100, digits + 60)).split(".")[1].slice(digits);
  if (!/^50*$/.test(exact)) return text;
  const even = 2 * Math.round(shifted / 2);
  return (value < 0 ? "-" : "") + (even / 10 ** digits).toFixed(digits);
}

export const percent = (value, digits) => `${fixed(value * 100, digits)}%`;
export const grouped = (text) => text.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
export const whole = (value) => grouped(fixed(value, 0));

export function money(value) {
  if (value === 0) return "$0";
  const sign = value < 0 ? "-" : "", size = Math.abs(value);
  return size >= 1e6 ? `${sign}$${fixed(size / 1e6, 1)}M` : `${sign}$${fixed(size / 1e3, 0)}K`;
}

export const moneyOrNone = (value) => (Number.isNaN(value) ? "n/a" : money(value));
export const percentOrNone = (value) => (Number.isNaN(value) ? "n/a" : percent(value, 1));
export function numberOrNone(value, suffix = "") {
  if (Number.isNaN(value)) return "n/a";
  const [head, tail] = fixed(value, 1).split(".");
  return `${grouped(head)}.${tail}${suffix}`;
}

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
  "November", "December"];
export function longDate(iso) {
  const [year, month, day] = iso.split("-").map(Number);
  return `${MONTHS[month - 1]} ${day}, ${year}`;
}
export function monthYear(iso) {
  const [year, month] = iso.split("-").map(Number);
  return `${MONTHS[month - 1].slice(0, 3)} ${year}`;
}

// ---------------------------------------------------------------- stress test (stress.py)

const SCENARIOS = ["medicaid_cut", "volume_drop", "labor_shock", "combined"];
const FIELDS = SCENARIOS.map((name) => [name, `ebida_${name}`, `headroom_${name}`]);

export function buildScenarios(s) {
  const none = { medicaid_cut: 0, volume_drop: 0, labor_increase: 0 };
  return {
    medicaid_cut: { ...none, medicaid_cut: s.medicaid_cut },
    volume_drop: { ...none, volume_drop: s.volume_drop },
    labor_shock: { ...none, labor_increase: s.labor_increase },
    combined: { medicaid_cut: s.medicaid_cut, volume_drop: s.volume_drop, labor_increase: s.labor_increase },
  };
}

export function medicaidRevenue(row) {
  const reported = row.medicaid_net_revenue, revenue = row.net_patient_revenue;
  return reported > 0 && reported <= revenue ? reported : row.medicaid_share_days * revenue;
}

// What each shock takes away: Medicaid revenue, patients (net of costs saved) and salaries.
export function losses(row, medicaid, cashExpenses, scenario, variableShare) {
  const medicaidLoss = medicaid * scenario.medicaid_cut;
  const volumeLoss = (row.net_patient_revenue - medicaidLoss) * scenario.volume_drop;
  const salaryRise = row.salaries * scenario.labor_increase;
  const savings = (cashExpenses + salaryRise) * scenario.volume_drop * variableShare;
  return { medicaidLoss, salaryRise, netVolumeLoss: Math.max(volumeLoss - savings, 0) };
}

const headroom = (ebida, debtService, target) => ebida / target - debtService;

// The fields a result adds to a hospital's row, so that every result has the same layout too.
const RESULT = { medicaid_revenue_est: NaN, headroom_baseline: NaN, headroom_stressed: NaN, ebida_stressed: NaN,
  headroom_stressed_margin: NaN, binding_scenario: null, ebida_medicaid_cut: NaN, headroom_medicaid_cut: NaN,
  ebida_volume_drop: NaN, headroom_volume_drop: NaN, ebida_labor_shock: NaN, headroom_labor_shock: NaN,
  ebida_combined: NaN, headroom_combined: NaN, primary: "", primaryReason: null, standalone: "",
  standaloneReason: null, alternates: null, verdicts: null };

// Cash flow and headroom in every scenario, added to a copy of the hospital's row. Pass an earlier result for the same
// hospital as `out` to write over it, which saves the browser making thousands of new copies on every slider move.
export function stressTest(row, s, out = { ...row, ...RESULT }, scenarios = buildScenarios(s)) {
  const medicaid = medicaidRevenue(row);
  const cashExpenses = row.operating_expense - row.depreciation - row.interest_expense;
  out.medicaid_revenue_est = medicaid;
  out.headroom_baseline = headroom(row.recurring_ebida, row.existing_debt_service, s.target_dscr);
  out.headroom_stressed = out.headroom_baseline;
  out.ebida_stressed = row.recurring_ebida;
  out.binding_scenario = "baseline";
  for (const [name, ebidaField, headroomField] of FIELDS) {
    const lost = losses(row, medicaid, cashExpenses, scenarios[name], s.variable_cost_share);
    const ebida = row.recurring_ebida - lost.medicaidLoss - lost.salaryRise - lost.netVolumeLoss;
    const left = headroom(ebida, row.existing_debt_service, s.target_dscr);
    out[ebidaField] = ebida;
    out[headroomField] = left;
    if (left < out.headroom_stressed) out.binding_scenario = name;
    out.headroom_stressed = Math.min(out.headroom_stressed, left);
    out.ebida_stressed = Math.min(out.ebida_stressed, ebida);
  }
  if (Number.isNaN(out.headroom_stressed)) out.binding_scenario = null;
  out.headroom_stressed_margin = row.net_patient_revenue > 0 ? out.headroom_stressed / row.net_patient_revenue : NaN;
  return out;
}

export function affordablePrincipal(payment, rate, years) {
  const factor = rate === 0 ? years : (1 - (1 + rate) ** -years) / rate;
  return Math.max(payment, 0) * factor;
}

// The combined scenario as steps that add up: cash flow, less each shock, less the cushion and the debt
// payments the hospital already has, leaves headroom. The page's main chart.
export function bridge(row, s) {
  const medicaid = medicaidRevenue(row);
  const cashExpenses = row.operating_expense - row.depreciation - row.interest_expense;
  const lost = losses(row, medicaid, cashExpenses, buildScenarios(s).combined, s.variable_cost_share);
  const start = row.recurring_ebida;
  const stressed = start - lost.medicaidLoss - lost.salaryRise - lost.netVolumeLoss;
  return {
    start, stressed, headroom: headroom(stressed, row.existing_debt_service, s.target_dscr),
    steps: [
      { key: "medicaid", change: -lost.medicaidLoss },
      { key: "volume", change: -lost.netVolumeLoss },
      { key: "salaries", change: -lost.salaryRise },
      { key: "cushion", change: stressed / s.target_dscr - stressed },
      { key: "debt", change: -row.existing_debt_service },
    ],
  };
}

// ---------------------------------------------------------------- capital ladder (matcher.py)

export const CANNOT_ASSESS = "cannot_assess", SYSTEM_LEVEL = "system_level", CLOSED = "closed_or_merged";

export const isClosed = (row) => row.medicare_status === "closed";
export const isSystemMember = (row) => row.system_member === 1;

// `reason` is a function, so a sentence is only written for the hospital someone is reading about.
const verdict = (rung, qualifies, reason) => ({ rung, qualifies, reason });

function debtServiceCoverage(ebida, debtService) {
  if (debtService <= 0) return ebida > 0 ? Infinity : -Infinity;
  return ebida / debtService;
}

// Above this a coverage ratio reads "over 100x". Debt payments are then close to zero, so its size says nothing.
const MOST_COVERAGE_SHOWN = 100;

function ratio(value, bar) {
  if (value > MOST_COVERAGE_SHOWN) return `over ${MOST_COVERAGE_SHOWN}`;
  const text = fixed(value, 2);
  return value < bar && bar <= Number(text) ? fixed(Math.floor(value * 100) / 100, 2) : text;
}

const times = (value, bar) => (value === Infinity ? "no debt payments" : `${ratio(value, bar)}x`);

function coverageText(value, bar) {
  if (value === Infinity) return "it has no debt payments and cash flow is positive";
  if (value === -Infinity) return "it has no debt payments and cash flow is not positive";
  if (value < 0) return "cash flow is negative, so it does not cover debt payments";
  return `cash flow covers debt payments ${ratio(value, bar)}x`;
}

function averageCoverageText(value, bar, fromTotals) {
  if (!fromTotals) {
    if (value === Infinity) return "it had no debt payments in any year, with positive cash flow every year";
    return `${coverageText(value, bar)} on average`;
  }
  if (value === -Infinity) return "it had no debt payments in any year, and total cash flow was not positive";
  if (value < 0) return "total cash flow was negative, so it did not cover debt payments";
  const figure = value === Infinity ? "it had no debt payments in any year, with positive total cash flow"
    : `total cash flow covers total debt payments ${ratio(value, bar)}x`;
  return `${figure} (cash flow was not positive in every year, so the years are added up, not averaged)`;
}

function grants(row) {
  const base = row.headroom_baseline;
  if (base < 0) {
    return verdict("grants_affiliation", true, () => `Baseline headroom is ${money(base)} a year: cash flow does not cover ` +
      "existing payments with the required cushion, so this screen finds no room for new debt.");
  }
  return verdict("grants_affiliation", false, () => `Baseline headroom is positive (${money(base)} a year), so it is not ` +
    "limited to non-debt options.");
}

const ownerBarred = (row, cfg) => !cfg.for_profit_allowed && row.for_profit === 1;
const barredReason = (cfg) => `Its owner is for-profit. ${cfg.owner_rule}.`;

const cannotCarry = (base) => `Baseline headroom is negative (${money(base)} a year); it cannot carry a loan.`;

function usda(row, cfg) {
  const base = row.headroom_baseline, people = row.town_population, limit = cfg.max_town_population;
  if (ownerBarred(row, cfg)) return verdict("usda", false, () => barredReason(cfg));
  if (base < 0) return verdict("usda", false, () => cannotCarry(base));
  if (Number.isNaN(people)) {
    return verdict("usda", null, () => "Town population could not be determined, so rural status is unknown.");
  }
  const where = () => `${row.town_name} (population ${whole(people)}, from ${row.town_source})`;
  if (people <= limit) {
    return verdict("usda", true, () => `Baseline headroom is positive (${money(base)} a year) and it is in ${where()}, ` +
      `within the ${whole(limit)}-person limit (${cfg.source}). USDA's own eligibility map is the real test.`);
  }
  return verdict("usda", false, () => `It is in ${where()}, above the ${whole(limit)}-person limit (${cfg.source}).`);
}

function cdfi(row) {
  const base = row.headroom_baseline, tract = row.tract_geoid;
  if (base < 0) return verdict("cdfi_nmtc", false, () => cannotCarry(base));
  if (Number.isNaN(row.nmtc_eligible)) {
    return verdict("cdfi_nmtc", null, () => (tract === null
      ? "The address could not be geocoded, so its census tract is unknown."
      : `Census tract ${tract} is not in the CDFI Fund's file, so whether it is a low-income community is unknown.`));
  }
  const listed = row.nmtc_eligible === 1;
  return verdict("cdfi_nmtc", listed, () =>
    `Census tract ${tract} is ${listed ? "" : "not "}on the CDFI Fund's list of NMTC low-income communities.`);
}

const usesOlderReport = (row) => row.older_report === "used" || row.older_report === "added";

function periodEnding(row) {
  const length = row.is_full_year === 0 ? `${Math.trunc(row.period_days)} days` : "year";
  return `the ${length} ending ${longDate(row.fy_end)}`;
}

const yearWords = (row) => (usesOlderReport(row) ? periodEnding(row) : "the latest year");
const usableYears = (row) => (Number.isNaN(row.usable_years) ? 0 : row.usable_years);

export function hudTest(row, cfg) {
  if (Number.isNaN(row.operating_margin)) return null;
  const latest = debtServiceCoverage(row.ebida, row.existing_debt_service);
  const floor = cfg.min_operating_margin, coverageFloor = cfg.min_debt_service_coverage, available = usableYears(row);
  if (available < cfg.years) {
    return { yearsUsed: 1, available, margin: row.operating_margin, coverage: latest, latest,
      marginOk: row.operating_margin >= floor, coverageOk: latest >= coverageFloor, marginTurn: false,
      coverageTurn: false, fromTotals: false, latestYear: yearWords(row) };
  }
  const margin = row.aggregate_operating_margin, coverage = row.average_debt_service_coverage;
  const marginTurn = margin < floor && row.recent_positive_margin_years >= cfg.turnaround_positive_margin_years;
  const coverageTurn = coverage < coverageFloor && latest >= cfg.turnaround_min_debt_service_coverage;
  return { yearsUsed: cfg.years, available, margin, coverage, latest, marginOk: margin >= floor || marginTurn,
    coverageOk: coverage >= coverageFloor || coverageTurn, marginTurn, coverageTurn,
    fromTotals: row.coverage_from_totals === 1, latestYear: yearWords(row) };
}

// HUD's years end with the report the hospital is judged on, not the newest.
const upToReportUsed = (test) => (test.latestYear === "the latest year" ? "" : " up to the one used here");

function hudFigures(test, cfg) {
  const floor = cfg.min_debt_service_coverage;
  if (test.yearsUsed === 1) {
    const oneYear = test.latestYear === "the latest year" ? "the latest year" : "one year";
    const have = test.available <= 1 ? `Only ${oneYear} of cost reports${upToReportUsed(test)} is usable`
      : `Only ${test.available} usable years of cost reports${upToReportUsed(test)}`;
    return `${have}, so HUD's ${cfg.years}-year tests are applied to ${test.latestYear} alone (a one-year stand-in). ` +
      `Operating margin is ${percent(test.margin, 1)} and ${coverageText(test.coverage, floor)}`;
  }
  return `Over ${test.yearsUsed} years the aggregate operating margin is ${percent(test.margin, 1)} and ` +
    averageCoverageText(test.coverage, floor, test.fromTotals);
}

const hudFloors = (cfg) => `HUD's floors of ${percent(cfg.min_operating_margin, 0)} operating margin and ` +
  `${fixed(cfg.min_debt_service_coverage, 2)}x coverage (${cfg.source})`;

function hudPass(test, cfg) {
  const parts = [], bar = cfg.turnaround_min_debt_service_coverage;
  if (test.marginTurn) {
    parts.push("the margin test only through HUD's turnaround exception (positive margin in each of the last " +
      `${cfg.turnaround_positive_margin_years} years)`);
  }
  if (test.coverageTurn) {
    const latest = test.latest === Infinity ? `no debt payments and positive cash flow in ${test.latestYear}`
      : `${times(test.latest, bar)} in ${test.latestYear}, at least ${fixed(bar, 1)}x`;
    parts.push(`the coverage test only through HUD's turnaround exception (${latest})`);
  }
  if (!parts.length) return `, meeting ${hudFloors(cfg)}.`;
  return `. Measured against ${hudFloors(cfg)}, it passes ${parts.join(" and ")}, which HUD decides case by case.`;
}

function hudFailure(test, cfg) {
  if (!test.marginOk) {
    const more = test.yearsUsed > 1 ? ", and it was not positive in each of the last " +
      `${cfg.turnaround_positive_margin_years} years, so HUD's turnaround exception does not apply` : "";
    return `The margin is under HUD's ${percent(cfg.min_operating_margin, 0)} floor (${cfg.source})${more}.`;
  }
  const bar = cfg.turnaround_min_debt_service_coverage;
  let more = "";
  if (test.yearsUsed > 1 && test.latest < 0) {
    more = `, and cash flow was not positive in ${test.latestYear}, so HUD's ${fixed(bar, 1)}x turnaround exception does not apply`;
  } else if (test.yearsUsed > 1) {
    more = `, and ${test.latestYear}'s ${times(test.latest, bar)} is under HUD's ${fixed(bar, 1)}x turnaround exception`;
  }
  return `Coverage is under HUD's ${fixed(cfg.min_debt_service_coverage, 2)}x floor (${cfg.source})${more}.`;
}

function governmentNote(row, cfg) {
  const revenue = row.operating_revenue + row.uncounted_government_income;
  const counted = Object.create(row);
  counted.operating_margin = revenue > 0 ? (revenue - row.margin_expenses) / revenue : NaN;
  counted.aggregate_operating_margin = row.aggregate_operating_margin_with_government;
  counted.recent_positive_margin_years = row.recent_positive_margin_years_with_government;
  const now = hudTest(row, cfg), then = hudTest(counted, cfg);
  if (now === null || then === null || now.marginOk || !then.marginOk) return "";
  return ` It would meet the margin test if its government appropriations (${money(row.uncounted_government_income)} in ` +
    `${yearWords(row)}) counted, which HUD can allow for income it judges reliable.`;
}

function hudBank(row, cfg) {
  const test = hudTest(row, cfg);
  if (test === null) return verdict("hud_bank", null, () => "Operating margin could not be calculated.");
  if (!(test.marginOk && test.coverageOk)) {
    return verdict("hud_bank", false, () => `${hudFigures(test, cfg)}. ${hudFailure(test, cfg)}${governmentNote(row, cfg)}`);
  }
  const meets = () => hudFigures(test, cfg) + hudPass(test, cfg), stressed = row.headroom_stressed;
  if (stressed <= 0) {
    return verdict("hud_bank", false, () => `${meets()} But headroom falls to ${money(stressed)} a year in the ` +
      `${row.binding_scenario} scenario, so it does not stay positive under stress.`);
  }
  return verdict("hud_bank", true, () => `${meets()} Headroom stays positive under stress (${money(stressed)} a year in ` +
    "the worst scenario).");
}

const typicalDebt = (row, cfg) => cfg.typical_debt_service_share_of_revenue * row.net_patient_revenue;
const usesTypicalDebt = (row, cfg) => typicalDebt(row, cfg) > row.existing_debt_service;

function bondCoverageText(row, cfg, coverage) {
  const floor = cfg.min_stressed_debt_service_coverage;
  if (!usesTypicalDebt(row, cfg)) return coverageText(coverage, floor);
  const own = row.existing_debt_service;
  const has = own > 0 ? `its own debt payments are smaller, ${money(own)} a year` : "it has no debt payments of its own";
  const covers = coverage < 0 ? `cash flow is negative (${money(row.ebida_stressed)} a year), so it covers none of`
    : `cash flow is ${ratio(coverage, floor)}x`;
  return `${covers} a typical bond issuer's debt payments (${percent(cfg.typical_debt_service_share_of_revenue, 1)} of ` +
    `revenue, ${cfg.typical_debt_source}; here ${money(typicalDebt(row, cfg))} a year, used because ${has})`;
}

function bonds(row, cfg) {
  const revenue = row.net_patient_revenue, floor = cfg.min_stressed_debt_service_coverage;
  const scale = cfg.min_net_patient_revenue;
  if (ownerBarred(row, cfg)) return verdict("bonds", false, () => barredReason(cfg));
  const coverage = debtServiceCoverage(row.ebida_stressed,
    usesTypicalDebt(row, cfg) ? typicalDebt(row, cfg) : row.existing_debt_service);
  const clause = () => bondCoverageText(row, cfg, coverage), bar = `the ${fixed(floor, 1)}x bar (${cfg.source})`;
  if (coverage < 0) {
    return verdict("bonds", false, () => `In the worst stress scenario ${clause()}. That is under ${bar}.`);
  }
  if (coverage < floor) return verdict("bonds", false, () => `In the worst stress scenario ${clause()}, under ${bar}.`);
  if (revenue < scale) {
    return verdict("bonds", false, () => `Net patient revenue is ${money(revenue)}, under this tool's ${money(scale)} ` +
      "placeholder for scale (no public minimum size for issuing bonds was found).");
  }
  return verdict("bonds", true, () => `Even in the worst stress scenario ${clause()}, at or above ${bar}, and net patient ` +
    `revenue is ${money(revenue)}.`);
}

function saleLeaseback(row, cfg) {
  const fixedAssets = row.total_fixed_assets, floor = cfg.min_combined_rent_coverage;
  if (!(fixedAssets > 0)) {
    return verdict("sale_leaseback", null, () =>
      "There is no usable fixed-asset figure for this hospital, so a rent figure cannot be estimated.");
  }
  const typical = cfg.min_rent_share_of_revenue * row.net_patient_revenue;
  const rent = Math.max(cfg.rent_yield_on_fixed_assets * fixedAssets, typical);
  const coverage = row.ebida_combined / (row.existing_debt_service + rent);
  const rentText = () => (rent > typical
    ? `${money(rent)} a year, ${percent(cfg.rent_yield_on_fixed_assets, 2)} of its fixed assets' book value`
    : `${money(rent)} a year, ${Number((cfg.min_rent_share_of_revenue * 100).toPrecision(6))}% of net patient revenue, ` +
      cfg.rent_share_source);
  const bar = `the ${fixed(floor, 1)}x bar (${cfg.source})`;
  if (coverage < 0) {
    return verdict("sale_leaseback", false, () => "Under the combined stress scenario, cash flow would be negative, so it " +
      `would not cover existing payments plus an estimated rent (${rentText()}). That is below ${bar}.`);
  }
  const fits = coverage >= floor;
  return verdict("sale_leaseback", fits, () => "Under the combined stress scenario, cash flow would cover existing payments " +
    `plus an estimated rent (${rentText()}) ${ratio(coverage, floor)} times, ${fits ? "at or above" : "below"} ${bar}.`);
}

function cappedIncomeNote(row) {
  if (!(row.excess_non_operating_income > 0)) return "";
  return " Headroom counts its non-operating income (gifts, investments and similar) at its average over recent years, " +
    `${money(row.average_non_operating_income)}, not ${yearWords(row)}'s ${money(row.other_income_non_operating)}.`;
}

function standaloneMatch(row, cfg) {
  if (Number.isNaN(row.headroom_baseline) || Number.isNaN(row.headroom_stressed)) {
    const what = Number.isNaN(row.headroom_baseline) ? "Headroom could not be calculated" : "It could not be stress-tested";
    return { match: CANNOT_ASSESS, alternates: [], verdicts: [], reason: () =>
      `${what}, because the cost report has no usable figure for ${missingInputs(row)}.` };
  }
  const verdicts = [grants(row), usda(row, cfg.usda), cdfi(row), hudBank(row, cfg.hud_bank), bonds(row, cfg.bonds),
    saleLeaseback(row, cfg.sale_leaseback)];
  const qualified = verdicts.filter((v) => v.qualifies).reverse();
  const lead = qualified.find((v) => v.rung !== "sale_leaseback" || cfg.sale_leaseback.can_be_primary);
  const match = lead ? lead.rung : "grants_affiliation";
  const reason = () => (lead ? lead.reason() : "Baseline headroom is positive but it meets no debt rung's screen (each " +
    `rung's own reason says why). On the HUD / bank rung: ${verdicts[3].reason()}`) + cappedIncomeNote(row);
  return { match, reason, verdicts, alternates: qualified.map((v) => v.rung).filter((rung) => rung !== match) };
}

const SYSTEM_KNOWN_FROM = {
  "home office": "going by the home office in its cost report",
  "ownership records": "because Medicare's ownership records show the same legal entity or majority owner behind it and " +
    "at least one other hospital",
  "checked by hand": "which public sources show owns or controls it (checked by hand, because its cost report alone does " +
    "not show it)",
  "shared balance sheet": "because it filed the same balance sheet as the other hospitals in the group",
};

const systemReason = (row) => `Part of ${row.system_name}, ${SYSTEM_KNOWN_FROM[row.system_source || "home office"]}. ` +
  "Health systems usually borrow centrally for their hospitals (often through an obligated group), so the system's " +
  "finances, not this hospital's own figures, decide what capital it can get. Debt and interest are often carried by the " +
  "parent, so this hospital's own headroom is likely overstated. The result 'if it stood alone' is shown for reference.";

// One hospital's whole result: the stress test, its match, the match if it stood alone, and every rung's verdict.
export function assess(row, s, ladder, earlier, scenarios) {
  const out = stressTest(row, s, earlier, scenarios);
  if (isClosed(row)) {
    const reason = () => row.medicare_note;
    return Object.assign(out, { primary: CLOSED, primaryReason: reason, standalone: CLOSED, standaloneReason: reason,
      alternates: [], verdicts: [] });
  }
  const alone = standaloneMatch(out, ladder);
  const system = isSystemMember(row) && ladder.system_members.primary_is_system_level;
  return Object.assign(out, {
    primary: system ? SYSTEM_LEVEL : alone.match, primaryReason: system ? () => systemReason(row) : alone.reason,
    standalone: alone.match, standaloneReason: alone.reason, alternates: alone.alternates, verdicts: alone.verdicts,
  });
}

// ---------------------------------------------------------------- notes (dashboard.py)

export function statusNotice(row, labels) {
  if (isClosed(row)) return `${labels[CLOSED]}. Its past figures are shown below for reference only.`;
  return row.medicare_status === "changed" ? row.medicare_note : "";
}

export function cashFlowNote(row) {
  const note = cappedIncomeNote(row);
  return note && `The stress test starts from ${moneyOrNone(row.recurring_ebida)}, not the full EBIDA of ` +
    `${moneyOrNone(row.ebida)}.${note}`;
}

export function systemBooksNote(row) {
  if (row.shared_balance_sheet === 1) {
    return "This hospital filed one balance sheet together with other hospitals in its system, so cash, debt and other " +
      "balance sheet figures are treated as missing unless they are zero for all of them.";
  }
  return "These are this hospital's own books. Health systems often carry debt and interest at the parent, so its debt " +
    "service may be understated and its headroom overstated.";
}

// Only the page shows these: what the match on a hospital's own figures leaves out.
export function matchNotes(result) {
  const notes = [];
  if (result.standalone === "grants_affiliation" && result.headroom_baseline >= 0) {
    notes.push("Passing none of these loan screens does not mean that nobody would lend to it.");
  }
  if (["usda", "cdfi_nmtc"].includes(result.standalone) && result.headroom_stressed <= 0) {
    notes.push("This screen looks at headroom before the bad year. After the bad year there is none.");
  }
  return notes;
}

export function ownerNote(row, ladder) {
  if (!row.ownership_note || isClosed(row)) return "";
  const rules = [ladder.bonds, ladder.usda].filter((rung) => !rung.for_profit_allowed).map((rung) => `${rung.owner_rule}.`);
  return [row.ownership_note, ...rules].join(" ");
}

// Whether a figure is inside the range the settings give for it. Outside, it cannot be right or its size says nothing.
export const meaningful = (row, name, ranges) => !(row[name] < ranges[name][0] || row[name] > ranges[name][1]);

const PRINCIPAL_NOTES = {
  "estimated from debt": "a typical share of its long-term debt",
  "estimated from interest": "the interest it books, because its balance sheet shows no long-term debt that would explain it",
};

export function principalNote(row) {
  const basis = PRINCIPAL_NOTES[row.principal_source];
  if (!basis || Number.isNaN(row.existing_debt_service)) return "";
  const amount = row.principal_due < 1000 ? "less than $1K" : moneyOrNone(row.principal_due);
  return `Debt service includes an estimated ${amount} a year of loan principal. The hospital reports no short-term debt, ` +
    `so this is estimated from ${basis}.`;
}

const INPUTS = { net_income: "net income", interest_expense: "interest expense", depreciation: "depreciation",
  current_portion_ltd: "short-term debt", net_patient_revenue: "net patient revenue",
  medicaid_revenue_est: "Medicaid revenue", salaries: "salaries", operating_expense: "operating expense" };

function missingInputs(row) {
  const names = Object.keys(INPUTS).filter((name) => Number.isNaN(row[name]) &&
    !(name === "medicaid_revenue_est" && Number.isNaN(row.net_patient_revenue))).map((name) => INPUTS[name]);
  return names.length > 1 ? `${names.slice(0, -1).join(", ")} or ${names.at(-1)}` : names.join("");
}

export function missingInputsNote(row) {
  let note = `Not available: the cost report has no usable figure for ${missingInputs(row)}.`;
  if (row.shared_balance_sheet === 1 && (Number.isNaN(row.interest_expense) || Number.isNaN(row.current_portion_ltd))) {
    note += " Its balance sheet covers several hospitals, so debt figures from it are treated as missing.";
  }
  return note;
}

export function hudSummary(row, ladder) {
  const cfg = ladder.hud_bank, test = hudTest(row, cfg);
  if (test === null) return "HUD's tests cannot be applied: the operating margin is missing.";
  if (test.yearsUsed === 1) {
    return `HUD Section 242 looks at ${cfg.years} years; this hospital has ${test.available} usable${upToReportUsed(test)}, ` +
      `so the HUD/bank rung uses ${test.latestYear} alone.`;
  }
  return `HUD Section 242 looks at ${test.yearsUsed} years: the aggregate operating margin is ${percent(test.margin, 1)} ` +
    `and ${averageCoverageText(test.coverage, cfg.min_debt_service_coverage, test.fromTotals)}.`;
}

export function coverageLabel(value) {
  if (Number.isNaN(value)) return "n/a";
  if (value === Infinity) return "no debt payments";
  if (value === -Infinity) return "no debt payments, cash flow not positive";
  return value < 0 ? "negative cash flow" : `${ratio(value, 0)}x`;
}

// `years` are one hospital's rows from history.json, latest first.
export function oldNumberNote(years) {
  const moved = years.filter((y) => y.filed_ccn !== y.ccn).reverse();
  if (!moved.length) return "";
  return `Filed under an earlier Medicare number, ${[...new Set(moved.map((y) => y.filed_ccn))].join(" and ")}: the ` +
    `year${moved.length > 1 ? "s" : ""} ending ${moved.map((y) => monthYear(y.fy_end)).join(" and ")}.`;
}

export function unusableYearsNote(years) {
  const bad = years.filter((y) => y.income_statement_unusable === 1).reverse();
  if (!bad.length) return "";
  const dates = bad.map((y) => monthYear(y.fy_end)).join(" and ");
  const start = bad.length > 1 ? `The reports for the years ending ${dates} are left out: their`
    : `The report for the year ending ${dates} is left out: its`;
  return `${start} revenue and expenses do not fit together, compared with this hospital's other years.`;
}
