/* Original, simplified drawings of a monitor, a laptop, a tablet, a phone and a game controller, for
   pictures that show the game on several devices. The drawings are generic: no logos and no product's trade dress.
   Positions and sizes are in device pixels. Load after gh.js and deck.js, whose colors they share. */

"use strict";

const DEV = {};

/* The gradients and the blur that every drawing refers to; emit once per figure */
DEV.defs = function () {
  const C = DECK.COLORS;
  return `<defs><linearGradient id="dev-body" x1="0" y1="0" x2="0" y2="1">` +
    `<stop offset="0" stop-color="${C.bodyTop}"/><stop offset="1" stop-color="${C.bodyBottom}"/></linearGradient>` +
    `<linearGradient id="dev-neck" x1="0" y1="0" x2="0" y2="1">` +
    `<stop offset="0" stop-color="#1b1b1d"/><stop offset="0.35" stop-color="${C.bodyBottom}"/><stop offset="1" stop-color="${C.bodyTop}"/></linearGradient>` +
    `<linearGradient id="dev-sheen" x1="0" y1="0" x2="1" y2="1">` +
    `<stop offset="0" stop-color="#fff" stop-opacity="0.07"/><stop offset="0.45" stop-color="#fff" stop-opacity="0.015"/>` +
    `<stop offset="0.46" stop-color="#fff" stop-opacity="0"/></linearGradient>` +
    `<radialGradient id="dev-cap" cx="0.42" cy="0.38" r="0.7">` +
    `<stop offset="0" stop-color="#47474c"/><stop offset="1" stop-color="#2a2a2d"/></radialGradient>` +
    `<radialGradient id="dev-dish" cx="0.5" cy="0.6" r="0.6">` +
    `<stop offset="0" stop-color="#36363a"/><stop offset="1" stop-color="#242427"/></radialGradient>` +
    `<filter id="dev-soft" x="-20%" y="-300%" width="140%" height="700%"><feGaussianBlur stdDeviation="7"/></filter></defs>`;
};

/* A screenshot filling a screen, with the sheen of the Steam Deck's screen; id names the clip path */
DEV.screen = function (id, href, x, y, w, h, rx) {
  const box = `x="${GH.n(x)}" y="${GH.n(y)}" width="${GH.n(w)}" height="${GH.n(h)}"`;
  return `<clipPath id="${id}"><rect ${box} rx="${rx}"/></clipPath>` +
    `<image href="${href}" ${box} preserveAspectRatio="xMidYMid slice" clip-path="url(#${id})"/>` +
    `<rect ${box} rx="${rx}" fill="url(#dev-sheen)"/>`;
};

/* The shadow of a device that stands at height y */
DEV.ground = function (cx, y, rx) {
  return `<ellipse cx="${GH.n(cx)}" cy="${GH.n(y)}" rx="${GH.n(rx)}" ry="9" fill="#000" opacity="0.55" filter="url(#dev-soft)"/>`;
};

DEV.outline = function (width) {
  return `stroke="${DECK.COLORS.outline}" stroke-width="${width || 2}"`;
};

/* A bezel of thickness b around a screen, with a chin below it */
DEV.bezel = function (x, y, w, h, b, chin, rx, rim) {
  return `<rect x="${GH.n(x - b)}" y="${GH.n(y - b)}" width="${GH.n(w + 2 * b)}" height="${GH.n(h + 2 * b + chin)}" rx="${rx}"` +
    ` fill="${DECK.COLORS.bezel}" ${rim ? `stroke="${DECK.COLORS.bodyTop}" stroke-width="3"` : DEV.outline()}/>`;
};

/* { id, href, x, y, w, h: the screen, ground: the height the foot stands on } */
DEV.monitor = function (o) {
  const cx = o.x + o.w / 2, b = 12, chin = 10;
  const top = o.y + o.h + b + chin, foot = o.ground - 14;
  return DEV.ground(cx, o.ground, 100) +
    `<path d="M${cx - 30} ${top - 4}H${cx + 30}L${cx + 36} ${foot + 2}H${cx - 36}Z" fill="url(#dev-neck)" ${DEV.outline()}/>` +
    `<path d="M${cx - 76} ${foot}H${cx + 76}Q${cx + 88} ${foot} ${cx + 90} ${o.ground}H${cx - 90}Q${cx - 88} ${foot} ${cx - 76} ${foot}Z" fill="url(#dev-body)" ${DEV.outline()}/>` +
    `<path d="M${cx - 74} ${foot + 2}H${cx + 74}" stroke="rgba(255,255,255,0.10)" stroke-width="2" stroke-linecap="round"/>` +
    DEV.bezel(o.x, o.y, o.w, o.h, b, chin, 10) +
    DEV.screen(o.id, o.href, o.x, o.y, o.w, o.h, 2);
};

/* { id, href, x, y, w, h: the screen, lip: how far the base reaches past the lid on each side };
   the base stands 34 below the screen */
