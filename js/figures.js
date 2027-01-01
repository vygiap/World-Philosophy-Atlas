// Hình minh hoạ theo lối gốm Hy Lạp: thân hình một màu, chi tiết khắc nét.
// Màu lấy từ biến CSS nên cùng một hình chạy được cả lối "đen trên đất nung"
// (black-figure) lẫn "đỏ trên men đen" (red-figure).
const F = "var(--fig)", L = "var(--cut)", R = "var(--wine)", W = "var(--slip)";

const line = (d, w = 1.6, c = L) =>
  `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const shape = (d, c = F) => `<path d="${d}" fill="${c}"/>`;

// Tay: nét đậm có viền khắc để tách khỏi thân.
const arm = (d, hx, hy, r = 0) =>
  line(d, 17, L) + line(d, 13, F) +
  `<g transform="translate(${hx} ${hy}) rotate(${r})"><path d="M-7 -5C0 -8 9 -5 15 -2C16 0 14 1 11 1L14 4C12 6 2 8 -6 6Z" fill="${F}"/></g>`;

const pointing = (d, hx, hy, r) =>
  line(d, 17, L) + line(d, 13, F) +
  `<g transform="translate(${hx} ${hy}) rotate(${r})"><path d="M-7 -6C-2 -8 4 -6 6 -4L24 -3C26 -2 26 0 24 1L8 2C8 6 0 8 -7 6Z" fill="${F}"/></g>`;

function head({ bald, smile, white, tilt = 0, curls } = {}) {
  const hair = white ? W : F;
  const skull = bald
    ? "M66 76C58 64 53 50 55 36C57 17 72 9 86 11C99 13 105 24 103 33L111 40C114 43 111 47 106 47L108 51L105 53L107 57C113 64 112 78 104 88C95 86 89 78 87 70L88 82L64 82Z"
    : "M66 76C58 64 54 50 56 36C58 20 70 12 84 13C97 14 103 22 103 31L113 45C113 47 109 48 106 48L108 52L105 54L107 58C113 66 114 80 109 93C99 89 90 80 87 70L88 82L64 82Z";
  let s = bald ? "" : shape("M58 28C48 40 47 62 52 78C58 82 66 80 70 76L68 30Z");
  s += shape(skull);
  // râu
  s += `<path d="M80 50C84 60 92 62 107 58C113 66 ${bald ? "112 78 104 88" : "114 80 109 93"}C97 89 87 79 80 50Z" fill="${hair}"/>`;
  const on = white ? F : L;
  s += line("M80 50C84 60 94 62 106 58", 1.6, L);
  s += line("M88 64C91 72 96 79 103 84M94 64C97 70 101 75 106 78M100 63C102 67 105 69 109 71", 1.2, on);
  // mắt, tai, miệng
  s += line("M86 35Q93 29 100 34Q93 39 86 35Z", 1.5) + `<circle cx="93.5" cy="34.4" r="2" fill="${L}"/>` + line("M85 28Q93 23 101 28", 1.5);
  s += line("M72 38C78 36 79 46 73 48", 1.6);
  s += smile ? line("M95 53Q101 56 106 50", 2) : line("M98 53L106 53", 1.4);
  if (!bald) {
    s += line("M56 33Q78 20 103 26", 5, R) + line("M56 30Q78 17 102 23M57 37Q79 24 104 30", 1.2);
    s += curls
      ? line("M60 46q4 -4 8 0M57 54q4 -4 8 0M56 62q4 -4 8 0M56 70q4 -4 8 0M64 24q4 -5 8 0M74 19q4 -5 8 0M85 18q4 -4 8 0", 1.3)
      : line("M58 44C55 56 55 66 58 76M63 46C60 58 60 68 63 76M68 52C66 60 66 68 68 75M66 26C72 20 82 17 94 19", 1.2);
  } else s += line("M57 46C60 52 60 58 58 62M62 48C65 54 65 60 62 66", 1.3);
  return `<g transform="rotate(${tilt} 76 74)">${s}</g>`;
}

const foot = (x) => shape(`M${x} 280L${x - 2} 291C${x - 3} 297 ${x + 4} 300 ${x + 12} 300L${x + 33} 300C${x + 34} 296 ${x + 24} 293 ${x + 16} 289L${x + 15} 280Z`) + line(`M${x - 1} 292H${x + 16}M${x + 8} 284L${x + 20} 292`, 1.1);
const dots = (pts, c = L, r = 1.7) => pts.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`).join("");

