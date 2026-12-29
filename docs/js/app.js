// The page: reads the data, keeps the settings, and redraws whatever a change affects.
// Every figure comes from model.js; every setting and shared phrase from data/settings.json.
import * as model from "./model.js";
import { HospitalMap, readStates } from "./map.js";
import { ordinaryCase, townName } from "./names.js";

const $ = (id) => document.getElementById(id);
const START_HOSPITAL = "360008"; // Southern Ohio Medical Center: independent, three full years, no caveats
const PAGE = 25;
const SALE = "sale_leaseback";
const SLOW = 8_000, GIVE_UP = 90_000; // milliseconds to wait for the data before saying so, and before stopping
const SLIDERS = {
  medicaid_cut: ["Medicaid revenue cut", percentText], volume_drop: ["Drop in patients", percentText],
  labor_increase: ["Rise in salaries", percentText], target_dscr: ["Required cushion on payments", (v) => `${v.toFixed(2)}x`],
  variable_cost_share: ["Costs that fall with volume", percentText],
};
const SCENARIOS = { baseline: "No shock", medicaid_cut: "Medicaid cut only", volume_drop: "Fewer patients only",
  labor_shock: "Higher salaries only", combined: "All three at once" };
const INTEREST = { estimated: "estimated", "assumed zero": "none reported", missing: "not usable" }; // or taken from the report

const page = { sliders: {}, ccn: START_HOSPITAL, state: "", match: "", view: "primary", sort: "name", down: false, shown: PAGE };
let settings, hospitals, results, startCounts, years, map, rungOrder, dots;

function percentText(value) { return `${Math.round(value * 100)}%`; }

