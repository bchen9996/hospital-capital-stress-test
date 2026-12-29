// Runs the website's model on every hospital, for tests/test_site.py.
// In: a JSON list of slider settings on stdin. Out: one line of JSON per setting, then one for the notes.
import { readFileSync } from "node:fs";
import * as model from "../docs/js/model.js";

const read = (name) => JSON.parse(readFileSync(new URL(`../docs/data/${name}`, import.meta.url), "utf8"));
const settings = read("settings.json");
const hospitals = model.toRows(read("hospitals.json"), model.HOSPITAL_TEXT);
const years = new Map();
for (const year of model.toRows(read("history.json"), model.HISTORY_TEXT)) years.set(year.ccn, [...(years.get(year.ccn) ?? []), year]);
const print = (value) => process.stdout.write(`${JSON.stringify(value, (_, v) => (Number.isNaN(v) ? null : v))}\n`);

let earlier = []; // as on the page, each setting writes over the results of the one before
for (const sliders of JSON.parse(readFileSync(0, "utf8"))) {
  const scenarios = model.buildScenarios(sliders);
  earlier = hospitals.map((row, i) => model.assess(row, sliders, settings.ladder, earlier[i], scenarios));
  print(hospitals.map((row, i) => {
    const out = earlier[i], steps = model.bridge(row, sliders);
    return {
      ccn: row.ccn, headroom_baseline: out.headroom_baseline, headroom_stressed: out.headroom_stressed,
      ebida_stressed: out.ebida_stressed, headroom_stressed_margin: out.headroom_stressed_margin,
      binding_scenario: out.binding_scenario,
      ...Object.fromEntries(Object.keys(scenarios).flatMap((name) => [`ebida_${name}`, `headroom_${name}`]).map((f) => [f, out[f]])),
      primary_match: out.primary, primary_reason: out.primaryReason(), standalone_match: out.standalone,
      standalone_reason: out.standaloneReason(), alternates: out.alternates,
      verdicts: out.verdicts.map((v) => [v.rung, v.qualifies, v.reason()]),
      principal: Object.values(settings.capital_types).map((t) =>
        model.affordablePrincipal(out.headroom_stressed, t.all_in_rate, t.term_years)),
      medicaid_revenue_est: out.medicaid_revenue_est, bridge_start: steps.start, bridge_headroom: steps.headroom,
      bridge_steps: Object.fromEntries(steps.steps.map((step) => [step.key, step.change])),
      missing_note: model.missingInputsNote(out), match_notes: model.matchNotes(out).join(" "),
    };
  }));
}
print(hospitals.map((row) => ({
  ccn: row.ccn, status: model.statusNotice(row, settings.match_labels), cash_flow: model.cashFlowNote(row),
  books: model.systemBooksNote(row), principal: model.principalNote(row), hud: model.hudSummary(row, settings.ladder),
  owner: model.ownerNote(row, settings.ladder),
  margin: model.percentOrNone(row.operating_margin), ebida: model.moneyOrNone(row.ebida),
  days_cash: model.numberOrNone(row.days_cash_on_hand),
  not_meaningful: Object.keys(settings.meaningful_ranges).filter((name) => !model.meaningful(row, name, settings.meaningful_ranges)),
  coverage: (years.get(row.ccn) ?? []).map((y) => model.coverageLabel(y.debt_service_coverage)),
  old_number: model.oldNumberNote(years.get(row.ccn) ?? []), unusable: model.unusableYearsNote(years.get(row.ccn) ?? []),
})));
