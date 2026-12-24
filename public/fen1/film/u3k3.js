/* Fen u3k3 — "Kuark'ın Kan Yolculuğu" (25 Aralık 2026). Cümleler ve sorular u3k3.json'da; burada yalnız çizim.
   Kitap dışı görsel basitleştirmeler (anlatımda iddia edilmez): kalbin ve damarların içi temsilî; alyuvarın renk değiştirmesi kitabın kırmızı/mavi
   not kâğıtlarından (s. 108; filmde "kan aslında hep kırmızıdır" denir, s. 107); alyuvar adı sıradaki konudan (s. 107). Harita Görsel 3.2.2'nin (s. 105) şemasıdır: kalp önden, sağ taraf resimde solda. */
ELA_FILM.kaydet("fen1/u3k3", A => {
  const { W, H, TAU, kis, ara, yum, cik, gir, pen, rast, renk, atis, alyuvar, kuark, tunel, tunelHucre, toz, kenar, yazi, rozet, perde, hizCizgi, yol, yuvarlak, tuval, EF } = A;
  const KIR = "#e63946", MAV = "#4f6fd1", ALT = "#ffd166", OKS = "#ff5a66", CO2 = "#aab3c9", BES = "#ffd166";

  // ---------- Harita (kalp, akciğerler, vücut; iki yol)
  const Y = {
    k1: yol([[[735, 400], [640, 360], [560, 310], [600, 215]]]), ka: yol([[[600, 215], [650, 70], [950, 70], [1000, 215]]]), k2: yol([[[1000, 215], [1040, 310], [960, 360], [865, 400]]]),
    b1: yol([[[865, 500], [970, 540], [1080, 610], [1025, 715]]]), bv: yol([[[1025, 715], [960, 850], [640, 850], [575, 715]]]), b2: yol([[[575, 715], [520, 610], [630, 540], [735, 500]]])
  };
  const YOL = { k: ["k1", "ka", "k2"], b: ["b1", "bv", "b2"] };
  const OKSJ = { k1: 0, k2: 1, b1: 1, b2: 0 }, oksYol = (ad, f) => ad === "ka" ? yum(f) : ad === "bv" ? 1 - yum(f) : OKSJ[ad];
  // tur f 0–1: k ya da b yolunda yer ve oksijen
  function turda(t, f) { const L = YOL[t], u = L.map(a => Y[a].top), top = u[0] + u[1] + u[2]; let m = kis(f) * top; for (let i = 0; i < 3; i++) { if (m <= u[i] || i === 2) { const g = kis(m / u[i]); return { p: Y[L[i]].nokta(g), oks: oksYol(L[i], g) }; } m -= u[i]; } }
  function akcigerler(c) {
    c.strokeStyle = "#a9b6e0"; c.lineCap = "round"; c.lineWidth = 17; c.beginPath(); c.moveTo(800, 18); c.lineTo(800, 92); c.stroke(); c.lineWidth = 11; c.beginPath(); c.moveTo(800, 92); c.quadraticCurveTo(770, 118, 715, 132); c.moveTo(800, 92); c.quadraticCurveTo(830, 118, 885, 132); c.stroke();
    [-1, 1].forEach(y => { c.save(); c.translate(800, 0); c.scale(y, 1); const g = c.createLinearGradient(80, 40, 240, 300); g.addColorStop(0, "#ffc3cf"); g.addColorStop(1, "#c9607f"); c.fillStyle = g;
      c.beginPath(); c.moveTo(66, 150); c.bezierCurveTo(66, 70, 96, 38, 140, 42); c.bezierCurveTo(206, 50, 262, 160, 262, 262); c.bezierCurveTo(262, 306, 226, 312, 186, 296); c.bezierCurveTo(130, 274, 66, 262, 66, 150); c.fill();
      c.lineWidth = 5; c.strokeStyle = "rgba(255,255,255,.35)"; c.stroke();
      c.strokeStyle = "rgba(255,240,245,.5)"; c.lineWidth = 5; [[90, 134, 150, 130, 196, 200], [120, 132, 140, 190, 130, 232], [150, 134, 190, 130, 214, 146]].forEach(q => { c.beginPath(); c.moveTo(q[0], q[1]); c.quadraticCurveTo(q[2], q[3], q[4], q[5]); c.stroke(); });
      c.restore(); });
  }
  function kalpHarita(c, T, solK = 1, sagM = 1) {
    const b = 1 + .05 * atis(T); c.save(); c.translate(800, 450); c.scale(b, b); c.translate(-800, -450);
    const ana = () => { c.beginPath(); c.moveTo(800, 392); c.bezierCurveTo(778, 352, 700, 350, 688, 412); c.bezierCurveTo(678, 470, 716, 520, 760, 556); c.quadraticCurveTo(786, 578, 806, 596); c.quadraticCurveTo(834, 574, 852, 552); c.bezierCurveTo(896, 506, 922, 470, 912, 412); c.bezierCurveTo(900, 350, 822, 352, 800, 392); c.closePath(); };
    ana(); c.save(); c.clip();
    let g = c.createLinearGradient(690, 360, 800, 580); g.addColorStop(0, "#86a0f5"); g.addColorStop(1, "#3650ad"); c.globalAlpha = 1; c.fillStyle = "#5a6390"; c.fillRect(660, 330, 280, 290); c.globalAlpha = sagM; c.fillStyle = g; c.fillRect(660, 330, 140, 290);
    g = c.createLinearGradient(910, 360, 800, 580); g.addColorStop(0, "#ff8a8f"); g.addColorStop(1, "#b31f36"); c.globalAlpha = solK; c.fillStyle = g; c.fillRect(800, 330, 140, 290); c.globalAlpha = 1;
    c.fillStyle = "rgba(255,255,255,.22)"; c.beginPath(); c.ellipse(738, 398, 34, 15, -.5, 0, TAU); c.fill(); c.beginPath(); c.ellipse(858, 394, 30, 13, .4, 0, TAU); c.fill();
    c.restore(); c.strokeStyle = "#1b2340"; c.lineWidth = 9; c.beginPath(); c.moveTo(800, 392); c.quadraticCurveTo(796, 490, 806, 590); c.stroke(); ana(); c.lineWidth = 6; c.strokeStyle = "#fff"; c.globalAlpha = .55; c.stroke(); c.restore();
  }
  function vucutHarita(c, T, al = 1) {
    c.save(); c.globalAlpha *= al; c.fillStyle = "#26305c"; yuvarlak(c, 520, 676, 560, 200, 46); c.fill(); c.strokeStyle = "#46548f"; c.lineWidth = 4; c.stroke();
    for (let i = 0; i < 14; i++) { const x = 566 + (i % 7) * 78, y = 716 + Math.floor(i / 7) * 122 + Math.sin(T + i) * 2; if (i > 6 && (i === 7 || i === 13)) continue; hucre(c, x, y, 25, .5, i, T); } c.restore();
  }
  function harita(c, T, o = {}) {   // o.k, o.b: yolun açılan kısmı 0–1; o.akis: yolda akan hücreler
    const { k = 1, b = 1, akis = 1, adlar = 1, yanlar = 1 } = o;
    const g = c.createRadialGradient(800, 420, 60, 800, 450, 1000); g.addColorStop(0, "#2b3670"); g.addColorStop(1, "#0f1430"); c.fillStyle = g; c.fillRect(0, 0, W, H); toz(c, T, 50, "#9fb0e0", 8, .35);
    akcigerler(c); vucutHarita(c, T);
    c.lineCap = "round"; c.lineJoin = "round";
    [[36, "rgba(12,16,40,.6)"], [26, "#59648f"]].forEach(([w, rk]) => ["k", "b"].forEach(t => { c.lineWidth = w; c.strokeStyle = rk; c.beginPath(); YOL[t].forEach((a, i) => Y[a].P.forEach((q, j) => i + j ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); c.stroke(); }));
    const damar = (ad, a) => { const y = Y[ad]; if (a <= 0) return;
      const n = 30; for (let i = 0; i < n * a; i++) { const f0 = i / n, f1 = Math.min(a, (i + 1.15) / n), t = oksYol(ad, (f0 + f1) / 2); c.strokeStyle = renk(MAV, KIR, t); c.lineWidth = 26; y.ciz(c, f0, f1); c.stroke(); }
      c.strokeStyle = "rgba(255,255,255,.22)"; c.lineWidth = 6; y.ciz(c, 0, a); c.stroke(); };
    const bol = (t, f) => { const L = YOL[t], u = L.map(a => Y[a].top), top = u[0] + u[1] + u[2]; let m = kis(f) * top; return L.map((a, i) => { const v = kis(m / u[i]); m -= u[i]; return [a, v]; }); };
    [...bol("k", k), ...bol("b", b)].forEach(([a, v]) => damar(a, v));
    if (akis) ["k", "b"].forEach(t => { const top = t === "k" ? k : b; for (let i = 0; i < 9; i++) { const f = (i / 9 + T * .07) % 1; if (f > top) continue; const q = turda(t, f); alyuvar(c, q.p[0], q.p[1], 12, { oks: q.oks, yat: .7, don: i + T, al: akis }); } });
    kalpHarita(c, T, Math.max(k >= 1 ? 1 : 0, b > 0 ? 1 : 0));
    if (adlar) { yazi(c, "Akciğerler", 1090, 120, { b: 38, hiza: "left", al: adlar }); yazi(c, "Vücut", 1105, 780, { b: 38, hiza: "left", al: adlar }); if (yanlar) { yazi(c, "(karşımızdaki kişinin kalbi)", 800, 640, { b: 25, al: adlar * .85 }); yazi(c, "Kalbin", 664, 440, { b: 30, hiza: "right", al: adlar }); yazi(c, "sağ tarafı", 664, 474, { b: 30, hiza: "right", al: adlar }); yazi(c, "Kalbin", 936, 440, { b: 30, hiza: "left", al: adlar }); yazi(c, "sol tarafı", 936, 474, { b: 30, hiza: "left", al: adlar }); } }
  }
  // sağ üstteki küçük harita: neredeyiz?
  const MINI = tuval(420, 420, c => { c.scale(.5, .5); c.translate(-380, 0); akcigerler(c); c.fillStyle = "#33407a"; yuvarlak(c, 540, 690, 520, 150, 60); c.fill(); });
  function mini(c, T, yer, f, oks) {
    const x = 1330, y = 28, w = 242, k = w / 860; c.save(); c.fillStyle = "rgba(14,18,46,.78)"; yuvarlak(c, x, y, w, 250, 26); c.fill(); c.strokeStyle = "rgba(255,255,255,.22)"; c.lineWidth = 3; c.stroke();
    c.translate(x, y + 2); c.scale(k, k); c.translate(-370, -10); c.globalAlpha = .75; c.drawImage(MINI, 380, 0, 840, 840); c.globalAlpha = 1; c.lineCap = "round";
    Object.keys(Y).forEach(a => { c.lineWidth = 24; c.strokeStyle = a === "ka" || a === "bv" ? "#a66bd0" : renk(MAV, KIR, OKSJ[a]); Y[a].ciz(c); c.stroke(); }); kalpHarita(c, T);
    const q = yer === "sag" ? [745, 455] : yer === "sol" ? [856, 455] : Y[yer].nokta(f), r = 44 + 10 * Math.sin(T * 5);
    c.fillStyle = "rgba(255,209,102,.4)"; c.beginPath(); c.arc(q[0], q[1], r + 22, 0, TAU); c.fill(); c.fillStyle = "#ff7a33"; c.strokeStyle = "#fff"; c.lineWidth = 11; c.beginPath(); c.arc(q[0], q[1], 40, 0, TAU); c.fill(); c.stroke(); c.restore();
  }

  // ---------- Ortak parçalar
  function hucre(c, x, y, r, isik, i, T) {   // vücut hücresi; isik 0 solgun – 1 canlı
    c.save(); c.translate(x, y); c.beginPath(); for (let k = 0; k <= 36; k++) { const a = k / 36 * TAU, rr = r * (1 + .05 * Math.sin(a * 3 + i + T * .8) + .035 * Math.sin(a * 5 - i * 2)); k ? c.lineTo(Math.cos(a) * rr * 1.08, Math.sin(a) * rr) : c.moveTo(Math.cos(a) * rr * 1.08, Math.sin(a) * rr); }
    const g = c.createRadialGradient(-r * .3, -r * .35, r * .1, 0, 0, r * 1.1); g.addColorStop(0, renk("#7c86ab", "#ffe9c9", isik)); g.addColorStop(.65, renk("#535c85", "#f4a97c", isik)); g.addColorStop(1, renk("#363e66", "#c56a55", isik)); c.fillStyle = g; c.fill();
    c.lineWidth = Math.max(2, r * .05); c.strokeStyle = renk("#8c95bb", "#ffe2c8", isik, .6); c.stroke();
    c.fillStyle = renk("#2e3558", "#9b4a6b", isik); c.beginPath(); c.ellipse(r * .1, r * .06, r * .33, r * .29, .3, 0, TAU); c.fill(); c.fillStyle = renk("#4d5580", "#d789a5", isik); c.beginPath(); c.arc(r * .02, -r * .02, r * .11, 0, TAU); c.fill(); c.restore();
  }
  function tane(c, x, y, r, rk, al = 1) { if (al <= 0) return; c.save(); c.globalAlpha *= al; const g = c.createRadialGradient(x - r * .3, y - r * .35, r * .1, x, y, r); g.addColorStop(0, "#fff"); g.addColorStop(.35, rk); g.addColorStop(1, rk); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); c.lineWidth = 2; c.strokeStyle = "rgba(255,255,255,.55)"; c.stroke(); c.restore(); }
  // Kuark alyuvarın üstünde. x, y alyuvarın merkezi
  function binici(c, x, y, r, f, o = {}) {
    const { oks = 0, eg = 0, duygu = "normal", sol, sag, bak = [0, 0], en = 1, boy = 1, s = r / 128 } = o, T = f.T;
    c.save(); c.translate(x, y); c.rotate(eg + Math.sin(T * 1.7) * .035); const zy = Math.sin(T * 2.1) * r * .035;
    c.save(); c.globalAlpha = .35; c.fillStyle = "#0a0c22"; c.beginPath(); c.ellipse(0, r * .75, r * .9, r * .2, 0, 0, TAU); c.fill(); c.restore();
    alyuvar(c, 0, zy, r, { oks, yat: .46, en, boy }); kuark(c, 0, zy + r * .1, { s, bin: true, T, kon: f.konusuyor, duygu, sol, sag, bak }); c.restore();
  }
  const gecis = (c, f, rk = "255,236,230", son = true) => { perde(c, 1 - pen(f.tl, 0, .55), rk); if (son) perde(c, gir(pen(f.p, .94, 1)) * .95, rk); };

  // ---------- 1. Giriş: Barış gibi koşmuş bir çocuk, göğsünde atan kalp
  function cocuk(c, T, saydam) {
    const b = atis(T), nef = Math.sin(T * 1.6) * 3;
    // omuz ve gövde (forma)
    let g = c.createLinearGradient(0, 470, 0, 900); g.addColorStop(0, "#2f8f83"); g.addColorStop(1, "#1a5b5a"); c.fillStyle = g; c.beginPath(); c.moveTo(560, 920); c.bezierCurveTo(566, 640, 590, 560 - nef, 716, 516 - nef); c.lineTo(884, 516 - nef); c.bezierCurveTo(1010, 560 - nef, 1034, 640, 1040, 920); c.fill();
    c.fillStyle = "rgba(255,255,255,.14)"; [610, 940].forEach(x => { c.beginPath(); c.moveTo(x, 920); c.lineTo(x + 8, 600 - nef); c.lineTo(x + 42, 588 - nef); c.lineTo(x + 50, 920); c.fill(); });
    // boyun, baş
    c.fillStyle = "#d99a72"; c.beginPath(); c.moveTo(752, 440); c.lineTo(748, 520 - nef); c.quadraticCurveTo(800, 566 - nef, 852, 520 - nef); c.lineTo(848, 440); c.fill();
    c.strokeStyle = "#e9f5f2"; c.lineWidth = 13; c.beginPath(); c.moveTo(738, 516 - nef); c.quadraticCurveTo(800, 578 - nef, 862, 516 - nef); c.stroke();
    c.fillStyle = "#f0b48c"; c.beginPath(); c.ellipse(686, 330, 20, 30, 0, 0, TAU); c.ellipse(914, 330, 20, 30, 0, 0, TAU); c.fill();
    g = c.createRadialGradient(770, 270, 20, 800, 320, 180); g.addColorStop(0, "#ffd0aa"); g.addColorStop(1, "#eaa67c"); c.fillStyle = g; c.beginPath(); c.moveTo(688, 290); c.bezierCurveTo(688, 420, 744, 470, 800, 470); c.bezierCurveTo(856, 470, 912, 420, 912, 290); c.bezierCurveTo(912, 190, 688, 190, 688, 290); c.fill();
    c.fillStyle = "#3a2620"; c.beginPath(); c.moveTo(676, 312); c.bezierCurveTo(660, 190, 724, 128, 806, 130); c.bezierCurveTo(900, 132, 942, 200, 924, 312); c.bezierCurveTo(912, 262, 884, 246, 850, 240); c.bezierCurveTo(800, 262, 742, 256, 716, 248); c.bezierCurveTo(696, 262, 686, 284, 676, 312); c.fill();
    c.fillStyle = "rgba(230,90,80,.35)"; c.beginPath(); c.ellipse(728, 384, 24, 14, 0, 0, TAU); c.ellipse(872, 384, 24, 14, 0, 0, TAU); c.fill();
    const kir = (T % 4.1) < .13 ? .1 : 1; c.fillStyle = "#2b1c18"; [752, 848].forEach(x => { c.beginPath(); c.ellipse(x, 334, 10, 14 * kir, 0, 0, TAU); c.fill(); }); c.fillStyle = "#fff"; if (kir === 1) [756, 852].forEach(x => { c.beginPath(); c.arc(x, 329, 4, 0, TAU); c.fill(); });
    c.strokeStyle = "#3a2620"; c.lineWidth = 6; c.lineCap = "round"; [[734, 306, 752, 298, 770, 304], [830, 304, 848, 298, 866, 306]].forEach(q => { c.beginPath(); c.moveTo(q[0], q[1]); c.quadraticCurveTo(q[2], q[3], q[4], q[5]); c.stroke(); });
    c.strokeStyle = "#a85343"; c.lineWidth = 7; c.beginPath(); c.arc(800, 392, 34, Math.PI * .15, Math.PI * .85); c.stroke();
    // göğüsteki pencere ve kalp
    const kx = 822, ky = 690; c.save(); const h = c.createRadialGradient(kx, ky, 20, kx, ky, 190 + 26 * b); h.addColorStop(0, "rgba(255,120,110,.95)"); h.addColorStop(.55, "rgba(120,20,50,.75)"); h.addColorStop(1, "rgba(120,20,50,0)"); c.fillStyle = h; c.beginPath(); c.arc(kx, ky, 220, 0, TAU); c.fill();
    for (let i = 0; i < 2; i++) { const q = ((T / A.ATIM + i * .5) % 1); c.strokeStyle = `rgba(255,220,210,${.5 * (1 - q)})`; c.lineWidth = 5; c.beginPath(); c.arc(kx, ky, 90 + q * 130, 0, TAU); c.stroke(); }
    kalp3(c, kx, ky, 1 + .09 * b); c.restore();
  }
  function kalp3(c, x, y, s) {   // kalp: önden, damar çıkışlarıyla
    c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = "round";
    const boru = (d, w, a, b) => { c.lineWidth = w; c.strokeStyle = a; c.stroke(d); c.lineWidth = w * .35; c.strokeStyle = b; c.stroke(d); };
    boru(new Path2D("M-34,-40 C-36,-74 -34,-92 -32,-104"), 20, "#3650ad", "rgba(160,180,255,.7)");
    boru(new Path2D("M4,-40 C2,-96 48,-112 62,-66"), 24, "#c8283a", "rgba(255,170,165,.7)");
    boru(new Path2D("M-10,-34 C-10,-62 22,-70 74,-46"), 17, "#4f6fd1", "rgba(170,190,255,.7)");
    const g = c.createRadialGradient(-26, -30, 8, 0, 0, 96); g.addColorStop(0, "#ff9a90"); g.addColorStop(.5, "#d23f48"); g.addColorStop(1, "#7a1428"); c.fillStyle = g; c.fill(new Path2D("M0,-38 C-14,-62 -66,-60 -70,-14 C-72,26 -28,58 14,82 C48,54 74,20 66,-18 C58,-56 14,-60 0,-38 Z"));
    c.strokeStyle = "rgba(255,205,190,.55)"; c.lineWidth = 4; c.stroke(new Path2D("M4,-34 C-6,4 0,34 12,70")); c.lineWidth = 3; c.stroke(new Path2D("M2,4 C-18,14 -32,12 -44,20")); c.stroke(new Path2D("M4,24 C22,26 34,14 46,12"));
    c.fillStyle = "rgba(255,255,255,.35)"; c.beginPath(); c.ellipse(-42, -26, 14, 8, -.6, 0, TAU); c.fill(); c.restore();
  }
  function giris(c, f) {
    const { T, p } = f, d = f.id === "dalis", z = d ? gir(pen(p, .42, 1)) : 0, olc = 1 + z * 9;
    c.save(); c.translate(822, 690); c.scale(olc, olc); c.translate(-822, -690 + z * 0);
    const sx = ara(0, 0, z); c.translate(sx, 0);
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1d2a63"); g.addColorStop(.62, "#3b4f98"); g.addColorStop(.63, "#2d7a55"); g.addColorStop(1, "#1c5a3f"); c.fillStyle = g; c.fillRect(-20, -20, W + 40, H + 40);
    c.fillStyle = "rgba(255,244,200,.10)"; [[180, 0], [1420, 0]].forEach(([x], i) => { c.beginPath(); c.moveTo(x - 30, 90); c.lineTo(x + 30, 90); c.lineTo(x + (i ? -160 : 420), 640); c.lineTo(x - (i ? 420 : -160), 640); c.fill(); });
    [180, 1420].forEach(x => { c.fillStyle = "#141b42"; c.fillRect(x - 6, 100, 12, 470); yuvarlak(c, x - 62, 52, 124, 58, 12); c.fill(); for (let i = 0; i < 6; i++) { c.fillStyle = "#fff6cf"; c.beginPath(); c.arc(x - 40 + (i % 3) * 40, 68 + Math.floor(i / 3) * 26, 10, 0, TAU); c.fill(); } });
    c.strokeStyle = "rgba(255,255,255,.4)"; c.lineWidth = 7; c.beginPath(); c.moveTo(0, 640); c.lineTo(W, 640); c.stroke(); c.strokeStyle = "rgba(255,255,255,.55)"; c.lineWidth = 9; c.strokeRect(1130, 452, 260, 118); c.lineWidth = 1.5; c.strokeStyle = "rgba(255,255,255,.25)"; for (let i = 1; i < 11; i++) { c.beginPath(); c.moveTo(1130 + i * 24, 452); c.lineTo(1130 + i * 24, 570); c.stroke(); }
    cocuk(c, T); c.restore();
    // Kuark: solda durur; dalışta küçülüp kalbe doğru uçar
    if (!d) { const g1 = cik(pen(f.tl, .1, 1)); kuark(c, 320, ara(1150, 800, g1), { s: 2.05, T, kon: f.konusuyor, duygu: p < .3 ? "mutlu" : "normal", sol: p < .3 ? [-78, -128 + Math.sin(T * 9) * 14] : undefined, sag: p > .28 ? [86, -96 + Math.sin(T * 3) * 5] : undefined, bak: p > .3 ? [.9, -.1] : [0, 0] }); }
    else { const u = pen(p, .1, .52), e = yum(u), x = ara(320, 822, e), y = ara(800, 700, e) - Math.sin(u * Math.PI) * 330, s = ara(2.05, .06, e); for (let i = 1; i < 10; i++) { const v = Math.max(0, u - i * .02), q = yum(v); if (u > 0 && u < 1) tane(c, ara(320, 822, q) + Math.sin(i * 9) * 12, ara(700, 690, q) - Math.sin(v * Math.PI) * 330, 11 - i, ALT, .8 - i * .08); }
      if (u < 1) kuark(c, x, y, { s, T, eg: Math.sin(u * Math.PI) * .7, kon: f.konusuyor, duygu: "mutlu", sol: [-70, -120], sag: [74, -120] }); }
    perde(c, 1 - pen(f.tl, 0, .6) * 1 - (d ? 1 : 0), "15,20,48"); if (d) perde(c, gir(pen(p, .86, 1)), "255,190,180");
  }

  // ---------- 2. Kalbin içi (yan 0 = sağ taraf mavi, 1 = sol taraf kırmızı)
  function kalpIci(c, f, yan) {
    const { T, p } = f, fir = f.id === "firla", kas = fir ? Math.max(atis(T) * .5, yum(pen(p, .12, .3))) : atis(T) * .55, m = yan ? "#5b0f22" : "#241a4e", o = yan ? "#c93a4a" : "#6a58b8", a = yan ? "#ff9c8c" : "#a9a0f0";
    let g = c.createRadialGradient(W / 2, 330, 40, W / 2, 450, 980); g.addColorStop(0, a); g.addColorStop(.32, o); g.addColorStop(1, m); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const kap = 1 - .13 * kas;
    // kapak (yukarıda): açılınca ışık
    const ack = fir ? yum(pen(p, .22, .4)) : 0, vx = 800, vy = 178; g = c.createRadialGradient(vx, vy, 10, vx, vy, 230 + ack * 160); g.addColorStop(0, `rgba(255,248,235,${.35 + ack * .6})`); g.addColorStop(1, "rgba(255,248,235,0)"); c.fillStyle = g; c.fillRect(0, 0, W, 700);
    c.fillStyle = yan ? "#8f1f33" : "#40358a"; c.beginPath(); c.ellipse(vx, vy, 196, 104, 0, 0, TAU); c.fill(); g = c.createRadialGradient(vx, vy, 10, vx, vy, 160); g.addColorStop(0, yan ? "#ffd9cf" : "#dcd8ff"); g.addColorStop(1, yan ? "#a62b3d" : "#4b43a0"); c.fillStyle = g; c.beginPath(); c.ellipse(vx, vy, 164, 82, 0, 0, TAU); c.fill();
    for (let i = 0; i < 3; i++) { const aa = -Math.PI / 2 + i * TAU / 3, ka = 1 - ack * .82; c.save(); c.translate(vx, vy); c.scale(1, .5); c.beginPath(); c.arc(0, 0, 166, aa, aa + TAU / 3); const u = aa + TAU / 6; c.quadraticCurveTo(Math.cos(aa + TAU / 3) * 90 * ka, Math.sin(aa + TAU / 3) * 90 * ka, Math.cos(u) * 166 * (1 - ka) , Math.sin(u) * 166 * (1 - ka)); c.quadraticCurveTo(Math.cos(aa) * 90 * ka, Math.sin(aa) * 90 * ka, Math.cos(aa) * 166, Math.sin(aa) * 166); c.fillStyle = yan ? ["#f3a79a", "#e98f86", "#f8b9ab"][i] : ["#b9b2f2", "#a79fe8", "#c9c3f8"][i]; c.fill(); c.lineWidth = 5; c.strokeStyle = "rgba(255,255,255,.45)"; c.stroke(); c.restore(); }
    // kas duvarı: iki yandan kalın şeritler, kasılınca içeri gelir
    for (let kt = 0; kt < 3; kt++) [-1, 1].forEach(y => { c.save(); c.translate(W / 2, 0); c.scale(y, 1); const it = kas * (60 + kt * 26);
      for (let i = 0; i < 7; i++) { const x0 = 850 - kt * -40 - it - rast(i + kt * 9, 2) * 70 + (2 - kt) * -60, yy = -40 + i * 150 + kt * 40; const gg = c.createLinearGradient(x0 - 190, 0, 900, 0); gg.addColorStop(0, yan ? ["#a8293c", "#8a1c31", "#6b1226"][kt] : ["#5a4db0", "#453a94", "#332a74"][kt]); gg.addColorStop(1, m); c.fillStyle = gg;
        c.beginPath(); c.moveTo(960, yy - 40); c.bezierCurveTo(x0 + 30, yy - 30, x0 - 150 - rast(i, 5 + kt) * 60, yy + 40, x0 - 130, yy + 100); c.bezierCurveTo(x0 - 110, yy + 170, x0 + 60, yy + 150, 960, yy + 210); c.fill(); c.lineWidth = 5; c.strokeStyle = "rgba(255,255,255,.10)"; c.stroke(); } c.restore(); });
    // zemindeki kas telleri
    c.lineCap = "round"; for (let i = 0; i < 9; i++) { const x = 180 + i * 155 + rast(i, 6) * 50, h = 210 + rast(i, 8) * 120 + kas * 50; c.lineWidth = 42 - rast(i, 4) * 16; c.strokeStyle = yan ? (i % 2 ? "#7c1a2e" : "#91243a") : (i % 2 ? "#3a3184" : "#483d9b"); c.beginPath(); c.moveTo(x, H + 40); c.quadraticCurveTo(x + (rast(i, 9) - .5) * 120, H - h * .5, x + (W / 2 - x) * .16, H - h); c.stroke(); c.lineWidth = 6; c.strokeStyle = "rgba(255,255,255,.12)"; c.stroke(); }
    // öteki alyuvarlar
    const kac = fir ? gir(pen(p, .3, .75)) : 0; for (let i = 0; i < 26; i++) { const r = 34 + rast(i, 41) * 40, x0 = 300 + rast(i, 42) * 1000 + Math.sin(T * .5 + i) * 40, y0 = 330 + rast(i, 43) * 480 + Math.cos(T * .6 + i * 2) * 30, e = kis(kac * (1 + rast(i, 44))), x = ara(W / 2 + (x0 - W / 2) * kap, vx, e), y = ara(y0, vy, e); if (Math.abs(x - 800) < 210 && y > 420 && !kac) continue; alyuvar(c, x, y, r * (1 - e * .75), { oks: yan, yat: .35 + .6 * Math.abs(Math.sin(T * .5 + i)), don: i + T * .3, al: 1 - gir(e) }); }
    // Kuark
    const iner = f.id === "sag" ? cik(pen(f.tl, .3, 1.5)) : 1, u = fir ? gir(pen(p, .3, .82)) : 0, x = 800, y = ara(600, vy + 20, u), r = 200 * (1 - u * .88);
    if (iner < 1) { alyuvar(c, x, y, r, { oks: yan, yat: .46 }); kuark(c, x, ara(-120, y + 18, iner), { s: r / 128, T, bin: true, duygu: "saskin", sol: [-80, -130], sag: [80, -130] }); }
    else binici(c, x, y + kas * -10, r, f, { oks: yan, duygu: fir ? "saskin" : yan ? "mutlu" : "normal", sol: fir ? [-78, -122] : undefined, sag: fir ? [78, -122] : f.id === "sag" && p > .45 ? [62, -30] : undefined, bak: f.id === "sag" && p > .45 ? [.2, 1] : [0, 0] });
    if (fir) hizCizgi(c, T, pen(p, .35, .8) * .9);
    toz(c, T, 40, "#fff", 20, .3); kenar(c, .5); 
    if (!f.soru) { rozet(c, yan ? "Kalbin sol tarafı" : "Kalbin sağ tarafı", 40, 36, { nokta: yan ? KIR : MAV }); mini(c, T, yan ? "sol" : "sag"); }
    // oksijen / karbon dioksit göstergesi
    if (f.id === "sag") gosterge(c, 60, 640, 0, pen(p, .5, .62)); if (f.id === "sol") gosterge(c, 60, 640, 1, pen(p, .3, .42));
    perde(c, 1 - pen(f.tl, 0, .5), "255,190,180"); if (fir) perde(c, gir(pen(p, .72, .98)), "255,244,238");
  }
  function gosterge(c, x, y, oks, al) {   // iki çubuk: oksijen, karbon dioksit (oran; sayı yok)
    if (al <= 0) return; c.save(); c.globalAlpha = al; c.fillStyle = "rgba(14,18,46,.84)"; yuvarlak(c, x, y, 400, 186, 26); c.fill();
    [["Oksijen", OKS, ara(.2, .88, oks)], ["Karbon dioksit", CO2, ara(.88, .2, oks)]].forEach(([ad, rk, v], i) => { const yy = y + 18 + i * 82; yazi(c, ad, x + 26, yy + 18, { b: 28, hiza: "left", golge: false }); c.fillStyle = "rgba(255,255,255,.16)"; yuvarlak(c, x + 26, yy + 40, 348, 22, 11); c.fill(); c.fillStyle = rk; yuvarlak(c, x + 26, yy + 40, Math.max(22, 348 * v), 22, 11); c.fill(); }); c.restore();
  }

  // ---------- 3. Damar içi yolculuk
  const TUN = {
    atark: { oks: 0, ad: "Atardamar", nokta: MAV, yakin: "#a35c96", orta: "#5b3a86", uzak: "#1f1648", isik: "#ffd9e4", yer: "k1", hiz: 4.6, nabiz: 1 },
    topk: { oks: 1, ad: "Toplardamar", nokta: KIR, yakin: "#d9626c", orta: "#93284a", uzak: "#3b0c26", isik: "#ffd2c4", yer: "k2", hiz: 2.6, nabiz: 0 },
    atarb: { oks: 1, ad: "Atardamar", nokta: KIR, yakin: "#e8605a", orta: "#a82237", uzak: "#450a1a", isik: "#ffd8b0", yer: "b1", hiz: 5.4, nabiz: 1 },
    topb: { oks: 0, ad: "Toplardamar", nokta: MAV, yakin: "#8f79c4", orta: "#4a3f92", uzak: "#17133e", isik: "#cfd2ff", yer: "b2", hiz: 2.6, nabiz: 0 }
  };
  function damar(c, f) {
    const q = TUN[f.id], { T, p } = f, b = q.nabiz * atis(T), TT = T * q.hiz + (q.nabiz ? Math.floor(T / A.ATIM) + yum(pen(T % A.ATIM, .02, .34)) * 1.6 - (T / A.ATIM) : 0);
    const mer = tunel(c, { T, akis: TT, yakin: q.yakin, orta: q.orta, uzak: q.uzak, isik: q.isik, kiv: 1.1, nabiz: b });
    tunelHucre(c, { T: T + b * .06, mer, oks: q.oks, n: 64, hizh: q.nabiz ? .9 : .5, tohum: q.oks + q.nabiz * 2 + 1 });
    if (q.nabiz) hizCizgi(c, T, .12 + b * .35);
    const x = 800 + Math.sin(T * .9) * 70, y = 560 + Math.sin(T * 1.3) * 24 - b * 14, ilk = 1 - cik(pen(f.tl, 0, 1));
    binici(c, x, y + ilk * 90, 215 * (1 - ilk * .5), f, { oks: q.oks, eg: Math.sin(T * .9) * .08, duygu: q.nabiz ? "mutlu" : "normal", sol: q.nabiz ? [-84, -118 + Math.sin(T * 7) * 6] : undefined, sag: q.nabiz ? [84, -118 - Math.sin(T * 7) * 6] : p > .2 ? [84, -80] : undefined });
    kenar(c, .5); rozet(c, q.ad, 40, 36, { nokta: q.nokta }); mini(c, T, q.yer, ara(.1, .95, p));
    if (f.id === "topb") gosterge(c, 60, 670, 0, pen(p, .12, .24)); if (f.id === "atarb") gosterge(c, 60, 670, 1, pen(p, .4, .52));
    if (q.nabiz && f.id === "atark") { const al = pen(p, .12, .2) * (1 - pen(p, .5, .58)); oklar(c, T, al, "kalpten"); } if (f.id === "topk") oklar(c, T, pen(p, .3, .38) * (1 - pen(p, .72, .8)), "kalbe");
    gecis(c, f);
  }
  function oklar(c, T, al, yon) { if (al <= 0) return; c.save(); c.globalAlpha = al; c.fillStyle = "rgba(14,18,46,.84)"; yuvarlak(c, 60, 690, 470, 150, 30); c.fill(); kalp3(c, 140, 768, .62 * (1 + .08 * atis(T))); const y = yon === "kalpten" ? 1 : -1; c.strokeStyle = ALT; c.lineWidth = 12; c.lineCap = "round"; c.lineJoin = "round"; for (let i = 0; i < 3; i++) { const u = ((T * .9 + i / 3) % 1), x = y > 0 ? ara(220, 330, u) : ara(330, 220, u); c.globalAlpha = al * Math.sin(u * Math.PI); c.beginPath(); c.moveTo(x - 10 * y, 742); c.lineTo(x + 12 * y, 765); c.lineTo(x - 10 * y, 788); c.stroke(); } c.globalAlpha = al; yazi(c, yon === "kalpten" ? "kalpten" : "kalbe", 432, 750, { b: 34, golge: false }); yazi(c, yon === "kalpten" ? "götürür" : "getirir", 432, 790, { b: 34, golge: false }); c.restore(); }

  // ---------- 4. Akciğer: hava dolu kesecikler ve onları saran kılcal damar
  const dalga = x => 640 + Math.sin(x * .0052) * 34;
  function akciger(c, f) {
    const { T, p } = f, X = f.id === "akcgir" ? ara(0, 900, p) : f.id === "akcgaz" ? ara(900, 2050, p) : 2050 + f.tl * 16, kx = X - 800, D0 = 1080, D1 = 1880;
    let g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#ffd9de"); g.addColorStop(.6, "#d9718b"); g.addColorStop(1, "#7a2748"); c.fillStyle = g; c.fillRect(0, 0, W, H);
    // arkadaki kesecikler (uzak)
    for (let i = -1; i < 9; i++) { const x = i * 380 - (kx * .45) % 380, r = 190 + rast(i + Math.floor(kx * .45 / 380), 3) * 30; const q = c.createRadialGradient(x, 120, 20, x, 120, r); q.addColorStop(0, "#fff4f0"); q.addColorStop(1, "#f3a9b6"); c.fillStyle = q; c.globalAlpha = .55; c.beginPath(); c.arc(x, 120, r, 0, TAU); c.fill(); } c.globalAlpha = 1;
    // öndeki büyük kesecikler: içi hava
    const nef = 1 + .03 * Math.sin(T * 1.5), i0 = Math.floor((kx - 400) / 640);
    for (let i = i0; i < i0 + 5; i++) { const x = i * 640 + 320 - kx, y = 190, r = 330 * nef; const q = c.createRadialGradient(x - 70, y - 90, 20, x, y, r); q.addColorStop(0, "#ffffff"); q.addColorStop(.6, "#e9f6ff"); q.addColorStop(1, "#bfe0f5"); c.fillStyle = q; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); c.lineWidth = 22; c.strokeStyle = "#f18ba0"; c.stroke(); c.lineWidth = 6; c.strokeStyle = "#ffd3dc"; c.stroke();
      for (let k = 0; k < 13; k++) { const a = rast(k + i * 13, 5) * TAU + T * .1, rr = r * .78 * Math.sqrt(rast(k + i * 13, 6)); tane(c, x + Math.cos(a) * rr, y + Math.sin(a) * rr + Math.sin(T + k) * 9, 13, k % 5 ? OKS : CO2, .9); } }
    // kılcal damar
    boruCiz(c, kx, dalga, 206, "#f3a0ae", "#7c1f3f", x => yum(pen(x, D0, D1)));
    // damardaki alyuvarlar
    const akan = X * 1.0; for (let i = -7; i < 9; i++) { if (i === 0) continue; const x = X + i * 235 + (rast(i + 20, 7) - .5) * 40, sx = x - kx, y = dalga(x) + (rast(i + 20, 8) - .5) * 40; if (sx < -140 || sx > W + 140) continue; alyuvar(c, sx, y + Math.sin(T * 1.4 + i) * 6, 84, { oks: yum(pen(x, D0, D1)), yat: .5 + .2 * Math.sin(T * .8 + i), don: Math.sin(T * .5 + i * 2) * .4 }); }
    // gaz alışverişi
    const gz = f.id === "akcgaz" ? pen(p, .08, .16) * (1 - pen(p, .82, .92)) : 0;
    if (gz > 0) for (let i = 0; i < 26; i++) { const u = (T * .55 + rast(i, 51)) % 1, x0 = 560 + rast(i, 52) * 480, ox = i % 2; const y = ox ? ara(400, 610, yum(u)) : ara(620, 380, yum(u)); tane(c, x0 + Math.sin(u * 6 + i) * 16 + (ox ? (800 - x0) * u * .6 : (x0 - 800) * u * .3), y, ox ? 14 : 13, ox ? OKS : CO2, gz * Math.sin(u * Math.PI)); }
    const oks = yum(pen(X, D0, D1)), ky = dalga(X) - 6;
    binici(c, 800, ky, 118, f, { oks, eg: Math.cos(X * .0052) * .12, duygu: f.id === "akcgaz" && p > .55 || f.soru ? "mutlu" : "normal", sag: f.id === "akcgaz" && p > .6 ? [70, -108 + Math.sin(T * 6) * 5] : f.id === "akcgir" && p < .5 ? [74, -110] : undefined, bak: f.id === "akcgir" && p < .5 ? [.4, -1] : f.id === "akcgaz" && p > .6 ? [0, 1] : [0, 0], s: 1.05 });
    kenar(c, .38, "60,10,40");
    if (!f.soru) { rozet(c, f.id === "akcgir" && p < .55 ? "Akciğerler" : "Akciğerlerdeki kılcal damar", 40, 36, { nokta: "#f18ba0" }); mini(c, T, "ka", f.id === "akcgir" ? p * .4 : ara(.4, .85, p)); }
    if (f.id === "akcgaz") aciklama(c, [["kandan karbon dioksit çıkar", CO2], ["kana oksijen girer", OKS]], pen(p, .06, .14) * (1 - pen(p, .86, .94)));
    if (f.id === "akcgir") perde(c, 1 - pen(f.tl, 0, .55), "255,244,238");
  }
  function aciklama(c, L, al) { if (al <= 0) return; c.save(); c.globalAlpha = al; const h = 26 + L.length * 52; c.fillStyle = "rgba(14,18,46,.84)"; yuvarlak(c, 40, H - h - 34, 540, h, 26); c.fill(); L.forEach(([m, rk], i) => { const y = H - h - 34 + 39 + i * 52; tane(c, 80, y, 14, rk); yazi(c, m, 110, y + 2, { b: 32, hiza: "left", golge: false }); }); c.restore(); }
  function boruCiz(c, kx, yf, kal, dis, ic, oks) {   // yatay damar: duvar + içi (renk x'e göre)
    const ust = [], altt = []; for (let s = -40; s <= W + 40; s += 40) { const y = yf(s + kx); ust.push([s, y - kal / 2]); altt.push([s, y + kal / 2]); }
    const kap = (e) => { c.beginPath(); ust.forEach(([x, y], i) => i ? c.lineTo(x, y - e) : c.moveTo(x, y - e)); [...altt].reverse().forEach(([x, y]) => c.lineTo(x, y + e)); c.closePath(); };
    kap(18); c.fillStyle = dis; c.fill(); kap(0); const g = c.createLinearGradient(0, 0, W, 0); for (let i = 0; i <= 8; i++) g.addColorStop(i / 8, renk("#3b3a86", "#b02a45", oks(kx + W * i / 8))); c.fillStyle = g; c.fill();
    c.save(); kap(0); c.clip(); c.lineWidth = 34; c.strokeStyle = "rgba(255,255,255,.10)"; c.beginPath(); ust.forEach(([x, y], i) => i ? c.lineTo(x, y + 22) : c.moveTo(x, y + 22)); c.stroke(); c.strokeStyle = "rgba(0,0,20,.18)"; c.beginPath(); altt.forEach(([x, y], i) => i ? c.lineTo(x, y - 18) : c.moveTo(x, y - 18)); c.stroke(); c.restore();
    c.lineWidth = 5; c.strokeStyle = "rgba(255,255,255,.5)"; c.beginPath(); ust.forEach(([x, y], i) => i ? c.lineTo(x, y - 14) : c.moveTo(x, y - 14)); c.stroke();
    c.fillStyle = "rgba(120,40,80,.35)"; const a0 = Math.floor(kx / 260); for (let i = a0 - 1; i < a0 + 8; i++) { const x = i * 260 + 60, s = x - kx; c.beginPath(); c.ellipse(s, yf(x) - kal / 2 - 8, 26, 7, 0, 0, TAU); c.fill(); c.beginPath(); c.ellipse(s + 130, yf(x + 130) + kal / 2 + 9, 26, 7, 0, 0, TAU); c.fill(); }
  }

  // ---------- 5. Vücut: hücrelerin arasındaki kılcal damar
  const dalga2 = x => 520 + Math.sin(x * .0044) * 46;
  function vucut(c, f) {
    const { T, p } = f, yok = f.id === "yaolmasa" ? yum(pen(p, .05, .18)) * (1 - yum(pen(p, .8, .9))) : 0;
    const X = f.id === "vucgir" ? ara(0, 850, p) : f.id === "vucgaz" ? ara(850, 2050, p) : 2050 + p * 420, kx = X - 800, D0 = 1050, D1 = 2050, ok = x => 1 - yum(pen(x, D0, D1));
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, renk("#6b2f4e", "#232847", yok)); g.addColorStop(1, renk("#3a1636", "#14182f", yok)); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const sira = (y0, r, ara1, par, ton, no) => { const k = kx * par, a0 = Math.floor(k / ara1); for (let i = a0 - 1; i < a0 + Math.ceil(W / ara1) + 3; i++) { const wx = i * ara1 + (no % 2) * ara1 / 2, x = wx - k, y = y0 + Math.sin((wx + (par === 1 ? 0 : 400)) * .0044) * 46 * (par === 1 ? 1 : .5) + (rast(i, no + 60) - .5) * 24; const gel = f.id === "vucgir" ? .35 : f.id === "yaolmasa" ? 1 : ara(.35, 1, yum(pen(X + 260 - (x + kx), 0, 500))); hucre(c, x, y, r * (.94 + rast(i, no + 70) * .14), (par === 1 ? gel : .3) * (1 - yok) * ton, i + no * 7, T); } };
    c.globalAlpha = .5; sira(60, 110, 235, .6, .6, 1); sira(H - 40, 110, 235, .6, .6, 2); c.globalAlpha = 1;
    sira(224, 142, 322, 1, 1, 3); sira(818, 142, 322, 1, 1, 4);
    boruCiz(c, kx, dalga2, 158, renk("#e08aa0", "#5a5f86", yok), "#7c1f3f", x => yok > .5 ? 0 : ok(x));
    for (let i = -6; i < 8; i++) { if (i === 0) continue; const x = X + i * 262, sx = x - kx, y = dalga2(x); if (sx < -150 || sx > W + 150) continue; const e = Math.cos(x * .0044) * .2; alyuvar(c, sx, y, 82, { oks: ok(x) * (1 - yok), yat: .72, en: 1.24, boy: .86, don: e + Math.sin(T + i) * .04 }); }
    if (f.id === "vucgaz") { const gz = pen(p, .06, .14) * (1 - pen(p, .9, .97)), atik = pen(p, .5, .6); for (let i = 0; i < 40; i++) { const u = (T * .5 + rast(i, 81)) % 1, tur = i % 4, cik1 = tur < 3 && tur !== 2, yy = i % 8 < 4 ? -1 : 1, x0 = 300 + rast(i, 82) * 1000, yb = dalga2(x0 + kx); const co = tur >= 2; const al = gz * Math.sin(u * Math.PI) * (co ? atik : 1); const uz = yum(co ? 1 - u : u); tane(c, x0 + Math.sin(u * 5 + i) * 14, yb + yy * ara(50, 225, uz), tur === 1 ? 14 : 13, co ? CO2 : tur ? BES : OKS, al); } }
    const oks = f.id === "yaolmasa" ? 0 : ok(X), y = dalga2(X);
    binici(c, 800, y, 100, f, { oks, en: 1.2, boy: .92, eg: Math.cos(X * .0044) * .2, s: .92, duygu: yok > .4 ? "uzgun" : f.id === "yaolmasa" && p < .5 ? "normal" : f.id === "vucgir" ? (p > .3 && p < .7 ? "saskin" : "normal") : "mutlu", sol: f.id === "vucgir" && p > .3 && p < .7 ? [-46, -112] : undefined, sag: f.id === "vucgir" && p > .3 && p < .7 ? [46, -112] : f.id === "vucgir" && p > .72 ? [78, -112 + Math.sin(T * 7) * 8] : undefined });
    kenar(c, .45); 
    if (yok > 0) { c.save(); c.globalAlpha = yok; c.fillStyle = "rgba(14,18,46,.84)"; yuvarlak(c, 440, 44, 720, 92, 46); c.fill(); yazi(c, "Ya akciğerlere uğramasaydık?", 800, 92, { b: 42, rk: ALT, golge: false }); c.restore(); }
    else { rozet(c, "Vücuttaki kılcal damar", 40, 36, { nokta: "#c77dff" }); mini(c, T, "bv", f.id === "vucgir" ? ara(.05, .35, p) : ara(.35, .85, p)); if (f.id === "vucgir") { const wx = Math.round((1000 + kx - 161) / 322) * 322 + 161; yaziEtiket(c, "hücreler", wx - kx, 224 + Math.sin(wx * .0044) * 46 + 78, pen(p, .72, .78)); } }
    if (f.id === "vucgaz") aciklama(c, [["oksijen", OKS], ["besin", BES], ["karbon dioksit ve öteki atıklar", CO2]], pen(p, .05, .12) * (1 - pen(p, .93, .99)));
    if (f.id === "vucgir") perde(c, 1 - pen(f.tl, 0, .55), "255,236,230"); if (f.id === "yaolmasa") perde(c, gir(pen(p, .94, 1)), "20,24,60");
  }
  function yaziEtiket(c, m, x, y, al) { if (al > 0) { c.save(); c.globalAlpha = al; c.font = `800 38px ${A.FONT}`; const w = c.measureText(m).width + 44; c.fillStyle = "rgba(14,18,46,.84)"; yuvarlak(c, x - w / 2, y - 32, w, 64, 32); c.fill(); yazi(c, m, x, y + 2, { b: 38, golge: false }); c.restore(); } }

  // ---------- 6. Harita sahneleri
  function haritaSahne(c, f) {
    const { T, p, id } = f; let k = 1, b = 1, q = null, ad = null, al = 1;
    if (id === "kucuk") { k = yum(pen(p, .08, .68)); b = 0; q = turda("k", k); ad = "KÜÇÜK KAN DOLAŞIMI"; al = pen(p, .7, .8); }
    if (id === "buyuk") { b = yum(pen(p, .08, .66)); q = turda("b", b); ad = "BÜYÜK KAN DOLAŞIMI"; al = pen(p, .66, .76); }
    if (id === "ikisi") { const u = (p * 2) % 2; q = u < 1 ? turda("k", yum(u)) : turda("b", yum(Math.min(1, u - 1))); }
    harita(c, T, { k, b, akis: id === "kucuk" || id === "buyuk" ? 0 : 1, adlar: 1, yanlar: f.soru ? 0 : 1 });
    if (id === "kucuk" || id === "buyuk") { if (id === "buyuk") for (let i = 0; i < 6; i++) { const r = turda("k", (i / 6 + T * .05) % 1); alyuvar(c, r.p[0], r.p[1], 11, { oks: r.oks, yat: .7, al: .8 }); } }
    if (q) { c.save(); const g = c.createRadialGradient(q.p[0], q.p[1], 6, q.p[0], q.p[1], 90); g.addColorStop(0, "rgba(255,209,102,.7)"); g.addColorStop(1, "rgba(255,209,102,0)"); c.fillStyle = g; c.fillRect(q.p[0] - 90, q.p[1] - 90, 180, 180); alyuvar(c, q.p[0], q.p[1], 40, { oks: q.oks, yat: .5 }); kuark(c, q.p[0], q.p[1] + 6, { s: .46, bin: true, T, duygu: "mutlu" }); c.restore(); }
    if (ad && al > 0) { const [l1, l2] = [ad.split(" ")[0], ad.split(" ").slice(1).join(" ")], y = id === "kucuk" ? 250 : 640; yazi(c, l1, 60, y, { b: 62, hiza: "left", rk: ALT, al, kalin: 800 }); yazi(c, l2, 60, y + 62, { b: 40, hiza: "left", rk: ALT, al, kalin: 800 }); }
    if (id === "son") {
      const a1 = pen(p, .1, .18), a2 = pen(p, .42, .5), y0 = [[120, "KÜÇÜK", "kalp → akciğerler → kalp", a1], [690, "BÜYÜK", "kalp → vücut → kalp", a2]];
      y0.forEach(([y, m, t, a]) => { c.save(); c.globalAlpha = a; c.fillStyle = "rgba(14,18,46,.86)"; yuvarlak(c, 34, y, 456, 138, 26); c.fill(); c.lineWidth = 4; c.strokeStyle = ALT; c.stroke(); yazi(c, m, 64, y + 44, { b: 42, hiza: "left", rk: ALT, golge: false, kalin: 800 }); yazi(c, t, 64, y + 96, { b: 33, hiza: "left", golge: false }); c.restore(); });
      kuark(c, 1370, 850, { s: 1.75, T, kon: f.konusuyor, duygu: p > .75 ? "mutlu" : "normal", sag: p > .72 ? [84, -128 + Math.sin(T * 9) * 14] : undefined, sol: p < .72 ? [-84, p < .4 ? -120 : -60] : undefined, bak: [-.8, p < .4 ? -.8 : .2] });
    } else if (id !== "ikisi" && !f.soru) kuark(c, 1390, 850, { s: 1.35, T, kon: f.konusuyor, sol: [-84, -100], bak: [-.8, -.3] });
    else if (id === "ikisi") kuark(c, 1390, 850, { s: 1.35, T, kon: f.konusuyor, duygu: "mutlu", bak: [-.7, -.2] });
    if (f.soru) { const w = .5 + .5 * Math.sin(T * 3.2); c.lineWidth = 7; [[518, 24, 564, 320], [506, 586, 588, 300]].forEach(q2 => { c.strokeStyle = `rgba(255,209,102,${.45 + .5 * w})`; c.setLineDash([26, 18]); yuvarlak(c, ...q2, 40); c.stroke(); c.setLineDash([]); }); }
    perde(c, 1 - pen(f.tl, 0, .5) - (f.soru || id === "son" || id === "ikisi" ? 1 : 0), "20,24,60"); if (id === "kucuk") perde(c, gir(pen(p, .95, 1)), "255,190,180");
  }

  const SAHNE = { giris, dalis: giris, sag: (c, f) => kalpIci(c, f, 0), firla: (c, f) => kalpIci(c, f, 0), atark: damar, akcgir: akciger, akcgaz: akciger, dur1: akciger, topk: damar, kucuk: haritaSahne, sol: (c, f) => kalpIci(c, f, 1), dur2: (c, f) => kalpIci(c, f, 1),
    atarb: damar, vucgir: vucut, vucgaz: vucut, yaolmasa: vucut, topb: damar, buyuk: haritaSahne, ikisi: haritaSahne, dur3: haritaSahne, son: haritaSahne };
  const GUR = { giris: .13, dalis: .2, sag: .2, firla: .26, atark: .14, sol: .2, atarb: .14 };
  return { ciz: (c, f) => { c.save(); SAHNE[f.id](c, f); c.restore(); }, kalpSesi: id => GUR[id] || .05,
    basla: id => { if (["dalis", "firla", "atark", "atarb", "topk", "topb", "vucgir"].includes(id)) EF.ruzgar(); if (["akcgaz", "vucgaz"].includes(id)) [1.2, 1.7, 2.3, 3.1, 3.6].forEach(s => setTimeout(() => EF.damla(), s * 1000)); } };
});
