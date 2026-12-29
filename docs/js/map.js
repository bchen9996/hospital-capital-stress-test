// The national map: state outlines and one dot per hospital, drawn on a canvas. Positions come already
// projected (see src/hcap/site.py), on the same 975 x 610 sheet as the state outlines.

const SHEET = [975, 610], MAX_ZOOM = 40, PASSES = 12;
const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();

// State shapes from the us-atlas TopoJSON file: each border is stored once, as steps from point to point.
export function readStates(topology) {
  const { scale, translate } = topology.transform;
  const arcs = topology.arcs.map((arc) => {
    let x = 0, y = 0;
    return arc.map(([dx, dy]) => [(x += dx) * scale[0] + translate[0], (y += dy) * scale[1] + translate[1]]);
  });
  return topology.objects.states.geometries.map(({ id, type, arcs: shape }) => {
    const path = new Path2D(), box = [Infinity, Infinity, -Infinity, -Infinity];
    for (const ring of (type === "Polygon" ? [shape] : shape).flat()) {
      ring.flatMap((i) => (i < 0 ? [...arcs[~i]].reverse() : arcs[i])).forEach(([x, y], n) => {
        if (n) path.lineTo(x, y); else path.moveTo(x, y);
        box[0] = Math.min(box[0], x); box[1] = Math.min(box[1], y);
        box[2] = Math.max(box[2], x); box[3] = Math.max(box[3], y);
      });
      path.closePath();
    }
    return { id, path, box };
  });
}

export class HospitalMap {
  // `dots` is a list of { x, y, band, muted }, in the same order as the hospitals; `band` is 0 to 3, or -1 for unknown.
  constructor(canvas, shapes, { onPick, onHover }) {
    Object.assign(this, { canvas, shapes, onPick, onHover, dots: [], selected: -1, state: null });
    this.pen = canvas.getContext("2d");
    this.view = { k: 1, x: 0, y: 0 };
    this.pointers = new Map();
    this.colors = { land: css("--land"), page: css("--page"), text: css("--text"), mark: css("--mark"),
      none: css("--none"), bands: ["--down-far", "--down", "--up", "--up-far"].map(css) };
    new ResizeObserver(() => this.resize()).observe(canvas);
    this.listen();
  }

  resize() {
    const { clientWidth: width, clientHeight: height } = this.canvas, density = window.devicePixelRatio || 1;
    if (!width || !height) return;
    const old = this.size, middle = old && this.sheetPoint(old.width / 2, old.height / 2);
    Object.assign(this.canvas, { width: Math.round(width * density), height: Math.round(height * density) });
    this.size = { width, height, density };
    const fit = Math.min(width / SHEET[0], height / SHEET[1]);
    this.base = { k: fit, x: (width - SHEET[0] * fit) / 2, y: (height - SHEET[1] * fit) / 2 };
    if (!old) return this.showState(this.state); // a link can name a state before the map has a size
    if (old.width !== width) this.hover(-1);
    this.centreOn(middle, this.view.k);
  }

  // Sheet position to screen position.
  place(x, y) {
    const { k, x: dx, y: dy } = this.view, b = this.base;
    return [(x * b.k + b.x) * k + dx, (y * b.k + b.y) * k + dy];
  }

  // Screen position to sheet position, the reverse of place().
  sheetPoint(x, y) {
    const { k, x: dx, y: dy } = this.view, b = this.base;
    return [((x - dx) / k - b.x) / b.k, ((y - dy) / k - b.y) / b.k];
  }

  // Zoom to `k` with a sheet position in the middle of the map.
  centreOn([x, y], k) {
    const { width, height } = this.size, b = this.base;
    this.moveTo({ k, x: width / 2 - (x * b.k + b.x) * k, y: height / 2 - (y * b.k + b.y) * k });
  }

  moveTo({ k, x, y }) {
    const { width, height } = this.size, zoom = Math.min(MAX_ZOOM, Math.max(1, k));
    const keep = (offset, length) => Math.min(0, Math.max(length * (1 - zoom), offset));
    this.view = { k: zoom, x: keep(x, width), y: keep(y, height) };
    this.canvas.classList.toggle("zoomed", zoom > 1);
    this.draw();
  }

