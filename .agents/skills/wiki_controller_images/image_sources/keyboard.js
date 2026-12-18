/* The Key Bindings screen's drawn keyboard in SVG, on top of gh.js and the generated keyboard-data.js.
   - The cap layout and text fitting follow GHKeyboardViewLayout.cs (Build, FitCorner, FitLabel).
   - The painting follows GHKeyboardView.cs in its light theme: chassis, wells, beveled caps with a lower edge,
     category band and tint, flat free caps, hatch, marks, arrows and the selected key.
   - The legend follows ApplyLegend in KeyBindingsPage.Layout.cs and the sizes of GHKeyBindingsPageLayout.cs.
   The layout is in DIPs; KB.keyboard draws it scaled to device pixels. */

"use strict";

var KB = window.KB || {};
window.KB = KB;

/* GHKeyboardViewLayout constants */
KB.L = {
  minLabel: 11, minWordLabel: 10, maxLabel: 13, minCorner: 11, minCornerShrink: 9, maxCorner: 13,
  band: 4, inset: 6, ascent: 0.76, descent: 0.21, lineSpacing: 1.05,
  sizeStep: 0.5, sizeFactor: 0.26, gapFactor: 0.07, bandTextGap: 0.5
};

/* GHKeyboardView light theme */
KB.C = {
  chassis: [0x30, 0x25, 0x1C], well: [0x3B, 0x2E, 0x24], chassisOutline: [0x1C, 0x14, 0x0E],
  wellShade: [0x1C, 0x14, 0x0E], wellRim: [0x5E, 0x50, 0x44],
  cap: [0xF2, 0xEA, 0xD8], capFree: [0xBD, 0xB3, 0xA1], freeOutline: [0x8E, 0x86, 0x79],
  capModifier: [0xD8, 0xCD, 0xB6], capDim: [0xE2, 0xD8, 0xC3], edge: [0x8A, 0x7A, 0x64],
  text: [0x2B, 0x21, 0x18], secondary: [0x6B, 0x5D, 0x4D], accent: [0xB0, 0x70, 0x00], changed: [0xC0, 0x80, 0x00],
  selectedFill: [0x8C, 0x62, 0x00], selectedText: [0xFF, 0xFF, 0xFF], selectedEdge: [0x5C, 0x40, 0x00]
};

/* GHKeyboardView.CategoryColor, by the category's display name */
KB.CATEGORY = {
  Movement: [0x00, 0x72, 0xB2], Combat: [0xD5, 0x5E, 0x00], Items: [0xE6, 0x9F, 0x00], Magic: [0xCC, 0x79, 0xA7],
  Interaction: [0x00, 0x9E, 0x73], Info: [0x56, 0xB4, 0xE9], Game: [0xA6, 0x76, 0x1D], Interface: [0x8C, 0x8C, 0x8C],
  Debug: [0x7B, 0x4F, 0xA0], Other: [0x6E, 0x6E, 0x6E]
};

KB.CAP_RADIUS = 5;
KB.CHASSIS_RADIUS = 8;
KB.BLOCK_RADIUS = 5;

/* Colors as Skia blends them: each channel cast to a byte */
KB.blend = (c, t, a) => [0, 1, 2].map(i => Math.trunc(c[i] + (t[i] - c[i]) * a));
KB.lighten = (c, a) => KB.blend(c, [255, 255, 255], a);
KB.rgb = (c, alpha) => alpha === undefined ? `rgb(${c[0]},${c[1]},${c[2]})` : `rgba(${c[0]},${c[1]},${c[2]},${GH.n(alpha)})`;
KB.hex = c => "#" + c.map(v => v.toString(16).padStart(2, "0")).join("").toUpperCase();

KB.measure = (t, s) => GH.measure(t, GH.FONTS.lato, s);
KB.measureCorner = (t, s) => GH.measure(t, GH.FONTS.latoBold, s);

KB.clamp = (v, lo, hi) => v < lo ? lo : v > hi ? hi : v;
KB.blockHeight = (size, lines) => lines <= 0 ? 0 : size * (KB.L.ascent + KB.L.descent + (lines - 1) * KB.L.lineSpacing);

KB.fitSize = function (measure, text, start, min, maxWidth) {
  if (!text)
    return start;
  let size = start;
  while (size > min && measure(text, size) > maxWidth)
    size = Math.max(min, size - KB.L.sizeStep);
  return size;
};

