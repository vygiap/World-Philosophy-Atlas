// Hình nhân vật: dáng người đứng trên gốm Hy Lạp là SVG, còn lại là ảnh chân dung.
import * as pottery from "./figures.js";

const potters = new Set(pottery.ids);
const bust = (id) => `<img class="fig bust" src="img/bust-${id}.webp" width="640" height="640" alt="" loading="lazy">`;

export const figure = (id) => potters.has(id) ? pottery.figure(id) : bust(id);
export const portrait = (id) => bust(id);

// Hình tròn nhỏ trên sơ đồ ảnh hưởng, tâm (x, y), bán kính r
export const mark = (id, x, y, r) => `<clipPath id="c-${id}"><circle cx="${x}" cy="${y}" r="${r - 1}"/></clipPath><image href="img/bust-${id}.webp" x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" clip-path="url(#c-${id})"/>`;