  zoomBy(factor, cx = this.size.width / 2, cy = this.size.height / 2) {
    const { k, x, y } = this.view, zoom = Math.min(MAX_ZOOM, Math.max(1, k * factor)), change = zoom / k;
    this.hover(-1);
    this.moveTo({ k: zoom, x: cx - (cx - x) * change, y: cy - (cy - y) * change });
  }

  pan(dx, dy) { this.moveTo({ ...this.view, x: this.view.x + dx, y: this.view.y + dy }); }

  // Zoom to one state, or back out to the whole country with null.
  showState(id) {
    this.state = id;
    const shape = this.shapes.find((s) => s.id === id);
    if (!this.size) return;
    this.hover(-1);
    if (!shape) return this.moveTo({ k: 1, x: 0, y: 0 });
    const { width, height } = this.size, b = this.base, [x0, y0, x1, y1] = shape.box;
    this.centreOn([(x0 + x1) / 2, (y0 + y1) / 2], Math.min(MAX_ZOOM, 0.85 * Math.min(width / ((x1 - x0) * b.k), height / ((y1 - y0) * b.k))));
  }

  update(dots, selected) {
    this.dots = dots;
    this.selected = selected;
    this.hover(-1); // the label holds the figure from before the change
    this.draw();
  }

  draw() {
    if (this.drawing || !this.size) return;
    this.drawing = requestAnimationFrame(() => { this.drawing = 0; this.paint(); });
  }

  paint() {
    const { pen, colors, view, base, size } = this, { density } = size;
    pen.setTransform(density, 0, 0, density, 0, 0);
    pen.clearRect(0, 0, size.width, size.height);
    const k = base.k * view.k;
    pen.setTransform(density * k, 0, 0, density * k, density * (base.x * view.k + view.x), density * (base.y * view.k + view.y));
    pen.lineWidth = 1 / k;
    pen.strokeStyle = colors.page;
    for (const { id, path } of this.shapes) {
      pen.globalAlpha = this.state && id !== this.state ? 0.5 : 1;
      pen.fillStyle = colors.land;
      pen.fill(path);
      pen.stroke(path);
    }
    pen.globalAlpha = 1;
    pen.setTransform(density, 0, 0, density, 0, 0);
    this.radius = Math.min(7, Math.max(1.7, base.k * 2.7) * view.k ** 0.42);
    // A few hospitals of every kind at a time, starting with a different kind each time. Painting one kind last would
    // put it on top wherever dots crowd together, and the map would look better or worse than the counts say.
    for (let pass = 0; pass < PASSES; pass++) {
      for (let i = 0; i < 5; i++) this.paintBand(((i + pass) % 5) - 1, pass);
    }
    this.paintSelected();
  }

  // Negative headroom is a hollow dot and positive a filled one, so the sign does not depend on color.
  paintBand(band, pass) {
    const { pen, radius, colors, size } = this, hollow = band === 0 || band === 1;
    const width = band === 0 ? radius * 0.62 : radius * 0.42, r = hollow ? radius - width / 2 : radius * (band < 0 ? 0.6 : 1);
    pen.beginPath();
    for (let i = pass; i < this.dots.length; i += PASSES) {
      const dot = this.dots[i];
      if (dot.band !== band || dot.muted || dot.x === null) continue;
      const [x, y] = this.place(dot.x, dot.y);
      if (x < -9 || y < -9 || x > size.width + 9 || y > size.height + 9) continue;
      pen.moveTo(x + r, y);
      pen.arc(x, y, r, 0, 2 * Math.PI);
    }
    pen.fillStyle = hollow ? colors.page : band < 0 ? colors.none : colors.bands[band];
    pen.fill();
    if (hollow) Object.assign(pen, { strokeStyle: colors.bands[band], lineWidth: width }), pen.stroke();
  }