KB.ellipsize = function (measure, text, size, maxWidth) {
  if (!text || maxWidth <= 0)
    return "";
  if (measure(text, size) <= maxWidth)
    return text;
  for (let n = text.length - 1; n > 0; n--) {
    const candidate = text.substring(0, n).trimEnd() + "\u2026";
    if (measure(candidate, size) <= maxWidth)
      return candidate;
  }
  return measure("\u2026", size) <= maxWidth ? "\u2026" : "";
};

KB.tryWrap = function (measure, text, size, maxWidth) {
  for (let i = text.length - 1; i > 0; i--) {
    let head, tail;
    if (text[i] === " ") {
      head = text.substring(0, i).trimEnd();
      tail = text.substring(i + 1).trimStart();
    } else if (text[i - 1] === "-") {
      head = text.substring(0, i);
      tail = text.substring(i);
    } else {
      continue;
    }
    if (head.length === 0 || tail.length === 0)
      continue;
    if (measure(head, size) <= maxWidth)
      return [head, tail];
  }
  return null;
};

KB.fitCorner = function (cap, k, text, start, maxWidth) {
  cap.cornerArrow = null;
  if (!text || maxWidth <= 0) {
    cap.corner = "";
    return start;
  }
  const m = KB.measureCorner;
  let size = KB.fitSize(m, text, start, KB.L.minCorner, maxWidth);
  if (m(text, size) <= maxWidth) {
    cap.corner = text;
    return size;
  }
  if (k.shortCorner) {
    const s = KB.fitSize(m, k.shortCorner, start, KB.L.minCorner, maxWidth);
    if (m(k.shortCorner, s) <= maxWidth) {
      cap.corner = k.shortCorner;
      return s;
    }
  }
  if (k.cornerArrow) {
    cap.corner = "";
    cap.cornerArrow = k.cornerArrow;
    return start;
  }
  size = KB.fitSize(m, text, KB.L.minCorner, KB.L.minCornerShrink, maxWidth);
  cap.corner = KB.ellipsize(m, text, size, maxWidth);
  return size;
};

KB.fitLabel = function (cap, text, start, maxWidth) {
  const m = KB.measure;
  const available = cap.labelBottom - cap.labelTop;
  const set = (size, a, b) => { cap.labelSize = size; cap.label = a || ""; cap.label2 = b || ""; };
  let size = start;
  for (;;) {
    if (KB.blockHeight(size, 1) <= available && m(text, size) <= maxWidth)
      return set(size, text, "");
    if (KB.blockHeight(size, 2) <= available) {
      const w = KB.tryWrap(m, text, size, maxWidth);
      if (w && m(w[1], size) <= maxWidth)
        return set(size, w[0], w[1]);
    }
    if (size <= KB.L.minLabel)
      break;
    size = Math.max(KB.L.minLabel, size - KB.L.sizeStep);
  }
  if (text.indexOf(" ") < 0) {
    size = KB.fitSize(m, text, KB.L.minLabel, KB.L.minWordLabel, maxWidth);
    if (KB.blockHeight(size, 1) <= available)
      set(size, KB.ellipsize(m, text, size, maxWidth), "");
    return;
  }
  size = KB.L.minLabel;
  const w = KB.blockHeight(size, 2) <= available ? KB.tryWrap(m, text, size, maxWidth) : null;
  if (w) {
    const second = KB.ellipsize(m, w[1], size, maxWidth);
    if (second.length > 0)
      set(size, w[0], second);
    else
      set(size, KB.ellipsize(m, text, size, maxWidth), "");
  } else if (KB.blockHeight(size, 1) <= available) {
    set(size, KB.ellipsize(m, text, size, maxWidth), "");
  }
};

/* The layout of a figure's keys at a unit (DIPs per key unit), as GHKeyboardViewLayout.Build gives it for the area
   that fits that unit. keys is the figure's key list, possibly with changed states. */