const standing = () =>
  foot(48) + foot(84) +
  shape("M64 74C46 78 37 94 35 118C32 164 34 226 29 284C58 289 90 289 119 284C120 232 124 172 120 126C118 98 106 80 90 76Z") +
  // áo trong: nếp dọc
  line("M42 250L40 283M52 249L51 285M63 246L63 286M74 242L75 286M85 236L87 286M96 228L99 285M107 219L110 284", 1.3) +
  // áo choàng
  `<path d="M90 77C74 118 70 172 121 204L120 216C92 240 62 248 32 247L33 236C62 236 88 228 106 212C60 186 58 120 76 76Z" fill="${R}"/>` +
  line("M90 77C74 118 70 172 121 204M76 76C58 120 60 186 106 212C88 228 62 236 33 236M120 216C92 240 62 248 32 247", 1.5) +
  line("M60 84C48 120 46 170 50 226M50 92C41 130 40 180 41 228M66 100C56 140 58 180 66 220M67 168C70 186 78 200 88 210", 1.3) +
  dots([[75, 112], [72, 128], [72, 144], [75, 160], [82, 175], [92, 188], [104, 199]]);

const seated = (chair) =>
  foot(112) +
  (chair
    ? shape("M30 202H116V211H30ZM38 210C40 244 34 274 20 300H30C44 276 49 246 49 210ZM104 210C106 246 112 276 122 300H112C100 276 95 246 94 210ZM30 204C20 176 18 148 8 122L17 118C28 146 32 176 41 204Z") + line("M32 206.5H114", 1.3)
    : shape("M28 202H118V212H28ZM36 210H46L40 300H30ZM100 210H110L116 300H106ZM36 250H110V256H36Z") + line("M30 207H116", 1.3)) +
  shape("M64 74C46 78 38 94 37 120C36 152 34 178 34 200C60 208 92 208 106 207C108 234 107 260 106 284C122 288 138 288 150 284C154 252 157 218 152 192C148 176 128 170 110 170C114 140 114 108 106 90C102 80 96 77 90 76Z") +
  `<path d="M90 77C76 104 74 140 84 166C100 184 130 186 153 198L154 210C126 200 92 198 74 174C62 146 62 106 76 76Z" fill="${R}"/>` +
  line("M90 77C76 104 74 140 84 166C100 184 130 186 153 198M76 76C62 106 62 146 74 174C92 198 126 200 154 210", 1.5) +
  line("M60 84C48 112 46 150 48 198M50 94C42 122 42 160 41 196M66 110C58 140 60 170 72 198M116 212C118 236 117 262 116 284M127 214C130 238 129 262 128 285M138 216C142 238 142 262 140 285", 1.3) +
  dots([[75, 108], [72, 124], [73, 140], [77, 156], [86, 172], [100, 181], [117, 187], [134, 192]]);

const staff = (x1, y1, x2, y2) => line(`M${x1} ${y1}L${x2} ${y2}`, 7, L) + line(`M${x1} ${y1}L${x2} ${y2}`, 4, F);

const flame = (x, y, k = 1) => `<g transform="translate(${x} ${y}) scale(${k})">` +
  shape("M0 0C-22 -6 -26 -28 -14 -44C-12 -34 -8 -32 -6 -32C-12 -52 2 -62 2 -80C18 -66 16 -50 14 -42C20 -44 22 -50 22 -54C32 -34 26 -8 6 0Z") +
  shape("M2 -3C-10 -8 -10 -22 -2 -32C0 -24 4 -24 4 -24C4 -32 6 -36 8 -42C16 -30 16 -10 6 -3Z", R) +
  line("M2 -3C-10 -8 -10 -22 -2 -32C0 -24 4 -24 4 -24C4 -32 6 -36 8 -42C16 -30 16 -10 6 -3Z", 1.3) + `</g>`;