// The Python tool writes "-$1103.0M". The page shows a true minus sign and a comma, and a dash where a name has " - ".
const tidy = (text) => text.replace(/(^|[\s(])-(?=\$?\d)/g, "$1\u2212").replace(/\$\d{4,}/g, model.grouped).replaceAll(" - ", " \u2013 ");
const money = (value) => tidy(model.money(value));
const meaningful = (row, name) => model.meaningful(row, name, settings.meaningful_ranges);
const figure = (row, name, show) => (meaningful(row, name) ? show(row[name]) : "not meaningful");

// An element with its text, attributes and children. Text is always set as text, never as HTML.
function el(tag, options = {}, ...children) {
  const node = document.createElement(tag), { text, className, on, ...rest } = options;
  if (text !== undefined) node.textContent = tidy(String(text));
  if (className) node.className = className;
  for (const [event, act] of Object.entries(on ?? {})) node.addEventListener(event, act);
  for (const [name, value] of Object.entries(rest)) node.setAttribute(name, value);
  node.append(...children.map((child) => (typeof child === "string" ? tidy(child) : child)));
  return node;
}

// Text as the search compares it: no capitals, accents, apostrophes or full stops, and hyphens as spaces. CMS files names
// without apostrophes, and has both "Saint" and "St", so those two are shortened as well.
const plain = (text) => text.normalize("NFD").replace(/[\u0300-\u036f'’.]/g, "").replace(/[-/]/g, " ").toLowerCase();
const short = (text) => text.replace(/\bsaint\b/g, "st").replace(/\bmount\b/g, "mt");

const signed = (value) => (value > 0 ? `+${money(value)}` : money(value));
const matchOf = (result) => result[page.view];
const indexOf = (ccn) => hospitals.findIndex((h) => h.ccn === ccn);
const inView = (row, result) => (!page.state || row.state === page.state) && (!page.match || matchOf(result) === page.match);

// ---------------------------------------------------------------- start

async function read(name) {
  const response = await fetch(name, { signal: AbortSignal.timeout(GIVE_UP) });
  if (!response.ok) throw new Error(`${name}: ${response.status}`);
  return response.json();
}

async function start() {
  const section = document.getElementById(location.hash.slice(1));
  const [config, table, outlines] = await Promise.all(
    ["data/settings.json", "data/hospitals.json", "vendor/states-albers-10m.json"].map(read));
  settings = config;
  // From the most demanding rung down. A sale-leaseback goes last, because it only ever comes with a warning.
  rungOrder = [...settings.rungs.filter((rung) => rung !== SALE).reverse(), SALE];
  hospitals = model.toRows(table, model.HOSPITAL_TEXT);
  for (const row of hospitals) {
    row.name = ordinaryCase(row.hospital_name);
    row.system = ordinaryCase(row.system_name);
    row.stateName = settings.states[row.state].name;
    row.plain = plain(row.name);
    row.search = plain([row.name, row.town_name, row.system, row.stateName, row.ccn].join(" | "));
    row.search += ` | ${short(row.search)}`; // the full words too, so "sain" finds something while it is being typed
    if (Number.isNaN(row.x)) row.x = row.y = null;
  }
  dots = hospitals.map(({ x, y }) => ({ x, y, band: -1, muted: false }));
  [...hospitals].sort((a, b) => a.name.localeCompare(b.name)).forEach((row, i) => { row.nameOrder = i; });
  page.sliders = { ...settings.start };
  if (indexOf(page.ccn) < 0) page.ccn = hospitals[0].ccn;
  results = assessAll(settings.start);
  startCounts = { primary: count(results, "primary"), standalone: count(results, "standalone") };
  readLink();
  buildSliders();
  buildStates();
  buildSearch();
  buildLegend();
  buildTableHead();
  buildMethod();
  clearTimeout(slow);
  $("disclaimer").textContent = settings.disclaimer;
  map = new HospitalMap($("canvas"), readStates(outlines), { onPick: (i) => pick(hospitals[i].ccn), onHover: showTip });
  recalculate();
  setState(page.state);
  if (section) section.scrollIntoView(); // the page was shorter when the browser first went there
  document.documentElement.classList.add("ready"); // smooth scrolling from here on, once nothing above a section can grow
  const file = await read("data/history.json").catch(() => null);
  if (!file) return $("years-notes").replaceChildren(el("p", { className: "hint", text: "These years did not load. Reload the page to try again." }));
  const history = model.toRows(file, model.HISTORY_TEXT), byHospital = new Map();
  for (const year of history) byHospital.set(year.ccn, [...(byHospital.get(year.ccn) ?? []), year]);
  years = byHospital;
  drawYears();
}

const matchOrder = () => [...rungOrder, model.SYSTEM_LEVEL, model.CANNOT_ASSESS, model.CLOSED];
const canLead = (rung) => rung !== SALE || settings.ladder.sale_leaseback.can_be_primary;
// The matches someone can choose. System-level financing is no answer to "if it stood alone".
const choices = () => matchOrder().filter((key) => canLead(key) && !(page.view === "standalone" && key === model.SYSTEM_LEVEL));
// Every hospital's result. Passing the earlier results writes the new ones over them.
function assessAll(sliders, earlier = []) {
  const scenarios = model.buildScenarios(sliders);
  return hospitals.map((row, i) => model.assess(row, sliders, settings.ladder, earlier[i], scenarios));
}

function count(list, view) {
  const counts = {};
  for (const result of list) counts[result[view]] = (counts[result[view]] ?? 0) + 1;
  return counts;
}

// ---------------------------------------------------------------- changes

let waiting = 0, listTimer = 0;
function changed() {
  waiting ||= requestAnimationFrame(() => { waiting = 0; recalculate(); });
}

function recalculate() {
  results = assessAll(page.sliders, results);
  drawSliders();
  drawTally();
  drawRungs();
  drawMap();
  drawHospital();
  clearTimeout(listTimer);
  listTimer = setTimeout(() => { drawList(); writeLink(); }, 150);
}

function filtersChanged() {
  page.shown = PAGE;
  drawTally();
  drawRungs();
  drawMap();
  drawList();
  writeLink();
}

function pick(ccn, { scroll = false } = {}) {
  page.ccn = ccn;
  drawMap();
  drawHospital();
  drawList();
  writeLink();
  if (scroll) {
    $("hospital").scrollIntoView();
    $("hospital").focus({ preventScroll: true });
  }
}

function setState(code) {
  page.state = code;
  $("map-state").value = $("list-state").value = code;
  map.showState(code ? settings.states[code].fips : null);
  filtersChanged();
}

function setMatch(match) {
  page.match = match;
  $("list-match").value = match;
  filtersChanged();
}

// The address holds the hospital and any changed setting, so a link reopens the same result.
function writeLink() {
  const link = new URLSearchParams();
  if (page.ccn !== START_HOSPITAL) link.set("hospital", page.ccn);
  for (const [key, value] of Object.entries(page.sliders)) if (value !== settings.start[key]) link.set(key, value);
  if (page.state) link.set("state", page.state);
  if (page.match) link.set("match", page.match);
  if (page.view !== "primary") link.set("view", page.view);
  const text = link.toString();
  history.replaceState(null, "", text ? `#${text}` : location.pathname + location.search);
}

function readLink() {
  const link = new URLSearchParams(location.hash.slice(1));
  if (indexOf(link.get("hospital")) >= 0) page.ccn = link.get("hospital");
  for (const [key, [low, high, step]] of Object.entries(settings.sliders)) {
    const value = Number(link.get(key));
    if (link.has(key) && value >= low && value <= high) page.sliders[key] = Number((Math.round(value / step) * step).toFixed(2));
  }
  if (Object.hasOwn(settings.states, link.get("state"))) page.state = link.get("state");
  if (link.get("view") === "standalone") page.view = "standalone";
  if (choices().includes(link.get("match"))) page.match = link.get("match");
}

// ---------------------------------------------------------------- sliders

function buildSliders() {
  for (const [key, [label]] of Object.entries(SLIDERS)) {
    const [min, max, step] = settings.sliders[key], id = `slider-${key}`;
    const input = el("input", { id, type: "range", min, max, step, on: { input: () => {
      page.sliders[key] = Number(input.value);
      changed();
    } } });
    input.value = page.sliders[key];
    $("sliders").append(el("div", { className: "slider" }, el("label", { for: id }, el("span", { text: label }),
      el("output", { for: id, id: `${id}-value` })), input));
  }
  $("sliders").addEventListener("submit", (e) => e.preventDefault());
  $("sliders").addEventListener("reset", (e) => {
    e.preventDefault();
    page.sliders = { ...settings.start };
    $("slider-medicaid_cut").focus();
    changed();
  });
}

function drawSliders() {
  let moved = false;
  for (const [key, [, show]] of Object.entries(SLIDERS)) {
    const value = page.sliders[key], [low, high] = settings.sliders[key], input = $(`slider-${key}`);
    const different = value !== settings.start[key];
    moved ||= different;
    input.value = value;
    input.style.setProperty("--at", `${(100 * (value - low)) / (high - low)}%`);
    input.setAttribute("aria-valuetext", show(value));
    $(`slider-${key}-value`).textContent = show(value);
    $(`slider-${key}-value`).classList.toggle("changed", different);
  }
  $("reset").disabled = !moved;
}

// ---------------------------------------------------------------- map and counts

function drawTally() {
  let all = 0, tested = 0, after = 0, before = 0;
  hospitals.forEach((row, i) => {
    const result = results[i];
    if (!inView(row, result)) return;
    all++;
    if (model.isClosed(row) || Number.isNaN(result.headroom_stressed)) return;
    tested++;
    if (result.headroom_stressed <= 0) after++;
    if (result.headroom_baseline <= 0) before++;
  });
  const where = page.state ? ` in ${page.state === "DC" ? "the " : ""}${settings.states[page.state].name}` : "";
  const matched = page.match ? ` matched to ${settings.match_labels[page.match]}` : "";
  const one = tested === 1, have = (n) => (one || n === 1 ? "has" : "have");
  $("tally-number").textContent = tested ? `${model.whole(after)} of ${model.whole(tested)}` : "None";
  if (!tested) $("tally-text").textContent = all ? "of these hospitals can be tested" : `of the hospitals${where} have this match`;
  else {
    $("tally-text").textContent = `hospital${one ? "" : "s"}${where}${matched} ${have(after)} no room for new debt after the bad year, ` +
      `on ${one ? "its" : "their"} own books and with the cushion kept. ` +
      (before ? `${model.whole(before)} ${have(before)} none before it.` : `${one ? "It has" : "All have"} some before it.`);
  }
}

function band(row, result) {
  const margin = result.headroom_stressed_margin;
  if (model.isClosed(row) || Number.isNaN(margin)) return -1;
  let above = 0;
  while (margin >= settings.bands[above]) above++;
  return above;
}

function drawMap() {
  hospitals.forEach((row, i) => {
    dots[i].band = band(row, results[i]);
    dots[i].muted = !inView(row, results[i]) && row.ccn !== page.ccn;
  });
  map.update(dots, indexOf(page.ccn));
}

function buildLegend() {
  const colors = ["--down-far", "--down", "--up", "--up-far"];
  $("legend").append(el("span", { text: "Headroom as a share of patient revenue" }),
    ...settings.band_labels.map((text, i) => {
      const dot = el("i");
      dot.style.borderColor = `var(${colors[i]})`;
      if (i > 1) dot.style.background = `var(${colors[i]})`;
      return el("span", {}, dot, text);
    }));
  const none = el("i");
  none.style.borderColor = none.style.background = "var(--none)";
  $("legend").append(el("span", {}, none, "cannot test, or closed"));
  $("zoom-in").addEventListener("click", () => map.zoomBy(1.6));
  $("zoom-out").addEventListener("click", () => map.zoomBy(1 / 1.6));
}

function showTip(index, x, y) {
  const tip = $("tip");
  tip.hidden = index < 0;
  if (index < 0) return;
  const row = hospitals[index], result = results[index];
  tip.replaceChildren(el("b", { text: row.name }), `${place(row)}. ${headroomText(row, result)}`);
  const width = $("map").clientWidth, left = Math.min(Math.max(0, x + 14), width - tip.offsetWidth);
  tip.style.transform = `translate(${left}px, ${y > 90 ? y - tip.offsetHeight - 14 : y + 18}px)`;
}

const place = (row) => (row.town_name ? `${townName(row.town_name)}, ${row.state}` : row.stateName);

function headroomText(row, result) {
  if (model.isClosed(row)) return "Closed, merged or out of Medicare";
  if (Number.isNaN(result.headroom_stressed)) return "Cannot be tested";
  return `Headroom ${money(result.headroom_stressed)} a year`;
}

function drawRungs() {
  const now = {};
  hospitals.forEach((row, i) => {
    if (!page.state || row.state === page.state) now[matchOf(results[i])] = (now[matchOf(results[i])] ?? 0) + 1;
  });
  const order = rungOrder.filter(canLead);
  order.push(...(page.view === "primary" ? [model.SYSTEM_LEVEL] : []), model.CANNOT_ASSESS, model.CLOSED);
  const most = Math.max(...order.map((key) => now[key] ?? 0), 1);
  const old = document.activeElement?.closest?.("#rungs button")?.dataset.match;
  const fits = [...$("rungs").querySelectorAll("button")].map((b) => b.dataset.match).join() === order.join();
  if (!fits) $("rungs").replaceChildren(...order.map(rungRow));
  for (const button of $("rungs").querySelectorAll("button")) {
    const key = button.dataset.match, total = now[key] ?? 0, change = total - (startCounts[page.view][key] ?? 0);
    button.setAttribute("aria-pressed", page.match === key);
    button.querySelector(".fill").style.transform = `scaleX(${total / most})`;
    button.querySelector(".count").textContent = model.whole(total);
    button.querySelector(".change").textContent = change && !page.state ? `${model.whole(Math.abs(change))} ${change > 0 ? "more" : "fewer"}` : "";
  }
  if (old && !fits) $("rungs").querySelector(`[data-match="${old}"]`)?.focus();
  $("list-match").querySelector(`[value="${model.SYSTEM_LEVEL}"]`).disabled = page.view === "standalone";
  $("rungs-hint").textContent = page.match ? "Choose the highlighted row again to show every hospital"
    : "Choose a row to show only those hospitals on the map and in the list";
}

function rungRow(key) {
  const apart = key === model.SYSTEM_LEVEL || (key === model.CANNOT_ASSESS && page.view === "standalone");
  return el("li", apart ? { className: "apart" } : {}, el("button", { type: "button", "data-match": key,
    on: { click: () => setMatch(page.match === key ? "" : key) } }, el("span", { text: settings.match_labels[key] }),
  el("span", { className: "track", "aria-hidden": "true" }, el("span", { className: "fill" })),
  el("span", { className: "count" }), el("span", { className: "change" })));
}

// ---------------------------------------------------------------- search

function buildStates() {
  const present = Object.entries(settings.states).sort((a, b) => a[1].name.localeCompare(b[1].name));
  for (const id of ["map-state", "list-state"]) {
    $(id).append(...present.map(([code, { name }]) => el("option", { value: code, text: name })));
    $(id).addEventListener("change", (e) => setState(e.target.value));
  }
  $("list-match").append(...Object.entries(settings.match_labels).filter(([key]) => canLead(key))
    .map(([key, label]) => el("option", { value: key, text: label })));
  $("list-match").value = page.match;
  $("list-match").addEventListener("change", (e) => setMatch(e.target.value));
  for (const input of document.getElementsByName("view")) {
    input.checked = input.value === page.view;
    input.addEventListener("change", () => {
      page.view = input.value;
      if (page.view === "standalone" && page.match === model.SYSTEM_LEVEL) return setMatch("");
      filtersChanged();
    });
  }
}

// Hospitals holding every word typed, those whose name starts with the text first.
function find(typed) {
  const text = short(plain(typed)).trim(), words = text.split(/\s+/);
  if (text.length < 2) return [];
  const score = (row) => {
    const names = [row.plain, short(row.plain)]; // "sain" and "saint mary" both find "Saint Marys"
    if (names.some((name) => name.startsWith(text))) return 0;
    if (names.some((name) => name.includes(text))) return 1;
    return plain(row.town_name ?? "").startsWith(text) ? 2 : 3;
  };
  return hospitals.filter((row) => words.every((word) => row.search.includes(word)))
    .map((row) => [score(row), row]).sort((a, b) => a[0] - b[0] || a[1].name.localeCompare(b[1].name))
    .slice(0, 8).map(([, row]) => row);
}

function buildSearch() {
  const input = $("search"), list = $("results");
  let found = [], active = -1;
  const close = () => {
    list.hidden = true;
    active = -1;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
  };
  const choose = (row) => {
    close();
    input.value = "";
    if (page.state && row.state !== page.state) setState("");
    pick(row.ccn, { scroll: true });
  };
  const mark = (next) => {
    active = (next + found.length) % found.length;
    [...list.children].forEach((item, i) => item.setAttribute("aria-selected", i === active));
    list.children[active].scrollIntoView({ block: "nearest" });
    input.setAttribute("aria-activedescendant", `result-${active}`);
  };
  input.addEventListener("input", () => {
    found = find(input.value);
    close();
    const none = input.value.trim().length > 2 && !found.length;
    $("no-results").hidden = !none;
    $("no-results").textContent = none ? "No hospital matches. Try one word of its name, its town, or its state. " +
      "Children\u2019s, psychiatric, rehabilitation, long-term care, VA and military hospitals are not covered." : "";
    if (!found.length) return;
    list.replaceChildren(...found.map((row, i) => el("li", { id: `result-${i}`, role: "option", "aria-selected": "false",
      on: { pointerdown: (e) => e.preventDefault(), click: () => choose(row) } }, row.name,
    el("span", { text: [place(row), row.system].filter(Boolean).join(", ") }))));
    list.hidden = false;
    input.setAttribute("aria-expanded", "true");
  });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Escape") return close();
    if (list.hidden) return;
    if (e.key === "ArrowDown") mark(active + 1);
    else if (e.key === "ArrowUp") mark(active < 0 ? -1 : active - 1);
    else if (e.key === "Enter") choose(found[Math.max(active, 0)]);
    else return;
    e.preventDefault();
  });
  input.addEventListener("blur", close);
}

// ---------------------------------------------------------------- one hospital

function drawHospital() {
  const i = indexOf(page.ccn), row = hospitals[i], result = results[i];
  $("name").textContent = tidy(row.name);
  const about = [row.system ? `Part of ${row.system}` : "Independent", Number.isNaN(row.beds) ? "" : `${model.whole(row.beds)} beds`,
    Number.isNaN(row.star_rating) ? "no star rating" : `${row.star_rating} of 5 stars from CMS`].filter(Boolean).join(", ");
  $("meta").textContent = `${place(row)}. ${about}. Cost report for ${row.is_full_year ? "the year" : `${row.period_days} days`} ending ` +
    `${model.longDate(row.fy_end)}. Medicare number ${row.ccn}.`;
  const notices = [model.statusNotice(row, settings.match_labels), row.older_report_note];
  $("notices").replaceChildren(...notices.filter(Boolean).map((text) => el("p", { className: "notice", text })));
  drawPicked(row, result);
  drawChart(row, result);
  drawMatch(row, result);
  drawFigures(row, result);
  drawScenarios(row, result);
  drawVerdicts(row, result);
  drawYears();
}

function drawPicked(row, result) {
  const value = result.headroom_stressed, known = !Number.isNaN(value) && !model.isClosed(row);
  $("picked").hidden = false;
  $("picked").replaceChildren(el("span", {}, el("span", { className: "marked", text: row.name })),
    el("span", { className: `figure ${value > 0 ? "up" : "down"}`, text: known ? money(value) : "" }),
    el("span", { text: known ? "Headroom a year, after the bad year" : headroomText(row, result) }),
    el("span", { className: "more", text: "Full result" }));
}

const STEP_LABELS = {
  medicaid: (s) => `Medicaid cut, ${percentText(s.medicaid_cut)}`,
  volume: (s) => `Fewer patients, ${percentText(s.volume_drop)}, less costs saved`,
  salaries: (s) => `Salaries up ${percentText(s.labor_increase)}`,
  cushion: (s) => `Cushion, ${s.target_dscr.toFixed(2)}x`,
  debt: () => "Debt payments it already has",
};

function drawChart(row, result) {
  const value = result.headroom_stressed, known = !Number.isNaN(value), closed = model.isClosed(row);
  const notes = [model.principalNote(row), row.system_member && !closed ? model.systemBooksNote(row) : ""];
  const drawNotes = () => $("chart-notes").replaceChildren(...notes.filter(Boolean).map((text) => el("p", { className: "hint", text })));
  $("bridge").hidden = !known;
  if (!known) {
    $("verdict").textContent = "This hospital cannot be tested";
    $("verdict-note").textContent = model.missingInputsNote(result);
    return drawNotes();
  }
  const could = closed ? "could have paid" : "could pay";
  $("verdict").textContent = value > 0 ? `After the bad year it ${could} ${money(value)} more a year on new debt`
    : `After the bad year it ${closed ? "would have been" : "would be"} ${money(-value)} a year short, with the cushion held back`;
  $("verdict-note").textContent = result.headroom_baseline > 0
    ? `Before the bad year it ${could} ${money(result.headroom_baseline)} more.`
    : `Before the bad year it ${closed ? "was" : "is"} already ${money(-result.headroom_baseline)} a year short.`;
  const { start, stressed, headroom, steps } = model.bridge(row, page.sliders), lines = [];
  let level = start;
  lines.push({ key: "start", label: "Cash flow (EBIDA)", from: 0, to: start, text: money(start), kind: "total" });
  for (const step of steps) {
    if (step.key === "cushion") lines.push({ key: "left", label: "Cash flow left", from: 0, to: stressed, text: money(stressed), kind: "total" });
    lines.push({ key: step.key, label: STEP_LABELS[step.key](page.sliders), from: level, to: level + step.change, text: signed(step.change), kind: "" });
    level += step.change;
  }
  lines.push({ key: "end", label: "Headroom", from: 0, to: headroom, text: money(headroom), kind: `total end${headroom > 0 ? "" : " short"}` });
  drawBars(lines);
  notes.unshift(model.cashFlowNote(row));
  if (stressed < 0) {
    notes.unshift("Cash flow is negative after the bad year, so there is nothing to hold back as a cushion. The formula still " +
      "divides by it, which makes the shortfall look a little smaller.");
  }
  drawNotes();
}

// The bars stay in place and move to their new values, so a slider's effect can be followed.
function drawBars(lines) {
  const low = Math.min(0, ...lines.flatMap((l) => [l.from, l.to])), high = Math.max(0, ...lines.flatMap((l) => [l.from, l.to]));
  const span = high - low || 1, at = (v) => (100 * (v - low)) / span;
  const list = $("bridge");
  if (list.children.length !== lines.length) {
    list.replaceChildren(...lines.map(() => el("li", {}, el("span"), el("div", { className: "track", "aria-hidden": "true" },
      el("div", { className: "zero" }), el("div", { className: "bar" })), el("span", { className: "num" }))));
  }
  lines.forEach((line, i) => {
    const item = list.children[i], [label, track, amount] = item.children, [zero, bar] = track.children;
    item.className = line.kind;
    label.textContent = line.label;
    amount.textContent = line.text;
    zero.style.transform = `translateX(min(${at(0)}%, 100% - 1px))`;
    const left = at(Math.min(line.from, line.to)), width = Math.abs(line.to - line.from) / span;
    bar.style.transform = `translateX(${left}%) scaleX(${line.from === line.to ? 0 : Math.max(width, 0.002)})`;
  });
}

function drawMatch(row, result) {
  const labels = settings.match_labels, system = result.primary === model.SYSTEM_LEVEL;
  const parts = [el("p", { className: "label", text: "Capital match" }), el("h3", { className: "answer", text: labels[result.primary] }),
    el("p", { text: result.primaryReason() })];
  if (system) {
    parts.push(el("p", { className: "label", text: "If it stood alone" }), el("p", { className: "second", text: labels[result.standalone] }),
      el("p", { text: result.standaloneReason() }));
  }
  parts.push(...[...model.matchNotes(result), model.ownerNote(row, settings.ladder)].filter(Boolean).map((text) => el("p", { text })));
  if (result.alternates.length) {
    parts.push(el("p", { className: "label", text: system ? "Also fits on its own figures" : "Also fits" }),
      ...rungOrder.filter((rung) => result.alternates.includes(rung)).map((rung) => el("p", { className: "second", text: labels[rung] })));
  }
  if ([result.primary, result.standalone, ...result.alternates].includes(SALE)) parts.push(el("p", { text: settings.sale_leaseback_warning.replace(/^WARNING: a/, "A") }));
  if (!model.isClosed(row)) parts.push(el("p", { className: "label", text: "This is a screen, not an eligibility decision." }));
  $("match").replaceChildren(...parts);
}

const cells = (...values) => el("tr", {}, ...values.map((v) => (v instanceof Node ? v : el("td", { text: v }))));
const amount = (text) => el("td", { className: "num", text });

function drawFigures(row, result) {
  const line = settings.form_lines, money = model.moneyOrNone, percent = model.percentOrNone;
  // What stands in the form line column when a figure is not on the form.
  const interest = INTEREST[row.interest_source] ?? line.interest_expense;
  const principal = { reported: line.current_portion_ltd, none: "none reported", missing: "not usable" }[row.principal_source] ?? "estimated";
  const medicaidReported = result.medicaid_revenue_est === row.medicaid_net_revenue;
  const rows = [
    [line.net_patient_revenue, "Net patient revenue", money(row.net_patient_revenue)],
    [medicaidReported ? line.medicaid_net_revenue : `from ${line.days}`, "of which Medicaid", money(result.medicaid_revenue_est)],
    [line.operating_expense, "Operating expense", money(row.operating_expense)],
    [line.salaries, "of which salaries", money(row.salaries)],
    [line.net_income, "Net income", money(row.net_income)],
    [interest, "Interest", money(row.interest_expense)],
    [line.depreciation, "Depreciation", money(row.depreciation)],
    ["calculated", "EBIDA", money(row.ebida), "sum"],
    ["calculated", "EBIDA counted for headroom", money(row.recurring_ebida), "sum"],
    [principal, "Loan principal due", money(row.principal_due)],
    ["calculated", "Debt payments", money(row.existing_debt_service), "sum"],
    [line.total_fixed_assets, "Fixed assets", money(row.total_fixed_assets)],
    ["calculated", "Operating margin", figure(row, "operating_margin", percent)],
    ["calculated", "Days cash on hand", figure(row, "days_cash_on_hand", (v) => model.numberOrNone(v))],
    ["calculated", "Average age of plant", figure(row, "avg_age_of_plant", (v) => model.numberOrNone(v, " years"))],
    ["calculated", "Debt to capitalization", figure(row, "debt_to_capitalization", percent)],
    [line.days, "Medicaid share of days", percent(row.medicaid_share_days)],
    [line.days, "Medicare share of days", percent(row.medicare_share_days)],
  ];
  $("figures").tBodies[0].replaceChildren(...rows.map(([ref, item, value, kind]) => {
    const tr = cells(el("td", { className: "ref", text: ref }), item, amount(value));
    if (kind) tr.className = kind;
    return tr;
  }));
  const scaled = row.is_full_year ? "" : `The report covers ${row.period_days} days, so amounts are scaled to a full year. `;
  const odd = Object.keys(settings.meaningful_ranges).some((name) => !meaningful(row, name));
  const oddNote = odd ? "A figure that is not meaningful cannot be right, or its size says nothing. " : "";
  $("figures-note").textContent = scaled + oddNote + (row.flags ? `Caveats: ${row.flags}.` : "");
}

function drawScenarios(row, result) {
  $("scenarios").tBodies[0].replaceChildren(...Object.entries(SCENARIOS).map(([key, label]) => cells(label,
    amount(model.moneyOrNone(key === "baseline" ? row.recurring_ebida : result[`ebida_${key}`])),
    amount(model.moneyOrNone(result[`headroom_${key}`])))));
  const none = Number.isNaN(result.headroom_stressed);
  $("borrow").tBodies[0].replaceChildren(...Object.values(settings.capital_types).map((t) => {
    const name = el("td", { text: t.label });
    name.append(el("span", { className: "basis", text: t.basis }));
    return cells(name, amount(model.percent(t.all_in_rate, 2)), amount(String(t.term_years)),
      amount(none || model.isClosed(row) ? "n/a" : model.money(model.affordablePrincipal(result.headroom_stressed, t.all_in_rate, t.term_years))));
  }));
}

function drawYears() {
  if (!years) return;
  const row = hospitals[indexOf(page.ccn)], mine = years.get(page.ccn) ?? [];
  $("years").tBodies[0].replaceChildren(...mine.map((y) => cells(model.monthYear(y.fy_end),
    amount(figure(y, "operating_margin", model.percentOrNone)), amount(model.coverageLabel(y.debt_service_coverage)),
    INTEREST[y.interest_source] ?? "reported")));
  const notes = [model.unusableYearsNote(mine), model.oldNumberNote(mine), model.isClosed(row) ? "" : model.hudSummary(row, settings.ladder)];
  $("years-notes").replaceChildren(...notes.filter(Boolean).map((text) => el("p", { className: "hint", text })));
}

function drawVerdicts(row, result) {
  if (!result.verdicts.length) {
    $("verdicts").replaceChildren(el("li", {}, el("p", { text: model.isClosed(row)
      ? "No source was tested because this hospital closed, merged or left Medicare."
      : "No source was tested, because this hospital could not be put through the bad year." })));
    return;
  }
  const inOrder = rungOrder.map((rung) => result.verdicts.find((v) => v.rung === rung));
  $("verdicts").replaceChildren(...inOrder.map((v) => {
    const answer = v.qualifies === null ? "Unknown" : v.qualifies ? "Fits" : "Does not fit";
    return el("li", {}, el("b", {}, settings.match_labels[v.rung], el("span", { className: v.qualifies ? "fits" : "", text: answer })),
      el("p", { text: v.reason() }));
  }));
}

// ---------------------------------------------------------------- list

// Each column sorts by `value`. Number columns also have `show`, which turns the value into text. A figure that is not
// meaningful counts as missing, so it does not head the list.
const COLUMNS = {
  name: { label: "Hospital", value: (r) => r.nameOrder },
  match: { label: "Match", value: (_, x) => matchOrder().indexOf(matchOf(x)), text: (x) => settings.match_labels[matchOf(x)] },
  before: { label: "Headroom before", value: (_, x) => x.headroom_baseline, show: model.moneyOrNone },
  after: { label: "Headroom after", value: (_, x) => x.headroom_stressed, show: model.moneyOrNone },
  share: { label: "After, share of revenue", value: (_, x) => x.headroom_stressed_margin, show: model.percentOrNone },
  margin: { label: "Operating margin", value: (r) => (meaningful(r, "operating_margin") ? r.operating_margin : NaN), show: model.percentOrNone },
  cash: { label: "Days cash", value: (r) => (meaningful(r, "days_cash_on_hand") ? r.days_cash_on_hand : NaN), show: (v) => (Number.isNaN(v) ? "n/a" : model.whole(Math.round(v) || 0)) },
};

function buildTableHead() {
  $("table").tHead.rows[0].append(...Object.entries(COLUMNS).map(([key, column]) => el("th", { scope: "col", className: column.show ? "num" : "",
    "data-key": key }, el("button", { type: "button", text: column.label, on: { click: () => {
    page.down = page.sort === key ? !page.down : false;
    page.sort = key;
    page.shown = PAGE;
    drawList();
  } } }))));
  $("more").addEventListener("click", () => {
    const next = page.shown;
    page.shown += 100;
    drawList();
    $("table").tBodies[0].rows[next].querySelector("button").focus(); // this button goes away after the last hospital
  });
  $("download").addEventListener("click", download);
  $("copy").addEventListener("click", copyLink);
}

// Hospitals that pass the filters, sorted. Missing values go last whichever way the list is sorted, and ties go by name.
function listed() {
  const { value } = COLUMNS[page.sort], way = page.down ? -1 : 1;
  return hospitals.map((row, i) => [row, results[i], value(row, results[i])]).filter(([row, result]) => inView(row, result))
    .sort(([a, , x], [b, , y]) => Number.isNaN(x) - Number.isNaN(y) || way * (x - y) || a.nameOrder - b.nameOrder);
}

function drawList() {
  const rows = listed();
  $("list-count").textContent = `${model.whole(rows.length)} hospital${rows.length === 1 ? "" : "s"}, using the settings above`;
  for (const th of $("table").tHead.rows[0].cells) {
    if (th.dataset.key === page.sort) th.setAttribute("aria-sort", page.down ? "descending" : "ascending");
    else th.removeAttribute("aria-sort");
  }
  $("table").tBodies[0].replaceChildren(...rows.slice(0, page.shown).map(([row, result]) => {
    const tr = el("tr", row.ccn === page.ccn ? { className: "current" } : {}, ...Object.values(COLUMNS).map((column) => {
      if (column.show) return el("td", { className: "num", text: column.show(column.value(row, result)) });
      if (column.text) return el("td", { text: column.text(result) });
      return el("td", {}, el("button", { type: "button", text: row.name, on: { click: () => pick(row.ccn, { scroll: true }) } }),
        el("span", { text: place(row) }));
    }));
    return tr;
  }));
  const left = rows.length - page.shown;
  $("more").hidden = left <= 0;
  $("more").textContent = `Show ${Math.min(left, 100)} more`;
}

function download() {
  const round = (v, digits = 0) => (Number.isNaN(v) ? "" : Number(v.toFixed(digits)));
  const guard = (v) => (typeof v === "string" && /^[=+@-]/.test(v) ? `'${v}` : v ?? ""); // a spreadsheet would run it as a formula
  const quote = (v) => `"${String(guard(v)).replaceAll('"', '""')}"`;
  const columns = {
    "Medicare number": (r) => r.ccn, Hospital: (r) => r.name, Town: (r) => townName(r.town_name ?? ""), State: (r) => r.state, "Health system": (r) => r.system,
    "Report ends": (r) => r.fy_end, Match: (_, x) => settings.match_labels[x.primary],
    "If it stood alone": (_, x) => settings.match_labels[x.standalone],
    "Headroom before ($ a year)": (_, x) => round(x.headroom_baseline), "Headroom after ($ a year)": (_, x) => round(x.headroom_stressed),
    "For-profit owner": (r) => (r.for_profit ? "yes" : "no"), "Net patient revenue ($)": (r) => round(r.net_patient_revenue), "EBIDA ($)": (r) => round(r.ebida),
    "Debt payments ($)": (r) => round(r.existing_debt_service), "Operating margin": (r) => round(r.operating_margin, 4),
    "Days cash on hand": (r) => round(r.days_cash_on_hand, 1), Caveats: (r) => r.flags, "Medicare number note": (r) => r.medicare_note,
    "Older report note": (r) => r.older_report_note,
  };
  const used = Object.entries(SLIDERS).map(([key, [label, show]]) => `${label} ${show(page.sliders[key])}`).join("; ");
  const lines = [Object.keys(columns).map(quote), ...listed().map((pair) => Object.values(columns).map((get) => quote(get(...pair)))),
    [quote(`Settings: ${used}`)], [quote(settings.disclaimer)]];
  const link = el("a", { href: URL.createObjectURL(new Blob(["\ufeff", lines.map((l) => l.join(",")).join("\r\n")], { type: "text/csv" })),
    download: `hospital-capital${page.state ? `-${page.state}` : ""}.csv` });
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 60_000); // some phones ask before they save it
}

