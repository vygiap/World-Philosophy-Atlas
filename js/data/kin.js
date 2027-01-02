// Dữ liệu cho hình “Điều đã thay đổi”: ai đi trước, ai theo sau.

// Năm đặt cạnh mỗi người: năm ra tác phẩm chính, hoặc khoảng thời gian họ đang dạy học
import { eastWork, eastTone } from "./east.js";
export const work = {
  pythagoras: [-530, "Khoảng 530 TCN"], heraclitus: [-500, "Khoảng 500 TCN"], parmenides: [-475, "Khoảng 475 TCN"],
  protagoras: [-440, "Khoảng 440 TCN"], socrates: [-430, "Khoảng 430 TCN"], democritus: [-420, "Khoảng 420 TCN"],
  plato: [-375, "Khoảng 375 TCN"], aristotle: [-335, "Khoảng 335 TCN"], epicurus: [-306, "Khoảng 306 TCN"], zeno: [-300, "Khoảng 300 TCN"],
  epictetus: [100, "Khoảng năm 100"], marcus: [175, "Khoảng năm 175"], sextus: [200, "Khoảng năm 200"], plotinus: [260, "Khoảng năm 260"],
  augustine: [400, "Khoảng năm 400"], avicenna: [1025, "Thập niên 1020"], anselm: [1078, "Khoảng 1078"], ibnrushd: [1180, "Khoảng 1180"],
  maimonides: [1190, "Khoảng 1190"], aquinas: [1270, "Khoảng 1270"], ockham: [1323, "Khoảng 1323"],
  pico: [1486], erasmus: [1511], machiavelli: [1513], montaigne: [1580], hobbes: [1651], descartes: [1641], spinoza: [1677], locke: [1689], leibniz: [1686],
  berkeley: [1710], voltaire: [1734], hume: [1739], rousseau: [1755], kant: [1781], wollstonecraft: [1792],
  hegel: [1807], schopenhauer: [1818], kierkegaard: [1843], mill: [1859], marx: [1867], nietzsche: [1887],
  james: [1907], husserl: [1900], russell: [1905], wittgenstein: [1921], heidegger: [1927], popper: [1934],
  sartre: [1943], beauvoir: [1949], arendt: [1958], rawls: [1971], foucault: [1975], nussbaum: [1986],
  confucius: [-495, "Khoảng 500 TCN"], laozi: [-300, "Trước 300 TCN"], mozi: [-430, "Khoảng 430 TCN"], mencius: [-320, "Khoảng 320 TCN"], huishi: [-330, "Khoảng 330 TCN"], zhuangzi: [-319, "Khoảng 320 TCN"], xunzi: [-260, "Khoảng 260 TCN"], hanfei: [-240, "Khoảng 240 TCN"],
  ...eastWork,
};
// Khi lời đáp không nằm ở tác phẩm chính thì ghi năm của chính lời đáp ấy
export const reply = {
  "descartes>hobbes": [1641], "spinoza>leibniz": [1676], "spinoza>hegel": [1825, "Thập niên 1820"], "locke>leibniz": [1704], "augustine>erasmus": [1528, "1528 – 1529"],
  "voltaire>rousseau": [1756], "hume>mill": [1843], "hume>russell": [1912], "hume>james": [1890], "kant>arendt": [1970],
  "hegel>schopenhauer": [1841], "hegel>popper": [1945], "mill>nietzsche": [1889], "james>russell": [1908, "Khoảng 1908"],
  "james>wittgenstein": [1912, "Từ 1912"], "wittgenstein>popper": [1946], "rawls>nussbaum": [2006], "aristotle>nussbaum": [1986, "Từ 1986"], "tagore>hushi": [1924],
};
// Loại quan hệ của từng dòng trong `ripples`, theo thứ tự: f tiếp nối, o phản bác hoặc đổi hướng, n gần nhau hoặc chỉ là một sự kiện.
// Nếu hai người đã nối với nhau trên sơ đồ thời kỳ thì lấy loại ở sơ đồ.
export const tone = {
  thales: "ofn", pythagoras: "fff", heraclitus: "ffff", parmenides: "foff", protagoras: "ooo", socrates: "ffff", democritus: "fffn", plato: "ffff",
  aristotle: "fffof", epicurus: "fnff", zeno: "ffff", epictetus: "fnff", marcus: "nnnn", sextus: "nfof", plotinus: "ffff",
  augustine: "ffff", avicenna: "offf", anselm: "oofo", ibnrushd: "foff", maimonides: "ffo", aquinas: "offf", ockham: "ffff",
  pico: "ffnn", erasmus: "fonn", machiavelli: "oofff", copernicus: "ffff", montaigne: "ffoof",
  bacon: "fffo", hobbes: "ooof", descartes: "foof", spinoza: "offf", locke: "ffff", leibniz: "foof",
  berkeley: "fonf", voltaire: "nnf", hume: "ffff", rousseau: "ffff", kant: "ffnf", wollstonecraft: "ffff",
  hegel: "ofof", schopenhauer: "ffnf", mill: "fnof", kierkegaard: "nfff", marx: "ffff", nietzsche: "ffff",
  james: "ffff", husserl: "ffff", russell: "ffff", wittgenstein: "fnfn", heidegger: "foff", popper: "oof", sartre: "ffof",
  arendt: "fnfn", beauvoir: "fofn", rawls: "ofof", foucault: "ffff", nussbaum: "nfnn",
  confucius: "ffffo", laozi: "fffn", mozi: "ofof", mencius: "offf", huishi: "onof", zhuangzi: "offn", xunzi: "fffo", hanfei: "ffff",
  ...eastTone,
};
