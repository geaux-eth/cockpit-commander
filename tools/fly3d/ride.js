// the open cockpit he sits in on the photo desk: a stubby 1940s two-hander in his own squadron colours, drawn in two halves so the pilot's own picture goes between them
import { T, group, add, loft, wing, oval, cyl, cylz, box, ring, rod, tube, plate, decal, N, prop, pic } from './kit.js';
const D = Math.PI / 180, S = [1, -1];
const COL = { cock: ['#8b8a52', '#aaa777', '#f3bd22', '#75743f'], bear: ['#525e8d', '#b9bcbe', '#f3bd22', '#3f4872'], rac: ['#8d8b86', '#b9b6ae', '#efdfb8', '#6d6b66'] };
const RIM = Array.from({ length: 48 }, (_, i) => { const a = i / 48 * 2 * Math.PI; return [Math.sin(a) * .62, 0, Math.cos(a) * .98 - .5] });
const LEATHER = '#9a5a34';
export function rideBack(kind, ph) { const [G, L, Y, P] = COL[kind];
  // far side of the padded rim, headrest and the far wing
  tube(RIM.filter(p => p[0] > -.1).sort((a, b) => a[2] - b[2]).map(([x, , z]) => [x, .68, z]), .1, LEATHER, { n: 40 });
  add(new T.SphereGeometry(1, 28, 20), LEATHER, { at: [0, .86, -1.7], scale: [.4, .34, .22] });
  // his scarf, streaming back in the wind
  const n = 40, G2 = new T.PlaneGeometry(1, 1, n, 6), Q = G2.attributes.position; for (let i = 0; i < Q.count; i++) { const u = Q.getX(i) + .5, v = Q.getY(i), w = .52 + .16 * u; Q.setXYZ(i, -.1 + .42 * u * Math.sin(u * 7.5 - ph * 6.283), 1.78 + v * w * (.75 + .25 * Math.cos(u * 6 - ph * 6.283)) + .3 * u * Math.sin(u * 5.2 - ph * 6.283 + .7) + .12 * u, -.75 - u * 3.1) } G2.computeVertexNormals(); add(G2, kind === 'rac' ? '#c8432f' : '#efdfb8'); }
export function rideFront(kind, spin) { const [G, L, Y, P] = COL[kind];
  const b = loft([[-6.0, .08, .18, .42], [-5.1, .2, .32, .3], [-3.2, .5, .54, .12], [-1.6, .74, .7, .01], [0, .82, .76, 0], [1.5, .86, .8, 0], [2.1, .87, .83, 0], [2.7, .86, .83, 0], [2.95, .74, .71, 0]], (z, a) => z > 2.1 ? [Y, 'n'] : a > 122 ? [L, 'l' + (z > .9)] : z < -1.95 && z > -2.45 ? ['#efdfb8', 'bd'] : [G, 'g' + (z > 1.2 ? 3 : z > -1.7 ? 2 : z > -4 ? 1 : 0)], { p: 2.15, n: 56 });
  cylz(.66, .66, .06, '#3a342e', { at: [0, 0, 2.94] }); for (let i = 0; i < 9; i++) { const a = i * 40 * D; cylz(.13, .13, .16, '#8d8375', { at: [Math.sin(a) * .45, Math.cos(a) * .45, 3.0] }) }
  wing({ x0: .6, x1: 4.0, y: -.44, rise: .42, th: .1, edge: oval(.75, 1.5, 3), zone: (t, u, lo) => lo ? [L, 'u'] : u > .78 && t > .1 ? [L, 'f'] : [G, 'w' + Math.floor(t * 2.99)] });
  wing({ x0: .05, x1: 1.6, y: .42, th: .09, edge: oval(-5.2, 1.0, 2.6), zone: (t, u) => u > .68 ? [L, 'e'] : [G, 't'] });
  wing({ x0: 0, x1: 1.7, up: true, both: false, th: .08, at: [0, .48, 0], edge: t => { const k = Math.sqrt(Math.max(.002, 1 - t ** 3)); return [-4.95 + .5 * k - .2 * t, -5.15 - .75 * k] }, zone: (t, u) => kind === 'bear' && t > .25 && t < .85 ? [Math.floor((t - .25) / .15) % 2 ? G : '#e8655c', 'z' + Math.floor((t - .25) / .15)] : u > .62 ? [L, 'r'] : [G, 'f'] });
  // near side of the padded rim, windscreen, exhaust, the squadron's N
  tube(RIM.filter(p => p[0] < .1).sort((a, b) => a[2] - b[2]).map(([x, , z]) => [x, .67 + .13 * Math.min(0, x), z]), .11, LEATHER, { n: 40 });
  const ws = [[-.5, 0], [-.4, .32], [0, .44], [.4, .32], [.5, 0]]; tube(ws.map(([x, y]) => [x, .68 + y, 1.05 - y * .5]), .045, '#efdfb8', { n: 30 }); rod([0, .76, 1.05], [0, 1.1, .84], .03, '#efdfb8');
  for (let i = 0; i < 4; i++) cylz(.1, .1, .3, '#9c7f6e', { at: [-.83, .2, 1.8 - i * .32], rot: [0, -16, 0] });
  decal(b, [-3, .1, -3.3], [1, 0, 0], .4, .4, { map: N(), up: [0, 1, 0], sh: 0 });
  const g = prop([0, 0, 3.12], 1.6, 3, '#55504c', '#f3bd22', '#4a4541', .3); g.rotation.z = spin * D; return g }