async function copyLink() {
  writeLink();
  const link = new URL(location.href), parts = new URLSearchParams(link.hash.slice(1));
  parts.set("hospital", page.ccn);
  link.hash = parts;
  try {
    await navigator.clipboard.writeText(link.href);
    $("copy").textContent = "Link copied";
  } catch {
    history.replaceState(null, "", link);
    $("copy").textContent = "Copy it from the address bar";
  }
  setTimeout(() => { $("copy").textContent = "Copy link to this result"; }, 2500);
}

// ---------------------------------------------------------------- method

function buildMethod() {
  const open = hospitals.filter((row) => !model.isClosed(row)), start = settings.start;
  const ends = hospitals.map((row) => row.fy_end).sort();
  const facts = {
    target: `${start.target_dscr.toFixed(2)}x`, variable: percentText(start.variable_cost_share), hospitals: model.whole(hospitals.length),
    first: model.monthYear(ends[0]), last: model.monthYear(ends.at(-1)), unplaced: model.whole(hospitals.filter((r) => r.x === null).length),
    interest: model.whole(hospitals.filter((r) => r.interest_source === "estimated").length),
    principal: model.whole(hospitals.filter((r) => (r.principal_source ?? "").startsWith("estimated")).length),
    unknown: model.whole(open.filter((r) => Number.isNaN(model.stressTest(r, start).headroom_stressed)).length),
    older: model.whole(hospitals.filter((r) => r.older_report === "used" || r.older_report === "added").length),
  };
  for (const node of document.querySelectorAll("[data-fill]")) node.textContent = facts[node.dataset.fill];
  $("sources").tBodies[0].append(...settings.sources.map((s) => {
    const source = el("td", { text: `${s.source} ` });
    if (s.url) source.append(el("a", { href: s.url, text: s.link }));
    return cells(s.setting, s.value, s.basis, source);
  }));
  // Small screens stack this table's cells, which can hide the table from screen readers. The roles keep it one.
  for (const [part, role] of Object.entries({ tbody: "rowgroup", tr: "row", td: "cell" })) {
    for (const node of $("sources").querySelectorAll(part)) node.setAttribute("role", role);
  }
}

window.addEventListener("hashchange", () => {
  if (!results) return;
  if (location.hash && !location.hash.includes("=")) return writeLink(); // a link to a section: put the settings back in the address
  Object.assign(page, { sliders: { ...settings.start }, ccn: START_HOSPITAL, state: "", match: "", view: "primary" });
  readLink();
  for (const input of document.getElementsByName("view")) input.checked = input.value === page.view;
  $("list-match").value = page.match;
  recalculate();
  setState(page.state);
});

const slow = setTimeout(() => { $("tally-text").textContent = "Still loading. The hospital data is about 1 MB."; }, SLOW);
start().catch((error) => {
  console.error(error);
  $("problem").hidden = false;
  $("problem").textContent = "The hospital data did not load. Check your connection and reload the page.";
  $("tally-text").textContent = "";
}).finally(() => clearTimeout(slow));