KB.layout = function (fig, unit, keys) {
  keys = keys || fig.keys;
  const L = KB.L;
  const gap = Math.max(1, unit * L.gapFactor);
  const half = gap / 2;
  const ox = L.inset, oy = L.inset;
  const sidePad = Math.max(1.5, unit * 0.05);
  const bottomPad = Math.max(1, unit * 0.02);
  const cornerSize = KB.clamp(unit * L.sizeFactor, L.minCorner, L.maxCorner);
  const labelSize = KB.clamp(unit * L.sizeFactor, L.minLabel, L.maxLabel);
  const caps = keys.map(k => {
    const cap = { k: k, iso: !!k.isoEnter };
    cap.left = ox + k.x * unit + half;
    cap.top = oy + k.y * unit + half;
    cap.right = ox + (k.x + k.w) * unit - half;
    cap.bottom = oy + (k.y + k.h) * unit - half;
    if (cap.iso) {
      cap.notchRight = ox + (k.x + 0.25) * unit + half;
      cap.notchTop = oy + (k.y + 1) * unit - half;
    } else {
      cap.notchRight = cap.left;
      cap.notchTop = cap.bottom;
    }
    const upper = cap.iso ? cap.notchTop : cap.bottom;
    cap.bandBottom = cap.top + Math.min(L.band, (upper - cap.top) / 4);
    const innerLeft = cap.left + sidePad, innerRight = cap.right - sidePad;
    const textWidth = innerRight - innerLeft;
    const upperBottom = upper - bottomPad;
    cap.cornerLeft = innerLeft;
    cap.cornerRight = innerRight;
    cap.cornerTop = Math.min(upperBottom, cap.bandBottom + L.bandTextGap);
    const cs = KB.fitCorner(cap, k, k.corner, cornerSize, textWidth);
    cap.cornerSize = cs;
    cap.cornerBottom = Math.min(upperBottom, cap.cornerTop + KB.blockHeight(cs, 1));
    cap.cornerBaseline = cap.cornerTop + cs * L.ascent;
    cap.labelLeft = innerLeft;
    cap.labelRight = innerRight;
    cap.labelTop = cap.cornerBottom;
    cap.labelBottom = Math.max(cap.cornerBottom, upperBottom);
    cap.label = "";
    cap.label2 = "";
    cap.labelSize = labelSize;
    if (k.label && textWidth > 0)
      KB.fitLabel(cap, k.label, labelSize, textWidth);
    const lines = !cap.label ? 0 : !cap.label2 ? 1 : 2;
    const bh = KB.blockHeight(cap.labelSize, Math.max(1, lines));
    const top = cap.labelTop + Math.max(0, (cap.labelBottom - cap.labelTop - bh) / 2);
    cap.labelBaseline = top + cap.labelSize * L.ascent;
    cap.label2Baseline = cap.labelBaseline + cap.labelSize * L.lineSpacing;
    return cap;
  });
  return {
    unit: unit, gap: gap, caps: caps,
    width: fig.width * unit + 2 * L.inset, height: fig.height * unit + 2 * L.inset,
    wells: fig.wells.map(c => c.map((v, i) => (i % 2 === 0 ? ox : oy) + v * unit))
  };
};

/* SVG path data of a cap: a rounded rectangle, or the ISO Enter's L */
KB.capPath = function (cap) {
  if (cap.iso) {
    return `M${GH.n(cap.left)} ${GH.n(cap.top)}L${GH.n(cap.right)} ${GH.n(cap.top)}L${GH.n(cap.right)} ${GH.n(cap.bottom)}` +
      `L${GH.n(cap.notchRight)} ${GH.n(cap.bottom)}L${GH.n(cap.notchRight)} ${GH.n(cap.notchTop)}L${GH.n(cap.left)} ${GH.n(cap.notchTop)}Z`;
  }
  const r = Math.min(KB.CAP_RADIUS, (cap.right - cap.left) / 2, (cap.bottom - cap.top) / 2);
  const l = cap.left, t = cap.top, rt = cap.right, b = cap.bottom;
  return `M${GH.n(l + r)} ${GH.n(t)}L${GH.n(rt - r)} ${GH.n(t)}A${GH.n(r)} ${GH.n(r)} 0 0 1 ${GH.n(rt)} ${GH.n(t + r)}` +
    `L${GH.n(rt)} ${GH.n(b - r)}A${GH.n(r)} ${GH.n(r)} 0 0 1 ${GH.n(rt - r)} ${GH.n(b)}L${GH.n(l + r)} ${GH.n(b)}` +
    `A${GH.n(r)} ${GH.n(r)} 0 0 1 ${GH.n(l)} ${GH.n(b - r)}L${GH.n(l)} ${GH.n(t + r)}A${GH.n(r)} ${GH.n(r)} 0 0 1 ${GH.n(l + r)} ${GH.n(t)}Z`;
};