  paintSelected() {
    const dot = this.dots[this.selected], { pen, colors, radius } = this;
    if (!dot || dot.x === null) return;
    const [x, y] = this.place(dot.x, dot.y), r = radius + 5;
    pen.beginPath();
    pen.arc(x, y, r, 0, 2 * Math.PI);
    Object.assign(pen, { fillStyle: colors.mark, strokeStyle: colors.text, lineWidth: 1.5 });
    pen.fill();
    pen.stroke();
    pen.beginPath();
    pen.arc(x, y, radius, 0, 2 * Math.PI);
    pen.fillStyle = dot.band < 0 ? colors.none : colors.bands[dot.band];
    if (dot.band === 0 || dot.band === 1) Object.assign(pen, { strokeStyle: pen.fillStyle, lineWidth: 2 }), pen.stroke();
    else pen.fill();
  }

  nearest(x, y, reach) {
    let best = -1, closest = reach * reach;
    this.dots.forEach((dot, i) => {
      if (dot.muted || dot.x === null) return;
      const [dx, dy] = this.place(dot.x, dot.y), gap = (dx - x) ** 2 + (dy - y) ** 2;
      if (gap < closest) [best, closest] = [i, gap];
    });
    return best;
  }

  listen() {
    const { canvas, pointers } = this, at = (e) => {
      const box = canvas.getBoundingClientRect();
      return [e.clientX - box.left, e.clientY - box.top];
    };
    const touch = (e) => e.pointerType === "touch", reach = (e) => (touch(e) ? 20 : 10);
    const still = (e) => this.travel <= (touch(e) ? 10 : 4); // a tap or click, not a drag
    canvas.addEventListener("pointerdown", (e) => {
      if (e.button) return; // only the main button drags the map or picks a hospital
      pointers.set(e.pointerId, at(e));
      if (pointers.size === 1) this.travel = 0;
      canvas.setPointerCapture(e.pointerId);
    });
    canvas.addEventListener("pointermove", (e) => {
      const [x, y] = at(e), last = pointers.get(e.pointerId);
      if (!last) return this.hover(this.nearest(x, y, reach(e)), x, y);
      const other = [...pointers].find(([id]) => id !== e.pointerId)?.[1];
      if (other) {
        const spread = (p) => Math.hypot(p[0] - other[0], p[1] - other[1]) || 1;
        this.zoomBy(spread([x, y]) / spread(last), (x + other[0]) / 2, (y + other[1]) / 2);
        this.travel = 99;
      } else {
        this.travel += Math.hypot(x - last[0], y - last[1]);
        if (!still(e)) this.pan(x - last[0], y - last[1]), this.hover(-1);
      }
      pointers.set(e.pointerId, [x, y]);
    });
    canvas.addEventListener("pointerup", (e) => {
      const [x, y] = at(e);
      if (pointers.size === 1 && still(e)) {
        const found = this.nearest(x, y, reach(e));
        if (found >= 0) this.onPick(found);
        this.hover(found, x, y); // picking hides the label, and a finger cannot hover, so show it again
      }
      pointers.delete(e.pointerId);
    });
    canvas.addEventListener("pointercancel", (e) => pointers.delete(e.pointerId));
    canvas.addEventListener("pointerleave", (e) => touch(e) || this.hover(-1));
    canvas.addEventListener("dblclick", (e) => this.zoomBy(2, ...at(e)));
    // A plain scroll still scrolls the page. Pinching a trackpad, or holding Ctrl, zooms the map.
    canvas.addEventListener("wheel", (e) => {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault();
      this.zoomBy(Math.exp(-e.deltaY * (e.deltaMode ? 0.1 : 0.01)), ...at(e));
    }, { passive: false });
    canvas.addEventListener("keydown", (e) => {
      const step = 64, keys = { ArrowLeft: [step, 0], ArrowRight: [-step, 0], ArrowUp: [0, step], ArrowDown: [0, -step] };
      if (keys[e.key] && this.view.k > 1) this.pan(...keys[e.key]);
      else if (e.key === "+" || e.key === "=") this.zoomBy(1.6);
      else if (e.key === "-") this.zoomBy(1 / 1.6);
      else return;
      e.preventDefault();
    });
  }

  hover(index, x, y) {
    this.canvas.classList.toggle("over", index >= 0);
    this.onHover(index, x, y);
  }
}
