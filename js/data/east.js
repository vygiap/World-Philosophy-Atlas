// Các thời kỳ phương Đông mang phần đi kèm (`extra`) ngay trong tệp của mình. Mở thêm một thời kỳ: thêm vào danh sách này,
// vào `ready` trong js/app.js và vào js/data/eras.js. core.js, reading.js, glossary.js, kin.js tự lấy phần còn lại từ đây.
import { era as earlyIndia, extra as earlyIndiaX } from "./early-india.js";
import { era as classicalIndia, extra as classicalIndiaX } from "./classical-india.js";
import { era as hanTang, extra as hanTangX } from "./han-tang.js";
import { era as vedanta, extra as vedantaX } from "./vedanta.js";
import { era as songQing, extra as songQingX } from "./song-qing.js";
import { era as modernEast, extra as modernEastX } from "./modern-east.js";

export const east = [[earlyIndia, earlyIndiaX], [classicalIndia, classicalIndiaX], [hanTang, hanTangX], [vedanta, vedantaX], [songQing, songQingX], [modernEast, modernEastX]];
const gather = (key) => Object.assign({}, ...east.map(([, x]) => x[key]));
export const eastCore = gather("core"), eastReading = gather("reading"), eastWork = gather("work"), eastTone = gather("tone");
export const eastEraCore = Object.fromEntries(east.map(([e, x]) => [e.id, { ask: x.ask, left: x.left }]));
export const eastTerms = east.flatMap(([, x]) => x.terms);