/* A well contour with its corners rounded to radius, or to half the shorter edge beside a corner (AddWellShape) */
KB.wellPath = function (c, radius) {
  const n = c.length / 2;
  let d = `M${GH.n((c[0] + c[2]) / 2)} ${GH.n((c[1] + c[3]) / 2)}`;
  const kappa = 0.5523;
  for (let step = 1; step <= n; step++) {
    const i = step % n, p = (i + n - 1) % n, q = (i + 1) % n;
    const x = c[2 * i], y = c[2 * i + 1];
    let inX = x - c[2 * p], inY = y - c[2 * p + 1], outX = c[2 * q] - x, outY = c[2 * q + 1] - y;
    const inL = Math.hypot(inX, inY), outL = Math.hypot(outX, outY);
    const r = Math.min(radius, Math.min(inL, outL) / 2);
    inX /= inL; inY /= inL; outX /= outL; outY /= outL;
    const ax = x - inX * r, ay = y - inY * r, bx = x + outX * r, by = y + outY * r;
    const h = r * kappa;
    d += `L${GH.n(ax)} ${GH.n(ay)}C${GH.n(ax + inX * h)} ${GH.n(ay + inY * h)} ${GH.n(bx - outX * h)} ${GH.n(by - outY * h)} ${GH.n(bx)} ${GH.n(by)}`;
  }
  return d + "Z";
};

KB.dirVector = function (dir) {
  const d = 0.7071;
  return { W: [-1, 0], NW: [-d, -d], N: [0, -1], NE: [d, -d], E: [1, 0], SE: [d, d], S: [0, 1], SW: [-d, d] }[dir] || [0, 0];
};

KB.line = (x0, y0, x1, y1, color, width, round) =>
  `<line x1="${GH.n(x0)}" y1="${GH.n(y0)}" x2="${GH.n(x1)}" y2="${GH.n(y1)}" stroke="${color}" stroke-width="${GH.n(width)}"` +
  (round ? ` stroke-linecap="round"` : "") + `/>`;

KB.arrows = function (cap, dir, mode, color) {
  const v = KB.dirVector(dir);
  const cx = (cap.labelLeft + cap.labelRight) / 2, cy = (cap.labelTop + cap.labelBottom) / 2;
  const room = Math.min(cap.labelRight - cap.labelLeft, cap.labelBottom - cap.labelTop) * 0.45;
  const extent = Math.min(cap.labelSize * 0.75, room);
  if (extent <= 1)
    return "";
  const heads = mode === "Run" ? 3 : mode === "Far" ? 2 : 1;
  const x1 = cx + v[0] * extent, y1 = cy + v[1] * extent;
  let s = KB.line(cx - v[0] * extent, cy - v[1] * extent, x1, y1, color, 1.5, true);
  const head = Math.min(cap.labelSize * 0.4, extent * 0.6);
  const spacing = Math.min(cap.labelSize * 0.32, extent * 0.45);
  for (let i = 0; i < heads; i++) {
    const tx = x1 - v[0] * spacing * i, ty = y1 - v[1] * spacing * i;
    s += KB.line(tx, ty, tx + (-v[0] - v[1]) * head * 0.7071, ty + (-v[1] + v[0]) * head * 0.7071, color, 1.5, true);
    s += KB.line(tx, ty, tx + (-v[0] + v[1]) * head * 0.7071, ty + (-v[1] - v[0]) * head * 0.7071, color, 1.5, true);
  }
  return s;
};

KB.cornerArrow = function (cap, color) {
  const v = KB.dirVector(cap.cornerArrow);
  const half = Math.min(cap.cornerSize, cap.cornerRight - cap.cornerLeft) * 0.4;
  if (half <= 1)
    return "";
  const cx = cap.cornerLeft + half, cy = (cap.cornerTop + cap.cornerBottom) / 2;
  const tx = cx + v[0] * half, ty = cy + v[1] * half, head = half * 0.7;
  return KB.line(cx - v[0] * half, cy - v[1] * half, tx, ty, color, 1.5, true) +
    KB.line(tx, ty, tx + (-v[0] - v[1]) * head * 0.7071, ty + (-v[1] + v[0]) * head * 0.7071, color, 1.5, true) +
    KB.line(tx, ty, tx + (-v[0] + v[1]) * head * 0.7071, ty + (-v[1] - v[0]) * head * 0.7071, color, 1.5, true);
};