// Sóng cuộn kiểu "running dog"
const waves = (x, y, n, k = 1) => Array.from({ length: n }, (_, i) =>
  `<g transform="translate(${x + i * 28 * k} ${y}) scale(${k})">${shape("M0 24C0 6 10 0 18 2C26 4 27 14 20 15C16 16 14 12 17 10C10 10 12 22 28 24Z")}</g>`).join("") +
  shape(`M${x} ${y + 23 * k}H${x + n * 28 * k}V${y + 31 * k}H${x}Z`);

const star = (x, y, r) => {
  const p = Array.from({ length: 16 }, (_, i) => {
    const a = (i * Math.PI) / 8, q = i % 2 ? r * 0.36 : r;
    return `${(x + q * Math.sin(a)).toFixed(1)} ${(y - q * Math.cos(a)).toFixed(1)}`;
  });
  return shape(`M${p.join("L")}Z`) + `<circle cx="${x}" cy="${y}" r="${r * 0.2}" fill="${L}"/>`;
};

const atoms = (x, y, k = 1) => `<g transform="translate(${x} ${y}) scale(${k})">` +
  `<circle cx="0" cy="0" r="8" fill="${F}"/><circle cx="26" cy="-20" r="5" fill="${F}"/><circle cx="-16" cy="-26" r="4" fill="${R}"/><circle cx="30" cy="12" r="6" fill="${R}"/>` +
  shape("M4 -44L16 -40L7 -31Z") + shape("M-30 -6L-20 -10L-16 0L-26 4Z") +
  line("M12 24c8 -4 14 4 8 9s-14 0 -12 -6", 3.4, F) + line("M34 -44c-6 -6 4 -14 9 -7", 3.4, F) + line("M-8 -50l-9 -6", 3.4, F) + `</g>`;

const sphere = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${F}"/>` +
  `<ellipse cx="${x}" cy="${y}" rx="${r * 0.42}" ry="${r}" fill="none" stroke="${L}" stroke-width="1.5"/>` +
  `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r * 0.34}" fill="none" stroke="${L}" stroke-width="1.5"/>` +
  `<circle cx="${x}" cy="${y}" r="${r * 0.86}" fill="none" stroke="${R}" stroke-width="2.4"/>`;

const lyre = `<g transform="translate(150 132) rotate(8)">` +
  line("M-15 16C-30 -10 -22 -36 -12 -56M15 16C30 -10 22 -36 12 -56", 6, F) + line("M-24 -52H24", 5, F) +
  line("M-6 20V-50M-2 20V-50M2 20V-50M6 20V-50", 1.3, W) +
  `<ellipse cx="0" cy="20" rx="23" ry="17" fill="${F}"/><ellipse cx="0" cy="20" rx="16" ry="11" fill="none" stroke="${L}" stroke-width="1.5"/>` +
  line("M-15 20H15M0 9V31", 1.3) + `</g>`;

const kylix = (x, y) => `<g transform="translate(${x} ${y})">` +
  shape("M-25 -14H25C23 0 11 6 4 7V16L13 21H-13L-4 16V7C-11 6 -23 0 -25 -14Z") +
  line("M-24 -11C-34 -14 -35 -3 -18 -2M24 -11C34 -14 35 -3 18 -2", 3.4, F) + line("M-21 -8H21", 2.4, R) + `</g>`;