DEV.laptop = function (o) {
  const b = 12, cx = o.x + o.w / 2, top = o.y + o.h + b;
  const l = o.x - b - o.lip, r = o.x + o.w + b + o.lip;
  return DEV.ground(cx, top + 23, (r - l) / 2 - 4) +
    DEV.bezel(o.x, o.y, o.w, o.h, b, 0, 12) +
    DEV.screen(o.id, o.href, o.x, o.y, o.w, o.h, 2) +
    `<path d="M${l} ${top}H${r}L${r - 8} ${top + 17}Q${r - 10} ${top + 22} ${r - 17} ${top + 22}H${l + 17}Q${l + 10} ${top + 22} ${l + 8} ${top + 17}Z" fill="url(#dev-body)" ${DEV.outline()}/>` +
    `<path d="M${l + 2} ${top + 1.5}H${r - 2}" stroke="rgba(255,255,255,0.10)" stroke-width="2" stroke-linecap="round"/>` +
    `<path d="M${cx - 50} ${top}H${cx + 50}Q${cx + 48} ${top + 8} ${cx + 40} ${top + 8}H${cx - 40}Q${cx - 48} ${top + 8} ${cx - 50} ${top}Z" fill="${DECK.COLORS.gripBottom}"/>`;
};

/* { id, href, x, y, w, h: the screen } */
DEV.tablet = function (o) {
  const b = 16;
  return DEV.ground(o.x + o.w / 2, o.y + o.h + b + 1, o.w / 2 + 6) +
    DEV.bezel(o.x, o.y, o.w, o.h, b, 0, 22, true) +
    DEV.screen(o.id, o.href, o.x, o.y, o.w, o.h, 4);
};

/* { id, href, x, y, w, h: the screen } */
DEV.phone = function (o) {
  const b = 7;
  return DEV.ground(o.x + o.w / 2, o.y + o.h + b + 1, o.w / 2) +
    DEV.bezel(o.x, o.y, o.w, o.h, b, 0, 18, true) +
    DEV.screen(o.id, o.href, o.x, o.y, o.w, o.h, 12);
};

/* A generic controller in the Xbox layout, drawn in a local box 300 wide and 200 high: { x, y, width } */
DEV.gamepad = function (o) {
  const C = DECK.COLORS, k = o.width / 300;
  const body = "M70 20C100 12 200 12 230 20C262 28 284 70 294 130C300 170 290 196 268 198C246 200 228 170 208 150" +
    "L92 150C72 170 54 200 32 198C10 196 0 170 6 130C16 70 38 28 70 20Z";
  const stick = (cx, cy) => `<circle cx="${cx}" cy="${cy}" r="21" fill="${C.well}" stroke="rgba(255,255,255,0.07)" stroke-width="1.5"/>` +
    `<circle cx="${cx}" cy="${cy + 1}" r="15" fill="#000" opacity="0.45"/>` +
    `<circle cx="${cx}" cy="${cy}" r="15" fill="url(#dev-cap)" stroke="rgba(255,255,255,0.12)" stroke-width="1"/>` +
    `<circle cx="${cx}" cy="${cy}" r="9.5" fill="url(#dev-dish)" stroke="rgba(0,0,0,0.45)" stroke-width="1"/>`;
  const button = (cx, cy, r) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.control}" stroke="${C.controlEdge}" stroke-width="1"/>`;
  const letter = (cx, cy, t) => `<circle cx="${cx}" cy="${cy + 1}" r="9" fill="#000" opacity="0.4"/>` + button(cx, cy, 9) +
    GH.text(t, cx, cy + 3.8, GH.FONTS.latoBold, 10.5, C.legend, "middle");
  const bumper = x => `<rect x="${x}" y="8" width="62" height="20" rx="8" fill="#323236" ${DEV.outline(1.5)}/>`;
  const dx = 114, dy = 110, a = 17, h = 6;
  const plus = `M${dx - h} ${dy - a}h${2 * h}v${a - h}h${a - h}v${2 * h}h${-(a - h)}v${a - h}h${-2 * h}v${-(a - h)}h${-(a - h)}v${-2 * h}h${a - h}Z`;
  return DEV.ground(o.x + o.width / 2, o.y + 201 * k, 110 * k) +
    `<g transform="translate(${GH.n(o.x)} ${GH.n(o.y)}) scale(${GH.n(k)})">` +
    bumper(52) + bumper(186) +
    `<path d="${body}" fill="url(#dev-body)" ${DEV.outline(2.2)}/>` +
    `<path d="M74 21.5C104 14.5 196 14.5 226 21.5" fill="none" stroke="rgba(255,255,255,0.10)" stroke-width="2" stroke-linecap="round"/>` +
    stick(82, 64) + stick(186, 110) +
    `<path d="${plus}" fill="${C.control}" stroke="${C.controlEdge}" stroke-width="1" stroke-linejoin="round"/>` +
    letter(222, 45, "Y") + letter(203, 64, "X") + letter(241, 64, "B") + letter(222, 83, "A") +
    button(150, 42, 9) + button(131, 66, 4.5) + button(169, 66, 4.5) + `</g>`;
};