KB.lock = function (x, y, size, color) {
  const bodyTop = y + size * 0.45;
  const sw = Math.max(1, size * 0.14);
  const ax = x + size * 0.2, aw = size * 0.6, ay = y, ah = bodyTop + size * 0.3 - y;
  /* DrawArc(arc, 180, 180): the upper half of the ellipse in the arc rectangle */
  return `<rect x="${GH.n(x)}" y="${GH.n(bodyTop)}" width="${GH.n(size)}" height="${GH.n(y + size - bodyTop)}" fill="${color}"/>` +
    `<path d="M${GH.n(ax)} ${GH.n(ay + ah / 2)}A${GH.n(aw / 2)} ${GH.n(ah / 2)} 0 0 1 ${GH.n(ax + aw)} ${GH.n(ay + ah / 2)}" fill="none" stroke="${color}" stroke-width="${GH.n(sw)}"/>`;
};

KB.clock = function (x, y, size, color) {
  const r = size / 2, cx = x + r, cy = y + r;
  const sw = Math.max(1, size * 0.12);
  return `<circle cx="${GH.n(cx)}" cy="${GH.n(cy)}" r="${GH.n(r - sw / 2)}" fill="none" stroke="${color}" stroke-width="${GH.n(sw)}"/>` +
    KB.line(cx, cy, cx, cy - r * 0.6, color, sw) + KB.line(cx, cy, cx + r * 0.45, cy, color, sw);
};

KB._ids = 0;

