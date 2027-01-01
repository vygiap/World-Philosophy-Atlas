// Hình nhân vật, mỗi thời kỳ một lối vẽ: gốm Hy Lạp là SVG, tranh khảm La Mã là ảnh.
import * as pottery from "./figures.js";

const potters = new Set(pottery.ids);
const bust = (id) => `<img class="fig bust" src="img/bust-${id}.webp" width="640" height="640" alt="" loading="lazy">`;

export const figure = (id) => potters.has(id) ? pottery.figure(id) : bust(id);
export const portrait = (id) => potters.has(id) ? pottery.portrait(id) : bust(id);

// Hình tròn nhỏ trên sơ đồ ảnh hưởng, tâm (x, y), bán kính r
export const mark = (id, art, x, y, r) => art === "greek"
  ? `<svg x="${x - r * .72}" y="${y - r * .76}" width="${r * 1.44}" height="${r * 1.5}" viewBox="46 6 70 92" aria-hidden="true">${pottery.portrait(id).replace(/<\/?svg[^>]*>/g, "")}</svg>`
  : `<clipPath id="c-${id}"><circle cx="${x}" cy="${y}" r="${r - 1}"/></clipPath><image href="img/bust-${id}.webp" x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" clip-path="url(#c-${id})"/>`;