const heron = `<g transform="translate(168 300)">` +
  line("M-3 -34L-6 -16L-3 0M5 -34L3 -16L7 0M-3 0H6M7 0H16", 2.6, F) +
  shape("M-34 -34C-22 -56 2 -64 16 -50C18 -42 8 -32 -6 -32C-16 -32 -24 -32 -34 -34Z") +
  line("M10 -50C24 -62 2 -76 14 -90", 6.5, F) + shape("M10 -96C16 -99 21 -95 22 -91L40 -85L20 -84C14 -84 8 -88 10 -96Z") +
  line("M-26 -37C-14 -48 0 -52 10 -47M-16 -36C-8 -42 0 -44 7 -42", 1.3) + `<circle cx="16" cy="-91" r="1.5" fill="${L}"/>` + line("M10 -95L-3 -100", 2, F) + `</g>`;

const scroll = (x, y, r) => `<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-6" y="-26" width="12" height="52" rx="3" fill="${W}" stroke="${L}" stroke-width="1.5"/><path d="M-3 -18V18M1 -18V18" stroke="${L}" stroke-width="1"/><path d="M-8 -26H8M-8 26H8" stroke="${F}" stroke-width="4" stroke-linecap="round"/></g>`;

const people = {
  thales: () => waves(2, 270, 7) + standing() + head({ tilt: -14, white: true }) + pointing("M78 104C96 116 118 108 138 74", 141, 68, -58) + star(176, 2, 22),
  pythagoras: () => seated() + head({ curls: true }) + lyre + arm("M72 104C80 138 104 146 130 134", 134, 132, -12),
  heraclitus: () => shape("M150 226H196V234H150ZM154 234H192L186 290H160ZM148 290H198V300H148Z") + line("M160 246H186M161 282H185", 1.5) + flame(172, 227, .95) + standing() + head({ tilt: 10 }) + staff(128, 92, 134, 300) + arm("M76 104C84 138 106 142 124 130", 128, 128, -20),
  parmenides: () => standing() + head({ curls: true, white: true }) + sphere(163, 96, 29) + arm("M76 104C82 142 112 148 142 128", 147, 125, -18),
  socrates: () => seated(true) + head({ bald: true }) + kylix(164, 104) + arm("M72 104C80 142 112 146 146 126", 152, 123, -10),
  democritus: () => standing() + head({ smile: true, curls: true, tilt: -6 }) + atoms(160, 44) + arm("M76 104C88 128 116 122 136 92", 140, 86, -52),
  plato: () => standing() + head() + arm("M60 104C50 134 46 150 48 168", 47, 172, 80) + scroll(44, 180, 14) + pointing("M78 104C98 118 122 106 136 66", 139, 58, -84),
  aristotle: () => heron + standing() + head({ curls: true }) + arm("M60 104C50 134 46 150 48 168", 47, 172, 80) + scroll(44, 180, 14) + arm("M78 104C94 126 122 126 146 116", 152, 115, 6),
};

export const figure = (id) => `<svg class="fig" viewBox="0 -26 206 328" aria-hidden="true">${people[id]()}</svg>`;
export const portrait = (id) => `<svg class="fig" viewBox="34 -4 92 100" aria-hidden="true">${people[id]()}</svg>`;

export const emblem = (kind) => {
  const art = {
    water: () => waves(-84, 22, 6) + waves(-98, -8, 7) + star(0, -42, 20),
    number: () => [0, 1, 2, 3].map((r) => Array.from({ length: r + 1 }, (_, i) => `<circle cx="${(i - r / 2) * 34}" cy="${-46 + r * 31}" r="11" fill="${r % 2 ? R : F}"/>`).join("")).join(""),
    fire: () => flame(0, 62, 1.45),
    one: () => sphere(0, 0, 60),
    atom: () => atoms(-8, 20, 1.5),
  };
  return `<svg class="fig" viewBox="-100 -100 200 200" aria-hidden="true"><defs><clipPath id="tondo"><circle r="84"/></clipPath></defs><circle r="97" fill="none" stroke="${F}" stroke-width="3"/><circle r="88" fill="none" stroke="${F}" stroke-width="8" stroke-dasharray="7 4.5"/><g clip-path="url(#tondo)">${art[kind]()}</g></svg>`;
};