/* One cap. opts: focused (the selected key), hovered, highlighted (a key of the selected action) */
KB.cap = function (layout, cap, opts, id) {
  const k = cap.k;
  const has = f => k.flags.indexOf(f) >= 0;
  const C = KB.C;
  const modifier = has("Modifier"), reserved = has("Reserved"), unavailable = has("Unavailable"), free = has("Free");
  const locked = has("SchemeKey") || has("CountDigit");
  const blocked = reserved || unavailable;
  const focused = !!opts.focused, hovered = !!opts.hovered, tinted = !!opts.highlighted && !focused;
  const recessed = free && !modifier && !blocked && !focused;
  const hasCategory = !!k.category && !tinted && !focused;
  const category = hasCategory ? KB.CATEGORY[k.category] : null;

  let capColor = modifier ? C.capModifier : blocked ? C.capDim : free ? C.capFree : C.cap;
  if (hasCategory)
    capColor = KB.blend(capColor, category, 0.22);
  if (hovered && !focused)
    capColor = KB.lighten(capColor, 0.35);
  let text = C.text, secondary = C.secondary, edge = C.edge, outline = C.edge;
  if (hasCategory) {
    outline = KB.blend(C.edge, category, 0.35);
    edge = KB.blend(C.edge, category, 0.5);
    secondary = KB.blend(C.secondary, C.text, 0.4);
  } else if (recessed) {
    outline = C.freeOutline;
  }
  if (focused) {
    capColor = C.selectedFill;
    text = C.selectedText;
    secondary = text;
    edge = C.selectedEdge;
    outline = edge;
  }
  const d = KB.capPath(cap);
  const clip = `${id}-clip`;
  const edgeH = Math.min(2.5, 0.6 * layout.gap);
  let s = `<clipPath id="${clip}"><path d="${d}"/></clipPath>`;
  if (edgeH > 0 && !recessed)
    s += `<path d="${d}" transform="translate(0 ${GH.n(edgeH)})" fill="${KB.rgb(edge)}"/>`;
  s += `<path d="${d}" fill="${KB.rgb(capColor)}"/>`;
  if (!focused && !recessed)
    s += `<path d="${d}" fill="url(#kb-bevel)"/>`;
  if (tinted)
    s += `<path d="${d}" fill="${KB.rgb(C.accent, 0x38 / 255)}"/>`;
  if (blocked) {
    const step = Math.max(5, layout.unit * 0.16);
    const h = cap.bottom - cap.top;
    let hatch = "";
    for (let x = cap.left - h; x < cap.right; x += step)
      hatch += KB.line(x, cap.bottom, x + h, cap.top, KB.rgb(text, (focused ? 0x40 : 0x26) / 255), 1);
    s += `<g clip-path="url(#${clip})">${hatch}</g>`;
  }
  if (k.category)
    s += `<g clip-path="url(#${clip})"><rect x="${GH.n(cap.left)}" y="${GH.n(cap.top)}" width="${GH.n(cap.right - cap.left)}" height="${GH.n(cap.bandBottom - cap.top)}" fill="${KB.rgb(KB.CATEGORY[k.category])}"/></g>`;
  s += `<path d="${d}" fill="none" stroke="${tinted ? KB.rgb(C.accent) : KB.rgb(outline)}" stroke-width="${tinted ? 1.5 : 1}"/>`;

  if (cap.corner)
    s += GH.text(cap.corner, cap.cornerLeft, cap.cornerBaseline, GH.FONTS.latoBold, cap.cornerSize, KB.rgb(blocked ? secondary : text));
  else if (cap.cornerArrow)
    s += KB.cornerArrow(cap, KB.rgb(blocked ? secondary : text));

  const markSize = Math.max(6, Math.min(10, layout.unit * 0.2));
  let markRight = cap.right - Math.max(2, layout.unit * 0.05);
  const markTop = cap.bandBottom + 1.5;
  if ((locked || reserved) && (hovered || focused)) {
    s += KB.lock(markRight - markSize, markTop, markSize, KB.rgb(text));
    markRight -= markSize + 2;
  }
  if (has("Changed")) {
    const r = markSize * 0.3;
    s += `<circle cx="${GH.n(markRight - r)}" cy="${GH.n(markTop + markSize / 2)}" r="${GH.n(r)}" fill="${KB.rgb(focused ? text : C.changed)}"/>`;
    markRight -= 2 * r + 2;
  }
  if (has("Pending")) {
    s += KB.clock(markRight - markSize, markTop, markSize, KB.rgb(text));
    markRight -= markSize + 2;
  }
  if (k.badge) {
    const size = Math.max(7, cap.cornerSize * 0.8);
    if (markRight - KB.measureCorner(k.badge, size) > cap.cornerLeft + cap.cornerSize)
      s += GH.text(k.badge, markRight, cap.cornerBaseline, GH.FONTS.latoBold, size, KB.rgb(secondary), "end");
  }

  if (k.moveDir) {
    const arrow = focused ? text : KB.blend(KB.CATEGORY.Movement, C.text, 0.3);
    s += KB.arrows(cap, k.moveDir, k.moveMode, KB.rgb(arrow));
  } else if (cap.label) {
    const cx = (cap.labelLeft + cap.labelRight) / 2;
    const color = KB.rgb(locked ? secondary : text);
    s += GH.text(cap.label, cx, cap.labelBaseline, GH.FONTS.lato, cap.labelSize, color, "middle");
    if (cap.label2)
      s += GH.text(cap.label2, cx, cap.label2Baseline, GH.FONTS.lato, cap.labelSize, color, "middle");
  }
  if (focused) {
    if (cap.iso) {
      s += `<path d="${d}" fill="none" stroke="${KB.rgb(C.selectedFill)}" stroke-width="2"/>`;
    } else {
      const r = KB.CAP_RADIUS + 1;
      s += `<rect x="${GH.n(cap.left - 1)}" y="${GH.n(cap.top - 1)}" width="${GH.n(cap.right - cap.left + 2)}" height="${GH.n(cap.bottom - cap.top + 2)}" rx="${r}" fill="none" stroke="${KB.rgb(C.selectedFill)}" stroke-width="2"/>`;
    }
  }
  return s;
};

/* The bevel gradient every cap shares: lighter at its top, slightly darker at its bottom */
KB.defs = function () {
  return `<defs><linearGradient id="kb-bevel" x1="0" y1="0" x2="0" y2="1">` +
    `<stop offset="0" stop-color="#FFFFFF" stop-opacity="${GH.n(0x50 / 255)}"/>` +
    `<stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0"/>` +
    `<stop offset="1" stop-color="#000000" stop-opacity="${GH.n(0x1E / 255)}"/></linearGradient></defs>`;
};

