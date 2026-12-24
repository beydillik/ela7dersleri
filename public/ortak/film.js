/* Sitede çizilen film (25 Aralık 2026): MP4 değil; her kare canvas'a çizilir, robotun sesiyle ilerler, duraklarda soru sorar.
   Film = public/<kod>/film/<konu>.json (cümleler ve sorular) + public/<kod>/film/<konu>.js (çizim: ELA_FILM.kaydet("<kod>/<konu>", A => ({ ciz(c, f) }))).
   f: { id, i, p (cümle içinde 0–1), tl (cümle başından sn), T (film saati sn), soru, sonuc, konusuyor, az (hareket azaltma) }.
   Zaman sese bağlıdır: p, cümlenin tahmini süresiyle ilerler; ses uzarsa p 1'de bekler, T akmaya devam eder (sahne donmaz). Ayrıntı docs/film.md */
(() => {
  "use strict";
  const W = 1600, H = 900, TAU = Math.PI * 2;
  const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ara = (a, b, t) => a + (b - a) * t;
  const yum = t => { t = kis(t); return t * t * (3 - 2 * t); }, cik = t => 1 - Math.pow(1 - kis(t), 3), gir = t => Math.pow(kis(t), 3);
  const pen = (t, a, b) => kis((t - a) / (b - a)), rast = (i, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
  const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const bellek = new Map();
  const renk = (a, b, t, al = 1) => { t = Math.round(kis(t) * 64) / 64; const k = a + b + t + "|" + al; let v = bellek.get(k);
    if (!v) { const x = hx(a), y = hx(b); v = `rgba(${x.map((n, i) => Math.round(ara(n, y[i], t))).join(",")},${al})`; if (bellek.size > 4000) bellek.clear(); bellek.set(k, v); } return v; };
  // kalp atışı: 0–1; periyot 1 sn (lup-dup)
  const ATIM = 1.0;
  const atis = T => { const x = (T % ATIM) / ATIM; const g = (m, s) => Math.exp(-((x - m) * (x - m)) / (2 * s * s)); return kis(g(.12, .05) + .45 * g(.34, .05)); };
  const tuval = (w, h, fn) => { const k = document.createElement("canvas"); k.width = w; k.height = h; fn(k.getContext("2d"), w, h); return k; };
  const FONT = '"Baloo 2", "Lexend", "Nunito", system-ui, sans-serif';

  // ---- Alyuvar (ortası çukur disk). Yüz resmi bir kez hazırlanır; renk oksijene göre mavi ↔ kırmızı karışır.
  let DISK = null;
  const PAL = { mavi: { ust: "#9db4ff", orta: "#4c68cf", koyu: "#27398f", cukur: "#2c419c", kenar: "#1c2a70" }, kirmizi: { ust: "#ff9d8f", orta: "#e23b45", koyu: "#94142a", cukur: "#a81a30", kenar: "#6d0d20" } };
  function diskler() {
    if (DISK) return DISK;
    const yap = P => tuval(320, 320, c => {
      const m = 160, r = 150; let g = c.createRadialGradient(m - 40, m - 60, 20, m, m, r);
      g.addColorStop(0, P.ust); g.addColorStop(.45, P.orta); g.addColorStop(1, P.koyu);
      c.fillStyle = g; c.beginPath(); c.arc(m, m, r, 0, TAU); c.fill();
      g = c.createRadialGradient(m + 14, m + 20, 6, m, m, 92); g.addColorStop(0, P.koyu); g.addColorStop(.55, P.cukur); g.addColorStop(1, "rgba(0,0,0,0)");
      c.globalAlpha = .85; c.fillStyle = g; c.beginPath(); c.arc(m, m, 96, 0, TAU); c.fill(); c.globalAlpha = 1;
      c.lineWidth = 7; c.strokeStyle = "rgba(255,255,255,.28)"; c.beginPath(); c.arc(m, m, r - 9, Math.PI * 1.02, Math.PI * 1.62); c.stroke();
      c.lineWidth = 4; c.strokeStyle = "rgba(255,255,255,.22)"; c.beginPath(); c.arc(m, m, 78, Math.PI * .08, Math.PI * .5); c.stroke();
    });
    return (DISK = { mavi: yap(PAL.mavi), kirmizi: yap(PAL.kirmizi) });
  }
  // o: oks 0–1, yat (yassılık: 1 karşıdan, .3 yandan), don (açı), en / boy (sıkışma), al (saydamlık)
  function alyuvar(c, x, y, r, o = {}) {
    const D = diskler(), { oks = 0, yat = .5, don = 0, en = 1, boy = 1, al = 1 } = o, kal = r * .34 * Math.sqrt(1 - yat * yat);
    c.save(); c.translate(x, y); c.rotate(don); c.scale(en, boy); const ga = c.globalAlpha * al; c.globalAlpha = ga;
    c.fillStyle = renk(PAL.mavi.kenar, PAL.kirmizi.kenar, oks);
    c.beginPath(); c.ellipse(0, kal, r, r * yat, 0, 0, Math.PI); c.lineTo(-r, 0); c.ellipse(0, 0, r, r * yat, 0, Math.PI, 0, true); c.fill();
    c.fillStyle = renk(PAL.mavi.orta, PAL.kirmizi.orta, oks); c.globalAlpha = ga * .55;
    c.beginPath(); c.ellipse(0, kal * .55, r * .985, r * yat, 0, 0, Math.PI); c.ellipse(0, 0, r * .985, r * yat, 0, Math.PI, 0, true); c.fill(); c.globalAlpha = ga;
    if (oks < 1) c.drawImage(D.mavi, -r * 1.067, -r * yat * 1.067, r * 2.133, r * yat * 2.133);
    if (oks > 0) { c.globalAlpha = ga * oks; c.drawImage(D.kirmizi, -r * 1.067, -r * yat * 1.067, r * 2.133, r * yat * 2.133); }
    c.restore();
  }
  const yuvarlak = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };

  // ---- Kuark: (x, y) oturduğu / bastığı nokta. o: s ölçek, eg eğim, bin (alyuvara binmiş), kon (konuşuyor), duygu ("mutlu" | "saskin" | "uzgun" | "normal"),
  //      sol / sag: el yeri [x, y] (gövdeye göre), bak [-1..1, -1..1]
  function kuark(c, x, y, o = {}) {
    const { s = 1, eg = 0, bin = false, kon = false, duygu = "normal", T = 0, bak = [0, 0] } = o, zip = Math.sin(T * 2.2) * 2;
    c.save(); c.translate(x, y); c.rotate(eg); c.scale(s, s); c.lineCap = "round"; c.lineJoin = "round";
    const g0 = c.createRadialGradient(0, -90, 10, 0, -90, 150); g0.addColorStop(0, "rgba(255,170,90,.34)"); g0.addColorStop(1, "rgba(255,150,60,0)"); c.fillStyle = g0; c.fillRect(-150, -240, 300, 300);
    // bacaklar
    const bacak = yon => { c.strokeStyle = "#1b2340"; c.lineWidth = 15; c.beginPath(); c.moveTo(yon * 13, -34);
      if (bin) { c.quadraticCurveTo(yon * 46, -30, yon * 50, -2); } else c.lineTo(yon * 15, -8); c.stroke();
      c.fillStyle = "#ff7a33"; c.beginPath(); c.ellipse(yon * (bin ? 54 : 19), bin ? 5 : -4, 15, 9, bin ? yon * .3 : 0, 0, TAU); c.fill(); };
    bacak(-1); bacak(1);
    c.translate(0, zip * .6);
    const halka = on => { c.strokeStyle = "#f2c14e"; c.lineWidth = 5; c.beginPath(); c.ellipse(0, -62, 74, 20, -.26, on ? 0 : Math.PI, on ? Math.PI : TAU); c.stroke(); };
    halka(false);
    // gövde
    let g = c.createLinearGradient(-30, -80, 30, -28); g.addColorStop(0, "#ff9a5a"); g.addColorStop(1, "#e85d1c"); c.fillStyle = g; yuvarlak(c, -30, -82, 60, 56, 20); c.fill();
    c.fillStyle = "#1b2340"; c.beginPath(); c.arc(0, -54, 12, 0, TAU); c.fill();
    const pr = .6 + .4 * atis(T); c.fillStyle = `rgba(255,209,102,${pr})`; c.beginPath(); c.arc(0, -54, 7.5, 0, TAU); c.fill();
    // kollar
    const kol = (yon, el) => { const e = el || [yon * 52, -46 + zip]; c.strokeStyle = "#1b2340"; c.lineWidth = 12; c.beginPath(); c.moveTo(yon * 27, -70);
      c.quadraticCurveTo(yon * 27 + (e[0] - yon * 27) * .5 + yon * 9, (-70 + e[1]) / 2 + 12, e[0], e[1]); c.stroke();
      c.fillStyle = "#f5f6fa"; c.beginPath(); c.arc(e[0], e[1], 10.5, 0, TAU); c.fill(); };
    kol(-1, o.sol); kol(1, o.sag); halka(true);
    // baş
    c.translate(0, -84 + zip * .5); c.rotate(Math.sin(T * 1.3) * .035 + bak[0] * .05);
    c.strokeStyle = "#1b2340"; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -76); c.quadraticCurveTo(Math.sin(T * 3) * 5, -92, Math.sin(T * 3) * 9, -103); c.stroke();
    c.fillStyle = "#f2c14e"; c.beginPath(); c.arc(Math.sin(T * 3) * 9, -106, 9, 0, TAU); c.fill();
    c.fillStyle = "#ff7a33"; yuvarlak(c, -62, -52, 16, 30, 8); c.fill(); yuvarlak(c, 46, -52, 16, 30, 8); c.fill();
    g = c.createLinearGradient(-40, -78, 30, 4); g.addColorStop(0, "#ffffff"); g.addColorStop(1, "#c8d1e8"); c.fillStyle = g; yuvarlak(c, -53, -78, 106, 80, 30); c.fill();
    g = c.createLinearGradient(0, -66, 0, -24); g.addColorStop(0, "#0f1630"); g.addColorStop(1, "#26315c"); c.fillStyle = g; yuvarlak(c, -42, -66, 84, 42, 20); c.fill();
    c.fillStyle = "rgba(255,255,255,.13)"; c.beginPath(); c.ellipse(-20, -57, 16, 5, -.25, 0, TAU); c.fill();
    const kirp = (T % 3.7) < .13 ? .12 : 1, bx = bak[0] * 6, by = bak[1] * 4;
    c.fillStyle = "#8ee3d6"; c.strokeStyle = "#8ee3d6"; c.lineWidth = 6;
    [-17, 17].forEach(ex => { c.beginPath();
      if (duygu === "mutlu" && kirp === 1) { c.arc(ex + bx, -41 + by, 8, Math.PI * 1.08, Math.PI * 1.92); c.stroke(); }
      else { c.ellipse(ex + bx, -45 + by, duygu === "saskin" ? 9.5 : 7.5, (duygu === "saskin" ? 11 : duygu === "uzgun" ? 6 : 9) * kirp, 0, 0, TAU); c.fill(); } });
    if (duygu === "uzgun") { c.lineWidth = 4; c.beginPath(); c.moveTo(-26, -56); c.lineTo(-12, -60); c.moveTo(26, -56); c.lineTo(12, -60); c.stroke(); }
    const ac = kon ? Math.abs(Math.sin(T * 10.5) * Math.sin(T * 6.7 + 1)) : 0;
    c.strokeStyle = "#1b2340"; c.fillStyle = "#1b2340"; c.lineWidth = 4.5; c.beginPath();
    if (duygu === "saskin") { c.ellipse(0, -12, 6, 5 + ac * 4, 0, 0, TAU); c.fill(); }
    else if (ac > .12) { c.ellipse(0, -12, 11, 2.5 + ac * 6.5, 0, 0, TAU); c.fill(); }
    else if (duygu === "uzgun") { c.arc(0, -4, 9, Math.PI * 1.2, Math.PI * 1.8); c.stroke(); }
    else { c.arc(0, -19, 12, Math.PI * .18, Math.PI * .82); c.stroke(); }
    c.restore();
  }

  // ---- Damar içi (tünel). o: T, akis (geçen halka sayısı; artınca robot bize doğru gelir), yakin, orta, uzak, isik (renk), kiv (kıvrım), nabiz 0–1
  function tunel(c, o) {
    const { T, akis = T * 3, yakin, orta, uzak, isik, kiv = 1, nabiz = 0 } = o, N = 32, R = 1200 * (1 + .04 * nabiz), fr = akis - Math.floor(akis), tam = Math.floor(akis);
    const mer = tunelMerkez(T, kiv);
    c.fillStyle = yakin; c.fillRect(0, 0, W, H);
    for (let j = 0; j < N; j++) {
      const z = 1.02 + Math.pow((j + fr) / N, 1.75) * 17, n = j - tam, t = kis(Math.log(z) / Math.log(18)), kat = .5 + .5 * Math.sin(n * 1.25), [mx, my] = mer(z), r = R / z;
      c.beginPath(); for (let k = 0; k <= 64; k++) { const a = k / 64 * TAU, rr = r * (1 + .02 * Math.sin(a * 5 + n * .35) + .012 * Math.sin(a * 8 - n * .5)), x = mx + Math.cos(a) * rr, y = my + Math.sin(a) * rr * .95; k ? c.lineTo(x, y) : c.moveTo(x, y); }
      // renk: yakın (parlak doku) → orta → uzak (karanlık) → en dipte ışık
      const rk = t < .5 ? renk(yakin, orta, t * 2 + (kat - .5) * .34) : t < .86 ? renk(orta, uzak, (t - .5) / .36 + (kat - .5) * .2) : renk(uzak, isik, (t - .86) / .14 * .8);
      c.fillStyle = rk; c.fill(); c.lineWidth = 16 / z; c.strokeStyle = `rgba(255,255,255,${.03 + .09 * kat * (1 - t)})`; c.stroke();
    }
    const gg = c.createLinearGradient(300, 0, 1100, H); gg.addColorStop(0, "rgba(255,255,255,.14)"); gg.addColorStop(.45, "rgba(255,255,255,0)"); gg.addColorStop(1, "rgba(0,0,25,.3)"); c.fillStyle = gg; c.fillRect(0, 0, W, H);   // ışık: sol üstten
    const [ux, uy] = mer(18), g = c.createRadialGradient(ux, uy, 4, ux, uy, 420); g.addColorStop(0, isik + "ee"); g.addColorStop(.16, isik + "77"); g.addColorStop(1, isik + "00"); c.fillStyle = g; c.fillRect(0, 0, W, H);
    return mer;
  }
  const tunelMerkez = (T, kiv = 1) => { const ax = Math.sin(T * .42) * 330 * kiv, ay = Math.cos(T * .31) * 150 * kiv - 60; return z => { const t = 1 - 1 / z; return [W / 2 + ax * t * t, H / 2 + ay * t * t]; }; };
  // tünelde akan hücreler (uzak → yakın). hizh: robota göre hız
  function tunelHucre(c, o) {
    const { T, mer, oks = 0, n = 46, hizh = .5, tohum = 1 } = o, L = [];
    for (let i = 0; i < n; i++) { const f = (rast(i, tohum) + T * hizh * (.6 + rast(i, 7) * .8) * .13) % 1, z = 1.25 + 12 * Math.pow(1 - f, 1.6); L.push([z, i, f]); }
    L.sort((a, b) => b[0] - a[0]);
    for (const [z, i, f] of L) { const [mx, my] = mer(z), a = rast(i, 3) * TAU + T * .12, ro = (.3 + rast(i, 5) * .5) * 1000 / z;
      const x = mx + Math.cos(a) * ro, y = my + Math.sin(a) * ro * .8, r = 105 / z * (.8 + rast(i, 9) * .5);
      if (x < -r || x > W + r || y < -r || y > H + r) continue;
      alyuvar(c, x, y, r, { oks, yat: .35 + .6 * Math.abs(Math.sin(T * .7 + i)), don: rast(i, 11) * TAU + T * (rast(i, 13) - .5), al: kis(f * 3.2, 0, 1) * (z < 1.7 ? kis((z - 1.25) / .45) * .8 : .95) }); }
  }
  function toz(c, T, n, rk, hiz = 30, al = .5) { c.fillStyle = rk; for (let i = 0; i < n; i++) { const x = (rast(i, 21) * W + T * hiz * (.3 + rast(i, 22))) % W, y = (rast(i, 23) * H + Math.sin(T * .6 + i) * 18) % H; c.globalAlpha = al * (.3 + .7 * Math.abs(Math.sin(T * .8 + i * 1.7))); c.beginPath(); c.arc(x, y, 1.5 + rast(i, 24) * 3, 0, TAU); c.fill(); } c.globalAlpha = 1; }
  function kenar(c, al = .55, rk = "10,12,34") { const g = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, W * .62); g.addColorStop(0, `rgba(${rk},0)`); g.addColorStop(1, `rgba(${rk},${al})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
  function yazi(c, m, x, y, o = {}) { const { b = 40, rk = "#fff", hiza = "center", kalin = 700, golge = true, al = 1 } = o; c.save(); c.globalAlpha *= al; c.font = `${kalin} ${b}px ${FONT}`; c.textAlign = hiza; c.textBaseline = "middle";
    if (golge) { c.lineJoin = "round"; c.lineWidth = b * .2; c.strokeStyle = "rgba(12,16,40,.72)"; c.strokeText(m, x, y); } c.fillStyle = rk; c.fillText(m, x, y); c.restore(); }
  function rozet(c, m, x, y, o = {}) { const { b = 36, zemin = "rgba(18,24,56,.82)", rk = "#fff", al = 1, nokta } = o; if (al <= 0) return; c.save(); c.globalAlpha *= al; c.font = `800 ${b}px ${FONT}`; const w = c.measureText(m).width + b * (nokta ? 2.1 : 1.3), h = b * 1.72;
    c.fillStyle = zemin; yuvarlak(c, x, y, w, h, h / 2); c.fill(); if (nokta) { c.fillStyle = nokta; c.beginPath(); c.arc(x + b * .85, y + h / 2, b * .3, 0, TAU); c.fill(); }
    c.fillStyle = rk; c.textAlign = "left"; c.textBaseline = "middle"; c.fillText(m, x + b * (nokta ? 1.42 : .65), y + h / 2 + 2); c.restore(); return w; }
  function perde(c, al, rk = "255,240,235") { if (al > 0) { c.fillStyle = `rgba(${rk},${kis(al)})`; c.fillRect(0, 0, W, H); } }
  function hizCizgi(c, T, al, rk = "255,255,255") { if (al <= 0) return; c.save(); c.translate(W / 2, H / 2); c.lineCap = "round"; for (let i = 0; i < 44; i++) { const a = rast(i, 31) * TAU, f = (rast(i, 32) + T * 1.9) % 1, r1 = 260 + f * 800, u = 60 + f * 220; c.strokeStyle = `rgba(${rk},${al * f * .55})`; c.lineWidth = 2 + f * 5; c.beginPath(); c.moveTo(Math.cos(a) * r1, Math.sin(a) * r1); c.lineTo(Math.cos(a) * (r1 + u), Math.sin(a) * (r1 + u)); c.stroke(); } c.restore(); }
  // Bezier yolu: [[x,y]×4]… → uzunluğa göre eşit aralıklı nokta dizisi
  function yol(parcalar) { const P = []; parcalar.forEach(([a, b, d, e], i) => { for (let k = i ? 1 : 0; k <= 60; k++) { const t = k / 60, u = 1 - t; P.push([0, 1].map(n => u * u * u * a[n] + 3 * u * u * t * b[n] + 3 * u * t * t * d[n] + t * t * t * e[n])); } });
    const U = [0]; for (let i = 1; i < P.length; i++) U.push(U[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const top = U[U.length - 1];
    return { P, top, nokta(f) { const h = kis(f) * top; let i = 1; while (i < U.length - 1 && U[i] < h) i++; const t = (h - U[i - 1]) / ((U[i] - U[i - 1]) || 1); return [ara(P[i - 1][0], P[i][0], t), ara(P[i - 1][1], P[i][1], t)]; },
      ciz(c, a = 0, b = 1) { c.beginPath(); const n = Math.max(2, Math.ceil((b - a) * 90)); for (let k = 0; k <= n; k++) { const q = this.nokta(ara(a, b, k / n)); k ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); } } }; }

  // ---- Ses efektleri (tarayıcıda üretilir; dosya yok): kalp atışı, geçiş, damla
  const EF = { ac: null, acik: true,
    hazir() { if (EF.ac || !EF.acik) return; try { const K = window.AudioContext || window.webkitAudioContext; EF.ac = K ? new K() : null; } catch (e) { EF.ac = null; } },
    ton(f1, f2, su, guc, tur = "sine", gec = 0) { const a = EF.ac; if (!a || !EF.acik || a.state !== "running") return; const t = a.currentTime + gec, o = a.createOscillator(), g = a.createGain(); o.type = tur; o.frequency.setValueAtTime(f1, t); o.frequency.exponentialRampToValueAtTime(f2, t + su); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(guc, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + su); o.connect(g).connect(a.destination); o.start(t); o.stop(t + su + .05); },
    kalp(guc = .16) { EF.ton(72, 42, .16, guc); EF.ton(60, 38, .13, guc * .6, "sine", .22); },
    damla() { EF.ton(520, 980, .12, .035); },
    ruzgar() { const a = EF.ac; if (!a || !EF.acik || a.state !== "running") return; const su = .8, b = a.createBuffer(1, a.sampleRate * su, a.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; const s = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(), t = a.currentTime; s.buffer = b; f.type = "bandpass"; f.Q.value = .9; f.frequency.setValueAtTime(260, t); f.frequency.exponentialRampToValueAtTime(1500, t + su * .6); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.09, t + su * .45); g.gain.exponentialRampToValueAtTime(.0001, t + su); s.connect(f).connect(g).connect(a.destination); s.start(); } };

  const A = { W, H, TAU, kis, ara, yum, cik, gir, pen, rast, renk, atis, ATIM, tuval, alyuvar, kuark, tunel, tunelMerkez, tunelHucre, toz, kenar, yazi, rozet, perde, hizCizgi, yol, yuvarlak, EF, FONT };
  const KAYITLI = {};
  const esc = s => String(s).replace(/[&<>"]/g, m => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[m]);

  // Oynatıcı. o: { veri (json), ad ("fen1/u3k3"), ses {konus, dur, au()}, geri(q, durum), alt {oku, yaz}, oto, onSoru(no, sonuc), onBitti({sure}) }
  function oynat(box, o) {
    const V = o.veri, L = V.adimlar, F = KAYITLI[o.ad](A), az = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let alt = o.alt.oku(), i = 0, p = 0, tl = 0, T = 0, durum = "bekle", calis = 0, raf = 0, son = 0, sure = 6, sesBitti = false, kon = false, oran = 1, s0 = 0, atimNo = -1, cevap = null, gecen = 0, bitti = false;
    box.innerHTML = `<div class="film"><div class="film-kare"><canvas role="img" aria-label="Film: ${esc(V.baslik)}"></canvas>
        <div class="film-soru" hidden></div><div class="film-alt" hidden></div>
        <button type="button" class="iz-baslat" data-f="baslat">▶<span>Filmi başlat</span></button></div>
      <div class="film-cizgi" role="group" aria-label="Filmin bölümleri">${L.map((a, k) => `<button type="button" data-fk="${k}" class="${a.sor ? "dur" : ""}" style="flex:${a.sor ? .45 : (a.en || 6)}" aria-label="${a.sor ? "Soru" : "Sahne"} ${k + 1}"></button>`).join("")}</div>
      <div class="iz-kontrol"><button type="button" class="btn ghost" data-f="dur" disabled>⏸ Duraklat</button><button type="button" class="btn ghost" data-f="bas" disabled>↺ Baştan</button>
        <button type="button" class="btn ghost" data-f="alt" aria-pressed="${alt}">💬 Alt yazı: ${alt ? "açık" : "kapalı"}</button>${document.fullscreenEnabled ? `<button type="button" class="btn ghost" data-f="tam">⛶ Tam ekran</button>` : ""}</div></div>`;
    const $ = s => box.querySelector(s), kok = $(".film"), kare = $(".film-kare"), cv = $("canvas"), c = cv.getContext("2d", { alpha: false }), sorK = $(".film-soru"), altK = $(".film-alt");
    const olcek = () => { const g = Math.min(1600, Math.round((kare.clientWidth || 800) * Math.min(1.5, devicePixelRatio || 1))); if (Math.abs(cv.width - g) > 2) { cv.width = g; cv.height = Math.round(g * 9 / 16); } };
    const ciz = () => { olcek(); c.setTransform(cv.width / W, 0, 0, cv.width / W, 0, 0); c.globalAlpha = 1;
      const a = L[i]; F.ciz(c, { id: a.id, i, p, tl, T, soru: !!a.sor, sonuc: cevap, konusuyor: kon, az }); };
    const cizgi = () => box.querySelectorAll("[data-fk]").forEach((b, k) => { b.classList.toggle("gecti", k < i || bitti); b.classList.toggle("simdi", k === i && !bitti); b.style.setProperty("--p", k === i ? p : 0); });
    const tahmin = s => Math.max(2.2, s.split(/\s+/).length * .43 + .3);
    function dongu(now) {
      if (!box.isConnected) return kapat();
      const dt = Math.min(.05, (now - son) / 1000 || 0); son = now; T += dt; tl += dt; gecen += dt;
      const a = L[i];
      if (a.s) { p = Math.min(1, p + dt / sure); if (p >= 1 && sesBitti) { git(i + 1); if (durum !== "oynuyor") return; } }
      const n = Math.floor(T / ATIM); if (n !== atimNo) { atimNo = n; const g = F.kalpSesi ? F.kalpSesi(a.id) : .1; if (g > 0 && !a.sor) EF.kalp(g); }
      ciz(); const cz = box.querySelector(".simdi"); if (cz) cz.style.setProperty("--p", p);
      raf = requestAnimationFrame(dongu);
    }
    const ok = () => { cancelAnimationFrame(raf); son = performance.now(); raf = requestAnimationFrame(dongu); };
    function git(k) {
      if (k >= L.length) return bitir();
      i = k; p = 0; tl = 0; cevap = null; sesBitti = false; kon = false; bitti = false; sorK.hidden = true; cizgi();
      const a = L[i], no = ++calis;
      if (F.basla) F.basla(a.id);
      if (a.sor) { altK.hidden = true; return sor(a.sor, no); }
      const th = tahmin(a.s); sure = Math.max(a.en || 0, th * oran); s0 = performance.now(); kon = true;
      altK.textContent = a.s; altK.hidden = !alt;
      o.ses.konus(a.s, { sessiz: () => { if (no === calis) { altK.hidden = false; kon = false; } },
        basladi: () => { if (no !== calis) return; s0 = performance.now(); const au = o.ses.au && o.ses.au(); if (au && !au.paused && isFinite(au.duration)) sure = Math.max(a.en || 0, au.duration / au.playbackRate + .2); },
        bitti: s => { if (no !== calis) return; sesBitti = true; kon = false; if (s) oran = A.kis(oran * .5 + .5 * ((performance.now() - s0) / 1000 / th), .6, 1.6); } });
    }
    function sor(q, no) {
      let yanlis = 0, tamam = false; const soruNo = L.slice(0, i + 1).filter(a => a.sor).length;
      sorK.hidden = false; sorK.className = "film-soru" + (q.dokun ? " dokunmali" : "");
      sorK.innerHTML = `${q.dokun ? q.dokun.map((d, k) => `<button type="button" class="film-dokun" data-fs="${k}" aria-label="${esc(d.ad)}" style="left:${d.x}%;top:${d.y}%;width:${d.w}%;height:${d.h}%"></button>`).join("") : ""}
        <div class="film-panel"><p class="film-s">${esc(q.soru)}</p>${q.dokun ? "" : `<div class="film-sec">${q.secenekler.map((s, k) => `<button type="button" data-fs="${k}">${esc(s)}</button>`).join("")}</div>`}<div class="film-geri" aria-live="polite"></div></div>`;
      o.ses.konus(q.soru, {});
      const g = sorK.querySelector(".film-geri");
      sorK.querySelectorAll("[data-fs]").forEach(b => b.onclick = () => {
        if (tamam || no !== calis) return; const dogru = +b.dataset.fs === q.dogru; let m, r = null;
        if (dogru) { tamam = true; r = yanlis ? 2 : 1; m = o.geri(q, yanlis ? "dogru-ipucu" : "dogru"); b.classList.add("dogru"); cevap = r; }
        else if (++yanlis === 1) { m = o.geri(q, "yanlis"); b.classList.add("yanlis"); if (!q.dokun) b.disabled = true; else setTimeout(() => b.classList.remove("yanlis"), 1200); }
        else { tamam = true; r = 0; m = o.geri(q, "dogrusu"); b.classList.add("yanlis"); sorK.querySelector(`[data-fs="${q.dogru}"]`).classList.add("dogru"); cevap = 0; }
        g.innerHTML = `<p class="${dogru ? "ok" : "no"}">${dogru ? "✓ " : ""}${esc(m)}</p>`;
        if (tamam) { o.onSoru && o.onSoru(soruNo, r); const ile = document.createElement("button"); ile.type = "button"; ile.className = "film-ileri"; ile.textContent = "Devam ▶"; ile.onclick = () => { if (no === calis) git(i + 1); }; g.appendChild(ile); ile.focus({ preventScroll: true }); }
        o.ses.konus(m, { bitti: s => { if (tamam && no === calis && s) setTimeout(() => { if (no === calis && durum === "oynuyor") git(i + 1); }, 500); } });
      });
    }
    function bitir() { if (durum === "bitti") return; calis++; bitti = true; durum = "bitti"; i = L.length - 1; p = 1; kon = false; cancelAnimationFrame(raf); cizgi(); ciz(); altK.hidden = true; $("[data-f=dur]").disabled = true; o.ses.dur();
      if (document.fullscreenElement === kok) document.exitFullscreen().catch(() => {}); o.onBitti && o.onBitti({ sure: Math.round(gecen) }); }
    function durdur() { if (durum !== "oynuyor") return; durum = "durdu"; calis++; cancelAnimationFrame(raf); o.ses.dur(); kon = false; $("[data-f=dur]").textContent = "▶ Devam et"; }
    function oyna(k) { durum = "oynuyor"; const b = $("[data-f=baslat]"); if (b) b.remove(); EF.hazir(); if (EF.ac && EF.ac.state === "suspended") EF.ac.resume().catch(() => {}); const d = $("[data-f=dur]"); d.disabled = false; d.textContent = "⏸ Duraklat"; $("[data-f=bas]").disabled = false; git(k); ok(); }
    function kapat() { calis++; cancelAnimationFrame(raf); document.removeEventListener("visibilitychange", gizli); removeEventListener("resize", boyut); }
    const gizli = () => { if (!box.isConnected || !box.contains(kok)) return kapat(); if (document.hidden) durdur(); }, boyut = () => { if (!box.contains(kok)) return kapat(); if (durum !== "oynuyor") ciz(); };
    document.addEventListener("visibilitychange", gizli); addEventListener("resize", boyut);
    $("[data-f=baslat]").onclick = () => oyna(0);
    $("[data-f=dur]").onclick = () => durum === "oynuyor" ? durdur() : oyna(i);
    $("[data-f=bas]").onclick = () => oyna(0);
    $("[data-f=alt]").onclick = e => { alt = !alt; o.alt.yaz(alt); e.currentTarget.setAttribute("aria-pressed", alt); e.currentTarget.textContent = `💬 Alt yazı: ${alt ? "açık" : "kapalı"}`; altK.hidden = !alt || !altK.textContent || !!L[i].sor; };
    const tam = $("[data-f=tam]"); if (tam) tam.onclick = () => document.fullscreenElement ? document.exitFullscreen() : kok.requestFullscreen().catch(() => {});
    box.querySelectorAll("[data-fk]").forEach(b => b.onclick = () => oyna(+b.dataset.fk));
    i = 0; p = .55; T = 2.2; tl = 3; olcek(); ciz(); p = 0; T = 0; tl = 0;
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (durum === "bekle" && box.contains(kok)) { p = .55; T = 2.2; tl = 3; ciz(); p = 0; T = 0; tl = 0; } });
    if (o.oto) oyna(0);
    return { kapat, durdur };
  }
  window.ELA_FILM = { kaydet: (ad, fn) => { KAYITLI[ad] = fn; }, var: ad => !!KAYITLI[ad], oynat, A,
    kare(cv, ad, f) { const c = cv.getContext("2d"); c.setTransform(cv.width / W, 0, 0, cv.width / W, 0, 0); (this._f = this._f || {})[ad] = this._f[ad] || KAYITLI[ad](A); this._f[ad].ciz(c, { tl: 3, T: 5, p: .5, ...f }); } };
})();