/* The chassis and its wells (PaintChassis) */
KB.chassis = function (layout, id) {
  const C = KB.C;
  const w = layout.width, h = layout.height;
  const bevel = 0.5 + 1.5;
  let s = `<rect x="0" y="0" width="${GH.n(w)}" height="${GH.n(h)}" rx="${KB.CHASSIS_RADIUS}" fill="${KB.rgb(C.chassis)}"/>`;
  s += `<rect x="${GH.n(bevel)}" y="${GH.n(bevel)}" width="${GH.n(w - 2 * bevel)}" height="${GH.n(h - 2 * bevel)}" rx="${GH.n(KB.CHASSIS_RADIUS - bevel)}" fill="none" stroke="${KB.rgb(KB.lighten(C.chassis, 0.25))}" stroke-width="1"/>`;
  layout.wells.forEach((c, i) => {
    const d = KB.wellPath(c, KB.BLOCK_RADIUS);
    const clip = `${id}-well${i}`;
    s += `<clipPath id="${clip}"><path d="${d}"/></clipPath>`;
    s += `<path d="${d}" fill="${KB.rgb(C.well)}"/>`;
    s += `<g clip-path="url(#${clip})"><path d="${d}" transform="translate(0.5 0.5)" fill="none" stroke="${KB.rgb(C.wellShade)}" stroke-width="1"/>` +
      `<path d="${d}" transform="translate(-0.5 -0.5)" fill="none" stroke="${KB.rgb(C.wellRim)}" stroke-width="1"/></g>`;
  });
  s += `<rect x="0.5" y="0.5" width="${GH.n(w - 1)}" height="${GH.n(h - 1)}" rx="${KB.CHASSIS_RADIUS - 0.5}" fill="none" stroke="${KB.rgb(C.chassisOutline)}" stroke-width="1"/>`;
  return s;
};

/* A figure's keyboard at the device-pixel position x, y and width; opts.focus and opts.hover name keys, opts.keys
   replaces the key list. Returns { svg, height, scale, unit, at(key) } where at gives a cap's rectangle in device
   pixels. */
KB.keyboard = function (fig, x, y, width, opts) {
  opts = opts || {};
  const id = "kb" + (KB._ids++);
  const scale = opts.scale || 2;
  const dipWidth = width / scale;
  const unit = (dipWidth - 2 * KB.L.inset) / fig.width;
  const layout = KB.layout(fig, unit, opts.keys);
  let s = `<g transform="translate(${GH.n(x)} ${GH.n(y)}) scale(${GH.n(scale)})">` + KB.chassis(layout, id);
  layout.caps.forEach((cap, i) => {
    s += KB.cap(layout, cap, { focused: cap.k.key === opts.focus, hovered: cap.k.key === opts.hover }, `${id}-c${i}`);
  });
  s += "</g>";
  const at = key => {
    const cap = layout.caps.find(c => c.k.key === key);
    return cap && { left: x + cap.left * scale, top: y + cap.top * scale, right: x + cap.right * scale, bottom: y + cap.bottom * scale };
  };
  return { svg: s, height: layout.height * scale, scale: scale, unit: unit, layout: layout, at: at };
};

/* The legend's entries in lines that fit a width, in DIPs: swatch, gap, name, entry gap */
KB.legend = function (names, x, y, width, scale, textColor) {
  const sw = 12, swGap = 6, entryGap = 16, size = 12, lineH = 18, lineGap = 4;
  const entries = names.map(n => ({ name: n, w: sw + swGap + KB.measure(n, size) }));
  const lines = [[]];
  let used = 0;
  entries.forEach(e => {
    const need = (lines[lines.length - 1].length ? entryGap : 0) + e.w;
    if (used + need > width / scale && lines[lines.length - 1].length) {
      lines.push([]);
      used = 0;
    }
    used += (lines[lines.length - 1].length ? entryGap : 0) + e.w;
    lines[lines.length - 1].push(e);
  });
  let s = `<g transform="translate(${GH.n(x)} ${GH.n(y)}) scale(${GH.n(scale)})">`;
  lines.forEach((line, li) => {
    let lx = 0;
    const ly = li * (lineH + lineGap);
    line.forEach(e => {
      const c = KB.CATEGORY[e.name];
      s += `<rect x="${GH.n(lx)}" y="${GH.n(ly + (lineH - sw) / 2)}" width="${sw}" height="${sw}" rx="2" fill="${KB.rgb(c)}"/>`;
      s += GH.text(e.name, lx + sw + swGap, ly + lineH / 2 + GH.FONTS.lato.cap * size / 2, GH.FONTS.lato, size, textColor);
      lx += e.w + entryGap;
    });
  });
  s += "</g>";
  const widest = Math.max.apply(null, lines.map(line => line.reduce((a, e) => a + e.w, 0) + entryGap * Math.max(0, line.length - 1)));
  return { svg: s, height: (lines.length * lineH + (lines.length - 1) * lineGap) * scale, width: widest * scale };
};
