/* Ela'nın 7. Sınıf Defteri — ortak motor.
   Her ders klasörü (ör. /fen1/) bu dosyayı yükler; ders ayarlarını ./ders.json'dan,
   konuları ./konular/<id>.json'dan okur. Yeni konu eklemek için bu dosyaya dokunulmaz. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const store = {
    get(k, d = null) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  const lower = s => String(s).toLocaleLowerCase("tr");
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const pick = a => a[Math.floor(Math.random() * a.length)];

  const ICON = {
    ogren: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 5h7a3 3 0 0 1 3 3v11a2 2 0 0 0-2-2H4z"/><path d="M20 5h-4a2 2 0 0 0-2 2"/><path d="M20 5v12h-6"/></svg>',
    bak: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/></svg>',
    tekrar: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 12a8 8 0 0 1 14-5.3L20 9"/><path d="M20 4v5h-5"/><path d="M20 12a8 8 0 0 1-14 5.3L4 15"/><path d="M4 20v-5h5"/></svg>',
    test: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="m9 12 2 2 4-4"/></svg>',
    mik: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    yazdir: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/></svg>',
    okuma: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 5h6a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H3z"/><path d="M21 5h-6a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h7z"/></svg>',
    yavas: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 16h13a3 3 0 0 0 3-3v-1"/><path d="M5 16a6 6 0 0 1 12 0"/><circle cx="20" cy="10" r="2"/><path d="M7 16v2M15 16v2"/></svg>',
    ses: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a8 8 0 0 1 0 11"/></svg>',
    ampul: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/></svg>',
    durak: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 21V4"/><path d="M6 4h11l-2.5 4L17 12H6"/></svg>'
  };

  const PRAISE = {
    first: ["Doğru! Dikkatlice okudun.", "Doğru! Bilgiyi güzel hatırladın.", "Doğru! Acele etmeden düşündün."],
    second: ["Doğru! İpucunu iyi kullandın.", "Doğru! İkinci denemede buldun, pes etmedin.", "Doğru! Bilgi kartını hatırlaman işe yaradı."],
    shown: ["Olsun, şimdi öğrendin. Açıklamayı bir kez daha oku.", "Bunu birlikte öğrendik. Tekrar bölümünde yine karşına çıkacak."]
  };

  // ---------- Sesli okuma ----------
  // İki ses: Türkçe metin Türkçe sesle, {{...}} içindeki İngilizce parçalar ABD İngilizcesi sesle okunur.
  // Ses önceliği: doğal (Natural) sesler önce, eski Windows sesleri (Tolga, Zira) en son.
  const VOICE_PREF = {
    tr: [/emel.*natural/i, /ahmet.*natural/i, /google türkçe/i, /türkçe.*natural/i, /yelda/i, /cem/i, /tolga/i],
    en: [/jenny.*natural/i, /ava.*natural/i, /aria.*natural/i, /emma.*natural/i, /andrew.*natural/i, /google us english/i,
         /us english.*natural/i, /samantha/i, /\bava\b/i, /zira/i, /david/i]
  };
  const EN_RE = /\{\{(.+?)\}\}/g;
  // Matematik ifadelerini Türkçe okunuşa çevirir: -3 → eksi 3, [[3/4]] → 4'te 3, < → küçüktür.
  const BULUNMA = n => { const s = String(n), son = s.replace(/0+$/, "") || "0", z = s.length - son.length, d = +son.slice(-1);
    if (z === 1) return ({ 1: "da", 2: "de", 3: "da", 4: "ta", 5: "de", 6: "ta", 7: "te", 8: "de", 9: "da" })[d] || "da";
    if (z >= 2) return z === 2 ? "de" : "de";
    return ({ 0: "da", 1: "de", 2: "de", 3: "te", 4: "te", 5: "te", 6: "da", 7: "de", 8: "de", 9: "da" })[d]; };
  // Roma rakamlı hükümdar adları: "I. Murad" → "Birinci Murad" (Edge/Piper sesleri yanlış okuyordu; Kemal, 5 Aralık 2026)
  const ROMA_SIRA = { I: "Birinci", II: "İkinci", III: "Üçüncü", IV: "Dördüncü", V: "Beşinci", VI: "Altıncı", VII: "Yedinci", VIII: "Sekizinci", IX: "Dokuzuncu", X: "Onuncu", XI: "On birinci", XII: "On ikinci" };
  const mathSay = s => String(s)
    .replace(/\s*\((?:SB |WB )?s\.\s?\d[^)]*\)/g, "")   // sayfa notu sesli okunmaz (5 Aralık 2026)
    .replace(/(^|[\s("“])(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.(?=\s+[A-ZÇĞİÖŞÜ])/g, (m, o, r) => o + ROMA_SIRA[r])
    .replace(/(\d*),(\d*)\[\[d:(\d+)\]\]/g, (m, a, b, c) => `${a || "0"} virgül ${b ? b + " " : ""}devreden ${c}`).replace(/\[\[d:(\d+)\]\]/g, " devreden $1")
    .replace(/\[\[u:(\d+|n)\]\]/g, " üssü $1")
    .replace(/\[\[(-?)(?:(\d+) )?([-−]?\d+)\/(-?\d+)\]\]/g, (m, sg, w, a, b) => `${sg ? "eksi " : ""}${w ? w + " tam " : ""}${b.replace("-", "eksi ")}'${BULUNMA(b.replace("-", ""))} ${a.replace(/[-−]/, "eksi ")}`)
    .replace(/\|([^|]{1,12})\|/g, "mutlak değer $1")
    .replace(/(^|[\s(=:,;])[-−](\d)/g, "$1eksi $2").replace(/(^|[\s(=:,;])\+(\d)/g, "$1artı $2")
    .replace(/(\d)[\s\u00a0]?°C['’]un\b/g, "$1 derecenin").replace(/(\d)[\s\u00a0]?°C/g, "$1 derece").replace(/(\d)[\s\u00a0]m\b/g, "$1 metre").replace(/\s*→\s*/g, ", ")
    .replace(/\s<\s/g, " küçüktür ").replace(/\s>\s/g, " büyüktür ").replace(/\s=\s/g, " eşittir ")
    .replace(/(\d)\s[-−]\s/g, "$1 eksi ").replace(/(\d|\))\s\+\s/g, "$1 artı ").replace(/\s[×·]\s/g, " çarpı ").replace(/\s÷\s/g, " bölü ");
  // Tarayıcı sesi: cancel() ile hemen ardından speak() bazı tarayıcılarda (Edge doğal sesler, Chrome) yeni cümlenin ilk hecesini yutuyor
  // ("Doğru" → "ğru"; Kemal, 6 Aralık 2026). Kesip 150 ms sonra başlatılır; arada yeni istek gelirse eskisi başlamaz.
  let sesSira = 0;
  const sesBaslat = fn => { const n = ++sesSira; speechSynthesis.cancel(); setTimeout(() => { if (n === sesSira) fn(); }, 150); };
  const tts = {
    voice: null, en: null,
    init() {
      if (!("speechSynthesis" in window)) return;
      const best = (list, prefs) => { for (const r of prefs) { const v = list.find(x => r.test(x.name)); if (v) return v; } return list[0] || null; };
      const pickVoice = () => {
        const all = speechSynthesis.getVoices(), L = x => x.lang.replace("_", "-");
        tts.voice = best(all.filter(x => /^tr/i.test(L(x))), VOICE_PREF.tr);
        const us = all.filter(x => /^en-US/i.test(L(x)));
        tts.en = best(us.length ? us : all.filter(x => /^en/i.test(L(x))), VOICE_PREF.en);
        document.body.classList.toggle("no-tts", !tts.voice);
        document.body.classList.toggle("no-tts-en", !tts.en);
        $$(".listen, .rd-ses").forEach(b => b.hidden = !tts.voice);
        $$(".say-en").forEach(b => b.hidden = !tts.en);
      };
      pickVoice();
      speechSynthesis.onvoiceschanged = pickVoice;
    },
    utter(text, v, rate) {
      const u = new SpeechSynthesisUtterance(text);
      u.voice = v; u.lang = v.lang.replace("_", "-"); u.rate = rate; speechSynthesis.speak(u);
      return u;
    },
    // Karışık metni parçalara ayırıp sırayla okur.
    say(text) {
      if (!tts.voice && !tts.en) return;
      sesBaslat(() => String(text).split(EN_RE).forEach((part, i) => {
        const en = i % 2 === 1;
        if (!en) part = mathSay(part);
        part = part.trim(); if (!part || !/[\p{L}\p{N}]/u.test(part)) return;
        const v = en ? (tts.en || tts.voice) : (tts.voice || tts.en);
        tts.utter(part, v, en ? .85 : .95);
      }));
    },
    // Yalnızca İngilizce metin (kelime, örnek cümle). slow: yavaş okuma.
    sayEn(text, slow) {
      if (!tts.en) return;
      sesBaslat(() => tts.utter(String(text).replace(EN_RE, "$1"), tts.en, slow ? .6 : .85));
    },
    stop() { if ("speechSynthesis" in window) { sesSira++; speechSynthesis.cancel(); } }
  };
  const listenBtn = text => `<button class="listen" data-say="${esc(text)}" ${tts.voice ? "" : "hidden"}>${ICON.ses}Dinle</button>`;
  // İngilizce dinleme düğmeleri: normal hız ve yavaş (kaplumbağa)
  const enBtns = (text, big) => `<span class="say-en-row"><button class="say-en${big ? " big" : ""}" data-say-en="${esc(text)}" aria-label="İngilizcesini dinle" ${tts.en ? "" : "hidden"}>${ICON.ses}</button><button class="say-en slow" data-say-en="${esc(text)}" data-slow aria-label="Yavaş dinle" ${tts.en ? "" : "hidden"}>${ICON.yavas}</button></span>`;
  // Matematik: metin içinde [[3/4]], [[-3/4]], [[2 3/4]], [[-2 3/4]] alt alta kesir olarak gösterilir.
  const FR_RE = /\[\[(-?)(?:(\d+) )?([-−]?\d+)\/(-?\d+)\]\]/g;  // [[-9/3]] eksi kesrin önünde, [[−9/3]] (U+2212) payda, [[9/-3]] paydada
  // Devirli ondalık: 0,1[[d:6]] → devreden rakamların üstü çizili (0,16̄); sesli okumada "0 virgül 1 devreden 6".
  const DV_RE = /\[\[d:(\d+)\]\]/g;
  // Üs: 5[[u:4]], ([[2/3]])[[u:5]] → üst simge; sesli okumada "5 üssü 4"; oyunlarda Unicode üst simge (5⁴).
  const US_RE = /\[\[u:(\d+|n)\]\]/g, USTK = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", n: "ⁿ" };
  const fx = h => h.replace(US_RE, '<sup class="us">$1</sup>').replace(DV_RE, '<span class="devir">$1</span>').replace(FR_RE, (m, s, w, a, b) => `<span class="kesir-w">${s ? "−" : ""}${w || ""}<span class="kesir"><span>${a.replace("-", "−")}</span><span>${b.replace("-", "−")}</span></span></span>`);
  // Metin içi {{İngilizce}} parçaları: renkli gösterilir, dokununca okunur.
  const rx = s => fx(esc(s).replace(EN_RE, (m, t) => `<span class="en" lang="en" role="button" tabindex="0" data-say-en="${t}">${t}</span>`));
  const plain = s => String(s ?? "").replace(EN_RE, "$1").replace(US_RE, (m, u) => [...u].map(c => USTK[c]).join("")).replace(DV_RE, (m, d) => d.replace(/\d/g, "$&\u0305")).replace(FR_RE, (m, s_, w, a, b) => `${s_}${w ? w + " " : ""}${a}/${b}`);
  document.addEventListener("click", e => {
    const e1 = e.target.closest("[data-say-en]"); if (e1) { e.stopPropagation(); SES.dur(); tts.sayEn(e1.dataset.sayEn, e1.hasAttribute("data-slow")); return; }
    const b = e.target.closest("[data-say]"); if (b) { SES.dur(); tts.say(b.dataset.say); }
  }, true);

  // ---------- Ses: önceden üretilmiş robot sesi → yoksa tarayıcı sesi → yoksa okuma süresi (İzle 2. tur, 3 Aralık 2026) ----------
  // Ses dosyaları GitHub Action ile OpenRouter'dan bir kez üretilir (araclar/ses/uret.py, .github/workflows/ses.yml).
  // Liste `<kod>/ses/liste.json` = {anahtar, uzanti, dosyalar: {h: 1}}; dosya `<kod>/ses/<h>.<uzanti>`; h = sha1(anahtar + "\n" + metin) ilk 16 hex.
  // Metin ve cümle bölme kuralı araclar/ses/uret.py ile birebir aynı olmalı (sesMetin, sesCumleler, kartCumleler).
  const sesMetin = s => plain(s).replace(/\s+/g, " ").trim();
  const sesCumleler = s => {
    const t = String(s || "").trim().split(/\s+/).filter(Boolean), out = []; let c = [];
    const acik = x => (x.split("{{").length - x.split("}}").length) || (x.split("[[").length - x.split("]]").length);   // {{İngilizce}} ve [[kesir]] içinde bölme
    t.forEach((w, i) => { c.push(w); const n = t[i + 1]; if ((/[.!?…]["”)\]}]*$/.test(w) || /\((?:SB |WB )?s\.\s?\d[^()]*\)$/.test(c.join(" "))) && (!n || /^[A-ZÇĞİÖŞÜÂÎÛ0-9"“({]/.test(n)) && !acik(c.join(" ")) && !/^(X{0,1}(IX|IV|V?I{0,3}))\.$/.test(w) && !/^\(?(s|ss|vb|vs|örn|bkz|yy|Dr|Prof|No|SB|WB)\.$/i.test(w) && !/^\((s|SB|WB)\b/.test(n || "")) { out.push(c.join(" ")); c = []; } });
    if (c.length) out.push(c.join(" "));
    return out;
  };
  const kartCumleler = k => [isEn() ? `{{${k.ad}}}.` : `${k.ad}.`, ...sesCumleler(k.aciklama), ...sesCumleler(k.ek || ""), `Akılda kalsın: ${String(k.akilda || "").trim().replace(/[.!?…]+$/, "")}.`];
  // Dersin tarayıcı sesi (Veli Paneli → Robot sesleri): ayar dersSes[kod] = {hiz, ses: "Ahmet" | "Emel"}; varsayılan Ahmet (Kemal'in ses denemesi).
  // Edge'in doğal sesleri perde (pitch) ayarını yok sayıyor; robotları ücretsiz tarafta ayıran yalnız ses ve hız.
  // Dersin varsayılan tarayıcı sesi: ders.json → bot.tarayiciSes (ör. Sosyal "Emel": Ela Sosyal'e Emel'le başladı; 6 Aralık 2026). Veli seçimi önce gelir.
  const dersSes = (kod = S.ders && S.ders.kod) => ((ayar().dersSes || {})[kod]) || {};
  const dersSesVars = kod => { const d = (S.ders && S.ders.kod === kod) ? S.ders : (typeof VELI !== "undefined" && VELI.dersler[kod]); return (d && d.bot && d.bot.tarayiciSes) || "Ahmet"; };
  const dersSesV = (kod = S.ders && S.ders.kod, secim) => { const ad = secim || dersSes(kod).ses || dersSesVars(kod);
    return ("speechSynthesis" in window && speechSynthesis.getVoices().find(v => /^tr/i.test(v.lang.replace("_", "-")) && v.name.includes(ad))) || tts.voice; };
  const sha1hex = async s => [...new Uint8Array(await crypto.subtle.digest("SHA-1", new TextEncoder().encode(s)))].slice(0, 8).map(x => x.toString(16).padStart(2, "0")).join("");
  const SES = {
    liste: undefined, au: null, calisan: 0, eksik: new Set(),
    // Okuma hızı: ders.json → bot.ses.hiz (varsayılan 1,1; Kemal 3 Aralık 2026). Dosyayı yeniden üretmez: tarayıcı hızlandırır, ses tonu korunur.
    // o.hizKat çağırana özel ek çarpan (ör. Ara Durak tekrarı).
    hiz() { const ds = dersSes(), d = +ds.hiz; if (d > 0.5 && d < 2) return d;   // Veli Paneli → Robot sesleri: ders ders hız (5 Aralık 2026)
      const v = +ayar().sesHiz; if (v > 0.5 && v < 2) return v;   // eski tek ayar (geriye uyum)
      const h = +(((S.ders || {}).bot || {}).ses || {}).hiz; return h > 0.5 && h < 2 ? h : 1.1; },
    async yukle() {
      if (SES.liste !== undefined) return SES.liste;
      try { const r = await fetch("ses/liste.json", { cache: "no-cache" }); SES.liste = r.ok ? await r.json() : null; } catch (e) { SES.liste = null; }
      return SES.liste;
    },
    async dosya(m) {
      const L = await SES.yukle();
      if (!L || !L.anahtar || !(window.crypto && crypto.subtle)) return null;
      const h = await sha1hex(L.anahtar + "\n" + m);
      if (L.dosyalar && L.dosyalar[h]) return `ses/${h}.${L.uzanti || "mp3"}`;
      SES.eksik.add(m); return null;   // bilinmeyen cümle: tarayıcı sesi (Action bir sonraki gönderimde üretir)
    },
    // Metni okur. o.bitti(sesli) okuma bitince; o.sessiz() hiç ses çıkmayacaksa (alt yazı göster); o.basladi() ses başlayınca.
    konus(metin, o = {}) {
      SES.dur();
      const c = SES.calisan, m = sesMetin(metin), sure = o.sure || Math.max(1500, kelimeSay(m) * 430 + 300);
      let bitti1 = false;
      const bit = sesli => { if (bitti1 || c !== SES.calisan) return; bitti1 = true; if (o.bitti) o.bitti(sesli); };
      const sessiz = () => { if (o.sessiz) o.sessiz(); setTimeout(() => bit(false), sure); };
      const tarayici = () => {
        if (!tts.voice) return sessiz();
        if (/\{\{/.test(metin)) return karma();
        let basladi = false;
        const u = new SpeechSynthesisUtterance(mathSay(m)), tv = dersSesV();
        u.voice = tv; u.lang = tv.lang.replace("_", "-"); u.rate = (o.hiz || SES.hiz()) * (o.hizKat || 1);
        u.onstart = () => { basladi = true; if (o.basladi) o.basladi(); };
        u.onend = u.onerror = () => { if (c === SES.calisan) setTimeout(() => bit(true), 200); };
        sesBaslat(() => { if (c === SES.calisan) speechSynthesis.speak(u); });
        setTimeout(() => { if (!basladi && !bitti1 && c === SES.calisan) { speechSynthesis.cancel(); sessiz(); } }, 2650);   // ses başlamadı (izin yok)
        setTimeout(() => bit(true), sure * 2.5 + 4000);   // onend gelmeyen tarayıcılar
      };
      const karma = () => {   // Türkçe + {{İngilizce}} (İngilizce derslerin kartları): parçalar sırayla, İngilizcesi ABD sesiyle
        const P = String(metin).split(EN_RE).map((p, i) => ({ en: i % 2 === 1, t: (i % 2 ? plain(p) : mathSay(plain(p))).trim() })).filter(p => /[\p{L}\p{N}]/u.test(p.t));
        if (!P.length) return sessiz();
        let basladi = false;
        sesBaslat(() => { if (c === SES.calisan) P.forEach((p, j) => { const v = p.en ? (tts.en || tts.voice) : dersSesV(), u = new SpeechSynthesisUtterance(p.t);
          u.voice = v; u.lang = v.lang.replace("_", "-"); u.rate = (p.en ? .85 : (o.hiz || SES.hiz())) * (o.hizKat || 1);
          if (j === 0) u.onstart = () => { basladi = true; if (o.basladi) o.basladi(); };
          if (j === P.length - 1) u.onend = u.onerror = () => { if (c === SES.calisan) setTimeout(() => bit(true), 200); };
          speechSynthesis.speak(u); }); });
        setTimeout(() => { if (!basladi && !bitti1 && c === SES.calisan) { speechSynthesis.cancel(); sessiz(); } }, 2650);
        setTimeout(() => bit(true), sure * 2.5 + 4000);
      };
      SES.dosya(m).then(url => {
        if (c !== SES.calisan) return;
        if (!url) return tarayici();
        const au = SES.au || (SES.au = new Audio());
        let dustu = false; const dus = () => { if (!dustu && c === SES.calisan) { dustu = true; tarayici(); } };
        au.onended = () => { if (c === SES.calisan) setTimeout(() => bit(true), 150); };
        au.onerror = dus;
        au.src = url;
        au.preservesPitch = true; au.defaultPlaybackRate = au.playbackRate = SES.hiz() * (o.hizKat || 1);   // src değişince hız sıfırlanır: her seferinde yeniden
        const p = au.play(); if (p && p.then) p.then(() => { if (o.basladi) o.basladi(); }, dus);
      });
      return () => { if (c === SES.calisan) SES.dur(); };
    },
    dur() { SES.calisan++; if (SES.au) { SES.au.onended = SES.au.onerror = null; SES.au.pause(); } tts.stop(); }
  };
  // İzle bölüm sorusunda robotun sesli geri bildirimi (5 Aralık 2026, Kemal'in isteği). Ekrandaki yazıyla aynı; Python eşi: araclar/ses/uret.py izle_geri.
  // Gemini sesi her metin için ayrı dosya: metin birebir aynı kalmalı.
  function izGeri(q, durum) {
    if (durum === "dogru") return "Evet, doğru bildin! Dikkatle izledin.";
    if (durum === "dogru-ipucu") return "Evet, doğru! İpucunu iyi kullandın.";
    if (durum === "yanlis") return `Hayır, bu değil. ${q.ipucu || "Anlatımı hatırla."}`;
    return `Hayır. Doğrusu: ${plain(q.hedef ? (q.ad || q.hedef) : q.secenekler[q.dogru])}.`;
  }
  window.ela7Ses = SES;   // test ve hata ayıklama (eksik cümleler: ela7Ses.eksik)

  // ---------- Durum ----------
  const S = { ders: null, konu: null, data: null, unit: 0, tab: "ogren", cache: {} };
  const key = k => `ela7:${S.ders.kod}:${k}`;
  const isEn = () => !!(S.ders && S.ders.dil === "en");          // İngilizce dersi: kavram adları İngilizce
  const adSay = k => isEn() ? `{{${k.ad}}}` : k.ad;              // sesli okumada kavram adı
  const kSay = k => `${adSay(k)}. ${k.aciklama} ${k.ek || ""} ${k.ornek ? `Örnek: {{${plain(k.ornek)}}}.` : ""} Akılda kalsın: ${k.akilda}.`;
  const adHTML = (k, big) => `${esc(k.ad)}${isEn() ? enBtns(k.ad, big) + (big ? recBtn(k.ad) : "") : ""}`;
  const ornekHTML = k => k.ornek ? `<div class="ornek"><div class="ornek-en"><span lang="en">${esc(plain(k.ornek))}</span>${enBtns(plain(k.ornek))}</div>${k.ornekTr ? `<div class="ornek-tr">${rx(k.ornekTr)}</div>` : ""}</div>` : "";

  // Kavram bazında sonuç: 1 = ilk denemede, 2 = ikinci denemede, 0 = gösterildi
  const results = {
    all() { return store.get(key("sonuc:" + S.konu), {}); },
    set(ad, v) { const r = results.all(); r[ad] = v; store.set(key("sonuc:" + S.konu), r); },
    weakFirst(list) {
      const r = results.all(), score = k => (k.ad in r ? r[k.ad] : 3);
      const w = x => x === 0 ? 0 : x === 2 ? 1 : 2;
      return list.slice().sort((a, b) => w(score(a)) - w(score(b)));
    },
    isWeak(ad) { const r = results.all(); return ad in r && r[ad] !== 1; }
  };

  // =================================================================
  // ---------- Etkinlik kaydı (v1) ----------
  // Her olay bir satır olarak tarayıcının IndexedDB'sine ("ela7kayit" → "olaylar") yazılır; son 90 gün tutulur.
  // Bütün dersler aynı kaydı paylaşır (aynı site). Alanların anlamı KAYIT_SOZLUK'te; yedek dosyasına da yazılır.
  // Oturum: 30 dakikadan uzun ara verilince yeni oturum başlar. Aktif süre olaylar arası boşluklardan (en çok 3 dk) hesaplanır.
  // =================================================================
  const KAYIT_V = 1, OTURUM_ARA = 30 * 60e3, KAYIT_GUN = 90, BOSLUK_TAVAN = 3 * 60e3;
  const simdi = () => Date.now();
  const p2 = n => String(n).padStart(2, "0");
  const yerelZaman = ts => { const d = new Date(ts); return `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}T${p2(d.getHours())}:${p2(d.getMinutes())}:${p2(d.getSeconds())}`; };
  const kisa = (s, n = 60) => { const t = plain(String(s ?? "")).replace(/\s+/g, " ").trim(); return t.length > n ? t.slice(0, n - 1) + "…" : t; };
  const kelimeSay = x => typeof x === "string" ? (plain(x).match(/[\p{L}\p{N}]+/gu) || []).length
    : Array.isArray(x) ? x.reduce((a, y) => a + kelimeSay(y), 0) : x && typeof x === "object" ? kelimeSay(Object.values(x)) : 0;
  const soruKelime = o => kelimeSay([o.soru, o.secenekler || [], o.metin || [], o.tablo ? [o.tablo.basliklar, o.tablo.satirlar] : []]);
  // Hızlı cevap eşiği: saniyede 4,5 kelimeden hızlı okunamaz (7. sınıf için cömert bir sınır), en az 2 sn.
  const okumaEsik = kelime => Math.max(2, kelime / 4.5);
  const cihazId = (() => { let c = store.get("ela7:cihaz"); if (!c) { c = Math.random().toString(36).slice(2, 10); store.set("ela7:cihaz", c); } return c; })();

  const KAYIT_SOZLUK = {
    _aciklama: "Ela'nın Defteri etkinlik kaydı. Her satır bir olay. Zamanlar cihazın yerel saatiyle (Türkiye).",
    alanlar: {
      v: "Kayıt biçimi sürümü (1)", k: "Olayın benzersiz kimliği", ts: "Zaman damgası (ms)", t: "Yerel tarih-saat (YYYY-AA-GGTss:dd:ss)",
      cihaz: "Cihaz kimliği (tarayıcıya özgü rastgele)", oturum: "Oturum kimliği (30 dk ara → yeni oturum)",
      ders: "Ders kodu (tr1 Türkçe, mat1 Matematik, fen1 Fen, ing1 İngilizce MEB, own1 İngilizce Own It, sos1 Sosyal, din1 Din Kültürü, bil1 Teknoloji ve Tasarım)",
      konu: "Konu kimliği (u1k2 = 1. ünite 2. konu; u1t1 = 1. ünite Ara Durak 1; atolye:<metin> = Okuma Atölyesi; beceri = Matematik Beceri Atölyesi; dedektif = Matematik İşlem Dedektifi)", bc: "Beceri Atölyesi'nde hangi beceri (7 Aralık 2026'dan beri; isaret = Artı ve eksi gerçek hayatta, u1k1'in önünde: 1 kelimeden sayıya, 2 sayıyı tanı; toplama = Toplama ve çıkarma, u1k6'nın önünde: 1–4; alan yoksa toplama — eski kayıtlarda seviye 0 sayıyı tanıydı)", konuBaslik: "Konunun adı",
      bolum: "Ekran: ogren (Öğren), bak (Konuya Bak), tekrar (Tekrar oyunları), test (Test), okuma (Oku ve Dinle), izle / hatirla / tarama / oyunlar (Ara Durak; izle = Hatırla ve İzle), hizli (konudaki Hızlı Tekrar), animasyon (Animasyonlar listesi), atolye, beceri, dedektif (İşlem Dedektifi), rapor",
      olay: "Olay türü (aşağıdaki 'olaylar' listesi)",
      soru: "Soru metninin başı (en çok 60 harf)", tur: "Soru türü: secim (şıklı), nokta (sayı doğrusunda seçme), girdi (sayı yazma); test olaylarında test / tarama",
      sonuc: "1 = ilk denemede doğru, 2 = ipucuyla ya da ikinci denemede doğru, 0 = iki yanlıştan sonra cevap gösterildi",
      sureSn: "Soruda ya da adımda geçen toplam süre (sn)", ilkSn: "Soru açıldıktan sonra ilk cevaba kadar geçen süre (sn)",
      esikSn: "Bu sorunun okunması için gereken en kısa süre tahmini (kelime / 4,5, en az 2 sn). ilkSn bundan küçükse 'hizli' bayrağı",
      ipucu: "Açılan ipucu adımı sayısı", yanlis: "Seçilen yanlış şıklar (sırayla)", kanit: "Kanıtı bul: 1 ilk dokunuşta, 2 ikinci dokunuşta, 0 gösterildi",
      tekrar: "true: yanlıştan sonra testin sonuna doğru yeniden gelen soru", eski: "true: önceki bir konudan gelen tekrar sorusu (Öğren başındaki Isınma ya da Test'teki 'Eski konudan')", kavram: "Sorunun bağlı olduğu kavram",
      bayrak: "Uyarı işaretleri: hizli (okumadan cevap), hizli-gecis (Öğren kartını okumadan geçti)",
      adim: "Öğren adım no", toplam: "Toplam adım / soru sayısı", adimTur: "Öğren adımının türü: giris, hazir, bilgi, cozum, soru, hatirla, ozet, htekrar (Hatırla ve Tekrarla), yaz, kisa (Kısa Cevap), bitis",
      oyun: "Oyun adı (kart, eslestir, grupla, dinle, kur, cumle, resim, hata, gunluk)", oge: "Oyundaki öğe sayısı",
      mesaj: "Robotun gösterdiği mesajın türü", metin: "Mesaj ya da robota sorulan sorunun başı", secim: "Robot mesajında Ela'nın dokunduğu düğme",
      ilkSoru: "Oturum özetinde: tekrar gelenler hariç soru sayısı (ilk deneme yüzdesinin paydası)", ilk1: "Testte ilk denemede doğru sayısı", ilk2: "Testte ipucuyla/ikinci denemede doğru sayısı", ilk0: "Testte cevabı gösterilen (sonra tekrar gelen) soru sayısı",
      tekrarSoru: "Testte yeniden gelen soru sayısı", sureDk: "Test süresi (dk)", seviye: "Okuma Atölyesi ya da Beceri Atölyesi seviyesi", dogru: "Doğru sayısı",
      neden: "Ela'nın seçtiği yanlış nedeni: bilmiyordum, yanlis-okudum (soruyu yanlış okudum), karistirdim (iki şeyi karıştırdım), acele (acele ettim)",
      mod: "Sınav Provası biçimi: anlik (her soruda sonuç hemen) ya da sonda (sonuçlar sınav sonunda)", yeniden: "true: Sınav Provası'ndan sonra yanlışları yeniden çözerken verilen cevap",
      hazir: "hata-acele olayında: okuma beklemesi bitmişti, yalnızca neden seçilmemişti",
      kalp: "soru olayında (dikkat paketli konu): sorunun kalbi — 1 ilk dokunuşta, 2 ikinci, 0 gösterildi, -1 bulmasız (seri ödülü), -2 bulmasız (okuma yaklaşımı: Öğren, metinli sorular, Kısa Cevap ve ne-istiyor verisi olmayan Test soruları; soru kelimesi sarı vurgulu), -3 bulmasız (Test: soru öncesi adım kapalı — veli ayarı ya da kademeli); alan yoksa adım yok", ne: "soru olayında (okuma pilotu): 'Bu soru senden ne istiyor?' adımı — 1 ilk seçimde doğru, 2 ikinci seçimde", ikiz: "soru olayında: ikiz sorunun çift adı (aynı kök, tek kelime farkı; testte art arda gelir)",
      kullanimModu: "mod olayında: yeni kullanım modu (normal, destekli, odakli, ozel); once: önceki mod", kavramlar: "hedefli-tekrar olayında: tekrar gösterilen kavramlar",
      oran: "hedefli-tekrar olayında: testte ilk denemede doğru oranı (0–1); yazili-madde olayında: maddede işaretlenen puanlı parça oranı (0–1)", esik: "hedefli-tekrar olayında: tamamlanma eşiği (0–1)",
      kazanim: "Yazılıya Hazırlık: MEB öğrenme çıktısı kodu (ör. FB.7.2.1)", otomatik: "Yazılıya Hazırlık: anahtar kelimelerin otomatik bulduğu oran (madde) ya da puan (prova); Ela'nın işaretlediğiyle karşılaştırmak için",
      prova: "Yazılıya Hazırlık: prova kimliği (p1, p2…)", puan: "Yazılıya Hazırlık: provada alınan puan (100 üzerinden)"
    },
    olaylar: {
      "konu-ac": "Konu ya da Ara Durak açıldı", sekme: "Ekran (sekme) değişti", adim: "Öğren'de bir adımdan çıkıldı (sureSn o adımda geçen süre)",
      "ogren-bitti": "Öğren'in son adımına gelindi", atlama: "Öğren bitmeden Test'e geçildi", soru: "Bir soru cevaplandı (her soru türü, her ekran)",
      "test-basla": "Test ya da Ara Durak taraması başladı", "test-bitti": "Test ya da tarama bitti (ilk1/ilk2/ilk0 ilk deneme sonuçları)",
      "oyun-ac": "Tekrar oyunu açıldı", oyun: "Oyun turu bitti (yanlis = yanlış dokunuş sayısı)", "oyun-rastgele": "Oyunda 1,5 sn'den kısa arayla art arda yanlış dokunuş",
      robot: "Robot (Hece, Kuark…) bir uyarı ya da yönlendirme gösterdi", "robot-cevap": "Ela robot mesajındaki bir düğmeye dokundu",
      "bak-slayt": "Konuya Bak'ta slayt değişti (adim / toplam)", "beceri-anlat": "Beceri Atölyesi: Pisi seviyeyi anlattı (ilk girişte ya da 'anlatsın' düğmesiyle)", "tekrar-sira": "Animasyon ve Beceri sayfasında 'Sırayla tekrar et' başladı (toplam parça)", "tekrar-sira-bitti": "Sırayla tekrar bitti", "beceri-birlikte": "Beceri Atölyesi: Pisi iki örneği adım adım çözdü (animasyonu olmayan seviyede 'Önce birlikte bakalım'; animasyonlu seviyede İzle'den sonra 'Bir örneği adım adım çöz')", "beceri-izle": "Beceri Atölyesi: seviyenin animasyon bölümü izlendi ve sorusu cevaplandı (seviye, neden: once 'Önce izle' / ilk seviyeye ilk giriş / birlikte 4 turda geçilemeyince; kaynakKonu, izBolum, sonuc 1 ilk seferde, 2 ipucuyla, 0 gösterildi; sureSn)", "beceri-ac": "Matematik Beceri Atölyesi açıldı", "beceri-basla": "Beceri Atölyesi turu başladı (bc toplama: seviye 1 aynı işaret, 2 farklı işaret, 3 çıkarmayı çevirme, 4 karışık; bc isaret: 1 kelimeden sayıya, 2 sayıyı tanı)", "beceri-soru": "Beceri Atölyesi sorusu (soru, cevap, sonuc 1/2/0; sayıyı tanıda tur: dokun / isaret / hangi ve hata: tani; kelimeden sayıda tur: kelime, kelime (işaret veren söz), hata: kelime işaret ters / sifir başlangıç çizgisi / sayi; hata: yanlış cevapların adımı — cevir: çıkarmayı toplamaya çevirmedi, islem: aynı işarette çıkardı ya da farklı işarette topladı, isaret: sayı doğru işaret yanlış, hesap: kural doğru hesap yanlış; adimli: kademeli adımlar soruldu mu, sureSn)", "beceri-adim-sec": "Beceri Atölyesi kademeli adım cevabı (adim: cevir / isaret / kelime (bu söz hangi işareti verir), sonuc 1 ilk seferde, 2 ikinci)", "beceri-adim": "Beceri Atölyesi kademeli adımlar o seviyede kapandı (6 soru art arda doğru) ya da geri açıldı (son 4 sorunun 2'si ilk denemede yanlış)", "beceri-tur": "Beceri Atölyesi turu bitti (dogru, ilk, toplam, sureDk, hatalar)", "dedektif-ac": "İşlem Dedektifi açıldı", "dedektif-anlat": "İşlem Dedektifi: Pisi seviyeyi anlattı (seviye)", "dedektif-basla": "İşlem Dedektifi turu başladı (seviye)", "dedektif-adim-sec": "İşlem Dedektifi adımı (adim: neden = ne soruluyor, ifade = işlemi seç, tahmin; sonuc 1 ilk seçimde, 2 ikincide, 0 gösterildi; tip: degisim / fark)", "dedektif-soru": "İşlem Dedektifi problemi (seviye, tip: degisim = son durum / fark, baglam, soru, islem, cevap, sonuc 1 hepsi ilk seferde / 2 cevap bulundu / 0 gösterildi; hata: yanlış adımlar sırayla — neden, ifade, tahmin, hesap:<cevir|islem|isaret|hesap>, seviye 0'da tani; sureSn)", "dedektif-tur": "İşlem Dedektifi turu bitti (dogru, ilk, toplam, sureDk, hatalar: ilk yanlış adımlar)", "robot-soru": "Ela robota (yapay zekâ) bir soru yazdı", "kart-ses": "Kavram kartında robot sesi açıldı ya da kapatıldı (durum: acik / kapali; cihazda hatırlanır)", "izle-tekrar": "Ara Durak Hatırla ve İzle'de bir animasyon bölümü (kaynakKonu, izBolum/toplam; 4 Aralık 2026'dan beri önce kısa özet izlenir, sonra soru: sonuc 1 ilk seferde, 2 ipucuyla, 0 gösterildi; 1 değilse bölüm baştan izlendi (tam: true) ve soru yeniden soruldu, sonra: o ikinci sonuç; 3–4 Aralık 2026 kayıtlarında soru özetten önce, animasyonsuz sorulmuştu; sureSn; hizli: true → konudaki Hızlı Tekrar: önce bölüm 1,25 kat hızla izlendi, sonra soru; sonra/tam yok)", hatirla: "Ara Durak Hatırla'da kartı açıp kendi değerlendirdi (sonuc 1 hatırladım, 0 hatırlamadım; kaynakKonu kavramın konusu)", "atolye-tur": "Okuma Atölyesi turu bitti", "rapor-ac": "Veli raporu açıldı", "sinav-basla": "Sınav Provası başladı", "sinav-bitti": "Sınav Provası bitti (dogru/toplam/bos, sureDk)",
      "hata-neden": "Cevabı gösterilen yanlıştan sonra Ela 'Neden yanlış yaptın?' sorusuna cevap verdi (sureSn: yanlıştan seçime kadar geçen süre)",
      "hata-acele": "Yanlıştan sonra açıklamayı okumadan ileri düğmesine dokundu (robot uyardı)",
      "sinav-inceleme": "Sınav Provası'ndan sonra yanlışlarını tek tek incelemeyi bitirdi", "sinav-yeniden": "Sınav Provası'nın yanlışlarını yeniden çözdü (dogru/toplam)",
      mod: "Bu cihazda kullanım modu değişti (Veli Paneli'nden; kullanimModu, once)",
      izle: "Öğren'in İzle (animasyon) adımında bir bölüm ve sonundaki soru bitti (izBolum, toplam, sonuc 1 ilk denemede / 2 ikinci / 0 gösterildi, sureSn bölümde geçen süre, sesli: en az bir cümle sesli okundu mu, altyazi: alt yazı açık mıydı, tekrar: bölüm daha önce bitmişti). 3 Aralık 2026 2. turdan beri her bölüm ayrı Öğren adımı",
      "izle-bitti": "İzle adımındaki bütün bölümler ilk kez bitti",
      "hizli-basla": "Konudaki 🎬 Hızlı Tekrar başladı (izBolum: başladığı bölüm, toplam)", "hizli-bitti": "Hızlı Tekrar bitti (toplam: cevaplanan bölüm sorusu, ilk: ilk seferde doğru, sureSn)",
      "izle-klip": "İzle'li konunun kavram kartında \"Animasyonda izle\" ile o kavramın animasyon parçasını izledi (kavram, izBolum)",
      menu: "Ela konu menüsünü daralttı ya da açık bıraktı (secim: dar / acik; bu cihazda saklanır)",
      "kart-bekle": "Odaklı mod: Öğren'de bilgi kartı okuma süresi dolmadan 'Sonraki'ye dokundu (izle: true → İzle'li konuda Kuark kartı okumayı bitirmeden dokundu)",
      "hedefli-tekrar": "Odaklı mod: testte tamamlanma eşiğinin altında kalınca yanlış yapılan kavramların kısa tekrarı gösterildi (kavramlar, oran)",
      "yazili-ac": "Yazılıya Hazırlık bölümü açıldı (konu: yazili:<id>)", "yazili-madde": "Yazılıya Hazırlık'ta bir sorunun bir maddesi bitti (tur: yazili-meb / yazili-ikiz; oran: işaretlenen parça oranı; otomatik: otomatik bulunan oran)",
      "yazili-prova": "Prova yazılısı puanlandı (mod: ekran / sinav (sınav modu) / kagit; sureDk ekranda geçen süre)", "yazili-kuark": "Kuark'ın Hatası / Cevabını Düzelt turu bitti (dogru/toplam, ilk1; tamamladi: tam cevabı kendisi tamamladığı madde sayısı)", "yazili-kart": "Kısa Cevap Kartları'nda bir kart (sonuc 1 ilk denemede doğru şık, 2 ipucuyla/ikinci denemede, 0 gösterildi; tekrar: turda ikinci kez gelen)", "yazili-basamak": "Basamaklı maddede kalıpla yazma (basamak 3) kontrol edildi (oran)", "yazili-yazdir": "Prova soru kâğıdı, cevap anahtarı, sınav öncesi özet ya da bölüm çalışma kâğıdı yazdırıldı (mod: kagit / anahtar / ozet / ck-hatirla / ck-meb / ck-tekrar / ck-kuark; surum: ipuclu / sinav; konu: kazanım kodu ya da hepsi)", "yazili-sure": "Sınav modunda süre doldu, prova kendiliğinden puanlamaya geçti", "yazili-tekrar": "Konu Tekrarı bitti: konunun MEB soruları + benzerleri (kazanim, oran ortalaması, soru sayısı)", "ogren-ht": "Öğren'de Hatırla ve Tekrarla (bu konunun boşluklu cümleleri) turu bitti (ilk: ilk denemede doğru kelime, toplam, tur: 1 ya da 2, tamam:false: eşik altı, ikinci tura geçildi)", "ogren-kisa": "Öğren'de Kısa Cevap sorusu kontrol edildi (oran: puan getiren parçaların oranı, ipucu: ipucu kaç kez açıldı, serbest: kalıpsız deneme)", "ogren-kisa-oku": "Kısa Cevap'ta \"Bu soru senden ne istiyor?\" doğru seçildi (yanlis: önceki yanlış seçim, sureSn)", "hizli-tik": "Hızlı tık koruması: Hatırla ve Tekrarla'da cümleyi okumaya yetmeyecek kadar kısa sürede seçilen şık sayılmadı (sureSn, esikSn)", "konu-kagit": "Konu çalışma kâğıdı yazdırıldı (surum: ipuclu / sinav)", "ipucu-sec": "Kalıplı yazma ipucunda bir parçanın doğru cümlesi seçildi (parca: cümle başı; dogru 1 ilk dokunuşta, 0 yanlıştan sonra ya da gösterildi)", "ne-bul": "Okuma pilotu: iki seçenekli 'Bu soru senden ne istiyor?' adımı (sonuc 1 ilk seçimde, 2 ikinci seçimde; sureSn: soru açılınca doğru seçene kadar)", "kal-yer": "Ders açılınca kaldığı yer önerildi (tur: devam / siradaki / ilk; sekme)", "kalp-bul": "Dikkat pilotu: sorunun kalbini (asıl sorulan kısmı) bulma (sonuc 1 ilk dokunuşta, 2 ikinci dokunuşta, 0 gösterildi; yanlis: yanlış dokunuş sayısı; sureSn: soru açılınca bulana kadar)", "kalp-seri": "Dikkat pilotu: sorunun kalbini 5 kez üst üste ilk dokunuşta buldu; sonraki 3 soru bulmasız", "onadim": "Soru öncesi adım (kademeli) o derste kendiliğinden değişti (durum: kapali = son 'pencere' adımın en az %75'i ilk seferde bulundu; acik = adım kapalıyken son 'pencere' sorunun ilk deneme doğruluğu %60'ın altına düştü; oran)", "yazili-htekrar": "Hatırladığını Tekrarla'da bir konu bitti (ilk: ilk denemede doğru kelime, toplam)", "yazili-oku": "“Bu soru senden ne istiyor?” doğru seçildi (yanlis: önceki yanlış seçim sayısı)",
      "sinav-soru": "Sınav Provası'nda bir sorunun sonucu (tur sinav-<tür>; sonuc 1 doğru 0 yanlış; kismi kısmi doğru oranı; cevap Ela'nın cevabı; kaynakKonu sorunun konusu)"
    }
  };

  // IndexedDB sarmalayıcı (açılamazsa kayıt sessizce atlanır; site çalışmaya devam eder)
  const KDB = {
    hazir: null, db: null,
    ac() {
      if (this.hazir) return this.hazir;
      this.hazir = new Promise(res => {
        try {
          const r = indexedDB.open("ela7kayit", 1);
          r.onupgradeneeded = () => { const db = r.result; if (!db.objectStoreNames.contains("olaylar")) db.createObjectStore("olaylar", { keyPath: "k" }).createIndex("ts", "ts"); };
          r.onsuccess = () => { KDB.db = r.result; res(r.result); };
          r.onerror = r.onblocked = () => res(null);
        } catch (e) { res(null); }
      });
      return this.hazir;
    },
    // Veritabanı açıksa yazma işlemi hemen (eşzamanlı) başlatılır: sayfadan hemen çıkılsa da kayıt kaybolmaz.
    yazHemen(liste) {
      if (!this.db || !liste.length) return !!this.db;
      try { const os = this.db.transaction("olaylar", "readwrite").objectStore("olaylar"); liste.forEach(o => os.put(o)); return true; } catch (e) { return false; }
    },
    async yaz(liste) {
      const db = await this.ac(); if (!db || !liste.length) return;
      this.yazHemen(liste);
    },
    async hepsi() {
      const db = await this.ac(); if (!db) return [];
      return new Promise(res => { try { const q = db.transaction("olaylar").objectStore("olaylar").getAll(); q.onsuccess = () => res((q.result || []).sort((a, b) => a.ts - b.ts)); q.onerror = () => res([]); } catch (e) { res([]); } });
    },
    async temizle() {     // 90 günden eski olayları sil (günde bir kez)
      if (store.get("ela7:temizlik") === gun()) return; store.set("ela7:temizlik", gun());
      const db = await this.ac(); if (!db) return;
      try { const tx = db.transaction("olaylar", "readwrite"); tx.objectStore("olaylar").index("ts").openCursor(IDBKeyRange.upperBound(simdi() - KAYIT_GUN * 864e5)).onsuccess = e => { const c = e.target.result; if (c) { c.delete(); c.continue(); } }; } catch (e) {}
    }
  };

  // Oturum bilgisi ve sayaçlar localStorage'da ("ela7:oturum"): sayfalar (dersler) arasında aynı oturum sürer.
  const OT = { kuyruk: [], zam: null, seq: 0 };
  const KAYIT = {
    oturum(ts) {
      const o = store.get("ela7:oturum", null);
      const yeni = !o || ts - o.son >= OTURUM_ARA;
      const v = yeni ? { id: `${yerelZaman(ts).replace(/[-:]/g, "").replace("T", "-").slice(0, 13)}-${cihazId.slice(0, 4)}`, bas: ts, son: ts, sayac: { soru: 0, ilk: 0, ipucu: 0 }, plan: [] } : { ...o, son: ts };
      store.set("ela7:oturum", v); return v;
    },
    olay(olay, ek = {}) {
      const ts = simdi(), o = this.oturum(ts);
      const ev = { v: KAYIT_V, k: `${cihazId}-${ts}-${++OT.seq}`, ts, t: yerelZaman(ts), cihaz: cihazId, oturum: o.id,
        ders: S.ders ? S.ders.kod : "", konu: S.konu || "", konuBaslik: S.data ? S.data.baslik || "" : S.botBaslik || "",
        bolum: S.konu && String(S.konu).startsWith("atolye") ? "atolye" : S.konu === "beceri" ? "beceri" : S.konu === "dedektif" ? "dedektif" : S.tab || "", ...(S.konu === "beceri" && S.bc ? { bc: S.bc.id } : {}), ...(S.konu === "dedektif" && S.dt ? { dt: S.dt.id } : {}), olay, ...ek };
      OT.kuyruk.push(ev); this.bosalt();
      BULUT.kirli = true; if (BULUT_TETIK.includes(olay)) BULUT.planla(1500);
      return ev;
    },
    sayac(f) { const o = store.get("ela7:oturum", null); if (!o) return {}; f(o.sayac = o.sayac || {}); store.set("ela7:oturum", o); return o.sayac; },
    bosalt() { const q = OT.kuyruk.splice(0); if (q.length && !KDB.yazHemen(q)) KDB.yaz(q); }
  };
  KDB.ac();   // sayfa açılır açılmaz veritabanını hazırla
  addEventListener("pagehide", () => KAYIT.bosalt());
  document.addEventListener("visibilitychange", () => { if (document.hidden) KAYIT.bosalt(); });

  // =================================================================
  // ---------- Bulut eşitleme (Firebase) ----------
  // Yalnızca veli panelinden bağlanmış öğrenci cihazında çalışır ("ela7:bulut" kaydı varsa). Bağlı olmayan cihaz
  // (ör. öğretmenler) buluta hiçbir şey göndermez, bulut.js'i yüklemez.
  // Gönderilen: yeni olaylar (oturum belgelerine) ve ilerleme anahtarları. Alınan: veli ayarları ve başka cihazdaki ilerleme.
  // İlerleme birleştirme: son eşitlemeden beri bu cihazda değişen anahtar buluta yazılır; değişmeyen anahtar buluttakiyle güncellenir.
  // =================================================================
  const MOTOR_URL = (document.currentScript && document.currentScript.src) || location.href;
  const BULUT_HARIC = /^ela7:(cihaz|oturum|pin|bulut|bulut-anlik|bulut-say|temizlik|sinif|ayar|veli-sekme|bot-onay|menu-el)$|:sekme:|:oyun$/;
  const BULUT_TETIK = ["test-bitti", "sinav-bitti", "ogren-bitti", "atolye-tur", "beceri-tur"];
  const BULUT_PARCA = 800;   // oturum belgesi başına en çok olay
  const BULUT = {
    m: null, zam: null, is: null, kirli: false,
    bilgi() { return store.get("ela7:bulut", null); },
    yukle() {
      if (!this.m) this.m = import(new URL("bulut.js", MOTOR_URL).href).then(async m => { await m.hazir; return m; }).catch(e => { this.m = null; throw e; });
      return this.m;
    },
    planla(ms = 5000) { if (!this.bilgi()) return; clearTimeout(this.zam); this.zam = setTimeout(() => this.esitle().catch(() => {}), ms); },
    esitle() {
      const b = this.bilgi(); if (!b || !b.ogr) return Promise.resolve(null);
      if (this.is) return this.is;
      this.kirli = false;
      this.is = this._esitle(b).then(sonuc => { store.set("ela7:bulut", { ...this.bilgi(), ...sonuc, t: simdi(), hata: null }); return sonuc; },
        e => { const x = this.bilgi(); if (x) store.set("ela7:bulut", { ...x, hata: String(e && e.message || e).slice(0, 160), ht: simdi() }); this.kirli = true; throw e; })
        .finally(() => { this.is = null; });
      return this.is;
    },
    async _esitle(b) {
      KAYIT.bosalt();
      const m = await this.yukle(), u = m.cihaz();
      if (!u || u.uid !== b.uid) throw new Error("Cihaz oturumu bulunamadı. Veli Paneli'nden yeniden bağla.");
      // 1) Veli ayarları
      const o = await m.ogrenciOku(b.ogr);
      if (!o) throw new Error("Öğrenci kaydı okunamadı.");
      if (o.ayar) { const once = modBul(ayar()); store.set("ela7:ayar", o.ayar); const yeni = modBul(ayar()); if (once !== yeni) KAYIT.olay("mod", { kullanimModu: yeni, once }); }
      // 2) İlerleme
      const anlik = store.get("ela7:bulut-anlik", {}) || {}, uzak = await m.ilerlemeOku(b.ogr), yerel = {}, gonder = {}, yeni = {}, t = simdi();
      let cekilen = 0;
      try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith("ela7:") && !BULUT_HARIC.test(k)) yerel[k] = localStorage.getItem(k); } } catch (e) {}
      new Set([...Object.keys(yerel), ...Object.keys(uzak)]).forEach(k => {
        if (BULUT_HARIC.test(k)) return;
        const L = yerel[k] ?? null, A = anlik[k] ?? null, R = uzak[k] ? uzak[k].v ?? null : null;
        let son = L;
        if (L !== A) { if (L !== R) gonder[k] = { v: L, t }; }                       // bu cihazda değişti → buluta
        else if (uzak[k] && R !== L) {                                                // başka cihazda değişti → buraya
          try { R === null ? localStorage.removeItem(k) : localStorage.setItem(k, R); } catch (e) {}
          son = R; cekilen++;
        }
        if (son !== null) yeni[k] = son;
      });
      if (Object.keys(gonder).length) await m.ilerlemeYaz(b.ogr, gonder);
      store.set("ela7:bulut-anlik", yeni);
      // 3) Yeni olaylar
      const say = store.get("ela7:bulut-say", {}) || {}, ev = (await KDB.hepsi()).filter(x => x.ts > (b.son || 0));
      let son = b.son || 0;
      if (ev.length) {
        const g = new Map();
        ev.forEach(x => {
          const n = say[x.oturum] || 0; say[x.oturum] = n + 1;
          const id = `${x.oturum}~${Math.floor(n / BULUT_PARCA)}`;
          let p = g.get(id); if (!p) g.set(id, p = { id, oturum: x.oturum, cihaz: x.cihaz, bit: 0, olaylar: [] });
          p.olaylar.push(JSON.parse(JSON.stringify(x))); p.bit = Math.max(p.bit, x.ts); son = Math.max(son, x.ts);
        });
        await m.oturumYaz(b.ogr, [...g.values()]);
        if (Object.keys(say).length > 300) { const ot = new Set(ev.map(x => x.oturum)); Object.keys(say).forEach(k => { if (!ot.has(k)) delete say[k]; }); }   // sayaç tablosu büyümesin
        store.set("ela7:bulut-say", say);
      }
      return { son, gonderilen: ev.length, ilerlemeGiden: Object.keys(gonder).length, cekilen, takmaAd: o.takmaAd || b.takmaAd };
    },
    // Bu cihazı koda göre öğrenciye bağla ve ilk eşitlemeyi yap
    async bagla(kod) {
      const m = await this.yukle(), r = await m.cihazBagla(kod);
      store.set("ela7:bulut", { ogr: r.ogr, takmaAd: r.takmaAd, uid: r.uid, son: 0, bag: simdi() });
      store.set("ela7:bulut-anlik", {}); store.set("ela7:bulut-say", {});
      await this.esitle();
      return r;
    },
    birak() { try { ["ela7:bulut", "ela7:bulut-anlik", "ela7:bulut-say"].forEach(k => localStorage.removeItem(k)); } catch (e) {} }
  };

  // Veli ayarları (Veli Paneli'nden değiştirilir; bağlı cihazda buluttan gelir). Varsayılan = Normal mod.
  // Ayarı hiç yapılmamış ve bağlı olmayan cihaz (öğretmen, arkadaş) her zaman Normal moddadır.
  const AYAR_VARSAYILAN = { mod: "normal", robotUyari: true, sikBekle: false, oyunKilit: false, ogrenKilit: false, hataDur: true, sinavAnlik: true,
    kartBekle: false, hedefliTekrar: false, tamamEsik: 80, menu: "acik", onAdim: {}, isaretler: [], kuarkIsaret: true, kartOku: true, sesHiz: 0 };
  // Bağlı (Ela'nın) cihazında, veli henüz mod seçmemişse (ayarda "mod" alanı yoksa) varsayılan Destekli'dir (Kemal'in kararı, 25 Ekim 2026).
  // Bağlı olmayan cihaz (öğretmen, arkadaş) ayarı yoksa Normal'dir.
  const ayarCoz = (a, bagli) => { a = a || {}; const eski = bagli && !a.mod;
    return { ...AYAR_VARSAYILAN, ...a, ...(eski ? { ...MODLAR.destekli.ayar, mod: "destekli" } : {}) }; };
  const ayar = () => ayarCoz(store.get("ela7:ayar", {}), !!BULUT.bilgi());
  const ESIKLER = [70, 75, 80, 85, 90];
  const esikOf = a => (ESIKLER.includes(+a.tamamEsik) ? +a.tamamEsik : 80) / 100;
  // Kullanım modları: kilit ayarlarının hazır birleşimleri (robot uyarıları ve Sınav Provası biçimi moddan bağımsız).
  const MODLAR = {
    normal: { ad: "Normal", kisa: "Bugünkü davranış. Kilit yok; yanlıştan sonra açıklama okutulur.",
      ayar: { sikBekle: false, oyunKilit: false, ogrenKilit: false, hataDur: true, kartBekle: false, hedefliTekrar: false } },
    destekli: { ad: "Destekli", kisa: "Şıklar soru okunana kadar bekler, Öğren bitmeden Test açılmaz, oyunda hızlı yanlışta 3 sn düşünme molası.",
      ayar: { sikBekle: true, oyunKilit: true, ogrenKilit: true, hataDur: true, kartBekle: false, hedefliTekrar: false } },
    odakli: { ad: "Odaklı", kisa: "Destekli + Öğren'de bilgi kartı okunmadan “Sonraki” açılmaz + testte tamamlanma eşiğinin altında kalınca yalnız yanlış yapılan kavramlarla kısa tekrar, sonra yeniden test.",
      ayar: { sikBekle: true, oyunKilit: true, ogrenKilit: true, hataDur: true, kartBekle: true, hedefliTekrar: true } }
  };
  const MOD_SIRA = ["normal", "destekli", "odakli"];
  const modBul = a => MOD_SIRA.find(m => Object.entries(MODLAR[m].ayar).every(([k, v]) => !!a[k] === v)) || "ozel";
  const modAdi = m => (MODLAR[m] || {}).ad || "Özel";
  // Konu "tamamlandı" eşiği: son testte ilk denemede doğru oranı (taramada ilk denemede doğru oranı). Veli seçer: %70–90, varsayılan %80.
  const tamamEsik = () => esikOf(ayar());
  const yuzdeEsik = e => `%${Math.round(e * 100)}`;

  // =================================================================
  // ---------- Robot koç: dersin robotu (Hece, Kuark, Pisi…) kısa uyarı ve yönlendirme baloncukları gösterir ----------
  // Mesajlar hazır cümlelerdir (yapay zekâ kullanılmaz, kota harcamaz). Aynı tür mesaj 3 dakikada bir kereden fazla çıkmaz.
  // =================================================================
  const KOC_ARA = 3 * 60e3;
  const KOC = {
    son: {}, hizliDogru: 0,
    goster(tur, metin, dugmeler = [], sure = 10000) {
      if (!ayar().robotUyari) return null;
      const t = simdi(); if (this.son[tur] && t - this.son[tur] < KOC_ARA) return null; this.son[tur] = t;
      this.kapat();
      const b = (S.ders && S.ders.bot) || {}, el = document.createElement("div");
      el.className = "koc"; el.setAttribute("role", "status"); el.setAttribute("aria-live", "polite");
      el.innerHTML = `<div class="koc-mask">${b.svg || ""}</div><div class="koc-ic"><b>${esc(b.ad || "Robot")}</b><p>${metin}</p>
        ${dugmeler.length ? `<div class="koc-dug">${dugmeler.map((d, i) => `<button class="btn${d.birincil ? " primary" : " ghost"}" data-kd="${i}">${esc(d.etiket)}</button>`).join("")}</div>` : ""}</div>
        <button class="koc-x" aria-label="Kapat">×</button>`;
      document.body.appendChild(el);
      requestAnimationFrame(() => el.classList.add("acik"));
      $(".koc-x", el).onclick = () => this.kapat();
      $$("[data-kd]", el).forEach(x => x.onclick = () => { const d = dugmeler[+x.dataset.kd]; KAYIT.olay("robot-cevap", { mesaj: tur, secim: d.etiket }); this.kapat(); d.fn && d.fn(); });
      if (!dugmeler.length) this.zam = setTimeout(() => this.kapat(), sure);
      KAYIT.olay("robot", { mesaj: tur, metin: kisa(metin.replace(/<[^>]+>/g, ""), 80) });
      return el;
    },
    kapat() { clearTimeout(this.zam); $$(".koc").forEach(x => x.remove()); },
    // Her soru bittiğinde çağrılır (izle → onDone)
    soruSonrasi(o, r, bayrak, opts) {
      if (bayrak.includes("hizli") && r !== 1) return this.goster("hizli", "Biraz hızlı gittin. Bir sonraki soruda önce soruyu sonuna kadar oku, sonra şıklara bak. Acele yok!");
      if (r === 0 && opts.davet) return this.goster("davet", "Bu soru zor geldi. İstersen birlikte bakalım; neden bu cevap olduğunu adım adım anlatırım.",
        [{ etiket: "Birlikte bakalım", birincil: true, fn: () => S.botSor && S.botSor(davetMetni(o)) }, { etiket: "Şimdilik geç" }]);
      if (r === 1 && bayrak.includes("hizli") && ++this.hizliDogru % 3 === 0) return this.goster("nasil", "Çok çabuk buldun! Bu cevabı nasıl buldun?", [
        { etiket: "Kartta / metinde gördüm" }, { etiket: "Hatırladım" },
        { etiket: "Tahmin ettim", fn: () => setTimeout(() => this.goster("tahmin", "Dürüst cevabın için teşekkürler! Açıklamayı bir kez oku; bir dahakine bilerek bulursun."), 300) }]);
    },
    // Oturumdaki çalışmanın kısa özeti (çabaya övgü)
    ozet() {
      const s = (store.get("ela7:oturum", null) || {}).sayac || {};
      if (!s.soru) return;
      const ip = s.ipucu ? `, ${s.ipucu} kez ipucunu iyi kullandın` : "";
      setTimeout(() => this.goster("ozet", `Bugün ${s.soru} soru çözdün: ${s.ilk} tanesini ilk denemede buldun${ip}. Emeğine sağlık!`), 600);
    },
    // Oturum başı planı: bu derste ilk açılışta, tekrar zamanı gelen durak ya da son konuda zorlanılan kavramlar
    plan() {
      const o = store.get("ela7:oturum", null); if (!o || (o.plan || []).includes(S.ders.kod)) return;
      o.plan = [...(o.plan || []), S.ders.kod]; store.set("ela7:oturum", o);
      const vade = allTopics().filter(k => isDurak(k) && k.hazir && durakKayit.zaman(k.id));
      const son = store.get(key("son")), r = son ? sonucOf(son) : {}, zor = Object.keys(r).filter(a => r[a] !== 1).slice(0, 2);
      setTimeout(() => {
        if (vade.length) this.goster("plan", `Hoş geldin! Bugün için önerim: <b>${esc(vade[0].baslik)}</b> için tekrar zamanı geldi. Kısa bir tarama yapalım mı?`,
          [{ etiket: "Açalım", birincil: true, fn: () => openKonu(vade[0].id, true) }, { etiket: "Sonra" }]);
        else if (zor.length && son && son !== S.konu) this.goster("plan", `Hoş geldin! Geçen sefer <b>${zor.map(esc).join("</b> ve <b>")}</b> kavramında zorlanmıştın. Önce bir göz atalım mı?`,
          [{ etiket: "Bakalım", birincil: true, fn: () => { store.set(key("sekme:" + son), "bak"); openKonu(son, true); } }, { etiket: "Sonra" }]);
        else if (zor.length) this.goster("plan", `Hoş geldin! Geçen sefer <b>${zor.map(esc).join("</b> ve <b>")}</b> kavramında zorlanmıştın. Konuya Bak'ta bir göz atabilirsin.`,
          [{ etiket: "Bakalım", birincil: true, fn: () => setTab("bak") }, { etiket: "Sonra" }]);
      }, 1200);
    }
  };
  // Dersin robotu anlatıcı: giriş ve yönerge metinleri robotun konuşma balonunda görünür (Hece, Kuark, Pisi…).
  // cls: "buyuk" (konu girişi), "kucuk" (oyun ve kısa yönergeler).
  // ---------- Beceri Atölyesi (Matematik Faz 1, 6 Aralık 2026; ders.json "beceri": {"botKonu": "u1k6"} → adres #beceri) ----------
  // Tam sayılarda toplama ve çıkarma: tek kural kartı (Pisi'nin 3 adımı; u1k6 ve öğretmenin "işaretler aynıysa topla" kuralıyla aynı),
  // 4 seviye, üretici (sorular her turda yeniden), cevap tuş takımıyla (şık yok: tahmin edilemez), sayı doğrusunda yürüyen geri bildirim.
  // Kademeli adım (Kemal'in seçimi (a)): soru önce "çevir" (çıkarmada) ve "işaretler aynı mı?" adımlarıyla gelir; seviyede son 6 sorunun
  // adımları ilk seferde doğruysa adım kapanır, kapalıyken son 4 sorunun 2'si ilk denemede yanlışsa geri açılır.
  // Yanlış cevapta hata adımı bulunur (cevir / islem / isaret / hesap) ve kartın o satırı yanar. Kayıt cihazda: ela7:<kod>:beceri (buluta eşitlenir).
  const BC_TUR = 8, BC_ESIK = 0.75, BC_TAKILDI = 2, BC_MIN_TUR = 1, BC_ADIM_KAPAN = 6, BC_ADIM_PENCERE = 4, BC_ADIM_HATA = 2;
  // Birden çok beceri (7 Aralık 2026): ders.json "beceriler": [{id, once, ad, botKonu, izle?}] (eski tek "beceri" = id "toplama").
  // Adres: toplama → #beceri (eski adres), öbürleri → #beceri-<id>. Kayıt: ela7:<kod>:beceri (toplama), ela7:<kod>:beceri-<id>.
  // Etkin beceri S.bc; BC_SEV / BC_KART / BC_ANLAT onun tanımına bağlanır (bcSec). "Sayıyı tanı" toplamanın 0. seviyesi (7 Aralık uzman önerisi: işlemle birlikte).
  const BCL = () => S.ders.beceriler || (S.ders.beceri ? [{ id: "toplama", ...S.ders.beceri }] : []);
  const bcHash = id => id === "toplama" ? "beceri" : `beceri-${id}`;
  const bcBul = id => BCL().find(b => b.id === id) || BCL()[0];
  const bcHashId = h => h === "beceri" ? (BCL().find(b => b.id === "toplama") || BCL()[0] || {}).id : /^beceri-/.test(h) && BCL().some(b => b.id === h.slice(7)) ? h.slice(7) : null;
  const BC_TANI = { no: 0, ad: "Sayıyı tanı", ornek: "−8 − (−6) işleminde sayılar −8 ve −6", aciklama: "Hesap yok. İşaret sayının parçasıdır; işaretsiz sayı artıdır.", satir: [0], tani: true };
  const BC_SEV_TOPLAMA = [BC_TANI,
    { no: 1, ad: "Aynı işaret", ornek: "(−3) + (−4)", aciklama: "İki sayının işareti aynı. Topla, işareti koru. Arada farklı işaretli soru da gelir: dikkatle bak!", satir: [2, 3] },
    { no: 2, ad: "Farklı işaret", ornek: "(−7) + 3", aciklama: "İşaretler farklı. İşaretsiz bak: büyükten küçüğü çıkar, büyüğün işaretini koy. Arada aynı işaretli soru da gelir.", satir: [2, 3] },
    { no: 3, ad: "Çıkarmayı çevir", ornek: "5 − (−2)", aciklama: "Önce çıkarmayı toplamaya çevir, sonra kurala bak.", satir: [1, 2, 3] },
    { no: 4, ad: "Karışık", ornek: "−6 − 4 ve 8 + (−11)", aciklama: "Toplama ve çıkarma karışık, sayılar biraz daha büyük.", satir: [1, 2, 3] }
  ];
  const BC_K0 = { n: 0, b: "İşaret sayının parçasıdır.", k: "İşaretsiz sayı artıdır: 5 = +5. Parantez sayıyı korur: (−6).", o: "−8 − (−6) → sayılar −8 ve −6" };
  const BC_KART_TOPLAMA = [BC_K0,
    { n: 1, b: "Çıkarma varsa toplamaya çevir.", k: "Çıkarmadan sonraki sayının işaretini değiştir.", o: "5 − (−3) = 5 + (+3)" },
    { n: 2, b: "İşaretler aynıysa topla.", k: "İşareti koru.", o: "(−3) + (−4) = −7" },
    { n: 3, b: "İşaretler farklıysa işaretsiz bak, büyükten küçüğü çıkar.", k: "Büyüğün işaretini koy.", o: "(−7) + 3 = −4" }
  ];
  // Artı ve eksi gerçek hayatta (u1k1'in önünde): kelimeden sayıya. Kelimeler u1k1 kartıyla (kitap s. 20) ve Dedektifin kartıyla aynı.
  const BC_SEV_ISARET = [
    { no: 1, ad: "Kelimeden sayıya", kelime: true, satir: [1, 2, 3], ornek: "deniz seviyesinin 8 metre altı = −8", aciklama: "Problemlerde “eksi” kelimesi pek yazmaz; işareti kelimeden bulursun. Önce işareti seç, sonra sayıyı tuşlarla yaz." }
  ];
  const BC_KART_ISARET = [
    { n: 1, b: "Altı, borç, gider, zarar → eksi (−).", k: "Azaldıysa da eksi: düştü, kaybetti, harcadı, aşağı indi.", o: "deniz seviyesinin 8 m altı = −8" },
    { n: 2, b: "Üstü, alacak, gelir, kâr → artı (+).", k: "Arttıysa da artı: yükseldi, kazandı, yükledi, borcunu ödedi.", o: "zemin katın 3 kat üstü = +3" },
    { n: 3, b: "Deniz seviyesi, zemin kat, 0 °C başlangıç çizgisidir: 0.", k: "Sıfırın işareti yoktur. Sayı doğrusunda eksiler (negatif) 0'ın solunda, artılar (pozitif) sağında.", o: "zemin kat = 0" }
  ];
  // Uzaklığı zıplayarak say (u1k3 Mutlak Değer'in önünde; 7 Aralık 2026). Kitap s. 35–38: başlangıç (referans) noktası, hata miktarı, |a| = 0'a uzaklık.
  // Ela sayı doğrusunda önce başlangıca, sonra birer birer zıplayarak sayıya dokunur (kademeli: art arda 6 doğruda kapanır), sonra uzaklığı tuşla yazar.
  // Kart sözleri u1k3'ün "akılda kalsın"larıyla aynı: Önce başlangıcı bul · Mutlak değer = 0'a uzaklık · Az ya da çok, uzaklık aynı · İşareti sil, sayı kalır · Mutlak değer hiç eksi olmaz · İki cevap: sağda ve solda.
  const BC_SEV_UZAK = [
    { no: 1, ad: "0'a uzaklık", uzak: true, satir: [1, 2, 3, 4], ornek: "−4 sayısı 0'a 4 birim uzakta", aciklama: "Önce başlangıca (0) dokun, sonra sayıya kadar birer birer zıpla. Kaç zıpladıysan uzaklık o kadar." },
    { no: 2, ad: "Mutlak değer", uzak: true, satir: [2, 3, 4], ornek: "|−5| = 5", aciklama: "Mutlak değer = 0'a uzaklık. Mutlak değeri verilen sayıyı da bulacaksın: iki cevap var, sağda ve solda." },
    { no: 3, ad: "Başlangıç noktası", uzak: true, satir: [1, 2, 3, 4], ornek: "hedef 200 g, paket 197 g → hata miktarı 3 g", aciklama: "Başlangıç her zaman 0 değil: kahvede hedef 200 gram, saatte doğru saat. Arada yer mi, uzaklık mı soruluyor, dikkat!" }
  ];
  const BC_KART_UZAK = [
    { n: 1, b: "Önce başlangıcı bul.", k: "Sayı doğrusunda başlangıç 0'dır; altı eksi, üstü artı. Kahvede hedef 200 gram ise başlangıç 200'dür.", o: "zemin kat = 0" },
    { n: 2, b: "Başlangıçtan sayıya birer birer zıpla, zıplamaları say.", k: "Uzaklık = zıplama sayısı. Mutlak değer = 0'a uzaklık.", o: "0'dan −4'e 4 zıplama" },
    { n: 3, b: "Az ya da çok, uzaklık aynı.", k: "|−4| = |+4| = 4. İşareti sil, sayı kalır.", o: "197 g da 203 g da 200 grama 3 gram uzak" },
    { n: 4, b: "Mutlak değer hiç eksi olmaz.", k: "|0| = 0. İki cevap: sağda ve solda. Mutlak değeri 4 olan iki sayı var: 4 ve −4.", o: "|−7| = 7" }
  ];
  // Çarpım tablosu (u1k7 Çarpma ve Bölme'nin önünde; 7 Aralık 2026). Ela çarpımları katları sayarak buluyor: bilmediği çarpımı bildiğinden türetmeyi öğrensin.
  // Kart 1. satırı u1k7'nin 1. kavramıyla aynı söz ("Kaç kere? Neyi? Topla"). Yanlış yaptığı çarpımlar (k.zor) sonraki turlarda yeniden gelir.
  const BC_SEV_TABLO = [
    { no: 1, ad: "Kolay çarpımlar", genel: "tablo", satir: [1, 2, 3], ornek: "4 · 5 = 20", aciklama: "1, 2, 3, 4, 5 ve 10'luk çarpımlar. Sıra fark etmez: 3 · 8 = 8 · 3. Cevabı tuşlarla yaz." },
    { no: 2, ad: "Zor çarpımlar", genel: "tablo", satir: [2, 3], ornek: "7 · 8 = 5 · 8 + 8 + 8 = 56", aciklama: "6, 7, 8 ve 9'luk çarpımlar. Bilmediğini bildiğinden bul: 5'liden başla; 9'luda 10'ludan bir grup eksik. Arada kolay çarpım da gelir." },
    { no: 3, ad: "Bölme = ters çarpma", genel: "tablo", satir: [4, 2, 3], ornek: "56 ÷ 7 = 8, çünkü 7 · 8 = 56", aciklama: "Bölmeyi çarpmayla çöz: 56 ÷ 7 → 7 kere kaç 56 eder? Arada çarpma da gelir." }
  ];
  const BC_KART_TABLO = [
    { n: 1, b: "Çarpma tekrarlı toplamadır.", k: "4 · 3 = 3 + 3 + 3 + 3. Kaç kere? Neyi? Topla.", o: "4 · 3 = 12" },
    { n: 2, b: "Sıra fark etmez.", k: "3 · 8 = 8 · 3. Kolay olanı düşün: 10'lu, 5'li, 2'li.", o: "9 · 2 = 2 · 9 = 18" },
    { n: 3, b: "Bilmediğini bildiğinden bul: 5'liden başla.", k: "7 · 8 = 5 · 8 + 8 + 8 = 40 + 16. 9'luda 10'ludan bir grup eksik: 9 · 6 = 60 − 6.", o: "7 · 8 = 56 &nbsp;|&nbsp; 9 · 6 = 54" },
    { n: 4, b: "Bölme ters çarpmadır.", k: "56 ÷ 7 → 7 kere kaç 56 eder? 7 · 8 = 56, cevap 8.", o: "56 ÷ 7 = 8" }
  ];
  // Çarpma ve bölmede işaret (u1k7'nin önünde, Çarpım tablosundan sonra). Uzman önerisi (7 Aralık 2026): ilk adım "Bu toplama mı, çarpma mı?" —
  // u1k6'nın "işaretler aynıysa topla" kuralı ile u1k7'nin "aynı işaret → artı" kuralı karışmasın. Kart 3. satırı toplama kartıyla aynı söz.
  const BC_SEV_CARPMA = [
    { no: 1, ad: "Çarpmada işaret", genel: "carpma", satir: [1, 2, 3], ornek: "(−3) · (−4) = +12", aciklama: "Önce işleme bak: çarpma mı, toplama mı? Çarpmada aynı işaret artı, farklı işaret eksi. Arada toplama da gelir: dikkat!" },
    { no: 2, ad: "Bölmede de aynı kural", genel: "carpma", satir: [1, 2, 4], ornek: "(−24) ÷ 8 = −3", aciklama: "Bölme ÷, : ya da kesir çizgisiyle yazılır. İşaret kuralı çarpmadakiyle aynı. Arada çarpma da gelir." },
    { no: 3, ad: "Karışık: toplama mı, çarpma mı?", genel: "carpma", satir: [1, 2, 3, 4], ornek: "(−3) + (−4) = −7 ama (−3) · (−4) = +12", aciklama: "Toplama, çarpma ve bölme karışık. Kural işleme göre değişir: önce işleme bak." }
  ];
  const BC_KART_CARPMA = [
    { n: 1, b: "Önce işleme bak: toplama mı, çarpma ya da bölme mi?", k: "Kural işleme göre değişir.", o: "(−3) + (−4) ile (−3) · (−4) farklı" },
    { n: 2, b: "Çarpma ve bölmede: işaretsiz çarp ya da böl, sonra işareti koy.", k: "Aynı işaret → artı. Farklı işaret → eksi.", o: "(−3) · (−4) = +12 ve (−6) · 3 = −18" },
    { n: 3, b: "Toplamada başka kural: işaretler aynıysa topla, işareti koru.", k: "Farklıysa işaretsiz bak, büyükten küçüğü çıkar, büyüğün işaretini koy.", o: "(−3) + (−4) = −7" },
    { n: 4, b: "Bölme ÷, : ya da kesir çizgisiyle yazılır.", k: "Hepsi aynı bölme. Bölen 0 olamaz.", o: "(−12) ÷ 3 = (−12) : 3 = −4" }
  ];
  // Kesir parçaları ve denk kesir (u1k2 Rasyonel Sayılar'ın önünde; 7 Aralık 2026). u1k2'nin ve u1k4'ün Hazır mısın? maddelerini hazırlar: pay–payda,
  // bileşik ↔ tam sayılı kesir, genişletme (paydayı 10 ve 100 yapmak dahil), sadeleştirme. Kart sözleri u1k2/u1k4 "akılda kalsın"larıyla aynı
  // ("Payda: kaç parça? Pay: kaç aldık?", "Böl: bölüm tam, kalan pay", "Üstü ve altı aynı sayıyla çarp", "Üstü ve altı aynı sayıya böl").
  // Kesir cevapları tuş takımının kutularına yazılır (pay, payda; tam sayılı kesirde tam kısım da): genel soru akışı, q.kesir.
  const BC_SEV_KESIR = [
    { no: 1, ad: "Parçayı kesirle yaz", genel: "kesir", satir: [1], ornek: fx("5 eş parçadan 2'si boyalı → [[2/5]]"), aciklama: "Şekle bak: payda bütünün kaç eş parça olduğu, pay boyalı parçalar. Soruyu dikkatle oku: bazen boyanmayan kısım sorulur. Cevabı kutulara yaz." },
    { no: 2, ad: "Bütünden fazla", genel: "kesir", satir: [1, 2], ornek: fx("[[7/4]] = [[1 3/4]]"), aciklama: "Pay paydadan büyükse bileşik kesir. Tam sayılı kesre çevir ya da geri çevir. Arada parça sorusu da gelir." },
    { no: 3, ad: "Genişlet", genel: "kesir", satir: [3], ornek: fx("[[2/3]] = [[8/12]]"), aciklama: "Paydaya bak: kaç katına çıktı? Payı da o sayıyla çarp. Paydayı 10 ya da 100 yapan sorular da var. Arada bileşik kesir de gelir." },
    { no: 4, ad: "Sadeleştir", genel: "kesir", satir: [4, 3], ornek: fx("[[6/9]] = [[2/3]]"), aciklama: "Üstü ve altı aynı sayıya böl, en sade hâle kadar. Arada genişletme de gelir: çarp mı, böl mü?" }
  ];
  const BC_KART_KESIR = [
    { n: 1, b: "Payda: bütün kaç eş parça? Pay: kaç parça aldık?", k: "Payda altta, pay üstte. Soruyu oku: boyalı mı, boyanmayan mı?", o: fx("5 eş parçadan 2'si → [[2/5]]") },
    { n: 2, b: "Pay paydadan büyükse bütünden fazladır: bileşik kesir.", k: "Tam sayılı kesre çevir: payı paydaya böl. Bölüm tam, kalan pay, payda aynı. Geri çevirirken: tam · payda + pay.", o: fx("[[7/4]] = [[1 3/4]]") },
    { n: 3, b: "Genişlet: üstü ve altı aynı sayıyla çarp.", k: "Önce paydaya bak: kaç katına çıktı? Pay da o kadar. Ekleme yok, çarpma var. Değer değişmez: denk kesir.", o: fx("[[1/2]] = [[5/10]]") },
    { n: 4, b: "Sadeleştir: üstü ve altı aynı sayıya böl.", k: "Önce 2, 3 ve 5'i dene. Artık birlikte bölünemiyorsa en sade hâl.", o: fx("[[6/9]] = [[2/3]]") }
  ];
  // Sağdaki büyüktür (u1k5 Karşılaştırma ve Sıralama'nın önünde; 7 Aralık 2026). Yalnız u1k5'in hazırladığını içerir: sayı doğrusunda yer,
  // negatif < 0 < pozitif, eksiler ters sıralanır (0'a uzak olan küçük), <, >, = sembolleri (kitap Uygulayalım 20), dikey sayı doğrusu (s. 54), sıralama.
  // Payda/pay eşitleme ve kısa yollar konunun işi (u1k5 Hazır mısın? kalır: payda eşitleme, kesirden ondalığa). Kart sözleri u1k5 akılda kalsın'larıyla aynı.
  // Cevap tuşla değil: sembol (<, >, =), sayı seçimi ya da sırayla dokunma (genel soru akışı, q.secim / q.sira).
  const BC_SEV_KARSI = [
    { no: 1, ad: "Sağdaki büyük", genel: "karsi", satir: [1, 4], ornek: "+1 &gt; −3 · −5 &lt; −2", aciklama: "İki sayıyı sayı doğrusunda bul: sağdaki büyük. Boşluğa &lt;, &gt; ya da = koy. Arada iki eksi sayı da gelir." },
    { no: 2, ad: "Eksiler ters sıralanır", genel: "karsi", satir: [3, 2], ornek: "5 &lt; 8 ama −8 &lt; −5", aciklama: "İki eksi sayıdan 0'a daha uzak olan küçük. Önce işaretlere bak. Arada işaretleri farklı ya da ikisi de artı sayılar da gelir." },
    { no: 3, ad: "Kesirde ve ondalıkta da", genel: "karsi", satir: [2, 3], ornek: fx("[[−5/7]] &lt; [[−3/7]] · [[1/100]] &gt; [[−50/3]]"), aciklama: "Kural aynı: işaretler farklıysa hesap yok, eksi olan küçük. İkisi de eksiyse 0'a uzak olan küçük. Bazen iki kesir denktir: =." },
    { no: 4, ad: "Sırala ve dikey sayı doğrusu", genel: "karsi", satir: [1, 3], ornek: "−6 &lt; −1 &lt; 2 &lt; 5", aciklama: "Dört sayıyı sırayla dokunarak sırala. Deniz, asansör ve termometre sorularında yukarıdaki büyük, aşağıdaki küçük." }
  ];
  const BC_KART_KARSI = [
    { n: 1, b: "Sağdaki büyük.", k: "Sağa gittikçe sayılar büyür, sola gittikçe küçülür. Dikey sayı doğrusunda yukarıdaki büyük: daha derin, daha aşağıda, daha soğuk olan küçük.", o: "+1 &gt; −3 · −5 &lt; −2" },
    { n: 2, b: "Negatif &lt; 0 &lt; pozitif.", k: "Her pozitif sayı her negatif sayıdan büyüktür. İşaretler farklıysa hesap yok.", o: fx("[[1/100]] &gt; [[−50/3]]") },
    { n: 3, b: "Eksiler ters sıralanır.", k: "İki negatif sayıdan 0'a daha uzak olan küçüktür: 5 &lt; 8 ama −8 &lt; −5.", o: "−12 &lt; −7" },
    { n: 4, b: "&lt; küçüktür, &gt; büyüktür, = eşittir.", k: "Önce hangisi büyük, onu bul. Küçük sayı solda ise &lt;, büyük sayı solda ise &gt; gelir. İkisi aynıysa =.", o: "−5 &lt; 7 · −4 = −4" }
  ];
  // Payda kapısı (u1k8 Rasyonel Sayılarla Toplama ve Çıkarma'nın önünde; 7 Aralık 2026). Ela rasyonel toplamada payda eşitlemeyi atlıyor (Kemal, 6 Aralık).
  // Yalnız u1k8'in hazırladığı: payda aynıysa payları topla/çıkar (payda kalır), farklıysa önce payda (ortak payda: büyük paydanın katlarını say — u1k8 çözümüyle
  // aynı söz), genişlet, sonra pay; eksi işareti paya aittir (tam sayı kuralı). Çıkarmayı çevirme ve tam sayılı kesirler konunun işi. Paydaların ~%40'ı eşit (uzman).
  // Kart sözleri u1k8 akılda kalsın'larıyla aynı ("Payda sabit, paylar toplanır", "Önce payda, sonra pay", "Eksi işareti paya aittir"). Cevap kesir kutularına
  // (4. seviyede kutunun önünde işaret: eksi tuşu).
  const BC_SEV_PAYDA = [
    { no: 1, ad: "Kapı açık: payda aynı", genel: "payda", satir: [1], ornek: fx("[[2/7]] + [[3/7]] = [[5/7]]"), aciklama: "Paydalar aynıysa kapı açık: payda aynı kalır, payları topla ya da çıkar. Paydalar hiç toplanmaz. Cevabı kutulara yaz." },
    { no: 2, ad: "Kapıyı aç: büyük payda", genel: "payda", satir: [2, 3], ornek: fx("[[1/2]] + [[1/4]] = [[2/4]] + [[1/4]] = [[3/4]]"), aciklama: "Önce kapıya bak: paydalar aynı mı? Farklıysa ortak payda büyük payda olabilir: paydası küçük olan kesri genişlet, sonra payları topla. Arada paydası aynı sorular da gelir." },
    { no: 3, ad: "İki kesri de genişlet", genel: "payda", satir: [2, 3], ornek: fx("[[1/2]] + [[1/3]] = [[3/6]] + [[2/6]] = [[5/6]]"), aciklama: "Büyük paydanın katlarını say, küçük payda da tam bölünce dur: ortak payda. İki kesri de genişlet. Arada paydası aynı sorular da gelir." },
    { no: 4, ad: "Eksi kesirler", genel: "payda", satir: [4, 2], ornek: fx("([[-1/6]]) + ([[-2/6]]) = [[-3/6]]"), aciklama: "Kapı kuralı aynı. Eksi işareti paya aittir: payları tam sayı kuralıyla topla. Sonuç eksiyse eksi tuşuna bas." }
  ];
  const BC_KART_PAYDA = [
    { n: 1, b: "Kapıya bak: paydalar aynı mı? Aynıysa payda sabit, paylar toplanır.", k: "Payda aynı kalır; paydalar hiç toplanmaz. Çıkarmada payları çıkar.", o: fx("[[2/7]] + [[3/7]] = [[5/7]]") },
    { n: 2, b: "Paydalar farklıysa kapı kapalı: önce payda, sonra pay.", k: "Büyük paydanın katlarını say; küçük paydanın da tam böldüğü ilk kat ortak paydadır.", o: fx("[[1/2]] ve [[1/4]] → 4; [[1/2]] ve [[1/3]] → 6") },
    { n: 3, b: "Genişlet: üstü ve altı aynı sayıyla çarp.", k: "Payda kaç katına çıktıysa pay da o kadar. Sonra payları topla, payda ortak payda kalır.", o: fx("[[1/2]] + [[1/4]] = [[2/4]] + [[1/4]] = [[3/4]]") },
    { n: 4, b: "Eksi işareti paya aittir: payları tam sayı kuralıyla topla.", k: "İşaretler aynıysa topla, işareti koru. Farklıysa işaretsiz bak, büyükten küçüğü çıkar, büyüğün işaretini koy.", o: fx("([[-1/6]]) + ([[-2/6]]) = [[-3/6]]") }
  ];
  // Hangi kural? (7 Aralık 2026). Ela rasyonel çarpma ile bölmeyi karıştırıyor, toplamada payda eşitlemeyi atlıyor (Kemal, 6 Aralık). İki parça, her biri kendi konusunun önünde:
  // "kural" u1k9 Rasyonel Sayılarla Çarpma'nın önünde (pay paya, payda paydaya; çapraz sadeleştirme; işaret — arada toplama/çıkarma: payda kapısı),
  // "kuralb" u1k11 Rasyonel Sayılarla Bölme'nin önünde (ters çevir, kaç tane sığar, koru-çevir-ters çevir — arada çarpma ve toplama). Her soruda 1. adım "Hangi kural?".
  // Kart sözleri u1k8/u1k9/u1k11 akılda kalsın'larıyla aynı ("Payda sabit, paylar toplanır", "Pay paya, payda paydaya", "Önce sadeleştir, sonra çarp", "Önce işaret, sonra kesir",
  // "Koru, çevir, ters çevir", "Pay ile payda yer değiştirir"). Satır numaraları parça parça farklı: KR_M.
  const BC_SEV_KURAL = [
    { no: 1, ad: "Pay paya, payda paydaya", genel: "kural", satir: [1, 2, 3], ornek: fx("[[2/3]] · [[4/5]] = [[8/15]]"), aciklama: "Önce işleme bak. Çarpmada paydaları eşitlemek yok: payları çarp, paydaları çarp. Arada toplama ve çıkarma da gelir: orada payda kapısı!" },
    { no: 2, ad: "Önce çapraz sadeleştir", genel: "kural", satir: [1, 2, 3], ornek: fx("[[3/4]] · [[2/9]] = [[1/2]] · [[1/3]] = [[1/6]]"), aciklama: "Çarpmadan önce bir kesrin payını ve öbür kesrin paydasını aynı sayıya böl. Sayılar küçülür. Arada toplama da gelir." },
    { no: 3, ad: "Önce işaret, sonra kesir", genel: "kural", satir: [1, 2, 3, 4], ornek: fx("([[-2/3]]) · ([[-3/4]]) = [[1/2]]"), aciklama: "Eksi kesirler ve tam sayılar. Çarpmada aynı işaret artı, farklı işaret eksi. Toplamada başka kural: eksi işareti paya aittir. Sonuç eksiyse eksi tuşuna bas." }
  ];
  const BC_KART_KURAL = [
    { n: 1, b: "Önce işleme bak: toplama-çıkarma mı, çarpma mı?", k: "Kesirlerde kural işleme göre değişir.", o: fx("[[1/5]] + [[2/5]] ile [[1/5]] · [[2/5]] farklı") },
    { n: 2, b: "Toplama ve çıkarmada payda kapısı: önce payda, sonra pay.", k: "Paydalar aynıysa payda sabit, paylar toplanır; paydalar hiç toplanmaz. Eksi işareti paya aittir: işaretler aynıysa topla, işareti koru.", o: fx("[[1/5]] + [[2/5]] = [[3/5]]") },
    { n: 3, b: "Çarpmada pay paya, payda paydaya.", k: "Paydaları eşitlemek yok. Sadeleşen varsa önce çapraz sadeleştir. Tam sayının paydası 1'dir.", o: fx("[[1/5]] · [[2/5]] = [[2/25]]") },
    { n: 4, b: "Çarpmada önce işaret, sonra kesir.", k: "Aynı işaret → artı, farklı işaret → eksi. Toplamada başka kural (2. satır).", o: fx("([[-1/2]]) · [[3/5]] = [[-3/10]]") }
  ];
  const BC_SEV_KURALB = [
    { no: 1, ad: "Ters çevir", genel: "kuralb", satir: [4], ornek: fx("[[3/5]] → [[5/3]] &nbsp;|&nbsp; 6 ÷ [[1/2]] = 12"), aciklama: fx("Bir kesrin tersi: pay ile payda yer değiştirir, işaret aynı kalır. Tam sayıyı önce [[5/1]] gibi yaz. “İçinde kaç tane sığar?” soruları da var.") },
    { no: 2, ad: "Koru, çevir, ters çevir", genel: "kuralb", satir: [1, 3, 4], ornek: fx("[[2/3]] ÷ [[4/5]] = [[2/3]] · [[5/4]] = [[5/6]]"), aciklama: "Bölmeyi çarpma yap: birinci sayıyı koru, ÷ yerine · yaz, ikinci sayıyı ters çevir, sonra çarp. Arada çarpma ve toplama da gelir: orada ters çevirme yok!" },
    { no: 3, ad: "Karışık ve işaret", genel: "kuralb", satir: [1, 2, 3, 4, 5], ornek: "÷, · ve + karışık", aciklama: "Bölme, çarpma ve toplama karışık; eksi kesirler de var. Önce işleme bak, sonra işarete. Sonuç eksiyse eksi tuşuna bas." }
  ];
  const BC_KART_KURALB = [
    { n: 1, b: "Önce işleme bak: toplama-çıkarma mı, çarpma mı, bölme mi?", k: "Kesirlerde kural işleme göre değişir.", o: fx("[[1/2]] · [[2/3]] ile [[1/2]] ÷ [[2/3]] farklı") },
    { n: 2, b: "Toplama ve çıkarmada payda kapısı: önce payda, sonra pay.", k: "Paydalar aynıysa payda sabit, paylar toplanır; paydalar hiç toplanmaz. Eksi işareti paya aittir: işaretler aynıysa topla, işareti koru.", o: fx("[[1/5]] + [[2/5]] = [[3/5]]") },
    { n: 3, b: "Çarpmada pay paya, payda paydaya.", k: "Paydaları eşitlemek yok. Sadeleşen varsa önce çapraz sadeleştir. Tam sayının paydası 1'dir.", o: fx("[[1/2]] · [[2/3]] = [[1/3]]") },
    { n: 4, b: "Bölme: içinde kaç tane sığar? Koru, çevir, ters çevir.", k: "Birinci sayıyı koru, ÷ yerine · yaz, ikinci sayıyı ters çevir: pay ile payda yer değiştirir, işaret aynı kalır.", o: fx("[[4/9]] ÷ [[7/3]] = [[4/9]] · [[3/7]]") },
    { n: 5, b: "Çarpma ve bölmede önce işaret, sonra kesir.", k: "Aynı işaret → artı, farklı işaret → eksi. Toplamada başka kural (2. satır).", o: fx("([[-1/2]]) ÷ [[2/3]] = [[-3/4]]") }
  ];
  // Üs = kaç kere çarpılır (u1k10 Üslü İfadeler'in önünde; 7 Aralık 2026). Ela'nın beklenen hatası: 5⁴ = 5 · 4 (üssü çarpan sanmak). Yalnız u1k10'un hazırladığı:
  // üslü yazılış (taban, üs), değer (uzun yaz, art arda çarp), 1/0/üs 1, eksi tabanda eksileri say, parantez yoksa eksi dışarıda, kesrin kuvveti.
  // Kart sözleri u1k10 akılda kalsın'larıyla aynı ("Kaç kere çarpıldı? Üste yaz", "Taban altta, üs üstte", "5⁴, 5 · 4 değildir!", "1 hep 1, 0 hep 0",
  // "Çift üs artı, tek üs eksi", "Parantez yoksa eksi dışarıda", "Pay da payda da kuvvetlenir"). "Kaç kere çarpıldı" hep çarpılan sayının kaç tane olduğu (çarpı işaretleri değil).
  const BC_SEV_US = [
    { no: 1, ad: "Kaç kere çarpıldı?", genel: "us", satir: [1, 2], ornek: fx("5 · 5 · 5 = 5[[u:3]] = 125"), aciklama: "Üs, tabanın kaç kere çarpıldığını söyler. Uzun yaz, ikişer ikişer çarp. Arada düz çarpma da gelir: 5 · 3 ile 5[[u:3]] farklı!" },
    { no: 2, ad: "Eksi taban: eksileri say", genel: "us", satir: [2, 3], ornek: fx("(−2)[[u:3]] = −8 &nbsp;|&nbsp; (−2)[[u:4]] = 16"), aciklama: "Taban eksiyse eksileri say: üs çiftse sonuç artı, tekse eksi. Parantez yoksa eksi dışarıda: −3[[u:2]] = −9. Sonuç eksiyse eksi tuşuna bas." },
    { no: 3, ad: "Kesrin kuvveti", genel: "us", satir: [2, 3, 4], ornek: fx("([[2/3]])[[u:2]] = [[4/9]]"), aciklama: "Kesir parantez içinde: pay da payda da kuvvetlenir. Cevabı kutulara yaz. Eksi kesirler ve eksi tabanlı sayılar da gelir." }
  ];
  const BC_KART_US = [
    { n: 1, b: "Kaç kere çarpıldı? Üste yaz.", k: "Taban altta: tekrar tekrar çarpılan sayı. Üs üstte: o sayıdan kaç tane çarpıldığı (çarpı işaretlerini değil, sayıları say).", o: fx("5 · 5 · 5 · 5 = 5[[u:4]]") },
    { n: 2, b: fx("5[[u:4]], 5 · 4 değildir! Uzun yaz, ikişer ikişer çarp."), k: "Tabanı üs kadar yaz, aralarına çarpı koy. Üs 1 ise sayı kendisi kalır; 1 hep 1, 0 hep 0.", o: fx("5[[u:4]] = 5 · 5 · 5 · 5 = 625") },
    { n: 3, b: "Eksi tabanda eksileri say: çift üs artı, tek üs eksi.", k: "Parantez yoksa eksi dışarıda: üs yalnız sayıya aittir.", o: fx("(−3)[[u:2]] = 9 ama −3[[u:2]] = −9") },
    { n: 4, b: "Kesrin kuvvetinde pay da payda da kuvvetlenir.", k: "Kesir parantez içinde: payı üs kadar çarp, paydayı üs kadar çarp.", o: fx("([[2/3]])[[u:2]] = [[2/3]] · [[2/3]] = [[4/9]]") }
  ];
  // İşlem sırası (u1k12 Çok Adımlı İşlemler'in önünde; 7 Aralık 2026). Sözler u1k12 kavram kartlarıyla birebir (kitap s. 109, 111): merdiven, kardeşler soldan sağa,
  // önce parantezin içi, kesir çizgisi. Her soruda önce "sıradaki işlem hangisi?" (şıklar ifadenin içinden), sonra hesap (tuş takımı).
  const BC_SEV_SIRA = [
    { no: 1, ad: "Önce çarp-böl", genel: "sira", satir: [1, 3], ornek: "2 + 3 · 4 = 2 + 12 = 14", aciklama: "Çarpma ve bölme, toplama ve çıkarmadan önce yapılır. Her soruda önce sıradaki işlemi seç, sonra hesapla. Arada kardeşler de gelir: 10 − 6 + 2." },
    { no: 2, ad: "Kardeşler: soldan sağa", genel: "sira", satir: [1, 3], ornek: "20 ÷ 4 · 5 = 5 · 5 = 25", aciklama: "Çarpma ile bölme kardeş, toplama ile çıkarma kardeş. Yan yana gelince yazıyı okur gibi soldan sağa git." },
    { no: 3, ad: "Parantez ve üs", genel: "sira", satir: [1, 2, 3], ornek: fx("(2 + 1)[[u:2]] = 3[[u:2]] = 9 &nbsp;|&nbsp; 2 + 1[[u:2]] = 3"), aciklama: "Parantezin içinde işlem varsa önce o yapılır; parantezin üssü varsa önce içi, sonra kuvvet. Parantez yoksa üs yalnız önündeki sayıya aittir. (−3) gibi parantez yalnız işarettir." },
    { no: 4, ad: "Karışık", genel: "sira", satir: [1, 2, 3], ornek: "3 + 2 · (7 − 4) = 3 + 2 · 3 = 9", aciklama: "Üç işlemli ifadeler; arada eksi sayılar da gelir. Her adımda merdivene bak. Sonuç eksiyse eksi tuşuna bas." },
    { no: 5, ad: "Kesir çizgisi", genel: "sira", satir: [1, 2, 3, 4], ornek: "üstte 3 + 9, altta 2 · 3 → 12 ÷ 6 = 2", aciklama: "Kesir çizgisi üstü ve altı ayırır: önce üst, sonra alt, en son böl. Arada karışık sorular da gelir." }
  ];
  const BC_KART_SIRA = [
    { n: 1, b: "Merdiveni yukarıdan in: üs, parantez, çarp-böl, topla-çıkar.", k: "Her adımda yalnız bir işlem yap, ifadeyi yeniden yaz, sonra sıradaki basamağa bak.", o: "2 + 3 · 4 = 2 + 12 = 14" },
    { n: 2, b: "Önce parantezin içi.", k: "Parantez “bunu önce yap” demektir. Parantezin üssü varsa önce içi, sonra kuvvet. (−3) gibi parantez yalnız sayının işaretini gösterir.", o: fx("(2 + 1)[[u:2]] = 9 ama 2 + 1[[u:2]] = 3") },
    { n: 3, b: "Kardeşler: soldan sağa.", k: "Çarpma ile bölme kardeş, toplama ile çıkarma kardeş. Yan yana gelince yazıyı okur gibi soldan sağa git.", o: "20 ÷ 4 · 5 = 5 · 5 = 25" },
    { n: 4, b: "Kesir çizgisi: önce üst, sonra alt, en son böl.", k: "Kesir çizgisi, üstü ve altı ayrı parantezlere almak gibidir.", o: "üstte 3 + 9, altta 2 · 3 → 12 ÷ 6 = 2" }
  ];
  const BC_TANIM = {
    toplama: { sev: BC_SEV_TOPLAMA, kart: BC_KART_TOPLAMA, kartAlt: "Toplama ve çıkarmada", baslik: "Tam Sayılarla Toplama ve Çıkarma", anlat: () => BC_ANLAT_TOPLAMA,
      giris: "Burada her gün biraz alıştırma yapacağız. Hep aynı kartı kullanıyoruz: önce kurala bak, sonra hesapla. Cevabını tuşlarla yaz. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Tam sayılarla toplama ve çıkarma artık senin işin." },
    isaret: { tamamHepsi: true, sev: BC_SEV_ISARET, kart: BC_KART_ISARET, kartAlt: "Artı ve eksi sayılarda", baslik: "Artı ve Eksi Gerçek Hayatta", anlat: () => BC_ANLAT_ISARET,
      giris: "Eksi sayılar hayatın içinde: deniz, asansör, termometre, okul kartı. Kelimeden işareti bulup sayıyı yazacağız. Kart hep yanında. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Artık artıyı ve eksiyi her yerde tanıyorsun." },
    uzaklik: { sev: BC_SEV_UZAK, kart: BC_KART_UZAK, kartAlt: "Uzaklıkta ve mutlak değerde", baslik: "Uzaklığı Zıplayarak Say", anlat: () => BC_ANLAT_UZAK,
      giris: "Bir sayı başlangıçtan ne kadar uzak? Sayı doğrusunda zıplayarak sayacağız: önce başlangıca dokun, sonra birer birer zıpla. Kart hep yanında. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Uzaklığı zıplayarak saymayı artık biliyorsun; mutlak değer konusu seni bekliyor." },
    tablo: { sev: BC_SEV_TABLO, kart: BC_KART_TABLO, kartAlt: "Çarpım tablosunda", baslik: "Çarpım Tablosu", anlat: () => BC_ANLAT_TABLO,
      hataAd: { topla: "çarpma tekrarlı toplamadır (1. satır)", grup: "grupları saymak (3. satır)", tablo: "bildiğinden başlamak (3. satır)", bolme: "bölmeyi çarpmayla kontrol etmek (4. satır)", turet: "bildiğin çarpımdan başlamak (3. satır)", ters: "bölmeyi çarpmaya çevirmek (4. satır)" },
      giris: "Çarpımları tek tek saymana gerek yok. Bilmediğini bildiğinden bulacağız: 5'liden, 10'ludan başlayıp ekleyerek. Yanlış yaptığın çarpımlar sonra yine gelir. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Çarpım tablosu artık elinin altında; sıra işaretlerde." },
    carpma: { sev: BC_SEV_CARPMA, kart: BC_KART_CARPMA, kartAlt: "Çarpma ve bölmede işaret", baslik: "Çarpma ve Bölmede İşaret", anlat: () => BC_ANLAT_CARPMA,
      hataAd: { islem: "önce işleme bakmak: toplama mı, çarpma mı (1. satır)", isaret: "çarpma ve bölmede işaret (2. satır)", tablo: "işaretsiz çarpmak ya da bölmek (2. satır)", toplama: "toplama kuralı (3. satır)", kural: "toplama kuralı (3. satır)" },
      giris: "Toplamayı biliyorsun; şimdi çarpma ve bölme. Her soruda önce işleme bakacağız, çünkü kural işleme göre değişir. Kart hep yanında. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Toplama mı, çarpma mı, artık ayırt ediyorsun; konu seni bekliyor." },
    kesir: { sev: BC_SEV_KESIR, kart: BC_KART_KESIR, kartAlt: "Kesirlerde", baslik: "Kesir Parçaları ve Denk Kesir", anlat: () => BC_ANLAT_KESIR,
      hataAd: { payda: "paydayı bulmak: bütün kaç eş parça (1. satır)", pay: "payı saymak (1. satır)", ters: "pay üstte, payda altta (1. satır)", oku: "soruyu okumak: boyalı mı, boyanmayan mı (1. satır)",
        tam: "tam kısmı bulmak (2. satır)", kalan: "kalanı paya yazmak (2. satır)", yer: "bölüm tam, kalan pay (2. satır)", bolme: "payı paydaya bölmek (2. satır)", unut: "tam · payda + pay (2. satır)", carp: "tam · payda + pay (2. satır)",
        kat: "kaç katına çıktığını bulmak (3. satır)", topla: "genişletmede çarpma var, ekleme yok (3. satır)", carpan: "payı da aynı sayıyla çarpmak (3. satır)", ayni: "üstü ve altı birlikte değişir (3. ve 4. satır)", genhesap: "üstü ve altı aynı sayıyla çarpmak (3. satır)",
        bolen: "ortak böleni bulmak (4. satır)", yarim: "en sade hâle kadar bölmek (4. satır)", cikar: "sadeleştirmede bölme var, çıkarma yok (4. satır)", genis: "çarp mı, böl mü (3. ve 4. satır)", bol: "üstü ve altı aynı sayıya bölmek (4. satır)" },
      giris: "Kesirlerle tanışıyoruz: önce parçaları sayacağız, sonra aynı kesri farklı yazmayı öğreneceğiz. Cevabını kutulara yaz: üstteki kutu pay, alttaki payda. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Pay, payda, genişletme ve sadeleştirme artık senin işin; rasyonel sayılar konusu seni bekliyor." },
    karsi: { sev: BC_SEV_KARSI, kart: BC_KART_KARSI, kartAlt: "Karşılaştırmada", baslik: "Sağdaki Büyüktür", anlat: () => BC_ANLAT_KARSI,
      hataAd: { yer: "sayıyı sayı doğrusunda bulmak (1. satır)", isaret: "negatif &lt; 0 &lt; pozitif (2. satır)", eksi: "eksiler ters sıralanır (3. satır)", uzak: "0'a uzaklığı bulmak (3. satır)",
        sembol: "sembolü okumak (4. satır)", esit: "eşit mi, değil mi (4. satır)", oku: "soruyu okumak: büyük mü, küçük mü (1. satır)", sira: "sayı doğrusunda sırayla ilerlemek (1. satır)",
        uc: "en küçüğü ya da en büyüğü bulmak (1. ve 3. satır)", dikey: "dikey sayı doğrusu: yukarıdaki büyük (1. satır)", yon: "dikey sayı doğrusu: yukarıdaki büyük (1. satır)" },
      giris: "Hangi sayı büyük? Sayı doğrusu söyler: sağdaki büyük. Boşluğa &lt;, &gt; ya da = koyacağız, sonra sıralayacağız. Kart hep yanında. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Sağdaki büyük, eksiler ters sıralanır; karşılaştırma ve sıralama konusu seni bekliyor." },
    payda: { sev: BC_SEV_PAYDA, kart: BC_KART_PAYDA, kartAlt: "Kesirlerde toplama ve çıkarmada", baslik: "Payda Kapısı", anlat: () => BC_ANLAT_PAYDA,
      hataAd: { payda: "paydalar hiç toplanmaz (1. satır)", kal: "payda aynı kalır (1. satır)", kapi: "kapıya bakmak: paydalar aynı mı (1. ve 2. satır)", esitle: "önce paydaları eşitlemek (2. satır)",
        ortak: "ortak paydayı bulmak (2. satır)", carp: "toplamada çarpma yok: önce paydaları eşitle (2. satır)", genis: "payı da genişletmek (3. satır)", islem: "işleme bakmak: toplama mı, çıkarma mı (1. satır)",
        isaret: "payları tam sayı kuralıyla toplamak: işaretler aynı mı, farklı mı (4. satır)", hesap: "payları dikkatle toplamak (1. ve 3. satır)" },
      giris: "Kesirleri toplamadan önce bir kapıdan geçeriz: payda kapısı. Paydalar aynıysa kapı açık; farklıysa önce paydaları eşitleriz. Cevabını kutulara yaz. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Payda kapısını artık hiç atlamıyorsun; rasyonel sayılarla toplama ve çıkarma konusu seni bekliyor." },
    kural: { sev: BC_SEV_KURAL, kart: BC_KART_KURAL, kartAlt: "Kesirlerde: hangi işlem, hangi kural?", baslik: "Hangi Kural? Çarpma mı, Toplama mı?", anlat: () => BC_ANLAT_KURAL,
      hataAd: { kural: "işleme göre kuralı seçmek (1. satır)", islem: "işleme bakmak: toplama mı, çıkarma mı, çarpma mı (1. satır)", topisaret: "toplamada işaret: eksi işareti paya aittir (2. satır)", paydacarp: "çarpmada payda paydaya (3. satır)", esitleme: "çarpmada paydaları eşitlemek yok (3. satır)",
        bol: "çarpmada ters çevirme yok (3. satır)", capraz: "çapraz sadeleştirmek (3. satır)", hesap: "kuralı dikkatle uygulamak (3. satır)", isaret: "çarpmada işaret (4. satır)",
        payda: "toplamada paydalar hiç toplanmaz (2. satır)", kal: "toplamada payda aynı kalır (2. satır)", kapi: "payda kapısı (2. satır)", esitle: "toplamada önce paydaları eşitlemek (2. satır)",
        ortak: "ortak paydayı bulmak (2. satır)", genis: "payı da genişletmek (2. satır)", carp: "toplamada çarpma yok: payda kapısı (2. satır)" },
      giris: "Kesirlerde her işlemin kendi kuralı var. Her soruda önce işleme bakacağız, sonra kuralı seçeceğiz: toplamada payda kapısı, çarpmada pay paya, payda paydaya. Cevabını kutulara yaz. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Çarpmada pay paya, payda paydaya; toplamada payda kapısı. Rasyonel sayılarla çarpma konusu seni bekliyor." },
    kuralb: { sev: BC_SEV_KURALB, kart: BC_KART_KURALB, kartAlt: "Kesirlerde: hangi işlem, hangi kural?", baslik: "Hangi Kural? Çarpma mı, Bölme mi?", anlat: () => BC_ANLAT_KURALB,
      hataAd: { kural: "işleme göre kuralı seçmek (1. satır)", islem: "işleme bakmak (1. satır)", topisaret: "toplamada işaret: eksi işareti paya aittir (2. satır)", paydacarp: "çarpmada payda paydaya (3. satır)", esitleme: "çarpmada paydaları eşitlemek yok (3. satır)",
        bol: "çarpmada ters çevirme yok (3. satır)", hesap: "kuralı dikkatle uygulamak (3. ve 4. satır)", isaret: "çarpma ve bölmede işaret (5. satır)",
        cevir: "ikinci kesri ters çevirmek (4. satır)", birinci: "birinci kesri korumak (4. satır)", ikisi: "yalnız ikinci kesri ters çevirmek (4. satır)", ters: "pay ile payda yer değiştirir (4. satır)",
        tersisaret: "ters çevirince işaret aynı kalır (4. satır)", sigar: "bir bütünde kaç tane sığar (4. satır)",
        payda: "toplamada paydalar hiç toplanmaz (2. satır)", kal: "toplamada payda aynı kalır (2. satır)", kapi: "payda kapısı (2. satır)", esitle: "toplamada önce paydaları eşitlemek (2. satır)",
        ortak: "ortak paydayı bulmak (2. satır)", genis: "payı da genişletmek (2. satır)", carp: "toplamada çarpma yok: payda kapısı (2. satır)" },
      giris: "Bölme çok kolay olacak, çünkü her bölmeyi çarpmaya çevireceğiz. Önce ters çevirmeyi öğreneceğiz, sonra koru, çevir, ters çevir. Arada çarpma da gelecek: önce işleme bak! Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Toplama, çarpma, bölme: her birinin kuralını artık ayırt ediyorsun. Rasyonel sayılarla bölme konusu seni bekliyor." },
    us: { sev: BC_SEV_US, kart: BC_KART_US, kartAlt: "Üslü ifadelerde", baslik: "Üs = Kaç Kere Çarpılır?", anlat: () => BC_ANLAT_US,
      hataAd: { nokta: "çarpı işaretlerini değil, sayıları saymak (1. satır)", taban: "taban altta, üs üstte (1. satır)", deger: "üssü bulmak: kaç tane çarpılıyor (1. satır)", say: "aynı sayıdan kaç tane var, saymak (1. satır)",
        ad: "taban altta, üs üstte (1. satır)", carp: "üs çarpılmaz: uzun yaz, art arda çarp (2. satır)", ters: "taban ile üssün yerini karıştırmamak (1. satır)", eksik: "tabanı üs kadar yazmak (2. satır)",
        ozel: "1 hep 1, 0 hep 0, üs 1 ise sayı kendisi (2. satır)", duz: "üs var mı, yok mu: düz çarpmayı ayırt etmek (2. satır)", hesap: "art arda dikkatle çarpmak (2. satır)", uzun: "tabanı üs kadar yazmak (2. satır)",
        isaret: "eksileri saymak: çift üs artı, tek üs eksi (3. satır)", parantez: "parantez yoksa eksi dışarıda (3. satır)", payda: "paydayı da kuvvetlendirmek (4. satır)", pay: "payı da kuvvetlendirmek (4. satır)" },
      giris: "Aynı sayıyı tekrar tekrar çarpmanın kısa yazılışı: üslü ifade. Üs, sayının kaç kere çarpıldığını söyler. Uzun yazıp art arda çarpacağız. Kart hep yanında. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Üs kaç kere çarpıldığını söyler; eksileri sayıyorsun, pay da payda da kuvvetleniyor. Üslü ifadeler konusu seni bekliyor." },
    sira: { sev: BC_SEV_SIRA, kart: BC_KART_SIRA, kartAlt: "Çok adımlı işlemlerde", baslik: "İşlem Sırası", anlat: () => BC_ANLAT_SIRA,
      hataAd: { secim: "sıradaki işlemi seçmek: merdivene bak (1.–3. satır)", sira: "merdiven: önce üs, sonra çarp-böl, en son topla-çıkar (1. satır)", kardes: "kardeşlerde soldan sağa (3. satır)",
        parantez: "önce parantezin içi (2. satır)", us: "üs çarpılmaz: taban üs kadar çarpılır (1. satır)", cizgi: "kesir çizgisi: önce üst, sonra alt, en son böl (4. satır)",
        isaret: "eksi sayılarda işaret kuralı (1. satır)", hesap: "her adımı dikkatle hesaplamak (1. satır)" },
      giris: "Bir işlemde toplama, çarpma, üs ve parantez bir arada olabilir. Hangisi önce? Merdiveni yukarıdan ineceğiz: önce sıradaki işlemi seç, sonra hesapla. Bir tur 8 soru.",
      bitis: "Harika! Bütün seviyeleri geçtin. Üs, parantez, çarp-böl, topla-çıkar: sırayı artık biliyorsun. Çok adımlı işlemler konusu seni bekliyor." }
  };
  let BC_SEV = BC_SEV_TOPLAMA, BC_KART = BC_KART_TOPLAMA, BC_ANLAT = null;
  const bcTanim = id => BC_TANIM[id] || BC_TANIM.toplama;
  const bcSec = id => { S.bc = bcBul(id); const t = bcTanim(S.bc && S.bc.id); BC_SEV = t.sev; BC_KART = t.kart; BC_ANLAT = t.anlat(); };
  const bcSi = no => Math.max(0, BC_SEV.findIndex(s => s.no === no));
  const svNo = sv => sv.tani && sv.no === 0 ? "★" : sv.no;
  const bcKayitAd = id => id === "toplama" ? "beceri" : `beceri-${id}`;
  const bcKayit = {
    get(id) { id = id || (S.bc && S.bc.id) || "toplama";
      const k = store.get(key(bcKayitAd(id)), null) || {};
      return { sev: k.sev || {}, adim: k.adim || {}, son: k.son || [], tekrar: k.tekrar || null, anlat: k.anlat || {}, zor: k.zor || [] }; },
    set(v, id) { store.set(key(bcKayitAd(id || (S.bc && S.bc.id) || "toplama")), v); }
  };
  const bcRast = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  // Sayı yazımı: renkli span (negatif mavi, pozitif turuncu). parantez: negatifse (ya da isaretli ise) parantez içinde
  const bcSay = (v, o = {}) => { const t = sayiYaz(v, o.isaretli), p = o.parantez && (v < 0 || o.isaretli) ? `(${t})` : t;
    return `<span class="bc-s ${v < 0 ? "bc-neg" : v > 0 ? "bc-pos" : ""}">${p}</span>`; };
  // Sayı kapsülü: işaret sayıya yapışık; işaretsiz artı sayıda soluk "+" (gizli artı). o.acik: işaret yazıda vardı (soluk değil); o.parla: işaret fosforlu
  const bcKap = (v, o = {}) => `<span class="bc-kap ${v < 0 ? "bc-neg" : v > 0 ? "bc-pos" : ""}${o.parla ? " parla" : ""}">${v === 0 ? "0" : `<i class="bc-isr${v > 0 && !o.acik ? " bc-gizli" : ""}">${v < 0 ? "−" : "+"}</i>${Math.abs(v)}`}</span>`;
  const bcOp = (op, parla) => `<span class="bc-op${parla ? " parla" : ""}">${op === "-" ? "−" : "+"}</span>`;
  const bcPisiMini = () => S.ders.bot && S.ders.bot.svg ? `<span class="bc-pisi" aria-hidden="true">${S.ders.bot.svg}</span>` : "";
  // Dönüşüm satırları: 1) kapsüller  ↓ 2) çıkarma toplamaya çevrilmiş hâl (değişen işaretler fosforlu). Pisi yeni satıra iner.
  const bcSatir1 = p => `<div class="bc-satir">${bcPisiMini()}${bcKap(p.a)} ${bcOp(p.op)} ${bcKap(p.b)}</div>`;
  const bcSatir2 = p => { const c = bcCoz(p); return `<div class="bc-ok-asagi" aria-hidden="true">↓ <small>çevir</small></div><div class="bc-satir yeni">${bcPisiMini()}${bcKap(c.x)} ${bcOp("+", true)} ${bcKap(c.y, { acik: true, parla: true })}</div>`; };
  const bcDuz = (v, o = {}) => { const t = sayiYaz(v, o.isaretli); return o.parantez && (v < 0 || o.isaretli) ? `(${t})` : t; };
  // Soru: {a, b, op}; toplamaya çevrilmiş hâli x + y; sonuç r
  const bcCoz = p => { const x = p.a, y = p.op === "-" ? -p.b : p.b; return { x, y, r: x + y, ayni: Math.sign(x) === Math.sign(y) }; };
  const bcYaz = (p, html = true) => { const f = html ? bcSay : bcDuz; return `${f(p.a)} ${p.op === "-" ? "−" : "+"} ${f(p.b, { parantez: true })}`; };
  const bcCevYaz = (p, html = true) => { const c = bcCoz(p), f = html ? bcSay : bcDuz; return `${f(c.x)} + ${f(c.y, { parantez: true, isaretli: true })}`; };
  const bcAnahtar = p => `${p.a}${p.op}${p.b}`;
  function bcUret(no, yasak) {
    const sinir = no === 4 ? 12 : 9;
    for (let d = 0; d < 200; d++) {
      const s = () => bcRast(1, sinir), sg = () => Math.random() < .5 ? -1 : 1;
      let p;
      if (no === 1) { const g = Math.random() < .7 ? -1 : 1; p = { a: g * s(), b: g * s(), op: "+" }; }      // çoğu eksi: artı + artı zaten biliniyor
      else if (no === 2) { const g = sg(); p = { a: g * s(), b: -g * s(), op: "+" }; if (Math.abs(p.a) === Math.abs(p.b) && Math.random() < .8) continue; }
      else if (no === 3) { p = { a: sg() * s(), b: sg() * s(), op: "-" }; if (p.a > 0 && p.b > 0 && p.a > p.b && Math.random() < .7) continue; }   // 7 − 2 gibi kolayları az
      else { p = { a: sg() * s(), b: sg() * s(), op: Math.random() < .5 ? "-" : "+" }; if (p.a > 0 && p.b > 0 && (p.op === "+" ? Math.random() < .8 : p.a > p.b && Math.random() < .7)) continue; }
      if (!yasak.has(bcAnahtar(p))) return p;
    }
    return { a: -3, b: 5, op: "+" };
  }
  // Sayıyı tanı: işlem parçalara ayrılır. Sayı parçası işaretini (ve parantezini) içerir; işlem işareti ayrı parça.
  function bcParca(p) {
    const P = [{ kind: "sayi", v: p.a, isr: p.a < 0 ? "−" : "", txt: String(Math.abs(p.a)), par: false }, { kind: "op", isr: p.op === "-" ? "−" : "+" }];
    const acikArti = p.b > 0 && p.arti;   // bazen (+5) biçiminde
    P.push({ kind: "sayi", v: p.b, isr: p.b < 0 ? "−" : acikArti ? "+" : "", txt: String(Math.abs(p.b)), par: p.b < 0 || acikArti });
    return P;
  }
  function bcTaniUret() {
    const tip = shuffle(["dokun", "dokun", "dokun", "isaret", "isaret", "isaret", "hangi", "hangi"]);
    return tip.map((tur, qi) => {
      const sg = () => Math.random() < .5 ? -1 : 1, s = () => bcRast(1, 9);
      let p = { a: sg() * s(), b: sg() * s(), op: Math.random() < .55 ? "-" : "+", arti: Math.random() < .25 };
      if (qi < 2) p = { a: s(), b: -s(), op: "+", arti: false };   // ilk iki soru kolay: 3 + (−5) (7 Aralık uzman önerisi)
      if (tur === "isaret" && Math.random() < .6) p.b = s();   // işaretsiz artı en çok karışan
      if (tur === "hangi" && p.a > 0 && p.b > 0 && p.op === "+" && !p.arti) p.op = "-";
      if (tur === "hangi" && p.b > 0) p.arti = true;   // sarı çerçevede "5 − 3" yok: ikinci artı sayı (+3) diye parantezli (iki doğru cevap olmasın)
      const q = { tur, p, P: bcParca(p) };
      if (tur === "isaret") q.hangi = Math.random() < .3 ? 0 : 2;
      if (tur === "hangi") { const adaylar = q.P.map((x, i) => x.isr ? i : -1).filter(i => i >= 0); /* görünen her işaret: −, +, (+5) */ q.isrYer = adaylar.length ? adaylar[bcRast(0, adaylar.length - 1)] : 1; }
      return q;
    });
  }
  function bcTurUret(no, k) {
    const yasak = new Set(k.son), l = [];
    while (l.length < BC_TUR) { const p = bcUret(no, yasak); yasak.add(bcAnahtar(p)); l.push(p); }
    if (no === 1 || no === 2) { const diger = no === 1 ? 2 : 1; shuffle([...Array(BC_TUR).keys()]).slice(0, 2).forEach(j => { const p = bcUret(diger, yasak); yasak.add(bcAnahtar(p)); l[j] = p; }); }   // 8'de 2 öbür tür
    if (no === 4 && !l.some(p => p.op === "-")) l[bcRast(0, BC_TUR - 1)].op = "-";
    if (no === 4 && !l.some(p => p.op === "+")) l[bcRast(0, BC_TUR - 1)].op = "+";
    return l;
  }
  // Yanlış cevabın hangi adımda olduğu: cevir (çıkarmayı çevirmedi) · islem (aynı işarette çıkardı / farklıda topladı) · isaret · hesap
  // cevirDogru: bu soruda "çevir" adımı ilk seferde doğru seçildi → a + b cevabı çevirme değil toplama/çıkarma karışıklığıdır (iki teşhis aynı sayıya düşer)
  function bcHata(p, v, cevirDogru) {
    const c = bcCoz(p), ax = Math.abs(c.x), ay = Math.abs(c.y);
    if (p.op === "-" && v === p.a + p.b && p.b !== 0 && !cevirDogru) return "cevir";
    if (c.ayni ? Math.abs(v) === Math.abs(ax - ay) : Math.abs(v) === ax + ay) return "islem";
    if (v === -c.r && c.r !== 0) return "isaret";
    return "hesap";
  }
  const bcBuyuk = c => Math.abs(c.x) >= Math.abs(c.y) ? c.x : c.y;
  function bcIpucu(p, h) {
    const c = bcCoz(p), b = bcBuyuk(c);
    if (h === "cevir") return { satir: 1, m: `Çıkarmayı toplamaya çevirmeyi unuttun. Çıkarmadan sonraki sayının işaretini değiştir: ${bcYaz(p, false)} = ${bcCevYaz(p, false)}.` };
    if (h === "islem") return c.ayni ? { satir: 2, m: "İşaretler aynı. Burada çıkarma değil, toplama yapılır." }
      : { satir: 3, m: "İşaretler farklı. Burada toplama değil, büyükten küçüğü çıkarma yapılır." };
    if (h === "isaret") return c.ayni ? { satir: 2, m: `Sayıyı doğru buldun ama işareti yanlış. İşaretler aynıysa ortak işaret korunur: ${c.x < 0 ? "eksi" : "artı"}.` }
      : { satir: 3, m: `Sayıyı doğru buldun ama işareti yanlış. İşaretsiz bakınca büyük olan ${Math.abs(b)}, yani ${bcDuz(b)}; sonuç onun işaretini alır.` };
    if (!c.ayni && c.r === 0) return { satir: 3, m: `İki sayı ters işaretli ve işaretsiz bakınca eşit (${Math.abs(c.x)}). Sola ne kadar gidersen sağa da o kadar gelirsin.` };
    return c.ayni ? { satir: 2, m: `Hesabı bir daha yap. Kurala göre ${Math.abs(c.x)} ve ${Math.abs(c.y)} sayılarını topla.` }
      : { satir: 3, m: `Hesabı bir daha yap. Kurala göre büyük sayıdan (${Math.max(Math.abs(c.x), Math.abs(c.y))}) küçük sayıyı (${Math.min(Math.abs(c.x), Math.abs(c.y))}) çıkar.` };
  }
  const bcAdimDurum = (k, no) => { const a = k.adim[no] || { acik: true, son: [], nson: [] }; a.son = a.son || []; a.nson = a.nson || []; return a; };
  function bcKartHTML(sv, yan, id) {   // id: başka becerinin kartı (Dedektif'in hesap adımı)
    const T = bcTanim(id || (S.bc && S.bc.id)), KART = id ? T.kart : BC_KART;
    const kullan = new Set(sv ? [0, ...sv.satir] : KART.map(s => s.n));
    return `<div class="bc-kart${yan ? " yan" : ""}" aria-label="Pisi'nin kural kartı"><div class="bc-kart-bas">${S.ders.bot && S.ders.bot.svg ? `<span class="bc-kart-mask" aria-hidden="true">${S.ders.bot.svg}</span>` : ""}<b>Pisi'nin kural kartı</b><small class="bc-kart-alt">${T.kartAlt}</small></div>
      <ol>${KART.map(s => `<li data-satir="${s.n}" class="${kullan.has(s.n) ? "" : "soluk"}${s.n === 0 ? " bc-k0" : ""}"><span class="bc-no">${s.n === 0 ? "★" : s.n}</span><span><b>${s.b}</b> ${s.k}${yan ? "" : `<small>${s.o}</small>`}</span></li>`).join("")}</ol></div>`;
  }
  // Sayı doğrusu: başlangıç noktası + yürüyüş oku (toplamaya çevrilmiş hâliyle)
  function bcDogru(p) {
    const c = bcCoz(p), lo = Math.min(0, c.x, c.r), hi = Math.max(0, c.x, c.r);
    const min = Math.min(lo - 1, -3), max = Math.max(hi + 1, 3), rk = c.y < 0 ? "var(--neg)" : "var(--pos)";
    const sd = sdHTML({ min, max, isaretler: [{ x: c.x, etiket: "Başla", renk: "#8a94a6" }, { x: c.r, renk: "#1f9e85" }],
      oklar: [{ bas: c.x, son: c.r, etiket: `${sayiYaz(c.y, true)} → ${c.y < 0 ? "sola" : "sağa"}`, renk: c.y < 0 ? "#2364c7" : "#d9480f" }] });
    return `<div class="bc-sd"><p class="ek">${bcSay(c.x)} noktasından başla, <b class="${c.y < 0 ? "bc-neg" : "bc-pos"}">${Math.abs(c.y)}</b> birim ${c.y < 0 ? "<b class='bc-neg'>sola</b>" : "<b class='bc-pos'>sağa</b>"} git: ${bcSay(c.r)}.</p><div class="sd-wrap bc-yuru" style="--bc-ok:${rk}">${sd}</div></div>`;
  }
  const bcYuruBaslat = el => $$(".bc-yuru path[marker-end]", el).forEach(p => { p.setAttribute("pathLength", "1"); p.classList.add("bc-ok-yol"); });

  function openBeceri(id) {
    SES.dur(); tts.stop(); yazilidanCik();
    if (S.konu === "beceri" && S.bc && (!id || id === S.bc.id)) id = S.bc.id;
    bcSec(id || bcSiradaki()); S.bcSev = null;
    S.konu = "beceri"; S.data = null; S.durakAsil = null; S.botBaslik = "Beceri Atölyesi"; renderNav();
    const h = bcHash(S.bc.id);
    if (location.hash.slice(1) !== h) history.replaceState(null, "", "#" + h);
    $$(".head-actions a").forEach(a => a.hasAttribute("data-bc-bas") ? a.setAttribute("aria-pressed", "true") : a.removeAttribute("aria-pressed"));
    $("#content").innerHTML = `<section class="konu-head bc-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">Her gün 5–8 dakika</span></div>
      <h2>🧮 Beceri Atölyesi: ${esc(bcTanim(S.bc.id).baslik)}</h2></section><div class="panel" id="panel"></div>`;
    bcAna($("#panel"));
    S.seritGuncelle && S.seritGuncelle(); S.onKonu && S.onKonu();
    KAYIT.olay("beceri-ac");
  }
  // Başlıktaki "Beceri Atölyesi" düğmesi: ders sırasıyla geçilmemiş ilk beceri (hepsi bittiyse tekrar zamanı gelen, yoksa sonuncusu)
  function bcSiradaki() { const L = BCL(); return (L.find(b => !bcTamam(bcKayit.get(b.id), b.id)) || L.find(b => bcZaman(bcKayit.get(b.id), b.id)) || L[L.length - 1] || {}).id; }

  function bcAna(root) {
    bcYer(null);
    const k = bcKayit.get();
    let degisti = false;
    BC_SEV.forEach(sv => { const s = k.sev[sv.no]; if (s && !s.gecti && (s.turlar || []).some(x => x.n && x.d / x.n >= BC_ESIK)) { s.gecti = true; degisti = true; } });
    if (bcTamam(k) && !k.tekrar) { k.tekrar = { n: 0, sonraki: Date.now() + 3 * 864e5 }; degisti = true; }
    if (degisti) { bcKayit.set(k); renderNav(); }
    const kart = (sv, i) => {
      const acik = i === 0 || !!(k.sev[BC_SEV[i - 1].no] || {}).gecti || !!((k.sev[sv.no] || {}).turlar || []).length, s = k.sev[sv.no] || {}, si = sonIki(s, BC_MIN_TUR), ad = bcAdimDurum(k, sv.no);
      const durum = s.gecti ? `<span class="sev-rozet">✓ Geçtin</span>` : !acik ? `<span class="sev-rozet kilit">Kilitli</span>` : "";
      const bilgi = !acik ? `${BC_SEV[i - 1].ad} seviyesinde bir turda ${yuzde(BC_ESIK)} doğruya ulaşınca açılır.`
        : si.tur === 0 ? "Henüz tur yok. Hadi başlayalım!"
        : `${si.tur} tur · son turda ${yuzde(si.oran)} doğru${s.gecti ? "" : si.oran < BC_ESIK ? ` · hedef ${yuzde(BC_ESIK)}` : ""}${!ad.acik ? " · kuralı kafandan uyguluyorsun" : ""}`;
      return `<div class="sev-kart${acik ? "" : " kilitli"}${s.gecti ? " gecti" : ""}">
        <div class="sev-no">${svNo(sv)}</div>
        <div class="sev-bilgi"><div class="sev-ad"><b>${esc(sv.ad)}</b>${durum}</div><small>${sv.aciklama} Örnek: ${sv.ornek}</small>
          ${acik && si.oran !== null ? `<div class="sev-bar" aria-hidden="true"><i style="width:${Math.round(si.oran * 100)}%"></i><b style="left:${BC_ESIK * 100}%"></b></div>` : ""}
          <span class="sev-not">${bilgi}</span></div>
        ${acik ? `<div class="bc-sev-btn"><button class="btn${s.gecti ? " ghost" : " primary"}" data-bsev="${sv.no}">Tur başlat</button>${bcIzleL(sv) ? `<button class="btn ghost" data-bizle="${sv.no}">▶ Önce izle</button>` : ""}<button class="btn ghost bc-anlat-btn" data-banlat="${sv.no}">🔊 ${esc(botAd())} anlatsın</button>${!s.gecti && si.tur >= BC_TAKILDI && bcIslem(sv) ? `<button class="btn ghost" data-bbirlikte="${sv.no}">Önce birlikte bakalım</button>` : ""}</div>` : ""}</div>`;
    };
    const zaman = bcZaman(k), digerB = BCL().filter(b => b.id !== S.bc.id);
    root.innerHTML = `${zaman ? `<section>${robotDer(S.bc.id === "toplama" ? "Tekrar zamanı! Karışık seviyeden bir tur yaparsan kural aklında kalır." : "Tekrar zamanı! Son seviyeden bir tur yaparsan aklında kalır.")}</section>` : ""}<section>${robotDer(bcTanim(S.bc.id).giris, "buyuk")}</section>
      <section>${bcKartHTML(null, false)}</section>
      <div class="sev-liste">${BC_SEV.map(kart).join("")}</div>
      ${DTL().filter(d => d.sonra && d.sonra === S.bc.once).map(d => `<section class="dt-bag"><a class="anim-satir beceri" href="#${dtHash(d.id)}"><span class="anim-no">🕵️</span><span class="anim-ad"><b>Konudan sonra: ${esc(d.ad || "İşlem Dedektifi")}</b><small>${(() => { const kk = allTopics().find(x => x.id === d.sonra); return kk ? `${esc(kk.baslik)} konusunu bitirince problemlerle çalış: hangi işlem?` : "Problemde hangi işlem? Hesaptan önce düşün."; })()}</small></span><span class="anim-oyna">→</span></a></section>`).join("")}
      ${digerB.length ? `<section class="dt-bag">${digerB.map(b => { const kk = b.once && allTopics().find(x => x.id === b.once), d = bcMenuDurum(b.id);
        return `<a class="anim-satir beceri" href="#${bcHash(b.id)}"><span class="anim-no">🧮</span><span class="anim-ad"><b>Öbür beceri: ${esc(b.ad || bcTanim(b.id).baslik)}</b><small>${kk ? `${esc(kk.baslik)} konusundan önce` : ""}${d.tamam ? " · tamamlandı ✓" : d.basladi ? " · başladın" : ""}</small></span><span class="anim-oyna">→</span></a>`; }).join("")}</section>` : ""}`;
    $$("[data-bsev]", root).forEach(b => b.onclick = () => bcBasla(root, bcSi(+b.dataset.bsev)));
    $$("[data-banlat]", root).forEach(b => b.onclick = () => { const si = bcSi(+b.dataset.banlat); bcAnlat(root, si, () => bcTur(root, si)); });
    $$("[data-bbirlikte]", root).forEach(b => b.onclick = () => bcYardim(root, bcSi(+b.dataset.bbirlikte)));
    $$("[data-bizle]", root).forEach(b => b.onclick = () => { const si = bcSi(+b.dataset.bizle); bcIzle(root, si, "once", () => bcTur(root, si)); });
  }
  // Seviyeye ilk girişte Pisi anlatır (sonra seviye kartındaki "🔊 … anlatsın" ile); kayıt k.anlat[no]
  const bcBasla = (root, si) => { const k = bcKayit.get(), no = BC_SEV[si].no; if ((k.anlat || {})[no]) return bcTur(root, si);
    if (bcIzleL(BC_SEV[si])) return bcIzle(root, si, "ilk", () => bcTur(root, si));
    bcAnlat(root, si, () => bcTur(root, si)); };
  // Pisi anlatıyor: örnek üzerinde cümle cümle; okunan cümle alt yazıda, önemli sözler fosforlu (<mark>), kartın satırı ve örneğin parçası yanar.
  // Ses yoksa cümleler süreyle ilerler. Cümleler sabit: ileride ücretli sesle üretilebilir.
  const bcSd = (x, y) => `<div class="sd-wrap bc-yuru">${sdHTML({ min: Math.min(-3, x - 1, x + y - 1), max: Math.max(3, x + 1, x + y + 1), isaretler: [{ x, etiket: "Başla", renk: "#8a94a6" }, { x: x + y, renk: "#1f9e85" }], oklar: [{ bas: x, son: x + y, etiket: `${sayiYaz(y, true)} → ${y < 0 ? "sola" : "sağa"}`, renk: y < 0 ? "#2364c7" : "#d9480f" }] })}</div>`;
  const bcBuyukYaz = s => `<div class="bc-islem">${s}</div>`, bcEsit = (sol, r) => `<div class="bc-satir">${sol} <span class="bc-op">=</span> ${r}</div>`;
  const BC_ANLAT_TANI = () => [
      { s: "Merhaba, ben Pisi! Bu işleme birlikte bakalım.", satir: 0, g: bcBuyukYaz(`${bcSay(-8)} − ${bcSay(-6, { parantez: true })}`) },
      { s: "Bir sayının önündeki işaret <mark>o sayının parçasıdır</mark>. Eksi sekiz tek bir sayıdır. Eksi altı da öyle.", satir: 0, g: `<div class="bc-satir">${bcKap(-8, { parla: true })} ${bcOp("-")} ${bcKap(-6, { parla: true })}</div>` },
      { s: "İki sayının <mark>arasındaki</mark> işaret ise <mark>işlem işaretidir</mark>. Burada çıkarma yapılıyor.", satir: 0, g: `<div class="bc-satir">${bcKap(-8)} ${bcOp("-", true)} ${bcKap(-6)}</div>` },
      { s: "Önünde işaret olmayan sayı <mark>artıdır</mark>. Beş demek, artı beş demektir.", satir: 0, g: `<div class="bc-satir"><span class="bc-s">5</span> <span class="bc-op">=</span> ${bcKap(5, { parla: true })}</div>` },
      { s: "Parantez, sayıyı <mark>işaretiyle birlikte korur</mark>. Parantezin içinde tek bir sayı var: eksi altı.", satir: 0, g: `<div class="bc-satir"><span class="bc-s bc-neg">(−6)</span> <span class="bc-op">→</span> ${bcKap(-6, { parla: true })}</div>` }];
  const BC_ANLAT_TOPLAMA = {
    0: BC_ANLAT_TANI,
    1: () => [
      { s: "İşaretler <mark>aynıysa topla</mark>, işareti koru.", satir: 2, g: bcBuyukYaz(`${bcSay(-3, { parantez: true })} + ${bcSay(-4, { parantez: true })}`) },
      { s: "Eksi üç ve eksi dört. İkisinin de işareti <mark>eksi</mark>: aynı!", satir: 2, g: `<div class="bc-satir">${bcKap(-3, { parla: true })} ${bcOp("+")} ${bcKap(-4, { parla: true })}</div>` },
      { s: "İşaretlere bakmadan topla: <mark>üç artı dört, yedi</mark>.", satir: 2, g: bcBuyukYaz("3 + 4 = 7") },
      { s: "Ortak işareti koru. Sonuç <mark>eksi yedi</mark>.", satir: 2, g: bcEsit(`${bcKap(-3)} ${bcOp("+")} ${bcKap(-4)}`, bcKap(-7, { parla: true })) },
      { s: "Sayı doğrusunda da bakalım: eksi üçten başla, <mark>dört adım sola</mark> git. Eksi yedideyiz.", satir: 2, g: bcSd(-3, -4) }],
    2: () => [
      { s: "İşaretler <mark>farklıysa</mark> çıkarma yaparız.", satir: 3, g: bcBuyukYaz(`${bcSay(-7, { parantez: true })} + ${bcSay(3)}`) },
      { s: "Eksi yedi ve artı üç: işaretler <mark>farklı</mark>.", satir: 3, g: `<div class="bc-satir">${bcKap(-7, { parla: true })} ${bcOp("+")} ${bcKap(3, { parla: true })}</div>` },
      { s: "İşaretlere bakmadan büyüğü bul. <mark>Yedi, üçten büyük</mark>. Yedi eksi üç, dört.", satir: 3, g: bcBuyukYaz("7 − 3 = 4") },
      { s: "Sonuca <mark>büyük olanın işaretini</mark> koy. Büyük olan eksi yedi, sonuç <mark>eksi dört</mark>.", satir: 3, g: bcEsit(`${bcKap(-7, { parla: true })} ${bcOp("+")} ${bcKap(3)}`, bcKap(-4, { parla: true })) },
      { s: "Sayı doğrusunda: eksi yediden başla, <mark>üç adım sağa</mark> git. Eksi dörtteyiz.", satir: 3, g: bcSd(-7, 3) }],
    3: () => { const p = { a: 5, b: -2, op: "-" }; return [
      { s: "Çıkarma görürsen önce <mark>toplamaya çevir</mark>.", satir: 1, g: bcBuyukYaz(bcYaz(p)) },
      { s: "Önce sayıları kapsüle koyalım: artı beş ve eksi iki.", satir: 0, g: `<div class="bc-donusum">${bcSatir1(p)}</div>` },
      { s: "Çıkarmayı toplama yap, <mark>çıkarmadan sonraki sayının işaretini değiştir</mark>. Eksi iki, artı iki olur.", satir: 1, g: `<div class="bc-donusum">${bcSatir1(p).replace("bc-satir", "bc-satir eski")}${bcSatir2(p)}</div>` },
      { s: "Artık işaretler aynı: <mark>beş artı iki, yedi</mark>.", satir: 2, g: bcEsit(`${bcKap(5)} ${bcOp("+")} ${bcKap(2, { acik: true })}`, bcKap(7, { parla: true })) }]; },
    4: () => { const p = { a: -6, b: 4, op: "-" }; return [
      { s: "Bu seviyede hepsi karışık. Ama <mark>sıra hep aynı</mark>.", satir: 0, g: bcBuyukYaz(bcYaz(p)) },
      { s: "Bir: <mark>çıkarma var mı?</mark> Varsa toplamaya çevir. Artı dört, eksi dört olur.", satir: 1, g: `<div class="bc-donusum">${bcSatir1(p).replace("bc-satir", "bc-satir eski")}${bcSatir2(p)}</div>` },
      { s: "İki: <mark>işaretlere bak</mark>. İkisi de eksi, aynı. Altı artı dört, on.", satir: 2, g: bcBuyukYaz("6 + 4 = 10") },
      { s: "Üç: işareti koy. Sonuç <mark>eksi on</mark>.", satir: 2, g: bcEsit(`${bcKap(-6)} ${bcOp("+")} ${bcKap(-4, { acik: true })}`, bcKap(-10, { parla: true })) }]; }
  };
  // Artı ve eksi gerçek hayatta: sayı doğrusunda nokta (0 başlangıç çizgisi; uzak değerlerde çizgi yok)
  const bcNoktaSd = (L) => `<div class="sd-wrap">${sdHTML({ min: Math.min(-3, ...L.map(x => x.v - 1)), max: Math.max(3, ...L.map(x => x.v + 1)), isaretler: [{ x: 0, etiket: "0", renk: "#f2c14e" }, ...L.map(x => ({ x: x.v, etiket: x.e || sayiYaz(x.v), renk: x.v < 0 ? "#2364c7" : "#d9480f" }))] })}</div>`;
  const BC_ANLAT_ISARET = {
    1: () => [
      { s: "Merhaba, ben Pisi! Problemlerde “eksi” kelimesi pek yazmaz. <mark>İşareti kelimelerden</mark> anlarız.", satir: 1, g: `<div class="dt-ifade-buyuk">deniz seviyesinin 8 metre ${dtK("altı")}</div>` },
      { s: "Altı, borç, gider, zarar gibi kelimeler <mark>eksi</mark> demektir. Düştü, harcadı gibi azalma sözleri de eksidir. Deniz seviyesinin 8 metre altı, <mark>eksi sekiz</mark>.", satir: 1, g: bcEsit(`<span class="dt-ifade">8 metre ${dtK("altı")}</span>`, bcKap(-8, { parla: true })) },
      { s: "Üstü, alacak, kâr gibi kelimeler <mark>artı</mark> demektir; yükseldi, kazandı gibi artma sözleri de. Zemin katın üç kat üstü, <mark>artı üç</mark>.", satir: 2, g: bcEsit(`<span class="dt-ifade">3 kat ${dtK("üstü")}</span>`, bcKap(3, { acik: true, parla: true })) },
      { s: "Deniz seviyesi, zemin kat ve sıfır derece <mark>başlangıç çizgisidir</mark>. Hepsi sıfır. <mark>Sıfırın işareti yoktur.</mark>", satir: 3, g: bcEsit(`<span class="dt-ifade">${dtK("zemin kat")}</span>`, bcKap(0)) },
      { s: "Sayı doğrusunda eksiler, yani sıfırın altındakiler, <mark>solda</mark> durur. Artılar <mark>sağda</mark>.", satir: 3, g: bcNoktaSd([{ v: -8 }, { v: 3 }]) }]
  };
  // ---- Uzaklığı zıplayarak say: sayı doğrusu (zıplama yayları, Pisi, başlangıç noktası), üretici, anlatım ----
  // uzSvg(o): {min, max, lab(v), ref (başlangıç, altın halka), notr (etiketler renksiz: 197 g gibi), sifirEtiketi, pisi (konum), yaylar [[a, b]], yeni (son yay çizilerek gelir),
  //   noktalar [{x, renk, etiket}], hit (her tam sayı dokunulabilir), ipucu (halkası yanıp sönen nokta)}
  const uzPisi = (x, y, w) => { const t = (S.ders.bot && S.ders.bot.svg) || ""; if (!t) return `<circle cx="${x + w / 2}" cy="${y + w / 2}" r="${w / 2.4}" fill="#f2c14e"/>`;
    return t.replace(/<svg\b([^>]*)>/, (m, a) => `<svg${a.replace(/\s(width|height|x|y)=(['"])[^'"]*\2/g, "")} x="${x}" y="${y}" width="${w}" height="${w}" class="bz-pisi">`); };
  function uzSvg(o) {
    const min = o.min, max = o.max, n = Math.max(1, max - min), lab = o.lab || (v => sayiYaz(v)), uzun = Math.max(...Array.from({ length: n + 1 }, (_, i) => lab(min + i).length));
    const dar = window.innerWidth < 640, U0 = dar ? Math.max(27, Math.min(48, 340 / n)) : Math.max(34, Math.min(62, 640 / n)), U = Math.max(U0, uzun >= 4 ? uzun * (dar ? 9 : 11) : 0), pad = 28;
    const Ly = 74, W = n * U + pad * 2, H = Ly + (o.sifirEtiketi ? 54 : 38), X = v => pad + (v - min) * U;
    const cls = v => o.notr ? "bz-num" : v < 0 ? "sd-neg" : v > 0 ? "sd-pos" : "sd-0";
    let g = `<line x1="${pad - 16}" y1="${Ly}" x2="${W - pad + 16}" y2="${Ly}" class="sd-line"/><path d="M${pad - 22} ${Ly}l9-5v10z M${W - pad + 22} ${Ly}l-9-5v10z" class="sd-uc"/>`;
    for (let v = min; v <= max; v++) { g += `<line x1="${X(v)}" y1="${Ly - 8}" x2="${X(v)}" y2="${Ly + 8}" class="sd-tick${v === o.ref ? " sd-tick0" : ""}"/>`;
      g += `<text x="${X(v)}" y="${Ly + 27}" text-anchor="middle" class="sd-num ${cls(v)}${uzun >= 4 ? " bz-kucuk" : ""}${v === o.ref ? " bz-refnum" : ""}">${esc(lab(v))}</text>`; }
    if (o.sifirEtiketi && o.ref != null) g += `<text x="${X(o.ref)}" y="${Ly + 46}" text-anchor="middle" class="sd-lbl">${esc(o.sifirEtiketi)}</text>`;
    (o.yaylar || []).forEach(([a, b], i) => { const xa = X(a), xb = X(b), m = (xa + xb) / 2, son = o.yeni && i === o.yaylar.length - 1;
      g += `<path d="M${xa} ${Ly - 7} Q${m} ${Ly - 42} ${xb} ${Ly - 7}" class="bz-yay ${b < a ? "sol" : "sag"}${son ? " yeni" : ""}" pathLength="1"/>`; });
    if (o.ref != null) g += `<circle cx="${X(o.ref)}" cy="${Ly}" r="9" class="bz-ref"/>`;
    (o.noktalar || []).forEach(p => { g += `<circle cx="${X(p.x)}" cy="${Ly}" r="8" fill="${esc(p.renk || "#1f9e85")}" class="sd-pt"/>`;
      if (p.etiket) g += `<text x="${X(p.x)}" y="${Ly - 16}" text-anchor="middle" class="sd-ptl" fill="${esc(p.renk || "#1f9e85")}">${esc(p.etiket)}</text>`; });
    if (o.pisi != null) g += uzPisi(X(o.pisi) - 17, Ly - 46, 34);
    if (o.hit) for (let v = min; v <= max; v++) g += `<g class="sd-hit${o.ipucu === v ? " bz-ipucu" : ""}" data-x="${v}" role="button" tabindex="0" aria-label="${esc(lab(v))}"><rect x="${X(v) - U / 2}" y="0" width="${U}" height="${H}" fill="transparent"/><circle cx="${X(v)}" cy="${Ly}" r="13" class="sd-ring"/></g>`;
    return `<div class="sd-wrap bz-wrap"><svg class="sd bz-sd" viewBox="0 0 ${W} ${H}" style="max-width:${Math.round(W * 1.15)}px" role="img" aria-label="Sayı doğrusu">${g}</svg></div>`;
  }
  // Yay listesi: a'dan b'ye birer birer
  const uzYaylar = (a, b) => { const L = [], s = b < a ? -1 : 1; for (let x = a; x !== b; x += s) L.push([x, x + s]); return L; };
  // Aralık: başlangıç ve sayı görünsün, en az 6 birim
  const uzAralik = (a, b, kenar = 1) => { let lo = Math.min(a, b) - kenar, hi = Math.max(a, b) + kenar; while (hi - lo < 6) { if ((hi - lo) % 2) lo--; else hi++; } return { min: lo, max: hi }; };
  const uzSaatLab = d => { const t = 14 * 60 + d; return `${Math.floor(t / 60)}.${String(t % 60).padStart(2, "0")}`; };
  const uzSaatSes = d => d > 0 ? `14'ü ${d} geçe` : `14'e ${-d} var`;
  const UZ_KISI = ["Mert", "Zeynep", "Deniz", "Can"];   // kitaptaki dört arkadaşın (s. 37) kat eşleşmesi bozulmasın diye başka adlar
  // Soru: {tip: sifir | sembol | iki | ref | konum, v, ref, d, lab, notr, sifirEtiketi, birim, metin (html), ses, refAd, son (doğru cevaptan sonra cümle), k (tekrar anahtarı)}
  function uzSoru(tip, o = {}) {
    const sg = () => Math.random() < .5 ? -1 : 1;
    if (tip === "sifir" || tip === "sembol") { const v = o.v; const q = { tip, v, ref: 0, d: Math.abs(v), refAd: "0", ...uzAralik(0, v, 2), k: `${tip}${v}` };
      q.metin = tip === "sifir" ? `${bcSay(v)} sayısı 0'a kaç birim uzakta?` : `<span class="bz-mut">|${bcSay(v)}|</span> = <span class="bc-soru">?</span>`;
      q.ses = tip === "sifir" ? `${sayiYaz(v)} sayısı sıfıra kaç birim uzakta?` : `${sayiYaz(v)} sayısının mutlak değeri kaç?`;
      q.son = v === 0 ? "Sıfırın mutlak değeri sıfır: |0| = 0. Uzaklık hiç eksi olmaz." : tip === "sifir" ? `${sayiYaz(v)} ile 0 arası ${q.d} zıplama: ${sayiYaz(v)} sayısı 0'a ${q.d} birim uzakta.`
        : `|${sayiYaz(v)}| = ${q.d}: ${sayiYaz(v)} sayısının 0'a uzaklığı ${q.d}.${v < 0 ? " İşareti sil, sayı kalır." : ""}`;
      return q; }
    if (tip === "iki") { const m = o.m; return { tip, m, ref: 0, min: -m - 2, max: m + 2, k: `iki${m}`,
      metin: `Mutlak değeri <b>${m}</b> olan sayılar hangileri? Sayı doğrusunda <b>ikisine de</b> dokun.`, ses: `Mutlak değeri ${m} olan sayılar hangileri? Sayı doğrusunda ikisine de dokun.`,
      son: `0'a ${m} birim uzakta iki sayı var: sağda ${m}, solda −${m}. |${m}| = |−${m}| = ${m}.` }; }
    const bag = o.bag;
    if (bag === "kahve" || bag === "cay") { const ref = bag === "kahve" ? 200 : 500, d = bcRast(1, 6), v = ref + sg() * d, ad = bag === "kahve" ? "Kahve" : "Çay";
      return { tip: "ref", bag, v, ref, d, notr: true, ...uzAralik(ref, v), birim: "gram", refAd: `hedef: ${ref} gram`, k: `${bag}${v}`, sifirEtiketi: "hedef",
        metin: `${ad} paketleri <b>${ref} gram</b> olmalı. Bir paket <b>${v} gram</b> geldi. Hata miktarı kaç gram?`, ses: `${ad} paketleri ${ref} gram olmalı. Bir paket ${v} gram geldi. Hata miktarı kaç gram?`,
        son: `Başlangıç ${ref}, paket ${v}: ${d} zıplama. Hata miktarı ${d} gram. ${v < ref ? "Eksik" : "Fazla"} olması fark etmez; uzaklık aynı.` }; }
    if (bag === "saat") { const d = bcRast(1, 6), v = sg() * d, kim = ["Kol saati", "Duvar saati", "Cep telefonu saati", "İş yeri saati"][bcRast(0, 3)];
      return { tip: "ref", bag, v, ref: 0, d, notr: true, lab: uzSaatLab, ...uzAralik(0, v), birim: "dakika", refAd: "doğru saat: 14.00", k: `saat${v}`, sifirEtiketi: "doğru saat",
        metin: `UME'ye göre doğru saat <b>14.00</b>. ${kim}: <b>${uzSaatLab(v)}</b>. Bu saat kaç dakika hatalı?`, ses: `UME'ye göre doğru saat 14. ${kim}: ${uzSaatSes(v)}. Bu saat kaç dakika hatalı?`,
        son: `Başlangıç 14.00, saat ${uzSaatLab(v)}: ${d} zıplama. Saat ${d} dakika ${v < 0 ? "geri" : "ileri"}; hata ${d} dakika.` }; }
    if (bag === "kat") { const d = bcRast(1, 5), v = o.v != null ? o.v : sg() * d, n = Math.abs(v), ad = UZ_KISI[bcRast(0, 3)], yon = v < 0 ? "aşağı" : "yukarı";
      const bas = `${ad}, AVM'nin zemin katından <b>${n} kat ${yon}</b> gitti.`, basS = `${ad}, AVM'nin zemin katından ${n} kat ${yon} gitti.`;
      return tip === "konum" ? { tip, bag, v, ref: 0, d: n, ...uzAralik(0, v), sifirEtiketi: "zemin kat", k: `kk${v}`,
          metin: `${bas} Asansörde <b>hangi kat düğmesine</b> basar? (Zemin kat 0)`, ses: `${basS} Asansörde hangi kat düğmesine basar?`,
          son: `Düğme ${sayiYaz(v)}: zeminin ${n} kat ${yon}${v < 0 ? "sı, yani eksi" : "sı, yani artı"}. Zemin kata uzaklığı ise ${n} kat. Yer eksi olabilir, uzaklık hiç eksi olmaz.` }
        : { tip: "ref", bag, v, ref: 0, d: n, ...uzAralik(0, v), sifirEtiketi: "zemin kat", refAd: "zemin kat: 0", birim: "kat", k: `ku${v}`,
          metin: `${bas} Gittiği kat <b>zemin kata kaç kat uzakta</b>?`, ses: `${basS} Gittiği kat zemin kata kaç kat uzakta?`,
          son: `Başlangıç zemin kat (0), gittiği kat ${sayiYaz(v)}: ${n} zıplama. Zemin kata uzaklığı ${n} kat.` }; }
    // sondaj (kitap s. 38): yer yüzeyinin n metre altı
    const n = bcRast(2, 6), v = -n, bas = `Bir sondaj makinesi yer yüzeyinin <b>${n} metre altında</b> suya ulaştı.`, basS = `Bir sondaj makinesi yer yüzeyinin ${n} metre altında suya ulaştı.`;
    return tip === "konum" ? { tip, bag: "sondaj", v, ref: 0, d: n, ...uzAralik(0, v), sifirEtiketi: "yer yüzeyi", k: `sk${n}`,
        metin: `${bas} Makinenin <b>konumunu</b> tam sayıyla yaz. (Yer yüzeyi 0)`, ses: `${basS} Makinenin konumunu tam sayıyla yaz.`,
        son: `Konum ${sayiYaz(v)}: yer yüzeyinin altı eksidir. Yer yüzeyine uzaklığı ise ${n} metre.` }
      : { tip: "ref", bag: "sondaj", v, ref: 0, d: n, ...uzAralik(0, v), sifirEtiketi: "yer yüzeyi", refAd: "yer yüzeyi: 0", birim: "metre", k: `su${n}`,
        metin: `${bas} Yer yüzeyi 0. Makine <b>yer yüzeyine kaç metre uzakta</b>?`, ses: `${basS} Yer yüzeyi sıfır. Makine yer yüzeyine kaç metre uzakta?`,
        son: `Başlangıç yer yüzeyi (0), makine ${sayiYaz(v)}: ${n} zıplama. Konumu ${sayiYaz(v)}, yüzeye uzaklığı ${n} metre.` };
  }
  // Tur: 1. seviye 8 × "0'a kaç birim uzakta" (çoğu eksi); 2. seviye 4–5 |a| + 2 "mutlak değeri m olan sayılar" + 1 öbür tür;
  // 3. seviye 6 başlangıç noktalı uzaklık (kahve/çay, saat, kat, sondaj) + 2 "yer mi?" (konum; ayırt etme). Son 24 soru tekrar gelmez.
  function uzTurUret(no, k) {
    const yasak = new Set(k.son), l = [];
    const al = (f, deneme = 40) => { let q; for (let i = 0; i < deneme; i++) { q = f(); if (!yasak.has(q.k)) break; } yasak.add(q.k); l.push(q); return q; };
    const sayi = eksi => { const n = bcRast(1, 8); return eksi ? -n : n; };
    if (no === 1) { const ilk = al(() => uzSoru("sifir", { v: -bcRast(2, 4) })); for (let i = 1; i < BC_TUR; i++) al(() => uzSoru("sifir", { v: sayi(i < 5) })); return [ilk, ...shuffle(l.slice(1))]; }   // ilk soru kolay
    if (no === 2) {
      const ilk = al(() => uzSoru("sembol", { v: sayi(true) }));
      [() => uzSoru("sembol", { v: sayi(true) }), () => uzSoru("sembol", { v: sayi(false) }), () => uzSoru("sembol", { v: Math.random() < .5 ? 0 : sayi(true) }),
        () => uzSoru("iki", { m: bcRast(1, 5) }), () => uzSoru("iki", { m: bcRast(1, 5) }), () => uzSoru("sifir", { v: sayi(Math.random() < .6) }), () => uzSoru("sembol", { v: sayi(true) })].forEach(f => al(f));
      return [ilk, ...shuffle(l.slice(1))];
    }
    const kat = () => uzSoru("ref", { bag: Math.random() < .5 ? "kat" : "sondaj" });
    const ilk = al(() => uzSoru("ref", { bag: "kahve" }));
    [() => uzSoru("ref", { bag: "cay" }), () => uzSoru("ref", { bag: "saat" }), () => uzSoru("ref", { bag: Math.random() < .5 ? "kahve" : "saat" }), kat, kat,
      () => uzSoru("konum", { bag: "kat", v: -bcRast(1, 5) }), () => uzSoru("konum", { bag: Math.random() < .5 ? "kat" : "sondaj", v: -bcRast(1, 5) })].forEach(f => al(f));
    return [ilk, ...shuffle(l.slice(1))];
  }
  const BC_ANLAT_UZAK = {
    1: () => [
      { s: "Merhaba, ben Pisi! Bir sayı 0'a ne kadar uzak? Bunu <mark>zıplayarak sayacağız</mark>.", satir: 1, g: uzSvg({ min: -6, max: 2, ref: 0 }) },
      { s: "<mark>Önce başlangıcı bul.</mark> Sayı doğrusunda başlangıç sıfırdır. Ben sıfıra oturuyorum.", satir: 1, g: uzSvg({ min: -6, max: 2, ref: 0, pisi: 0 }) },
      { s: "Şimdi eksi dörde doğru <mark>birer birer zıplıyorum</mark>: bir, iki, üç, dört.", satir: 2, g: uzSvg({ min: -6, max: 2, ref: 0, pisi: -4, yaylar: uzYaylar(0, -4) }) },
      { s: "Dört zıplama yaptım. <mark>Uzaklık, zıplama sayısıdır</mark>. Eksi dört, sıfıra 4 birim uzakta.", satir: 2, g: uzSvg({ min: -6, max: 2, ref: 0, pisi: -4, yaylar: uzYaylar(0, -4), noktalar: [{ x: -4, renk: "#2364c7", etiket: "4 zıplama" }] }) },
      { s: "Artı dörde de dört zıplama var. <mark>Az ya da çok, uzaklık aynı.</mark> Mutlak değer hiç eksi olmaz.", satir: 3, g: uzSvg({ min: -5, max: 5, ref: 0, yaylar: [...uzYaylar(0, -4), ...uzYaylar(0, 4)] }) }],
    2: () => [
      { s: "Bir sayının sıfıra uzaklığına <mark>mutlak değer</mark> denir. Sayıyı iki dik çizginin arasına yazarız.", satir: 3, g: `<div class="bc-islem"><span class="bz-mut">|${bcSay(-5)}|</span> = ${bcSay(5)}</div>` },
      { s: "Eksi beşin mutlak değeri, <mark>eksi beşin sıfıra uzaklığıdır</mark>. Beş zıplama: mutlak değeri 5.", satir: 2, g: uzSvg({ min: -7, max: 1, ref: 0, pisi: -5, yaylar: uzYaylar(0, -5) }) },
      { s: "Kolay yol: <mark>İşareti sil, sayı kalır.</mark> <mark>Mutlak değer hiç eksi olmaz.</mark> Sıfırın mutlak değeri sıfırdır.", satir: 4, g: `<div class="bc-islem"><span class="bz-mut">|${bcSay(-7)}|</span> = ${bcSay(7)} &nbsp; <span class="bz-mut">|0|</span> = 0</div>` },
      { s: "Mutlak değeri 4 olan sayıyı ararsan <mark>iki cevap</mark> var: sağda artı dört, solda eksi dört. İkisi de sıfıra 4 zıplama uzakta.", satir: 4, g: uzSvg({ min: -6, max: 6, ref: 0, noktalar: [{ x: -4, renk: "#2364c7", etiket: "−4" }, { x: 4, renk: "#d9480f", etiket: "4" }] }) }],
    3: () => [
      { s: "Başlangıç her zaman sıfır değil. Kahve paketi 200 gram olmalı: <mark>başlangıç 200</mark>. Başlangıç noktasına referans noktası da denir.", satir: 1, g: uzSvg({ min: 195, max: 205, ref: 200, notr: true, sifirEtiketi: "hedef", pisi: 200 }) },
      { s: "Bir paket 197 gram geldi. 200'den 197'ye <mark>birer birer zıplıyorum</mark>: üç zıplama. Hata miktarı 3 gram.", satir: 2, g: uzSvg({ min: 195, max: 205, ref: 200, notr: true, sifirEtiketi: "hedef", pisi: 197, yaylar: uzYaylar(200, 197) }) },
      { s: "203 gramlık paket de hedefe 3 zıplama uzakta. <mark>Az ya da çok, uzaklık aynı.</mark>", satir: 3, g: uzSvg({ min: 195, max: 205, ref: 200, notr: true, sifirEtiketi: "hedef", yaylar: [...uzYaylar(200, 197), ...uzYaylar(200, 203)] }) },
      { s: "Dikkat et: soru <mark>yeri</mark> mi soruyor, <mark>uzaklığı</mark> mı? Üç kat aşağıdaki otoparkın düğmesi eksi üç. Zemin kata uzaklığı ise 3 kat.", satir: 4, g: uzSvg({ min: -5, max: 2, ref: 0, sifirEtiketi: "zemin kat", yaylar: uzYaylar(0, -3), noktalar: [{ x: -3, renk: "#2364c7", etiket: "düğme −3" }] }) }]
  };
  // ---- Çarpım tablosu ve Çarpma ve bölmede işaret: soru üreticileri (genel soru akışı: bcTur → genelCiz)
  // Soru: {k, tur, html, ses, cevap, adimlar, adimOlabilir, hata(v) → {h, satir, m}, son(res) → {html, ses}, satirSon, zor?, hizliSn?}
  const bcX = (op, parla) => `<span class="bc-op${parla ? " parla" : ""}">${{ "*": "·", "/": "÷", ":": ":", "+": "+", "-": "−" }[op]}</span>`;
  const sesSay = v => v < 0 ? `eksi ${-v}` : String(v);
  const tbAn = (a, b) => `${Math.min(a, b)}x${Math.max(a, b)}`;
  // Bilmediğini bildiğinden bul: 9'luda 10'ludan bir eksik; ikisi de 6+ ise 5'liden başla, kalanı ekle (kart 3. satırı)
  function tbTuret(a, b) {
    const lo = Math.min(a, b), hi = Math.max(a, b);
    if (hi === 10 || lo < 6) return null;   // 10'lu kolay (sonuna 0); küçük çarpan 5 ya da daha azsa sıra değiştirilir (kart 2. satırı)
    if (hi === 9) { const n = lo; return { bas: `10 · ${n}`, basV: 10 * n, n, sec: [10 * n, 11 * n, 10 * n + 10], yol: (x, y) => `${x} · ${y} = 10 · ${n} − ${n} = ${10 * n} − ${n}`, m: `10 · ${n} = ${10 * n}. 9 · ${n} için bir grup ${n} eksik: ${10 * n} − ${n}.`, ip: "10'la çarpınca sayının sonuna 0 eklenir." }; }
    { const f = lo, n = hi, ek = Array(f - 5).fill(n).join(" + ");
      return { bas: `5 · ${n}`, basV: 5 * n, n, sec: [5 * n, 5 * n + 5, 5 * n - 5], yol: (x, y) => `${x} · ${y} = 5 · ${n} + ${ek} = ${5 * n} + ${ek}`, m: `5 · ${n} = ${5 * n}. ${f} tane ${n} için ${f - 5} tane ${n} daha: ${5 * n} + ${ek}.`, ip: `5 · ${n}, 10 · ${n} sayısının yarısıdır.` }; }
  }
  function tbIpucu(a, b) {   // hesap ipucu (cevabı söylemez)
    const lo = Math.min(a, b), hi = Math.max(a, b), t = tbTuret(a, b);
    if (t) return `Bildiğinden başla: ${t.bas} = ${t.basV}. ${t.basV === 10 * t.n ? `Sonra bir grup ${t.n} çıkar.` : `Sonra ${Math.min(a, b) - 5} tane ${t.n} ekle.`}`;
    if (lo === 10 || hi === 10) return `10'la çarpınca sayının sonuna 0 eklenir.`;
    if (lo === 5) return `5 · ${hi}, 10 · ${hi} = ${10 * hi} sayısının yarısıdır.`;
    if (lo === 1) return `1 ile çarpınca sayı değişmez.`;
    return `${lo} tane ${hi}: ${Array(lo).fill(hi).join(" + ")}. Art arda ekle.`;
  }
  function tbSoru(tur, a, b) {
    if (tur === "bol") {   // c ÷ a = b
      const c = a * b;
      return { k: `b${c}/${a}`, tur, zor: tbAn(a, b), hizliSn: 7, cevap: b, adimOlabilir: true, satirSon: 4,
        html: `<div class="bc-islem">${c} ${bcX("/")} ${a} = <span class="bc-soru">?</span></div>`, ses: `${c} bölü ${a} kaç?`,
        adimlar: [{ ad: "ters", s: `<b>1. adım:</b> Bölmeyi çarpmaya çevir. Hangisi doğru?`, sec: shuffle([[`${a} · ? = ${c}`, 1], [`${c} · ? = ${a}`, 0]]), satir: 4,
          ipucu: `Bölen sayı ile hangi sayıyı çarparsan ${c} olur?`, sonra: `${a} kere kaç ${c} eder? Şimdi onu bul.` }],
        hata: v => { const x = a * v;
          return { h: "bolme", satir: 4, m: x === c ? "" : `Kontrol et: ${a} · ${v} = ${x}. Bu, ${c} sayısından ${x > c ? "büyük; daha küçük" : "küçük; daha büyük"} bir sayı dene.` }; },
        son: () => ({ html: `<div class="bc-satir">${a} ${bcX("*")} ${b} = ${c} <span class="bc-op">→</span> ${c} ${bcX("/")} ${a} = <b>${b}</b></div><p class="ek">Bölmeyi çarparak kontrol ettik: ${a} kere ${b}, ${c} eder.</p>`, ses: `Çünkü ${a} çarpı ${b}, ${c}.` }) };
    }
    const r = a * b, t = tbTuret(a, b);
    const tekrar = Math.min(a, b) <= 4 && Math.min(a, b) >= 2 ? `${Math.min(a, b)} · ${Math.max(a, b)} = ${Array(Math.min(a, b)).fill(Math.max(a, b)).join(" + ")} = ${r}` : "";
    return { k: `c${a}*${b}`, tur, zor: tbAn(a, b), hizliSn: 6, cevap: r, adimOlabilir: !!t, satirSon: t ? 3 : 1,
      html: `<div class="bc-islem">${a} ${bcX("*")} ${b} = <span class="bc-soru">?</span></div>`, ses: `${a} çarpı ${b} kaç?`,
      adimlar: t ? [{ ad: "turet", s: `<b>1. adım:</b> Bildiğin çarpımdan başla: ${t.bas} kaç?`, sec: shuffle(t.sec.map((v, j) => [String(v), j === 0 ? 1 : 0])), satir: 3, ipucu: t.ip, sonra: t.m }] : [],
      hata: v => v === a + b ? { h: "topla", satir: 1, m: `Çarpma toplama değil: ${a} · ${b}, ${Math.min(a, b)} tane ${Math.max(a, b)} demek.` }
        : Math.abs(v - r) === a || Math.abs(v - r) === b ? { h: "grup", satir: 3, m: `Çok yaklaştın: bir grup ${v < r ? "eksik" : "fazla"} saydın. ${tbIpucu(a, b)}` }
        : { h: "tablo", satir: t ? 3 : 1, m: tbIpucu(a, b) },
      son: () => ({ html: t ? `<div class="bc-satir">${t.yol(a, b)} = <b>${r}</b></div>` : tekrar ? `<div class="bc-satir">${tekrar}</div>` : "", ses: "" }) };
  }
  function tbTurUret(no, k) {
    const yasak = new Set(k.son), al = new Set(), l = [];
    const kolay = () => { const a = pick([2, 3, 4, 5, 5, 10]), b = bcRast(2, 9); return Math.random() < .5 ? [a, b] : [b, a]; };
    const zor = () => { const a = bcRast(6, 9), b = bcRast(3, 9); return Math.random() < .5 ? [a, b] : [b, a]; };
    const kolayMi = (a, b) => Math.min(a, b) <= 5 || a === 10 || b === 10;
    const ekle = (tur, a, b) => { const q = tbSoru(tur, a, b); if (al.has(q.zor) || yasak.has(q.k)) return false; al.add(q.zor); l.push(q); return true; };
    const doldur = (tur, uret, n) => { let d = 0; const hedef = l.length + n; while (l.length < hedef && d++ < 300) { const [a, b] = uret(); ekle(tur, a, b); } };
    // önce yanlış yapılanlar (en çok 3), seviyeye uyanlar
    const zorL = shuffle((k.zor || []).slice()).map(s => s.split("x").map(Number)).filter(([a, b]) => no === 1 ? kolayMi(a, b) && a !== 1 : true).slice(0, 3);
    zorL.forEach(([a, b]) => { const [x, y] = Math.random() < .5 ? [a, b] : [b, a]; ekle(no === 3 ? "bol" : "carp", x, y); });
    if (no === 1) doldur("carp", kolay, BC_TUR - l.length);
    else if (no === 2) { doldur("carp", kolay, 2); doldur("carp", zor, BC_TUR - l.length); }
    else { doldur("carp", zor, 2); doldur("bol", () => [bcRast(2, 9), bcRast(3, 9)], BC_TUR - l.length); }
    while (l.length < BC_TUR) l.push(tbSoru(no === 3 ? "bol" : "carp", bcRast(2, 9), bcRast(3, 9)));
    return shuffle(l).slice(0, BC_TUR);
  }
  // Çarpma ve bölmede işaret
  function cpSoru(tur, a, b, yazim) {
    const r = tur === "carp" ? a * b : tur === "bol" ? a / b : a + b, ayni = Math.sign(a) === Math.sign(b);
    const op = tur === "carp" ? "*" : tur === "bol" ? (yazim === ":" ? ":" : "/") : "+";
    const opSes = tur === "carp" ? "çarpı" : tur === "bol" ? "bölü" : "artı", opAd = tur === "carp" ? "·" : "÷";
    const sol = tur === "bol" && yazim === "kesir" ? fx(`[[${a < 0 ? "−" : ""}${Math.abs(a)}/${b}]]`) : `${bcSay(a, { parantez: true })} ${bcX(op)} ${bcSay(b, { parantez: true })}`;
    const sg = v => v < 0 ? "eksi" : "artı";
    const A = [{ ad: "islem", s: `<b>1. adım:</b> Bu hangi işlem?`, sec: shuffle([["Toplama (+)", tur === "topla" ? 1 : 0], ["Çarpma ya da bölme (· ÷ : ya da kesir çizgisi)", tur === "topla" ? 0 : 1]]), satir: 1,
      ipucu: "İki sayının arasındaki işaret işlemi söyler: + toplama, · çarpma, ÷ ve : bölme. Kesir çizgisi de bölmedir.", sonra: tur === "topla" ? "Toplama: kartın 3. satırındaki kural." : "Çarpma ya da bölme: kartın 2. satırındaki kural." }];
    if (tur === "topla") {
      const c = bcCoz({ a, b, op: "+" }), bu = bcBuyuk(c);
      A.push({ ad: "kural", s: `<b>2. adım:</b> İşaretlere bak: ${bcSay(a, { isaretli: true })} ve ${bcSay(b, { isaretli: true })}. Aynı mı, farklı mı?`, sec: [["Aynı → topla, işareti koru", ayni ? 1 : 0], ["Farklı → büyükten küçüğü çıkar", ayni ? 0 : 1]], satir: 3,
        ipucu: `Birinci sayı ${sg(a)}, ikinci sayı ${sg(b)}.`, sonra: ayni ? `Aynı işaret: ${Math.abs(a)} + ${Math.abs(b)}, işaret ${sg(a)}.` : `Farklı işaret: ${Math.max(Math.abs(a), Math.abs(b))} − ${Math.min(Math.abs(a), Math.abs(b))}, büyüğün işareti: ${sg(bu)}.` });
    } else A.push({ ad: "isaret", s: `<b>2. adım:</b> İşaretlere bak: ${bcSay(a, { isaretli: true })} ve ${bcSay(b, { isaretli: true })}. Aynı mı, farklı mı?`, sec: [["Aynı → sonuç artı", ayni ? 1 : 0], ["Farklı → sonuç eksi", ayni ? 0 : 1]], satir: 2,
      ipucu: `Birinci sayı ${sg(a)}, ikinci sayı ${sg(b)}.`, sonra: `${ayni ? "Aynı işaret: sonuç artı." : "Farklı işaret: sonuç eksi."} Şimdi işaretsiz ${tur === "carp" ? "çarp" : "böl"}: ${Math.abs(a)} ${opAd} ${Math.abs(b)}.` });
    return { k: `${tur}${a}${op}${b}`, tur, cevap: r, adimlar: A, adimOlabilir: true, satirSon: tur === "topla" ? 3 : 2,
      html: `<div class="bc-islem">${sol} = <span class="bc-soru">?</span></div><div class="bc-donusum"><div class="bc-satir">${bcPisiMini()}${bcKap(a)} ${bcX(op)} ${bcKap(b)}</div></div>`,
      ses: `${sesSay(a)} ${opSes} ${sesSay(b)} kaç?`,
      hata: v => {
        if (tur !== "topla" && v === a + b && a + b !== r) return { h: "islem", satir: 1, m: `Bu bir ${tur === "carp" ? "çarpma" : "bölme"}, toplama değil. Kartın 1. satırına bak.` };
        if (tur === "topla" && (v === a * b || v === -a * b) && v !== r) return { h: "islem", satir: 1, m: "Bu bir toplama, çarpma değil. Toplamada kural başka: kartın 3. satırı." };
        if (tur === "topla") { const ip = bcIpucu({ a, b, op: "+" }, bcHata({ a, b, op: "+" }, v, true)); return { h: "toplama", satir: 3, m: ip.m }; }
        if (v === -r && r !== 0) return { h: "isaret", satir: 2, m: ayni && a < 0 ? `Sayıyı doğru buldun ama işaret yanlış. Toplamada işaret korunur, ${tur === "carp" ? "çarpmada" : "bölmede"} korunmaz: iki eksi → artı.` : "Sayıyı doğru buldun ama işaret yanlış. İşaretler aynı mı, farklı mı? Kartın 2. satırına bak." };
        return { h: "tablo", satir: 2, m: tur === "carp" ? `Önce işaretsiz çarp: ${Math.abs(a)} · ${Math.abs(b)} kaç? ${tbIpucu(Math.abs(a), Math.abs(b))}` : `Önce işaretsiz böl: ${Math.abs(a)} ÷ ${Math.abs(b)}. Kontrol: ${Math.abs(b)} kere kaç ${Math.abs(a)} eder?` };
      },
      son: () => {
        if (tur === "topla") return { html: `<p class="ek">Toplamada: ${ayni ? "işaretler aynı, topla ve işareti koru" : "işaretler farklı, büyükten küçüğü çıkar, büyüğün işaretini koy"}.</p>${bcDogru({ a, b, op: "+" })}`, ses: "" };
        const tek = tur === "carp" && a > 0 && a <= 5 && b < 0 ? `<div class="bc-satir">${a} ${bcX("*")} ${bcSay(b, { parantez: true })} = ${Array(a).fill(bcSay(b, { parantez: true })).join(" + ")} = ${bcSay(r)}</div>` : "";
        return { html: `<div class="bc-satir">${bcKap(a)} ${bcX(op)} ${bcKap(b)} <span class="bc-op">=</span> ${bcKap(r, { acik: true, parla: true })}</div><p class="ek">${ayni ? "Aynı işaret → artı" : "Farklı işaret → eksi"}. İşaretsiz: ${Math.abs(a)} ${opAd} ${Math.abs(b)} = ${Math.abs(r)}.</p>${tek}`, ses: ayni ? "Aynı işaret, artı." : "Farklı işaret, eksi." };
      } };
  }
  function cpTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set();
    const isr = () => { const x = Math.random(); return x < .35 ? [-1, -1] : x < .6 ? [-1, 1] : x < .85 ? [1, -1] : [1, 1]; };
    const ekle = q => { if (yasak.has(q.k) || al.has(q.k)) return false; al.add(q.k); l.push(q); return true; };
    const carp = () => { const [s1, s2] = isr(); return cpSoru("carp", s1 * bcRast(2, 9), s2 * bcRast(2, 9)); };
    const bol = () => { const [s1, s2] = isr(), d = bcRast(2, 9), q = bcRast(2, 9), b = s2 * d, yz = b > 0 && Math.random() < .2 ? "kesir" : Math.random() < .4 ? ":" : "÷"; return cpSoru("bol", s1 * d * q, b, yz); };
    const topla = () => { for (;;) { const ayni = Math.random() < .5, a = -bcRast(1, 9), b = ayni ? -bcRast(1, 9) : bcRast(1, 9), [x, y] = Math.random() < .5 ? [a, b] : [b, a]; if (x + y !== 0) return cpSoru("topla", x, y); } };
    const n = (f, m) => { let d = 0; const h = l.length + m; while (l.length < h && d++ < 200) ekle(f()); };
    if (no === 1) { n(carp, 6); n(topla, 2); }
    else if (no === 2) { n(bol, 6); n(carp, 2); }
    else {   // aynı iki sayı hem toplama hem çarpma (ayırt etme): 2 çift + 2 bölme + 1 çarpma + 1 toplama
      for (let i = 0, d = 0; i < 2 && d < 50; d++) { const [s1, s2] = isr(), a = s1 * bcRast(2, 9), b = s2 * bcRast(2, 9); if (a + b === 0) continue; const q1 = cpSoru("topla", a, b), q2 = cpSoru("carp", a, b); if (yasak.has(q1.k) || yasak.has(q2.k)) continue; ekle(q1); ekle(q2); i++; }
      n(bol, 2); n(carp, 1); n(topla, 1);
    }
    while (l.length < BC_TUR) l.push(carp());
    let L = shuffle(l.slice(0, BC_TUR));
    for (let d = 0; d < 20 && L.some((q, i) => i && L[i - 1].tur !== q.tur && L[i - 1].k.replace(/^\D+/, "").replace(/[*+/:]/, "|") === q.k.replace(/^\D+/, "").replace(/[*+/:]/, "|")); d++) L = shuffle(L);   // çiftler art arda gelmesin
    return L;
  }
  // ---- Kesir parçaları ve denk kesir: şekil, soru üreticileri, anlatım (genel soru akışı; q.kesir = "pd" | "tpd" → cevap kutulara)
  const ebob = (a, b) => b ? ebob(b, a % b) : Math.abs(a);
  const ksF = (p, d, t) => fx(`[[${t ? t + " " : ""}${p}/${d}]]`);
  const ksSes = (p, d, t) => `${t ? t + " tam " : ""}${d}'${BULUNMA(d)} ${p}`;
  const ksYaz = (p, d, t) => `${t ? t + " " : ""}${p}/${d}`;
  const ksBos = (p, d) => `<span class="kesir-w"><span class="kesir"><span>${p === "?" ? '<span class="bc-soru">?</span>' : p}</span><span>${d === "?" ? '<span class="bc-soru">?</span>' : d}</span></span></span>`;
  // Şekil: m bütün (şerit), her biri n eş parça, ilk k parça boyalı; tip "daire" tek bütün (pizza)
  function ksSvg(o) {
    const n = o.n, k = o.k, m = o.m || 1, et = `${m > 1 ? `${m} bütün, her biri` : "Bütün"} ${n} eş parça, ${k} parça boyalı`;
    if (o.tip === "daire") {
      const R = 66, c = 72; let g = "";
      for (let i = 0; i < n; i++) { const a1 = -Math.PI / 2 + 2 * Math.PI * i / n, a2 = a1 + 2 * Math.PI / n, P = a => `${(c + R * Math.cos(a)).toFixed(1)} ${(c + R * Math.sin(a)).toFixed(1)}`;
        g += `<path class="ks-p${i < k ? " on" : ""}" d="M${c} ${c}L${P(a1)}A${R} ${R} 0 0 1 ${P(a2)}Z"/>`; }
      return `<svg viewBox="0 0 144 144" width="${o.w || 150}" role="img" aria-label="${et}">${g}<circle class="ks-dis" cx="${c}" cy="${c}" r="${R}"/></svg>`;
    }
    const W = o.w || 320, H = 42, ara = 12, pd = 4; let g = "";
    for (let j = 0; j < m; j++) { const y = pd + j * (H + ara);
      for (let i = 0; i < n; i++) g += `<rect class="ks-p${j * n + i < k ? " on" : ""}" x="${(pd + i * W / n).toFixed(1)}" y="${y}" width="${(W / n).toFixed(1)}" height="${H}"/>`;
      g += `<rect class="ks-dis" x="${pd}" y="${y}" width="${W}" height="${H}" rx="5"/>`; }
    return `<svg viewBox="0 0 ${W + 2 * pd} ${m * H + (m - 1) * ara + 2 * pd}" width="${W + 2 * pd}" role="img" aria-label="${et}">${g}</svg>`;
  }
  const ksSekil = o => `<div class="ks-sekil">${ksSvg(o)}</div>`;
  // Üç şık: doğru + iki yanlış (adaylardan; olmazsa yakın sayılar)
  const ksUc = (d, aday) => { const y = []; for (const x of [...aday, d + 1, d + 2, d - 1, d + 3]) if (x > 0 && x !== d && !y.includes(x) && y.length < 2) y.push(x); return shuffle([[String(d), 1], ...y.map(x => [String(x), 0])]); };
  const ksTamSoru = '<span class="bc-soru">?</span>';
  function ksParca(n, k, bos, tip) {   // 1. seviye: şekil → kesir (bos: boyanmayan kısım sorulur)
    const p = bos ? n - k : k, sor = bos ? "boyanmayan" : "boyalı";
    return { k: `pa${n}-${k}${bos ? "b" : ""}`, tur: "parca", bos, kesir: "pd", cevap: { p, d: n }, cevapYaz: ksYaz(p, n), cevapHTML: ksF(p, n), adimOlabilir: true, satirSon: 1,
      html: `${ksSekil({ n, k, tip })}<p class="bc-tani-soru"><mark>${bos ? "Boyanmayan" : "Boyalı"}</mark> kısım bütünün kaçta kaçı? Kesirle yaz.</p>`,
      ses: `${bos ? "Boyanmayan" : "Boyalı"} kısım bütünün kaçta kaçı? Kesirle yaz.`,
      dogru: v => v.p * n === v.d * p,
      adimlar: [{ ad: "payda", s: "<b>1. adım:</b> Bütün kaç eş parçaya bölünmüş? Bu sayı <b>payda</b>.", sec: ksUc(n, [k, n - k]), satir: 1,
        ipucu: "Boyalı ve boyasız bütün parçaları say.", sonra: `Payda ${n}: bütün ${n} eş parça. Şimdi ${sor} parçaları say: bu sayı pay.` }],
      hata: v => v.p === n && v.d === p ? { h: "ters", satir: 1, m: "Pay ile paydanın yeri karıştı. Payda altta: bütün kaç eş parça. Pay üstte: kaç parça." }
        : v.p === p && (v.d === k || v.d === n - k) ? { h: "payda", satir: 1, m: "Payda bütün parçaların sayısıdır, yalnız bir rengin değil. Boyalı ve boyasız hepsini say." }
        : v.d === n && v.p === n - p ? { h: "oku", satir: 1, m: `Soruyu yeniden oku: ${sor} kısım soruluyor. Pay, ${sor} parçaların sayısı.` }
        : v.d !== n ? { h: "payda", satir: 1, m: "Paydayı yeniden say: bütün kaç eş parça?" }
        : { h: "pay", satir: 1, m: `Payı yeniden say: kaç parça ${bos ? "boyanmamış" : "boyalı"}?` },
      son: (res, v) => ({ html: `<p class="ek">Payda ${n}: bütün ${n} eş parça. Pay ${p}: ${p} parça ${bos ? "boyanmamış" : "boyalı"}. ${ksF(p, n)}${v && res > 0 && v.d !== n ? ` = ${ksF(v.p, v.d)} (denk kesir)` : ""}</p>`, ses: "" }) };
  }
  function ksBilSekil(n, k, m, tam) {   // 2. seviye: m şerit, k boyalı (n < k < m·n). tam: tam sayılı kesirle, değilse bileşik kesirle yaz
    const t = Math.floor(k / n), r = k % n;
    const o = { adimOlabilir: true, html: `${ksSekil({ n, k, m })}<p class="bc-tani-soru">Her şerit bir bütün. Boyalı kısmı <mark>${tam ? "tam sayılı kesirle" : "bileşik kesirle"}</mark> yaz.</p>`,
      ses: `Her şerit bir bütün. Boyalı kısmı ${tam ? "tam sayılı kesirle" : "bileşik kesirle"} yaz.`,
      son: () => ({ html: `<p class="ek">Bir bütün ${n} eş parça, ${k} parça boyalı: ${ksF(k, n)} = ${ksF(r, n, t)}. ${t} şerit tamamen dolu, son şeritte ${r} parça.</p>`, ses: "" }) };
    if (tam) return { ...o, k: `st${n}-${k}`, tur: "sekilTam", kesir: "tpd", cevap: { t, p: r, d: n }, cevapYaz: ksYaz(r, n, t), cevapHTML: ksF(r, n, t), satirSon: 2,
      dogru: v => v.t === t && v.p === r && v.d === n,
      adimlar: [{ ad: "tam", s: "<b>1. adım:</b> Kaç şerit <b>tamamen</b> boyalı? Bu sayı tam kısım.", sec: ksUc(t, [t + 1, k, r]), satir: 2,
        ipucu: "Bütün parçaları boyalı olan şeritleri say.", sonra: `${t} tam. Şimdi son şeride bak: payda bir şeridin parça sayısı, pay oradaki boyalı parçalar.` }],
      hata: v => v.d === m * n ? { h: "payda", satir: 1, m: "Payda bir bütünün parça sayısıdır: tek şeride bak." }
        : v.d !== n ? { h: "payda", satir: 1, m: "Paydayı yeniden say: bir şerit kaç eş parça?" }
        : v.t !== t ? { h: "tam", satir: 2, m: "Tamamen boyalı şeritleri yeniden say: tam kısım o kadar." }
        : v.p === k ? { h: "kalan", satir: 2, m: "Pay, son şeritteki boyalı parçalar. Dolu şeritler zaten tam kısımda." }
        : { h: "pay", satir: 1, m: "Son şeritteki boyalı parçaları yeniden say." } };
    return { ...o, k: `sb${n}-${k}`, tur: "sekilBil", kesir: "pd", cevap: { p: k, d: n }, cevapYaz: ksYaz(k, n), cevapHTML: ksF(k, n), satirSon: 1,
      dogru: v => v.p * n === v.d * k && v.d === n,
      adimlar: [{ ad: "payda", s: "<b>1. adım:</b> Bir bütün (bir şerit) kaç eş parça? Bu sayı <b>payda</b>.", sec: ksUc(n, [m * n, k]), satir: 1,
        ipucu: "Yalnız bir şeridin parçalarını say.", sonra: `Payda ${n}. Şimdi bütün şeritlerdeki boyalı parçaları say: bu sayı pay.` }],
      hata: v => v.d === m * n ? { h: "payda", satir: 1, m: "Payda bir bütünün parça sayısıdır, bütün şeritlerin değil: tek şeride bak." }
        : v.d !== n ? { h: "payda", satir: 1, m: "Paydayı yeniden say: bir şerit kaç eş parça?" }
        : v.p === r ? { h: "pay", satir: 1, m: "Pay, bütün boyalı parçalar: dolu şeritleri de say." }
        : v.p === n && v.d === k ? { h: "ters", satir: 1, m: "Pay ile paydanın yeri karıştı. Payda altta, pay üstte." }
        : { h: "pay", satir: 1, m: "Bütün şeritlerdeki boyalı parçaları yeniden say." } };
  }
  function ksTam(k, n) {   // [[k/n]] → tam sayılı kesir
    const t = Math.floor(k / n), r = k % n, y1 = r !== t ? [`bölüm ${r}, kalan ${t}`] : [`bölüm ${t + 1}, kalan ${r}`], y2 = `bölüm ${t}, kalan ${r + 1 < n ? r + 1 : r - 1}`;
    return { k: `ta${k}/${n}`, tur: "tam", kesir: "tpd", cevap: { t, p: r, d: n }, cevapYaz: ksYaz(r, n, t), cevapHTML: ksF(r, n, t), adimOlabilir: true, satirSon: 2,
      html: `<div class="bc-islem">${ksF(k, n)} = ${ksTamSoru}</div><p class="bc-tani-soru">Tam sayılı kesir olarak yaz.</p>`, ses: `${ksSes(k, n)}, tam sayılı kesir olarak yaz.`,
      dogru: v => v.t === t && v.p === r && v.d === n,
      adimlar: [{ ad: "bolme", s: `<b>1. adım:</b> Payı paydaya böl: ${k} ÷ ${n}. Bölüm kaç, kalan kaç?`, sec: shuffle([[`bölüm ${t}, kalan ${r}`, 1], [y1[0], 0], [y2, 0]].filter((x, i, a) => a.findIndex(z => z[0] === x[0]) === i)), satir: 2,
        ipucu: `${k} içinde kaç tane ${n} var? Artan kalandır; kalan, paydadan küçük olmalı.`, sonra: "Şimdi yerleştir: bölüm tam kısma, kalan paya. Payda aynı kalır." }],
      hata: v => v.d !== n ? { h: "payda", satir: 2, m: `Payda aynı kalır: ${n}.` }
        : v.t === r && v.p === t ? { h: "yer", satir: 2, m: "Bölüm tam kısma, kalan paya yazılır." }
        : v.p >= n ? { h: "bolme", satir: 2, m: "Pay paydadan küçük olmalı. Bir kez daha böl: tam kısım büyür." }
        : { h: "bolme", satir: 2, m: `Yeniden böl: ${k} içinde kaç tane ${n} var? Artanı paya yaz.` },
      son: () => ({ html: `<div class="bc-satir">${k} ÷ ${n} = ${t}, kalan ${r} → ${ksF(r, n, t)}</div>`, ses: "" }) };
  }
  function ksBil(t, r, n) {   // [[t r/n]] → bileşik kesir
    const P = t * n + r;
    return { k: `bi${t}-${r}/${n}`, tur: "bil", kesir: "pd", cevap: { p: P, d: n }, cevapYaz: ksYaz(P, n), cevapHTML: ksF(P, n), adimOlabilir: true, satirSon: 2,
      html: `<div class="bc-islem">${ksF(r, n, t)} = ${ksTamSoru}</div><p class="bc-tani-soru">Bileşik kesir olarak yaz.</p>`, ses: `${ksSes(r, n, t)}, bileşik kesir olarak yaz.`,
      dogru: v => v.p === P && v.d === n,
      adimlar: [{ ad: "carp", s: `<b>1. adım:</b> Önce tam ile paydayı çarp: ${t} · ${n} kaç?`, sec: ksUc(t * n, [t + n, t * n + r]), satir: 2,
        ipucu: "Tam kısım kaç bütün? Her bütün payda kadar parça.", sonra: `${t} · ${n} = ${t * n}. Şimdi payı ekle: yeni pay. Payda aynı kalır.` }],
      hata: v => v.d !== n ? { h: "payda", satir: 2, m: `Payda aynı kalır: ${n}.` }
        : v.p === t * n ? { h: "unut", satir: 2, m: `Tamları çevirdin; ${r} parçayı eklemeyi unutma.` }
        : v.p === t + n + r ? { h: "carp", satir: 2, m: "Tam ile paydayı topladın; çarpman gerek: tam · payda + pay." }
        : { h: "carp", satir: 2, m: `Tam · payda + pay: ${t} · ${n} + ${r}. Yeniden hesapla.` },
      son: () => ({ html: `<div class="bc-satir">${t} · ${n} + ${r} = ${P} → ${ksF(P, n)}</div>`, ses: "" }) };
  }
  function ksGen(a, b, x, eksik) {   // genişletme: [[a/b]] = [[a·x / b·x]]; eksik "p" (pay sorulur) ya da "d" (payda sorulur)
    const P = a * x, D = b * x, pd = eksik !== "d", cev = pd ? P : D, bil = pd ? b : a, hedef = pd ? D : P;
    const resim = D <= 24 ? `${ksSekil({ n: b, k: a, w: 240 })}${ksSekil({ n: D, k: P, w: 240 })}<p class="ek">Parçalar küçüldü, sayısı ${x} katına çıktı; boyalı kısım aynı.</p>` : "";
    return { k: `ge${a}/${b}x${x}${eksik}`, tur: "gen", cevap: cev, adimOlabilir: true, satirSon: 3,
      html: `<div class="bc-islem">${ksF(a, b)} = ${pd ? ksBos("?", D) : ksBos(P, "?")}</div>`,
      ses: pd ? `${ksSes(a, b)} eşittir ${D}'${BULUNMA(D)} kaç?` : `${ksSes(a, b)} eşittir kaçta ${P}?`,
      adimlar: [{ ad: "kat", s: `<b>1. adım:</b> ${pd ? "Paydaya" : "Paya"} bak: ${bil} → ${hedef}. Kaç katına çıktı?`, sec: ksUc(x, [hedef - bil, hedef]), satir: 3,
        ipucu: `${bil} ile hangi sayıyı çarparsan ${hedef} olur?`, sonra: `${bil} · ${x} = ${hedef}. ${pd ? "Payı" : "Paydayı"} da ${x} ile çarp.` }],
      hata: v => v === (pd ? a + (D - b) : b + (P - a)) ? { h: "topla", satir: 3, m: "Genişletmede ekleme yok, çarpma var. Kaç katına çıktığına bak." }
        : v === x && x !== cev ? { h: "carpan", satir: 3, m: `Bu, çarptığımız sayı. ${pd ? "Payı" : "Paydayı"} da bu sayıyla çarp.` }
        : v === (pd ? a : b) ? { h: "ayni", satir: 3, m: `${pd ? "Payda" : "Pay"} değiştiyse ${pd ? "pay" : "payda"} da değişir: ikisi de aynı sayıyla çarpılır.` }
        : { h: "genhesap", satir: 3, m: `Önce kaç katına çıktığını bul: ${bil} · ? = ${hedef}. Sonra ${pd ? "payı" : "paydayı"} da o sayıyla çarp.` },
      son: () => ({ html: `<div class="bc-satir">${ksF(a, b)} = ${ksF(P, D)}</div><p class="ek">Üstü ve altı ${x} ile çarptık: ${a} · ${x} = ${P}, ${b} · ${x} = ${D}.</p>${resim}`, ses: "" }) };
  }
  function ksSade(a, b, x, eksik) {   // sadeleştirme: [[a·x / b·x]] → [[a/b]] (a/b en sade). eksik "p": [[P/D]] = [[?/b]]; yoksa en sade hâl kutulara
    const P = a * x, D = b * x, resim = D <= 24 ? `${ksSekil({ n: D, k: P, w: 240 })}${ksSekil({ n: b, k: a, w: 240 })}<p class="ek">İki şerit aynı kısmı gösteriyor: denk kesir.</p>` : "";
    const son = () => ({ html: `<div class="bc-satir">${ksF(P, D)} = ${ksF(a, b)}</div><p class="ek">Üstü ve altı ${x} ile böldük: ${P} ÷ ${x} = ${a}, ${D} ÷ ${x} = ${b}. ${a === 1 ? "Pay 1 oldu:" : `${a} ve ${b} artık birlikte bölünemez:`} en sade hâl.</p>${resim}`, ses: "" });
    if (eksik) return { k: `se${P}/${D}`, tur: "sadeEksik", cevap: a, adimOlabilir: true, satirSon: 4, son,
      html: `<div class="bc-islem">${ksF(P, D)} = ${ksBos("?", b)}</div>`, ses: `${ksSes(P, D)} eşittir ${b}'${BULUNMA(b)} kaç?`,
      adimlar: [{ ad: "kat", s: `<b>1. adım:</b> Paydaya bak: ${D} → ${b}. Kaça bölündü?`, sec: ksUc(x, [D - b, b]), satir: 4,
        ipucu: `${D} sayısını hangi sayıya bölersen ${b} olur?`, sonra: `${D} ÷ ${x} = ${b}. Payı da aynı sayıya böl.` }],
      hata: v => v === P - (D - b) ? { h: "cikar", satir: 4, m: "Sadeleştirmede çıkarma yok, bölme var. Payda kaça bölündüyse pay da o sayıya bölünür." }
        : v === P ? { h: "ayni", satir: 4, m: "Payda küçüldüyse pay da küçülür: ikisi de aynı sayıya bölünür." }
        : v === x && x !== a ? { h: "carpan", satir: 4, m: "Bu, böldüğümüz sayı. Payı da bu sayıya böl." }
        : { h: "bol", satir: 4, m: `Önce paydanın kaça bölündüğünü bul: ${D} ÷ ? = ${b}. Sonra payı da o sayıya böl.` } };
    const yan = [2, 3, 5, 7, 4, 6, 9].filter(y => y !== x && !(P % y === 0 && D % y === 0)).slice(0, 2);
    return { k: `sa${P}/${D}`, tur: "sade", kesir: "pd", cevap: { p: a, d: b }, cevapYaz: ksYaz(a, b), cevapHTML: ksF(a, b), adimOlabilir: true, satirSon: 4, son,
      html: `<div class="bc-islem">${ksF(P, D)} = ${ksTamSoru}</div><p class="bc-tani-soru">En sade hâlini yaz.</p>`, ses: `${ksSes(P, D)} kesrinin en sade hâlini yaz.`,
      dogru: v => v.p === a && v.d === b,
      adimlar: [{ ad: "bolen", s: `<b>1. adım:</b> ${P} ve ${D} birlikte hangi sayıya tam bölünür?`, sec: shuffle([[String(x), 1], ...yan.map(y => [String(y), 0])]), satir: 4,
        ipucu: "Önce 2, 3 ve 5'i dene: ikisi de tam bölünüyor mu?", sonra: `Şimdi pay ve paydayı ${x} sayısına böl. Sonra bak: tekrar bölünür mü?` }],
      hata: v => v.p === P && v.d === D ? { h: "bol", satir: 4, m: "Kesri aynen yazdın. Üstü ve altı aynı sayıya böl." }
        : v.p * D === v.d * P && v.p < P && ebob(v.p, v.d) > 1 ? { h: "yarim", satir: 4, m: `Denk ama en sade değil: ${v.p} ve ${v.d} yine birlikte bölünür. Bir daha böl.` }
        : v.p * D === v.d * P && v.p > P ? { h: "genis", satir: 4, m: "Bu genişletme oldu. Sadeleştirmede çarpmayız, böleriz." }
        : P - v.p === D - v.d && v.p > 0 && v.p < P ? { h: "cikar", satir: 4, m: "Sadeleştirmede çıkarma yok, bölme var: üstü ve altı aynı sayıya böl." }
        : v.p === b && v.d === a ? { h: "ters", satir: 1, m: "Pay ile paydanın yeri karıştı. Pay üstte kalır." }
        : { h: "bol", satir: 4, m: "Pay ve paydayı aynı sayıya böl. İkisini de kontrol et: tam bölünüyor mu?" } };
  }
  function ksTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set();
    const ekle = q => { if (!q || yasak.has(q.k) || al.has(q.k)) return false; al.add(q.k); l.push(q); return true; };
    const n_ = (f, m) => { let d = 0; const h = l.length + m; while (l.length < h && d++ < 200) ekle(f()); };
    const parca = bos => () => { const n = bcRast(2, 10), kk = bcRast(1, n - 1); return ksParca(n, kk, bos, Math.random() < .5 ? "daire" : "serit"); };
    const sekil = tam => () => { const n = bcRast(2, 5), m = n <= 3 ? 3 : 2; let kk; do kk = bcRast(n + 1, m * n - 1); while (kk % n === 0); return ksBilSekil(n, kk, m, tam); };
    const tamS = () => { const n = bcRast(2, 9), t = bcRast(1, 4), r = bcRast(1, n - 1); return ksTam(t * n + r, n); };
    const bilS = () => { const n = bcRast(2, 9), t = bcRast(1, 4), r = bcRast(1, n - 1); return ksBil(t, r, n); };
    const indir = () => { for (;;) { const b = bcRast(2, 9), a = bcRast(1, b - 1); if (ebob(a, b) === 1) return [a, b]; } };
    const gen = () => { const [a, b] = indir(), x = bcRast(2, 6); return b * x <= 54 ? ksGen(a, b, x, a >= 2 && Math.random() < .3 ? "d" : "p") : null; };
    // Paydayı 10 ya da 100 yap (u1k4'ün "Paydayı 10, 100, 1000 yap" kavramına hazırlık)
    const gen10 = () => { const [a, b, D] = pick([[1, 2, 10], [1, 5, 10], [2, 5, 10], [3, 5, 10], [4, 5, 10], [1, 2, 100], [1, 4, 100], [3, 4, 100], [2, 5, 100], [1, 20, 100], [3, 20, 100], [7, 20, 100], [1, 25, 100], [2, 25, 100], [1, 50, 100], [9, 50, 100], [3, 10, 100], [7, 10, 100]]); return ksGen(a, b, D / b, "p"); };
    const sade = e => () => { const [a, b] = indir(), x = bcRast(2, 5); return b * x <= 45 ? ksSade(a, b, x, e) : null; };
    if (no === 1) { n_(parca(false), 6); n_(parca(true), 2); }
    else if (no === 2) { n_(sekil(true), 2); n_(sekil(false), 1); n_(tamS, 2); n_(bilS, 2); n_(parca(false), 1); }
    else if (no === 3) { n_(gen, 4); n_(gen10, 2); n_(() => Math.random() < .5 ? tamS() : bilS(), 2); }
    else { n_(sade(), 4); n_(sade("p"), 2); n_(gen, 2); }
    while (l.length < BC_TUR) l.push(parca(false)());
    const L = shuffle(l.slice(0, BC_TUR)), asil = { 1: "parca", 2: "sekilTam", 3: "gen", 4: "sade" }[no];
    const i0 = L.findIndex(q => q.tur === asil && !q.bos); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const ksEs = (...p) => `<div class="bc-satir">${p.join(' <span class="bc-op">=</span> ')}</div>`;
  const ksPd = (p, d, vurgu) => `<span class="kesir-w"><span class="kesir"><span${vurgu === "p" ? ' class="ks-vurgu"' : ""}>${p}</span><span${vurgu === "d" ? ' class="ks-vurgu"' : ""}>${d}</span></span></span>`;
  const BC_ANLAT_KESIR = {
    1: () => [
      { s: "Merhaba, ben Pisi! Bir bütünü <mark>eş parçalara</mark> bölelim. Bu şerit beş eş parça.", satir: 1, g: ksSekil({ n: 5, k: 0 }) },
      { s: "İki parçayı boyadım. <mark>Payda</mark>, bütünün kaç eş parça olduğunu söyler: beş. Payda altta durur.", satir: 1, g: ksSekil({ n: 5, k: 2 }) + bcBuyukYaz(ksPd(2, 5, "d")) },
      { s: "<mark>Pay</mark>, kaç parça aldığımızı söyler: iki. Pay üstte durur. Okunuşu: <mark>beşte iki</mark>.", satir: 1, g: ksSekil({ n: 5, k: 2 }) + bcBuyukYaz(ksPd(2, 5, "p")) },
      { s: "Soruyu dikkatle oku. <mark>Boyanmayan</mark> kısım sorulursa boyasız parçaları sayarsın: beşte üç.", satir: 1, g: ksSekil({ n: 5, k: 2 }) + bcBuyukYaz(ksF(3, 5)) },
      { s: "Pizza da olur. Altı eş dilimden biri yendi: <mark>altıda bir</mark>.", satir: 1, g: ksSekil({ n: 6, k: 1, tip: "daire" }) + bcBuyukYaz(ksF(1, 6)) }],
    2: () => [
      { s: "Bazen boyalı kısım <mark>bir bütünden fazla</mark>. İki şerit var, her biri dört eş parça.", satir: 2, g: ksSekil({ n: 4, k: 7, m: 2 }) },
      { s: "Bir bütün dört parça: <mark>payda dört</mark>. Yedi parça boyalı: dörtte yedi. Pay paydadan büyük; buna <mark>bileşik kesir</mark> denir.", satir: 2, g: ksSekil({ n: 4, k: 7, m: 2 }) + bcBuyukYaz(ksF(7, 4)) },
      { s: "Bir şerit tamamen dolu: <mark>bir tam</mark>. Öbüründe dört parçadan üçü boyalı: bir tam dörtte üç. Buna <mark>tam sayılı kesir</mark> denir.", satir: 2, g: ksSekil({ n: 4, k: 7, m: 2 }) + bcBuyukYaz(`${ksF(7, 4)} = ${ksF(3, 4, 1)}`) },
      { s: "Hesapla da bulursun: <mark>yediyi dörde böl</mark>. Bölüm bir, kalan üç. Bölüm tam, kalan pay, payda aynı.", satir: 2, g: bcBuyukYaz(`7 ÷ 4 = 1, kalan 3`) + `<div class="bc-satir">${ksF(3, 4, 1)}</div>` },
      { s: "Geri çevirirken: <mark>tam çarpı payda, artı pay</mark>. Bir çarpı dört, dört. Dört artı üç, yedi. Dörtte yedi.", satir: 2, g: bcBuyukYaz(`1 · 4 + 3 = 7`) + ksEs(ksF(3, 4, 1), ksF(7, 4)) }],
    3: () => [
      { s: "Şimdi denk kesir. Şeridin yarısı boyalı: <mark>ikide bir</mark>.", satir: 3, g: ksSekil({ n: 2, k: 1 }) + bcBuyukYaz(ksF(1, 2)) },
      { s: "Her parçayı ikiye böldüm. Artık dört parça var, ikisi boyalı. <mark>Boyalı kısım değişmedi!</mark>", satir: 3, g: ksSekil({ n: 2, k: 1 }) + ksSekil({ n: 4, k: 2 }) },
      { s: "Yani ikide bir, dörtte ikiye eşit. <mark>Üstü ve altı aynı sayıyla çarptık</mark>: ikiyle. Buna genişletme denir.", satir: 3, g: ksEs(ksF(1, 2), ksPd("1 · 2", "2 · 2"), ksF(2, 4)) },
      { s: "Soru böyle gelir: ikide bir, onda kaç? Önce paydaya bak: <mark>ikiden ona, beş katı</mark>. Payı da beşle çarp: beş.", satir: 3, g: ksEs(ksF(1, 2), ksBos("?", 10)) + bcBuyukYaz("2 · 5 = 10 → 1 · 5 = 5") },
      { s: "Dikkat: genişletmede <mark>ekleme yok, çarpma var</mark>. Paydaya sekiz eklenmedi, beşle çarpıldı.", satir: 3, g: ksEs(ksF(1, 2), ksF(5, 10)) }],
    4: () => [
      { s: "Sadeleştirme genişletmenin tersi: <mark>üstü ve altı aynı sayıya böl</mark>.", satir: 4, g: bcBuyukYaz(ksF(6, 9)) },
      { s: "Altı ve dokuz birlikte hangi sayıya bölünür? <mark>Üçe</mark>. Altı bölü üç, iki. Dokuz bölü üç, üç.", satir: 4, g: ksEs(ksF(6, 9), ksPd("6 ÷ 3", "9 ÷ 3"), ksF(2, 3)) },
      { s: "İki ve üç artık birlikte bölünemez. Kesir <mark>en sade hâlinde</mark>. Şeritte de dokuzda altı ile üçte iki <mark>aynı kısmı</mark> gösterir.", satir: 4, g: ksSekil({ n: 9, k: 6 }) + ksSekil({ n: 3, k: 2 }) },
      { s: "Ortak böleni ararken önce <mark>iki, üç ve beşi</mark> dene. Bir kez bölmek yetmeyebilir: <mark>tekrar bak</mark>.", satir: 4, g: ksEs(ksF(12, 16), ksF(6, 8), ksF(3, 4)) },
      { s: "Bu seviyede genişletme de gelir. Sayılar büyüyorsa <mark>çarp</mark>, küçülüyorsa <mark>böl</mark>.", satir: 3, g: ksEs(ksF(2, 3), ksBos("?", 12)) + ksEs(ksF(8, 12), ksBos("?", 3)) }]
  };
  const bcTbYaz = (s, g) => bcBuyukYaz(s) + (g || "");
  const BC_ANLAT_TABLO = {
    1: () => [
      { s: "Merhaba, ben Pisi! Çarpma, aynı sayıyı <mark>tekrar tekrar toplamaktır</mark>.", satir: 1, g: bcTbYaz(`4 ${bcX("*")} 3`) },
      { s: "Dört kere üç: <mark>dört tane üçü topla</mark>. Üç, altı, dokuz, on iki.", satir: 1, g: bcTbYaz("3 + 3 + 3 + 3 = 12") },
      { s: "<mark>Sıra fark etmez</mark>. Üç kere sekiz, sekiz kere üç ile aynıdır. Kolay olanı düşün.", satir: 2, g: bcTbYaz(`3 ${bcX("*")} 8 = 8 ${bcX("*")} 3`) },
      { s: "On ile çarpmak kolay: <mark>sayının sonuna sıfır ekle</mark>. Beşle çarpmak, onla çarpmanın <mark>yarısıdır</mark>.", satir: 2, g: bcTbYaz(`10 ${bcX("*")} 6 = 60`, `<div class="bc-satir">5 ${bcX("*")} 6 = 30</div>`) }],
    2: () => [
      { s: "Altı, yedi, sekiz, dokuz çarpımları zor gelebilir. Baştan saymana gerek yok: <mark>bildiğinden başla</mark>.", satir: 3, g: bcTbYaz(`7 ${bcX("*")} 8 = ?`) },
      { s: "Yedi tane sekiz, <mark>beş tane sekiz ile iki tane sekiz</mark> demek. Beş kere sekiz, kırk.", satir: 3, g: bcTbYaz(`7 ${bcX("*")} 8 = 5 ${bcX("*")} 8 + 8 + 8`) },
      { s: "Kırka iki tane sekiz ekle: <mark>kırk sekiz, elli altı</mark>.", satir: 3, g: bcTbYaz("40 + 8 + 8 = 56") },
      { s: "Dokuzlu çarpımlarda <mark>ondan bir grup eksik</mark> düşün. On kere altı, altmış. Bir tane altı eksik: elli dört.", satir: 3, g: bcTbYaz(`9 ${bcX("*")} 6 = 60 − 6 = 54`) }],
    3: () => [
      { s: "Bölme, çarpmanın <mark>tersidir</mark>.", satir: 4, g: bcTbYaz(`56 ${bcX("/")} 7 = ?`) },
      { s: "Elli altı bölü yedi için kendine sor: <mark>yedi kere kaç, elli altı eder?</mark>", satir: 4, g: bcTbYaz(`7 ${bcX("*")} ? = 56`) },
      { s: "Yedi kere sekiz, elli altı. Öyleyse cevap <mark>sekiz</mark>.", satir: 4, g: bcTbYaz(`7 ${bcX("*")} 8 = 56`, `<div class="bc-satir">56 ${bcX("/")} 7 = 8</div>`) },
      { s: "Emin değilsen <mark>çarparak kontrol et</mark>. Çarpım tutuyorsa cevabın doğru.", satir: 4, g: bcTbYaz(`8 ${bcX("*")} 7 = 56 ✓`) }]
  };
  const cpIki = (a, op, b, r, parla) => `<div class="bc-satir">${bcKap(a)} ${bcX(op, parla)} ${bcKap(b)}${r === undefined ? "" : ` <span class="bc-op">=</span> ${bcKap(r, { acik: true, parla: true })}`}</div>`;
  const BC_ANLAT_CARPMA = {
    1: () => [
      { s: "Merhaba, ben Pisi! Toplamayı biliyorsun. Şimdi çarpma. Ama dikkat: <mark>kural işleme göre değişir</mark>.", satir: 1, g: cpIki(-3, "+", -4) + cpIki(-3, "*", -4) },
      { s: "Önce işleme bak. İki sayının arasında nokta varsa <mark>çarpma</mark>.", satir: 1, g: cpIki(-3, "*", -4, undefined, true) },
      { s: "Çarpmada önce işaretsiz çarp: <mark>üç kere dört, on iki</mark>.", satir: 2, g: bcBuyukYaz(`3 ${bcX("*")} 4 = 12`) },
      { s: "Sonra işarete bak. Eksi ve eksi, işaretler aynı. <mark>Aynı işaret, artı</mark>. Sonuç artı on iki.", satir: 2, g: cpIki(-3, "*", -4, 12) },
      { s: "Toplamada ise <mark>işareti koruruz</mark>: eksi üç artı eksi dört, eksi yedi. İşlem değişince kural değişir.", satir: 3, g: `<div class="bc-satir">${bcKap(-3)} ${bcX("+")} ${bcKap(-4)} <span class="bc-op">=</span> ${bcKap(-7, { parla: true })}</div>` }],
    2: () => [
      { s: "Bölmede de işaret kuralı <mark>çarpmadakiyle aynı</mark>.", satir: 2, g: cpIki(-24, "/", 8) },
      { s: "Önce işaretsiz böl: <mark>yirmi dört bölü sekiz, üç</mark>.", satir: 2, g: bcBuyukYaz(`24 ${bcX("/")} 8 = 3`) },
      { s: "Eksi ve artı, işaretler farklı. <mark>Farklı işaret, eksi</mark>. Sonuç eksi üç.", satir: 2, g: `<div class="bc-satir">${bcKap(-24)} ${bcX("/")} ${bcKap(8)} <span class="bc-op">=</span> ${bcKap(-3, { parla: true })}</div>` },
      { s: "Bölme üç türlü yazılır: bölü işareti, <mark>iki nokta</mark> ve <mark>kesir çizgisi</mark>. Hepsi aynı bölme.", satir: 4, g: bcBuyukYaz(`${bcSay(-12, { parantez: true })} ${bcX("/")} 3 = ${bcSay(-12, { parantez: true })} ${bcX(":")} 3 = ${fx("[[−12/3]]")}`) }],
    3: () => [
      { s: "Bu seviyede hepsi karışık. Her soruda <mark>önce işleme bak</mark>.", satir: 1, g: bcBuyukYaz(`${bcX("+")} ${bcX("*")} ${bcX("/")}`) },
      { s: "Çarpma ya da bölmeyse: <mark>aynı işaret artı, farklı işaret eksi</mark>.", satir: 2, g: cpIki(-5, "*", -2, 10) },
      { s: "Toplamaysa: işaretler aynıysa <mark>topla, işareti koru</mark>; farklıysa büyükten küçüğü çıkar.", satir: 3, g: `<div class="bc-satir">${bcKap(-5)} ${bcX("+")} ${bcKap(-2)} <span class="bc-op">=</span> ${bcKap(-7, { parla: true })}</div>` },
      { s: "Aynı iki sayı, iki farklı sonuç. <mark>İşlem neyse kural o</mark>.", satir: 1, g: cpIki(-5, "*", -2, 10) + `<div class="bc-satir">${bcKap(-5)} ${bcX("+")} ${bcKap(-2)} <span class="bc-op">=</span> ${bcKap(-7, { parla: true })}</div>` }]
  };
  // ---- Sağdaki büyüktür: sayılar, soru üreticileri, anlatım (genel soru akışı; cevap q.secim: sembol / sayı seçimi, q.sira: sırayla dokun)
  // Sayı: {v (değer), h (html), s (ses), k (anahtar), tam}
  const kaT = n => ({ v: n, h: bcSay(n), s: sesSay(n), k: String(n), tam: true });
  const kaK = (p, d, eksi) => ({ v: (eksi ? -1 : 1) * p / d, h: `<span class="bc-s ${eksi ? "bc-neg" : "bc-pos"}">${fx(`[[${eksi ? "-" : ""}${p}/${d}]]`)}</span>`, s: `${eksi ? "eksi " : ""}${d}'${BULUNMA(d)} ${p}`, k: `${eksi ? "-" : ""}${p}/${d}` });
  const kaO = x => ({ v: x, h: bcSay(x), s: (x < 0 ? "eksi " : "") + String(Math.abs(x)).replace(".", " virgül "), k: String(x) });
  const KA_SEM = { "-1": "&lt;", "1": "&gt;", "0": "=" }, KA_SEMS = { "-1": "küçüktür", "1": "büyüktür", "0": "eşittir" };
  const kaBas = (on, m) => on ? on + m.charAt(0).toLocaleLowerCase("tr") + m.slice(1) : m;   // "Küçük olan soruluyor: " + kural (tek cümle)
  const kaRel = (A, B) => Math.abs(A.v - B.v) < 1e-9 ? 0 : Math.sign(A.v - B.v);
  const kaTip = (A, B) => A.v < 0 && B.v < 0 ? "eksi" : A.v > 0 && B.v > 0 ? "arti" : "farkli";
  const kaEs = (A, r, B) => `${A.h} <b class="ka-sem">${KA_SEM[r]}</b> ${B.h}`;
  const kaSd = L => bcNoktaSd(L.map(x => ({ v: x.v })));
  const kaAralik = L => { let lo = Math.min(0, ...L) - 1, hi = Math.max(0, ...L) + 1; while (hi - lo < 6) { if ((hi - lo) % 2) lo--; else hi++; } return { min: lo, max: hi }; };
  // İki sayı: form "sembol" (A □ B → <, >, =) · "buyuk" / "kucuk" (Hangisi daha büyük/küçük? A, B, İkisi eşit). o.adim: "yer" (sayı doğrusunda dokun) | "isaret" (işaretler → 0'a uzaklık)
  function kaSoru(A, B, form, o = {}) {
    const r = kaRel(A, B), tip = kaTip(A, B), buyuk = form === "buyuk";
    const q = { k: `${form}:${A.k}:${B.k}`, tur: form, adimOlabilir: !!o.adim, satirSon: r === 0 ? 4 : tip === "eksi" ? 3 : tip === "farkli" ? 2 : 1, adimlar: [] };
    if (form === "sembol") {
      q.html = `<div class="bc-islem ka-islem">${A.h} <span class="ka-bos"><span class="bc-soru">?</span></span> ${B.h}</div><p class="bc-tani-soru">Boşluğa hangi sembol gelir?</p>`;
      q.ses = `${A.s} ile ${B.s} arasına hangi sembol gelir?`;
      q.secim = [["&lt;", "-1", "küçüktür"], ["&gt;", "1", "büyüktür"], ["=", "0", "eşittir"]];
      q.cevap = String(r); q.cevapHTML = KA_SEM[r]; q.cevapYaz = { "-1": "<", "1": ">", "0": "=" }[r];
    } else {
      q.html = `<div class="bc-islem ka-islem">${A.h} <span class="ka-ve">ve</span> ${B.h}</div><p class="bc-tani-soru">Hangisi daha <mark>${buyuk ? "büyük" : "küçük"}</mark>?</p>`;
      q.ses = `${A.s} ve ${B.s}. Hangisi daha ${buyuk ? "büyük" : "küçük"}?`;
      q.secim = [[A.h, "a"], [B.h, "b"], ["İkisi eşit", "e"]];
      q.cevap = r === 0 ? "e" : (r > 0) === buyuk ? "a" : "b"; q.cevapHTML = q.cevap === "e" ? "İkisi eşit" : q.cevap === "a" ? A.h : B.h; q.cevapYaz = q.cevap === "e" ? "eşit" : q.cevap === "a" ? A.k : B.k;
    }
    const secRel = v => form === "sembol" ? +v : v === "e" ? 0 : (v === "a") === buyuk ? 1 : -1;   // seçilen cevabın A ile B arasındaki ilişkisi
    if (o.adim === "yer") {
      const sy = [A.v, B.v].filter((x, i, a) => a.indexOf(x) === i);
      q.adimlar.push({ ad: "yer", nokta: { sayilar: sy, ...kaAralik(sy) }, s: `<b>1. adım:</b> Sayıları sayı doğrusunda bul ve dokun.`, satir: 1, sonra: r === 0 ? "Sayılar yerinde. İkisi aynı yerde mi?" : "Sayılar yerinde. Karta bak: sağdaki büyük." });
    }
    if (o.adim === "isaret") {
      q.adimlar.push({ ad: "isaret", s: "<b>1. adım:</b> İşaretlere bak. Hangisi doğru?", satir: 2, ipucu: "Önünde − olan sayı eksidir; işaretsiz sayı artıdır; 0'ın işareti yoktur.",
        sec: shuffle([["İkisi de eksi", tip === "eksi" ? 1 : 0], ["İşaretleri farklı (ya da biri 0)", tip === "farkli" ? 1 : 0], ["İkisi de artı", tip === "arti" ? 1 : 0]]),
        sonra: tip === "eksi" ? (o.denk ? "İkisi de eksi. Şimdi değerlerine bak." : "İkisi de eksi: eksiler ters sıralanır.") : tip === "farkli" ? "İşaretler farklı: hesap yapmana gerek yok. Karta bak: 2. satır." : "İkisi de artı: sağdaki büyük." });
      if (tip === "eksi" && r !== 0) q.adimlar.push({ ad: "uzak", s: "<b>2. adım:</b> Hangisi 0'a daha uzak?", satir: 3, ipucu: "İşareti sil, sayıya bak: büyük olan 0'a daha uzak.",
        sec: shuffle([[A.h, Math.abs(A.v) > Math.abs(B.v) ? 1 : 0], [B.h, Math.abs(B.v) > Math.abs(A.v) ? 1 : 0]]), sonra: "0'a daha uzak olan eksi sayı küçüktür." });
    }
    q.hata = v => {
      const c = secRel(v), oku = form === "kucuk" ? "Küçük olan soruluyor: " : buyuk ? "Büyük olan soruluyor: " : "";
      if (r === 0) return { h: "esit", satir: 4, m: o.denk ? "İki kesir denk: aynı değeri gösteriyor. Değerler eşitse = gelir." : "İki sayı aynı: değerleri eşit." };
      if (c === 0) return { h: "esit", satir: 1, m: "Bu sayılar eşit değil. Sayı doğrusunda hangisi daha sağda?" };
      if (tip === "eksi") return { h: "eksi", satir: 3, m: kaBas(oku, "İki eksi sayıdan 0'a daha uzak olan küçüktür.") };
      if (tip === "farkli") return { h: "isaret", satir: 2, m: kaBas(oku, A.v === 0 || B.v === 0 ? (A.v + B.v < 0 ? "Eksi sayılar 0'ın solunda: 0'dan küçük." : "Artı sayılar 0'ın sağında: 0'dan büyük.") : "Eksi sayı 0'dan da artı sayılardan da küçüktür.") };
      return form === "sembol" ? { h: "sembol", satir: 4, m: "Önce hangisi büyük, onu bul: sağdaki büyük. Büyük sayı solda ise &gt;, sağda ise &lt; gelir." } : { h: "oku", satir: 1, m: kaBas(oku, "Sağdaki büyük.") };
    };
    q.son = () => {
      const [bb, kk] = r > 0 ? [A, B] : [B, A];
      const ac = r === 0 ? (o.denk ? "Denk kesirler aynı değeri gösterir: eşit." : "Aynı sayı: eşit.")
        : tip === "eksi" ? `İkisi de eksi: ${kk.h} 0'a daha uzak, bu yüzden küçük.`
        : tip === "farkli" ? `Negatif &lt; 0 &lt; pozitif: ${kk.h} küçük. Hesap gerekmedi.`
        : `${bb.h} daha sağda: sağdaki büyük.`;
      const sd = A.tam && B.tam && r !== 0 && Math.max(Math.abs(A.v), Math.abs(B.v)) <= 12 ? kaSd([A, B]) : "";
      return { html: `<div class="bc-satir ka-son">${kaEs(A, r, B)}</div><p class="ek">${ac}${form === "sembol" ? ` Okunuşu: ${A.s} ${KA_SEMS[r]} ${B.s}.` : ""}</p>${sd}`, ses: "" };
    };
    return q;
  }
  // Sıralama: dört sayı, sırayla dokun (küçükten büyüğe ya da büyükten küçüğe)
  function kaSira(L, buyukten) {
    const H = [...L].sort((x, y) => buyukten ? y.v - x.v : x.v - y.v), sem = buyukten ? "&gt;" : "&lt;", yon = buyukten ? "büyükten küçüğe" : "küçükten büyüğe";
    return { k: `sira:${L.map(x => x.k).sort().join(",")}${buyukten ? "b" : ""}`, tur: "sira", sira: { ogeler: L, hedef: H }, adimOlabilir: true, satirSon: 1,
      html: `<p class="bc-tani-soru">Sayıları <mark>${yon}</mark> sırala: sırayla dokun.</p>`, ses: `Sayıları ${yon} sırala. Sırayla dokun.`,
      cevap: H.map(x => x.k).join(" "), cevapYaz: H.map(x => x.k).join(buyukten ? " > " : " < "), cevapHTML: H.map(x => x.h).join(` <b class="ka-sem">${sem}</b> `),
      dogru: v => v.join(" ") === H.map(x => x.k).join(" "),
      adimlar: [{ ad: "uc", s: `<b>1. adım:</b> En ${buyukten ? "büyük" : "küçük"} sayı hangisi?`, sec: shuffle(L.map(x => [x.h, x === H[0] ? 1 : 0])), satir: buyukten ? 1 : 3,
        ipucu: buyukten ? "En büyük, sayı doğrusunda en sağda." : "En küçük, sayı doğrusunda en solda: 0'a en uzak eksi sayı.", sonra: `Şimdi en ${buyukten ? "büyükten" : "küçükten"} başlayıp sırayla dokun.` }],
      hata: v => {
        const i = v.findIndex((x, j) => x !== H[j].k), X = L.find(x => x.k === v[i]) || H[i], Y = H[i];
        if (X.v < 0 && Y.v < 0) return { h: "eksi", satir: 3, m: `${X.h} ile ${Y.h} sayılarına yeniden bak: iki eksi sayıdan 0'a daha uzak olan küçüktür.` };
        if ((X.v < 0) !== (Y.v < 0)) return { h: "isaret", satir: 2, m: `${X.h} ile ${Y.h} sayılarına yeniden bak: eksi sayı 0'dan da artı sayılardan da küçüktür.` };
        return { h: "sira", satir: 1, m: `${X.h} ile ${Y.h} sayılarına yeniden bak: sayı doğrusunda sağdaki büyük.` };
      },
      son: () => ({ html: `<div class="bc-satir ka-son">${H.map(x => x.h).join(` <b class="ka-sem">${sem}</b> `)}</div><p class="ek">${buyukten ? "En sağdan başlayıp sola doğru okuduk." : "Sayı doğrusunda soldan sağa okuduk."}</p>${kaSd(L)}`, ses: "" }) };
  }
  // Dikey sayı doğrusu (kitap s. 54): sıcaklık, deniz, asansör. Soru "daha soğuk / daha derinde / daha aşağıda" (küçük) ya da tersi (büyük).
  function kaDikey(bag, kucukMu) {
    const sg = () => Math.random() < .5 ? -1 : 1;
    let v1, v2, ad, metin, ses, kel, sifir;
    if (bag === "sicak") { do { v1 = bcRast(-9, 6); v2 = bcRast(-9, 6); } while (v1 === v2 || (v1 >= 0 && v2 >= 0)); ad = ["Pazartesi", "Salı"]; sifir = "0 °C"; kel = kucukMu ? "daha soğuk" : "daha sıcak";
      metin = `Pazartesi sabahı hava <b>${sayiYaz(v1)} °C</b>, salı sabahı <b>${sayiYaz(v2)} °C</b> ölçüldü. Hangi sabah hava <mark>${kel}</mark>?`;
      ses = `Pazartesi sabahı hava ${sesSay(v1)} derece, salı sabahı ${sesSay(v2)} derece ölçüldü. Hangi sabah hava ${kel}?`; }
    else if (bag === "deniz") { v1 = -bcRast(2, 8); do v2 = Math.random() < .35 ? bcRast(2, 5) : -bcRast(1, 8); while (v2 === v1); const [a, b] = Math.random() < .5 ? ["Balık", v2 > 0 ? "Martı" : "Dalgıç"] : ["Dalgıç", v2 > 0 ? "Martı" : "Balık"];
      ad = [a, b]; sifir = "deniz seviyesi"; kel = kucukMu ? (v2 > 0 ? "daha aşağıda" : "daha derinde") : "daha yukarıda";
      const fiil = (ad_, v) => v > 0 ? "uçuyor" : ad_ === "Balık" ? "yüzüyor" : "dalıyor";
      const yer = (ad_, v) => `deniz seviyesinin <b>${Math.abs(v)} metre ${v < 0 ? "altında" : "üstünde"}</b> ${fiil(ad_, v)} (${sayiYaz(v)})`;
      metin = `${a} ${yer(a, v1)}, ${b.toLowerCase()} ${yer(b, v2)}. Hangisi <mark>${kel}</mark>?`;
      ses = `${a} deniz seviyesinin ${Math.abs(v1)} metre altında ${fiil(a, v1)}, ${b.toLowerCase()} ${Math.abs(v2)} metre ${v2 < 0 ? "altında" : "üstünde"} ${fiil(b, v2)}. Hangisi ${kel}?`; }
    else { do { v1 = bcRast(-4, 5); v2 = bcRast(-4, 5); } while (v1 === v2 || (v1 >= 0 && v2 >= 0) || v1 === 0 && v2 === 0); ad = ["Elif", "Mert"]; sifir = "zemin kat"; kel = kucukMu ? "daha aşağıda" : "daha yukarıda";
      const kat = (ad, v) => v === 0 ? `${ad} <b>zemin katta</b> kaldı` : `${ad} <b>${sayiYaz(v)}. kata</b> ${v < 0 ? "indi" : "çıktı"}`, katS = (ad, v) => v === 0 ? `${ad} zemin katta kaldı` : `${ad} ${sesSay(v)}. kata ${v < 0 ? "indi" : "çıktı"}`;
      metin = `${kat("Elif", v1)}, ${kat("Mert", v2)} (zemin kat 0). Kim <mark>${kel}</mark>?`;
      ses = `${katS("Elif", v1)}, ${katS("Mert", v2)}. Kim ${kel}?`; }
    const lo = Math.min(0, v1, v2) - 1, hi = Math.max(0, v1, v2) + 1, gizle = []; for (let v = lo; v <= hi; v++) if (v !== 0) gizle.push(v);
    const renk = v => v < 0 ? "#2364c7" : v > 0 ? "#d9480f" : "#f2c14e";
    const sd = `<div class="sd-wrap ka-dikey">${sdHTML({ min: lo, max: hi, dikey: true, birim: Math.max(16, Math.min(26, 220 / (hi - lo))), sifirEtiketi: sifir, gizle, isaretler: [{ x: v1, etiket: sayiYaz(v1), renk: renk(v1) }, { x: v2, etiket: sayiYaz(v2), renk: renk(v2) }] })}</div>`;
    const dogruI = (kucukMu ? v1 < v2 : v1 > v2) ? 0 : 1, cevap = ["a", "b"][dogruI];
    return { k: `dk:${bag}:${v1}:${v2}:${kucukMu ? 1 : 0}`, tur: "dikey", bag, adimOlabilir: true, satirSon: 1,
      html: `<div class="ka-dikey-kutu">${sd}<p class="bc-tani-soru">${metin}</p></div>`, ses,
      secim: [[ad[0], "a"], [ad[1], "b"], ["İkisi aynı", "e"]], cevap, cevapHTML: ad[dogruI], cevapYaz: ad[dogruI],
      adimlar: [{ ad: "yon", s: `<b>1. adım:</b> “${kel}” olan, dikey sayı doğrusunda nerede?`, satir: 1, sec: shuffle([["Aşağıda: sayısı küçük", kucukMu ? 1 : 0], ["Yukarıda: sayısı büyük", kucukMu ? 0 : 1]]),
        ipucu: kucukMu ? "Soğuk, derin, aşağı: hepsi küçük sayı." : "Sıcak, yüksek, yukarı: hepsi büyük sayı.", sonra: "Şimdi sayılara bak ve seç." }],
      hata: v => v === "e" ? { h: "esit", satir: 1, m: "Sayılar aynı değil. Dikey sayı doğrusunda hangisi daha aşağıda?" }
        : { h: "dikey", satir: 1, m: kucukMu ? `${kel[0].toUpperCase() + kel.slice(1)} olan, sayıca küçük olandır: dikey sayı doğrusunda aşağıdaki.` : `${kel[0].toUpperCase() + kel.slice(1)} olan, sayıca büyük olandır: dikey sayı doğrusunda yukarıdaki.` },
      son: () => ({ html: `<p class="ek">${ad[0]} ${sayiYaz(v1)}, ${ad[1]} ${sayiYaz(v2)}: ${kaEs(kaT(v1), kaRel(kaT(v1), kaT(v2)), kaT(v2))}. ${ad[dogruI]} ${kucukMu ? "aşağıda: sayısı küçük" : "yukarıda: sayısı büyük"}.</p>`, ses: "" }) };
  }
  function kaTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set();
    const ekle = q => { if (!q || yasak.has(q.k) || al.has(q.k)) return false; al.add(q.k); l.push(q); return true; };
    const n_ = (f, m) => { let d = 0; const h = l.length + m; while (l.length < h && d++ < 200) ekle(f()); };
    const cift = (a, b) => Math.random() < .5 ? [a, b] : [b, a];
    const ng = (a = 1, b = 9) => -bcRast(a, b), ps = (a = 1, b = 9) => bcRast(a, b);
    const ikiEksi = (a, b) => { let x, y; do { x = ng(a, b); y = ng(a, b); } while (x === y); return [x, y]; };
    const S2 = (x, y, form, o) => { const [a, b] = cift(x, y); return kaSoru(a, b, form, o); };
    const T2 = (x, y, form, o) => S2(kaT(x), kaT(y), form, o);
    const kesP = (d, ust) => { let p; do p = bcRast(1, ust); while (p % d === 0); return p; };   // tam sayıya eşit kesir yok (−7/7, 6/3)
    const kes = () => { const d = bcRast(3, 9); let p1, p2; do { p1 = kesP(d, d + 3); p2 = kesP(d, d + 3); } while (p1 === p2); return [p1, p2, d]; };
    if (no === 1) {
      const yer = { adim: "yer" };
      n_(() => T2(ng(), ps(), "sembol", yer), Math.random() < .4 ? 3 : 4);
      if (l.length < 4) n_(() => { const v = ng(); return kaSoru(kaT(v), kaT(v), "sembol", yer); }, 1);   // eşit: −12 □ −12 (kitap Uygulayalım 20)
      n_(() => Math.random() < .5 ? T2(ng(), 0, "sembol", yer) : T2(0, ps(), "sembol", yer), 1);
      n_(() => T2(ng(), ps(), "buyuk", yer), 1);
      n_(() => { const [x, y] = ikiEksi(1, 9); return T2(x, y, "sembol", yer); }, 1);
      n_(() => { const [x, y] = ikiEksi(1, 9); return T2(x, y, "kucuk", yer); }, 1);
    } else if (no === 2) {
      const is = { adim: "isaret" };
      n_(() => { const [x, y] = ikiEksi(1, 20); return T2(x, y, "sembol", is); }, 2);
      n_(() => { const x = ng(10, 120), y = x + (Math.random() < .5 ? 1 : -1) * bcRast(1, 3); return T2(x, y, "sembol", is); }, 1);   // −100 □ −99
      n_(() => { const [x, y] = ikiEksi(1, 20); return T2(x, y, "buyuk", is); }, 1);
      n_(() => { const [x, y] = ikiEksi(1, 20); return T2(x, y, "kucuk", is); }, 1);
      n_(() => T2(ng(1, 30), ps(1, 15), "sembol", is), 1);
      n_(() => T2(ng(1, 30), ps(1, 15), "kucuk", is), 1);
      n_(() => { let x, y; do { x = ps(1, 20); y = ps(1, 20); } while (x === y); return T2(x, y, "sembol", is); }, 1);
    } else if (no === 3) {
      const is = { adim: "isaret" };
      n_(() => { const [p1, p2, d] = kes(); return S2(kaK(p1, d, true), kaK(p2, d, true), "sembol", is); }, 2);
      n_(() => { const [p1, p2, d] = kes(); return S2(kaK(p1, d, true), kaK(p2, d, true), "kucuk", is); }, 1);
      n_(() => { let x, y; do { x = bcRast(1, 19); y = bcRast(1, 19); } while (x === y || x % 10 === 0 || y % 10 === 0); return S2(kaO(-x / 10), kaO(-y / 10), "sembol", is); }, 1);
      n_(() => { const d = bcRast(2, 9), p = kesP(d, 2 * d), d2 = bcRast(2, 9); return pick([() => S2(kaK(p, d), kaK(kesP(d2, 3 * d2), d2, true), "sembol", is), () => S2(kaO(bcRast(1, 9) / 10), kaO(-bcRast(11, 39) / 10), "sembol", is), () => S2(kaK(p, d, true), kaT(0), "sembol", is)])(); }, 2);
      n_(() => { const [p1, p2, d] = kes(); return S2(kaK(p1, d, true), kaK(p2, d, true), "buyuk", is); }, 1);
      if (Math.random() < .6) n_(() => { const b = bcRast(2, 5), a = bcRast(1, b - 1), x = bcRast(2, 3); return ebob(a, b) > 1 ? null : S2(kaK(a, b, true), kaK(a * x, b * x, true), "sembol", { ...is, denk: true }); }, 1);
      else n_(() => { const [p1, p2, d] = kes(); return S2(kaK(p1, d, true), kaK(p2, d, true), "buyuk", is); }, 1);
    } else {
      const dort = () => { const s = new Set(); while (s.size < 4) { const v = s.size < 2 ? ng(1, 12) : bcRast(-12, 12); s.add(v); } return shuffle([...s]).map(kaT); };
      n_(() => kaSira(dort(), false), 3);
      n_(() => kaSira(dort(), true), 2);
      n_(() => kaDikey("sicak", Math.random() < .7), 1);
      n_(() => kaDikey("deniz", Math.random() < .7), 1);
      n_(() => kaDikey("kat", Math.random() < .5), 1);
    }
    while (l.length < BC_TUR) l.push(kaSoru(kaT(ng()), kaT(ps()), "sembol", no === 1 ? { adim: "yer" } : { adim: "isaret" }));
    const L = shuffle(l.slice(0, BC_TUR)), asil = { 1: q => q.tur === "sembol" && kaTipQ(q) === "farkli", 2: q => q.tur === "sembol" && /^sembol:-\d+:-\d+$/.test(q.k), 3: q => q.tur === "sembol" && /\//.test(q.k) && /:-.*:-/.test(q.k), 4: q => q.tur === "sira" && !q.k.endsWith("b") }[no];
    const i0 = L.findIndex(asil); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const kaTipQ = q => { const [, a, b] = q.k.split(":"); return +a < 0 && +b < 0 ? "eksi" : +a > 0 && +b > 0 ? "arti" : "farkli"; };
  const kaDikeySd = (a, b, sifir) => `<div class="sd-wrap ka-dikey">${sdHTML({ min: Math.min(0, a, b) - 1, max: Math.max(0, a, b) + 1, dikey: true, birim: 22, sifirEtiketi: sifir, isaretler: [{ x: a, etiket: sayiYaz(a), renk: a < 0 ? "#2364c7" : "#d9480f" }, { x: b, etiket: sayiYaz(b), renk: b < 0 ? "#2364c7" : "#d9480f" }] })}</div>`;
  const kaBY = (...p) => bcBuyukYaz(p.join(" &nbsp; "));
  const BC_ANLAT_KARSI = {
    1: () => [
      { s: "Merhaba, ben Pisi! İki sayıdan hangisi büyük? Bunu <mark>sayı doğrusu</mark> söyler.", satir: 1, g: kaSd([kaT(-3), kaT(1)]) },
      { s: "Sayı doğrusunda <mark>sağa gittikçe sayılar büyür</mark>, sola gittikçe küçülür.", satir: 1, g: `<div class="sd-wrap">${sdHTML({ min: -5, max: 5, oklar: [{ bas: -4, son: 4, etiket: "büyür", renk: "#d9480f" }] })}</div>` },
      { s: "Artı bir, eksi üçün sağında. Öyleyse <mark>artı bir büyük</mark>. Artı bir büyüktür eksi üç.", satir: 1, g: kaSd([kaT(-3), kaT(1)]) + kaBY(kaEs(kaT(1), 1, kaT(-3))) },
      { s: "Eksi beş, eksi ikinin solunda. <mark>Eksi beş küçük</mark>. Eksi beş küçüktür eksi iki.", satir: 1, g: kaSd([kaT(-5), kaT(-2)]) + kaBY(kaEs(kaT(-5), -1, kaT(-2))) },
      { s: "Sembolü seçerken önce büyüğü bul. <mark>Küçük sayı soldaysa küçüktür</mark>, büyük sayı soldaysa büyüktür koyarız. Sayılar aynıysa <mark>eşittir</mark>.", satir: 4, g: kaBY(kaEs(kaT(-5), -1, kaT(7)), kaEs(kaT(-4), 0, kaT(-4))) }],
    2: () => [
      { s: "Beş, sekizden küçük. Peki <mark>eksi beş ile eksi sekiz</mark>?", satir: 3, g: kaBY(kaEs(kaT(5), -1, kaT(8)), `${kaT(-5).h} <b class="ka-sem">?</b> ${kaT(-8).h}`) },
      { s: "Sayı doğrusuna bak: eksi sekiz <mark>daha solda</mark>. Yani eksi sekiz küçük.", satir: 1, g: kaSd([kaT(-8), kaT(-5)]) + kaBY(kaEs(kaT(-8), -1, kaT(-5))) },
      { s: "Kural: iki eksi sayıdan <mark>sıfıra daha uzak olan küçüktür</mark>. Eksiler ters sıralanır.", satir: 3, g: kaBY(kaEs(kaT(5), -1, kaT(8)), kaEs(kaT(-8), -1, kaT(-5))) },
      { s: "Borç gibi düşün: <mark>sekiz lira borcu olan</mark>, beş lira borcu olandan daha zordadır.", satir: 3, g: kaBY(kaEs(kaT(-8), -1, kaT(-5))) },
      { s: "İşaretler farklıysa hesap yok: <mark>eksi sayı her zaman küçük</mark>. Negatif, sıfır, pozitif.", satir: 2, g: kaBY(`${kaT(-100).h} <b class="ka-sem">&lt;</b> 0 <b class="ka-sem">&lt;</b> ${kaT(3).h}`) }],
    3: () => [
      { s: "Kesirlerde ve ondalıkta da kural aynı. <mark>Önce işaretlere bak.</mark>", satir: 2, g: kaBY(`${kaK(7, 9).h} <b class="ka-sem">?</b> ${kaK(12, 5, true).h}`) },
      { s: "İşaretler farklıysa hesap yapma: <mark>pozitif her zaman büyük</mark>.", satir: 2, g: kaBY(kaEs(kaK(7, 9), 1, kaK(12, 5, true))) },
      { s: "İkisi de eksiyse: <mark>sıfıra daha uzak olan küçük</mark>. Yedide beş büyük. Ama eksi yedide beş daha küçük.", satir: 3, g: kaBY(kaEs(kaK(3, 7), -1, kaK(5, 7))) + kaBY(kaEs(kaK(5, 7, true), -1, kaK(3, 7, true))) },
      { s: "Ondalıkta da aynı. Eksi sıfır virgül yedi, sıfıra daha uzak: <mark>daha küçük</mark>.", satir: 3, g: kaBY(kaEs(kaO(-0.7), -1, kaO(-0.3))) },
      { s: "Bazen iki kesir <mark>denktir</mark>: eksi ikide bir ile eksi dörtte iki aynı yeri gösterir. O zaman <mark>eşittir</mark> koyarız.", satir: 4, g: kaBY(kaEs(kaK(1, 2, true), 0, kaK(2, 4, true))) }],
    4: () => [
      { s: "Sıralarken <mark>sayı doğrusunu düşün</mark>. Küçükten büyüğe sıralamak, soldan sağa okumak demek.", satir: 1, g: kaSd([kaT(-6), kaT(-1), kaT(2), kaT(5)]) },
      { s: "Önce <mark>en küçüğü bul</mark>: sıfıra en uzak eksi sayı. Sonra sağa doğru ilerle.", satir: 3, g: kaBY([-6, -1, 2, 5].map(x => kaT(x).h).join(' <b class="ka-sem">&lt;</b> ')) },
      { s: "Büyükten küçüğe sıralarken <mark>en sağdan</mark> başla.", satir: 1, g: kaBY([5, 2, -1, -6].map(x => kaT(x).h).join(' <b class="ka-sem">&gt;</b> ')) },
      { s: "Dikey sayı doğrusunda <mark>yukarıdaki büyük</mark>. Termometre, deniz ve asansör böyledir.", satir: 1, g: kaDikeySd(-7, -3, "0 °C") },
      { s: "<mark>Daha soğuk, daha derin, daha aşağıda</mark> olan, sayıca küçük olandır. Eksi yedi derece, eksi üç dereceden soğuk.", satir: 1, g: kaDikeySd(-7, -3, "0 °C") + kaBY(kaEs(kaT(-7), -1, kaT(-3))) }]
  };
  // ---- Payda kapısı: soru üreticileri ve anlatım (genel soru akışı; cevap kesir kutularına, 4. seviyede işaretli: q.isaretli)
  // Soru: a/b op c/d (a, c işaretli pay; 4. seviyede eksi olabilir). D = ortak payda (EKOK: büyük paydanın katlarını saymanın sonucu).
  const ekok = (x, y) => x / ebob(x, y) * y;
  const pdK = (p, d, renk) => `<span class="bc-s${renk ? (p < 0 ? " bc-neg" : " bc-pos") : ""}">${fx(`[[${p < 0 ? "-" : ""}${Math.abs(p)}/${d}]]`)}</span>`;
  const pdP = (p, d, renk) => p < 0 ? `(${pdK(p, d, renk)})` : pdK(p, d, renk);
  const pdSes = (p, d) => `${p < 0 ? "eksi " : ""}${d}'${BULUNMA(d)} ${Math.abs(p)}`;
  const pdOp = op => op === "+" ? "+" : "−";
  const pdNin = n => n % 10 ? ["", "in", "nin", "ün", "ün", "in", "nın", "nin", "in", "un"][n % 10] : ({ 10: "un", 20: "nin", 30: "un" }[n % 100] || "ün");   // 12'nin, 4'ün, 6'nın, 9'un, 10'un
  function pdSoru(a, b, c, d, op, sev) {
    const D = ekok(b, d), ka = D / b, kc = D / d, A = a * ka, C = c * kc, P = op === "+" ? A + C : A - C, ayni = b === d, isr = sev === 4;
    const g = ebob(Math.abs(P), D), kes = (p, q) => pdK(p, q, isr), par = (p, q) => pdP(p, q, isr), topla = op === "+" ? "topla" : "çıkar";
    const tur = ayni ? "ayni" : D === Math.max(b, d) ? "kat" : "ikisi";
    const adimlar = [];
    if (sev === 1) adimlar.push({ ad: "kal", s: `<b>1. adım:</b> Paydalar aynı: ${b}. Sonucun paydası kaç olur?`, sec: ksUc(b, [2 * b, b + 1]), satir: 1,
      ipucu: "Paydalar hiç toplanmaz: payda aynı kalır.", sonra: `Payda ${b} kalır. Şimdi payları ${topla}.` });
    else {
      adimlar.push({ ad: "kapi", s: "<b>1. adım:</b> Kapıya bak: paydalar aynı mı?", satir: ayni ? 1 : 2,
        sec: shuffle([[isr ? "Aynı: payda kalır, paylara geç" : `Aynı: payları ${topla}`, ayni ? 1 : 0], ["Farklı: önce paydaları eşitle", ayni ? 0 : 1]]),
        ipucu: "Yalnız alttaki sayılara bak: paydalar.", sonra: ayni ? `Paydalar aynı (${b}): kapı açık.` : `Paydalar farklı (${b} ve ${d}): kapı kapalı. Önce payda, sonra pay.` });
      const bk = Math.max(b, d), kk = Math.min(b, d);
      if (!ayni) adimlar.push({ ad: "ortak", s: `<b>2. adım:</b> Ortak payda kaç? ${bk}'${pdNin(bk)} katlarını say.`, sec: ksUc(D, [b + d, D === bk ? kk : bk]), satir: 2,
        ipucu: "Büyük paydanın katlarını sırayla say. Küçük payda tam bölünce dur.", sonra: `Ortak payda ${D}.${isr ? "" : " Şimdi genişlet."}` });
      else if (!isr) adimlar.push({ ad: "kal", s: `<b>2. adım:</b> Sonucun paydası kaç olur?`, sec: ksUc(b, [2 * b, b + 1]), satir: 1,
        ipucu: "Paydalar hiç toplanmaz: payda aynı kalır.", sonra: `Payda ${b} kalır. Şimdi payları ${topla}.` });
      if (!ayni && !isr) {
        if (ka === 1 || kc === 1) {
          const [x, y, k_] = ka === 1 ? [c, d, kc] : [a, b, ka];
          adimlar.push({ ad: "genis", s: `<b>3. adım:</b> ${kes(x, y)} kesrini genişlet: ${y} · ${k_} = ${D}. Pay kaç olur?`, ses: `${pdSes(x, y)} kesrini genişlet: ${y} çarpı ${k_} eşittir ${D}. Pay kaç olur?`, sec: ksUc(x * k_, [x + (D - y), x]), satir: 3,
            ipucu: "Payda kaç katına çıktıysa pay da o kadar.", sonra: `Şimdi payları ${topla}; payda ${D} kalır.` });
        } else {
          const y1 = `${a} ve ${c}`, y2 = `${a + D - b} ve ${c + D - d}`, dg = `${A} ve ${C}`;
          adimlar.push({ ad: "genis", s: `<b>3. adım:</b> İki kesri de ${D} paydalı yap. Paylar kaç olur?`, satir: 3,
            sec: shuffle([[dg, 1], ...[`${a * kc} ve ${c * ka}`, y1, y2, `${A + 1} ve ${C + 1}`].filter((x, i, l) => x !== dg && l.indexOf(x) === i).slice(0, 2).map(x => [x, 0])]),
            ipucu: `${b} kaç katına çıkıyor, ${d} kaç katına? Her pay kendi paydası kadar çarpılır.`, sonra: `Şimdi payları ${topla}; payda ${D} kalır.` });
        }
      }
      if (isr) {
        const fark = (A < 0) !== (C < 0);
        adimlar.push({ ad: "isaret", s: `<b>${ayni ? 2 : 3}. adım:</b> ${ayni ? "Paylar" : "Genişletince paylar"}: ${bcSay(A, { parantez: true })} ve ${bcSay(C, { parantez: true })}. İşaretleri aynı mı, farklı mı?`, satir: 4,
          sec: shuffle([["Aynı: topla, işareti koru", fark ? 0 : 1], ["Farklı: işaretsiz bak, büyükten küçüğü çıkar, büyüğün işaretini koy", fark ? 1 : 0]]),
          ipucu: "Önünde − olan pay eksidir; işaretsiz pay artıdır.", sonra: `Kurala göre payları topla. Payda ${D} kalır.` });
      }
    }
    const ham = op === "+" ? a + c : a - c, ters = op === "+" ? A - C : A + C;
    return { k: `pd${sev}:${a}/${b}${op}${c}/${d}`, tur, kesir: "pd", isaretli: isr, adimOlabilir: true, satirSon: isr ? 4 : ayni ? 1 : 3, adimlar,
      cevap: { p: Math.abs(P), d: D, s: P < 0 ? -1 : 1 }, cevapYaz: `${P < 0 ? "-" : ""}${Math.abs(P)}/${D}`, cevapHTML: kes(P, D),
      html: `<div class="bc-islem">${par(a, b)} ${pdOp(op)} ${par(c, d)} = ${ksTamSoru}</div><p class="bc-tani-soru">${isr ? "Sonucu kesirle yaz. Eksiyse eksi tuşuna da bas." : "Sonucu kesirle yaz."}</p>`,
      ses: `${pdSes(a, b)} ${op === "+" ? "artı" : "eksi"} ${pdSes(c, d)} kaç?`,
      dogru: v => v.d > 0 && (v.s || 1) * v.p * D === P * v.d,
      hata: v => {
        const vp = (v.s || 1) * v.p, es = (x, q) => vp * q === x * v.d, fark = (A < 0) !== (C < 0);   // es: Ela'nın kesri x/q'ya eşit mi
        const kuralM = fark ? "İşaretler farklı: işaretsiz bak, büyükten küçüğü çıkar, büyüğün işaretini koy." : `İşaretler aynı: topla, işareti koru.${A < 0 ? " İkisi de eksi, sonuç da eksi." : ""}`;
        if (v.d === b + d && (vp === ham || -vp === ham)) return { h: "payda", satir: ayni ? 1 : 2, m: ayni ? `Paydalar hiç toplanmaz: payda ${b} kalır. Yalnız payları ${topla}.` : `Paydalar hiç toplanmaz. Kapı kapalı: önce paydaları eşitle, sonra yalnız payları ${topla}.` };
        if (isr && es(-P, D)) return { h: "isaret", satir: 4, m: `Sonucun işaretine bak. ${kuralM}` };
        if (!ayni && v.d % b === 0 && v.d % d === 0 && !es(P, D)) {   // ortak payda doğru (ya da bir katı)
          const x = v.d / b, y = v.d / d, f = (u, w) => op === "+" ? u + w : u - w;
          if ([f(a, c), f(a * x, c), f(a, c * y)].includes(vp)) return { h: "genis", satir: 3, m: `Payda ${v.d} doğru. Payı da genişlet: payda kaç katına çıktıysa pay da o kadar.` };
        }
        if (es(ters, D) && ters !== P && vp !== ham) return isr ? { h: "isaret", satir: 4, m: kuralM } : { h: "islem", satir: 1, m: `İşleme bak: ${op === "+" ? "toplama" : "çıkarma"} var.` };
        if (isr && fark && (es(Math.sign(P) * (Math.abs(A) + Math.abs(C)), D) || es(Math.abs(A) + Math.abs(C), D))) return { h: "isaret", satir: 4, m: kuralM };
        if (es(a * c, b * d)) return { h: "carp", satir: ayni ? 1 : 2, m: ayni ? `Bu çarpma oldu. Paydalar aynı: payda ${b} kalır, payları ${topla}.` : `Bu çarpma oldu. ${op === "+" ? "Toplamada" : "Çıkarmada"} önce paydaları eşitle, sonra payları ${topla}.` };
        if (!ayni && vp === ham && (v.d % b || v.d % d)) return { h: "esitle", satir: 2, m: `Paydalar farklı: ${b} ve ${d}. Kapı kapalı: önce ortak paydayı bul, iki kesri de o paydaya getir.` };
        if (!ayni && v.d % b === 0 && v.d % d === 0) return { h: "hesap", satir: isr ? 4 : 3, m: isr ? `Payda ${v.d} doğru. Genişletilmiş paylara bak. ${kuralM}` : `Payda ${v.d} doğru. Genişletilmiş payları kontrol et, sonra ${topla}.` };
        if (!ayni) return { h: "ortak", satir: 2, m: "Ortak paydayı yeniden bul: büyük paydanın katlarını say, küçük payda tam bölünce dur." };
        if (v.d !== b) return { h: "kal", satir: 1, m: `Paydalar aynıysa payda aynı kalır: ${b}.` };
        return { h: "hesap", satir: isr ? 4 : 1, m: isr ? `Payları tam sayı kuralıyla yeniden topla. ${kuralM}` : `Payda ${b} kalır. Payları yeniden ${topla}.` };
      },
      son: () => {
        const opH = `<span class="bc-op">${pdOp(op)}</span>`, gl = [];
        if (ka > 1) gl.push(`${kes(a, b)} = ${kes(A, D)}`);
        if (kc > 1) gl.push(`${kes(c, d)} = ${kes(C, D)}`);
        let h = gl.length ? `<div class="bc-satir">${gl.join(' <span class="bc-op">;</span> ')}</div>` : "";
        h += `<div class="bc-satir">${par(A, D)} ${opH} ${par(C, D)} <span class="bc-op">=</span> ${kes(P, D)}</div>`;
        const payH = isr ? `${bcSay(A, { parantez: true })} + ${bcSay(C, { parantez: true })} = ${bcSay(P)}` : `${A} ${pdOp(op)} ${C} = ${P}`;
        let n = ayni ? `Payda ${D} kaldı, paylar: ${payH}.` : `Önce payda: ortak payda ${D}. Sonra pay: ${payH}.`;
        if (g > 1) n += ` En sade hâli: ${kes(P / g, D / g)}.`;
        const sek = !isr && P > 0 && P <= D && D <= 12 ? ksSekil({ n: D, k: P, w: 240 }) : "";
        return { html: `${h}<p class="ek">${n}</p>${sek}`, ses: "" };
      } };
  }
  function pdTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set();
    const ekle = q => { if (!q || yasak.has(q.k) || al.has(q.k)) return false; al.add(q.k); l.push(q); return true; };
    const n_ = (f, m) => { let d = 0; const h = l.length + m; while (l.length < h && d++ < 200) ekle(f()); };
    const yal = n => { for (;;) { const x = bcRast(1, n - 1); if (ebob(x, n) === 1) return x; } };   // sade, basit kesrin payı
    const sir = (a, b, c, d) => Math.random() < .5 ? [a, b, c, d] : [c, d, a, b];
    // op "-": birinci kesir büyük, sonuç artı (4. seviyede yalnız toplama: işaretli çıkarmayı çevirmek konunun işi)
    const kur = (a, b, c, d, op) => { if (op === "-" && a * d <= c * b) [a, b, c, d] = [c, d, a, b]; if (op === "-" && a * d === c * b) return null; return pdSoru(a, b, c, d, op, no); };
    const eksile = (a, c) => { const r = pick([[-1, -1], [-1, 1], [1, -1]]); return [a * r[0], c * r[1]]; };
    const ayni = op => () => { const b = bcRast(3, 12); let a = bcRast(1, b - 1), c = bcRast(1, b - 1);
      if (no === 4) { [a, c] = eksile(a, c); return a + c === 0 ? null : pdSoru(a, b, c, b, "+", no); }
      return op === "-" && a === c ? null : kur(a, b, c, b, op); };
    const kat = op => () => { const b = pick([2, 3, 4, 5, 6]), D = b * pick([2, 3, 4]); if (D > (no === 2 ? 12 : 24)) return null;   // 2. seviyede küçük paydalar
      let [a, c] = [yal(b), yal(D)];
      if (no === 4) { [a, c] = eksile(a, c); return a * D / b + c === 0 ? null : pdSoru(...sir(a, b, c, D), "+", no); }
      return kur(...sir(a, b, c, D), op); };
    const ikisi = (op, ortak) => () => { const [b, d] = shuffle(pick(ortak ? [[4, 6], [6, 8], [6, 9], [4, 10]] : [[2, 3], [2, 5], [3, 4], [3, 5], [2, 7], [4, 5], [2, 9], [3, 7]]));
      let [a, c] = [yal(b), yal(d)];
      if (no === 4) { [a, c] = eksile(a, c); return pdSoru(a, b, c, d, "+", no); }
      return kur(a, b, c, d, op); };
    if (no === 1) { n_(ayni("+"), 5); n_(ayni("-"), 3); }
    else if (no === 2) { n_(kat("+"), 3); n_(kat("-"), 2); n_(ayni("+"), 2); n_(ayni("-"), 1); }
    else if (no === 3) { n_(ikisi("+"), 2); n_(ikisi("-"), 1); n_(ikisi("+", true), 1); n_(kat("+"), 1); n_(ayni("+"), 2); n_(ayni("-"), 1); }
    else { n_(ayni("+"), 3); n_(kat("+"), 3); n_(ikisi("+"), 2); }
    while (l.length < BC_TUR) l.push(ayni("+")() || pdSoru(1, 5, 2, 5, "+", no));
    const L = shuffle(l.slice(0, BC_TUR)), asil = { 1: "ayni", 2: "kat", 3: "ikisi", 4: "ayni" }[no];   // 4. seviye: önce yalnız işaret kuralı
    const i0 = L.findIndex(q => q.tur === asil); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const pdEs = (...p) => `<div class="bc-satir">${p.join(' <span class="bc-op">=</span> ')}</div>`;
  const BC_ANLAT_PAYDA = {
    1: () => [
      { s: "Merhaba, ben Pisi! Kesirleri toplamadan önce bir kapıdan geçeriz: <mark>payda kapısı</mark>. Kapıda paydalara bakarız.", satir: 1, g: bcBuyukYaz(`${ksPd(2, 7, "d")} + ${ksPd(3, 7, "d")}`) },
      { s: "İki paydada da yedi var: <mark>paydalar aynı, kapı açık</mark>. Parçaların boyu aynı.", satir: 1, g: ksSekil({ n: 7, k: 2, w: 240 }) + ksSekil({ n: 7, k: 3, w: 240 }) },
      { s: "Parçaları sayarız: <mark>iki artı üç, beş</mark>. Payda aynı kalır: yedide beş.", satir: 1, g: ksSekil({ n: 7, k: 5, w: 240 }) + pdEs(`${ksF(2, 7)} + ${ksF(3, 7)}`, ksF(5, 7)) },
      { s: "Dikkat: <mark>paydalar hiç toplanmaz</mark>. On dörtte beş olmaz; parçalar küçülmedi ki!", satir: 1, g: bcBuyukYaz(`<s>${ksF(5, 14)}</s>`) },
      { s: "Çıkarmada da aynı: <mark>payları çıkar, payda aynı kalır</mark>. Dokuzda beş eksi dokuzda iki, dokuzda üç.", satir: 1, g: pdEs(`${ksF(5, 9)} − ${ksF(2, 9)}`, ksF(3, 9)) }],
    2: () => [
      { s: "Şimdi paydalar farklı: ikide bir ile dörtte bir. <mark>Kapı kapalı</mark>: parçaların boyu farklı.", satir: 2, g: ksSekil({ n: 2, k: 1, w: 240 }) + ksSekil({ n: 4, k: 1, w: 240 }) },
      { s: "Böyle toplayamayız. Kural: <mark>önce payda, sonra pay</mark>.", satir: 2, g: bcBuyukYaz(`${ksPd(1, 2, "d")} + ${ksPd(1, 4, "d")}`) },
      { s: "Ortak payda: <mark>büyük paydanın katlarını say</mark>. Dört. İki, dördü tam böler mi? Evet. Ortak payda dört.", satir: 2, g: bcBuyukYaz("4, 8, 12 … → 4") },
      { s: "İkide biri genişlet: <mark>üstü ve altı ikiyle çarp</mark>. Dörtte iki. Boyalı kısım aynı kaldı.", satir: 3, g: pdEs(ksF(1, 2), ksPd("1 · 2", "2 · 2"), ksF(2, 4)) + ksSekil({ n: 4, k: 2, w: 240 }) },
      { s: "Kapı açıldı: dörtte iki artı dörtte bir, <mark>dörtte üç</mark>.", satir: 3, g: pdEs(`${ksF(2, 4)} + ${ksF(1, 4)}`, ksF(3, 4)) + ksSekil({ n: 4, k: 3, w: 240 }) }],
    3: () => [
      { s: "İkide bir ile üçte bir. Büyük payda üç. <mark>Katlarını say</mark>: üç, altı. İki, altıyı tam böler: ortak payda altı.", satir: 2, g: bcBuyukYaz("3, 6 → 6") },
      { s: "Bu sefer <mark>ikisini de genişlet</mark>. İkide bir: üstü ve altı üçle çarp, altıda üç.", satir: 3, g: pdEs(ksF(1, 2), ksPd("1 · 3", "2 · 3"), ksF(3, 6)) },
      { s: "Üçte bir: üstü ve altı ikiyle çarp, <mark>altıda iki</mark>.", satir: 3, g: pdEs(ksF(1, 3), ksPd("1 · 2", "3 · 2"), ksF(2, 6)) },
      { s: "Şimdi kapı açık: altıda üç artı altıda iki, <mark>altıda beş</mark>.", satir: 3, g: pdEs(`${ksF(3, 6)} + ${ksF(2, 6)}`, ksF(5, 6)) + ksSekil({ n: 6, k: 5, w: 240 }) },
      { s: "Unutma: ikide bir artı üçte bir, beşte iki olmaz. <mark>Paydalar hiç toplanmaz</mark>.", satir: 1, g: bcBuyukYaz(`${ksF(1, 2)} + ${ksF(1, 3)} ≠ <s>${ksF(2, 5)}</s>`) }],
    4: () => [
      { s: "Şimdi eksi kesirler. <mark>Eksi işareti paya aittir</mark>. Eksi altıda bir demek, payı eksi bir olan kesir.", satir: 4, g: bcBuyukYaz(`${pdK(-1, 6, true)} = ${ksPd("−1", 6, "p")}`) },
      { s: "Kapı kuralı değişmez. Eksi altıda bir ile eksi üçte bir: paydalar farklı, <mark>ortak payda altı</mark>.", satir: 2, g: bcBuyukYaz(`${pdP(-1, 6, true)} + ${pdP(-1, 3, true)}`) },
      { s: "Eksi üçte bir, eksi altıda iki olur. Şimdi paylar: <mark>eksi bir ve eksi iki</mark>.", satir: 3, g: pdEs(pdK(-1, 3, true), pdK(-2, 6, true)) },
      { s: "Payları tam sayı kuralıyla topla: işaretler aynı, <mark>topla, işareti koru</mark>. Eksi üç. Sonuç eksi altıda üç.", satir: 4, g: pdEs(`${pdP(-1, 6, true)} + ${pdP(-2, 6, true)}`, pdK(-3, 6, true)) },
      { s: "İşaretler farklıysa: eksi dörtte üç artı sekizde beş. Ortak payda sekiz: eksi sekizde altı. Paylar eksi altı ve artı beş: <mark>işaretsiz bak, altıdan beşi çıkar, büyüğün işaretini koy</mark>. Eksi sekizde bir.", satir: 4, g: pdEs(`${pdP(-3, 4, true)} + ${pdK(5, 8, true)}`, `${pdP(-6, 8, true)} + ${pdK(5, 8, true)}`, pdK(-1, 8, true)) },
      { s: "Cevap eksiyse <mark>eksi tuşuna</mark> bas: işaret kesrin önüne gelir. Artıysa bir şey yapma.", satir: 4, g: bcBuyukYaz(pdK(-3, 6, true)) }]
  };
  // ---- Hangi kural?: soru üreticileri ve anlatım (genel soru akışı). Cevap kesir kutularına (sonuç tam sayıysa tuş takımına); 3. seviyede işaretli kutu.
  // Kesir a/b: a işaretli pay, b > 0; b = 1 → tam sayı. KR_M: kartın satır numaraları (iki parçada farklı). Sesli metin kelimeyle (krSes / krSay).
  const KR_M = { kural: { islem: 1, payda: 2, carp: 3, bol: 3, isaret: 4 }, kuralb: { islem: 1, payda: 2, carp: 3, bol: 4, isaret: 5 } };
  const krSay = t => mathSay(balonOku(t));   // [[a/b]] içeren düz metni sesli okunur hâle getirir ("4'te 1")
  const krTs = (p, isr) => `<span class="bc-s${isr ? (p < 0 ? " bc-neg" : " bc-pos") : ""}">${sayiYaz(p)}</span>`;
  const krN = (p, q, isr) => q === 1 ? (p < 0 ? `(${krTs(p, isr)})` : krTs(p, isr)) : pdP(p, q, isr);   // işlemde: eksi parantezli
  const krK = (p, q, isr) => q === 1 ? krTs(p, isr) : pdK(p, q, isr);                                    // sonuçta
  const krSes = (p, q) => q === 1 ? `${p < 0 ? "eksi " : ""}${Math.abs(p)}` : pdSes(p, q);
  const krNo = l => l.map((a, i) => ({ ...a, s: a.s.replace(/<b>\d+\. adım:<\/b>/, `<b>${i + 1}. adım:</b>`) }));
  const krKuralAdim = (op, M, uc) => {
    const ad = op === "*" ? "carp" : op === "/" ? "bol" : "payda";
    const sec = [["Payda kapısı: önce paydalara bak", ad === "payda" ? 1 : 0], ["Pay paya, payda paydaya çarp", ad === "carp" ? 1 : 0]];
    sec.push(uc ? ["Koru, çevir, ters çevir", ad === "bol" ? 1 : 0] : ["Paydaları eşitle, sonra payları çarp", 0]);   // çarpmada üçüncü şık: Ela'nın gerçek hatası
    return { ad: "kural", s: "<b>1. adım:</b> İşleme bak. Hangi kural?", satir: M[ad], sec: shuffle(sec),
      ipucu: "İki sayının arasındaki işlem işaretine bak, sonra kartta o işlemin satırını bul.",
      sonra: ad === "carp" ? "Çarpma: pay paya, payda paydaya. Paydaları eşitlemek yok." : ad === "bol" ? "Bölme: koru, çevir, ters çevir; sonra çarp." : "Toplama ya da çıkarma: payda kapısı." };
  };
  // Çarpma ya da bölme sorusu. o: {id, isr, capraz, sev}
  function krSoru(a, b, c, d, op, o) {
    const M = KR_M[o.id], isr = !!o.isr, uc = o.id === "kuralb", carp = op === "*";
    const P = carp ? a * c : a * d * Math.sign(c), Q = carp ? b * d : b * Math.abs(c);
    const g = ebob(Math.abs(P), Q), Pr = P / g, Qr = Q / g, tam = Qr === 1;
    const A = krN(a, b, isr), C = krN(c, d, isr), opH = carp ? "·" : "÷", ayni = (a < 0) === (c < 0);
    const tc = Math.sign(c) * d, tcq = Math.abs(c), T = pdP(tc, tcq, isr);   // ikinci sayının tersi (tam sayı da kesir gibi: [[1/5]])
    const adimlar = [krKuralAdim(op, M, uc)];
    const isaretAdim = { ad: "isaret", s: `<b>2. adım:</b> İşaretler: birinci sayı ${a < 0 ? "eksi" : "artı"}, ikinci sayı ${c < 0 ? "eksi" : "artı"}. Sonuç artı mı, eksi mi?`, satir: M.isaret,
      sec: shuffle([["Aynı işaret → sonuç artı", ayni ? 1 : 0], ["Farklı işaret → sonuç eksi", ayni ? 0 : 1]]), ipucu: "Önünde − olan sayı eksidir; işaretsiz sayı artıdır.",
      sonra: `${ayni ? "Aynı işaret: sonuç artı" : "Farklı işaret: sonuç eksi"}. Şimdi işaretsiz ${carp ? "çarp" : "çarp (ters çevirdiğin sayıyla)"}.` };
    if (isr && carp) adimlar.push(isaretAdim);   // "Önce işaret, sonra kesir" (u1k9); bölmede önce ters çevir, sonra işaret (u1k11)
    let cap = null;
    if (carp && o.capraz) {
      const capr = [[Math.abs(a), d], [Math.abs(c), b]].filter(([x, y]) => x > 1 && y > 1 && ebob(x, y) > 1);
      if (!capr.length) return null;
      const [x, y] = capr[0], gg = ebob(x, y), es2 = (u, w) => capr.some(([x2, y2]) => (x2 === u && y2 === w) || (x2 === w && y2 === u));
      const yan = [[Math.abs(a), b], [Math.abs(c), d], [Math.abs(a), Math.abs(c)], [b, d]].filter(([u, w]) => u > 1 && w > 1 && ebob(u, w) === 1 && !es2(u, w)).map(([u, w]) => `${u} ile ${w}`);
      const yanU = [...new Set(yan)].slice(0, 2);
      if (yanU.length < 2) return null;
      cap = capr;
      adimlar.push({ ad: "capraz", s: "<b>2. adım:</b> Önce çapraz sadeleştir. Hangi iki sayı birlikte sadeleşir?", satir: M.carp,
        sec: shuffle([[`${x} ile ${y}`, 1], ...yanU.map(t => [t, 0])]), ipucu: "Çapraz: bir kesrin payı ile öbür kesrin paydası. İkisi de aynı sayıya tam bölünmeli.",
        sonra: `${x} ve ${y} ikisi de ${gg} ile tam bölünür: ${x / gg} ve ${y / gg}. Şimdi pay paya, payda paydaya çarp.` });
    } else if (carp && b > 1 && d > 1) {
      adimlar.push({ ad: "paydacarp", s: "<b>2. adım:</b> Sonucun paydası kaç olur?", satir: M.carp, sec: ksUc(b * d, [b + d, Math.max(b, d)]),
        ipucu: "Çarpmada paydalar da çarpılır: payda paydaya.", sonra: `Payda: ${b} · ${d} = ${b * d}. Şimdi payları çarp.` });
    } else if (!carp) {
      const ta = pdP(Math.sign(a) * b, Math.abs(a), isr), dg = `${A} · ${T}`;
      adimlar.push({ ad: "cevir", s: "<b>2. adım:</b> Bölmeyi çarpma yap: birinciyi koru, ÷ yerine · yaz, ikinciyi ters çevir. Hangisi doğru?", satir: M.bol, sec: shuffle([[dg, 1], [`${ta} · ${T}`, 0], [`${A} · ${C}`, 0]]),
        ipucu: "Birinci sayı aynen kalır; yalnız ikinci sayı ters çevrilir.", sonra: `Koru, çevir, ters çevir: ${dg}. Şimdi çarp.` });
    }
    if (isr && !carp) adimlar.push(isaretAdim);
    const V = v => typeof v === "number" ? { p: Math.abs(v), d: 1, s: v < 0 ? -1 : 1 } : v;
    const kesirli = tam ? {} : { kesir: "pd", isaretli: isr };
    return { k: `kr${o.sev}:${a}/${b}${op}${c}/${d}`, tur: carp ? (cap ? "capraz" : "carp") : "bol", ...kesirli, adimOlabilir: true, satirSon: carp ? M.carp : M.bol, adimlar: krNo(adimlar),
      cevap: tam ? Pr : { p: Math.abs(Pr), d: Qr, s: Pr < 0 ? -1 : 1 }, cevapYaz: tam ? String(Pr) : `${Pr < 0 ? "-" : ""}${Math.abs(Pr)}/${Qr}`, cevapHTML: krK(Pr, Qr, isr),
      html: `<div class="bc-islem">${A} ${opH} ${C} = ${ksTamSoru}</div><p class="bc-tani-soru">${tam ? "Sonucu tuşlarla yaz." : isr ? "Sonucu kesirle yaz. Eksiyse eksi tuşuna da bas." : "Sonucu kesirle yaz."}</p>`,
      ses: `${krSes(a, b)} ${carp ? "çarpı" : "bölü"} ${krSes(c, d)} kaç?`,
      dogru: v => { const w = V(v); return w.d > 0 && (w.s || 1) * w.p * Q === P * w.d; },
      hata: v0 => {
        const w = V(v0), vp = (w.s || 1) * w.p, es = (x, q) => vp * q === x * w.d;
        if (isr && es(-P, Q)) return { h: "isaret", satir: M.isaret, m: `Sayı doğru, işaret yanlış. ${ayni ? "İşaretler aynı: sonuç artı." : "İşaretler farklı: sonuç eksi."}` };
        if (carp) {
          const D = ekok(b, d);
          if (b > 1 && d > 1 && w.d === b + d && Math.abs(vp) === Math.abs(a * c)) return { h: "paydacarp", satir: M.carp, m: "Paydalar toplanmaz. Çarpmada payda paydaya: paydaları da çarp." };
          if (es(a * (D / b) + c * (D / d), D) || es(a * (D / b) - c * (D / d), D)) return { h: "islem", satir: M.islem, m: "Bu toplama oldu. İşleme bak: çarpma var. Pay paya, payda paydaya çarp." };
          if (b > 1 && b === d && w.d === b && Math.abs(vp) === Math.abs(a * c)) return { h: "paydacarp", satir: M.carp, m: `Paydalar aynı olsa da çarpmada paydalar da çarpılır: ${b} · ${d}.` };
          if (b > 1 && d > 1 && b !== d && w.d === D && D !== b * d) return { h: "esitleme", satir: M.carp, m: "Çarpmada paydaları eşitlemek yok: pay paya, payda paydaya." };
          if (es(a * d * Math.sign(c), b * Math.abs(c))) return { h: "bol", satir: M.carp, m: "İkinci kesri ters çevirdin; bu bölme olur. Çarpmada ters çevirme yok: pay paya, payda paydaya." };
          return { h: "hesap", satir: M.carp, m: cap ? "Sadeleştirdiğin sayıları kontrol et, sonra pay paya, payda paydaya çarp." : "Payları çarp, paydaları çarp; sonra yeniden hesapla." };
        }
        if (es(a * c, b * d)) return { h: "cevir", satir: M.bol, m: "İkinci sayıyı ters çevirmedin. Bölmede koru, çevir, ters çevir." };
        if (vp * P === Q * w.d) return { h: "birinci", satir: M.bol, m: "Birinci sayıyı koru: yalnız ikinci sayı ters çevrilir." };
        if (es(b * d * Math.sign(a * c), Math.abs(a * c))) return { h: "ikisi", satir: M.bol, m: "Yalnız ikinci sayıyı ters çevir; birinci aynen kalır." };
        return { h: "hesap", satir: M.bol, m: "Önce çarpmaya çevir: koru, çevir, ters çevir. Sonra pay paya, payda paydaya çarp." };
      },
      son: (res, v) => {
        let h;
        if (carp && cap) {
          const g1 = ebob(Math.abs(a), d), g2 = ebob(Math.abs(c), b);
          h = `<div class="bc-satir">${A} · ${C} <span class="bc-op">=</span> ${krN(a / g1, b / g2, isr)} · ${krN(c / g2, d / g1, isr)} <span class="bc-op">=</span> ${krK(Pr, Qr, isr)}</div>`;
        } else if (carp) h = `<div class="bc-satir">${A} · ${C} <span class="bc-op">=</span> ${b * d > 1 ? `${ksPd(`${Math.abs(a)} · ${Math.abs(c)}`, `${b} · ${d}`)} <span class="bc-op">=</span> ${krK(P, Q, isr)}` : krK(P, Q, isr)}</div>`;
        else h = `<div class="bc-satir">${A} ÷ ${C} <span class="bc-op">=</span> ${A} · ${T} <span class="bc-op">=</span> ${krK(P, Q, isr)}</div>`;
        let n = carp ? (cap ? "Önce çapraz sadeleştirdik, sonra pay paya, payda paydaya çarptık." : "Pay paya, payda paydaya.") : "Koru, çevir, ters çevir; sonra pay paya, payda paydaya.";
        if (isr) n += ayni ? " İşaretler aynı: artı." : " İşaretler farklı: eksi.";
        if (g > 1 && !(carp && cap)) n += ` En sade hâli: ${krK(Pr, Qr, isr)}.`;
        const w = v && typeof v === "object" ? v : null;
        if (w && res > 0 && (w.p !== Math.abs(Pr) || w.d !== Qr)) n += " Senin cevabın da doğru: denk kesir.";
        return { html: `${h}<p class="ek">${n}</p>`, ses: "" };
      } };
  }
  // Ters çevir (bölme 1. seviye): p/q'nun tersi (işaret aynı kalır); tam sayı q = 1
  function krTers(p, q, M) {
    const s = Math.sign(p), TP = s * q, TQ = Math.abs(p);
    return { k: `kt:${p}/${q}`, tur: "ters", kesir: "pd", isaretli: true, adimOlabilir: false, satirSon: M.bol, adimlar: [],
      cevap: { p: q, d: TQ, s }, cevapYaz: `${s < 0 ? "-" : ""}${q}/${TQ}`, cevapHTML: pdK(TP, TQ, true),
      html: `<div class="bc-islem">${q === 1 ? `${krTs(p, true)} = ${pdK(p, 1, true)}` : pdK(p, q, true)} <span class="bc-op">→</span> ${ksTamSoru}</div><p class="bc-tani-soru">${q === 1 ? "Bu tam sayının" : "Bu kesrin"} çarpma işlemine göre tersi kaç? Kutulara yaz. Eksiyse eksi tuşuna da bas.</p>`,
      ses: `${krSes(p, q)} ${q === 1 ? "sayısının" : "kesrinin"} çarpma işlemine göre tersi kaç?`,
      dogru: v => v.d > 0 && (v.s || 1) * v.p * TQ === TP * v.d,
      hata: v => { const vp = (v.s || 1) * v.p, es = (x, y) => vp * y === x * v.d;
        if (es(p, q)) return { h: "ters", satir: M.bol, m: "Bu sayının kendisi. Ters çevir: pay ile payda yer değiştirir." };
        if (es(-TP, TQ)) return { h: "tersisaret", satir: M.bol, m: "Ters çevirmek işareti değiştirmek değil: sayı eksiyse tersi de eksi, artıysa tersi de artı." };
        return { h: "ters", satir: M.bol, m: q === 1 ? "Tam sayıyı önce kesir gibi yaz: paydası 1. Sonra pay ile payda yer değiştirir." : "Pay ile payda yer değiştirir: üstteki sayı alta, alttaki üste." }; },
      son: () => ({ html: `<div class="bc-satir">${krK(p, q, true)} · ${pdK(TP, TQ, true)} <span class="bc-op">=</span> 1</div><p class="ek">Pay ile payda yer değiştirdi, işaret aynı kaldı. Bir sayı ile tersinin çarpımı 1'dir.</p>`, ses: "" }) };
  }
  // Kaç tane sığar (bölme 1. seviye; kitap s. 102 sirke modeli): n ÷ 1/k = n · k
  function krSigar(n, k, M) {
    const r = n * k, kS = `${k}'${BULUNMA(k)} 1`;
    return { k: `ks:${n}:${k}`, tur: "sigar", adimOlabilir: true, satirSon: M.bol,
      adimlar: [{ ad: "sigar", s: `<b>1. adım:</b> Bir bütünün içinde kaç tane ${ksF(1, k)} var?`, ses: `Bir bütünün içinde kaç tane ${kS} var?`, satir: M.bol, sec: ksUc(k, [1, n]),
        ipucu: "Bir bütünü kaç eş parçaya böldük? Şekli düşün: bunlardan kaç tanesi bir bütün eder?", sonra: `Bir bütünde ${k} tane var. ${n} bütünde kaç tane olur?` }],
      cevap: r, cevapYaz: String(r), cevapHTML: krTs(r),
      html: `<div class="bc-islem">${n} ÷ ${ksF(1, k)} = ${ksTamSoru}</div><p class="bc-tani-soru">${n} bütünün içinde kaç tane ${ksF(1, k)} sığar? Tuşlarla yaz.</p>`,
      ses: `${n} bölü ${kS} kaç? ${n} bütünün içinde kaç tane ${kS} sığar?`,
      hata: v => v === n || v === k ? { h: "sigar", satir: M.bol, m: `Her bütünde ${k} tane var, ${n} bütün var. Hepsi kaç tane?` }
        : v === n + k ? { h: "sigar", satir: M.bol, m: `Toplama değil: ${n} bütünün her birinde ${k} tane. Çarp.` }
        : { h: "sigar", satir: M.bol, m: `Her bütünde ${k} tane: ${n} bütünde kaç tane? Yeniden say.` },
      son: () => ({ html: `<div class="bc-satir">${n} ÷ ${ksF(1, k)} <span class="bc-op">=</span> ${n} · ${k} <span class="bc-op">=</span> ${r}</div><p class="ek">Her bütünde ${k} tane var: ${n} · ${k} = ${r}. ${ksF(1, k)} kesrinin tersi ${k}: koru, çevir, ters çevir de aynı sonucu verir.</p>`, ses: "" }) };
  }
  // Toplama/çıkarma sorusu (Payda kapısının sorusu; 1. adım "Hangi kural?" eklenir, satırlar bu kartın satırlarına çevrilir)
  const krPd = (a, b, c, d, op, pdSev, id) => {
    const M = KR_M[id], q = pdSoru(a, b, c, d, op, pdSev);   // toplamadaki işaret kuralı da 2. satırda (çarpmanın "aynı işaret → artı"sıyla karışmasın)
    return { ...q, k: `kr${q.k}`, tur: "topla", satirSon: M.payda, adimlar: krNo([krKuralAdim(op, M, id === "kuralb"), ...q.adimlar.map(x => ({ ...x, satir: M.payda, ad: x.ad === "isaret" ? "topisaret" : x.ad }))]),
      hata: v => { const h = q.hata(v); return h.h === "isaret" ? { ...h, h: "topisaret", satir: M.payda } : h.h === "islem" ? { ...h, satir: M.islem } : { ...h, satir: M.payda }; } };
  };
  function krTurUret(no, k, id) {
    const M = KR_M[id], yasak = new Set(k.son), l = [], al = new Set();
    const ekle = q => { if (!q || yasak.has(q.k) || al.has(q.k)) return false; al.add(q.k); l.push(q); return true; };
    const n_ = (f, m) => { let d = 0; const h = l.length + m; while (l.length < h && d++ < 300) ekle(f()); };
    const yal = n => { for (;;) { const x = bcRast(1, n - 1); if (ebob(x, n) === 1) return x; } };   // sade, basit kesrin payı
    const eks = (a, c) => { const r = pick([[-1, -1], [-1, 1], [1, -1]]); return [a * r[0], c * r[1]]; };
    const isr = no === 3, o = { id, isr, sev: no };
    const carp = (capraz, eksi) => () => {   // düz: çapraz sadeleşme yok; capraz: tek bir çapraz çift sadeleşir (adımın tek doğrusu olsun)
      const b = bcRast(2, capraz ? 12 : 7), d = bcRast(2, capraz ? 12 : 7); let a = yal(b), c = yal(d);
      const c1 = ebob(a, d) > 1, c2 = ebob(c, b) > 1;
      if (capraz ? c1 === c2 : c1 || c2) return null;
      if (eksi) [a, c] = eks(a, c);
      return krSoru(a, b, c, d, "*", { ...o, capraz });
    };
    const tamKesir = eksi => () => { const n = bcRast(2, 9), d = bcRast(3, 12), c = yal(d) * (eksi ? -1 : 1); if (d % n === 0 || n % d === 0) return null;   // u1k9: 4 · (−3/25)
      return Math.random() < .5 ? krSoru(n, 1, c, d, "*", { ...o, capraz: ebob(n, d) > 1 }) : krSoru(c, d, n, 1, "*", { ...o, capraz: ebob(n, d) > 1 }); };
    const bol = (tur, eksi) => () => {
      let a, b, c, d;
      if (tur === "kk") { b = bcRast(2, 9); d = bcRast(2, 9); a = yal(b); c = yal(d); }
      else if (tur === "tk") { d = bcRast(2, 5); c = yal(d); a = c * bcRast(1, Math.floor(9 / c)); b = 1; if (a < 2) return null; }   // 6 ÷ 2/3 = 9: sonuç tam sayı
      else { b = bcRast(2, 8); a = yal(b); c = bcRast(2, 5); d = 1; }   // 3/4 ÷ 3
      if (eksi) [a, c] = eks(a, c);
      const P = a * d * Math.sign(c), Q = b * Math.abs(c), g = ebob(Math.abs(P), Q);
      if (Math.abs(P) === Q || (tur !== "tk" && Q / g === 1)) return null;   // ±1 ve beklenmedik tam sayı yok
      return krSoru(a, b, c, d, "/", o);
    };
    const ayni = (op, sev) => () => { const b = bcRast(3, 9); let a = bcRast(1, b - 1), c = bcRast(1, b - 1);
      if (sev === 4) { [a, c] = eks(a, c); return a + c === 0 ? null : krPd(a, b, c, b, "+", 4, id); }
      if (op === "-") { if (a === c) return null; if (a < c) [a, c] = [c, a]; }
      return krPd(a, b, c, b, op, 1, id); };
    const kat = () => { const b = pick([2, 3, 4]), D = b * pick([2, 3]), a = yal(b), c = yal(D); return Math.random() < .5 ? krPd(a, b, c, D, "+", 2, id) : krPd(c, D, a, b, "+", 2, id); };
    const ters = tur => () => {
      if (tur === "tam") return krTers(bcRast(2, 9), 1, M);
      if (tur === "bil") { const q = bcRast(2, 5); let p; do p = bcRast(q + 1, 3 * q); while (ebob(p, q) > 1 || p % q === 0); return krTers(p, q, M); }
      const q = bcRast(3, 9); let p; do p = yal(q); while (p === 1 && q > 3); return p === 1 ? null : krTers(tur === "eksi" ? -p : p, q, M);
    };
    if (id === "kural") {
      if (no === 1) { n_(carp(false, false), 5); n_(ayni("+", 1), 2); n_(ayni("-", 1), 1); }
      else if (no === 2) { n_(carp(true, false), 4); n_(carp(false, false), 1); n_(ayni("+", 1), 1); n_(kat, 1); n_(ayni("-", 1), 1); }
      else { n_(carp(false, true), 3); n_(carp(true, true), 1); n_(tamKesir(true), 1); n_(ayni("+", 4), 3); }
    } else {
      if (no === 1) { n_(ters("kes"), 2); n_(ters("bil"), 1); n_(ters("tam"), 1); n_(ters("eksi"), 1); n_(() => krSigar(bcRast(2, 9), bcRast(2, 5), M), 3); }
      else if (no === 2) { n_(bol("kk", false), 3); n_(bol("tk", false), 1); n_(bol("kt", false), 1); n_(carp(false, false), 2); n_(ayni("+", 1), 1); }
      else { n_(bol("kk", true), 2); n_(bol("kk", false), 1); n_(bol("tk", true), 1); n_(carp(false, true), 2); n_(ayni("+", 4), 2); }
    }
    while (l.length < BC_TUR) l.push(carp(false, isr)() || krSoru(1, 2, 1, 3, "*", { ...o, capraz: false }));
    const L = shuffle(l.slice(0, BC_TUR)), asil = id === "kural" ? { 1: "carp", 2: "capraz", 3: "carp" }[no] : { 1: "ters", 2: "bol", 3: "bol" }[no];
    const i0 = L.findIndex(q => q.tur === asil); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const BC_ANLAT_KURAL = {
    1: () => [
      { s: "Merhaba, ben Pisi! Kesirlerde <mark>her işlemin kendi kuralı</mark> var. Önce işleme bakarız.", satir: 1, g: bcBuyukYaz(`${ksF(1, 5)} + ${ksF(2, 5)} &nbsp;&nbsp; ${ksF(1, 5)} · ${ksF(2, 5)}`) },
      { s: "Toplamada payda kapısı: paydalar aynı, <mark>payda sabit, paylar toplanır</mark>. Beşte bir artı beşte iki, beşte üç.", satir: 2, g: pdEs(`${ksF(1, 5)} + ${ksF(2, 5)}`, ksF(3, 5)) },
      { s: "Çarpmada başka kural: <mark>pay paya, payda paydaya</mark>. Bir çarpı iki, iki. Beş çarpı beş, yirmi beş. Yirmi beşte iki.", satir: 3, g: pdEs(`${ksF(1, 5)} · ${ksF(2, 5)}`, ksPd("1 · 2", "5 · 5"), ksF(2, 25)) },
      { s: "Çarpmada <mark>paydaları eşitlemek yok</mark>. Paydalar farklı olsa da doğrudan çarparız: üçte iki çarpı beşte dört, on beşte sekiz.", satir: 3, g: pdEs(`${ksF(2, 3)} · ${ksF(4, 5)}`, ksPd("2 · 4", "3 · 5"), ksF(8, 15)) },
      { s: "Sıra hep aynı: <mark>önce işleme bak, sonra kuralı seç</mark>.", satir: 1, g: bcBuyukYaz("+ − → payda kapısı &nbsp;&nbsp; · → pay paya") }],
    2: () => [
      { s: "Çarparken sayılar büyüyebilir. Bunu önlemek için <mark>önce çapraz sadeleştiririz</mark>.", satir: 3, g: bcBuyukYaz(`${ksF(3, 4)} · ${ksF(2, 9)}`) },
      { s: "Çapraz demek: <mark>bir kesrin payı ile öbür kesrin paydası</mark>. Üç ile dokuz: ikisi de üçe bölünür, bir ve üç olur.", satir: 3, g: bcBuyukYaz(`${ksPd(3, 4, "p")} · ${ksPd(2, 9, "d")}`) },
      { s: "Öbür çapraz: iki ile dört. İkisi de ikiye bölünür, <mark>bir ve iki</mark> olur.", satir: 3, g: bcBuyukYaz(`${ksPd(3, 4, "d")} · ${ksPd(2, 9, "p")}`) },
      { s: "Şimdi küçük sayıları çarp: ikide bir çarpı üçte bir, <mark>altıda bir</mark>. Sonuç zaten en sade.", satir: 3, g: pdEs(`${ksF(3, 4)} · ${ksF(2, 9)}`, `${ksF(1, 2)} · ${ksF(1, 3)}`, ksF(1, 6)) },
      { s: "Dikkat: çapraz sadeleştirme <mark>yalnız çarpmada</mark>. Toplamada payda kapısı var.", satir: 2, g: bcBuyukYaz("· → çapraz sadeleştir &nbsp;&nbsp; + → payda kapısı") }],
    3: () => [
      { s: "Şimdi eksi kesirler. Çarpmada <mark>önce işaret, sonra kesir</mark>.", satir: 4, g: bcBuyukYaz(`${pdP(-2, 3, true)} · ${pdP(-3, 4, true)}`) },
      { s: "İki kesir de eksi: <mark>aynı işaret, sonuç artı</mark>.", satir: 4, g: bcBuyukYaz(`${pdP(-2, 3, true)} · ${pdP(-3, 4, true)} → +`) },
      { s: "Sonra işaretsiz çarp: üçte iki çarpı dörtte üç. Çapraz sadeleştir: sonuç <mark>ikide bir</mark>.", satir: 3, g: pdEs(`${ksF(2, 3)} · ${ksF(3, 4)}`, `${ksF(1, 1)} · ${ksF(1, 2)}`, ksF(1, 2)) },
      { s: "İşaretler farklıysa sonuç eksi: eksi ikide bir çarpı beşte üç, <mark>eksi onda üç</mark>.", satir: 4, g: pdEs(`${pdP(-1, 2, true)} · ${pdK(3, 5, true)}`, pdK(-3, 10, true)) },
      { s: "Tam sayıyla çarparken <mark>tam sayının paydası birdir</mark>: dört, birde dört. Dört çarpı onda üç: dört ile on, ikiye bölünür. İki çarpı beşte üç, beşte altı.", satir: 3, g: pdEs(`4 · ${ksF(3, 10)}`, `${ksF(4, 1)} · ${ksF(3, 10)}`, `${ksF(2, 1)} · ${ksF(3, 5)}`, ksF(6, 5)) },
      { s: "Toplamada başka kural: <mark>eksi işareti paya aittir</mark>, işaretler aynıysa topla, işareti koru. Eksi beşte bir artı eksi beşte iki, eksi beşte üç.", satir: 2, g: pdEs(`${pdP(-1, 5, true)} + ${pdP(-2, 5, true)}`, pdK(-3, 5, true)) },
      { s: "Cevap eksiyse <mark>eksi tuşuna</mark> bas: işaret kesrin önüne gelir.", satir: 4, g: bcBuyukYaz(pdK(-3, 10, true)) }]
  };
  const BC_ANLAT_KURALB = {
    1: () => [
      { s: "Merhaba, ben Pisi! Bölmeden önce bir şey öğrenelim: <mark>ters çevirmek</mark>.", satir: 4, g: bcBuyukYaz(`${ksF(3, 5)} <span class="bc-op">→</span> ${ksF(5, 3)}`) },
      { s: "Ters çevirince <mark>pay ile payda yer değiştirir</mark>. Beşte üçün tersi, üçte beş. Bir sayı ile tersinin çarpımı birdir.", satir: 4, g: pdEs(`${ksF(3, 5)} · ${ksF(5, 3)}`, "1") },
      { s: "Tam sayıyı önce kesir gibi yaz: <mark>beş, birde beş</mark>. Tersi beşte bir.", satir: 4, g: pdEs("5", ksF(5, 1)) + bcBuyukYaz(`${ksF(5, 1)} <span class="bc-op">→</span> ${ksF(1, 5)}`) },
      { s: "Ters çevirince <mark>işaret aynı kalır</mark>. Çıkarmayı çevirirken işareti değiştirmiştik; ters çevirmede işaret değişmez. Eksi beşte üçün tersi, eksi üçte beş. Sıfırın tersi yoktur.", satir: 4, g: bcBuyukYaz(`${pdK(-3, 5, true)} <span class="bc-op">→</span> ${pdK(-5, 3, true)}`) },
      { s: "Bölme, <mark>içinde kaç tane sığar</mark> sorusudur. Altı litre sirkeyi yarım litrelik şişelere doldurursak: her litrede iki şişe, altı kere iki, on iki şişe.", satir: 4, g: pdEs(`6 ÷ ${ksF(1, 2)}`, "6 · 2", "12") }],
    2: () => [
      { s: "Bölmeyi çarpmaya çeviririz. Üç söz: <mark>koru, çevir, ters çevir</mark>.", satir: 4, g: bcBuyukYaz(`${ksF(2, 3)} ÷ ${ksF(4, 5)}`) },
      { s: "Birinci sayıyı <mark>koru</mark>: üçte iki aynen kalır. <mark>Çevir</mark>: bölme yerine çarpma yaz.", satir: 4, g: bcBuyukYaz(`${ksF(2, 3)} · <span class="bc-soru">?</span>`) },
      { s: "İkinci kesri <mark>ters çevir</mark>: beşte dört, dörtte beş olur.", satir: 4, g: pdEs(`${ksF(2, 3)} ÷ ${ksF(4, 5)}`, `${ksF(2, 3)} · ${ksF(5, 4)}`) },
      { s: "Şimdi bildiğin çarpma: önce çapraz sadeleştir, iki ile dört. Sonuç <mark>altıda beş</mark>.", satir: 3, g: pdEs(`${ksF(2, 3)} · ${ksF(5, 4)}`, `${ksF(1, 3)} · ${ksF(5, 2)}`, ksF(5, 6)) },
      { s: "Dikkat: <mark>yalnız ikinci kesir</mark> ters çevrilir. Çarpmada hiç ters çevirme yok.", satir: 4, g: bcBuyukYaz("÷ → koru, çevir, ters çevir &nbsp;&nbsp; · → pay paya") }],
    3: () => [
      { s: "Bu seviyede her şey karışık. Her soruda <mark>önce işleme bak</mark>.", satir: 1, g: bcBuyukYaz("+ &nbsp; · &nbsp; ÷") },
      { s: "Toplama ya da çıkarma: <mark>payda kapısı</mark>. Paydalar aynıysa payda sabit, paylar toplanır.", satir: 2, g: pdEs(`${ksF(1, 5)} + ${ksF(2, 5)}`, ksF(3, 5)) },
      { s: "Çarpma: <mark>pay paya, payda paydaya</mark>.", satir: 3, g: pdEs(`${ksF(1, 2)} · ${ksF(2, 3)}`, ksF(1, 3)) },
      { s: "Bölme: <mark>koru, çevir, ters çevir</mark>, sonra çarp.", satir: 4, g: pdEs(`${ksF(1, 2)} ÷ ${ksF(2, 3)}`, `${ksF(1, 2)} · ${ksF(3, 2)}`, ksF(3, 4)) },
      { s: "Eksi kesir varsa çarpma ve bölmede: <mark>aynı işaret artı, farklı işaret eksi</mark>. Eksi ikide bir bölü üçte iki, eksi dörtte üç.", satir: 5, g: pdEs(`${pdP(-1, 2, true)} ÷ ${pdK(2, 3, true)}`, `${pdP(-1, 2, true)} · ${pdK(3, 2, true)}`, pdK(-3, 4, true)) }]
  };
  // ---- Üs = kaç kere çarpılır: soru üreticileri ve anlatım (genel soru akışı). Tam sayı cevap tuş takımıyla (değerler ≤ 999), kesir cevap kutulara (3. seviyede işaretli).
  // Taban kapsülü: eksi taban parantezli ((−2)³); parantezsiz −3² eksi dışarıda. Metindeki üs <sup class="us">; seslide "üssü".
  const US = n => `<sup class="us">${n}</sup>`;
  const usB = (a, isr, par = true) => a < 0 && par ? `(${krTs(a, isr)})` : krTs(a, isr);                       // taban (tam sayı)
  const usKB = (p, q, isr) => `(${pdK(p, q, isr)})`;                                                           // kesir taban (parantezli)
  const usUz = (b, n) => Array(n).fill(b).join(" · ");                                                          // uzun yazılış
  const usSesT = a => `${a < 0 ? "parantez içinde eksi " : ""}${Math.abs(a)}`;
  const usSesK = (p, q) => `parantez içinde ${pdSes(p, q)}`;
  const usSoruHTML = (sol, not) => `<div class="bc-islem">${sol} = ${ksTamSoru}</div><p class="bc-tani-soru">${not}</p>`;
  // Değer sorusu (tam sayı taban; a < 0 eksi taban, par=false → parantezsiz −a^n). isr: renkli kapsül (2. ve 3. seviye)
  function usDeger(a, n, o) {
    const par = o.par !== false, isr = !!o.isr, ab = Math.abs(a), tb = a < 0 ? `(−${ab})` : String(ab), V = par ? a ** n : -(ab ** n), B = usB(a, isr, par);
    const sol = par ? `${B}${US(n)}` : `<span class="bc-op">−</span>${krTs(ab, isr)}${US(n)}`, cift = n % 2 === 0;
    const adimlar = [];
    if (!par) {
      adimlar.push({ ad: "parantez", s: `<b>1. adım:</b> Parantez var mı? Üs kime ait?`, satir: 3,
        sec: shuffle([[`Parantez yok: üs yalnız ${ab} sayısına ait, eksi dışarıda`, 1], [`Üs (−${ab}) sayısına ait: ${usUz(`(−${ab})`, n)}`, 0]]),
        ipucu: "Üs, hemen önündeki sayıya aittir. Parantez varsa parantezin içindeki her şeye aittir.",
        sonra: `Parantez yok: önce ${usUz(ab, n)}, sonra başına eksi.` });
    } else {
      if (ab > 1 && n <= 6) adimlar.push({ ad: "uzun", s: `<b>1. adım:</b> Uzun yaz: ${sol} = ?`, satir: 2,
        sec: shuffle([[usUz(B, n), 1], [`${B} · ${n}`, 0], [a < 0 ? usUz(krTs(ab, isr), n) : usUz(B, n).replace(/ · /g, " + "), 0]]),
        ipucu: "Üs, tabanın kaç kere çarpıldığını söyler. Tabanı üs kadar yaz, aralarına çarpı koy.",
        sonra: `Uzun yaz: ${usUz(B, n)}.${a < 0 ? "" : " Şimdi ikişer ikişer çarp."}`, ses: `Uzun yaz. ${sesUs(a, n)} neye eşit?` });
      if (a < 0) adimlar.push({ ad: "isaret", s: `<b>${adimlar.length + 1}. adım:</b> Taban eksi, üs ${n}. Sonuç artı mı, eksi mi?`, ses: `Taban eksi, üs ${n}. Sonuç artı mı, eksi mi?`, satir: 3,
        sec: shuffle([["Üs çift → sonuç artı", cift ? 1 : 0], ["Üs tek → sonuç eksi", cift ? 0 : 1]]), ipucu: "Üs çift mi, tek mi? Eksileri say.",
        sonra: `${n} ${cift ? "çift: eksiler ikişer eşleşir, sonuç artı" : "tek: bir eksi tek kalır, sonuç eksi"}. Şimdi işaretsiz çarp.` });
    }
    return { k: `us${o.sev}:${par ? "" : "p"}${a}^${n}`, tur: par ? (a < 0 ? "eksi" : "deger") : "parantez", adimOlabilir: adimlar.length > 0, satirSon: par ? (a < 0 ? 3 : 2) : 3, adimlar: krNo(adimlar),
      cevap: V, cevapYaz: String(V), cevapHTML: krTs(V, isr),
      html: usSoruHTML(sol, V < 0 || a < 0 || !par ? "Sonucu tuşlarla yaz. Eksiyse eksi tuşuna da bas." : "Sonucu tuşlarla yaz."),
      ses: par ? `${sesUs(a, n)} kaç?` : `eksi ${ab} üssü ${n} kaç? Parantez yok.`,
      hata: v => {
        if (v === -V && V !== 0) return par ? { h: "isaret", satir: 3, m: cift ? `Üs ${n} çift: eksiler ikişer eşleşir, sonuç artı.` : `Üs ${n} tek: bir eksi tek kalır, sonuç eksi.` }
          : { h: "parantez", satir: 3, m: `Parantez yok: üs yalnız ${ab} sayısına ait. Önce ${usUz(ab, n)} işlemini yap, sonra başına eksiyi koy.` };
        if (Math.abs(v) === ab * n && ab * n !== ab ** n) return { h: "carp", satir: 2, m: `Üs çarpılmaz! ${tb} sayısını ${n} kere yaz, ikişer ikişer çarp.` };
        if (ab > 1 && n > 1 && Math.abs(v) === n ** ab && n ** ab !== ab ** n) return { h: "ters", satir: 1, m: `Taban ile üssün yerini karıştırdın. Taban altta: ${ab}. Üs üstte: ${n}.` };
        if (ab > 1 && (Math.abs(v) === ab ** (n - 1) || Math.abs(v) === ab ** (n + 1))) return { h: "eksik", satir: 2, m: `Bir tane eksik ya da fazla çarptın. Uzun yaz: tam ${n} tane ${tb} olmalı.` };
        return { h: "hesap", satir: 2, m: "Uzun yaz, sonra ikişer ikişer dikkatle çarp." };
      },
      son: () => {
        const zin = n <= 6 && ab > 1 ? (() => { const L = []; let y = ab; for (let j = 1; j < n; j++) { L.push(`${y} · ${ab} = ${y * ab}`); y *= ab; } return L.join(" &nbsp;→&nbsp; "); })() : "";
        const h = par ? `<div class="bc-satir">${sol} <span class="bc-op">=</span> ${ab > 1 && n <= 6 ? `${usUz(B, n)} <span class="bc-op">=</span> ` : ""}${krTs(V, isr)}</div>`
          : `<div class="bc-satir">${sol} <span class="bc-op">=</span> <span class="bc-op">−</span>(${usUz(ab, n)}) <span class="bc-op">=</span> ${krTs(V, isr)}</div><div class="bc-satir ek">Parantezli olsaydı: (−${ab})${US(n)} = ${ab ** n}</div>`;
        let not = par ? (a < 0 ? `${n} tane eksi var: ${cift ? "çift, sonuç artı" : "tek, sonuç eksi"}.` : ab === 1 ? "1 hep 1." : `Üs ${n}: ${ab} sayısını ${n} kere çarptık.`) : "Parantez yok: eksi dışarıda.";
        if (zin) not += ` İkişer ikişer: ${zin}.`;
        return { html: `${h}<p class="ek">${not}</p>`, ses: "" };
      } };
  }
  const sesUs = (a, n) => `${usSesT(a)}${a < 0 ? "," : ""} üssü ${n}`;
  // Uzun yazılıştan üs (ya da tabanı) bulma: 7 · 7 · 7 · 7 = 7^?
  function usUs(a, n) {
    return { k: `uu:${a}^${n}`, tur: "us", adimOlabilir: false, satirSon: 1, adimlar: [], cevap: n, cevapYaz: String(n), cevapHTML: krTs(n),
      html: `<div class="bc-islem">${usUz(a, n)} = ${a}<sup class="us">${ksTamSoru}</sup></div><p class="bc-tani-soru">Üs kaç? Kaç tane ${a} çarpılıyor, say. Tuşlarla yaz.</p>`,
      ses: `${Array(n).fill(a).join(" çarpı ")}. Bunu üslü yazarsak üs kaç olur?`,
      hata: v => v === n - 1 ? { h: "nokta", satir: 1, m: `Çarpı işaretlerini saydın. Çarpı işaretini değil, ${a} sayılarını say.` }
        : v === a ? { h: "taban", satir: 1, m: `Bu taban: altta duran ${a}. Üs üstte: kaç tane ${a} çarpılıyor?` }
        : v === a ** n ? { h: "deger", satir: 1, m: `Bu, çarpımın değeri. Burada üssü soruyoruz: kaç tane ${a} var?` }
        : { h: "say", satir: 1, m: `${a} sayılarını tek tek say.` },
      son: () => ({ html: `<div class="bc-satir">${usUz(a, n)} <span class="bc-op">=</span> ${a}${US(n)}</div><p class="ek">${n} tane ${a} var: üs ${n}. Kaç kere çarpıldı? Üste yaz.</p>`, ses: "" }) };
  }
  // Taban mı, üs mü?: 8⁵ ifadesinde üs (taban) kaç?
  function usAd(a, n, ne) {
    const c = ne === "us" ? n : a;
    return { k: `ua:${a}^${n}:${ne}`, tur: "ad", adimOlabilir: false, satirSon: 1, adimlar: [], cevap: c, cevapYaz: String(c), cevapHTML: krTs(c),
      html: `<div class="bc-islem">${a}${US(n)}</div><p class="bc-tani-soru">Bu üslü ifadede ${ne === "us" ? "üs" : "taban"} kaç? Tuşlarla yaz.</p>`,
      ses: `${a} üssü ${n}. Bu üslü ifadede ${ne === "us" ? "üs" : "taban"} kaç?`,
      hata: v => v === (ne === "us" ? a : n) ? { h: "ad", satir: 1, m: "Yerlerini karıştırdın. Taban altta, üs üstte." }
        : v === a ** n ? { h: "ad", satir: 1, m: `Bu, değeri. Burada yalnız ${ne === "us" ? "üssü" : "tabanı"} soruyoruz: ${ne === "us" ? "üstteki küçük sayı" : "alttaki büyük sayı"}.` }
        : { h: "ad", satir: 1, m: "Taban altta: tekrar tekrar çarpılan sayı. Üs üstte: kaç kere çarpıldığı." },
      son: () => ({ html: `<div class="bc-satir">${a}${US(n)} = ${usUz(a, Math.min(n, 6))}${n > 6 ? " · …" : ""}</div><p class="ek">Taban ${a} (altta), üs ${n} (üstte): ${n} tane ${a} çarpılıyor.</p>`, ses: "" }) };
  }
  // 1, 0 ve üs 1
  function usOzel(tip) {
    let a, n;
    if (tip === "bir") { a = 1; n = pick([3, 4, 5, 6, 7, 9, 12, 25]); } else if (tip === "sifir") { a = 0; n = pick([2, 3, 4, 5, 7, 9]); } else { a = pick([4, 6, 7, 8, 9, 12, 15, 25]); n = 1; }
    const V = a ** n;
    return { k: `uo:${a}^${n}`, tur: "ozel", adimOlabilir: false, satirSon: 2, adimlar: [], cevap: V, cevapYaz: String(V), cevapHTML: krTs(V),
      html: usSoruHTML(`${a}${US(n)}`, "Sonucu tuşlarla yaz."), ses: `${a} üssü ${n} kaç?`,
      hata: () => ({ h: "ozel", satir: 2, m: a === 1 ? "Uzun yaz: 1 · 1 · 1 … Bu çarpım kaç eder? Kartın 2. satırına bak." : a === 0 ? "Uzun yaz: 0 · 0 · 0 … Bu çarpım kaç eder? Kartın 2. satırına bak." : `Üs 1: ${a} yalnız bir kere yazılır. Kartın 2. satırına bak.` }),
      son: () => ({ html: `<div class="bc-satir">${a}${US(n)} <span class="bc-op">=</span> ${n > 1 ? `${usUz(a, Math.min(n, 4))}${n > 4 ? " · …" : ""} <span class="bc-op">=</span> ` : ""}${V}</div><p class="ek">${a === 1 ? "1 hep 1." : a === 0 ? "0 hep 0." : "Üs 1 ise sayı kendisi kalır."}</p>`, ses: "" }) };
  }
  // Düz çarpma (ayırt etme): 4 · 3 — burada üs yok
  function usDuz(a, b) {
    return { k: `ud:${a}*${b}`, tur: "duz", adimOlabilir: true, satirSon: 2, cevap: a * b, cevapYaz: String(a * b), cevapHTML: krTs(a * b),
      adimlar: [{ ad: "duz", s: "<b>1. adım:</b> Burada üs var mı?", satir: 2, sec: shuffle([[`Üs yok: düz çarpma, ${a} · ${b}`, 1], [`Üs var: ${b} tane ${a} çarpılır`, 0]]),
        ipucu: "Üs, sayının sağ üst köşesinde küçük yazılır. Burada iki sayı yan yana, arada çarpı var.", sonra: `Üs yok: düz çarpma, ${a} · ${b}.` }],
      html: usSoruHTML(`${a} · ${b}`, "Sonucu tuşlarla yaz."), ses: `${a} çarpı ${b} kaç?`,
      hata: v => v === a ** b ? { h: "duz", satir: 2, m: "Burada üs yok: düz çarpma. Çarpım tablosunu düşün." } : { h: "hesap", satir: 2, m: "Düz çarpma: çarpım tablosunu düşün." },
      son: () => ({ html: `<div class="bc-satir">${a} · ${b} <span class="bc-op">=</span> ${a * b}</div><p class="ek">Düz çarpma. Üslü olsaydı başka olurdu: ${a}${US(b)} = ${usUz(a, b)} = ${a ** b}.</p>`, ses: "" }) };
  }
  // Kesrin kuvveti: (p/q)^n, p işaretli, q > 1, sade. İşaretli kutu.
  function usKesir(p, q, n, sev) {
    const ap = Math.abs(p), P = (p < 0 && n % 2 ? -1 : 1) * ap ** n, Q = q ** n, B = usKB(p, q, true), sol = `${B}${US(n)}`, cift = n % 2 === 0;
    const kesUz = usUz(p < 0 ? pdP(p, q, true) : pdK(p, q, true), n);
    const adimlar = [{ ad: "uzun", s: `<b>1. adım:</b> Uzun yaz: ${sol} = ?`, ses: `Uzun yaz. ${usSesK(p, q)}, üssü ${n} neye eşit?`, satir: 4,
      sec: shuffle([[kesUz, 1], [`${pdP(p, q, true)} · ${n}`, 0], [p < 0 ? `(${ksPd(`−${usUz(ap, n)}`, q)})` : ksPd(usUz(ap, n), q), 0]]),
      ipucu: "Kesri üs kadar yaz, aralarına çarpı koy. Pay da payda da kuvvetlenir.", sonra: `Uzun yaz: ${kesUz}. Pay paya, payda paydaya çarp.` }];
    if (p < 0) adimlar.push({ ad: "isaret", s: `<b>2. adım:</b> Taban eksi, üs ${n}. Sonuç artı mı, eksi mi?`, ses: `Taban eksi, üs ${n}. Sonuç artı mı, eksi mi?`, satir: 3,
      sec: shuffle([["Üs çift → sonuç artı", cift ? 1 : 0], ["Üs tek → sonuç eksi", cift ? 0 : 1]]), ipucu: "Üs çift mi, tek mi? Eksileri say.",
      sonra: `${n} ${cift ? "çift: sonuç artı" : "tek: sonuç eksi"}. Şimdi işaretsiz: pay da payda da kuvvetlenir.` });
    const V = v => typeof v === "number" ? { p: Math.abs(v), d: 1, s: v < 0 ? -1 : 1 } : v;
    return { k: `uk${sev}:${p}/${q}^${n}`, tur: p < 0 ? "kesireksi" : "kesir", kesir: "pd", isaretli: true, adimOlabilir: true, satirSon: 4, adimlar: krNo(adimlar),
      cevap: { p: Math.abs(P), d: Q, s: P < 0 ? -1 : 1 }, cevapYaz: `${P < 0 ? "-" : ""}${Math.abs(P)}/${Q}`, cevapHTML: pdK(P, Q, true),
      html: usSoruHTML(sol, "Sonucu kesirle yaz. Eksiyse eksi tuşuna da bas."), ses: `${usSesK(p, q)}, üssü ${n} kaç? Kesirle yaz.`,
      dogru: v => { const w = V(v); return w.d > 0 && (w.s || 1) * w.p * Q === P * w.d; },
      hata: v0 => {
        const w = V(v0), vp = (w.s || 1) * w.p, es = (x, y) => vp * y === x * w.d, sg = Math.sign(P);
        if (es(-P, Q)) return { h: "isaret", satir: 3, m: cift ? `Üs ${n} çift: sonuç artı.` : `Üs ${n} tek: sonuç eksi.` };
        const ab = Math.abs(vp);
        if (ab * q === ap ** n * w.d) return { h: "payda", satir: 4, m: "Paydayı da kuvvetle: pay da payda da kuvvetlenir." };
        if (ab * Q === ap * w.d && q > 1) return { h: "pay", satir: 4, m: "Payı da kuvvetle: pay da payda da kuvvetlenir." };
        if (ab * q * n === ap * w.d && n > 1) return { h: "carp", satir: 2, m: `Üs çarpılmaz! Kesri ${n} kere yaz, pay paya, payda paydaya çarp.` };
        if (ab * q === ap * n * w.d) return { h: "carp", satir: 2, m: `Üs çarpılmaz! Kesri ${n} kere yaz, pay paya, payda paydaya çarp.` };
        return { h: "hesap", satir: 4, m: `Payı ${n} kere çarp, paydayı ${n} kere çarp.` };
      },
      son: (res, v) => {
        const h = `<div class="bc-satir">${sol} <span class="bc-op">=</span> ${kesUz} <span class="bc-op">=</span> ${ksPd(`${p < 0 && !cift ? "−" : ""}${usUz(ap, n)}`, usUz(q, n))} <span class="bc-op">=</span> ${pdK(P, Q, true)}</div>`;
        let n2 = "Pay da payda da kuvvetlendi.";
        if (p < 0) n2 += cift ? " Üs çift: artı." : " Üs tek: eksi.";
        const w = v && typeof v === "object" ? v : null;
        if (w && res > 0 && (w.p !== Math.abs(P) || w.d !== Q)) n2 += " Senin cevabın da doğru: denk kesir.";
        return { html: `${h}<p class="ek">${n2}</p>`, ses: "" };
      } };
  }
  // Havuzlar (Ela'nın kafadan çarpabileceği değerler: ≤ 999; 6–9 tabanı yalnız kare)
  const US_DEGER = [[3, 2], [4, 2], [5, 2], [6, 2], [7, 2], [8, 2], [9, 2], [10, 2], [2, 3], [3, 3], [4, 3], [5, 3], [2, 4], [3, 4], [5, 4], [2, 5], [2, 6]];
  const US_EKSI = [[-2, 2], [-2, 3], [-2, 4], [-2, 5], [-2, 6], [-3, 2], [-3, 3], [-3, 4], [-4, 2], [-4, 3], [-5, 2], [-5, 3], [-6, 2], [-7, 2]];
  const US_KESIR = [[1, 2, 2], [1, 2, 3], [1, 2, 4], [1, 3, 2], [1, 3, 3], [2, 3, 2], [2, 3, 3], [3, 4, 2], [3, 4, 3], [1, 4, 2], [1, 4, 3], [2, 5, 2], [2, 5, 3], [3, 5, 2], [4, 5, 2], [1, 5, 2], [5, 6, 2], [1, 6, 2], [3, 7, 2], [2, 7, 2]];
  function usTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set();
    const ekle = (q, ser) => { if (!q || al.has(q.k) || (!ser && yasak.has(q.k))) return false; al.add(q.k); l.push(q); return true; };
    const n_ = (f, m) => { const h = l.length + m; let d = 0; while (l.length < h && d++ < 200) ekle(f(), d > 120); };   // önce son 24 soru dışından, olmazsa tekrar serbest
    const deger = (isr) => () => { const [a, n] = pick(US_DEGER); return usDeger(a, n, { sev: no, isr }); };
    const eksi = (tek) => () => { if (Math.random() < .18) { const n = pick(tek == null ? [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 15, 19, 20] : tek ? [3, 5, 7, 9, 11, 15, 19] : [2, 4, 6, 8, 10, 20]); return usDeger(-1, n, { sev: no, isr: true }); }
      const c = US_EKSI.filter(([, n]) => tek == null || (n % 2 === 1) === tek), [a, n] = pick(c); return usDeger(a, n, { sev: no, isr: true }); };
    const parantez = () => { const a = pick([2, 3, 4, 5, 6]), n = a <= 3 ? pick([2, 2, 4]) : 2; return usDeger(-a, n, { sev: no, isr: true, par: false }); };
    const kesir = eks => () => { const kare = Math.random() < .75, c = US_KESIR.filter(([p, q, n]) => kare ? n === 2 : n > 2 && (p === 1 || q <= 4) && (!eks || n <= 3)), [p, q, n] = pick(c); return usKesir(eks ? -p : p, q, n, no); };
    if (no === 1) {
      n_(deger(false), 4); n_(() => { const a = bcRast(2, 9), n = bcRast(3, 6); return a === n - 1 ? null : usUs(a, n); }, 1);
      n_(() => { const a = bcRast(2, 12), n = bcRast(2, 9); return a === n ? null : usAd(a, n, pick(["us", "taban"])); }, 1);
      n_(() => usOzel(pick(["bir", "sifir", "bir1"])), 1); n_(() => { const a = bcRast(2, 6), b = bcRast(2, 4); return a ** b > 999 || a === b || a * b === a ** b ? null : usDuz(a, b); }, 1);
    } else if (no === 2) {
      n_(eksi(true), 2); n_(eksi(false), 2); n_(eksi(null), 1); n_(parantez, 2); n_(deger(true), 1);
    } else {
      n_(kesir(false), 5); n_(kesir(true), 2); n_(eksi(null), 1);
    }
    while (l.length < BC_TUR) ekle(deger(no > 1)(), true);
    const L = shuffle(l.slice(0, BC_TUR)), asil = { 1: "deger", 2: "eksi", 3: "kesir" }[no];
    const i0 = L.findIndex(q => q.tur === asil); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const BC_ANLAT_US = {
    1: () => [
      { s: "Merhaba, ben Pisi! Aynı sayıyı tekrar tekrar çarpınca kısa yazarız: <mark>üslü ifade</mark>.", satir: 1, g: pdEs("5 · 5 · 5 · 5", `5${US(4)}`) },
      { s: "Tekrar eden beş <mark>taban</mark>, altta durur. Kaç kere çarpıldığı <mark>üs</mark>, üstte durur: dört tane beş var, üs dört. Çarpı işaretlerini değil, beşleri sayarız.", satir: 1, g: bcBuyukYaz(`5${US(4)} &nbsp;&nbsp; <small>taban 5 · üs 4</small>`) },
      { s: "Dikkat: <mark>beş üssü dört, beş çarpı dört değildir!</mark> Beş çarpı dört, dört tane beşi toplar: yirmi. Beş üssü dört, dört tane beşi çarpar: çok daha büyük.", satir: 2, g: bcBuyukYaz(`5${US(4)} ≠ 5 · 4`) },
      { s: "Uzun yaz, <mark>ikişer ikişer çarp</mark>: beş çarpı beş yirmi beş; yirmi beş çarpı beş yüz yirmi beş; yüz yirmi beş çarpı beş altı yüz yirmi beş.", satir: 2, g: pdEs(`5${US(4)}`, "5 · 5 · 5 · 5", "25 · 5 · 5", "125 · 5", "625") },
      { s: "Üs bir ise sayı kendisi kalır. <mark>Bir hep bir, sıfır hep sıfır</mark>: bir kaç kere çarpılırsa çarpılsın bir olur.", satir: 2, g: bcBuyukYaz(`7${US(1)} = 7 &nbsp;&nbsp; 1${US(9)} = 1 &nbsp;&nbsp; 0${US(5)} = 0`) }],
    2: () => [
      { s: "Şimdi taban eksi. Eksi sayıyı <mark>parantez içine</mark> yazarız: eksi iki, üssü üç.", satir: 3, g: bcBuyukYaz(`${usB(-2, true)}${US(3)}`) },
      { s: "Uzun yaz: üç tane eksi iki. Eksileri say: üç tane, <mark>üs tek, sonuç eksi</mark>. Eksi sekiz.", satir: 3, g: pdEs(`${usB(-2, true)}${US(3)}`, usUz(usB(-2, true), 3), krTs(-8, true)) },
      { s: "Üs dört olsaydı eksiler ikişer eşleşirdi: <mark>üs çift, sonuç artı</mark>. Artı on altı.", satir: 3, g: pdEs(`${usB(-2, true)}${US(4)}`, usUz(usB(-2, true), 4), krTs(16, true)) },
      { s: "Parantez yoksa: eksi üç üssü iki. <mark>Üs yalnız üçe ait, eksi dışarıda</mark>: önce üç çarpı üç, dokuz; sonra başına eksi: eksi dokuz.", satir: 3, g: pdEs(`<span class="bc-op">−</span>${krTs(3, true)}${US(2)}`, "−(3 · 3)", krTs(-9, true)) + pdEs(`${usB(-3, true)}${US(2)}`, krTs(9, true)) },
      { s: "Sonuç eksiyse <mark>eksi tuşuna</mark> bas. Artıysa bir şey yapma.", satir: 3, g: bcBuyukYaz(krTs(-8, true)) }],
    3: () => [
      { s: "Üsse <mark>kuvvet</mark> de denir: üçte iki üssü iki, üçte ikinin ikinci kuvveti. Taban kesir olunca kesri <mark>parantez içine</mark> yazarız.", satir: 4, g: bcBuyukYaz(`${usKB(2, 3)}${US(2)}`) },
      { s: "Uzun yaz: üçte iki çarpı üçte iki. Pay paya, payda paydaya: <mark>pay da payda da kuvvetlenir</mark>. Dokuzda dört.", satir: 4, g: pdEs(`${usKB(2, 3)}${US(2)}`, `${ksF(2, 3)} · ${ksF(2, 3)}`, ksPd("2 · 2", "3 · 3"), ksF(4, 9)) },
      { s: "Yalnız payı kuvvetlendirme! <mark>Payda da üs kadar çarpılır</mark>. Kesri üsle de çarpmayız.", satir: 4, g: bcBuyukYaz(`${usKB(2, 3)}${US(2)} ≠ ${ksF(4, 3)} &nbsp;&nbsp; ≠ ${ksF(2, 3)} · 2`) },
      { s: "Eksi kesirde de eksileri say: eksi ikide bir, üssü üç. Üs tek: <mark>eksi sekizde bir</mark>.", satir: 3, g: pdEs(`${usKB(-1, 2, true)}${US(3)}`, usUz(pdP(-1, 2, true), 3), pdK(-1, 8, true)) },
      { s: "Cevabı kutulara yaz: üstte pay, altta payda. Eksiyse <mark>eksi tuşuna</mark> bas.", satir: 4, g: bcBuyukYaz(pdK(-1, 8, true)) }]
  };
  // ---- İşlem sırası: ifade motoru (u1k12'nin önündeki beceri ve Dedektif karışık parçası). Dizge yazımı: "2 + 3 * 4", "(2 + 1)^2", "(-3)" (işaret parantezi:
  // yalnız sayının işareti), "/" bölme (÷ gösterilir). Kesir çizgisi {ust, alt} yalnız en üstte. Doğru sıra kitaptan (s. 109): üs, parantez içi, çarpma-bölme,
  // toplama-çıkarma; aynı öncelikte soldaki. Teşhis için Ela'nın tipik yanlış sıraları da hesaplanır: soldan sağa (öncelik yok), kardeşlerde sağdan, parantezsiz, üssü çarpmak.
  function esTok(s) {
    const T = []; let i = 0;
    while (i < s.length) {
      const c = s[i], r = s.slice(i); let m;
      if (c === " ") { i++; continue; }
      if ((m = r.match(/^\(-(\d+)\)/))) { T.push({ t: "n", v: -m[1], sp: true }); i += m[0].length; continue; }
      if ((m = r.match(/^\d+/))) { T.push({ t: "n", v: +m[0] }); i += m[0].length; continue; }
      if ((m = r.match(/^\^(\d+)/))) { T.push({ t: "^", v: +m[1] }); i += m[0].length; continue; }
      T.push({ t: "+-*/".includes(c) ? "o" : c, v: c }); i++;
    }
    return T;
  }
  // Ağaç: n {v} · g (parantez) {e} · u (üs) {b, n} · b (ikili) {op, l, r}. o.sag: aynı öncelikte sağdan (teşhis), o.parsiz: parantezler yok sayılır (teşhis)
  function esAgac(T0, o = {}) {
    const T = o.parsiz ? T0.filter(t => t.t !== "(" && t.t !== ")") : T0; let i = 0;
    const atom = () => { const t = T[i++]; let n = t.t === "n" ? { k: "n", v: t.v } : (() => { const e = ifade(); i++; return { k: "g", e }; })();
      while (T[i] && T[i].t === "^") n = { k: "u", b: n, n: T[i++].v };
      return n; };
    const zincir = (alt, ops) => { const L = [alt()], O = [];
      while (T[i] && T[i].t === "o" && ops.includes(T[i].v)) { O.push(T[i++].v); L.push(alt()); }
      if (o.sag) { let r = L[L.length - 1]; for (let j = O.length - 1; j >= 0; j--) r = { k: "b", op: O[j], l: L[j], r }; return r; }
      let l = L[0]; O.forEach((op, j) => { l = { k: "b", op, l, r: L[j + 1] }; }); return l; };
    const terim = () => zincir(atom, "*/"), ifade = () => zincir(terim, "+-");
    return ifade();
  }
  const esUy = (a, op, b) => op === "+" ? a + b : op === "-" ? a - b : op === "*" ? a * b : a / b;
  const esDeg = (n, o = {}) => n.k === "n" ? n.v : n.k === "g" ? esDeg(n.e, o) : n.k === "u" ? (o.uscarp ? esDeg(n.b, o) * n.n : esDeg(n.b, o) ** n.n) : esUy(esDeg(n.l, o), n.op, esDeg(n.r, o));
  // Soldan sağa yanlışı: öncelik yok, yazıyı okur gibi; üs o ana kadarki sonuca uygulanır (2 + 3² → 25)
  function esSoldan(T) { let i = 0;
    const atom = () => { const t = T[i++]; if (t.t === "n") return t.v; const v = sira(); i++; return v; };
    const sira = () => { let a = atom();
      for (;;) { const t = T[i]; if (!t || t.t === ")") return a;
        i++; a = t.t === "^" ? a ** t.v : esUy(a, t.v, atom()); } };
    return sira(); }
  const esDeger = s => typeof s === "string" ? esDeg(esAgac(esTok(s))) : esDeger(s.ust) / esDeger(s.alt);
  const esOnc = n => n.k === "u" ? 3 : "*/".includes(n.op) ? 2 : 1;
  // Sıradaki işlem: çocukları sayı olan düğümlerden parantez derinliği · 10 + öncelik en büyük olan; eşitse soldaki
  function esSiradaki(kok) { let en = null;
    const aday = (n, d) => { const r = d * 10 + esOnc(n); if (!en || r > en.r) en = { n, r, d }; };
    const gez = (n, d) => {
      if (n.k === "n") return;
      if (n.k === "g") return gez(n.e, d + 1);
      if (n.k === "u") { if (n.b.k === "n") aday(n, d); else gez(n.b, d); return; }
      gez(n.l, d); if (n.l.k === "n" && n.r.k === "n") aday(n, d); gez(n.r, d);
    };
    gez(kok, 0); return en; }
  // Hedef düğümü yeni sayıyla değiştir; içinde yalnız sayı kalan parantez kalkar (eksi sayı parantez içinde gösterilir)
  function esYerine(n, hedef, yeni) {
    if (n === hedef) return yeni;
    if (n.k === "n") return n;
    if (n.k === "g") { const e = esYerine(n.e, hedef, yeni); return e.k === "n" ? e : { k: "g", e }; }
    if (n.k === "u") return { k: "u", b: esYerine(n.b, hedef, yeni), n: n.n };
    return { k: "b", op: n.op, l: esYerine(n.l, hedef, yeni), r: esYerine(n.r, hedef, yeni) };
  }
  const ES_OP = { "+": "+", "-": "−", "*": "·", "/": "÷" }, ES_OPS = { "+": "artı", "-": "eksi", "*": "çarpı", "/": "bölü" };
  const esNH = v => v < 0 ? `<span class="bc-s bc-neg">(−${-v})</span>` : String(v);
  function esHTML(n, vur) {
    const h = n.k === "n" ? esNH(n.v) : n.k === "g" ? `(${esHTML(n.e, vur)})` : n.k === "u" ? `${esHTML(n.b, vur)}<sup class="us">${n.n}</sup>` : `${esHTML(n.l, vur)} ${ES_OP[n.op]} ${esHTML(n.r, vur)}`;
    return n === vur ? `<mark class="es-v">${h}</mark>` : h;
  }
  const esSes = n => n.k === "n" ? (n.v < 0 ? `eksi ${-n.v}` : String(n.v)) : n.k === "g" ? `parantez aç, ${esSes(n.e)}, parantez kapa` : n.k === "u" ? `${esSes(n.b)} üssü ${n.n}` : `${esSes(n.l)} ${ES_OPS[n.op]} ${esSes(n.r)}`;
  const esH = s => esHTML(esAgac(esTok(s)));
  // Adım şıkları: parantezler çıkarılmış düz dizide yan yana iki sayı + aradaki işlem (ya da üslü sayı). Doğrusu sıradaki düğüm; öbürleri Ela'nın tipik
  // yanlış seçimleri: soldaki toplama (2 + 3), parantezi aşan çift (1 · 2), üssü unutan çift (2 + 3), kardeşlerde sağdaki.
  function esAdaylar(kok, hedef) {
    const D = [], A = [];
    const duz = n => { if (n.k === "n") D.push({ t: "n", v: n.v }); else if (n.k === "g") duz(n.e);
      else if (n.k === "u") { if (n.b.k === "n") D.push({ t: "n", v: n.b.v, us: n.n, u: n }); else { duz(n.b); D.push({ t: "x", n: n.n }); } }
      else { duz(n.l); D.push({ t: "o", op: n.op, node: n }); duz(n.r); } };
    duz(kok);
    // gercek: ağaçta ayrı, şimdi yapılabilir bir işlem (önce yapılsa da sonuç değişmez) → yanlış şık yapılmaz (Ela haksız yere yanlış sayılmasın)
    D.forEach((x, j) => {
      if (x.t === "n" && x.us) A.push({ h: `${esNH(x.v)}<sup class="us">${x.us}</sup>`, d: x.u === hedef ? 1 : 0, onc: 3, gercek: x.u !== hedef });
      const L = D[j - 1], R = D[j + 1];
      if (x.t === "o" && L && R && L.t === "n" && R.t === "n") A.push({ h: `${esNH(L.v)} ${ES_OP[x.op]} ${esNH(R.v)}`, d: x.node === hedef ? 1 : 0, onc: esOnc(x.node), gercek: x.node !== hedef && x.node.l.k === "n" && x.node.r.k === "n" });
          });
    D.forEach((x, j) => { if (x.t === "x" && D[j - 1] && D[j - 1].t === "n") A.push({ h: `${esNH(D[j - 1].v)}<sup class="us">${x.n}</sup>`, d: 0, onc: 3, gercek: false }); });
    return A;
  }
  const SR_IPUCU = { 1: "Merdiveni yukarıdan in: önce üs, sonra çarp-böl, en son topla-çıkar.", 2: "Parantez “bunu önce yap” demek. Önce parantezin içi.", 3: "Kardeşler yan yana: yazıyı okur gibi soldan sağa.", 4: "Kesir çizgisi, üstü ve altı ayrı parantezlere almak gibidir." };
  const SR_HATA = {
    sira: { h: "sira", satir: 1, m: "Merdiveni atladın. Önce üs, sonra çarp-böl, en son topla-çıkar. Soldan sağa yalnız kardeşlerde gidilir." },
    kardes: { h: "kardes", satir: 3, m: "Kardeşlerde sağdakini önce yaptın. Kardeşler yan yana gelince soldan sağa git." },
    parantez: { h: "parantez", satir: 2, m: "Parantezi atladın. Parantez “bunu önce yap” der: önce parantezin içi." },
    us: { h: "us", satir: 1, m: "Üs, tabanla çarpılmaz: tabanı üs kadar art arda çarp. Örneğin 3² = 3 · 3 = 9." },
    cizgi: { h: "cizgi", satir: 4, m: "Kesir çizgisi bölmeden önce üstü ve altı ayırır: önce üstteki işlemi bitir, sonra alttakini, en son böl." }
  };
  // Soru (genel soru akışı). s: dizge ya da {ust, alt}. no ≤ 2: ara sonuçlar ve cevap eksi olmaz. Ara sonuçlar tam sayı, |x| ≤ 999. Adım: en çok 2 "sıradaki hangisi?"
  // (son işlem Ela'nın hesabı); doğru seçince seçtiği işlemin sonucu ve yeniden yazılmış ifade görünür.
  function srSoru(s, no) {
    const isr = no >= 3, tamam = v => Number.isInteger(v) && Math.abs(v) <= 999 && (no > 2 || v >= 0);
    if (typeof s !== "string") return srKesir(s, no, tamam);
    const T = esTok(s), kok = esAgac(T), V = esDeg(kok);
    if (!tamam(V)) return null;
    const Z = [{ kok }]; let t = kok;
    while (t.k !== "n") { const sd = esSiradaki(t), v = esDeg(sd.n); if (!tamam(v)) return null;
      const yeni = { k: "n", v }, once = t; t = esYerine(t, sd.n, yeni); Z.push({ kok: t, vur: yeni, hedef: sd.n, onceki: once, d: sd.d, v }); }
    const adimlar = [];
    for (let i = 1; i < Z.length - 1 && adimlar.length < 2; i++) {
      const z = Z[i], A = esAdaylar(z.onceki, z.hedef), dg = A.find(a => a.d);
      if (!dg) break;
      const yan = shuffle(A.filter(a => !a.d && !a.gercek && a.h !== dg.h)).filter((a, j, l) => l.findIndex(b => b.h === a.h) === j).slice(0, 2);
      if (!yan.length) break;
      const sat = z.d > 0 ? 2 : yan.some(a => a.onc === dg.onc) && dg.onc < 3 ? 3 : 1;
      adimlar.push({ ad: "secim", s: `<b>1. adım:</b> <span class="es-ifade">${esHTML(z.onceki)}</span> &nbsp;${adimlar.length ? "Sıradaki işlem hangisi?" : "Önce hangi işlem?"}`, ses: `${esSes(z.onceki)}. Sıradaki işlem hangisi?`, satir: sat,
        sec: shuffle([[dg.h, 1], ...yan.map(a => [a.h, 0])]), ipucu: SR_IPUCU[sat],
        sonra: no >= 3 && adimlar.length ? `Doğru, sıradaki bu: ${dg.h}. Hesabı sen yap, sonra merdivenden devam et.` : `${dg.h} = ${esNH(z.v)}. Şimdi: <span class="es-ifade">${esHTML(z.kok, z.vur)}</span>` });   // 3. seviyeden sonra ikinci adımın hesabı Ela'nın
    }
    const alt = [["sira", esSoldan(T)], ["kardes", esDeg(esAgac(T, { sag: true }))], ["parantez", esDeg(esAgac(T, { parsiz: true }))], ["us", esDeg(kok, { uscarp: true })]];
    const negli = T.some(x => x.t === "n" && x.v < 0);
    return { k: `sr${no}:${s}`, s, tur: "sira", adimOlabilir: adimlar.length > 0, satirSon: 1, adimlar: krNo(adimlar), alt: Object.fromEntries(alt),
      cevap: V, cevapYaz: String(V), cevapHTML: krTs(V, isr && V < 0),
      html: `<div class="bc-islem es-soru">${esHTML(kok)} = ${ksTamSoru}</div><p class="bc-tani-soru">${negli ? "Sırayı bul, hesapla, sonucu tuşlarla yaz. Eksiyse eksi tuşuna da bas." : "Sırayı bul, hesapla, sonucu tuşlarla yaz."}</p>`,
      ses: `${esSes(kok)}. Sonuç kaç?`,
      hata: v => {
        if (v === -V && V !== 0) return { h: "isaret", satir: 1, m: "Sayı doğru ama işaret yanlış. Eksi sayılarda işaret kuralına dikkat: çarpma ve bölmede aynı işaret artı, farklı işaret eksi." };
        for (const [h, x] of alt) if (x !== V && Number.isFinite(x) && Math.abs(x - v) < 1e-9) return SR_HATA[h];
        return { h: "hesap", satir: 1, m: "Sırayı merdivenden bul, sonra her adımı tek tek yaz ve dikkatle hesapla." };
      },
      son: () => {
        const z = Z.slice(1).map(x => esHTML(x.kok, x.vur));
        const not = Z.slice(1, -1).some(x => x.d > 0) ? "Önce parantezin içi, sonra merdivenden aşağı." : Z.some(x => x.hedef && x.hedef.k === "u") ? "Önce üs, sonra çarp-böl, en son topla-çıkar." : adimlar.some(a => a.satir === 3) ? "Kardeşler soldan sağa." : "Önce çarp-böl, sonra topla-çıkar.";
        return { html: `<div class="bc-satir es-zincir">${[esHTML(kok), ...z].join(' <span class="bc-op">=</span> ')}</div><p class="ek">${not}</p>`, ses: "" };
      } };
  }
  // Kesir çizgisi: üst ve alt ayrı hesaplanır, en son bölünür. Teşhis "cizgi": çizgi yokmuş gibi (yalnız yan yana sayılar bölünmüş)
  function srKesir(s, no, tamam) {
    const TU = esTok(s.ust), TA = esTok(s.alt), ku = esAgac(TU), ka = esAgac(TA), U = esDeg(ku), A = esDeg(ka);
    if (!tamam(U) || !tamam(A) || A === 0 || U % A !== 0 || !tamam(U / A)) return null;
    const tekrarYok = no >= 5, V = U / A, sonU = TU.filter(x => x.t === "n").pop().v, ilkA = TA.find(x => x.t === "n").v, duz = `${s.ust} / ${s.alt}`;
    const kesH = (u, a) => ksPd(u, a), soru = kesH(esHTML(ku), esHTML(ka)), negli = [...TU, ...TA].some(x => x.t === "n" && x.v < 0);
    const alt = [["cizgi", esDeger(duz)], ["sira", esSoldan(esTok(duz))]];
    const adimlar = [{ ad: "secim", s: "<b>1. adım:</b> Kesir çizgisi var. Önce ne yapılır?", satir: 4,
      sec: shuffle(ka.k === "n" ? [["Önce üstteki işlem, en son bölme", 1], [`Önce bölme: ${esNH(sonU)} ÷ ${esNH(ilkA)}`, 0]] : [["Üstteki ve alttaki işlemler, en son bölme", 1], [`Önce bölme: ${esNH(sonU)} ÷ ${esNH(ilkA)}`, 0], ["Önce üstteki işlem, sonra bölme, alttaki işlem en son", 0]]),
      ipucu: SR_IPUCU[4], sonra: tekrarYok ? "Doğru. Şimdi üstü, sonra altı sen hesapla, en son böl." : `Üst: ${esHTML(ku)} = ${esNH(U)}. Alt: ${ka.k === "n" ? esNH(A) : `${esHTML(ka)} = ${esNH(A)}`}. Şimdi: ${esNH(U)} ÷ ${esNH(A)}` }];
    return { k: `sr${no}:${s.ust}|${s.alt}`, s, tur: "cizgi", adimOlabilir: true, satirSon: 4, adimlar: krNo(adimlar), alt: Object.fromEntries(alt),
      cevap: V, cevapYaz: String(V), cevapHTML: krTs(V, V < 0),
      html: `<div class="bc-islem es-soru">${soru} = ${ksTamSoru}</div><p class="bc-tani-soru">${negli ? "Sırayı bul, hesapla, sonucu tuşlarla yaz. Eksiyse eksi tuşuna da bas." : "Sırayı bul, hesapla, sonucu tuşlarla yaz."}</p>`,
      ses: `Kesir çizgisinin üstünde ${esSes(ku)}, altında ${esSes(ka)}. Sonuç kaç?`,
      hata: v => {
        if (v === -V && V !== 0) return { h: "isaret", satir: 1, m: "Sayı doğru ama işaret yanlış. Bölmede aynı işaret artı, farklı işaret eksi." };
        for (const [h, x] of alt) if (x !== V && Number.isFinite(x) && Math.abs(x - v) < 1e-9) return SR_HATA[h];
        if (v === U || v === A) return { h: "cizgi", satir: 4, m: "Üstü ve altı buldun; şimdi en son bölmeyi yap." };
        return { h: "hesap", satir: 4, m: "Önce üstteki işlemi, sonra alttakini dikkatle hesapla, en son böl." };
      },
      son: () => ({ html: `<div class="bc-satir es-zincir">${soru} <span class="bc-op">=</span> ${kesH(esNH(U), esNH(A))} <span class="bc-op">=</span> ${esNH(U)} ÷ ${esNH(A)} <span class="bc-op">=</span> ${esNH(V)}</div><p class="ek">Önce üst, sonra alt, en son böl.</p>`, ses: "" }) };
  }
  // Kalıplar: f() → dizge; fark: bu soruda farklı çıkması gereken yanlış sıra (ayırt etme ölçülsün). Sayılar küçük (çarpım tablosu), sonuçlar ≤ 999.
  const R_ = bcRast, NG = v => `(-${v})`;
  const SR_K = {
    ac: { fark: "sira", f: () => `${R_(2, 15)} + ${R_(2, 9)} * ${R_(2, 9)}` },
    ec: { fark: "sira", f: () => { const b = R_(2, 6), c = R_(2, 6); return `${b * c + R_(1, 15)} - ${b} * ${c}`; } },
    ab: { fark: "sira", f: () => { const c = R_(2, 6); return `${R_(2, 15)} + ${c * R_(2, 9)} / ${c}`; } },
    eb: { fark: "sira", f: () => { const c = R_(2, 6), k = R_(2, 9); return `${k + R_(1, 15)} - ${c * k} / ${c}`; } },
    ace: { fark: "sira", f: () => { const a = R_(2, 12), b = R_(2, 6), c = R_(2, 6); return `${a} + ${b} * ${c} - ${R_(1, a + b * c - 1)}`; } },
    ce: { fark: null, f: () => { const a = R_(2, 9), b = R_(2, 9); return `${a} * ${b} - ${R_(1, a * b - 1)}`; } },
    ea: { fark: "kardes", f: () => { const a = R_(6, 20); return `${a} - ${R_(1, a - 1)} + ${R_(1, 9)}`; } },
    bc: { fark: "kardes", f: () => { const b = R_(2, 6); return `${b * R_(2, 9)} / ${b} * ${R_(2, 6)}`; } },
    ee: { fark: "kardes", f: () => { const a = R_(12, 30), b = R_(1, a - 2); return `${a} - ${b} - ${R_(1, a - b)}`; } },
    bb: { fark: "kardes", f: () => { const b = R_(2, 4), c = R_(2, 4); return `${b * c * R_(1, 6)} / ${b} / ${c}`; } },
    bca: { fark: "kardes", f: () => { const b = R_(2, 6); return `${b * R_(2, 9)} / ${b} * ${R_(2, 5)} + ${R_(1, 9)}`; } },
    eac: { fark: "kardes", f: () => { const a = R_(8, 20); return `${a} - ${R_(1, a - 1)} + ${R_(2, 6)} * ${R_(2, 6)}`; } },
    pac: { fark: "parantez", f: () => `(${R_(2, 9)} + ${R_(2, 9)}) * ${R_(2, 6)}` },
    cpe: { fark: "parantez", f: () => { const c = R_(1, 6); return `${R_(2, 6)} * (${c + R_(2, 8)} - ${c})`; } },
    pak: { fark: "parantez", f: () => { const a = R_(1, 6); return `(${a} + ${R_(1, 9 - a)})^2`; } },
    ak: { fark: "sira", f: () => `${R_(1, 9)} + ${R_(2, 9)}^2` },
    ck: { fark: "sira", f: () => `${R_(2, 5)} * ${R_(2, 5)}^${pick([2, 2, 3])}` },
    ncp: { fark: null, f: () => { const a = R_(2, 6), b = R_(2, 6); return `${NG(a)} * ${b} + ${R_(1, 20)}`; } },
    peb: { fark: "parantez", f: () => { const c = R_(2, 5), k = R_(2, 6), b = R_(1, 9); return `(${c * k + b} - ${b}) / ${c}`; } },
    apc: { fark: "parantez", f: () => { const d = R_(1, 6); return `${R_(2, 15)} + ${R_(2, 5)} * (${d + R_(2, 6)} - ${d})`; } },
    pkc: { fark: "parantez", f: () => { const a = R_(1, 4); return `(${a} + ${R_(1, 5 - a)})^2 - ${R_(2, 5)} * ${R_(2, 5)}`; } },
    kc: { fark: "sira", f: () => `${R_(3, 9)}^2 - ${R_(2, 6)} * ${R_(2, 6)}` },
    nnn: { fark: "sira", f: () => { const c = R_(2, 5); return `${NG(R_(1, 9))} + ${NG(c * R_(2, 6))} / ${NG(c)}`; } },
    enc: { fark: "sira", f: () => `${R_(2, 15)} - ${NG(R_(2, 6))} * ${R_(2, 6)}` },
    pca: { fark: "parantez", f: () => { const b = R_(2, 9); return `(${b + R_(1, 9)} - ${b}) * ${R_(2, 6)} + ${R_(1, 9)}`; } },
    f1: { fark: "cizgi", f: () => { const c = R_(2, 4), d = R_(2, 3), k = R_(1, 4), a = R_(1, c * d * k - 1); return { ust: `${a} + ${c * d * k - a}`, alt: `${c} * ${d}` }; } },
    f2: { fark: "cizgi", f: () => { const d = R_(1, 6), q = R_(2, 6), k = R_(1, 5), a = R_(2, 6); return { ust: `${a} * ${k * q}`, alt: `${q + d} - ${d}` }; } },
    f3: { fark: "cizgi", f: () => { const a = R_(2, 6), c = pick([2, 3, 4, 5]), r = (a * a) % c, b = r + c * R_(0, 2); return b < 1 || b >= a * a ? null : { ust: `${a}^2 - ${b}`, alt: `${c}` }; } }
  };
  const SR_SEV = { 1: { asil: ["ac", "ec", "ab", "eb", "ace"], obur: ["ce", "ea"] }, 2: { asil: ["bc", "ea", "ee", "bb", "bca", "eac"], obur: ["ac", "eb"] },
    3: { asil: ["pac", "cpe", "pak", "ak", "ck", "ncp", "peb"], obur: ["ac", "ea"] }, 4: { asil: ["apc", "pkc", "kc", "pca"], obur: ["nnn", "enc"] }, 5: { asil: ["f1", "f2", "f3"], obur: ["apc", "pkc", "kc", "pca", "nnn"] } };
  function srUret(ad, no) {
    const K = SR_K[ad];
    for (let d = 0; d < 60; d++) {
      const s = K.f(); if (!s) continue;
      const q = srSoru(s, no); if (!q) continue;
      if (K.fark && !(Number.isFinite(q.alt[K.fark]) && q.alt[K.fark] !== q.cevap)) continue;   // yanlış sıra aynı sonucu veriyorsa ayırt etmez
      return { ...q, kalip: ad };
    }
    return null;
  }
  function srTurUret(no, k) {
    const yasak = new Set(k.son), l = [], al = new Set(), P = SR_SEV[no];
    const ekle = (ad, asil, ser) => { for (let d = 0; d < 30; d++) { const q = srUret(ad, no); if (q && !al.has(q.k) && (ser || !yasak.has(q.k))) { al.add(q.k); l.push({ ...q, asil }); return true; } } return false; };
    const asil = [...shuffle(P.asil.slice()), ...shuffle(P.asil.slice()), ...shuffle(P.asil.slice())].slice(0, 6);   // her kalıp en az bir kez, 6 asıl soru
    asil.forEach(a => ekle(a, true) || ekle(a, true, true));
    shuffle(P.obur.slice()).slice(0, 2).forEach(a => ekle(a, false) || ekle(a, false, true));
    while (l.length < BC_TUR) ekle(pick(P.asil), true, true);
    const L = shuffle(l.slice(0, BC_TUR)), i0 = L.findIndex(q => q.asil); if (i0 > 0) [L[0], L[i0]] = [L[i0], L[0]];   // ilk soru seviyenin asıl türünden
    return L;
  }
  const BC_ANLAT_SIRA = {
    1: () => [
      { s: "Merhaba, ben Pisi! Bir işlemde birden çok işlem olabilir. Herkes aynı cevabı bulsun diye bir <mark>sıra</mark> var.", satir: 1, g: bcBuyukYaz("2 + 3 · 4") },
      { s: "Sırayı bir merdiven gibi düşün, yukarıdan aşağı ineriz: <mark>üs, parantez, çarp-böl, topla-çıkar</mark>.", satir: 1, g: bcBuyukYaz("üs → parantez → · ÷ → + −") },
      { s: "İki artı üç çarpı dört: çarpma, toplamadan önce gelir. <mark>Önce üç çarpı dört</mark>, on iki.", satir: 1, g: pdEs(`2 + <mark>3 · 4</mark>`, "2 + 12") },
      { s: "Sonra iki artı on iki, <mark>on dört</mark>. Merdiveni atlayıp önce iki artı üçü yapsaydık yirmi bulurduk: yanlış!", satir: 1, g: pdEs("2 + 12", "14") },
      { s: "Toplama ile çıkarma yan yanaysa <mark>soldan başla</mark>. Ayrıntısı ikinci seviyede.", satir: 3, g: pdEs(`<mark>10 − 6</mark> + 2`, "4 + 2", "6") },
      { s: "Her soruda önce <mark>sıradaki işlemi</mark> seçeceksin, sonra hesaplayacaksın. Kart hep yanında.", satir: 1, g: bcBuyukYaz("1 → 2 → 3") }],
    2: () => [
      { s: "Çarpma ile bölme <mark>kardeştir</mark>. Toplama ile çıkarma da kardeştir.", satir: 3, g: bcBuyukYaz("· ÷ &nbsp;&nbsp;&nbsp; + −") },
      { s: "Kardeşler yan yana gelince <mark>soldan sağa</mark> gideriz, yazıyı okur gibi.", satir: 3, g: bcBuyukYaz("20 ÷ 4 · 5") },
      { s: "Yirmi bölü dört, beş. Beş çarpı beş, <mark>yirmi beş</mark>. Önce çarpsaydık yirmi bölü yirmi, bir bulurduk: yanlış!", satir: 3, g: pdEs(`<mark>20 ÷ 4</mark> · 5`, "5 · 5", "25") },
      { s: "On eksi altı artı iki: önce <mark>on eksi altı</mark>, dört. Sonra dört artı iki, altı.", satir: 3, g: pdEs(`<mark>10 − 6</mark> + 2`, "4 + 2", "6") }],
    3: () => [
      { s: "Parantez <mark>“bunu önce yap”</mark> demektir.", satir: 2, g: bcBuyukYaz("(4 + 1) · 2") },
      { s: "Önce parantezin içi: dört artı bir, beş. Sonra beş çarpı iki, <mark>on</mark>.", satir: 2, g: pdEs(`(<mark>4 + 1</mark>) · 2`, "5 · 2", "10") },
      { s: "Parantezin üssü varsa <mark>önce içi, sonra kuvvet</mark>: iki artı bir, üç. Üç üssü iki, dokuz.", satir: 2, g: pdEs(`(2 + 1)${US(2)}`, `3${US(2)}`, "9") },
      { s: "Parantez yoksa <mark>üs yalnız hemen önündeki sayıya aittir</mark>: önce bir üssü iki, bir. Sonra iki artı bir, üç.", satir: 1, g: pdEs(`2 + 1${US(2)}`, "2 + 1", "3") },
      { s: "Eksi üç gibi parantezler yalnız <mark>sayının işaretini</mark> gösterir. İçinde işlem yoksa önce yapılacak bir şey yok.", satir: 2, g: bcBuyukYaz(`${esNH(-3)} · 2 + 5`) }],
    4: () => [
      { s: "Bu seviyede her şey karışık. Her adımda merdivene bak, <mark>tek işlem</mark> yap, ifadeyi yeniden yaz.", satir: 1, g: pdEs(`3 + 2 · (<mark>7 − 4</mark>)`, `3 + <mark>2 · 3</mark>`, "3 + 6", "9") },
      { s: "Bu seviyede ikinci adımın hesabını <mark>sen yapacaksın</mark>. Pisi yalnız sıranın doğru olduğunu söyler.", satir: 1, g: bcBuyukYaz("1 → 2 → 3") },
      { s: "Eksi sayılar da gelecek. Çarpma ve bölmede işaret kuralını unutma. Sonuç eksiyse <mark>eksi tuşuna</mark> bas.", satir: 1, g: bcBuyukYaz(`${esNH(-1)} + ${esNH(-15)} ÷ ${esNH(-3)}`) }],
    5: () => [
      { s: "Son seviye: <mark>kesir çizgisi</mark>. Kesir çizgisi, üstü ve altı <mark>ayrı parantezlere</mark> almak gibidir.", satir: 4, g: bcBuyukYaz(ksPd("3 + 9", "2 · 3")) },
      { s: "Önce üst: üç artı dokuz, on iki. Sonra alt: iki çarpı üç, altı. <mark>En son böl</mark>: iki.", satir: 4, g: pdEs(ksPd("3 + 9", "2 · 3"), ksPd("12", "6"), "2") },
      { s: "Çizgiyi görünce hemen bölme! Önce <mark>üstü ve altı</mark> bitir. Arada karışık sorular da gelecek.", satir: 4, g: bcBuyukYaz(ksPd("3 + 9", "2 · 3")) }]
  };
  function bcAnlat(root, si, sonra) {
    bcYer(si);
    const sv = BC_SEV[si], adimlar = BC_ANLAT[sv.no](); let i = 0, kosu = 0;
    KAYIT.olay("beceri-anlat", { seviye: sv.no });
    root.innerHTML = `<div class="stage bc-stage bc-anlat"><div class="kicker">${esc(botAd())} anlatıyor · ${sv.no}. seviye: ${esc(sv.ad)}</div>
      <div class="bc-govde"><div class="bc-sol"><div class="bc-anlat-gorsel"></div><div class="robot-der"><div class="rd-mask" aria-hidden="true">${S.ders.bot.svg || ""}</div><div class="rd-balon"><b class="rd-ad">${esc(botAd())}</b><div class="rd-metin bc-anlat-metin" aria-live="polite"></div></div></div>
        <div class="bc-anlat-nokta">${adimlar.map((_, j) => `<span data-an="${j}"></span>`).join("")}</div>
        <div class="row"><button class="btn primary" data-an-tur hidden>Tura başla</button><button class="btn ghost" data-an-tekrar>↺ Baştan dinle</button><button class="btn ghost" data-an-atla>Atla, tura başla</button></div></div>${bcKartHTML(sv, true)}</div></div>`;
    const goster = () => {
      const a = adimlar[i], c = ++kosu;
      if (a.g) $(".bc-anlat-gorsel", root).innerHTML = a.g;
      $(".bc-anlat-metin", root).innerHTML = a.s;
      $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === a.satir));
      $$("[data-an]", root).forEach((x, j) => x.className = j < i ? "gecti" : j === i ? "su" : "");
      bcYuruBaslat(root);
      SES.konus(balonOku(a.s), { bitti: () => { if (c !== kosu) return; if (i < adimlar.length - 1) { i++; setTimeout(() => { if (c === kosu) goster(); }, 450); } else bitti(); } });
    };
    const bitti = () => { const k = bcKayit.get(); k.anlat = { ...(k.anlat || {}), [sv.no]: true }; bcKayit.set(k); $("[data-an-tur]", root).hidden = false; $("[data-an-atla]", root).hidden = true; $$("[data-an]", root).forEach(x => x.className = "gecti"); };
    $("[data-an-tur]", root).onclick = () => { kosu++; SES.dur(); sonra(); };
    $("[data-an-atla]", root).onclick = () => { kosu++; SES.dur(); const k = bcKayit.get(); k.anlat = { ...(k.anlat || {}), [sv.no]: true }; bcKayit.set(k); sonra(); };
    $("[data-an-tekrar]", root).onclick = () => { SES.dur(); i = 0; $("[data-an-tur]", root).hidden = true; $("[data-an-atla]", root).hidden = false; goster(); };
    goster();
  }
  // Menüde becerinin seviyeleri (beceri açıkken; Kemal, 6 Aralık 2026: Ela nerede olduğunu görsün). acik: ilk seviye, önceki geçildiyse ya da turu varsa
  const bsevAcik = (SEV, k, i) => i === 0 || !!(k.sev[SEV[i - 1].no] || {}).gecti || !!((k.sev[SEV[i].no] || {}).turlar || []).length;
  const sevAltHTML = (SEV, k, su, at) => `<div class="yan-alt" role="group" aria-label="Seviyeler">${SEV.map((sv, i) => { const s = k.sev[sv.no] || {}, ac = bsevAcik(SEV, k, i);
    return `<button class="topic alt" data-${at}="${i}" ${ac ? "" : "disabled"} aria-current="${su === i}"><span class="num">${svNo(sv)}</span><span class="t-ad">${esc(sv.ad)}</span>${!ac ? '<span class="soon">kilitli</span>' : s.gecti ? '<span class="tik tik-tamam" title="Geçti">✓</span>' : (s.turlar || []).length ? '<span class="tik tik-yarim" title="Başladı"></span>' : ""}</button>`; }).join("")}</div>`;
  const bcYer = si => { if (S.bcSev !== si) { S.bcSev = si; renderNav(); } };
  const dtYerSev = si => { if (S.dtSev !== si) { S.dtSev = si; renderNav(); } };
  // Beceri durumu (menü ve Veli Paneli): tamam = son seviye geçildi; tekrar zamanı: Ara Durak gibi 3 → 10 → 30 gün (başarısızsa 2 gün)
  // tamam: son seviye geçildi (toplama; seviyeler sırayla açılır). isaret'te hepsi: taşınan "Sayıyı tanı" kaydı son seviyede, ilk seviye boş kalabilir
  const bcTamam = (k, id) => { const t = bcTanim(id || (S.bc && S.bc.id)); return t.tamamHepsi ? t.sev.every(sv => !!(k.sev[sv.no] || {}).gecti) : !!(k.sev[t.sev[t.sev.length - 1].no] || {}).gecti; };
  const bcZaman = (k, id) => bcTamam(k, id) && k.tekrar && Date.now() >= k.tekrar.sonraki;
  const bcMenuDurum = id => { id = id || (S.bc && S.bc.id); const k = bcKayit.get(id); return { tamam: bcTamam(k, id), zaman: bcZaman(k, id), basladi: Object.values(k.sev).some(s => (s.turlar || []).length) }; };
  // Beceri ↔ İzle (6 Aralık 2026): ders.json beceri.izle = {konu, seviye: {no: [bölüm sıraları]}}. Seviyenin bölümleri "▶ Önce izle"de,
  // seviyeye ilk girişte (Pisi anlatıyor yerine) ve "Önce birlikte bakalım"da (iki örneğin adım adım çözümü yerine) oynar: önce bölüm, sonra
  // bölümün sorusu (Hızlı Tekrar gibi; Öğren ilerlemesine yazmaz). neden: "once" | "ilk" | "birlikte". Kayıt beceri-izle.
  const bcIzleL = sv => { const z = S.bc && S.bc.izle, l = z && z.seviye && z.seviye[sv.no]; return l && l.length ? l : null; };
  const bcIslem = sv => !sv.tani && !sv.kelime && !sv.uzak && !sv.genel;   // toplama/çıkarma seviyesi ("Önce birlikte bakalım" yalnız bunlarda)
  const bcYardim = (root, si) => bcIzleL(BC_SEV[si]) ? bcIzle(root, si, "birlikte", () => bcTur(root, si)) : bcIslem(BC_SEV[si]) ? bcBirlikte(root, si) : bcAnlat(root, si, () => bcTur(root, si));
  function bcIzle(root, si, neden, sonra) {
    bcYer(si);
    const sv = BC_SEV[si], L = bcIzleL(sv), konu = S.bc.izle.konu, d = (S.cache && S.cache[konu]) || { giris: "" };
    const giris = neden === "birlikte" ? "Bu seviye biraz zorladı, sorun değil. Kısa animasyonu birlikte izleyelim; sonra yeniden deneriz."
      : neden === "ilk" ? "Yeni seviye! Önce kısa animasyonu izle, sonunda bir soru var. Sonra tura başlarız." : "Kısa animasyonu izle, sonunda bir soru var. Sonra tura başlarız.";
    root.innerHTML = `<div class="stage bc-stage bc-izle"><div class="kicker">${esc(botAd())} gösteriyor · ${sv.no}. seviye: ${esc(sv.ad)}<span class="bc-iz-say"></span><span class="bc-iz-bas"></span></div>
      ${robotDer(giris, "kucuk")}<div id="bcIz"></div><div class="izt-geri" aria-live="polite"></div>
      <div class="row"><button class="btn primary" data-bi-ileri hidden></button><button class="btn ghost" data-bi-ornek hidden>Bir örneği adım adım çöz</button>
        <button class="btn ghost" data-bi-atla>${neden === "birlikte" ? "Atla, tur başlat" : "Atla, tura başla"}</button><button class="btn ghost" data-bi-ana>Seviyelere dön</button></div></div>`;
    const box = $("#bcIz", root), ileri = $("[data-bi-ileri]", root), basY = $(".bc-iz-bas", root);
    const anlatildi = () => { const k = bcKayit.get(); if (!(k.anlat || {})[sv.no]) { k.anlat = { ...(k.anlat || {}), [sv.no]: true }; bcKayit.set(k); } };
    const cik = fn => () => { SES.dur(); fn(); };
    $("[data-bi-atla]", root).onclick = cik(() => { anlatildi(); sonra(); });
    $("[data-bi-ana]", root).onclick = cik(() => bcAna(root));
    $("[data-bi-ornek]", root).onclick = cik(() => bcBirlikte(root, si));
    const bitis = () => {
      anlatildi(); $("[data-bi-atla]", root).hidden = true;
      ileri.textContent = neden === "birlikte" ? "Şimdi sen dene: tur başlat" : "Tura başla"; ileri.hidden = false; ileri.onclick = cik(sonra);
      if (neden === "birlikte") $("[data-bi-ornek]", root).hidden = false;
    };
    function bolum(j) {
      if (j >= L.length) return bitis();
      const t0 = simdi(); ileri.hidden = true; $(".bc-iz-say", root).textContent = L.length > 1 ? ` · Bölüm ${j + 1} / ${L.length}` : "";
      izleOynat(box, konu, d, L[j], { oto: true, tekrar: true, basYer: basY,
        onDone: bitis,   // animasyon verisi gelmezse
        onCevap: r => {
          KAYIT.olay("beceri-izle", { seviye: sv.no, neden, kaynakKonu: konu, izBolum: L[j] + 1, sonuc: r, sureSn: Math.round((simdi() - t0) / 1000) });
          if (j + 1 >= L.length) return bitis();
          ileri.textContent = "Sonraki bölüm"; ileri.hidden = false; ileri.onclick = () => { ileri.hidden = true; bolum(j + 1); };
        } });
    }
    bolum(0);
  }
  // "Önce birlikte bakalım" (animasyonu olmayan seviyede; animasyonlu seviyede İzle'den sonra "Bir örneği adım adım çöz"): Pisi iki örneği adım adım çözer
  function bcBirlikte(root, si) {
    bcYer(si);
    const sv = BC_SEV[si], ornekler = bcTurUret(sv.no, { son: [] }).slice(0, 2);
    KAYIT.olay("beceri-birlikte", { seviye: sv.no });
    const coz = p => { const c = bcCoz(p), b = bcBuyuk(c), A = [];
      if (p.op === "-") A.push({ metin: "Çıkarmayı toplamaya çevir: çıkarmadan sonraki sayının işaretini değiştir.", islem: `${bcYaz(p, false)} = ${bcCevYaz(p, false)}` });
      A.push({ metin: `İşaretlere bak: ${bcDuz(c.x, { isaretli: true })} ve ${bcDuz(c.y, { isaretli: true })}. ${c.ayni ? "Aynı: topla." : "Farklı: işaretsiz bak, büyükten küçüğü çıkar."}`,
        islem: c.ayni ? `${Math.abs(c.x)} + ${Math.abs(c.y)} = ${Math.abs(c.r)}` : `${Math.max(Math.abs(c.x), Math.abs(c.y))} − ${Math.min(Math.abs(c.x), Math.abs(c.y))} = ${Math.abs(c.r)}` });
      A.push({ metin: c.r === 0 ? "Sonuç 0; sıfırın işareti yok." : c.ayni ? `İşareti koru: ${c.x < 0 ? "eksi" : "artı"}.` : `Büyük olan ${bcDuz(b)}; onun işaretini koy.`, islem: `${bcYaz(p, false)} = ${sayiYaz(c.r)}`,
        sayiDogrusu: { min: Math.min(-3, c.x - 1, c.r - 1), max: Math.max(3, c.x + 1, c.r + 1), isaretler: [{ x: c.x, etiket: "Başla", renk: "#8a94a6" }, { x: c.r, renk: "#1f9e85" }], oklar: [{ bas: c.x, son: c.r, etiket: `${sayiYaz(c.y, true)} → ${c.y < 0 ? "sola" : "sağa"}`, renk: c.y < 0 ? "#2364c7" : "#d9480f" }] } });
      return { baslik: "Birlikte çözelim", problem: `${bcYaz(p, false)} = ?`, adimlar: A, sonuc: `Cevap: ${sayiYaz(c.r)}` }; };
    let i = 0;
    const ciz = () => {
      root.innerHTML = `<div class="stage"><div class="kicker">Beceri Atölyesi · ${sv.no}. seviye · Birlikte bakalım (${i + 1} / 2)</div>${robotDer(i === 0 ? "Bu seviye biraz zorladı, sorun değil. İki soruyu birlikte, kartla adım adım çözelim." : "Bir tane daha. Kartın hangi satırını kullandığımıza dikkat et.")}
        <div class="bc-govde"><div id="bcCoz"></div>${bcKartHTML(sv, true)}</div><div class="row bc-birlikte-son" hidden><button class="btn primary" data-bb-ileri>${i === 0 ? "Sonraki örnek" : "Şimdi sen dene: tur başlat"}</button><button class="btn ghost" data-bb-ana>Seviyelere dön</button></div></div>`;
      runCozum($("#bcCoz", root), coz(ornekler[i]), {}, () => { $(".bc-birlikte-son", root).hidden = false; });
      $("[data-bb-ileri]", root).onclick = () => { if (i === 0) { i = 1; ciz(); } else bcTur(root, si); };
      $("[data-bb-ana]", root).onclick = () => bcAna(root);
    };
    ciz();
  }

  function bcTur(root, si) {
    bcYer(si);
    const sv = BC_SEV[si], k0 = bcKayit.get(), liste = sv.tani ? bcTaniUret() : sv.kelime ? dtTaniUret() : sv.uzak ? uzTurUret(sv.no, k0) : sv.genel === "tablo" ? tbTurUret(sv.no, k0) : sv.genel === "carpma" ? cpTurUret(sv.no, k0) : sv.genel === "kesir" ? ksTurUret(sv.no, k0) : sv.genel === "karsi" ? kaTurUret(sv.no, k0) : sv.genel === "payda" ? pdTurUret(sv.no, k0) : sv.genel === "kural" || sv.genel === "kuralb" ? krTurUret(sv.no, k0, sv.genel) : sv.genel === "us" ? usTurUret(sv.no, k0) : sv.genel === "sira" ? srTurUret(sv.no, k0) : bcTurUret(sv.no, k0);
    const st = { i: 0, sonuc: [], t0: simdi() };
    KAYIT.olay("beceri-basla", { seviye: sv.no });
    const ciz = () => {
      if (sv.tani) return taniCiz();
      if (sv.kelime) return kelimeCiz();
      if (sv.uzak) return uzakCiz();
      if (sv.genel) return genelCiz();
      const p = liste[st.i], c = bcCoz(p), k = bcKayit.get(), ad = bcAdimDurum(k, sv.no);
      const q = { tries: 0, bitti: false, t: simdi(), hata: [], cevirDogru: false, temizle: false };
      root.innerHTML = `<div class="stage bc-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">Beceri Atölyesi · ${sv.no}. seviye: ${esc(sv.ad)}</div>
        <div class="bc-govde"><div class="bc-sol">
          <div class="bc-islem" aria-label="İşlem">${bcYaz(p)} = <span class="bc-soru">?</span></div>
          <div class="bc-donusum">${bcSatir1(p)}</div>
          <div class="bc-adimlar"></div>
          <div class="bc-yaz" hidden><p class="ek bc-yaz-not">${ad.acik ? "Şimdi hesapla ve cevabını yaz." : "Kurala bak, hesapla ve cevabını yaz."}</p>${keypadHTML({})}</div>
          <div class="fb" hidden aria-live="polite"></div>
          <div class="bc-alt"></div>
          <div class="row bc-ileri" hidden><button class="btn primary" data-bc-ileri>${st.i === liste.length - 1 ? "Turu bitir" : "Sonraki soru"}</button></div>
        </div>${bcKartHTML(sv, true)}</div>
        <div class="row"><button class="btn ghost" data-bc-bitir>Seviyelere dön</button></div></div>`;
      const adimKutu = $(".bc-adimlar", root), yaz = $(".bc-yaz", root), fb = $(".fb", root), txt = $(".kp-txt", root), ekran = $(".kp-ekran", root);
      const yak = n => { $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n)); };
      const yazAc = () => { yaz.hidden = false; ekran.focus({ preventScroll: true }); yaz.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
      // Adım adımı: kademeli (ad.acik). Çıkarmada önce "çevir", sonra "işaretler aynı mı?"
      const adimlar = [];
      if (ad.acik) {
        if (p.op === "-") {
          // yanlış seçenek = tipik hata: ikinci sayının işaretini çevirmeden toplamak (7 − (−2) → 7 + (−2))
          adimlar.push({ s: `<b>1. adım:</b> Çıkarmayı toplamaya çevir. Hangisi doğru?`, sec: shuffle([[`${bcKap(c.x)} ${bcOp("+")} ${bcKap(c.y, { acik: true })}`, 1], [`${bcKap(p.a)} ${bcOp("+")} ${bcKap(p.b, { acik: true })}`, 0]]), satir: 1,
            ipucu: "Çıkarmadan sonraki sayının işaretini değiştir: eksi ise artı, artı ise eksi olur.", sonra: `Doğru: ${bcCevYaz(p)}` });
        }
        adimlar.push({ s: `<b>${p.op === "-" ? "2" : "1"}. adım:</b> İşaretlere bak: ${bcSay(c.x, { isaretli: true })} ve ${bcSay(c.y, { isaretli: true })}. Aynı mı, farklı mı?`,
          sec: [["Aynı → topla", c.ayni ? 1 : 0], ["Farklı → çıkar", c.ayni ? 0 : 1]], satir: c.ayni ? 2 : 3,
          ipucu: `Birinci sayı ${c.x < 0 ? "eksi" : "artı"}, ikinci sayı ${c.y < 0 ? "eksi" : "artı"}.`,
          sonra: !c.ayni && c.r === 0 ? `Farklı işaret ve işaretsiz bakınca ikisi de ${Math.abs(c.x)}. ${Math.abs(c.x)} − ${Math.abs(c.y)} = 0. Sıfırın işareti yok.` : c.ayni ? `Aynı işaret: ${Math.abs(c.x)} + ${Math.abs(c.y)}, işaret ${c.x < 0 ? "eksi" : "artı"}.` : `Farklı işaret: işaretsiz bakınca büyük olan ${Math.abs(bcBuyuk(c))}, yani ${bcDuz(bcBuyuk(c))}. ${Math.max(Math.abs(c.x), Math.abs(c.y))} − ${Math.min(Math.abs(c.x), Math.abs(c.y))}, işaret ${bcBuyuk(c) < 0 ? "eksi" : "artı"}.` });
      }
      let ai = 0, adimHepsiIlk = true, donusumVar = false;
      const donusumEkle = () => { if (donusumVar || p.op !== "-") return; donusumVar = true; $$(".bc-satir", root).forEach(x => x.classList.remove("yeni")); $(".bc-donusum", root).insertAdjacentHTML("beforeend", bcSatir2(p)); };
      const adimCiz = () => {
        if (ai >= adimlar.length) { yazAc(); return; }
        const a = adimlar[ai]; let deneme = 0;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts">${a.sec.map(([t, d], j) => `<button class="opt" type="button" data-bd="${d}" data-j="${j}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false) SES.konus(balonOku(a.s).replace(/^\d\. adım:\s*/, ""));   // adım sorusu sesli (Veli Paneli: kartları robot okusun)
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.bd === "1") {
            $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right");
            geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`; yak(a.satir);
            if (a.satir === 1) donusumEkle();
            KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: a.satir === 1 ? "cevir" : "isaret", sonuc: deneme === 0 ? 1 : 2 });
            if (a.satir === 1 && deneme === 0) q.cevirDogru = true;
            ai++; setTimeout(adimCiz, 350); return;
          }
          deneme++; adimHepsiIlk = false; b.classList.add("wrong"); b.disabled = true; yak(a.satir);
          if (deneme >= 2) {   // iki şık var: ikinci yanlış olmaz, yine de koru
            $$(".opt", kutu).forEach(x => { x.disabled = true; if (x.dataset.bd === "1") x.classList.add("right"); });
            geri.hidden = false; geri.innerHTML = a.sonra; if (a.satir === 1) donusumEkle(); ai++; setTimeout(adimCiz, 600); return;
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${a.satir}. satırına bak.</b> ${a.ipucu}`;
          SES.konus(`Kartın ${a.satir}. satırına bak. ${a.ipucu}`);
        });
      };
      // Tuş takımı (wireMathQuestion'ın sadeleştirilmiş eşi: tek tam sayı)
      let buf = "";
      const yazCiz = () => { txt.textContent = buf.replace(/^-/, "−"); };
      const bitir = res => {
        q.bitti = true; buf = String(c.r); yazCiz(); ekran.classList.remove("yanlis"); ekran.classList.add(res === 0 ? "goster" : "dogru");
        $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true);
        $(".bc-soru", root).innerHTML = bcSay(c.r); $(".bc-soru", root).classList.add("tamam");
        const ovgu = res === 1 ? pick(["Doğru! Kuralı dikkatle uyguladın.", "Doğru! Acele etmeden düşündün.", "Doğru! Kartı iyi kullandın."]) : res === 2 ? pick(["Doğru! İpucunu iyi kullandın.", "Doğru! İkinci denemede buldun, pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(c.r)}</b>` : ""}</div>`;
        donusumEkle();
        $(".bc-alt", root).innerHTML = bcDogru(p); bcYuruBaslat(root);
        if (res > 0) SES.konus(ovgu);
        const sure = Math.round((simdi() - q.t) / 1000);
        st.sonuc[st.i] = { r: res, h: q.hata[0] || null, adim: adimlar.length ? (adimHepsiIlk ? 1 : 0) : null };
        KAYIT.olay("beceri-soru", { seviye: sv.no, soru: bcYaz(p, false), cevap: c.r, sonuc: res, hata: q.hata.length ? q.hata.join(",") : undefined, adimli: !!adimlar.length, sureSn: sure });
        // kademeli adım sayaçları
        const kk = bcKayit.get(), a2 = bcAdimDurum(kk, sv.no);
        if (adimlar.length) { a2.son = [...a2.son, adimHepsiIlk && res === 1 ? 1 : 0].slice(-BC_ADIM_KAPAN); if (a2.son.length >= BC_ADIM_KAPAN && a2.son.every(x => x === 1)) { a2.acik = false; a2.nson = []; st.adimKapandi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "kapandi" }); } }
        else { a2.nson = [...a2.nson, res === 1 ? 1 : 0].slice(-BC_ADIM_PENCERE); if (a2.nson.filter(x => x === 0).length >= BC_ADIM_HATA) { a2.acik = true; a2.son = []; a2.nson = []; st.adimAcildi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "acildi" }); } }
        kk.adim[sv.no] = a2; kk.son = [...kk.son, bcAnahtar(p)].slice(-24); bcKayit.set(kk);
        const ileri = $(".bc-ileri", root); ileri.hidden = false;
        if (st.adimKapandi && !st.adimNot) { st.adimNot = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Harika! Adımları art arda doğru seçtin. Artık adımları sormuyorum, kuralı kafandan uygula. Kart hep yanında.")}</div>`); }
        if (st.adimAcildi && !st.adimNot2) { st.adimNot2 = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Birkaç soruda zorlandın. Adımları yeniden birlikte yapalım, sonra yine kendin yaparsın.")}</div>`); }
        $("[data-bc-ileri]", root).focus({ preventScroll: true });
      };
      const kontrol = () => {
        if (q.bitti) return;
        if (!buf || buf === "-") { fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; }
        const v = parseInt(buf, 10);
        if (v === c.r) return bitir(q.tries === 0 ? 1 : 2);
        const h = bcHata(p, v, q.cevirDogru), ip = bcIpucu(p, h); q.hata.push(h); q.tries++;
        ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); yak(ip.satir);
        if (q.tries >= 2) return bitir(0);
        fb.hidden = false; fb.className = "fb hint";
        fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(ip.m)}</div><div class="ek">Kartta yanan satıra bak, sonra yeniden yaz.</div>`;
        SES.konus(ip.m);
        q.temizle = true;   // yanlış cevap ekranda kalır; ilk yeni tuşta silinir (süreyle silinmez: hızlı yazanın tuşu kaybolmasın)
      };
      const bas = t => {
        if (q.bitti) return;
        if (t === "ok") return kontrol();
        if (q.temizle) { q.temizle = false; buf = ""; }
        if (t === "sil") buf = buf.slice(0, -1);
        else if (t === "−" || t === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
        else if (/^\d$/.test(t) && buf.replace("-", "").length < 3) buf = (buf === "0" ? "" : buf === "-0" ? "-" : buf) + t;
        ekran.classList.remove("yanlis"); yazCiz();
      };
      $$(".kp-k[data-k=',']", root).forEach(b => b.remove());   // tam sayı: virgül tuşu yok
      $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) bas(b.dataset.k); });
      ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil" }[e.key] || e.key; if (/^[\d\-−]$/.test(m) || m === "ok" || m === "sil") { e.preventDefault(); bas(m); } });
      ekran.addEventListener("click", () => ekran.focus());
      $("[data-bc-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); };
      $("[data-bc-bitir]", root).onclick = () => { SES.dur(); bcAna(root); };
      adimCiz();
    };
    // Genel soru akışı (Çarpım tablosu, Çarpma ve bölmede işaret; 7 Aralık 2026): soru gösterimi → kademeli adımlar (seçmeli) → tuş takımı → teşhisli ipucu.
    // Kademeli: art arda 6 soruda adımlar ve cevap ilk seferde → adımlar kapanır; kapalıyken adım olabilecek son 4 sorunun 2'si yanlışsa açılır.
    const genelCiz = () => {
      const q = liste[st.i], ad = bcAdimDurum(bcKayit.get(), sv.no), t0 = simdi();
      const adimlar = ad.acik ? q.adimlar : [], adimVar = adimlar.length > 0;
      let tries = 0, bitti = false, adimIlk = true, hata = [], buf = "", temizle = false;
      // Kesir cevabı (Kesir parçaları becerisi): q.kesir "pd" (pay, payda) ya da "tpd" (tam, pay, payda) kutuları; "↓ Paydaya geç" tuşu ya da kutuya dokunarak geçilir
      const KM = q.kesir, KS = KM === "tpd" ? ["t", "p", "d"] : ["p", "d"], KAD = { t: "tam kısım", p: "pay", d: "payda" };
      // q.isaretli (Payda kapısı 4. seviye): kutuların önünde işaret; virgül tuşunun yerinde "−" (dokununca eksi olur/kalkar), işaretsizken soluk "+"
      let kb = { t: "", p: "", d: "", s: "" }, akt = KS[0], sonV = null;
      // Seçmeli cevap (Sağdaki büyüktür): q.secim [[etiket, değer, alt yazı?]] ya da q.sira {ogeler, hedef} (sırayla dokun); tuş takımı yok
      const SEC = !!(q.secim || q.sira); let sira = [];
      root.innerHTML = `<div class="stage bc-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">Beceri Atölyesi · ${sv.no}. seviye: ${esc(sv.ad)}</div>
        <div class="bc-govde"><div class="bc-sol">${q.html}
          <div class="bc-adimlar"></div>
          <div class="bc-yaz" hidden>${SEC ? `<p class="ek bc-yaz-not">${q.sira ? (adimVar ? "Şimdi bütün sayılara sırayla dokun." : "Kurala bak, sayılara sırayla dokun.") : adimVar ? "Şimdi cevabını seç." : "Kurala bak ve cevabını seç."}</p>${q.sira
            ? `<div class="ka-sira-hedef" aria-live="polite"></div><div class="opts ka-sira-opts">${q.sira.ogeler.map((x, i) => `<button class="opt ka-ogesi" type="button" data-si="${i}">${x.h}</button>`).join("")}</div><div class="row"><button class="btn ghost small" type="button" data-sgeri>↶ Geri al</button></div>`
            : `<div class="opts bc-son-opts${q.tur === "sembol" ? " ka-sembol" : ""}">${q.secim.map(([t, v, alt]) => `<button class="opt" type="button" data-sv="${v}">${t}${alt ? `<small>${alt}</small>` : ""}</button>`).join("")}</div>`}`
            : `<p class="ek bc-yaz-not">${adimVar ? "Şimdi hesapla ve cevabını yaz." : q.adimOlabilir && !ad.acik ? "Kurala bak, hesapla ve cevabını yaz." : "Cevabını tuşlarla yaz."}</p>${keypadHTML({})}`}</div>
          <div class="fb" hidden aria-live="polite"></div><div class="bc-alt"></div>
          <div class="row bc-ileri" hidden><button class="btn primary" data-bc-ileri>${st.i === liste.length - 1 ? "Turu bitir" : "Sonraki soru"}</button></div>
        </div>${bcKartHTML(sv, true)}</div><div class="row"><button class="btn ghost" data-bc-bitir>Seviyelere dön</button></div></div>`;
      const adimKutu = $(".bc-adimlar", root), yaz = $(".bc-yaz", root), fb = $(".fb", root), txt = $(".kp-txt", root), ekran = $(".kp-ekran", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const yazAc = () => { yaz.hidden = false; if (ekran) ekran.focus({ preventScroll: true }); yaz.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
      if (ayar().kartOku !== false) SES.konus(q.ses);
      let ai = 0;
      // Sayı doğrusunda yerleştirme adımı (a.nokta = {sayilar, min, max}): Ela sayılara sırayla dokunur; bir sayıda iki yanlışta yeri yanıp söner
      const noktaAdim = a => {
        const N = a.nokta, yerli = []; let j = 0, yj = 0, gosterildi = false;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><p class="ka-yer-soru"></p><div class="ka-yer"></div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, yer = $(".ka-yer", kutu), soru = $(".ka-yer-soru", kutu), geri = $(".bc-adim-geri", kutu);
        const renk = v => v < 0 ? "#2364c7" : v > 0 ? "#d9480f" : "#f2c14e";
        const ciz = (ipucu) => { yer.innerHTML = `<div class="sd-wrap">${sdHTML({ min: N.min, max: N.max, isaretler: yerli.map(v => ({ x: v, etiket: sayiYaz(v), renk: renk(v) })) }, j < N.sayilar.length)}</div>`;
          if (ipucu != null) { const h = $(`.sd-hit[data-x="${ipucu}"]`, yer); if (h) h.classList.add("bz-ipucu"); }
          soru.innerHTML = j < N.sayilar.length ? `${j ? "Şimdi" : "Önce"} ${bcSay(N.sayilar[j])} sayısına dokun.` : ""; };
        ciz();
        yer.addEventListener("click", e => {
          const h = e.target.closest(".sd-hit"); if (!h || bitti || j >= N.sayilar.length) return;
          const x = +h.dataset.x, hedef = N.sayilar[j];
          if (x === hedef) { yerli.push(hedef); j++; yj = 0; geri.hidden = true; ciz();
            if (j >= N.sayilar.length) { yak(a.satir); geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`;
              KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: a.ad, sonuc: gosterildi ? 0 : adimIlkY ? 1 : 2 }); if (gosterildi) hata.push(a.ad);
              ai++; setTimeout(adimCiz, 450); }
            return; }
          yj++; adimIlk = false; adimIlkY = false; yak(a.satir); yer.classList.add("shake"); setTimeout(() => yer.classList.remove("shake"), 400);
          const ip = hedef < 0 ? "Eksi sayılar 0'ın solunda: 0'dan sola doğru say." : hedef > 0 ? "Artı sayılar 0'ın sağında: 0'dan sağa doğru say." : "0 ortada: başlangıç noktası.";
          geri.hidden = false; geri.innerHTML = `<b>${yj >= 2 ? "Yanıp sönen yere dokun." : "Burası değil."}</b> ${ip}`; SES.konus(ip);
          if (yj >= 2) { gosterildi = true; ciz(hedef); }
        });
      };
      let adimIlkY = true;
      const adimCiz = () => {
        if (ai >= adimlar.length) return yazAc();
        const a = adimlar[ai]; let deneme = 0;
        if (a.nokta) return noktaAdim(a);
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts">${a.sec.map(([t, d]) => `<button class="opt" type="button" data-bd="${d}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false && ai > 0) SES.konus(a.ses || balonOku(a.s).replace(/^\d\. adım:\s*/, ""));   // a.ses: metinde kesir varsa (Payda kapısı)
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.bd === "1") {
            $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); yak(a.satir);
            geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`;
            KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: a.ad, sonuc: deneme === 0 ? 1 : 2 });
            ai++; setTimeout(adimCiz, 350); return;
          }
          deneme++; adimIlk = false; b.classList.add("wrong"); b.disabled = true; yak(a.satir);
          const kalan = $$(".opt:not(:disabled)", kutu);
          if (kalan.length === 1) {   // tek şık kaldı: doğrusu gösterilir
            kalan[0].classList.add("right"); kalan[0].disabled = true; geri.hidden = false; geri.innerHTML = `<b>${esc(a.ipucu)}</b> ${a.sonra}`; SES.konus(a.ipucu);
            KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: a.ad, sonuc: 0 }); hata.push(a.ad);
            ai++; setTimeout(adimCiz, 900); return;
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${a.satir}. satırına bak.</b> ${esc(a.ipucu)}`;
          SES.konus(`Kartın ${a.satir}. satırına bak. ${a.ipucu}`);
        });
      };
      const kbCiz = () => {
        txt.innerHTML = `<span class="ks-giris">${q.isaretli ? `<b class="ks-isr${kb.s ? " on" : ""}" data-kb="s" aria-label="işaret: ${kb.s ? "eksi" : "artı"}">${kb.s ? "−" : "+"}</b>` : ""}${KM === "tpd" ? `<b class="ks-kutu ks-tam${akt === "t" ? " akt" : ""}" data-kb="t" aria-label="tam kısım">${kb.t}</b>` : ""}<span class="ks-k"><b class="ks-kutu${akt === "p" ? " akt" : ""}" data-kb="p" aria-label="pay">${kb.p}</b><i class="ks-cizgi"></i><b class="ks-kutu${akt === "d" ? " akt" : ""}" data-kb="d" aria-label="payda">${kb.d}</b></span></span>`;
        const sk = $(".kp-k[data-k='sonraki']", root); if (sk) sk.textContent = akt === "t" ? "→ Paya geç" : akt === "p" ? "↓ Paydaya geç" : KM === "tpd" ? "↑ Tama dön" : "↑ Paya dön";
      };
      const yazCiz = () => { if (KM) return kbCiz(); txt.textContent = buf.replace(/^-/, "−"); };
      const bitir = res => {
        bitti = true;
        if (SEC) {
          if (q.sira) { sira = q.sira.hedef.map(x => x.k); siraCiz(res === 0 ? "goster" : "dogru"); $$(".ka-ogesi, [data-sgeri]", root).forEach(b => b.disabled = true); }
          else $$(".bc-son-opts .opt", root).forEach(b => { b.disabled = true; if (b.dataset.sv === String(q.cevap)) b.classList.add("right"); });
        } else {
          if (KM) { akt = null; if (res === 0 || !sonV) kb = { t: String(q.cevap.t || ""), p: String(q.cevap.p), d: String(q.cevap.d), s: q.cevap.s < 0 ? "-" : "" }; } else buf = String(q.cevap);
          yazCiz(); ekran.classList.remove("yanlis"); ekran.classList.add(res === 0 ? "goster" : "dogru");
          $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true);
        }
        yak(q.satirSon);
        const so = $(".bc-soru", root); if (so) { so.innerHTML = q.cevapHTML || bcSay(q.cevap); so.classList.add("tamam"); }
        const sure = Math.round((simdi() - t0) / 1000), hizli = res === 1 && q.hizliSn && !adimVar && sure <= q.hizliSn;
        if (hizli) st.hizli = (st.hizli || 0) + 1;
        const ovgu = hizli ? pick(["Hızlı ve doğru! Bu çarpım artık aklında.", "Doğru, hem de hızlı!"]) : res === 1 ? pick(["Doğru! Kuralı dikkatle uyguladın.", "Doğru! Acele etmeden düşündün.", "Doğru! Kartı iyi kullandın."]) : res === 2 ? pick(["Doğru! İpucunu iyi kullandın.", "Doğru! İkinci denemede buldun, pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        const sn = q.son(res, sonV);
        fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 && !q.sira ? ` Doğru cevap: <b class="dc">${q.cevapHTML || sayiYaz(q.cevap)}</b>` : ""}</div>`;
        $(".bc-alt", root).innerHTML = sn.html || ""; bcYuruBaslat(root);
        if (res > 0) SES.konus(`${ovgu} ${sn.ses || ""}`.trim());
        st.sonuc[st.i] = { r: res, h: hata[0] || null, adim: adimVar ? (adimIlk ? 1 : 0) : null };
        KAYIT.olay("beceri-soru", { seviye: sv.no, tur: q.tur, soru: q.ses.replace(/ kaç\?$/, ""), cevap: q.cevapYaz || q.cevap, sonuc: res, hata: hata.length ? hata.join(",") : undefined, adimli: adimVar, sureSn: sure });
        const kk = bcKayit.get(), a2 = bcAdimDurum(kk, sv.no);
        if (adimVar) { a2.son = [...a2.son, adimIlk && res === 1 ? 1 : 0].slice(-BC_ADIM_KAPAN); if (a2.son.length >= BC_ADIM_KAPAN && a2.son.every(x => x === 1)) { a2.acik = false; a2.nson = []; st.adimKapandi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "kapandi" }); } }
        else if (!ad.acik && q.adimOlabilir) { a2.nson = [...a2.nson, res === 1 ? 1 : 0].slice(-BC_ADIM_PENCERE); if (a2.nson.filter(x => x === 0).length >= BC_ADIM_HATA) { a2.acik = true; a2.son = []; a2.nson = []; st.adimAcildi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "acildi" }); } }
        kk.adim[sv.no] = a2; kk.son = [...kk.son, q.k].slice(-24);
        if (q.zor) { const z = (kk.zor || []).filter(x => x !== q.zor); kk.zor = res === 1 ? z : [...z, q.zor].slice(-12); }   // yanlış yapılan çarpım sonraki turlarda yeniden gelir
        bcKayit.set(kk);
        const ileri = $(".bc-ileri", root); ileri.hidden = false;
        if (st.adimKapandi && !st.adimNot) { st.adimNot = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Harika! Adımları art arda doğru seçtin. Artık adımları sormuyorum, kafandan uygula. Kart hep yanında.")}</div>`); }
        if (st.adimAcildi && !st.adimNot2) { st.adimNot2 = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Birkaç soruda zorlandın. Adımları yeniden birlikte yapalım, sonra yine kendin yaparsın.")}</div>`); }
        $("[data-bc-ileri]", root).focus({ preventScroll: true });
      };
      // Seçmeli cevap: iki hak (ilk yanlışta teşhisli ipucu, ikincide doğrusu)
      const secYanlis = (v, el) => {
        const h = q.hata(v); hata.push(h.h); tries++; yak(h.satir);
        if (el) { el.classList.add("shake"); setTimeout(() => el.classList.remove("shake"), 400); }
        if (tries >= 2) return bitir(0);
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${h.m}</div><div class="ek">Kartta yanan satıra bak, sonra yeniden dene.</div>`;
        SES.konus(balonOku(h.m));
      };
      const siraCiz = durum => {
        const hd = $(".ka-sira-hedef", root), sem = q.sira.hedef[0].v > q.sira.hedef[q.sira.hedef.length - 1].v ? "&gt;" : "&lt;";
        hd.className = `ka-sira-hedef${durum ? " " + durum : ""}`;
        hd.innerHTML = q.sira.ogeler.map((_, i) => { const x = q.sira.ogeler.find(o => o.k === sira[i]); return `<span class="ka-yuva${x ? " dolu" : ""}">${x ? x.h : ""}</span>`; }).join(` <b class="ka-sem">${sem}</b> `);
        $$(".ka-ogesi", root).forEach(b => { b.disabled = bitti || sira.includes(q.sira.ogeler[+b.dataset.si].k); });
      };
      const kontrol = () => {
        if (bitti) return;
        let v;
        if (KM) {
          const eks = KS.filter(x => !kb[x]);
          if (eks.length) { akt = eks[0]; kbCiz(); fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Önce kutuları doldur.</b> Boş kalan: ${eks.map(x => KAD[x]).join(" ve ")}.</div>`; return; }
          v = { t: +kb.t || 0, p: +kb.p, d: +kb.d, s: kb.s ? -1 : 1 };
          if (v.d === 0) { akt = "d"; kbCiz(); fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Payda 0 olamaz!</b> Bütünü kaç eş parçaya böldüğümüzü yaz.</div>"; SES.konus("Payda sıfır olamaz!"); return; }
          if (q.dogru(v)) { sonV = v; return bitir(tries === 0 ? 1 : 2); }
        } else {
          if (!buf || buf === "-") { fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; }
          v = parseInt(buf, 10);
          if (q.dogru ? q.dogru(v) : v === q.cevap) return bitir(tries === 0 ? 1 : 2);
        }
        const h = q.hata(v); hata.push(h.h); tries++;
        ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); yak(h.satir);
        if (tries >= 2) return bitir(0);
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(h.m)}</div><div class="ek">Kartta yanan satıra bak, sonra yeniden yaz.</div>`;
        SES.konus(h.m); temizle = true;
      };
      const bas = t => {
        if (bitti) return;
        if (t === "ok") return kontrol();
        if (KM) {
          if (temizle) { temizle = false; kb = { t: "", p: "", d: "", s: "" }; akt = KS[0]; }
          const i = KS.indexOf(akt);
          if (t === "isaret" || t === "s") { if (q.isaretli) kb.s = kb.s ? "" : "-"; }
          else if (t === "sil") { if (!kb[akt] && i > 0) akt = KS[i - 1]; else kb[akt] = kb[akt].slice(0, -1); }
          else if (t === "sonraki") akt = KS[(i + 1) % KS.length];
          else if (t === "onceki") akt = KS[(i - 1 + KS.length) % KS.length];
          else if (KS.includes(t)) akt = t;
          else if (/^\d$/.test(t) && kb[akt].length < 3) kb[akt] = (kb[akt] === "0" ? "" : kb[akt]) + t;
          ekran.classList.remove("yanlis"); return kbCiz();
        }
        if (temizle) { temizle = false; buf = ""; }
        if (t === "sil") buf = buf.slice(0, -1);
        else if (t === "−" || t === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
        else if (/^\d$/.test(t) && buf.replace("-", "").length < 3) buf = (buf === "0" ? "" : buf === "-0" ? "-" : buf) + t;
        ekran.classList.remove("yanlis"); yazCiz();
      };
      $$(".kp-k[data-k=',']", root).forEach(b => { if (KM && q.isaretli) { b.dataset.k = "isaret"; b.textContent = "−"; b.classList.add("kp-eksi"); b.setAttribute("aria-label", "Eksi işareti"); } else b.remove(); });
      if (SEC && q.secim) $$(".bc-son-opts .opt", root).forEach(b => b.onclick = () => {
        if (bitti || b.disabled) return;
        if (b.dataset.sv === String(q.cevap)) { b.classList.add("right"); return bitir(tries === 0 ? 1 : 2); }
        b.classList.add("wrong"); b.disabled = true; secYanlis(b.dataset.sv, b);
      });
      if (SEC && q.sira) {
        siraCiz();
        $$(".ka-ogesi", root).forEach(b => b.onclick = () => {
          if (bitti || b.disabled) return;
          sira.push(q.sira.ogeler[+b.dataset.si].k); fb.hidden = true; siraCiz();
          if (sira.length < q.sira.ogeler.length) return;
          if (q.dogru(sira)) return bitir(tries === 0 ? 1 : 2);
          const v = [...sira]; $(".ka-sira-hedef", root).classList.add("yanlis");
          secYanlis(v, $(".ka-sira-hedef", root));
          if (!bitti) setTimeout(() => { if (!bitti) { sira = []; siraCiz(); } }, 900);
        });
        $("[data-sgeri]", root).onclick = () => { if (!bitti && sira.length) { sira.pop(); siraCiz(); } };
      }
      if (SEC) { /* tuş takımı yok */ } else if (KM) {   // eksi tuşu yerine "↓ Paydaya geç"; kutuya dokununca o kutu seçilir
        const ek = $(".kp-k[data-k='−']", root); ek.dataset.k = "sonraki"; ek.classList.remove("kp-eksi"); ek.classList.add("ks-gec");
        $(".kp-imlec", root).hidden = true; ekran.classList.add("ks-ekran");
        txt.addEventListener("click", e => { const b = e.target.closest("[data-kb]"); if (b && !bitti) bas(b.dataset.kb); });
        kbCiz();
      }
      if (!SEC) {
      $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) bas(b.dataset.k); });
      ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil", ...(KM ? { ArrowDown: "sonraki", ArrowRight: "sonraki", Tab: "sonraki", ArrowUp: "onceki", ArrowLeft: "onceki", "/": "sonraki", ...(q.isaretli ? { "-": "isaret", "−": "isaret" } : {}) } : {}) }[e.key] || e.key;
        if (/^\d$/.test(m) || (!KM && /^[\-−]$/.test(m)) || m === "ok" || m === "sil" || m === "sonraki" || m === "onceki" || m === "isaret") { e.preventDefault(); bas(m); } });
      ekran.addEventListener("click", () => ekran.focus());
      }
      $("[data-bc-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); };
      $("[data-bc-bitir]", root).onclick = () => { SES.dur(); bcAna(root); };
      adimCiz();
    };
    // Uzaklığı zıplayarak say (u1k3'ün önünde, 7 Aralık 2026). Zıplama adımı (kademeli): önce başlangıca dokun (kart 1. satır), sonra sayıya kadar birer birer
    // zıpla (2. satır; her dokunuş komşu nokta ve sayıya doğru olmalı), sonra uzaklığı tuşla yaz. "iki" sorusunda mutlak değeri m olan iki noktaya dokunulur.
    // Yanlışın adımı: baslangic / zipla (zıplama adımında) · eksi (uzaklığı eksi yazdı) · konum (hedeften değil, sayının kendisini yazdı) · sayma · yer (konum sorusunda uzaklığı yazdı) · iki.
    const uzakCiz = () => {
      const q = liste[st.i], ad = bcAdimDurum(bcKayit.get(), sv.no), t0 = simdi();
      const zipVar = ad.acik && (q.tip === "sifir" || q.tip === "sembol" || q.tip === "ref"), beklenen = q.tip === "konum" ? q.v : q.d;
      const lab = q.lab || (v => sayiYaz(v)), cizO = { min: q.min, max: q.max, lab: q.lab, notr: q.notr, sifirEtiketi: q.sifirEtiketi };
      let tries = 0, bitti = false, adimIlk = true, hata = [], buf = "", temizle = false;
      root.innerHTML = `<div class="stage bc-stage bz-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">Beceri Atölyesi · ${sv.no}. seviye: ${esc(sv.ad)}</div>
        <div class="bc-govde"><div class="bc-sol"><div class="bz-soru${q.tip === "sembol" ? " bc-islem" : " bc-tani-soru"}">${q.metin}</div>
          <p class="bz-yon ek" aria-live="polite"></p><div class="bz-dogru"></div>
          <div class="bc-yaz" hidden><p class="ek bc-yaz-not">${q.tip === "konum" ? "Yeri işaretiyle yaz: aşağısı eksi, yukarısı artı." : zipVar ? "Kaç zıpladın? Uzaklığı yaz." : "Başlangıçtan say ve uzaklığı yaz."}</p>${keypadHTML({})}</div>
          <div class="fb" hidden aria-live="polite"></div><div class="bc-alt"></div>
          <div class="row bc-ileri" hidden><button class="btn primary" data-bc-ileri>${st.i === liste.length - 1 ? "Turu bitir" : "Sonraki soru"}</button></div>
        </div>${bcKartHTML(sv, true)}</div><div class="row"><button class="btn ghost" data-bc-bitir>Seviyelere dön</button></div></div>`;
      const yon = $(".bz-yon", root), kutu = $(".bz-dogru", root), yaz = $(".bc-yaz", root), fb = $(".fb", root), txt = $(".kp-txt", root), ekran = $(".kp-ekran", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const yazAc = () => { yaz.hidden = false; ekran.focus({ preventScroll: true }); yaz.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
      if (ayar().kartOku !== false) SES.konus(q.ses);
      const ileriHazir = () => { const ileri = $(".bc-ileri", root); ileri.hidden = false;
        if (st.adimKapandi && !st.adimNot) { st.adimNot = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Harika! Art arda doğru zıpladın. Artık zıplamadan, kafandan say: başlangıçtan sayıya. Kart hep yanında.")}</div>`); }
        if (st.adimAcildi && !st.adimNot2) { st.adimNot2 = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Birkaç soruda zorlandın. Yeniden birlikte zıplayalım, sonra yine kafandan sayarsın.")}</div>`); }
        $("[data-bc-ileri]", root).focus({ preventScroll: true }); };
      // Sonuç kaydı ve kademeli sayaç (zıplama adımı)
      const kaydet = (res, cevap) => {
        st.sonuc[st.i] = { r: res, h: hata[0] || null, adim: zipVar ? (adimIlk ? 1 : 0) : null };
        KAYIT.olay("beceri-soru", { seviye: sv.no, tur: q.tip, bag: q.bag, soru: q.ses, cevap, sonuc: res, hata: hata.length ? hata.join(",") : undefined, adimli: zipVar, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = bcKayit.get(), a2 = bcAdimDurum(kk, sv.no), sayan = q.tip !== "iki" && q.tip !== "konum";
        if (zipVar) { a2.son = [...a2.son, adimIlk && res === 1 ? 1 : 0].slice(-BC_ADIM_KAPAN); if (a2.son.length >= BC_ADIM_KAPAN && a2.son.every(x => x === 1)) { a2.acik = false; a2.nson = []; st.adimKapandi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "kapandi" }); } }
        else if (!ad.acik && sayan) { a2.nson = [...a2.nson, res === 1 ? 1 : 0].slice(-BC_ADIM_PENCERE); if (a2.nson.filter(x => x === 0).length >= BC_ADIM_HATA) { a2.acik = true; a2.son = []; a2.nson = []; st.adimAcildi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "acildi" }); } }
        kk.adim[sv.no] = a2; kk.son = [...kk.son, q.k].slice(-24); bcKayit.set(kk);
      };
      const ovguSec = res => res === 1 ? pick(q.tip === "iki" ? ["Doğru! İki tarafa da baktın.", "Doğru! Kartı iyi kullandın."] : ["Doğru! Başlangıçtan dikkatle saydın.", "Doğru! Acele etmeden saydın.", "Doğru! Kartı iyi kullandın."]) : res === 2 ? pick(["Doğru! İpucunu iyi kullandın.", "Doğru! İkinci denemede buldun, pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
      // ---- "Mutlak değeri m olan sayılar": iki noktaya dokun
      if (q.tip === "iki") {
        const bulunan = new Set(); let yanlis = 0, ipucu = null;
        const ciz = () => { kutu.innerHTML = uzSvg({ ...cizO, ref: 0, hit: !bitti, ipucu, noktalar: [...bulunan].map(x => ({ x, renk: x < 0 ? "#2364c7" : "#d9480f", etiket: sayiYaz(x) })) });
          $$(".sd-hit", kutu).forEach(h => { if (bulunan.has(+h.dataset.x)) h.classList.add("on"); h.onclick = () => dokun(+h.dataset.x, h); h.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); dokun(+h.dataset.x, h); } }; }); };
        const son = res => {
          bitti = true; [q.m, -q.m].forEach(x => bulunan.add(x)); ipucu = null; ciz(); yak(4);
          const ovgu = ovguSec(res); fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok";
          fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${q.m} ve −${q.m}</b>` : ""}</div>`;
          $(".bc-alt", root).innerHTML = `<p class="ek">${esc(q.son)}</p>${uzSvg({ ...cizO, ref: 0, yaylar: [...uzYaylar(0, -q.m), ...uzYaylar(0, q.m)] })}`;
          if (res > 0) SES.konus(`${ovgu} ${q.son}`);
          kaydet(res, `${q.m},-${q.m}`); ileriHazir();
        };
        function dokun(x, h) {
          if (bitti || bulunan.has(x)) return;
          if (Math.abs(x) === q.m) { bulunan.add(x); ipucu = null; ciz();
            if (bulunan.size === 2) return son(yanlis === 0 ? 1 : 2);
            yon.innerHTML = "<b>Bir tane daha var!</b> 0'ın öbür yanına bak."; SES.konus("Bir tane daha var! Sıfırın öbür yanına bak."); return; }
          yanlis++; hata.push("iki"); h.classList.add("bad"); setTimeout(() => h.classList.remove("bad"), 500); yak(4);
          const m = x === 0 ? `0 başlangıç noktası. 0'dan ${q.m} zıplama uzaktaki sayıları bul.` : `${sayiYaz(x)} sayısı 0'a ${Math.abs(x)} birim uzakta. ${q.m} birim uzaktakileri bul: biri sağda, biri solda.`;
          if (yanlis >= 2) return son(0);
          fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(m)}</div>`; SES.konus(m);
        }
        yon.innerHTML = "Sayı doğrusunda iki sayıya dokun."; ciz();
      } else {
        // ---- Zıplama adımı
        const z = { faz: zipVar ? "bas" : "yok", pos: null, yaylar: [], ust: 0, ipucu: null };
        const refYazi = q.tip === "ref" ? q.refAd : "0";
        const ciz = () => {
          kutu.innerHTML = uzSvg({ ...cizO, ref: z.faz === "bas" ? null : q.ref, pisi: z.pos, yaylar: z.yaylar, yeni: true, hit: z.faz === "bas" || z.faz === "zipla", ipucu: z.ipucu,
            noktalar: z.faz === "yok" && q.tip !== "konum" && q.v !== q.ref ? [{ x: q.v, renk: q.notr ? "#1f9e85" : q.v < 0 ? "#2364c7" : "#d9480f" }] : [] });
          $$(".sd-hit", kutu).forEach(h => { h.onclick = () => zDokun(+h.dataset.x, h); h.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); zDokun(+h.dataset.x, h); } }; });
        };
        const zYanlis = (h, adim, n, m) => { adimIlk = false; z.ust++; if (!hata.includes(adim)) hata.push(adim); h.classList.add("bad"); setTimeout(() => h.classList.remove("bad"), 500); yak(n);
          if (z.ust >= 2) z.ipucu = adim === "baslangic" ? q.ref : z.pos + Math.sign(q.v - z.pos);
          yon.innerHTML = `<b>Kartın ${n}. satırına bak.</b> ${esc(m)}`; SES.konus(`Kartın ${n}. satırına bak. ${m}`);
          if (z.ust >= 2) { const hh = h; setTimeout(() => { if (hh.isConnected) ciz(); }, 520); } };
        const zipBitti = () => { z.faz = "bitti"; z.ipucu = null; ciz();
          KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: "zipla", sonuc: adimIlk ? 1 : 2 });
          yon.innerHTML = q.d === 0 ? "<b>Zaten sayıdasın:</b> hiç zıplamadın. Uzaklığı yaz." : "<b>Geldin!</b> Şimdi zıplamaları say ve uzaklığı yaz.";
          SES.konus(q.d === 0 ? "Zaten sayıdasın, hiç zıplamadın. Uzaklığı yaz." : "Geldin! Şimdi zıplamaları say ve uzaklığı yaz."); yak(2); yazAc(); };
        function zDokun(x, h) {
          if (bitti) return;
          if (z.faz === "bas") {
            if (x !== q.ref) return zYanlis(h, "baslangic", 1, q.tip === "ref" ? `Başlangıç noktası ${refYazi}. Ona dokun.` : "Sayı doğrusunda başlangıç 0'dır. Sıfıra dokun.");
            z.faz = "zipla"; z.pos = q.ref; z.ust = 0; z.ipucu = null; yak(1);
            if (q.v === q.ref) return zipBitti();
            ciz(); yon.innerHTML = `<b>2.</b> Şimdi <b>${esc(lab(q.v))}</b> noktasına kadar birer birer zıpla.`; SES.konus("Şimdi oraya kadar birer birer zıpla."); return;
          }
          if (z.faz !== "zipla") return;
          const yonDogru = Math.sign(x - z.pos) === Math.sign(q.v - z.pos);
          if (Math.abs(x - z.pos) !== 1 || !yonDogru) return zYanlis(h, "zipla", 2, x === z.pos ? "Pisi zaten orada. Bir sonraki noktaya dokun." : !yonDogru ? `${lab(q.v)} öbür tarafta. Ona doğru zıpla.` : "Birer birer zıpla: her zıplama 1 birim. Hemen yanındaki noktaya dokun.");
          z.yaylar.push([z.pos, x]); z.pos = x; z.ust = 0; z.ipucu = null; yak(2);
          if (x === q.v) return zipBitti();
          ciz();
        }
        if (z.faz === "bas") { yon.innerHTML = "<b>1.</b> Önce başlangıcı bul ve ona dokun."; ciz(); }
        else { ciz(); yon.innerHTML = q.tip === "konum" ? "" : q.tip === "ref" ? `Başlangıç: ${esc(refYazi)}.` : ""; yazAc(); }
        // ---- Cevap (tuş takımı)
        const yazCiz = () => { txt.textContent = buf.replace(/^-/, "−"); };
        const bitir = res => {
          bitti = true; buf = String(beklenen); yazCiz(); ekran.classList.remove("yanlis"); ekran.classList.add(res === 0 ? "goster" : "dogru");
          $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true); yak(q.tip === "konum" ? 1 : 2);
          const sq = $(".bz-soru .bc-soru", root); if (sq) { sq.innerHTML = String(q.d); sq.classList.add("tamam"); }
          const ovgu = ovguSec(res); fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok";
          fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(beklenen)}${q.birim && q.tip !== "konum" ? " " + q.birim : ""}</b>` : ""}</div>`;
          if (z.faz !== "bitti") { z.faz = "bitti"; z.pos = null; }
          kutu.innerHTML = "";
          $(".bc-alt", root).innerHTML = `<p class="ek">${esc(q.son)}</p>${uzSvg({ ...cizO, ref: q.ref, yaylar: uzYaylar(q.ref, q.v), noktalar: q.v !== q.ref ? [{ x: q.v, renk: q.notr ? "#1f9e85" : q.v < 0 ? "#2364c7" : "#d9480f", etiket: q.tip === "konum" ? sayiYaz(q.v) : `${q.d} zıplama` }] : [] })}`;
          if (res > 0) SES.konus(`${ovgu} ${balonOku(q.son)}`);
          kaydet(res, beklenen); ileriHazir();
        };
        const kontrol = () => {
          if (bitti) return;
          if (!buf || buf === "-") { fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; }
          const v = parseInt(buf, 10);
          if (v === beklenen) return bitir(tries === 0 ? 1 : 2);
          let h, n, m;
          if (q.tip === "konum") { n = 1;
            if (v === -q.v && q.v < 0) { h = "yer"; m = `Bu soru uzaklığı değil, yeri soruyor. ${q.bag === "kat" ? "Zeminin aşağısı eksidir." : "Yer yüzeyinin altı eksidir."}`; }
            else if (v === -q.v) { h = "yon"; m = "Yukarı gittiyse artı. Zeminin yukarısı artıdır."; }
            else { h = "sayi"; m = `Başlangıç 0. ${q.bag === "kat" ? "Kaç kat gittiğine" : "Kaç metre altında olduğuna"} bir daha bak.`; } }
          else if (v === -q.d && q.d > 0) { h = "eksi"; n = 4; m = "Uzaklık hiç eksi olmaz. Zıplama sayısını eksisiz yaz."; }
          else if (q.tip === "ref" && q.ref !== 0 && v === q.v) { h = "konum"; n = 1; m = `${q.v} gram paketin kendi kütlesi. Soru hata miktarını soruyor: ${q.ref}'den say.`; }
          else { h = "sayma"; n = 2; m = v === q.d + 1 ? "Başlangıç noktasını sayma; yalnız zıplamaları say." : `Başlangıçtan (${refYazi}) sayıya kadar zıplamaları bir daha say.`; }
          hata.push(h); tries++; ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); yak(n);
          if (tries >= 2) return bitir(0);
          fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(m)}</div><div class="ek">Kartta yanan satıra bak, sonra yeniden yaz.</div>`;
          SES.konus(m); temizle = true;
        };
        const bas = t => {
          if (bitti) return;
          if (t === "ok") return kontrol();
          if (temizle) { temizle = false; buf = ""; }
          if (t === "sil") buf = buf.slice(0, -1);
          else if (t === "−" || t === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
          else if (/^\d$/.test(t) && buf.replace("-", "").length < 3) buf = (buf === "0" ? "" : buf === "-0" ? "-" : buf) + t;
          ekran.classList.remove("yanlis"); yazCiz();
        };
        $$(".kp-k[data-k=',']", root).forEach(b => b.remove());
        $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) bas(b.dataset.k); });
        ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil" }[e.key] || e.key; if (/^[\d\-−]$/.test(m) || m === "ok" || m === "sil") { e.preventDefault(); bas(m); } });
        ekran.addEventListener("click", () => ekran.focus());
      }
      $("[data-bc-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); };
      $("[data-bc-bitir]", root).onclick = () => { SES.dur(); bcAna(root); };
    };
    // Kelimeden sayıya (Artı ve eksi gerçek hayatta, 7 Aralık 2026): kademeli adım "… kelimesi hangi işareti verir?" (sıfırda yok), sonra tuşla tam sayı.
    // Yanlışın adımı: kelime (işaret ters ya da işaretsiz yazdı), sifir (başlangıç çizgisi 0), sayi (sayı yanlış). Doğruda sayı doğrusunda yeri.
    const kelimeCiz = () => {
      const q = liste[st.i], ad = bcAdimDurum(bcKayit.get(), sv.no), t0 = simdi(), v0 = q.v, satirOf = v => v < 0 ? 1 : v > 0 ? 2 : 3;
      const adimVar = ad.acik && v0 !== 0; let tries = 0, bitti = false, adimIlk = true, hata = [], buf = "", temizle = false;
      root.innerHTML = `<div class="stage bc-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">Beceri Atölyesi · ${sv.no}. seviye: ${esc(sv.ad)}</div>
        <div class="bc-govde"><div class="bc-sol"><p class="bc-tani-soru">Bu ifadeyi <b>tam sayıyla</b> yaz.</p><div class="dt-ifade-buyuk bc-kelime">${q.t}</div>
          <div class="bc-adimlar"></div>
          <div class="bc-yaz" hidden><p class="ek bc-yaz-not">${adimVar ? "Şimdi sayıyı işaretiyle yaz." : "İşaretini düşün ve sayıyı tuşlarla yaz."}</p>${keypadHTML({})}</div>
          <div class="fb" hidden aria-live="polite"></div><div class="bc-alt"></div>
          <div class="row bc-ileri" hidden><button class="btn primary" data-bc-ileri>${st.i === liste.length - 1 ? "Turu bitir" : "Sonraki soru"}</button></div>
        </div>${bcKartHTML(sv, true)}</div><div class="row"><button class="btn ghost" data-bc-bitir>Seviyelere dön</button></div></div>`;
      const adimKutu = $(".bc-adimlar", root), yaz = $(".bc-yaz", root), fb = $(".fb", root), txt = $(".kp-txt", root), ekran = $(".kp-ekran", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const yazAc = () => { yaz.hidden = false; ekran.focus({ preventScroll: true }); yaz.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
      const duzMetin = balonOku(q.t);
      if (ayar().kartOku !== false) SES.konus(`${duzMetin}. Bunu tam sayıyla yaz.`);
      const adimCiz = () => {
        if (!adimVar) return yazAc();
        let deneme = 0; const n = satirOf(v0);
        adimKutu.innerHTML = `<div class="bc-adim"><p><b>1. adım:</b> ${dtK(esc(q.kelime))} hangi işareti verir?</p><div class="opts bc-opts">${shuffle([["Eksi (−)", v0 < 0 ? 1 : 0], ["Artı (+)", v0 > 0 ? 1 : 0]]).map(([t, d]) => `<button class="opt" type="button" data-bd="${d}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`;
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.bd === "1") {
            $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); yak(n);
            geri.hidden = false; geri.innerHTML = `✓ “${esc(q.kelime)}” ${v0 < 0 ? "eksi" : "artı"} demektir.`;
            KAYIT.olay("beceri-adim-sec", { seviye: sv.no, adim: "kelime", sonuc: deneme === 0 ? 1 : 2 });
            setTimeout(yazAc, 350); return;
          }
          deneme++; adimIlk = false; b.classList.add("wrong"); b.disabled = true; yak(n);
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${n}. satırına bak.</b> “${esc(q.kelime)}” orada yazıyor.`;
          SES.konus(`Kartın ${n}. satırına bak. ${q.kelime} orada yazıyor.`);
        });
      };
      const yazCiz = () => { txt.textContent = buf.replace(/^-/, "−"); };
      const bitir = res => {
        bitti = true; buf = String(v0); yazCiz(); ekran.classList.remove("yanlis"); ekran.classList.add(res === 0 ? "goster" : "dogru");
        $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true); yak(satirOf(v0));
        const ovgu = res === 1 ? pick(["Doğru! Kelimeye dikkatle baktın.", "Doğru! İşareti kelimeden buldun.", "Doğru! Kartı iyi kullandın."]) : res === 2 ? pick(["Doğru! İpucunu iyi kullandın.", "Doğru! İkinci denemede buldun, pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        const yer = v0 === 0 ? "Başlangıç çizgisi: sıfır. Sıfırın işareti yoktur." : q.degisim ? `Bu bir değişim: ${Math.abs(v0)} ${v0 < 0 ? "azaldı, yani eksi" : "arttı, yani artı"}. Nerede olduğunu değil, ne kadar değiştiğini söylüyor.` : `${v0 < 0 ? "Eksi" : "Artı"} sayı: sayı doğrusunda 0'ın ${v0 < 0 ? "solunda" : "sağında"}.`;
        fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(v0)}</b>` : ""}</div><div class="bc-satir">${bcPisiMini()}<span class="dt-ifade">${q.t}</span> <span class="bc-op">=</span> ${bcKap(v0)}</div>`;
        $(".bc-alt", root).innerHTML = `<p class="ek">${yer}</p>${Math.abs(v0) <= 12 && !q.degisim ? bcNoktaSd([{ v: v0 }]) : ""}`;
        if (res > 0) SES.konus(`${ovgu} ${sayiYaz(v0)}.`);
        st.sonuc[st.i] = { r: res, h: hata[0] || null, adim: adimVar ? (adimIlk ? 1 : 0) : null };
        KAYIT.olay("beceri-soru", { seviye: sv.no, tur: "kelime", soru: duzMetin, kelime: q.kelime, cevap: v0, sonuc: res, hata: hata.length ? hata.join(",") : undefined, adimli: adimVar, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = bcKayit.get(), a2 = bcAdimDurum(kk, sv.no);
        if (adimVar) { a2.son = [...a2.son, adimIlk && res === 1 ? 1 : 0].slice(-BC_ADIM_KAPAN); if (a2.son.length >= BC_ADIM_KAPAN && a2.son.every(x => x === 1)) { a2.acik = false; a2.nson = []; st.adimKapandi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "kapandi" }); } }
        else if (!ad.acik) { a2.nson = [...a2.nson, res === 1 ? 1 : 0].slice(-BC_ADIM_PENCERE); if (a2.nson.filter(x => x === 0).length >= BC_ADIM_HATA) { a2.acik = true; a2.son = []; a2.nson = []; st.adimAcildi = true; KAYIT.olay("beceri-adim", { seviye: sv.no, durum: "acildi" }); } }
        kk.adim[sv.no] = a2; bcKayit.set(kk);
        const ileri = $(".bc-ileri", root); ileri.hidden = false;
        if (st.adimKapandi && !st.adimNot) { st.adimNot = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Harika! İşareti art arda doğru seçtin. Artık sormuyorum, işareti kendin düşün. Kart hep yanında.")}</div>`); }
        if (st.adimAcildi && !st.adimNot2) { st.adimNot2 = 1; ileri.insertAdjacentHTML("beforebegin", `<div class="bc-not">${robotDer("Birkaç soruda zorlandın. İşaret adımını yeniden birlikte yapalım.")}</div>`); }
        $("[data-bc-ileri]", root).focus({ preventScroll: true });
      };
      const kontrol = () => {
        if (bitti) return;
        if (!buf || buf === "-") { fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; }
        const v = parseInt(buf, 10);
        if (v === v0) return bitir(tries === 0 ? 1 : 2);
        const h = v0 === 0 ? "sifir" : v === -v0 ? "kelime" : "sayi"; hata.push(h); tries++;
        const m = h === "sifir" ? `“${q.kelime}” başlangıç çizgisidir. Başlangıç çizgisi sıfırdır.`
          : h === "kelime" ? (v0 < 0 ? `“${q.kelime}” eksi demektir. Sayının önüne eksi koy.` : `“${q.kelime}” artı demektir. Sayıyı işaretsiz yaz; işaretsiz sayı artıdır.`)
          : "İşaret doğru. İfadedeki sayıya bir daha bak.";
        ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); yak(satirOf(v0));
        if (tries >= 2) return bitir(0);
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(m)}</div><div class="ek">Kartta yanan satıra bak, sonra yeniden yaz.</div>`;
        SES.konus(m); temizle = true;
      };
      const bas = t => {
        if (bitti) return;
        if (t === "ok") return kontrol();
        if (temizle) { temizle = false; buf = ""; }
        if (t === "sil") buf = buf.slice(0, -1);
        else if (t === "−" || t === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
        else if (/^\d$/.test(t) && buf.replace("-", "").length < 3) buf = (buf === "0" ? "" : buf === "-0" ? "-" : buf) + t;
        ekran.classList.remove("yanlis"); yazCiz();
      };
      $$(".kp-k[data-k=',']", root).forEach(b => b.remove());
      $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) bas(b.dataset.k); });
      ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil" }[e.key] || e.key; if (/^[\d\-−]$/.test(m) || m === "ok" || m === "sil") { e.preventDefault(); bas(m); } });
      ekran.addEventListener("click", () => ekran.focus());
      $("[data-bc-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); };
      $("[data-bc-bitir]", root).onclick = () => { SES.dur(); bcAna(root); };
      adimCiz();
    };
    // Sayıyı tanı: dokun / işaret / hangi
    const taniCiz = () => {
      const q = liste[st.i], P = q.P, t0 = simdi(); let yanlis = 0, bitti = false, bulunan = new Set();
      const parcaHTML = (x, i) => x.kind === "op" ? `<button class="bc-tok bc-tok-op${q.tur === "hangi" && q.isrYer === i ? " isaretli" : ""}" type="button" data-tok="${i}">${x.isr}</button>`
        : `<button class="bc-tok" type="button" data-tok="${i}">${x.par ? "(" : ""}<span class="bc-tisr${q.tur === "hangi" && q.isrYer === i ? " isaretli" : ""}">${x.isr}</span>${x.txt}${x.par ? ")" : ""}</button>`;
      const soru = q.tur === "dokun" ? "İşlemdeki <b>iki sayıya</b> dokun. İşaretleri de sayının parçası!"
        : q.tur === "isaret" ? `<b>${q.hangi === 0 ? "Birinci" : "İkinci"} sayının</b> işareti ne?` : "Sarı çerçeveli işaret <b>sayının işareti</b> mi, <b>işlem işareti</b> mi?";
      const sec = q.tur === "isaret" ? shuffle([["Artı (+)", P[q.hangi].v > 0 ? 1 : 0], ["Eksi (−)", P[q.hangi].v < 0 ? 1 : 0]])
        : q.tur === "hangi" ? shuffle([["Sayının işareti (sayıya yapışık)", P[q.isrYer].kind === "sayi" ? 1 : 0], ["İşlem işareti (iki sayının arasında)", P[q.isrYer].kind === "op" ? 1 : 0]]) : [];
      root.innerHTML = `<div class="stage bc-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">Beceri Atölyesi · ${sv.no}. seviye: ${esc(sv.ad)}</div>
        <div class="bc-govde"><div class="bc-sol"><p class="bc-tani-soru">${soru}</p>
          <div class="bc-islem bc-toklar${q.tur === "dokun" ? " dokun" : ""}">${P.map(parcaHTML).join(" ")}</div>
          ${sec.length ? `<div class="opts bc-opts">${sec.map(([s, d2]) => `<button class="opt" type="button" data-td="${d2}">${s}</button>`).join("")}</div>` : ""}
          <div class="fb" hidden aria-live="polite"></div><div class="bc-donusum" hidden></div>
          <div class="row bc-ileri" hidden><button class="btn primary" data-bc-ileri>${st.i === liste.length - 1 ? "Turu bitir" : "Sonraki soru"}</button></div>
        </div>${bcKartHTML(sv, true)}</div><div class="row"><button class="btn ghost" data-bc-bitir>Seviyelere dön</button></div></div>`;
      if (ayar().kartOku !== false) SES.konus(balonOku(soru));
      const fb = $(".fb", root), yak0 = () => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", li.dataset.satir === "0"));
      const goster = () => { const dn = $(".bc-donusum", root); dn.hidden = false; dn.innerHTML = `<div class="bc-satir yeni">${bcPisiMini()}${bcKap(q.p.a)} ${bcOp(q.p.op)} ${bcKap(q.p.b, { acik: !!P[2].isr })}</div>`; };
      const son = res => {
        bitti = true; goster(); $$(".bc-tok, .bc-opts .opt", root).forEach(b => b.disabled = true);
        const ovgu = res === 1 ? pick(["Doğru! Sayıyı işaretiyle birlikte gördün.", "Doğru! Dikkatle baktın."]) : res === 2 ? "Doğru! İkinci denemede buldun, pes etmedin." : "Olsun, şimdi birlikte gördük.";
        const ek = q.tur === "isaret" && P[q.hangi].v > 0 && !P[q.hangi].isr ? ` İşaretsiz sayı artıdır: ${P[q.hangi].txt} = +${P[q.hangi].txt}.` : q.tur === "hangi" ? (P[q.isrYer].kind === "op" ? " Bu işaret iki sayının arasında: işlem işareti." : " Bu işaret sayıya yapışık: sayının işareti.") : "";
        fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok"; fb.innerHTML = `<div><b>${ovgu}</b>${esc(ek)}</div><div class="ek">Kapsüllerde her sayı işaretiyle birlikte duruyor.</div>`;
        if (res > 0) SES.konus(ovgu + ek);
        st.sonuc[st.i] = { r: res, h: res === 1 ? null : "tani" };
        KAYIT.olay("beceri-soru", { seviye: sv.no, tur: q.tur, soru: P.map(x => (x.par ? "(" : "") + (x.isr || "") + (x.txt || "") + (x.par ? ")" : "")).join(" "), sonuc: res, hata: res === 1 ? undefined : "tani", sureSn: Math.round((simdi() - t0) / 1000) });
        $(".bc-ileri", root).hidden = false;
      };
      const yanlisNot = m => { yanlis++; yak0(); fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(m)}</div>`; SES.konus(m); if (yanlis >= 2) son(0); };
      if (q.tur === "dokun") $$(".bc-tok", root).forEach(b => b.onclick = () => {
        if (bitti || b.disabled) return; const x = P[+b.dataset.tok];
        if (x.kind === "op") { b.classList.add("bad"); setTimeout(() => b.classList.remove("bad"), 500); return yanlisNot("Bu, iki sayının arasındaki işlem işareti. Sayının parçası değil."); }
        bulunan.add(+b.dataset.tok); b.classList.add("bulundu"); b.innerHTML = bcKap(x.v, { acik: !!x.isr });
        if (bulunan.size === 2) son(yanlis === 0 ? 1 : 2);
      });
      $$(".bc-opts .opt", root).forEach(b => b.onclick = () => {
        if (bitti || b.disabled) return;
        if (b.dataset.td === "1") { b.classList.add("right"); return son(yanlis === 0 ? 1 : 2); }
        b.classList.add("wrong"); b.disabled = true;
        yanlisNot(q.tur === "isaret" ? "Sayının önüne bak. Önünde işaret yoksa artıdır." : "İşaret iki sayının arasında mı, yoksa sayının hemen önünde mi?");
      });
      $("[data-bc-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); };
      $("[data-bc-bitir]", root).onclick = () => { SES.dur(); bcAna(root); };
    };
    const turSonu = () => {
      const kk = bcKayit.get(), s = kk.sev[sv.no] = kk.sev[sv.no] || { turlar: [], gecti: false };
      const n = liste.length, c = v => st.sonuc.filter(x => x && x.r === v).length, d = c(1) + c(2);
      const hs = {}; st.sonuc.forEach(x => { if (x && x.h) hs[x.h] = (hs[x.h] || 0) + 1; });
      s.turlar = [...s.turlar, { t: Date.now(), d, n, i: c(1), h: hs }].slice(-10);
      const si2 = sonIki(s, BC_MIN_TUR), yeniAcildi = !s.gecti && si2.tur >= BC_MIN_TUR && si2.oran >= BC_ESIK;
      if (yeniAcildi) s.gecti = true;
      // tekrar zamanı (son seviye): ilk geçişte 3 gün; zamanı gelmiş turda başarı → 10, 30, 30 gün; değilse 2 gün
      if (sv.no === BC_SEV[BC_SEV.length - 1].no && bcTamam(kk)) {
        const G = 864e5;
        if (yeniAcildi || !kk.tekrar) kk.tekrar = { n: 0, sonraki: Date.now() + 3 * G };
        else if (kk.tekrar && Date.now() >= kk.tekrar.sonraki) { const iyi = d / n >= BC_ESIK; kk.tekrar = { n: kk.tekrar.n + (iyi ? 1 : 0), sonraki: Date.now() + (iyi ? [10, 30, 30][Math.min(kk.tekrar.n, 2)] : 2) * G }; }
      }
      bcKayit.set(kk); renderNav();
      KAYIT.olay("beceri-tur", { seviye: sv.no, dogru: d, ilk: c(1), toplam: n, sureDk: Math.round((simdi() - st.t0) / 6000) / 10, hatalar: Object.keys(hs).length ? hs : undefined });
      const sonraki = BC_SEV[si + 1], oran = d / n;
      const HATA_AD = { tani: "sayıyı işaretiyle görmek", kelime: "kelimeden işareti bulmak (kartın 1. ve 2. satırı)", sifir: "başlangıç çizgisi: sıfır (3. satır)", sayi: "sayıyı ifadeden okumak", cevir: "çıkarmayı çevirmek (1. satır)", islem: "toplama mı çıkarma mı (2. ve 3. satır)", isaret: "sonucun işareti", hesap: "hesap", baslangic: "önce başlangıcı bulmak (kartın 1. satırı)", zipla: "birer birer zıplamak (2. satır)", sayma: "zıplamaları saymak (2. satır)", eksi: "uzaklık hiç eksi olmaz (4. satır)", konum: "hedeften saymak (1. satır)", yer: "yer mi, uzaklık mı (1. satır)", yon: "yukarısı artı (1. satır)", sayi: "sayıyı sorudan okumak", iki: "iki cevabı bulmak: sağda ve solda (4. satır)" };
      const HA = { ...HATA_AD, ...(bcTanim(S.bc.id).hataAd || {}) };
      const enCok = Object.entries(hs).sort((a, b) => b[1] - a[1])[0];
      const mesaj = yeniAcildi ? (sonraki ? `Harika! ${sv.ad} seviyesini geçtin, ${sonraki.no}. seviye açıldı: ${sonraki.ad}.` : bcTanim(S.bc.id).bitis)
        : oran >= BC_ESIK ? (si2.tur < BC_MIN_TUR ? "Çok iyi! Bir tur daha böyle yaparsan sonraki seviye açılacak." : "Çok iyi! Kuralı dikkatle uyguladın.")
        : `İyi çalıştın. ${enCok ? `Sıradaki hedefin: ${HA[enCok[0]] || enCok[0]}. ` : ""}Bir tur daha yaparsan daha kolay gelecek.`;
      root.innerHTML = `<div class="stage"><div class="kicker">Beceri Atölyesi · ${sv.no}. seviye · Tur sonucu</div><h3>${yeniAcildi ? "Yeni seviye açıldı!" : oran >= BC_ESIK ? "Kuralı uyguladın!" : "Tur bitti!"}</h3>${robotDer(mesaj)}
        <div class="done-stats"><div class="stat"><b>${c(1)}</b><span>ilk denemede doğru</span></div><div class="stat"><b>${c(2)}</b><span>ipucuyla doğru</span></div><div class="stat"><b>${c(0)}</b><span>birlikte öğrendik</span></div></div>
        <p class="ek">Bu seviyede ${si2.tur} tur · bu turda ${yuzde(si2.oran)} doğru${s.gecti ? "" : ` · sonraki seviye için bir turda ${yuzde(BC_ESIK)}`}.${st.hizli ? ` Hızlı ve doğru: ${st.hizli} soru.` : ""}</p>
        <div class="row">${yeniAcildi && sonraki ? `<button class="btn primary" data-yeni>${sonraki.no}. seviyeyi dene</button>` : ""}<button class="btn${yeniAcildi && sonraki ? " ghost" : " primary"}" data-tekrar>Bir tur daha</button>${!s.gecti && si2.tur >= BC_TAKILDI && !sv.tani ? `<button class="btn ghost" data-birlikte>${bcIslem(sv) ? "Önce birlikte bakalım" : `${esc(botAd())} bir daha anlatsın`}</button>` : ""}<button class="btn ghost" data-ana>Seviyelere dön</button></div></div>`;
      SES.konus(mesaj);
      const bbt = $("[data-birlikte]", root); if (bbt) bbt.onclick = () => { SES.dur(); bcYardim(root, si); };
      siraDugme($(".stage .row", root), bcHash(S.bc.id));
      $("[data-tekrar]", root).onclick = () => { SES.dur(); bcTur(root, si); };
      $("[data-ana]", root).onclick = () => { SES.dur(); bcAna(root); };
      const yb = $("[data-yeni]", root); if (yb) yb.onclick = () => { SES.dur(); bcBasla(root, si + 1); };
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    ciz();
  }
  // ---------- İşlem Dedektifi (Matematik Faz 2, 6 Aralık 2026; ders.json "dedektif": {"once", "ad", "botKonu"} → adres #dedektif) ----------
  // Ela problemde hangi işlemi yapacağını tahminle seçiyor. Dedektif hesaptan ÖNCE sorar: ne soruluyor (son durum mu, fark mı) → işlemi seç →
  // tahmin et → hesapla. Şimdilik tam sayı bağlamları (sıcaklık, kat, deniz seviyesi, okul kartı, yarışma puanı). Kitabın kalıbı: son durum =
  // başlangıç + değişim ((−4) + (+2), s. 63; (−175) + 100, s. 67), fark = büyük sayıdan küçüğü işaretleriyle çıkar ((+10) − (−6), s. 66); işaret kelimeleri s. 20.
  // Hesap adımı Beceri Atölyesi'nin parçalarını kullanır (bcHata, bcIpucu, bcDogru, kapsül; yanda Pisi'nin kural kartı).
  // Kesir ve çarpma/bölme bağlamları sonra aynı beceriye eklenir (u1k12'den önce). Kayıt cihazda: ela7:<kod>:dedektif (buluta eşitlenir).
  const DT_TUR = 6, DT_TANI_TUR = 8;
  const DT_SEV_TAM = [
    { no: 0, ad: "İşaretini bul", tani: true, satir: [1], ornek: "deniz seviyesinin 8 metre altı = −8", aciklama: "Kelimeden sayıya: altı, borç, düştü eksi; üstü, kazandı, yükseldi artı. Cevabı tuşlarla yaz." },
    { no: 1, ad: "Son durum", tip: ["degisim"], satir: [1, 2, 4], ornek: "3 °C idi, 5 derece düştü → (+3) + (−5)", aciklama: "Bir başlangıç var, sonra bir şey değişiyor: başlangıç + değişim." },
    { no: 2, ad: "Fark", tip: ["fark"], satir: [1, 3, 4], ornek: "10 m üstü ile 6 m altı → (+10) − (−6)", aciklama: "İki değer var, aradaki fark soruluyor: büyük sayıdan küçük sayıyı işaretleriyle çıkar." },
    { no: 3, ad: "Karışık", tip: ["degisim", "fark"], satir: [1, 2, 3, 4], ornek: "son durum ve fark karışık", aciklama: "Dedektif önce bunu bulur: son durum mu, fark mı?" }
  ];
  const DT_KART_TAM = [
    { n: 1, b: "Her sayıya işaretini ver.", k: "Üstü, yukarı, yükseldi, kazandı, yükledi, borcunu ödedi → artı. Altı, aşağı, düştü, kaybetti, harcadı, borç → eksi.", o: "deniz seviyesinin 8 m altı = −8" },
    { n: 2, b: "Son durum soruluyorsa: başlangıç + değişim.", k: "Toplama yap.", o: "3 °C idi, 5 derece düştü → (+3) + (−5)" },
    { n: 3, b: "Fark ya da ne kadar değiştiği soruluyorsa: büyük sayıdan küçük sayıyı işaretleriyle çıkar.", k: "Fark hep artıdır.", o: "10 m üstü ile 6 m altı → (+10) − (−6)" },
    { n: 4, b: "Önce tahmin et, sonra hesapla.", k: "Yukarı gidince sonuç büyür, aşağı gidince küçülür.", o: "Hesapta Pisi'nin kural kartı" }
  ];
  // Birden çok Dedektif parçası (7 Aralık 2026): ders.json "dedektifler": [{id, sonra|once, ad, botKonu}] (eski tek "dedektif" = id "tamsayi").
  // Adres: tamsayi → #dedektif (eski adres), öbürleri #dedektif-<id>. Kayıt: ela7:<kod>:dedektif (tamsayi), ela7:<kod>:dedektif-<id>. Etkin parça S.dt.
  const DTL = () => S.ders.dedektifler || (S.ders.dedektif ? [{ id: "tamsayi", ...S.ders.dedektif }] : []);
  const dtHash = id => id === "tamsayi" ? "dedektif" : `dedektif-${id}`;
  const dtBul = id => DTL().find(d => d.id === id) || DTL()[0];
  const dtHashId = h => h === "dedektif" ? (DTL().find(d => d.id === "tamsayi") || DTL()[0] || {}).id : /^dedektif-/.test(h) && DTL().some(d => d.id === h.slice(9)) ? h.slice(9) : null;
  const dtKayit = {
    get(id) { const k = store.get(key(dtHash(id || (S.dt && S.dt.id) || "tamsayi")), null) || {}; return { sev: k.sev || {}, son: k.son || [], tekrar: k.tekrar || null, anlat: k.anlat || {} }; },
    set(v, id) { store.set(key(dtHash(id || (S.dt && S.dt.id) || "tamsayi")), v); }
  };
  const NB = " ";
  const dtK = t => `<b class="dt-k">${t}</b>`;                      // işaret veren kelime
  const dtAdlar = [["Seda", "Seda'nın"], ["Berk", "Berk'in"], ["Defne", "Defne'nin"], ["Mert", "Mert'in"], ["Zeynep", "Zeynep'in"], ["Emir", "Emir'in"], ["Ada", "Ada'nın"], ["Kerem", "Kerem'in"]];
  const dtSehir = [["Kars", "Kars'ta"], ["Erzurum", "Erzurum'da"], ["Ardahan", "Ardahan'da"], ["Sivas", "Sivas'ta"], ["Van", "Van'da"]];
  const dtSicak = [["İzmir", "İzmir'de"], ["Antalya", "Antalya'da"], ["Mersin", "Mersin'de"], ["Muğla", "Muğla'da"]];
  const dtSg = () => Math.random() < .5 ? -1 : 1;
  const dtIs = v => bcSay(v, { parantez: v !== 0, isaretli: true });   // işlem seçeneğinde kitap gibi: (+3) + (−5)
  const dtIfade = (a, op, b) => `${dtIs(a)} ${op === "-" ? "−" : "+"} ${dtIs(b)}`;
  const dtIfadeDuz = (a, op, b) => { const f = v => v === 0 ? "0" : `(${sayiYaz(v, true)})`; return `${f(a)} ${op === "-" ? "−" : "+"} ${f(b)}`; };
  const dtDer = v => `${sayiYaz(v)}${NB}°C`;
  // Son durum (değişim) bağlamları: s başlangıç, d işaretli değişim. Her biri {metin, soru, birim, tahmin: [artış metni, azalış metni], anlam(r)}
  const DT_DEGISIM = {
    sicaklik: () => { const s = bcRast(-9, 12), d = dtSg() * bcRast(2, 10);
      const bas = s < 0 && Math.random() < .4 ? `Sabah hava sıcaklığı 0${NB}°C'nin ${-s} derece ${dtK("altındaydı")}.` : `Sabah hava sıcaklığı ${dtDer(s)} idi.`;
      return { s, d, metin: `${bas} Öğlene kadar ${Math.abs(d)} derece ${dtK(d > 0 ? "yükseldi" : "düştü")}.`, soru: `<mark>Öğlen hava sıcaklığı</mark> kaç derece oldu?`, birim: "°C",
        tahmin: ["Öğlen daha sıcak", "Öğlen daha soğuk"], anlam: r => r < 0 ? `0${NB}°C'nin ${-r} derece altı` : r > 0 ? `0${NB}°C'nin ${r} derece üstü` : "tam 0 °C" }; },
    kat: () => { const [ad] = pick(dtAdlar); let s = bcRast(-3, 7), d = dtSg() * bcRast(1, 7); if (s + d < -4 || s + d > 10) d = -d;
      const nereden = s === 0 ? `${dtK("zemin kattan")}` : s > 0 ? `${s}. kattan` : `zemin katın ${-s} kat ${dtK("altındaki")} otoparktan`;
      return { s, d, metin: `${ad} ${nereden} asansöre bindi. Asansör ${Math.abs(d)} kat ${dtK(d > 0 ? "yukarı çıktı" : "aşağı indi")}.`, soru: `<mark>Şimdi kaçıncı katta?</mark> (Zemin kat 0'dır.)`, birim: "kat",
        tahmin: ["Daha yukarıda", "Daha aşağıda"], anlam: r => r < 0 ? `zemin katın ${-r} kat altı` : r > 0 ? `${r}. kat` : "zemin kat" }; },
    deniz: () => {
      if (Math.random() < .5) { const s = -bcRast(3, 15); let d = dtSg() * bcRast(2, 10); if (s + d > 0) d = -d;
        return { s, d, metin: `Bir dalgıç deniz seviyesinin ${-s} metre ${dtK("altındaydı")}. Sonra ${Math.abs(d)} metre ${dtK(d > 0 ? "yukarı çıktı" : "daha aşağı indi")}.`, soru: `<mark>Dalgıç şimdi nerede?</mark> Konumunu tam sayıyla yaz.`, birim: "m",
          tahmin: ["Daha yukarıda", "Daha derinde"], anlam: r => r < 0 ? `deniz seviyesinin ${-r} metre altı` : "tam deniz seviyesi" }; }
      const s = bcRast(3, 12), d = Math.random() < .3 ? bcRast(2, 6) : -bcRast(2, s + 3);   // martı suya en çok 3 m dalar
      return { s, d, metin: `Bir martı deniz seviyesinin ${s} metre ${dtK("üstünde")} uçuyordu. ${d > 0 ? `Rüzgârla ${d} metre ${dtK("yukarı süzüldü")}.` : `Balık yakalamak için ${-d} metre ${dtK("aşağı daldı")}.`}`, soru: `<mark>Martı şimdi nerede?</mark> Konumunu tam sayıyla yaz.`, birim: "m",
        tahmin: ["Daha yukarıda", "Daha aşağıda"], anlam: r => r < 0 ? `deniz seviyesinin ${-r} metre altı` : r > 0 ? `deniz seviyesinin ${r} metre üstü` : "tam deniz seviyesi" }; },
    kart: () => { const [, adin] = pick(dtAdlar); let s = 10 * bcRast(-5, 8), d = 10 * dtSg() * bcRast(1, 9); if (Math.abs(s + d) > 90) d = -d;
      const bas = s > 0 ? `${s} TL vardı` : s < 0 ? `${-s} TL ${dtK("borç")} vardı` : "hiç para yoktu";
      const odedi = d > 0 && s < 0 && d <= -s && Math.random() < .6;   // tuzak: "borç" kelimesi var ama ödemek artı (kitap s. 67)
      return { s, d, metin: `${adin} okul kartında ${bas}. ${odedi ? `Sonra ${d} TL ${dtK("borcunu ödedi")}.` : d > 0 ? `Sonra karta ${d} TL ${dtK("yükledi")}.` : `Sonra kantinde ${-d} TL ${dtK("harcadı")}.`}`, soru: `<mark>Kartın son durumu</mark> kaç TL? (Borç eksi sayıdır.)`, birim: "TL",
        tahmin: ["Daha çok para", "Daha az para (ya da borç)"], anlam: r => r < 0 ? `${-r} TL borç` : r > 0 ? `kartta ${r} TL var` : "kartta para da borç da yok" }; },
    puan: () => { const [, adin] = pick(dtAdlar), s = bcRast(-8, 12), d = dtSg() * bcRast(2, 12);
      return { s, d, metin: `Bir bilgi yarışmasında ${adin} puanı ${sayiYaz(s)} idi. Sonraki turda ${Math.abs(d)} puan ${dtK(d > 0 ? "kazandı" : "kaybetti")}.`, soru: `<mark>Yeni puanı</mark> kaç?`, birim: "puan",
        tahmin: ["Puanı arttı", "Puanı azaldı"], anlam: r => r < 0 ? `eksi ${-r} puan` : r > 0 ? `artı ${r} puan` : "0 puan" }; }
  };
  // Fark bağlamları: u büyük, l küçük değer (l ≠ 0). Metinde sıra karışık verilir (büyüğü Ela bulur).
  const DT_FARK = {
    sicaklik: () => { const l = -bcRast(2, 12), u = Math.max(1, bcRast(l + 4, 15));
      if (Math.random() < .5) { const [, sd] = pick(dtSehir); const gece = dtDer(l), gun = dtDer(u);
        return { u, l, metin: `${sd} bir kış günü gece sıcaklık ${gece}, gündüz ${gun} oldu.`, soru: `Gece ile gündüz arasındaki <mark>sıcaklık farkı</mark> kaç derece?`, birim: "°C", anlam: r => `${r} derece fark` }; }
      const [, sd] = pick(dtSehir), [, ic] = pick(dtSicak), u2 = Math.max(u, 3), ilk = Math.random() < .5;
      return { u: u2, l, metin: ilk ? `Aynı gün ${sd} sıcaklık ${dtDer(l)}, ${ic} ${dtDer(u2)} ölçüldü.` : `Aynı gün ${ic} sıcaklık ${dtDer(u2)}, ${sd} ${dtDer(l)} ölçüldü.`, soru: `İki şehir arasındaki <mark>sıcaklık farkı</mark> kaç derece?`, birim: "°C", anlam: r => `${r} derece fark` }; },
    deniz: () => { const u = bcRast(3, 12), l = -bcRast(2, 12), m = `bir martı deniz seviyesinin ${u} metre ${dtK("üstünde")} uçuyor`, b = `bir balık deniz seviyesinin ${-l} metre ${dtK("altında")} yüzüyor`;
      return { u, l, metin: Math.random() < .5 ? `Aynı hizada ${m}, ${b}.` : `Aynı hizada ${b}, ${m}.`, soru: `Martı ile balık arasındaki <mark>yükseklik farkı</mark> kaç metre?`, birim: "m", anlam: r => `${r} metre fark` }; },
    kat: () => { const [ad] = pick(dtAdlar), l = -bcRast(1, 4), u = bcRast(1, 8);
      return { u, l, metin: `${ad} zemin katın ${-l} kat ${dtK("altındaki")} otoparkta asansöre bindi, ${u}. katta indi.`, soru: `Asansör <mark>kaç kat yukarı çıktı?</mark>`, birim: "kat", anlam: r => `${r} kat yukarı` }; },
    kart: () => { const [, adin] = pick(dtAdlar), l = -10 * bcRast(1, 5), u = 10 * bcRast(1, 6);
      return { u, l, metin: `Ay başında ${adin} okul kartında ${-l} TL ${dtK("borç")} vardı. Ay sonunda kartında ${u} TL oldu.`, soru: `Kartındaki para <mark>kaç TL arttı?</mark>`, birim: "TL", anlam: r => `${r} TL arttı` }; },
    puan: () => { const [[, a1], [, a2]] = shuffle(dtAdlar.slice()).slice(0, 2), u = bcRast(2, 12), l = -bcRast(2, 9), ilk = Math.random() < .5;
      return { u, l, metin: ilk ? `Yarışmada ${a1} puanı ${sayiYaz(u)}, ${a2} puanı ${sayiYaz(l)}.` : `Yarışmada ${a1} puanı ${sayiYaz(l)}, ${a2} puanı ${sayiYaz(u)}.`, soru: `İki puan arasındaki <mark>fark</mark> kaç?`, birim: "puan", anlam: r => `${r} puan fark` }; }
  };
  // Problem: {tip, baglam, metin, soru, birim, p: {a, b, op} (hesap: Beceri'nin biçimi), r, secenek: [[html, dogru, hata]], tahmin: [[metin, dogru]], anlam}
  function dtProblem(tip, yasak) {
    for (let d = 0; d < 60; d++) {
      const baglam = pick(Object.keys(tip === "fark" ? DT_FARK : DT_DEGISIM)), x = (tip === "fark" ? DT_FARK : DT_DEGISIM)[baglam]();
      let o;
      if (tip === "fark") {
        const p = { a: x.u, b: x.l, op: "-" };
        o = { ...x, tip, baglam, p, r: x.u - x.l,
          secenek: [[dtIfade(x.u, "-", x.l), 1], [dtIfade(x.l, "-", x.u), 0, "sira"], [dtIfade(x.u, "+", x.l), 0, "topla"]],
          tahmin: [["Fark artı bir sayı", 1], ["Fark eksi bir sayı", 0]] };
      } else {
        const p = { a: x.s, b: x.d, op: "+" };
        o = { ...x, tip, baglam, p, r: x.s + x.d,
          secenek: [[dtIfade(x.s, "+", x.d), 1], [dtIfade(x.s, "+", -x.d), 0, "degisim"], x.s !== 0 ? [dtIfade(-x.s, "+", x.d), 0, "baslangic"] : [dtIfade(x.s, "-", x.d), 0, "cikar"]],
          tahmin: [[x.tahmin[0], x.d > 0 ? 1 : 0], [x.tahmin[1], x.d < 0 ? 1 : 0]] };
      }
      const an = `${tip}:${baglam}:${o.p.a}:${o.p.b}`;
      if (Math.abs(o.r) > 99 || yasak.has(an)) continue;
      o.anahtar = an; o.secenek = shuffle(o.secenek);
      return o;
    }
    return null;
  }
  // Hesap ipucu: Beceri'nin ipucu; ama işaret hatasında cevabı söylemez, tahmine yönlendirir; 0'dan başlayan problemde sayı doğrusuna (0'ın işareti yok)
  function dtIpucu(o, v, h) {
    const tah = o.tip === "degisim" ? o.tahmin.find(x => x[1])[0].toLowerCase() : "";
    if (v === -o.r && o.r !== 0) return { satir: o.tip === "fark" ? 1 : bcCoz(o.p).ayni ? 2 : 3, m: o.tip === "fark" ? "Sayı doğru ama işaret yanlış. Fark artı mı eksi mi olmalıydı? 3. adımdaki tahminine bak." : `Sayı doğru ama işaret yanlış. Tahminin neydi? ${tah[0].toUpperCase() + tah.slice(1)}. Sayı doğrusunda o yöne git.` };
    if (o.p.a === 0 || o.p.b === 0) return { satir: 0, m: "Sıfırın işareti yoktur. Sayı doğrusunda 0'dan başla ve değişim kadar git." };
    return bcIpucu(o.p, h);
  }
  function dtTurUret(sv, k) {
    const yasak = new Set(k.son), l = [], tipler = sv.tip.length > 1 ? shuffle([...Array(DT_TUR)].map((_, i) => sv.tip[i % 2])) : Array(DT_TUR).fill(sv.tip[0]);
    const baglamSay = {};
    tipler.forEach(t => { let o = null;
      for (let j = 0; j < 8 && !o; j++) { const c = dtProblem(t, yasak); if (c && (baglamSay[c.baglam] || 0) < 2) o = c; }
      o = o || dtProblem(t, yasak); yasak.add(o.anahtar); baglamSay[o.baglam] = (baglamSay[o.baglam] || 0) + 1; l.push(o); });
    return l;
  }
  // 0. seviye: kelimeden işarete (cevap tuşlarla). {t: HTML, v, kelime}
  function dtTaniUret() {
    const n = () => bcRast(2, 12), m = () => 10 * bcRast(1, 9), n6 = () => { const x = bcRast(2, 11); return x === 6 ? 12 : x; };   // 'altı' ifadesinde 6 yok (sesli okumada karışır)
    const eksi = [
      () => { const x = n6(); return { t: `deniz seviyesinin ${x} metre ${dtK("altı")}`, v: -x, kelime: "altı" }; },
      () => { const x = bcRast(1, 4); return { t: `zemin katın ${x} kat ${dtK("altı")}`, v: -x, kelime: "altı" }; },
      () => { const x = n6(); return { t: `0${NB}°C'nin ${x} derece ${dtK("altı")}`, v: -x, kelime: "altı" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("borç")}`, v: -x, kelime: "borç" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("gider")} yazıldı`, v: -x, kelime: "gider" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("zarar")} etti`, v: -x, kelime: "zarar" }; },
      () => { const x = n(); return { t: `${x} puan ${dtK("kaybetti")}`, v: -x, kelime: "kaybetti", degisim: true }; },
      () => { const x = n(); return { t: `sıcaklık ${x} derece ${dtK("düştü")}`, v: -x, kelime: "düştü", degisim: true }; },
      () => { const x = bcRast(1, 6); return { t: `asansör ${x} kat ${dtK("aşağı indi")}`, v: -x, kelime: "aşağı indi", degisim: true }; },
      () => { const x = m(); return { t: `kantinde ${x} TL ${dtK("harcadı")}`, v: -x, kelime: "harcadı", degisim: true }; }];
    const arti = [
      () => { const x = n(); return { t: `deniz seviyesinin ${x} metre ${dtK("üstü")}`, v: x, kelime: "üstü" }; },
      () => { const x = bcRast(1, 9); return { t: `zemin katın ${x} kat ${dtK("üstü")}`, v: x, kelime: "üstü" }; },
      () => { const x = n6(); return { t: `0${NB}°C'nin ${x} derece ${dtK("üstü")}`, v: x, kelime: "üstü" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("alacağı")} var`, v: x, kelime: "alacak" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("kâr")} etti`, v: x, kelime: "kâr" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("gelir")} yazıldı`, v: x, kelime: "gelir" }; },
      () => { const x = m(); return { t: `${x} TL ${dtK("borcunu ödedi")}`, v: x, kelime: "borcunu ödedi", degisim: true }; },
      () => { const x = n(); return { t: `${x} puan ${dtK("kazandı")}`, v: x, kelime: "kazandı", degisim: true }; },
      () => { const x = n(); return { t: `sıcaklık ${x} derece ${dtK("yükseldi")}`, v: x, kelime: "yükseldi", degisim: true }; }];
    const sifir = [() => ({ t: dtK("deniz seviyesi"), v: 0, kelime: "deniz seviyesi" }), () => ({ t: dtK("zemin kat"), v: 0, kelime: "zemin kat" }), () => ({ t: `${dtK("0 °C")} (sıfır derece)`, v: 0, kelime: "sıfır derece" })];
    const l = [...shuffle(eksi.slice()).slice(0, 4), ...shuffle(arti.slice()).slice(0, 3), pick(sifir)];   // 4 eksi + 3 artı + 1 sıfır: "çoğu eksi" diye tahmin edilmesin
    return shuffle(l.map(f => f()));
  }
  function dtKartHTML(sv, yan) {
    const kullan = new Set(sv ? sv.satir : [1, 2, 3, 4]);
    return `<div class="bc-kart dt-kart${yan ? " yan" : ""}" aria-label="Dedektifin kartı"><div class="bc-kart-bas"><span class="dt-kart-mask" aria-hidden="true">🕵️</span><b>Dedektifin kartı</b><small class="bc-kart-alt">${dtTanim(S.dt && S.dt.id).kartAlt}</small></div>
      <ol>${DT_KART.map(s => `<li data-satir="${s.n}" class="${kullan.has(s.n) ? "" : "soluk"}"><span class="bc-no">${s.n}</span><span><b>${s.b}</b> ${s.k}${yan ? "" : `<small>${s.o}</small>`}</span></li>`).join("")}</ol></div>`;
  }
  const dtTamam = (k, id) => { const SV = dtTanim(id || (S.dt && S.dt.id)).sev; return !!(k.sev[SV[SV.length - 1].no] || {}).gecti; };
  const dtZaman = (k, id) => dtTamam(k, id) && k.tekrar && Date.now() >= k.tekrar.sonraki;
  const dtMenuDurum = id => { id = id || (S.dt && S.dt.id); const k = dtKayit.get(id); return { tamam: dtTamam(k, id), zaman: dtZaman(k, id), basladi: Object.values(k.sev).some(s => (s.turlar || []).length) }; };
  const dtTekrarSev = () => { const k = dtKayit.get(); if (dtTamam(k)) return DT_SEV.length - 1;
    let i = 0; DT_SEV.forEach((sv, j) => { if (j === 0 || (k.sev[DT_SEV[j - 1].no] || {}).gecti) i = j; }); return i; };

  function openDedektif(id) {
    SES.dur(); tts.stop(); yazilidanCik();
    dtSec(id || (S.konu === "dedektif" && S.dt && S.dt.id) || (DTL()[0] || {}).id); S.dtSev = null;
    S.konu = "dedektif"; S.data = null; S.durakAsil = null; S.botBaslik = "İşlem Dedektifi"; renderNav();
    const h = dtHash(S.dt.id);
    if (location.hash.slice(1) !== h) history.replaceState(null, "", "#" + h);
    $$(".head-actions a").forEach(a => a.removeAttribute("aria-pressed"));
    $("#content").innerHTML = `<section class="konu-head bc-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">Her gün 5–8 dakika</span></div>
      <h2>🕵️ İşlem Dedektifi: ${esc(dtTanim(S.dt.id).baslik)}</h2></section><div class="panel" id="panel"></div>`;
    dtAna($("#panel"));
    S.seritGuncelle && S.seritGuncelle(); S.onKonu && S.onKonu();
    KAYIT.olay("dedektif-ac");
  }
  function dtAna(root) {
    dtYerSev(null);
    const k = dtKayit.get();
    if (dtTamam(k) && !k.tekrar) { k.tekrar = { n: 0, sonraki: Date.now() + 3 * 864e5 }; dtKayit.set(k); renderNav(); }
    const T = dtTanim(S.dt.id), on = T.oneri ? T.oneri() : null;
    const kart = (sv, i) => {
      const acik = i === 0 || !!(k.sev[DT_SEV[i - 1].no] || {}).gecti || !!((k.sev[sv.no] || {}).turlar || []).length, s = k.sev[sv.no] || {}, si = sonIki(s, BC_MIN_TUR);
      const durum = s.gecti ? `<span class="sev-rozet">✓ Geçtin</span>` : !acik ? `<span class="sev-rozet kilit">Kilitli</span>` : "";
      const bilgi = !acik ? `${DT_SEV[i - 1].ad} seviyesinde bir turda ${yuzde(BC_ESIK)} doğruya ulaşınca açılır.` : si.tur === 0 ? "Henüz tur yok. Hadi başlayalım!"
        : `${si.tur} tur · son turda ${yuzde(si.oran)} doğru${s.gecti || si.oran >= BC_ESIK ? "" : ` · hedef ${yuzde(BC_ESIK)}`}`;
      return `<div class="sev-kart${acik ? "" : " kilitli"}${s.gecti ? " gecti" : ""}"><div class="sev-no">${sv.tani ? "★" : sv.no}</div>
        <div class="sev-bilgi"><div class="sev-ad"><b>${esc(sv.ad)}</b>${durum}</div><small>${sv.aciklama} Örnek: ${sv.ornek}</small>
          ${acik && si.oran !== null ? `<div class="sev-bar" aria-hidden="true"><i style="width:${Math.round(si.oran * 100)}%"></i><b style="left:${BC_ESIK * 100}%"></b></div>` : ""}
          <span class="sev-not">${bilgi}</span></div>
        ${acik ? `<div class="bc-sev-btn"><button class="btn${s.gecti ? " ghost" : " primary"}" data-dsev="${i}">Tur başlat</button><button class="btn ghost" data-danlat="${i}">🔊 ${esc(botAd())} anlatsın</button></div>` : ""}</div>`;
    };
    const digerD = DTL().filter(d => d.id !== S.dt.id);
    root.innerHTML = `${dtZaman(k) ? `<section>${robotDer("Tekrar zamanı! Karışık seviyeden bir tur yaparsan dedektifliğin unutulmaz.")}</section>` : ""}
      <section>${robotDer(T.giris, "buyuk")}</section>
      ${on ? `<section class="dt-oneri">${robotDer(on.m, "kucuk")}<div class="row"><a class="btn ghost" href="#${on.h}">🧮 Beceri Atölyesi'ne git</a></div></section>` : ""}
      <section>${dtKartHTML(null, false)}</section>
      <div class="sev-liste">${DT_SEV.map(kart).join("")}</div>
      ${digerD.length ? `<section class="dt-bag">${digerD.map(d => { const kk = allTopics().find(x => x.id === (d.sonra || d.once)), dd = dtMenuDurum(d.id);
        return `<a class="anim-satir beceri" href="#${dtHash(d.id)}"><span class="anim-no">🕵️</span><span class="anim-ad"><b>Öbür parça: ${esc(d.ad || dtTanim(d.id).baslik)}</b><small>${kk ? `${esc(kk.baslik)} konusundan ${d.sonra ? "sonra" : "önce"}` : ""}${dd.tamam ? " · tamamlandı ✓" : dd.basladi ? " · başladın" : ""}</small></span><span class="anim-oyna">→</span></a>`; }).join("")}</section>` : ""}`;
    $$("[data-dsev]", root).forEach(b => b.onclick = () => dtBasla(root, +b.dataset.dsev));
    $$("[data-danlat]", root).forEach(b => b.onclick = () => dtAnlat(root, +b.dataset.danlat, () => dtTur(root, +b.dataset.danlat)));
  }
  const dtBasla = (root, si) => { const k = dtKayit.get(); if (k.anlat[DT_SEV[si].no]) return dtTur(root, si); dtAnlat(root, si, () => dtTur(root, si)); };
  // Pisi anlatıyor (her seviyeye ilk girişte; sonra "🔊 … anlatsın"): Beceri'nin anlatımıyla aynı düzen
  const dtProb = (metin, soru) => `<div class="dt-problem"><p>${metin}</p><p class="dt-soru">${soru}</p></div>`;
  const DT_ANLAT_TAM = {
    0: () => [
      { s: "Merhaba dedektif! Problemlerde sayılar <mark>kelimelerle saklanır</mark>. Önce onları bulalım.", satir: 1, g: dtProb(`Dalgıç deniz seviyesinin 8 metre ${dtK("altında")}.`, "") },
      { s: "Altı, borç, düştü, kaybetti, harcadı gibi kelimeler <mark>eksi</mark> demektir. Deniz seviyesinin sekiz metre altı, eksi sekiz.", satir: 1, g: bcEsit(`<span class="dt-ifade">8 m ${dtK("altı")}</span>`, bcKap(-8, { parla: true })) },
      { s: "Üstü, yükseldi, kazandı, yükledi gibi kelimeler <mark>artı</mark> demektir. On iki puan kazandı, artı on iki.", satir: 1, g: bcEsit(`<span class="dt-ifade">12 puan ${dtK("kazandı")}</span>`, bcKap(12, { parla: true, acik: true })) },
      { s: "Deniz seviyesi ve zemin kat <mark>başlangıç noktasıdır</mark>: sıfır.", satir: 1, g: bcEsit(`<span class="dt-ifade">${dtK("zemin kat")}</span>`, bcKap(0)) }],
    1: () => [
      { s: "Bir problem okuyalım. Dedektif önce <mark>soruya</mark> bakar: öğlen kaç derece? Yani <mark>son durum</mark> soruluyor.", satir: 2, g: dtProb(`Sabah hava sıcaklığı 3${NB}°C idi. Öğlene kadar 5 derece ${dtK("düştü")}.`, "<mark>Öğlen hava sıcaklığı</mark> kaç derece oldu?") },
      { s: "Başlangıç artı üç. Beş derece düştü, yani değişim <mark>eksi beş</mark>.", satir: 1, g: `<div class="bc-satir">${bcKap(3, { acik: true })} ${bcOp("+")} ${bcKap(-5, { parla: true })}</div>` },
      { s: "Son durum için <mark>başlangıç artı değişim</mark>: toplama yaparız.", satir: 2, g: bcBuyukYaz(dtIfade(3, "+", -5)) },
      { s: "Hesaplamadan önce tahmin: sıcaklık düştü, öyleyse öğlen <mark>daha soğuk</mark> olmalı.", satir: 4, g: bcSd(3, -5) },
      { s: "Pisi'nin kartıyla hesapla: sonuç <mark>eksi iki</mark>. Tahminimiz tuttu, daha soğuk!", satir: 4, g: bcEsit(dtIfade(3, "+", -5), bcKap(-2, { parla: true })) }],
    2: () => [
      { s: "Bu kez soruda <mark>fark</mark> kelimesi var. İki değer arasındaki fark soruluyor.", satir: 3, g: dtProb(`Aynı hizada bir martı deniz seviyesinin 10 metre ${dtK("üstünde")}, bir balık 6 metre ${dtK("altında")}.`, "Martı ile balık arasındaki <mark>yükseklik farkı</mark> kaç metre?") },
      { s: "Martı <mark>artı on</mark>, balık <mark>eksi altı</mark>. Büyük olan artı on.", satir: 1, g: `<div class="bc-satir">${bcKap(10, { acik: true, parla: true })} ${bcOp("-")} ${bcKap(-6)}</div>` },
      { s: "Fark için <mark>büyük sayıdan küçük sayıyı, işaretleriyle birlikte çıkar</mark>: artı on eksi, eksi altı.", satir: 3, g: bcBuyukYaz(dtIfade(10, "-", -6)) },
      { s: "Çıkarmayı toplamaya çevir: on artı altı, <mark>on altı</mark>. Fark hep artıdır.", satir: 3, g: `<div class="bc-donusum">${bcSatir1({ a: 10, b: -6, op: "-" }).replace("bc-satir", "bc-satir eski")}${bcSatir2({ a: 10, b: -6, op: "-" })}</div>` }],
    3: () => [
      { s: "Bu seviyede problemler karışık. Dedektif her soruda önce şunu sorar: <mark>son durum mu, fark mı?</mark>", satir: 1, g: bcBuyukYaz("🕵️ ?") },
      { s: "Bir başlangıç var ve sonra bir şey değiştiyse: <mark>başlangıç artı değişim</mark>.", satir: 2, g: bcBuyukYaz(dtIfade(-4, "+", 6)) },
      { s: "İki değer arasındaki fark ya da ne kadar değiştiği soruluyorsa: <mark>büyük sayıdan küçük sayıyı işaretleriyle çıkar</mark>.", satir: 3, g: bcBuyukYaz(dtIfade(5, "-", -3)) },
      { s: "Sonra tahmin et, en son hesapla. <mark>Sıra hep aynı.</mark>", satir: 4, g: bcBuyukYaz("1 → 2 → 3 → 4") }]
  };
  // ---------- İşlem Dedektifi: Çarpma ve bölme parçası (u1k7'nin arkasında; 7 Aralık 2026) ----------
  // u1k7'nin "Çarp mı, Böl mü?" kavramı (kitap s. 74–76): aynı değişim tekrar ediyorsa çarp; bir toplamı eşit parçalara ayırıyorsan ya da "kaç kere?"
  // diye soruyorsan böl. Bağlamlar kitaptan: klima kumandası (s. 73), metro kartı (s. 74), maden asansörü (s. 76); dalgıç, sıcaklık, oyun puanı benzerleri.
  // Karışık seviyede "farklı değişimler art arda → topla" problemi de gelir (Ela'nın "hangi işlem" karışıklığı). Cevap değişimdir; konum gibi gösterilmez.
  const DT_SEV_CB = [
    { no: 1, ad: "Tekrar → çarp", tip: ["carp", "carp", "carp", "carp", "bol", "bol"], satir: [1, 2, 3, 4], ornek: "her basışta 2 °C düşüyor, 4 kez bastı → 4 · (−2)", aciklama: "Aynı değişim tekrar ediyor: kaç kere · değişim. Arada bölme problemi de gelir." },
    { no: 2, ad: "Paylaştır → böl", tip: ["bol", "bol", "bol", "bol", "carp", "carp"], satir: [1, 2, 3, 4], ornek: "8 saniyede 24 m indi → (−24) ÷ 8", aciklama: "Bir toplam eşit parçalara ayrılıyor ya da “kaç kere?” soruluyor: böl. Arada çarpma problemi de gelir." },
    { no: 3, ad: "Karışık", tip: ["carp", "carp", "bol", "bol", "topla", "topla"], satir: [1, 2, 3, 4], ornek: "çarp, böl ve topla karışık", aciklama: "Dedektif önce bulur: tekrar mı, paylaştırma mı, yoksa farklı değişimler mi?" }
  ];
  const DT_KART_CB = [
    { n: 1, b: "Her sayıya işaretini ver.", k: "Düştü, indi, harcadı, kaybetti → eksi. Yükseldi, çıktı, yükledi, kazandı → artı. Tekrar sayısı artıdır.", o: "her basışta 2 derece düşüyor → −2" },
    { n: 2, b: "Aynı değişim tekrar ediyorsa çarp.", k: "Tekrar sayısı · bir seferki değişim. Değişimler farklıysa çarpma yok: toplama (+).", o: "6 kez −7 TL → 6 · (−7)" },
    { n: 3, b: "Paylaştırma varsa ya da soru “kaç kez?” diye soruyorsa böl.", k: "Toplam ÷ parça sayısı ya da toplam ÷ bir seferki değişim.", o: "8 saniyede −24 m → (−24) ÷ 8" },
    { n: 4, b: "Önce sonucun işaretini tahmin et, sonra hesapla.", k: "Çarpma ve bölmede aynı işaret → artı, farklı işaret → eksi.", o: "Hesapta Pisi'nin kartı" }
  ];
  // Çarpma bağlamları: n (kaç kere, artı), d (bir seferki değişim, işaretli). {metin, soru, birim, anlam(r)}
  const DT_CARP = {
    klima: () => { const [ad] = pick(dtAdlar), n = bcRast(2, 6), d = dtSg() * bcRast(1, 3);
      return { n, d, metin: `Klimanın ${d < 0 ? "mavi" : "kırmızı"} tuşuna her basışta sıcaklık ${Math.abs(d)} derece ${dtK(d < 0 ? "düşüyor" : "yükseliyor")}. ${ad} tuşa ${n} kez bastı.`, soru: `Sıcaklıktaki <mark>toplam değişim</mark> kaç derece? İşaretiyle yaz.`, birim: "derece",
        anlam: r => `sıcaklık ${Math.abs(r)} derece ${r < 0 ? "düştü" : "yükseldi"}` }; },
    metro: () => { const [ad, adin] = pick(dtAdlar), n = bcRast(2, 9), harca = Math.random() < .75, d = harca ? -bcRast(3, 9) : pick([5, 10]);
      return { n, d, metin: harca ? `${adin} metro kartından her binişte ${-d} TL ${dtK("düşüyor")}. ${ad} bu hafta ${n} kez metroya bindi.` : `${ad} her hafta metro kartına ${d} TL ${dtK("yükledi")}. Bunu ${n} hafta yaptı.`, soru: `Kartındaki paranın <mark>toplam değişimi</mark> kaç TL? İşaretiyle yaz.`, birim: "TL",
        anlam: r => `kartındaki para ${Math.abs(r)} TL ${r < 0 ? "azaldı" : "arttı"}` }; },
    dalgic: () => { const n = bcRast(2, 8), d = -bcRast(2, 5);
      return { n, d, metin: `Bir dalgıç her dakika ${-d} metre ${dtK("aşağı iniyor")}. ${n} dakika boyunca indi.`, soru: `Dalgıcın yerindeki <mark>toplam değişim</mark> kaç metre? İşaretiyle yaz.`, birim: "metre", anlam: r => `${-r} metre aşağı indi` }; },
    maden: () => { const n = bcRast(3, 9), d = -bcRast(2, 6);
      return { n, d, metin: `Maden asansörü her saniye ${-d} metre ${dtK("aşağı iniyor")}. Asansör ${n} saniye indi.`, soru: `Asansörün yerindeki <mark>toplam değişim</mark> kaç metre? İşaretiyle yaz.`, birim: "metre", anlam: r => `${-r} metre aşağı indi` }; },
    puan: () => { const [ad] = pick(dtAdlar), n = bcRast(2, 6), kayip = Math.random() < .7, d = kayip ? -bcRast(2, 5) : bcRast(2, 5);
      return { n, d, metin: kayip ? `Bir oyunda her yanlış cevap ${-d} puan ${dtK("kaybettiriyor")}. ${ad} ${n} yanlış yaptı.` : `Bir oyunda her doğru cevap ${d} puan ${dtK("kazandırıyor")}. ${ad} ${n} doğru yaptı.`, soru: `${ad} için <mark>toplam puan değişimi</mark> kaç? İşaretiyle yaz.`, birim: "puan",
        anlam: r => `puanı ${Math.abs(r)} ${r < 0 ? "azaldı" : "arttı"}` }; }
  };
  // Bölme bağlamları: T (toplam değişim, işaretli) ÷ b. "pay": parça sayısına paylaştır (b artı, cevap bir parçadaki değişim);
  // "kac": kaç kere (b bir seferki değişim, işaretli; cevap artı). {T, b, metin, soru, birim, anlam(r)}
  const DT_BOL = {
    maden: () => { const b = bcRast(3, 9), q = bcRast(2, 6), T = -b * q;
      return { T, b, tur: "pay", metin: `Maden asansörü ${b} saniyede eşit hızla toplam ${-T} metre ${dtK("aşağı indi")}.`, soru: `Asansörün <mark>her saniyedeki değişimi</mark> kaç metre? İşaretiyle yaz.`, birim: "metre", anlam: r => `her saniye ${-r} metre aşağı` }; },
    sicaklik: () => { const b = bcRast(2, 6), q = bcRast(2, 5), dus = Math.random() < .7, T = (dus ? -1 : 1) * b * q;
      return { T, b, tur: "pay", metin: `Hava sıcaklığı ${b} saatte eşit olarak toplam ${Math.abs(T)} derece ${dtK(dus ? "düştü" : "yükseldi")}.`, soru: `Sıcaklığın <mark>her saatteki değişimi</mark> kaç derece? İşaretiyle yaz.`, birim: "derece", anlam: r => `her saat ${Math.abs(r)} derece ${r < 0 ? "düştü" : "yükseldi"}` }; },
    balon: () => { const b = bcRast(2, 6), q = bcRast(2, 9), T = b * q;
      return { T, b, tur: "pay", metin: `Bir sıcak hava balonu ${b} dakikada eşit hızla toplam ${T} metre ${dtK("yükseldi")}.`, soru: `Balonun <mark>her dakikadaki değişimi</mark> kaç metre? İşaretiyle yaz.`, birim: "metre", anlam: r => `her dakika ${r} metre yukarı` }; },
    metro: () => { const [ad, adin] = pick(dtAdlar), u = bcRast(3, 9), n = bcRast(2, 9), b = -u, T = b * n;
      return { T, b, tur: "kac", metin: `${adin} metro kartından bu hafta toplam ${-T} TL ${dtK("düştü")}. Her binişte ${u} TL ${dtK("düşüyor")}.`, soru: `${ad} bu hafta <mark>kaç kez</mark> metroya bindi?`, birim: "", anlam: r => `${r} kez bindi` }; },
    dalgic: () => { const u = bcRast(2, 5), n = bcRast(2, 8), b = -u, T = b * n;
      return { T, b, tur: "kac", metin: `Bir dalgıç her dakika ${u} metre ${dtK("aşağı iniyor")}. Toplam ${-T} metre ${dtK("aşağı indi")}.`, soru: `Dalgıç <mark>kaç dakika</mark> indi?`, birim: "", anlam: r => `${r} dakika indi` }; },
    puan: () => { const [ad] = pick(dtAdlar), u = bcRast(2, 5), n = bcRast(2, 6), b = -u, T = b * n;
      return { T, b, tur: "kac", metin: `Bir oyunda her yanlış cevap ${u} puan ${dtK("kaybettiriyor")}. ${ad} toplam ${-T} puan ${dtK("kaybetti")}.`, soru: `${ad} <mark>kaç yanlış</mark> yaptı?`, birim: "", anlam: r => `${r} yanlış yaptı` }; }
  };
  // Topla (karışık seviye): iki farklı değişim art arda (ikisi eşit değil: "tekrar" sanılmasın)
  const DT_TOPLA = {
    klima: () => { let a = dtSg() * bcRast(1, 4), b = dtSg() * bcRast(2, 6); if (a === b) b += Math.sign(b); if (a + b === 0) b += Math.sign(b);
      const sz = v => `${Math.abs(v)} derece ${dtK(v < 0 ? "düştü" : "yükseldi")}`;
      return { a, b, metin: `Klimayla oda sıcaklığı önce ${sz(a)}, sonra ${sz(b)}.`, soru: `Sıcaklıktaki <mark>toplam değişim</mark> kaç derece? İşaretiyle yaz.`, birim: "derece", anlam: r => `sıcaklık toplamda ${Math.abs(r)} derece ${r < 0 ? "düştü" : "yükseldi"}` }; },
    dalgic: () => { let a = -bcRast(2, 6), b = dtSg() * bcRast(2, 6); if (a === b) b -= 1; if (a + b === 0) b -= 1;
      const sz = (v, ilk) => `${Math.abs(v)} metre ${dtK(v < 0 ? (ilk ? "aşağı indi" : "daha aşağı indi") : "yukarı çıktı")}`;
      return { a, b, metin: `Bir dalgıç önce ${sz(a, true)}, sonra ${sz(b, false)}.`, soru: `Dalgıcın yerindeki <mark>toplam değişim</mark> kaç metre? İşaretiyle yaz.`, birim: "metre", anlam: r => `toplamda ${Math.abs(r)} metre ${r < 0 ? "aşağı" : "yukarı"}` }; },
    metro: () => { const [ad] = pick(dtAdlar), a = 10 * bcRast(2, 5), b = -bcRast(3, 9);
      return { a, b, metin: `${ad} metro kartına ${a} TL ${dtK("yükledi")}. Sonra metroya binince kartından ${-b} TL ${dtK("düştü")}.`, soru: `Kartındaki paranın <mark>toplam değişimi</mark> kaç TL? İşaretiyle yaz.`, birim: "TL", anlam: r => `kartındaki para ${Math.abs(r)} TL ${r < 0 ? "azaldı" : "arttı"}` }; }
  };
  // Problem: {tip: carp|bol|topla, baglam, metin, soru, birim, p: {a, b, op: "*"|"/"|"+"}, r, secenek: [[html, dogru, hata]], anlam, neden}
  const cbIs = v => bcSay(v, { parantez: v < 0, isaretli: false });
  const cbIfade = (a, op, b) => `${cbIs(a)} ${bcX(op)} ${cbIs(b)}`;
  const cbIfadeDuz = (a, op, b) => `${a < 0 ? `(${sayiYaz(a)})` : a} ${{ "*": "·", "/": "÷", "+": "+" }[op]} ${b < 0 ? `(${sayiYaz(b)})` : b}`;
  function cbProblem(tip, yasak) {
    for (let d = 0; d < 60; d++) {
      const B = tip === "carp" ? DT_CARP : tip === "bol" ? DT_BOL : DT_TOPLA, baglam = pick(Object.keys(B)), x = B[baglam]();
      let o;
      if (tip === "carp") { const p = { a: x.n, b: x.d, op: "*" };
        o = { ...x, tip, baglam, p, r: x.n * x.d, secenek: [[cbIfade(x.n, "*", x.d), 1], [cbIfade(x.n, "*", -x.d), 0, "isaret"], [cbIfade(x.n, "+", x.d), 0, "topla"]] }; }
      else if (tip === "bol") { const p = { a: x.T, b: x.b, op: "/" };
        o = { ...x, tip, baglam, p, r: x.T / x.b, secenek: [[cbIfade(x.T, "/", x.b), 1], [cbIfade(x.T, "*", x.b), 0, "carp"], x.tur === "kac" ? [cbIfade(x.T, "/", -x.b), 0, "isaret"] : [cbIfade(-x.T, "/", x.b), 0, "isaret"]] }; }
      else { const p = { a: x.a, b: x.b, op: "+" };
        o = { ...x, tip, baglam, p, r: x.a + x.b, secenek: [[cbIfade(x.a, "+", x.b), 1], [cbIfade(x.a, "*", x.b), 0, "carp"], [cbIfade(x.a, "+", -x.b), 0, "isaret"]] }; }
      const an = `cb:${tip}:${baglam}:${o.p.a}:${o.p.b}`;
      if (yasak.has(an) || o.r === 0) continue;
      o.anahtar = an; o.secenek = shuffle(o.secenek);
      return o;
    }
    return null;
  }
  function cbTurUret(sv, k) {
    const yasak = new Set(k.son), l = [], say = {};
    shuffle(sv.tip.slice()).forEach(t => { let o = null;
      for (let j = 0; j < 8 && !o; j++) { const c = cbProblem(t, yasak); if (c && (say[c.baglam + t] || 0) < 1 && (say[c.baglam] || 0) < 2) o = c; }
      o = o || cbProblem(t, yasak) || cbProblem(t, new Set()); yasak.add(o.anahtar); say[o.baglam] = (say[o.baglam] || 0) + 1; say[o.baglam + t] = 1; l.push(o); });
    return l;
  }
  const DT_ANLAT_CB = {
    1: () => [
      { s: "Merhaba dedektif! Bu kez problemlerde <mark>aynı şey tekrar tekrar</mark> oluyor.", satir: 2, g: dtProb(`Klimanın mavi tuşuna her basışta sıcaklık 2 derece ${dtK("düşüyor")}. Seda tuşa 4 kez bastı.`, "Sıcaklık <mark>toplam kaç derece değişti?</mark>") },
      { s: "Bir seferki değişim: iki derece düşüyor, yani <mark>eksi iki</mark>. Kaç kez oldu? Metinde yazıyor: <mark>dört kez</mark>.", satir: 1, g: `<div class="bc-satir">${bcKap(4, { acik: true })} <span class="bc-op">kez</span> ${bcKap(-2, { parla: true })}</div>` },
      { s: "Aynı değişim tekrar ediyorsa <mark>çarparız</mark>: dört kere eksi iki.", satir: 2, g: bcBuyukYaz(cbIfade(4, "*", -2)) },
      { s: "Tahmin: işaretler farklı, sonuç <mark>eksi</mark> olmalı. Sıcaklık düştü, mantıklı.", satir: 4, g: bcBuyukYaz(`${bcSay(-2, { parantez: true })} + ${bcSay(-2, { parantez: true })} + ${bcSay(-2, { parantez: true })} + ${bcSay(-2, { parantez: true })}`) },
      { s: "Hesap: dört kere iki, sekiz. Sonuç <mark>eksi sekiz</mark>: sıcaklık sekiz derece düştü.", satir: 4, g: bcEsit(cbIfade(4, "*", -2), bcKap(-8, { parla: true })) }],
    2: () => [
      { s: "Bu kez bir toplam var ve onu <mark>eşit parçalara</mark> ayırıyoruz.", satir: 3, g: dtProb(`Maden asansörü 8 saniyede eşit hızla toplam 24 metre ${dtK("aşağı indi")}.`, "Asansörün yüksekliği <mark>her saniye kaç metre</mark> değişti?") },
      { s: "Toplam değişim: yirmi dört metre aşağı, yani <mark>eksi yirmi dört</mark>. Sekiz saniyeye paylaştırıyoruz.", satir: 1, g: `<div class="bc-satir">${bcKap(-24, { parla: true })} <span class="bc-op">→</span> 8 parça</div>` },
      { s: "Paylaştırıyorsak <mark>böleriz</mark>: eksi yirmi dört bölü sekiz. Sonuç eksi üç.", satir: 3, g: bcEsit(cbIfade(-24, "/", 8), bcKap(-3, { parla: true })) },
      { s: "Soru “kaç kez?” diye sorarsa da böleriz. Toplam eksi yirmi dört, her saniye eksi üç ise: <mark>sekiz kere</mark>. İşaretler aynı, sonuç artı.", satir: 3, g: bcEsit(cbIfade(-24, "/", -3), bcKap(8, { parla: true, acik: true })) }],
    3: () => [
      { s: "Bu seviyede problemler karışık. Dedektif önce sorar: <mark>ne oluyor?</mark>", satir: 1, g: bcBuyukYaz("🕵️ ?") },
      { s: "Aynı değişim tekrar ediyorsa: <mark>çarp</mark>. Dört kez iki derece düştü.", satir: 2, g: bcBuyukYaz(cbIfade(4, "*", -2)) },
      { s: "Bir toplam eşit parçalara ayrılıyorsa ya da “kaç kere?” soruluyorsa: <mark>böl</mark>.", satir: 3, g: bcBuyukYaz(cbIfade(-24, "/", 8)) },
      { s: "Değişimler farklıysa çarpma yok: <mark>topla</mark>. Önce iki derece düştü, sonra beş derece yükseldi.", satir: 2, g: bcBuyukYaz(cbIfade(-2, "+", 5)) }]
  };
  // ---------- İşlem Dedektifi: Kesirli parça (u1k11'in arkasında; 7 Aralık 2026) ----------
  // u1k9 "Bir sayının kesrini bulma: çarp" (s. 91: harçlığın 1/5'i → 1800 · 1/5; halı, köstebek) ve u1k11 "Bölme: içinde kaç tane sığar?" (s. 102 sirke, kablo, kurdele; eşit paylaştırma).
  // Karışık seviyede "parçalar birleşiyor / biri ayrılıyor → topla, çıkar" (Ela'nın "hangi işlem" karışıklığı). Miktarlar artı; işaret tam sayı parçalarında çalışıldı.
  // Hesap: sonuç tam sayıysa tuş takımı, değilse kesir kutuları; yanda Pisi'nin "Hangi kural? (bölme)" kartı, teşhis o becerinin soru üreticisinden (krSoru / pdSoru).
  const DT_SEV_KS = [
    { no: 1, ad: "Kesri kadarı → çarp", tip: ["carp", "carp", "carp", "carp", "bol", "bol"], satir: [1, 2, 4], ornek: fx("600 TL'nin [[1/4]]'i → 600 · [[1/4]]"), aciklama: "Bir çokluğun kesri kadarı soruluyor ya da aynı miktar tekrar ediyor: çarp. Arada bölme problemi de gelir." },
    { no: 2, ad: "Kaç tane sığar → böl", tip: ["bol", "bol", "bol", "bol", "carp", "carp"], satir: [1, 2, 4], ornek: fx("6 litre, [[1/2]] litrelik şişeler → 6 ÷ [[1/2]]"), aciklama: "“İçinde kaç tane sığar?” ya da eşit paylaştırma: böl. Arada çarpma problemi de gelir." },
    { no: 3, ad: "Karışık", tip: ["carp", "carp", "bol", "bol", "topla", "topla"], satir: [1, 2, 3, 4], ornek: "çarp, böl, topla ve çıkar karışık", aciklama: "Dedektif önce bulur: kesri kadarı mı, kaç tane sığar mı, yoksa toplam ya da kalan mı soruluyor?" }
  ];
  const DT_KART_KS = [
    { n: 1, b: "Bir çokluğun kesri kadarı soruluyorsa çarp.", k: "Sayının kesri = sayı · kesir (kesirden sonra …'i, …'si, …'ü eki). Aynı miktar tekrar ediyorsa da çarp.", o: fx("600'ün [[1/4]]'i = 600 · [[1/4]]") },
    { n: 2, b: "“İçinde kaç tane sığar?” ya da eşit paylaştırma varsa böl.", k: "Önce toplam yazılır: toplam ÷ bir şişenin miktarı ya da toplam ÷ kaç eş paya ayrıldığı.", o: fx("6 ÷ [[1/2]] = 12 şişe") },
    { n: 3, b: "Toplam soruluyorsa topla, kalan soruluyorsa çıkar.", k: "Miktarlar birleşiyorsa topla, bir miktar eksiliyorsa çıkar. Önce payda kapısı.", o: fx("[[1/2]] + [[1/4]] = [[3/4]]") },
    { n: 4, b: "Hesapta Pisi'nin kuralı.", k: "Çarpmada pay paya, payda paydaya. Bölmede koru, çevir, ters çevir.", o: fx("[[2/3]] ÷ [[4/5]] = [[2/3]] · [[5/4]]") }
  ];
  const kdF = (p, q) => q === 1 ? String(p) : `[[${p}/${q}]]`;   // ham metin ([[ ]] fx ile çizilir, krSay ile okunur)
  const kdIy = (a, belirtme) => (belirtme ? ["", "ini", "sini", "ünü", "ünü", "ini", "sını", "sini", "ini", "unu"] : ["", "i", "si", "ü", "ü", "i", "sı", "si", "i", "u"])[a];   // [[1/4]]'ini, [[2/3]]'sini
  const kdYal = n => { for (;;) { const x = bcRast(1, n - 1); if (ebob(x, n) === 1) return x; } };
  // Bağlamlar: {p: {a, b, c, d, op}, metin, soru, birim, anlam(rHam), tur?}; a/b ve c/d kesir (b ya da d = 1 → tam sayı)
  const KD_CARP = {
    harclik: () => { const [ad] = pick(dtAdlar), b = pick([2, 4, 5, 10]), a = kdYal(b), t = bcRast(2, 9), n = b * t * 10, yer = pick(["kitaba", "kırtasiyeye", "sinemaya"]);
      return { p: { a: n, b: 1, c: a, d: b, op: "*" }, metin: `${ad} ${n} TL harçlığının ${dtK(`${kdF(a, b)}'${kdIy(a, true)}`)} ${yer} harcadı.`, soru: `${ad} ${yer} <mark>kaç TL</mark> harcadı?`, birim: "TL", anlam: r => `${ad} ${yer} ${r} TL harcadı` }; },
    hali: () => { const b = bcRast(2, 6), a = kdYal(b), n = b * bcRast(2, 8);
      return { p: { a: n, b: 1, c: a, d: b, op: "*" }, metin: `Bir halının alanı ${n} metrekare. Robot süpürge halının ${dtK(`${kdF(a, b)}'${kdIy(a, true)}`)} süpürdü.`, soru: `Robot süpürge <mark>kaç metrekare</mark> süpürdü?`, birim: "m²", anlam: r => `robot süpürge ${r} metrekare süpürdü` }; },
    sut: () => { const [ad] = pick(dtAdlar), b = bcRast(2, 5), a = kdYal(b), d = bcRast(2, 5), c = kdYal(d);
      return { p: { a, b, c, d, op: "*" }, metin: `Sürahide ${kdF(a, b)} litre süt var. ${ad} sütün ${dtK(`${kdF(c, d)}'${kdIy(c, true)}`)} içti.`, soru: `${ad} <mark>kaç litre</mark> süt içti?`, birim: "litre", anlam: r => `${ad} ${r} litre süt içti` }; },
    kumas: () => { const a = bcRast(2, 6), b = 1, d = bcRast(2, 5), c = kdYal(d);
      return { p: { a, b, c, d, op: "*" }, metin: `Bir terzinin ${kdF(a, b)} metre kumaşı var. Kumaşın ${dtK(`${kdF(c, d)}'${kdIy(c, true)}`)} kullanarak yastık dikti.`, soru: `Yastık için <mark>kaç metre</mark> kumaş kullandı?`, birim: "metre", anlam: r => `yastık için ${r} metre kumaş kullandı` }; },
    kostebek: () => { const b = bcRast(2, 5), a = kdYal(b), n = bcRast(2, 8);
      return { p: { a: n, b: 1, c: a, d: b, op: "*" }, metin: `Bir köstebek ${dtK("her dakika")} ${kdF(a, b)} metre kazıyor. ${n} dakika boyunca kazdı.`, soru: `Köstebek <mark>toplam kaç metre</mark> kazdı?`, birim: "metre", anlam: r => `köstebek toplam ${r} metre kazdı`, tekrar: true }; }
  };
  const KD_BOL = {
    sirke: () => { const k = bcRast(2, 4), n = bcRast(2, 9);
      return { p: { a: n, b: 1, c: 1, d: k, op: "/" }, tur: "sigar", metin: `${n} litre sirke ${dtK(`${kdF(1, k)} litrelik şişelere`)} dolduruluyor.`, soru: `<mark>Kaç şişe</mark> dolar?`, birim: "şişe", anlam: r => `${r} şişe dolar` }; },
    kablo: () => { const q = pick([2, 4]), p = kdYal(q), r = q * pick([2, 3]);
      return { p: { a: p, b: q, c: 1, d: r, op: "/" }, tur: "sigar", metin: `Bir elektrik ustası ${kdF(p, q)} metre kabloyu ${dtK(`${kdF(1, r)} metrelik parçalara`)} ayırıyor.`, soru: `<mark>Kaç parça</mark> elde eder?`, birim: "parça", anlam: x => `${x} parça elde eder` }; },
    kurdele: () => { const [, adin] = pick(dtAdlar), b = bcRast(2, 4); let a; do a = bcRast(1, 2 * b - 1); while (ebob(a, b) > 1 || a === b); const n = a * bcRast(1, Math.max(1, Math.floor(9 / a)));
      return { p: { a: n, b: 1, c: a, d: b, op: "/" }, tur: "sigar", metin: `${adin} ${n} metre kurdelesi var. Her hediye paketi için ${kdF(a, b)} metre kurdele gerekiyor.`, soru: `Kurdele <mark>kaç pakete ${dtK("yeter")}</mark>?`, birim: "paket", anlam: x => `${x} paket süsleyebilir` }; },
    pizza: () => { const b = pick([2, 3, 4, 6, 8]), a = kdYal(b), k = bcRast(2, 4);
      return { p: { a, b, c: k, d: 1, op: "/" }, tur: "pay", metin: `${kdF(a, b)} pizzayı ${dtK(`${k} arkadaş eşit paylaştı`)}.`, soru: `Her biri <mark>kaç pizza</mark> aldı? Kesirle yaz.`, birim: "pizza", anlam: x => `her biri ${x} pizza aldı` }; },
    su: () => { const b = pick([2, 3, 4]), a = b === 2 ? 1 : b - 1, k = bcRast(2, 3);
      return { p: { a, b, c: k, d: 1, op: "/" }, tur: "pay", metin: `${kdF(a, b)} litre su ${dtK(`${k} bardağa eşit olarak`)} dağıtıldı.`, soru: `Bir bardakta <mark>kaç litre</mark> su var?`, birim: "litre", anlam: x => `bir bardakta ${x} litre su var` }; }
  };
  const KD_TOPLA = {
    odev: () => { const [ad] = pick(dtAdlar), [b, d] = shuffle(pick([[2, 4], [3, 6], [2, 6], [4, 8], [5, 5], [4, 4]])), a = kdYal(b), c = kdYal(d);
      return { p: { a, b, c, d, op: "+" }, metin: `${ad} ödevine ${kdF(a, b)} saat, kitap okumaya ${kdF(c, d)} saat ayırdı.`, soru: `${dtK("Toplam")} <mark>kaç saat</mark> ayırdı?`, birim: "saat", anlam: r => `toplam ${r} saat ayırdı` }; },
    kumas: () => { const [b, d] = shuffle(pick([[2, 4], [3, 6], [4, 8], [3, 3], [5, 10]])), a = kdYal(b), c = kdYal(d);
      return { p: { a, b, c, d, op: "+" }, metin: `Bir terzi önce ${kdF(a, b)} metre, sonra ${kdF(c, d)} metre kumaş kullandı.`, soru: `${dtK("Toplam")} <mark>kaç metre</mark> kumaş kullandı?`, birim: "metre", anlam: r => `toplam ${r} metre kumaş kullandı` }; },
    su: () => { const [ad] = pick(dtAdlar), b = bcRast(3, 8), a = kdYal(b), c = kdYal(b); if (c >= a) return null;
      return { p: { a, b, c, d: b, op: "-" }, metin: `Şişede ${kdF(a, b)} litre su vardı. ${ad} ${dtK(`${kdF(c, b)} litre`)} su içti.`, soru: `Şişede <mark>kaç litre su ${dtK("kaldı")}</mark>?`, birim: "litre", anlam: r => `şişede ${r} litre su kaldı` }; }
  };
  const kdIfade = (p, op, ters) => { const L = kdF(ters ? p.c : p.a, ters ? p.d : p.b), R = kdF(ters ? p.a : p.c, ters ? p.b : p.d); return `${L} ${{ "*": "·", "/": "÷", "+": "+", "-": "−" }[op]} ${R}`; };
  function kdProblem(tip, yasak) {
    for (let dn = 0; dn < 80; dn++) {
      const B = tip === "carp" ? KD_CARP : tip === "bol" ? KD_BOL : KD_TOPLA, baglam = pick(Object.keys(B)), x = B[baglam]();
      if (!x) continue;
      const p = x.p, D = ekok(p.b, p.d);
      const P = p.op === "*" ? p.a * p.c : p.op === "/" ? p.a * p.d : p.op === "+" ? p.a * (D / p.b) + p.c * (D / p.d) : p.a * (D / p.b) - p.c * (D / p.d);
      const Q = p.op === "*" ? p.b * p.d : p.op === "/" ? p.b * p.c : D, g = ebob(P, Q);
      if (P <= 0 || P / g > 999 || (tip === "topla" && Q / g === 1)) continue;
      let sec;
      if (tip === "carp") sec = [[kdIfade(p, "*"), 1], [kdIfade(p, "/"), 0, "bol"], [kdIfade(p, "+"), 0, "topla"]];
      else if (tip === "bol") sec = [[kdIfade(p, "/"), 1], [kdIfade(p, "*"), 0, "carp"], [kdIfade(p, "/", true), 0, "sira"]];
      else if (p.op === "+") sec = [[kdIfade(p, "+"), 1], [kdIfade(p, "*"), 0, "carp"], [kdIfade(p, "/"), 0, "bol"]];
      else sec = [[kdIfade(p, "-"), 1], [kdIfade(p, "*"), 0, "carp"], [kdIfade(p, "-", true), 0, "sira"]];
      const an = `kd:${tip}:${baglam}:${p.a}/${p.b}:${p.c}/${p.d}`;
      if (yasak.has(an)) continue;
      return { ...x, tip, baglam, P: P / g, Q: Q / g, anahtar: an, secenek: shuffle(sec) };
    }
    return null;
  }
  function kdTurUret(sv, k) {
    const yasak = new Set(k.son), l = [], say = {};
    shuffle(sv.tip.slice()).forEach(t => { let o = null;
      for (let j = 0; j < 8 && !o; j++) { const c = kdProblem(t, yasak); if (c && (say[c.baglam + t] || 0) < 1) o = c; }
      o = o || kdProblem(t, yasak) || kdProblem(t, new Set()); yasak.add(o.anahtar); say[o.baglam + t] = 1; l.push(o); });
    const i0 = l.findIndex(o => o.tip === sv.tip[0]); if (i0 > 0) [l[0], l[i0]] = [l[i0], l[0]];   // ilk problem seviyenin asıl türünden
    return l;
  }
  const DT_ANLAT_KS = {
    1: () => [
      { s: "Merhaba dedektif! Bu kez problemlerde <mark>kesirler</mark> var. İlk soru yine aynı: ne oluyor?", satir: 1, g: dtProb(fx(`Yiğit 600 TL harçlığının ${dtK("[[1/4]]'ini")} kitaba harcadı.`), "Kitaba <mark>kaç TL</mark> harcadı?") },
      { s: "Harçlığın <mark>dörtte biri</mark> kadarı soruluyor. Bir çokluğun kesri kadarı soruluyorsa <mark>çarparız</mark>.", satir: 1, g: bcBuyukYaz(`600 · ${ksF(1, 4)}`) },
      { s: "Altı yüzün dörtte biri: altı yüz çarpı dörtte bir, <mark>yüz elli</mark> lira.", satir: 4, g: bcEsit(`600 · ${ksF(1, 4)}`, "150") },
      { s: "Aynı miktar tekrar ediyorsa da çarparız: köstebek her dakika dörtte bir metre kazıyor; altı dakikada <mark>altı çarpı dörtte bir</mark>.", satir: 1, g: bcBuyukYaz(`6 · ${ksF(1, 4)}`) }],
    2: () => [
      { s: "Bu kez soru başka: <mark>içinde kaç tane sığar?</mark>", satir: 2, g: dtProb(fx(`6 litre sirke ${dtK("[[1/2]] litrelik şişelere")} dolduruluyor.`), "<mark>Kaç şişe</mark> dolar?") },
      { s: "Altının içinde kaç tane yarım var? Bunu <mark>bölmeyle</mark> buluruz. <mark>Önce toplam yazılır</mark>: altı bölü ikide bir.", satir: 2, g: bcBuyukYaz(`6 ÷ ${ksF(1, 2)}`) },
      { s: "Koru, çevir, ters çevir: altı çarpı iki, <mark>on iki şişe</mark>.", satir: 4, g: pdEs(`6 ÷ ${ksF(1, 2)}`, "6 · 2", "12") },
      { s: "Eşit paylaştırma da bölmedir: dörtte üç pizzayı üç arkadaş paylaşırsa, her biri <mark>dörtte bir</mark> pizza alır.", satir: 2, g: pdEs(`${ksF(3, 4)} ÷ 3`, `${ksF(3, 4)} · ${ksF(1, 3)}`, ksF(1, 4)) }],
    3: () => [
      { s: "Bu seviyede problemler karışık. Dedektif önce sorar: <mark>ne oluyor?</mark>", satir: 1, g: bcBuyukYaz("🕵️ ?") },
      { s: "Bir çokluğun kesri kadarı ya da tekrar: <mark>çarp</mark>.", satir: 1, g: bcBuyukYaz(`600 · ${ksF(1, 4)}`) },
      { s: "Kaç tane sığar ya da eşit paylaştırma: <mark>böl</mark>.", satir: 2, g: bcBuyukYaz(`6 ÷ ${ksF(1, 2)}`) },
      { s: "Toplam soruluyorsa <mark>topla</mark>, kalan soruluyorsa <mark>çıkar</mark>. Önce payda kapısı! İkide bir saat artı dörtte bir saat, dörtte üç saat.", satir: 3, g: pdEs(`${ksF(1, 2)} + ${ksF(1, 4)}`, `${ksF(2, 4)} + ${ksF(1, 4)}`, ksF(3, 4)) }]
  };
  // ---------- İşlem Dedektifi: Karışık parça (u1k12'nin arkasında; 7 Aralık 2026) ----------
  // Uzman önerisi (7 Aralık): "başlangıç neydi?" problem tipi (son durum = başlangıç + değişim → başlangıç = son durum − değişim; hesapta çıkarmayı çevir:
  // "çıkarmadan sonraki sayının işaretini değiştir") ve u1k12'nin çok adımlı problemleri (kitap s. 108–109: valiz, Tuğba'nın alışverişi, su deposu; asansör, sıcaklık, okul kartı benzerleri).
  const DT_SEV_KR = [
    { no: 1, ad: "Başlangıç neydi?", tip: ["bas", "bas", "bas", "bas", "son", "son"], satir: [1, 2, 3, 5], ornek: "5 derece yükseldi, öğlen 3 °C oldu → 3 − (+5)", aciklama: "Son durum ve değişim verilmiş, başlangıç soruluyor: geriye git, son durum − değişim. Arada son durum problemi de gelir." },
    { no: 2, ad: "Adım adım", tip: ["adim", "adim", "adim", "adim", "bas", "bas"], satir: [1, 3, 4], ornek: "valiz 5 kg, 2 kg'lık 4 eşya → 5 + 4 · 2", aciklama: "Birden çok adım var: önce gereken bilgiyi bul, tek işlemde yaz, işlem sırasıyla hesapla. Arada başlangıç problemi de gelir." },
    { no: 3, ad: "Karışık", tip: ["bas", "bas", "adim", "adim", "son", "son"], satir: [1, 2, 3, 4, 5], ornek: "başlangıç, son durum ve adım adım karışık", aciklama: "Dedektif önce bulur: başlangıç mı, son durum mu soruluyor, yoksa birden çok adım mı var?" }
  ];
  const DT_KART_KR = [
    DT_KART_TAM[0], DT_KART_TAM[1],
    { n: 3, b: "Başlangıç soruluyorsa geriye git: son durum − değişim.", k: "Değişimi geri al. Hesapta çıkarmayı toplamaya çevir: çıkarmadan sonraki sayının işaretini değiştir.", o: "5 derece yükseldi, 3 °C oldu → 3 − (+5) = −2" },
    { n: 4, b: "Birden çok adım varsa: önce gereken bilgiyi bul, sonra işlem sırasıyla hesapla.", k: "Tek işlemde yazarken sırayı parantezle göster.", o: "valiz 5 kg, 2 kg'lık 4 eşya → 5 + 4 · 2" },
    { n: 5, b: "Önce tahmin et, sonra hesapla.", k: "Geriye giderken değişimin ters yönüne gidersin: yükseldiyse başlangıç daha aşağıdaydı.", o: "Hesapta Pisi'nin kural kartı" }
  ];
  // Başlangıç bağlamları: e son durum, d işaretli değişim (s = e − d sorulur). tahmin: [başlangıç daha yukarıda/çok, daha aşağıda/az]
  const erSer = n => `${n}'${{ 1: "er", 2: "şer", 3: "er", 4: "er", 5: "er", 6: "şar", 7: "şer", 8: "er", 9: "ar", 10: "ar" }[n] || "er"}`;   // 2'şer, 3'er, 6'şar
  const n6_ = (a, b) => { const x = bcRast(a, b); return x === 6 ? 7 : x; };   // "altı" kelimesinden önce 6 yok (sesli okumada karışır)
  const DT_BAS = {
    sicaklik: () => { const s = bcRast(-9, 10), d = dtSg() * bcRast(2, 10), e = s + d;
      const [o1, o2, o1c] = d > 0 ? ["Sabahtan öğlene", "Öğlen", "Sabah"] : ["Öğleden akşama", "Akşam", "Öğlen"];   // yükselme sabah-öğlen, düşüş öğlen-akşam (gerçekçi)
      return { e, d, metin: `${o1} kadar hava sıcaklığı ${Math.abs(d)} derece ${dtK(d > 0 ? "yükseldi" : "düştü")}. ${o2} sıcaklık ${dtDer(e)} oldu.`, soru: `<mark>${o1c} hava sıcaklığı</mark> kaç derece idi?`, birim: "°C",
        tahmin: [`${o1c} daha sıcaktı`, `${o1c} daha soğuktu`], anlam: r => `${o1c.toLowerCase()} ${r < 0 ? `0${NB}°C'nin ${-r} derece altı` : r > 0 ? `0${NB}°C'nin ${r} derece üstü` : "tam 0 °C"}` }; },
    kat: () => { const s = bcRast(-3, 9), d = dtSg() * bcRast(2, 6), e = s + d; if (e < -4 || e > 10 || s < -3) return null;
      const yer = e === 0 ? dtK("zemin katta") : e > 0 ? `${e}. katta` : `zemin katın ${-e} kat ${dtK("altındaki")} otoparkta`;
      return { e, d, metin: `Bir asansör ${Math.abs(d)} kat ${dtK(d > 0 ? "yukarı çıktı" : "aşağı indi")} ve ${yer} durdu.`, soru: `Asansör <mark>kaçıncı kattan</mark> ${d > 0 ? "çıkmaya" : "inmeye"} başladı? (Zemin kat 0'dır.)`, birim: "kat",
        tahmin: ["Daha yukarıdaydı", "Daha aşağıdaydı"], anlam: r => r < 0 ? `zemin katın ${-r} kat altı` : r > 0 ? `${r}. kat` : "zemin kat" }; },
    dalgic: () => { const s = -bcRast(3, 15), d = dtSg() * bcRast(2, 8), e = s + d; if (e > -1 || e === -6) return null;
      return { e, d, metin: `Bir dalgıç ${Math.abs(d)} metre ${dtK(d > 0 ? "yukarı çıktı" : "aşağı daldı")}. Şimdi deniz seviyesinin ${-e} metre ${dtK("altında")}.`, soru: `Dalgıç <mark>önce neredeydi?</mark> Konumunu tam sayıyla yaz.`, birim: "m",
        tahmin: ["Daha yukarıdaydı", "Daha derindeydi"], anlam: r => `deniz seviyesinin ${-r} metre altı` }; },
    kart: () => { const [ad] = pick(dtAdlar), s = 10 * bcRast(-4, 8), d = 10 * dtSg() * bcRast(1, 8), e = s + d; if (Math.abs(e) > 90) return null;
      const son = e > 0 ? `kartında ${e} TL var` : e < 0 ? `kartında ${-e} TL ${dtK("borç")} var` : "kartında hiç para yok";
      return { e, d, metin: `${ad} ${d > 0 ? `okul kartına ${d} TL ${dtK("yükledi")}` : `okul kartıyla kantinde ${-d} TL ${dtK("harcadı")}`}. Şimdi ${son}.`, soru: `${d > 0 ? "Yüklemeden" : "Harcamadan"} <mark>önce</mark> kartın durumu kaç TL idi? (Borç eksi sayıdır.)`, birim: "TL",
        tahmin: ["Daha çok para vardı", "Daha az para (ya da borç) vardı"], anlam: r => r < 0 ? `${-r} TL borç vardı` : r > 0 ? `kartta ${r} TL vardı` : "kartta para da borç da yoktu" }; },
    puan: () => { const [ad] = pick(dtAdlar), s = bcRast(-8, 12), d = dtSg() * bcRast(2, 9), e = s + d;
      return { e, d, metin: `Bir bilgi yarışmasının son turunda ${ad} ${Math.abs(d)} puan ${dtK(d > 0 ? "kazandı" : "kaybetti")}. Yeni puanı ${sayiYaz(e)} oldu.`, soru: `Son turdan <mark>önceki puanı</mark> kaçtı?`, birim: "puan",
        tahmin: ["Puanı daha yüksekti", "Puanı daha düşüktü"], anlam: r => r < 0 ? `eksi ${-r} puan` : r > 0 ? `artı ${r} puan` : "0 puan" }; }
  };
  // Adım adım bağlamları: es (doğru tek işlem, işlem sırası motorunun yazımıyla), once (1. adım: önce bulunacak ara bilgi; yanlışlar sonuca hemen atlamak),
  // yanlis (2. adımın yanlış yazımları: [es, tip]), anlam. Kitaptan: valiz (s. 108), Tuğba'nın alışverişi ve su deposu (s. 109, Uygulayalım 59); diğerleri benzer.
  const DT_ADIM = {
    valiz: () => { const B = bcRast(3, 6), n = bcRast(2, 5), m = bcRast(2, 4); if (n === m || B === m) return null;
      return { es: `${B} + ${n} * ${m}`, metin: `Boş bir valiz ${B} kg. İçine ${dtK(`her biri ${m} kg`)} olan ${n} eşya konuyor.`, soru: `Valizin <mark>toplam kütlesi</mark> kaç kg olur?`, birim: "kg",
        once: [[`Önce eşyaların kütlesi: ${n} · ${m}`, 1], [`Hemen topla: ${B} + ${m}`, 0], [`Hemen topla: ${B} + ${n}`, 0]], yanlis: [[`(${B} + ${n}) * ${m}`, "sira"], [`${B} * ${n} + ${m}`, "karis"]], anlam: r => `valiz ${r} kg olur` }; },
    alisveris: () => { const [ad] = pick(dtAdlar), a = 5 * bcRast(4, 12), b = 5 * bcRast(4, 12), k = bcRast(2, 3), V = 50 * Math.ceil((k * (a + b) + 1) / 50) + 50 * bcRast(0, 2); if (a === b || V > 500) return null;
      return { es: `${V} - ${k} * (${a} + ${b})`, metin: `${ad} kilogramı ${a} TL olan elmadan ve kilogramı ${b} TL olan mandalinadan ${dtK(`${erSer(k)} kilogram`)} aldı. Kasaya ${V} TL verdi.`, soru: `<mark>Kaç TL para üstü</mark> alır?`, birim: "TL",
        once: [[`Önce ödenecek para: ${k} · (${a} + ${b})`, 1], [`Hemen para üstü: ${V} − (${a} + ${b})`, 0], [`Hemen para üstü: ${V} − ${a}`, 0]], yanlis: [[`${V} - ${k} * ${a} + ${b}`, "parantez"], [`(${V} - ${k}) * (${a} + ${b})`, "sira"]], anlam: r => `${r} TL para üstü alır` }; },
    depo: () => { const W = 10 * bcRast(3, 8), f = bcRast(2, 6), g = bcRast(2, 8), h = bcRast(2, 6); if (f === g || W + h * (f - g) < 0) return null;
      return { es: `${W} + ${h} * (${f} - ${g})`, metin: `Bir depoda ${W} litre su var. Musluk depoya ${dtK(`saatte ${f} litre`)} su dolduruyor, vana ${dtK(`saatte ${g} litre`)} su boşaltıyor. İkisi birlikte ${h} saat açık kalıyor.`, soru: `Depoda <mark>kaç litre</mark> su olur?`, birim: "litre",
        once: [[`Önce bir saatteki değişim: ${f} − ${g}`, 1], [`Hemen: ${W} + ${h} · ${f}`, 0], [`Hemen: ${W} − ${g}`, 0]], yanlis: [[`${W} + ${h} * ${f} - ${g}`, "parantez"], [`(${W} + ${h}) * (${f} - ${g})`, "sira"]], anlam: r => `depoda ${r} litre su olur` }; },
    asansor: () => { const k = bcRast(4, 10), n = bcRast(2, 3), m = bcRast(2, 4), j = bcRast(1, 3), r = k - n * m + j; if (r < -4 || r > 10) return null;
      return { es: `${k} + ${n} * (-${m}) + ${j}`, metin: `Asansör ${k}. kattaydı. ${dtK(`${n} kez ${erSer(m)} kat`)} aşağı indi, sonra ${j} kat yukarı çıktı.`, soru: `Asansör şimdi <mark>kaçıncı katta?</mark> (Zemin kat 0'dır.)`, birim: "kat",
        once: [[`Önce toplam iniş: ${n} · (−${m})`, 1], [`Hemen: ${k} + (−${m}) + ${j}`, 0], [`Hemen: ${k} − ${n} + ${j}`, 0]], yanlis: [[`(${k} + ${n}) * (-${m}) + ${j}`, "sira"], [`${k} + (-${m}) + ${j}`, "karis"]], anlam: x => x < 0 ? `zemin katın ${-x} kat altında` : x > 0 ? `${x}. katta` : "zemin katta" }; },
    sicaklik: () => { const t = -bcRast(2, 9), r = bcRast(2, 3), h = bcRast(2, 5); if (h === r) return null;
      return { es: `(-${-t}) + ${h} * ${r}`, metin: `Gece sıcaklık ${dtDer(t)} idi. Sabah ${h} saat boyunca ${dtK(`her saat ${r} derece`)} yükseldi.`, soru: `Sıcaklık <mark>kaç derece</mark> oldu?`, birim: "°C",
        once: [[`Önce toplam artış: ${h} · ${r}`, 1], [`Hemen: (−${-t}) + ${r}`, 0], [`Hemen: (−${-t}) + ${h}`, 0]], yanlis: [[`((-${-t}) + ${h}) * ${r}`, "sira"], [`(-${-t}) * ${h} + ${r}`, "karis"]], anlam: x => x < 0 ? `0${NB}°C'nin ${-x} derece altı` : x > 0 ? `0${NB}°C'nin ${x} derece üstü` : "tam 0 °C" }; },
    kart: () => { const [, adin] = pick(dtAdlar), M = 10 * bcRast(3, 8), d = bcRast(2, 4), x = 5 * bcRast(2, 4), y = 10 * bcRast(1, 4), r = M - d * x + y; if (Math.abs(r) > 99) return null;
      return { es: `${M} + ${d} * (-${x}) + ${y}`, metin: `${adin} okul kartında ${M} TL vardı. ${d} gün boyunca ${dtK(`her gün ${x} TL`)} harcadı, sonra karta ${y} TL yükledi.`, soru: `Kartında <mark>şimdi</mark> kaç TL var? (Borç eksi sayıdır.)`, birim: "TL",
        once: [[`Önce toplam harcama: ${d} · (−${x})`, 1], [`Hemen: ${M} + (−${x}) + ${y}`, 0], [`Hemen: ${M} − ${d} + ${y}`, 0]], yanlis: [[`(${M} + ${d}) * (-${x}) + ${y}`, "sira"], [`${M} + (-${x}) + ${y}`, "karis"]], anlam: z => z < 0 ? `${-z} TL borç` : `kartta ${z} TL var` }; }
  };
  function kkProblem(tip, yasak) {
    for (let dn = 0; dn < 80; dn++) {
      if (tip === "son") { const o = dtProblem("degisim", yasak); if (!o) continue; return { ...o, tip: "son", anahtar: `kk${o.anahtar}` }; }
      if (tip === "bas") {
        const baglam = pick(Object.keys(DT_BAS)), x = DT_BAS[baglam](); if (!x) continue;
        const { e, d } = x, s = e - d, an = `kkbas:${baglam}:${e}:${d}`;
        if (e === d || e === -d || Math.abs(s) > 99 || yasak.has(an)) continue;
        const sec = [[dtIfade(e, "-", d), 1], [dtIfade(e, "+", d), 0, "geri"], [dtIfade(d, "-", e), 0, "sira"]];
        return { ...x, tip, baglam, p: { a: e, b: d, op: "-" }, r: s, secenek: shuffle(sec), tahmin: [[x.tahmin[0], d < 0 ? 1 : 0], [x.tahmin[1], d > 0 ? 1 : 0]], anahtar: an };
      }
      const baglam = pick(Object.keys(DT_ADIM)), x = DT_ADIM[baglam](); if (!x) continue;
      const q = srSoru(x.es, 4), an = `kkadim:${x.es}`; if (!q || yasak.has(an)) continue;
      if (x.yanlis.some(([y]) => esDeger(y) === q.cevap)) continue;   // yanlış yazım aynı sonucu veriyorsa ayırt etmez
      return { ...x, tip: "adim", baglam, r: q.cevap, hq: q, secenek: shuffle([[esH(x.es), 1], ...x.yanlis.map(([y, t]) => [esH(y), 0, t])]), once: shuffle(x.once), anahtar: an };
    }
    return null;
  }
  function kkTurUret(sv, k) {
    const yasak = new Set(k.son), l = [], say = {};
    shuffle(sv.tip.slice()).forEach(t => { let o = null;
      for (let j = 0; j < 10 && !o; j++) { const c = kkProblem(t, yasak); if (c && (say[c.baglam] || 0) < 2) o = c; }
      o = o || kkProblem(t, yasak) || kkProblem(t, new Set()); yasak.add(o.anahtar); say[o.baglam] = (say[o.baglam] || 0) + 1; l.push(o); });
    const i0 = l.findIndex(o => o.tip === sv.tip[0]); if (i0 > 0) [l[0], l[i0]] = [l[i0], l[0]];   // ilk problem seviyenin asıl türünden
    return l;
  }
  const DT_ANLAT_KR = {
    1: () => [
      { s: "Merhaba dedektif! Bu kez soru başka: <mark>başlangıç neydi?</mark>", satir: 3, g: dtProb(`Öğlene kadar sıcaklık 5 derece ${dtK("yükseldi")}. Öğlen 3${NB}°C oldu.`, "<mark>Sabah</mark> kaç derece idi?") },
      { s: "Son durum belli: artı üç. Değişim belli: artı beş. Bilinmeyen <mark>başlangıç</mark>.", satir: 1, g: `<div class="bc-satir"><span class="bc-soru">?</span> ${bcOp("+")} ${bcKap(5, { acik: true })} <span class="bc-op">=</span> ${bcKap(3, { acik: true })}</div>` },
      { s: "Geriye gideriz: <mark>son durum eksi değişim</mark>. Üç eksi, artı beş.", satir: 3, g: bcBuyukYaz(dtIfade(3, "-", 5)) },
      { s: "Çıkarmayı toplamaya çevir: <mark>çıkarmadan sonraki sayının işaretini değiştir</mark>. Üç artı, eksi beş: eksi iki.", satir: 3, g: `<div class="bc-donusum">${bcSatir1({ a: 3, b: 5, op: "-" }).replace("bc-satir", "bc-satir eski")}${bcSatir2({ a: 3, b: 5, op: "-" })}</div>` },
      { s: "Tahmin de tutuyor: sıcaklık yükseldiyse <mark>sabah daha soğuktu</mark>.", satir: 5, g: bcEsit(dtIfade(3, "-", 5), bcKap(-2, { parla: true })) }],
    2: () => [
      { s: "Bazı problemler <mark>tek adımda</mark> çözülmez.", satir: 4, g: dtProb(`Boş bir valiz 5 kg. İçine ${dtK("her biri 2 kg")} olan 4 eşya konuyor.`, "Valizin <mark>toplam kütlesi</mark> kaç kg olur?") },
      { s: "Dedektif sorar: <mark>önce ne bulunur?</mark> Eşyaların kütlesi: dört çarpı iki.", satir: 4, g: bcBuyukYaz("4 · 2") },
      { s: "Sonra valizin kendi kütlesini ekleriz. Tek işlemde: <mark>beş artı dört çarpı iki</mark>.", satir: 4, g: bcBuyukYaz("5 + 4 · 2") },
      { s: "İşlem sırası: önce çarpma, sekiz. Sonra beş artı sekiz, <mark>on üç kilogram</mark>.", satir: 4, g: pdEs(`5 + <mark>4 · 2</mark>`, "5 + 8", "13") }],
    3: () => [
      { s: "Bu seviyede problemler karışık. Dedektif önce sorar: <mark>ne soruluyor?</mark>", satir: 1, g: bcBuyukYaz("🕵️ ?") },
      { s: "Başlangıç ve değişim verilmiş, şimdiki durum soruluyorsa: <mark>başlangıç artı değişim</mark>.", satir: 2, g: bcBuyukYaz(dtIfade(-4, "+", 6)) },
      { s: "Son durum verilmiş, önceki durum soruluyorsa: <mark>geriye git</mark>, son durum eksi değişim.", satir: 3, g: bcBuyukYaz(dtIfade(3, "-", 5)) },
      { s: "Birden çok adım varsa: <mark>önce gereken bilgiyi bul</mark>, sonra işlem sırasıyla hesapla.", satir: 4, g: bcBuyukYaz("5 + 4 · 2") }]
  };
  const DT_TANIM = {
    tamsayi: { sev: DT_SEV_TAM, kart: DT_KART_TAM, anlat: () => DT_ANLAT_TAM, kartAlt: "Toplama ve çıkarma problemlerinde", baslik: "Problemde Hangi İşlem?",
      giris: "Dedektif hesaba hemen atlamaz. Önce ipuçlarını toplar: <b>Ne soruluyor? Hangi işlem? Cevap nasıl olmalı?</b> En son hesaplar. Bir tur 6 problem (0. seviyede 8 kısa soru).",
      bitis: "Harika! Bütün seviyeleri geçtin. Problemde hangi işlemi yapacağını artık sen buluyorsun.",
      oneri: () => { const bk = BCL().some(b => b.id === "toplama") ? bcKayit.get("toplama") : null; return !bk || (bk.sev[3] || {}).gecti ? null
        : { m: "Fark sorularında çıkarmayı toplamaya çevirmek gerekiyor. Beceri Atölyesi'nde 3. seviyeyi (Çıkarmayı çevir) önce denersen burada işin kolaylaşır.", h: bcHash("toplama") }; } },
    carpma: { sev: DT_SEV_CB, kart: DT_KART_CB, anlat: () => DT_ANLAT_CB, kartAlt: "Çarpma ve bölme problemlerinde", baslik: "Çarpma mı, Bölme mi?",
      giris: "Dedektif yine hesaba hemen atlamaz: <b>Ne oluyor? Aynı değişim mi tekrar ediyor, yoksa bir toplam mı paylaştırılıyor?</b> Sonra işlemi seçer, sonucun işaretini tahmin eder, en son hesaplar. Bir tur 6 problem.",
      bitis: "Harika! Bütün seviyeleri geçtin. Problemde çarpma mı, bölme mi, toplama mı, artık sen buluyorsun.",
      oneri: () => { const bk = BCL().some(b => b.id === "carpma") ? bcKayit.get("carpma") : null; return !bk || (bk.sev[2] || {}).gecti ? null
        : { m: "Burada çarpma ve bölmede işaret kuralını kullanacağız. Beceri Atölyesi'nde “Çarpma ve bölmede işaret” becerisinin ilk iki seviyesini önce denersen işin kolaylaşır.", h: bcHash("carpma") }; } },
    kesir: { sev: DT_SEV_KS, kart: DT_KART_KS, anlat: () => DT_ANLAT_KS, kartAlt: "Kesirli problemlerde", baslik: "Kesirle Çarp mı, Böl mü?",
      giris: "Dedektif kesirli problemlerde de hesaba hemen atlamaz: <b>Ne oluyor? Bir çokluğun kesri kadarı mı, içinde kaç tane sığar mı, yoksa toplam ya da kalan mı soruluyor?</b> Sonra işlemi seçer, en son Pisi'nin kuralıyla hesaplar. Bir tur 6 problem.",
      bitis: "Harika! Bütün seviyeleri geçtin. Kesirli problemde çarpma mı, bölme mi, toplama mı, artık sen buluyorsun.",
      oneri: () => { const bk = BCL().some(b => b.id === "kuralb") ? bcKayit.get("kuralb") : null; return !bk || (bk.sev[2] || {}).gecti ? null
        : { m: "Hesapta koru, çevir, ters çevir kuralını kullanacağız. Beceri Atölyesi'nde “Hangi kural? (bölme)” becerisinin ilk iki seviyesini önce denersen işin kolaylaşır.", h: bcHash("kuralb") }; } },
    karisik: { sev: DT_SEV_KR, kart: DT_KART_KR, anlat: () => DT_ANLAT_KR, kartAlt: "Çok adımlı problemlerde", baslik: "Başlangıç mı, Son Durum mu, Adım Adım mı?",
      giris: "Son parça! Dedektif bu kez iki yeni ipucu arıyor: <b>Başlangıç mı soruluyor?</b> O zaman geriye gider. <b>Birden çok adım mı var?</b> O zaman önce gereken bilgiyi bulur, sonra işlem sırasıyla hesaplar. Bir tur 6 problem.",
      bitis: "Harika! Bütün seviyeleri geçtin. İleri de geri de gidiyor, adım adım çözüyorsun. Artık gerçek bir işlem dedektifisin!",
      oneri: () => { const bk = BCL().some(b => b.id === "sira") ? bcKayit.get("sira") : null; return !bk || (bk.sev[2] || {}).gecti ? null
        : { m: "Adım adım problemlerde işlem sırasını kullanacağız. Beceri Atölyesi'nde “İşlem sırası” becerisinin ilk iki seviyesini önce denersen işin kolaylaşır.", h: bcHash("sira") }; } }
  };
  const dtTanim = id => DT_TANIM[id] || DT_TANIM.tamsayi;
  let DT_SEV = DT_SEV_TAM, DT_KART = DT_KART_TAM, DT_ANLAT = DT_ANLAT_TAM;
  const dtSec = id => { S.dt = dtBul(id); const t = dtTanim(S.dt && S.dt.id); DT_SEV = t.sev; DT_KART = t.kart; DT_ANLAT = t.anlat(); };
  function dtAnlat(root, si, sonra) {
    dtYerSev(si);
    const sv = DT_SEV[si], adimlar = DT_ANLAT[sv.no](); let i = 0, kosu = 0;
    KAYIT.olay("dedektif-anlat", { seviye: sv.no });
    root.innerHTML = `<div class="stage bc-stage bc-anlat"><div class="kicker">${esc(botAd())} anlatıyor · İşlem Dedektifi${S.dt.id === "tamsayi" ? "" : `: ${esc(dtTanim(S.dt.id).baslik)}`} · ${sv.tani ? "0" : sv.no}. seviye: ${esc(sv.ad)}</div>
      <div class="bc-govde"><div class="bc-sol"><div class="bc-anlat-gorsel"></div><div class="robot-der"><div class="rd-mask" aria-hidden="true">${S.ders.bot.svg || ""}</div><div class="rd-balon"><b class="rd-ad">${esc(botAd())}</b><div class="rd-metin bc-anlat-metin" aria-live="polite"></div></div></div>
        <div class="bc-anlat-nokta">${adimlar.map((_, j) => `<span data-an="${j}"></span>`).join("")}</div>
        <div class="row"><button class="btn primary" data-an-tur hidden>Tura başla</button><button class="btn ghost" data-an-tekrar>↺ Baştan dinle</button><button class="btn ghost" data-an-atla>Atla, tura başla</button></div></div>${dtKartHTML(sv, true)}</div></div>`;
    const isaretle = () => { const k = dtKayit.get(); k.anlat = { ...k.anlat, [sv.no]: true }; dtKayit.set(k); };
    const goster = () => {
      const a = adimlar[i], c = ++kosu;
      $(".bc-anlat-gorsel", root).innerHTML = a.g; $(".bc-anlat-metin", root).innerHTML = a.s;
      $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === a.satir));
      $$("[data-an]", root).forEach((x, j) => x.className = j < i ? "gecti" : j === i ? "su" : "");
      bcYuruBaslat(root);
      SES.konus(balonOku(a.s), { bitti: () => { if (c !== kosu) return; if (i < adimlar.length - 1) { i++; setTimeout(() => { if (c === kosu) goster(); }, 450); } else bitti(); } });
    };
    const bitti = () => { isaretle(); $("[data-an-tur]", root).hidden = false; $("[data-an-atla]", root).hidden = true; $$("[data-an]", root).forEach(x => x.className = "gecti"); };
    $("[data-an-tur]", root).onclick = () => { kosu++; SES.dur(); sonra(); };
    $("[data-an-atla]", root).onclick = () => { kosu++; SES.dur(); isaretle(); sonra(); };
    $("[data-an-tekrar]", root).onclick = () => { SES.dur(); i = 0; $("[data-an-tur]", root).hidden = true; $("[data-an-atla]", root).hidden = false; goster(); };
    goster();
  }

  // Tur: her problemde 1) Ne soruluyor? 2) İşlemi seç 3) Tahmin et 4) Hesapla (tuş takımı). Seviye 0: kelimeden işarete.
  // Sonuç: 1 = bütün adımlar ilk seferde; 2 = cevap bulundu (bir adımda yanılsa da); 0 = işlem ya da cevap gösterildi.
  const DT_HATA_AD = { neden: "ne sorulduğunu bulmak", ifade: "işlemi yazmak", tahmin: "tahmin", hesap: "hesap (Pisi'nin kartı)", tani: "kelimeden işarete" };   // çarpma parçasında "neden" = ne oluyor (çarp / böl / topla)
  function dtTur(root, si) {
    dtYerSev(si);
    const sv = DT_SEV[si], k0 = dtKayit.get(), liste = sv.tani ? dtTaniUret() : S.dt.id === "carpma" ? cbTurUret(sv, k0) : S.dt.id === "kesir" ? kdTurUret(sv, k0) : S.dt.id === "karisik" ? kkTurUret(sv, k0) : dtTurUret(sv, k0);
    const st = { i: 0, sonuc: [], t0: simdi() };
    KAYIT.olay("dedektif-basla", { seviye: sv.no });
    const sonrakiDugme = () => { $("[data-dt-ileri]", root).onclick = () => { SES.dur(); if (st.i < liste.length - 1) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else turSonu(); }; };
    const bas = (kicker, govde) => `<div class="stage bc-stage dt-stage"><div class="progress"><span>${sv.tani ? "Soru" : "Problem"} ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
      <div class="kicker">İşlem Dedektifi · ${kicker}</div><div class="bc-govde"><div class="bc-sol">${govde}
        <div class="fb" hidden aria-live="polite"></div><div class="bc-alt"></div>
        <div class="row bc-ileri" hidden><button class="btn primary" data-dt-ileri>${st.i === liste.length - 1 ? "Turu bitir" : sv.tani ? "Sonraki soru" : "Sonraki problem"}</button></div>
      </div><div class="dt-yan">${dtKartHTML(sv, true)}</div></div><div class="row"><button class="btn ghost" data-dt-bitir>Seviyelere dön</button></div></div>`;
    // Tuş takımı (Beceri'deki gibi tek tam sayı); kontrol(v) → true: doğru
    const tusBagla = (kontrol, bitmis) => {
      const txt = $(".kp-txt", root), ekran = $(".kp-ekran", root); let buf = "", temizle = false;
      const yazCiz = () => { txt.textContent = buf.replace(/^-/, "−"); };
      const basT = t => {
        if (bitmis()) return;
        if (t === "ok") { if (!buf || buf === "-") { const fb = $(".fb", root); fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; }
          const v = parseInt(buf, 10); if (!kontrol(v) && !bitmis()) { temizle = true; ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); } return; }
        if (temizle) { temizle = false; buf = ""; }
        if (t === "sil") buf = buf.slice(0, -1);
        else if (t === "−" || t === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
        else if (/^\d$/.test(t) && buf.replace("-", "").length < 3) buf = (buf === "0" ? "" : buf === "-0" ? "-" : buf) + t;
        ekran.classList.remove("yanlis"); yazCiz();
      };
      $$(".kp-k[data-k=',']", root).forEach(b => b.remove());
      $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) basT(b.dataset.k); });
      ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil" }[e.key] || e.key; if (/^[\d\-−]$/.test(m) || m === "ok" || m === "sil") { e.preventDefault(); basT(m); } });
      ekran.addEventListener("click", () => ekran.focus());
      return { goster: v => { buf = String(v); yazCiz(); ekran.classList.remove("yanlis"); $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true); }, ekran };
    };
    const ciz = () => sv.tani ? taniCiz() : S.dt.id === "carpma" ? cbCiz() : S.dt.id === "kesir" ? kdCiz() : S.dt.id === "karisik" ? kkCiz() : probCiz();
    // Çarpma ve bölme parçası: 1) Ne oluyor? (çarp / böl / topla) 2) İşlemi seç 3) Sonucun işaretini tahmin et 4) Hesapla (Pisi'nin çarpma kartı)
    const cbCiz = () => {
      const o = liste[st.i], t0 = simdi(), q = { hata: [], ifadeGoster: false, hesapYanlis: 0, bitti: false, tahmin: null };
      const carpBol = o.tip !== "topla", opAd = { "*": "çarpma", "/": "bölme", "+": "toplama" }[o.p.op];
      root.innerHTML = bas(`Çarpma ve bölme · ${sv.no}. seviye: ${esc(sv.ad)}`, `<div class="dt-problem"><button class="rd-ses dt-oku" type="button" aria-label="${esc(botAd())} okusun">🔊</button><p>${o.metin}</p><p class="dt-soru">${o.soru}</p></div><div class="bc-adimlar"></div>
        <div class="dt-hesap" hidden><div class="bc-islem dt-hesap-islem"></div><div class="bc-yaz"><p class="ek bc-yaz-not">Şimdi Pisi'nin kartıyla hesapla ve cevabını yaz.</p>${keypadHTML({ birim: o.birim })}</div></div>`);
      const adimKutu = $(".bc-adimlar", root), fb = $(".fb", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const okuMetin = () => balonOku(`${o.metin} ${o.soru}`);
      $(".dt-oku", root).onclick = () => SES.konus(okuMetin());
      if (ayar().kartOku !== false) SES.konus(okuMetin());
      const NE = [["Aynı değişim tekrar ediyor → çarp", o.tip === "carp" ? 1 : 0, "carp"], ["Paylaştırma var ya da soru “kaç kez / kaç dakika?” gibi soruyor → böl", o.tip === "bol" ? 1 : 0, "bol"]];
      if (sv.tip.includes("topla")) NE.push(["Farklı değişimler art arda → toplama (+)", o.tip === "topla" ? 1 : 0, "topla"]);
      const neIpucu = o.tip === "carp" ? "Bir seferki değişim hep aynı ve kaç kez olduğu yazıyor: aynı değişim tekrar ediyor."
        : o.tip === "topla" ? "Önce bir değişim, sonra başka bir değişim var. İkisi farklı: tekrar yok."
        : o.tur === "kac" ? "Soru bir sayı soruyor: toplamın içinde bir seferki değişim kaç kere var?" : "Toplam bir değişim var ve eşit parçalara ayrılıyor: bir parçada ne kadar?";
      const sgAd = v => v < 0 ? "eksi" : "artı";
      const adimlar = [
        { ad: "neden", s: "<b>1. Ne oluyor?</b> Problemi dedektif gibi oku.", satir: o.tip === "bol" ? 3 : 2, sec: shuffle(NE), ipucu: neIpucu,
          sonra: o.tip === "carp" ? "Aynı değişim tekrar ediyor: çarpma." : o.tip === "bol" ? (o.tur === "kac" ? "Soru kaç kere olduğunu soruyor: bölme." : "Paylaştırma var: bölme.") : "Değişimler farklı: toplama." },
        { ad: "ifade", s: "<b>2. İşlemi seç.</b> Her sayıya işaretini ver.", satir: o.tip === "bol" ? 3 : 2, sec: o.secenek, uc: true,
          ipucuOf: t => t === "isaret" ? "Değişimin işaretine bak: düşüyor, düştü, iniyor, indi, kaybettiriyor, kaybetti eksi; yükseliyor, yükseldi, yükledi, kazandırıyor artı. Tekrar sayısı artıdır."
            : t === "topla" ? "Aynı değişim tekrar ediyor: toplama değil, çarpma (kaç kere · değişim)." : t === "sira" ? "Hangi sayı paylaştırılıyor? Önce o yazılır."
            : t === "carp" ? (o.tip === "topla" ? "Değişimler farklı: çarpma yok, iki değişimi topla." : "Paylaştırma ya da “kaç kere?” var: çarpma değil, bölme.") : "Kartın satırına bak.",
          satirOf: t => t === "isaret" ? 1 : t === "sira" || (t === "carp" && o.tip === "bol") ? 3 : 2,
          sonra: `İşlem: ${cbIfade(o.p.a, o.p.op, o.p.b)}` },
        { ad: "tahmin", s: "<b>3. Tahmin et.</b> Hesaplamadan önce: sonuç artı mı, eksi mi?", satir: 4, sec: shuffle([["Artı (+)", o.r > 0 ? 1 : 0], ["Eksi (−)", o.r < 0 ? 1 : 0]]),
          ipucu: carpBol ? `İşaretlere bak: ${sgAd(o.p.a)} ve ${sgAd(o.p.b)}. Aynı işaret → artı, farklı işaret → eksi.` : "Hangi değişim daha büyük? Sonuç onun yönünde.",
          sonra: carpBol ? `${Math.sign(o.p.a) === Math.sign(o.p.b) ? "Aynı işaret → artı" : "Farklı işaret → eksi"}.` : `Büyük değişim ${sgAd(Math.abs(o.p.a) >= Math.abs(o.p.b) ? o.p.a : o.p.b)}: sonuç ${sgAd(o.r)}.` }
      ];
      let ai = 0;
      const hesapAc = () => {
        const h = $(".dt-hesap", root); h.hidden = false;
        $(".dt-hesap-islem", root).innerHTML = `${cbIfade(o.p.a, o.p.op, o.p.b)} = <span class="bc-soru">?</span>`;
        $(".dt-yan", root).innerHTML = carpBol ? bcKartHTML(BC_SEV_CARPMA[2], true, "carpma") : bcKartHTML(BC_SEV_TOPLAMA[2], true, "toplama");
        tus.ekran.focus({ preventScroll: true }); h.scrollIntoView({ block: "nearest", behavior: "smooth" });
      };
      const adimCiz = () => {
        if (ai >= adimlar.length) return hesapAc();
        const a = adimlar[ai]; let deneme = 0;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts${a.uc || a.sec.length > 2 ? " dt-uc" : ""}">${a.sec.map(([t, d, tip], j) => `<button class="opt" type="button" data-dd="${d}" data-tip="${tip || ""}" data-j="${j}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false && ai > 0) SES.konus(balonOku(a.s).replace(/^\d\.\s*/, ""));
        const gec = (sonuc, gecikme) => { KAYIT.olay("dedektif-adim-sec", { seviye: sv.no, adim: a.ad, sonuc, tip: o.tip }); if (a.ad === "tahmin") q.tahmin = sonuc; ai++; setTimeout(adimCiz, gecikme); };
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.dd === "1") { $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`; yak(a.satir); return gec(deneme === 0 ? 1 : 2, 350); }
          deneme++; q.hata.push(a.ad); b.classList.add("wrong"); b.disabled = true;
          const sat = a.satirOf ? a.satirOf(b.dataset.tip) : a.satir, ip = a.ipucuOf ? a.ipucuOf(b.dataset.tip) : a.ipucu; yak(sat);
          const kalan = $$(".opt:not(:disabled)", kutu);
          if (deneme >= 2 || kalan.length === 1) {   // iki şıkta tek yanlış yeter; üç şıkta iki yanlışta gösterilir
            $$(".opt", kutu).forEach(x => { x.disabled = true; if (x.dataset.dd === "1") x.classList.add("right"); });
            if (a.ad === "ifade") q.ifadeGoster = true;
            geri.hidden = false; geri.innerHTML = `<b>${esc(ip)}</b> ${a.sonra}`; SES.konus(ip);
            return gec(0, 900);
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${sat}. satırına bak.</b> ${esc(ip)}`; SES.konus(`Kartın ${sat}. satırına bak. ${ip}`);
        });
      };
      const bitir = res => {
        q.bitti = true; tus.goster(o.r); tus.ekran.classList.add(res === 0 ? "goster" : "dogru");
        $(".bc-soru", root).innerHTML = bcSay(o.r); $(".bc-soru", root).classList.add("tamam");
        const ilk = res === 1 && !q.hata.length, son = res === 0 || q.ifadeGoster ? 0 : ilk ? 1 : 2;
        const ovgu = son === 1 ? pick(["Harika dedektiflik! Önce düşündün, sonra hesapladın.", "Doğru! Her ipucunu dikkatle topladın.", "Doğru! Adım adım gittin."]) : son === 2 ? pick(["Doğru! Takıldığın yerde ipucunu iyi kullandın.", "Doğru! Pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        const tek = o.tip === "carp" && o.p.a <= 6 ? `<div class="bc-satir">${Array(o.p.a).fill(cbIs(o.p.b)).join(" + ")} = ${bcSay(o.r)}</div><p class="ek">Aynı değişim ${o.p.a} kez: çarpma tekrarlı toplamadır.</p>` : "";
        fb.hidden = false; fb.className = son === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(o.r)}</b>` : ""}</div><div class="dt-anlam">${o.tur === "kac" ? "" : "Değişim: "}<b>${sayiYaz(o.r)}${o.birim && o.birim !== "puan" ? NB + o.birim : ""}</b> → ${esc(o.anlam(o.r))}. <span class="ek">${q.tahmin === 1 ? "Tahminin tuttu ✓" : ""}</span></div>`;
        $(".bc-alt", root).innerHTML = o.tip === "topla" ? bcDogru(o.p) : tek; bcYuruBaslat(root);
        if (son > 0) SES.konus(`${ovgu} ${o.anlam(o.r)}.`);
        st.sonuc[st.i] = { r: son, h: q.hata.length ? q.hata[0].split(":")[0] : null };
        const hesapH = q.hata.filter(h => h.startsWith("hesap"));
        KAYIT.olay("dedektif-soru", { seviye: sv.no, tip: o.tip, baglam: o.baglam, soru: okuMetin(), islem: cbIfadeDuz(o.p.a, o.p.op, o.p.b), cevap: o.r, sonuc: son,
          hata: q.hata.length ? q.hata.join(",") : undefined, hesapHata: hesapH.length ? hesapH.join(",") : undefined, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = dtKayit.get(); kk.son = [...kk.son, o.anahtar].slice(-30); dtKayit.set(kk);
        $(".bc-ileri", root).hidden = false; $("[data-dt-ileri]", root).focus({ preventScroll: true });
      };
      const tus = tusBagla(v => {
        if (v === o.r) { bitir(q.hesapYanlis === 0 ? 1 : 2); return true; }
        let ip;
        if (carpBol) { const h = cpSoru(o.tip === "carp" ? "carp" : "bol", o.p.a, o.p.b, "÷").hata(v);
          ip = h.h === "isaret" ? { h: "isaret", satir: 2, m: "Sayı doğru ama işaret yanlış. 3. adımdaki tahminine bak." } : h; }
        else { const hh = bcHata(o.p, v, false), b2 = bcIpucu(o.p, hh); ip = { h: hh, satir: b2.satir, m: b2.m }; }
        q.hata.push(`hesap:${ip.h}`); q.hesapYanlis++;
        $$(".dt-yan .bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === ip.satir));
        if (q.hesapYanlis >= 2) { bitir(0); return false; }
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(ip.m)}</div><div class="ek">Pisi'nin kartında yanan satıra bak, sonra yeniden yaz.</div>`; SES.konus(ip.m);
        return false;
      }, () => q.bitti);
      sonrakiDugme(); $("[data-dt-bitir]", root).onclick = () => { SES.dur(); dtAna(root); };
      adimCiz();
    };
    // Kesir kutuları (Kesirli parçanın hesap adımı; Beceri'nin kutularıyla aynı görünüm): pay, payda; "↓ Paydaya geç" tuşu ya da kutuya dokunarak geçilir
    const kesirBagla = (kontrol, bitmis) => {
      const txt = $(".kp-txt", root), ekran = $(".kp-ekran", root); let kb = { p: "", d: "" }, akt = "p", temizle = false;
      const ciz2 = () => { txt.innerHTML = `<span class="ks-giris"><span class="ks-k"><b class="ks-kutu${akt === "p" ? " akt" : ""}" data-kb="p" aria-label="pay">${kb.p}</b><i class="ks-cizgi"></i><b class="ks-kutu${akt === "d" ? " akt" : ""}" data-kb="d" aria-label="payda">${kb.d}</b></span></span>`;
        const sk = $(".kp-k[data-k='sonraki']", root); if (sk) sk.textContent = akt === "d" ? "↑ Paya dön" : "↓ Paydaya geç"; };
      const uyar = m => { const fb = $(".fb", root); fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>${m}</b></div>`; };
      const basK = t => {
        if (bitmis()) return;
        if (t === "ok") {
          const eks = ["p", "d"].filter(x => !kb[x]);
          if (eks.length) { akt = eks[0]; ciz2(); return uyar(`Önce kutuları doldur. Boş kalan: ${eks.map(x => x === "p" ? "pay" : "payda").join(" ve ")}.`); }
          if (+kb.d === 0) { akt = "d"; ciz2(); return uyar("Payda 0 olamaz!"); }
          if (!kontrol({ p: +kb.p, d: +kb.d, s: 1 }) && !bitmis()) { temizle = true; ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); }
          return;
        }
        if (temizle) { temizle = false; kb = { p: "", d: "" }; akt = "p"; }
        if (t === "sil") { if (!kb[akt] && akt === "d") akt = "p"; else kb[akt] = kb[akt].slice(0, -1); }
        else if (t === "sonraki" || t === "onceki") akt = akt === "p" ? "d" : "p";
        else if (t === "p" || t === "d") akt = t;
        else if (/^\d$/.test(t) && kb[akt].length < 3) kb[akt] = (kb[akt] === "0" ? "" : kb[akt]) + t;
        ekran.classList.remove("yanlis"); ciz2();
      };
      $$(".kp-k[data-k=',']", root).forEach(b => b.remove());
      const ek = $(".kp-k[data-k='−']", root); ek.dataset.k = "sonraki"; ek.classList.remove("kp-eksi"); ek.classList.add("ks-gec");
      $(".kp-imlec", root).hidden = true; ekran.classList.add("ks-ekran");
      txt.addEventListener("click", e => { const b = e.target.closest("[data-kb]"); if (b) basK(b.dataset.kb); });
      $(".kp-tus", root).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) basK(b.dataset.k); });
      ekran.addEventListener("keydown", e => { const m = { Enter: "ok", Backspace: "sil", ArrowDown: "sonraki", ArrowRight: "sonraki", Tab: "sonraki", ArrowUp: "onceki", ArrowLeft: "onceki", "/": "sonraki" }[e.key] || e.key;
        if (/^\d$/.test(m) || ["ok", "sil", "sonraki", "onceki"].includes(m)) { e.preventDefault(); basK(m); } });
      ekran.addEventListener("click", () => ekran.focus());
      ciz2();
      return { goster: v => { kb = { p: String(v.p), d: String(v.d) }; akt = null; ciz2(); ekran.classList.remove("yanlis"); $$(".kp-k, .kp-ok", root).forEach(b => b.disabled = true); }, ekran };
    };
    // Kesirli parça: 1) Ne oluyor? (çarp / böl / topla-çıkar) 2) İşlemi seç 3) Hesapla (Pisi'nin "Hangi kural?" kartı; sonuç tam sayıysa tuş takımı, değilse kesir kutuları)
    const kdCiz = () => {
      const o = liste[st.i], t0 = simdi(), q = { hata: [], ifadeGoster: false, hesapYanlis: 0, bitti: false }, tam = o.Q === 1, p = o.p;
      const hq = o.tip === "topla" ? pdSoru(p.a, p.b, p.c, p.d, p.op, 2) : krSoru(p.a, p.b, p.c, p.d, p.op, { id: "kuralb", isr: false, sev: 0 });
      const okuMetin = () => krSay(`${o.metin} ${o.soru}`);
      root.innerHTML = bas(`Kesirli problemler · ${sv.no}. seviye: ${esc(sv.ad)}`, `<div class="dt-problem"><button class="rd-ses dt-oku" type="button" aria-label="${esc(botAd())} okusun">🔊</button><p>${fx(o.metin)}</p><p class="dt-soru">${fx(o.soru)}</p></div><div class="bc-adimlar"></div>
        <div class="dt-hesap" hidden><div class="bc-islem dt-hesap-islem"></div><div class="bc-yaz"><p class="ek bc-yaz-not">Şimdi Pisi'nin kuralıyla hesapla ve cevabını ${tam ? "tuşlarla" : "kutulara yaz (pay üstte, payda altta)"}${tam ? " yaz" : ""}.</p>${keypadHTML({ birim: o.birim })}</div></div>`);
      const adimKutu = $(".bc-adimlar", root), fb = $(".fb", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      $(".dt-oku", root).onclick = () => SES.konus(okuMetin());
      if (ayar().kartOku !== false) SES.konus(okuMetin());
      const NE = [["Bir çokluğun kesri kadarı soruluyor (…'ini, …'sini) ya da aynı miktar tekrar ediyor → çarp", o.tip === "carp" ? 1 : 0, "carp"], ["“Kaç tane sığar?” ya da eşit paylaştırma → böl", o.tip === "bol" ? 1 : 0, "bol"]];
      if (sv.tip.includes("topla")) NE.push(["Toplam soruluyor → topla · Kalan soruluyor → çıkar", o.tip === "topla" ? 1 : 0, "topla"]);
      const neIpucu = o.tip === "carp" ? (o.tekrar ? "Her dakika aynı miktar: aynı miktar tekrar ediyor." : "Kesirden sonra gelen eke bak (…'i, …'si, …'ü): bir çokluğun kesri kadarı soruluyor.")
        : o.tip === "topla" ? (p.op === "-" ? "Bir miktar eksildi; kalan soruluyor. Kesri kadarı sorulmuyor." : "İki miktar birleşiyor; toplam soruluyor. Kesri kadarı sorulmuyor.")
        : o.tur === "sigar" ? "Toplam belli, birinin miktarı belli: toplamın içine kaç tane sığar?" : "Bir miktar eşit paylara ayrılıyor: bir payda ne kadar?";
      const satirTip = o.tip === "carp" ? 1 : o.tip === "bol" ? 2 : 3, ifadeDg = o.secenek.find(x => x[1] === 1)[0];
      const adimlar = [
        { ad: "neden", s: "<b>1. Ne oluyor?</b> Problemi dedektif gibi oku.", satir: satirTip, sec: shuffle(NE), ipucu: neIpucu,
          sonra: o.tip === "carp" ? (o.tekrar ? "Aynı miktar tekrar ediyor: çarpma." : "Bir çokluğun kesri kadarı soruluyor: çarpma.") : o.tip === "bol" ? (o.tur === "sigar" ? "İçinde kaç tane sığar: bölme." : "Eşit paylaştırma: bölme.") : p.op === "-" ? "Kalan soruluyor: çıkarma." : "Toplam soruluyor: toplama." },
        { ad: "ifade", s: "<b>2. İşlemi seç.</b>", satir: satirTip, sec: o.secenek.map(([t, d, tip]) => [fx(t), d, tip]), uc: true,
          ipucuOf: t => t === "bol" ? (o.tip === "carp" ? (o.tekrar ? "Aynı miktar tekrar ediyor: kaç kere · miktar, çarpma." : "Kesri kadarı soruluyor: bölme değil, çarpma (sayı · kesir).") : "Toplam soruluyor: bölme yok, topla.")
            : t === "topla" ? (o.tekrar ? "Aynı miktar tekrar ediyor: kaç kere · miktar, çarpma." : "Kesri kadarı soruluyor: toplama değil, çarpma.") : t === "sira" ? (o.tip === "bol" ? "Önce toplam yazılır, sonra bölen: toplam ÷ birinin miktarı." : "Kalanı bulmak için önce elde olan yazılır, sonra eksilen çıkarılır.")
            : t === "carp" ? (o.tip === "topla" ? (p.op === "-" ? "Kalan soruluyor: çarpma yok, elde olandan içileni çıkar." : "Toplam soruluyor: çarpma yok, topla.") : "Kaç tane sığar ya da paylaştırma var: çarpma değil, bölme.") : "Kartın satırına bak.",
          satirOf: t => t === "sira" ? satirTip : t === "bol" ? (o.tip === "carp" ? 1 : 3) : t === "topla" ? 1 : t === "carp" ? (o.tip === "topla" ? 3 : 2) : satirTip,
          sonra: `İşlem: ${fx(ifadeDg)}` }
      ];
      let ai = 0, sonV = null;
      const hesapAc = () => {
        const h = $(".dt-hesap", root); h.hidden = false;
        $(".dt-hesap-islem", root).innerHTML = `${fx(ifadeDg)} = <span class="bc-soru">?</span>`;
        $(".dt-yan", root).innerHTML = bcKartHTML(BC_SEV_KURALB[2], true, "kuralb");
        tus.ekran.focus({ preventScroll: true }); h.scrollIntoView({ block: "nearest", behavior: "smooth" });
      };
      const adimCiz = () => {
        if (ai >= adimlar.length) return hesapAc();
        const a = adimlar[ai]; let deneme = 0;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts dt-uc">${a.sec.map(([t, d, tip], j) => `<button class="opt" type="button" data-dd="${d}" data-tip="${tip || ""}" data-j="${j}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false && ai > 0) SES.konus("İşlemi seç.");
        const gec = (sonuc, gecikme) => { KAYIT.olay("dedektif-adim-sec", { seviye: sv.no, adim: a.ad, sonuc, tip: o.tip }); ai++; setTimeout(adimCiz, gecikme); };
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.dd === "1") { $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`; yak(a.satir); return gec(deneme === 0 ? 1 : 2, 350); }
          deneme++; q.hata.push(a.ad); b.classList.add("wrong"); b.disabled = true;
          const sat = a.satirOf ? a.satirOf(b.dataset.tip) : a.satir, ip = a.ipucuOf ? a.ipucuOf(b.dataset.tip) : a.ipucu; yak(sat);
          const kalan = $$(".opt:not(:disabled)", kutu);
          if (deneme >= 2 || kalan.length === 1) {
            $$(".opt", kutu).forEach(x => { x.disabled = true; if (x.dataset.dd === "1") x.classList.add("right"); });
            if (a.ad === "ifade") q.ifadeGoster = true;
            geri.hidden = false; geri.innerHTML = `<b>${esc(ip)}</b> ${a.sonra}`; SES.konus(ip);
            return gec(0, 900);
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${sat}. satırına bak.</b> ${esc(ip)}`; SES.konus(`Kartın ${sat}. satırına bak. ${ip}`);
        });
      };
      const rHam = kdF(o.P, o.Q);
      const bitir = res => {
        q.bitti = true; tus.goster(tam ? o.P : (sonV && res > 0 ? sonV : { p: o.P, d: o.Q })); tus.ekran.classList.add(res === 0 ? "goster" : "dogru");
        $(".bc-soru", root).innerHTML = tam ? bcSay(o.P) : pdK(o.P, o.Q); $(".bc-soru", root).classList.add("tamam");
        const ilk = res === 1 && !q.hata.length, son = res === 0 || q.ifadeGoster ? 0 : ilk ? 1 : 2;
        const ovgu = son === 1 ? pick(["Harika dedektiflik! Önce düşündün, sonra hesapladın.", "Doğru! Her ipucunu dikkatle topladın.", "Doğru! Adım adım gittin."]) : son === 2 ? pick(["Doğru! Takıldığın yerde ipucunu iyi kullandın.", "Doğru! Pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        fb.hidden = false; fb.className = son === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${tam ? sayiYaz(o.P) : pdK(o.P, o.Q)}</b>` : ""}</div><div class="dt-anlam">${fx(o.anlam(rHam))}.</div>`;
        $(".bc-alt", root).innerHTML = (hq.son(res, sonV) || {}).html || ""; bcYuruBaslat(root);
        if (son > 0) SES.konus(`${ovgu} ${krSay(o.anlam(rHam))}.`);
        st.sonuc[st.i] = { r: son, h: q.hata.length ? q.hata[0].split(":")[0] : null };
        const hesapH = q.hata.filter(h => h.startsWith("hesap"));
        KAYIT.olay("dedektif-soru", { seviye: sv.no, tip: o.tip, baglam: o.baglam, soru: okuMetin(), islem: balonOku(fx(ifadeDg)), cevap: tam ? o.P : `${o.P}/${o.Q}`, sonuc: son,
          hata: q.hata.length ? q.hata.join(",") : undefined, hesapHata: hesapH.length ? hesapH.join(",") : undefined, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = dtKayit.get(); kk.son = [...kk.son, o.anahtar].slice(-30); dtKayit.set(kk);
        $(".bc-ileri", root).hidden = false; $("[data-dt-ileri]", root).focus({ preventScroll: true });
      };
      const kontrol = v => {
        if (hq.dogru ? hq.dogru(v) : v === hq.cevap) { sonV = typeof v === "object" ? v : null; bitir(q.hesapYanlis === 0 ? 1 : 2); return true; }
        const h0 = typeof v === "number" && v < 0 && -v === o.P ? { h: "isaret", satir: 5, m: "Burada değişim değil, miktar soruluyor: cevap artı." } : hq.hata(v), ip = o.tip === "topla" ? { ...h0, satir: 2 } : h0;
        q.hata.push(`hesap:${ip.h}`); q.hesapYanlis++;
        $$(".dt-yan .bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === ip.satir));
        if (q.hesapYanlis >= 2) { bitir(0); return false; }
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(ip.m)}</div><div class="ek">Pisi'nin kartında yanan satıra bak, sonra yeniden yaz.</div>`; SES.konus(ip.m);
        return false;
      };
      const tus = tam ? tusBagla(kontrol, () => q.bitti) : kesirBagla(kontrol, () => q.bitti);
      sonrakiDugme(); $("[data-dt-bitir]", root).onclick = () => { SES.dur(); dtAna(root); };
      adimCiz();
    };
    // Karışık parça: başlangıç / son durum → 1) Ne soruluyor? 2) İşlemi seç 3) Tahmin 4) Hesap (Pisi'nin toplama kartı);
    // adım adım → 1) Önce ne bulunur? 2) Tek işlemde yaz 3) Hesap (Pisi'nin işlem sırası kartı)
    const kkCiz = () => {
      const o = liste[st.i], t0 = simdi(), q = { hata: [], ifadeGoster: false, hesapYanlis: 0, bitti: false, tahmin: null }, adim = o.tip === "adim", geri_ = o.tip === "bas";
      const dg = o.secenek.find(x => x[1] === 1)[0];
      root.innerHTML = bas(`Karışık problemler · ${sv.no}. seviye: ${esc(sv.ad)}`, `<div class="dt-problem"><button class="rd-ses dt-oku" type="button" aria-label="${esc(botAd())} okusun">🔊</button><p>${o.metin}</p><p class="dt-soru">${o.soru}</p></div><div class="bc-adimlar"></div>
        <div class="dt-hesap" hidden><div class="bc-islem dt-hesap-islem"></div><div class="bc-yaz"><p class="ek bc-yaz-not">Şimdi ${adim ? "işlem sırasıyla" : "Pisi'nin kartıyla"} hesapla ve cevabını yaz.</p>${keypadHTML({ birim: o.birim })}</div></div>`);
      const adimKutu = $(".bc-adimlar", root), fb = $(".fb", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const okuMetin = () => balonOku(`${o.metin} ${o.soru}`);
      $(".dt-oku", root).onclick = () => SES.konus(okuMetin());
      if (ayar().kartOku !== false) SES.konus(okuMetin());
      const NE = [["Başlangıç soruluyor → geriye git: son durum − değişim", geri_ ? 1 : 0, "bas"], ["Son durum soruluyor → başlangıç + değişim", geri_ ? 0 : 1, "son"]];
      const tahDg = adim ? "" : o.tahmin.find(x => x[1])[0];
      const adimlar = adim ? [
        { ad: "neden", s: "<b>1. Önce ne bulunur?</b> Bu problem tek adımda çözülmüyor.", satir: 4, sec: o.once, ipucu: "Sorulanı hemen hesaplama. Önce gereken ara bilgiyi bul: tekrar eden, birleşen ya da her saat değişen ne?",
          sonra: `${o.once.find(x => x[1])[0]}.` },
        { ad: "ifade", s: "<b>2. Tek işlemde yaz.</b> Sırayı düşün.", satir: 4, sec: o.secenek, uc: true,
          ipucuOf: t => t === "sira" ? "Hangi adım önce yapılmalı? Parantez “bunu önce yap” der; burada parantez yanlış yere konmuş." : t === "parantez" ? "Önce bulduğun ara bilgi tek bir sayı gibi kalmalı: onu parantez içine al."
            : t === "karis" ? "Bu işlem problemi anlatmıyor: her sayının neyi gösterdiğine bak." : "Kartın 4. satırına bak.",
          satirOf: () => 4, sonra: `İşlem: <span class="es-ifade">${dg}</span>` }
      ] : [
        { ad: "neden", s: "<b>1. Ne soruluyor?</b> Problemi dedektif gibi oku.", satir: geri_ ? 3 : 2, sec: shuffle(NE),
          ipucu: geri_ ? "Son durum zaten yazıyor. Soru, değişimden önceki durumu soruyor." : "Başlangıç yazıyor, sonra bir değişim var. Soru şimdiki durumu soruyor.",
          sonra: geri_ ? "Başlangıç soruluyor: geriye gideceğiz, son durum − değişim." : "Son durum soruluyor: başlangıç + değişim." },
        { ad: "ifade", s: "<b>2. İşlemi seç.</b> Her sayıya işaretini ver.", satir: geri_ ? 3 : 2, sec: o.secenek, uc: true,
          ipucuOf: t => t === "geri" ? "Geriye gidiyoruz: değişimi geri al. Son durum − değişim." : t === "sira" ? "Son durumdan başla: son durum − değişim."
            : t === "degisim" ? "Değişimin işaretine bak: yükseldi, yukarı, kazandı, yükledi artı; düştü, aşağı, kaybetti, harcadı eksi." : t === "baslangic" ? "Başlangıcın işaretine bak: altı, borç eksi; üstü artı."
            : t === "cikar" ? "Son durum için toplama: başlangıç + değişim." : "Kartın satırına bak.",
          satirOf: t => t === "degisim" || t === "baslangic" ? 1 : geri_ ? 3 : 2, sonra: `İşlem: ${dg}` },
        { ad: "tahmin", s: "<b>3. Tahmin et.</b> Hesaplamadan önce düşün.", satir: 5, sec: shuffle(o.tahmin.slice()),
          ipucu: geri_ ? "Değişim ne yöndeydi? Geriye gidince ters yöne gideriz." : "Değişim ne yönde? Sonuç o yöne gider.", sonra: `${tahDg}.` }
      ];
      let ai = 0;
      const hesapAc = () => {
        const h = $(".dt-hesap", root); h.hidden = false;
        $(".dt-hesap-islem", root).innerHTML = `${adim ? `<span class="es-ifade">${dg}</span>` : dg} = <span class="bc-soru">?</span>`;
        $(".dt-yan", root).innerHTML = adim ? bcKartHTML(BC_SEV_SIRA[3], true, "sira") : bcKartHTML(BC_SEV_TOPLAMA[3], true, "toplama");
        tus.ekran.focus({ preventScroll: true }); h.scrollIntoView({ block: "nearest", behavior: "smooth" });
      };
      const adimCiz = () => {
        if (ai >= adimlar.length) return hesapAc();
        const a = adimlar[ai]; let deneme = 0;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts${a.uc || a.sec.length > 2 ? " dt-uc" : ""}">${a.sec.map(([t, d, tip], j) => `<button class="opt" type="button" data-dd="${d}" data-tip="${tip || ""}" data-j="${j}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false && ai > 0) SES.konus(balonOku(a.s).replace(/^\d\.\s*/, ""));
        const gec = (sonuc, gecikme) => { KAYIT.olay("dedektif-adim-sec", { seviye: sv.no, adim: a.ad, sonuc, tip: o.tip }); if (a.ad === "tahmin") q.tahmin = sonuc; ai++; setTimeout(adimCiz, gecikme); };
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.dd === "1") { $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`; yak(a.satir); return gec(deneme === 0 ? 1 : 2, 350); }
          deneme++; q.hata.push(a.ad); b.classList.add("wrong"); b.disabled = true;
          const sat = a.satirOf ? a.satirOf(b.dataset.tip) : a.satir, ip = a.ipucuOf ? a.ipucuOf(b.dataset.tip) : a.ipucu; yak(sat);
          const kalan = $$(".opt:not(:disabled)", kutu);
          if (deneme >= 2 || kalan.length === 1) {
            $$(".opt", kutu).forEach(x => { x.disabled = true; if (x.dataset.dd === "1") x.classList.add("right"); });
            if (a.ad === "ifade") q.ifadeGoster = true;
            geri.hidden = false; geri.innerHTML = `<b>${esc(ip)}</b> ${a.sonra}`; SES.konus(ip);
            return gec(0, 900);
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${sat}. satırına bak.</b> ${esc(ip)}`; SES.konus(`Kartın ${sat}. satırına bak. ${ip}`);
        });
      };
      const bitir = res => {
        q.bitti = true; tus.goster(o.r); tus.ekran.classList.add(res === 0 ? "goster" : "dogru");
        $(".bc-soru", root).innerHTML = bcSay(o.r); $(".bc-soru", root).classList.add("tamam");
        const ilk = res === 1 && !q.hata.length, son = res === 0 || q.ifadeGoster ? 0 : ilk ? 1 : 2;
        const ovgu = son === 1 ? pick(["Harika dedektiflik! Önce düşündün, sonra hesapladın.", "Doğru! Her ipucunu dikkatle topladın.", "Doğru! Adım adım gittin."]) : son === 2 ? pick(["Doğru! Takıldığın yerde ipucunu iyi kullandın.", "Doğru! Pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        fb.hidden = false; fb.className = son === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(o.r)}</b>` : ""}</div><div class="dt-anlam"><b>${sayiYaz(o.r)}${o.birim && o.birim !== "puan" ? NB + o.birim : ""}</b> → ${esc(o.anlam(o.r))}. <span class="ek">${q.tahmin === 1 ? "Tahminin tuttu ✓" : ""}</span></div>`;
        $(".bc-alt", root).innerHTML = adim ? o.hq.son(1).html : bcDogru(o.p); bcYuruBaslat(root);
        if (son > 0) SES.konus(`${ovgu} ${o.anlam(o.r)}.`);
        st.sonuc[st.i] = { r: son, h: q.hata.length ? q.hata[0].split(":")[0] : null };
        const hesapH = q.hata.filter(h => h.startsWith("hesap"));
        KAYIT.olay("dedektif-soru", { seviye: sv.no, tip: o.tip, baglam: o.baglam, soru: okuMetin(), islem: balonOku(dg), cevap: o.r, sonuc: son,
          hata: q.hata.length ? q.hata.join(",") : undefined, hesapHata: hesapH.length ? hesapH.join(",") : undefined, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = dtKayit.get(); kk.son = [...kk.son, o.anahtar].slice(-30); dtKayit.set(kk);
        $(".bc-ileri", root).hidden = false; $("[data-dt-ileri]", root).focus({ preventScroll: true });
      };
      const tus = tusBagla(v => {
        if (v === o.r) { bitir(q.hesapYanlis === 0 ? 1 : 2); return true; }
        let ip;
        if (adim) ip = o.hq.hata(v);
        else { const hh = bcHata(o.p, v, false), b2 = v === -o.r && o.r !== 0 ? { satir: 5, m: `Sayı doğru ama işaret yanlış. Tahminin neydi? ${tahDg}.` } : bcIpucu(o.p, hh); ip = { h: hh, satir: b2.satir, m: b2.m }; }
        q.hata.push(`hesap:${ip.h}`); q.hesapYanlis++;
        $$(".dt-yan .bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === ip.satir));
        if (q.hesapYanlis >= 2) { bitir(0); return false; }
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(ip.m)}</div><div class="ek">Pisi'nin kartında yanan satıra bak, sonra yeniden yaz.</div>`; SES.konus(ip.m);
        return false;
      }, () => q.bitti);
      sonrakiDugme(); $("[data-dt-bitir]", root).onclick = () => { SES.dur(); dtAna(root); };
      adimCiz();
    };
    const taniCiz = () => {
      const q = liste[st.i], t0 = simdi(); let yanlis = 0, bitti = false;
      root.innerHTML = bas("0. seviye: İşaretini bul", `<p class="bc-tani-soru">Bu ifadeyi <b>tam sayıyla</b> yaz.</p><div class="dt-ifade-buyuk">${q.t}</div><div class="bc-yaz">${keypadHTML({})}</div>`);
      if (ayar().kartOku !== false) SES.konus(`Bu ifadeyi tam sayıyla yaz: ${balonOku(q.t)}`);
      const fb = $(".fb", root), yak = () => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", li.dataset.satir === "1"));
      const son = res => {
        bitti = true; tus.goster(q.v); tus.ekran.classList.add(res === 0 ? "goster" : "dogru");
        const ovgu = res === 1 ? pick(["Doğru! İpucu kelimeyi yakaladın.", "Doğru! Dedektif gibi baktın."]) : res === 2 ? "Doğru! İkinci denemede buldun, pes etmedin." : "Olsun, şimdi birlikte gördük.";
        const ek = q.v === 0 ? `${q.kelime} başlangıç noktasıdır: 0.` : `“${q.kelime}” ${q.v < 0 ? "eksi" : "artı"} demek: ${sayiYaz(q.v, true)}.`;
        fb.hidden = false; fb.className = res === 0 ? "fb show" : "fb ok"; fb.innerHTML = `<div><b>${ovgu}</b> ${esc(ek)}</div>`;
        if (res > 0) SES.konus(`${ovgu} ${ek}`);
        st.sonuc[st.i] = { r: res, h: res === 1 ? null : "tani" };
        KAYIT.olay("dedektif-soru", { seviye: 0, soru: balonOku(q.t), cevap: q.v, sonuc: res, hata: res === 1 ? undefined : "tani", sureSn: Math.round((simdi() - t0) / 1000) });
        $(".bc-ileri", root).hidden = false; $("[data-dt-ileri]", root).focus({ preventScroll: true });
      };
      const tus = tusBagla(v => {
        if (v === q.v) { son(yanlis === 0 ? 1 : 2); return true; }
        yanlis++; yak();
        if (yanlis >= 2) { son(0); return false; }
        const m = q.v === 0 ? "Bu bir başlangıç noktası. Kartın 1. satırına bak." : Math.abs(v) === Math.abs(q.v) ? `Sayı doğru ama işaret yanlış. “${q.kelime}” artı mı, eksi mi? Kartın 1. satırına bak.` : "Sayıya bir daha bak, sonra işaretini düşün. Kartın 1. satırı yardım eder.";
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(m)}</div>`; SES.konus(m); return false;
      }, () => bitti);
      sonrakiDugme(); $("[data-dt-bitir]", root).onclick = () => { SES.dur(); dtAna(root); };
    };
    const probCiz = () => {
      const o = liste[st.i], t0 = simdi(), q = { hata: [], acik: false, ifadeGoster: false, hesapYanlis: 0, bitti: false, tahmin: null };
      root.innerHTML = bas(`${sv.no}. seviye: ${esc(sv.ad)}`, `<div class="dt-problem"><button class="rd-ses dt-oku" type="button" aria-label="${esc(botAd())} okusun">🔊</button><p>${o.metin}</p><p class="dt-soru">${o.soru}</p></div><div class="bc-adimlar"></div>
        <div class="dt-hesap" hidden><div class="bc-islem dt-hesap-islem"></div><div class="bc-donusum"></div><div class="bc-yaz"><p class="ek bc-yaz-not">Şimdi Pisi'nin kartıyla hesapla ve cevabını yaz.</p>${keypadHTML({ birim: o.birim })}</div></div>`);
      const adimKutu = $(".bc-adimlar", root), fb = $(".fb", root);
      const yak = n => $$(".bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === n));
      const okuMetin = () => balonOku(`${o.metin} ${o.soru}`);
      $(".dt-oku", root).onclick = () => SES.konus(okuMetin());
      if (ayar().kartOku !== false) SES.konus(okuMetin());
      const neden = o.tip === "degisim";
      const adimlar = [
        { ad: "neden", s: "<b>1. Ne soruluyor?</b> Sarı yere bak.", satir: neden ? 2 : 3, sec: [["Son durum → başlangıç + değişim (toplama)", neden ? 1 : 0], ["Fark ya da ne kadar değiştiği → büyük sayıdan küçüğü işaretleriyle çıkar (çıkarma)", neden ? 0 : 1]],
          ipucu: neden ? "Soruda önce bir başlangıç var, sonra bir şey değişiyor. Değişimden sonraki durum soruluyor." : "Soruda iki değer var. Aralarındaki fark ya da ne kadar değiştiği soruluyor.",
          sonra: neden ? "Son durum soruluyor: başlangıç + değişim." : "Fark soruluyor: büyük sayıdan küçük sayıyı işaretleriyle çıkar." },
        { ad: "ifade", s: "<b>2. İşlemi seç.</b> Her sayıya işaretini ver.", satir: neden ? 2 : 3, sec: o.secenek.map(([h, d, t]) => [h, d, t]), uc: true,
          ipucuOf: t => t === "degisim" ? "Değişimin işaretine bak: düştü, indi, daldı, harcadı, kaybetti eksi; yükseldi, çıktı, süzüldü, yükledi, kazandı, borcunu ödedi artı." : t === "baslangic" ? "Başlangıcın işaretine bak: altı ve borç eksi, üstü artı. İşaretsiz sayı artıdır."
            : t === "sira" ? "Fark için büyük sayıdan küçük sayıyı işaretleriyle çıkar. Hangisi büyük? Sayı doğrusunda sağdaki sayı büyüktür." : t === "topla" ? "Fark soruluyor: toplama değil, çıkarma yap." : "Son durum için başlangıç ile değişimi topla.",
          satirOf: t => t === "degisim" || t === "baslangic" ? 1 : neden ? 2 : 3,
          sonra: `İşlem: ${neden ? dtIfade(o.p.a, "+", o.p.b) : dtIfade(o.p.a, "-", o.p.b)}` },
        { ad: "tahmin", s: neden ? "<b>3. Tahmin et.</b> Hesaplamadan önce düşün: sonuç nasıl olmalı?" : "<b>3. Tahmin et.</b> Fark nasıl bir sayı olmalı?", satir: 4, sec: o.tahmin,
          ipucu: neden ? (o.p.b > 0 ? "Değişim artı: yukarı ya da fazlaya gidiyor." : "Değişim eksi: aşağı ya da aza gidiyor.") : "Fark, iki değer arasındaki uzaklık gibidir. Uzaklık eksi olur mu?",
          sonra: neden ? `Tahmin: ${o.tahmin.find(x => x[1])[0].toLowerCase()}.` : "Tahmin: fark artı bir sayı." }
      ].filter(a => neden || a.ad !== "tahmin");   // farkta tahmin yok: fark hep artı, adım ezbere dönüyordu (uzman geri bildirimi, 7 Aralık 2026)
      let ai = 0;
      const hesapAc = () => {
        const h = $(".dt-hesap", root); h.hidden = false;
        $(".dt-hesap-islem", root).innerHTML = `${bcYaz(o.p)} = <span class="bc-soru">?</span>`;
        $(".bc-donusum", root).innerHTML = bcSatir1(o.p) + (o.p.op === "-" ? bcSatir2(o.p) : "");
        $(".dt-yan", root).innerHTML = bcKartHTML(BC_SEV_TOPLAMA[4], true, "toplama");   // hesapta Pisi'nin toplama kartı (başka beceri açılmış olsa da)
        tus.ekran.focus({ preventScroll: true }); h.scrollIntoView({ block: "nearest", behavior: "smooth" });
      };
      const adimCiz = () => {
        if (ai >= adimlar.length) return hesapAc();
        const a = adimlar[ai]; let deneme = 0;
        adimKutu.insertAdjacentHTML("beforeend", `<div class="bc-adim"><p>${a.s}</p><div class="opts bc-opts${a.uc ? " dt-uc" : ""}">${a.sec.map(([t, d, tip], j) => `<button class="opt" type="button" data-dd="${d}" data-tip="${tip || ""}" data-j="${j}">${t}</button>`).join("")}</div><p class="bc-adim-geri" hidden></p></div>`);
        const kutu = adimKutu.lastElementChild, geri = $(".bc-adim-geri", kutu);
        if (ayar().kartOku !== false && ai > 0) SES.konus(balonOku(a.s).replace(/^\d\.\s*/, ""));
        const gec = (sonuc, gecikme) => {
          KAYIT.olay("dedektif-adim-sec", { seviye: sv.no, adim: a.ad, sonuc, tip: o.tip });
          if (a.ad === "tahmin") q.tahmin = sonuc;
          ai++; setTimeout(adimCiz, gecikme);
        };
        $$(".opt", kutu).forEach(b => b.onclick = () => {
          if (b.disabled) return;
          if (b.dataset.dd === "1") {
            $$(".opt", kutu).forEach(x => x.disabled = true); b.classList.add("right"); geri.hidden = false; geri.innerHTML = `✓ ${a.sonra}`; yak(a.satir);
            return gec(deneme === 0 ? 1 : 2, 350);
          }
          deneme++; q.hata.push(a.ad); b.classList.add("wrong"); b.disabled = true;
          const sat = a.satirOf ? a.satirOf(b.dataset.tip) : a.satir, ip = a.ipucuOf ? a.ipucuOf(b.dataset.tip) : a.ipucu; yak(sat);
          const kalan = $$(".opt:not(:disabled)", kutu);
          if (deneme >= 2 || kalan.length === 1 && a.sec.length === 2) {   // iki şıkta tek yanlış yeter; üç şıkta iki yanlışta gösterilir
            $$(".opt", kutu).forEach(x => { x.disabled = true; if (x.dataset.dd === "1") x.classList.add("right"); });
            if (a.ad === "ifade" && deneme >= 2) q.ifadeGoster = true;
            geri.hidden = false; geri.innerHTML = `<b>${esc(ip)}</b> ${a.sonra}`; SES.konus(ip);
            return gec(0, 900);
          }
          geri.hidden = false; geri.innerHTML = `<b>Kartın ${sat}. satırına bak.</b> ${esc(ip)}`; SES.konus(`Kartın ${sat}. satırına bak. ${ip}`);
        });
      };
      const bitir = res => {
        q.bitti = true; tus.goster(o.r); tus.ekran.classList.add(res === 0 ? "goster" : "dogru");
        $(".bc-soru", root).innerHTML = bcSay(o.r); $(".bc-soru", root).classList.add("tamam");
        const ilk = res === 1 && !q.hata.length, son = res === 0 || q.ifadeGoster ? 0 : ilk ? 1 : 2;
        const ovgu = son === 1 ? pick(["Harika dedektiflik! Önce düşündün, sonra hesapladın.", "Doğru! Her ipucunu dikkatle topladın.", "Doğru! Adım adım gittin."]) : son === 2 ? pick(["Doğru! Takıldığın yerde ipucunu iyi kullandın.", "Doğru! Pes etmedin."]) : "Olsun, şimdi birlikte gördük.";
        const tahminNot = neden ? `Tahmin: ${o.tahmin.find(x => x[1])[0].toLowerCase()} ${q.tahmin === 1 ? "✓ tuttu" : ""}` : "Fark hep artıdır.";
        const alt = neden && o.p.b < 0 ? `<div class="ek">Bunu ${o.p.a === 0 ? "0" : sayiYaz(o.p.a)} − ${-o.p.b} diye de yazabilirsin; sonuç aynı.</div>` : "";
        fb.hidden = false; fb.className = son === 0 ? "fb show" : "fb ok";
        fb.innerHTML = `<div><b>${ovgu}</b>${res === 0 ? ` Doğru cevap: <b class="dc">${sayiYaz(o.r)}</b>` : ""}</div><div class="dt-anlam"><b>${sayiYaz(o.r)}${o.birim === "puan" || o.birim === "kat" ? "" : NB + o.birim}</b> → ${esc(o.anlam(o.r))}. <span class="ek">${tahminNot}</span></div>${alt}`;
        $(".bc-alt", root).innerHTML = bcDogru(o.p); bcYuruBaslat(root);
        if (son > 0) SES.konus(`${ovgu} ${o.anlam(o.r)}.`);
        const hesapH = q.hata.filter(h => h.startsWith("hesap"));
        st.sonuc[st.i] = { r: son, h: q.hata.length ? q.hata[0].split(":")[0] : null };
        KAYIT.olay("dedektif-soru", { seviye: sv.no, tip: o.tip, baglam: o.baglam, soru: balonOku(`${o.metin} ${o.soru}`), islem: neden ? dtIfadeDuz(o.p.a, "+", o.p.b) : dtIfadeDuz(o.p.a, "-", o.p.b), cevap: o.r, sonuc: son,
          hata: q.hata.length ? q.hata.join(",") : undefined, hesapHata: hesapH.length ? hesapH.join(",") : undefined, sureSn: Math.round((simdi() - t0) / 1000) });
        const kk = dtKayit.get(); kk.son = [...kk.son, o.anahtar].slice(-30); dtKayit.set(kk);
        $(".bc-ileri", root).hidden = false; $("[data-dt-ileri]", root).focus({ preventScroll: true });
      };
      const tus = tusBagla(v => {
        if (v === o.r) { bitir(q.hesapYanlis === 0 ? 1 : 2); return true; }
        const h = bcHata(o.p, v, false), ip = dtIpucu(o, v, h); q.hata.push(`hesap:${h}`); q.hesapYanlis++;
        $$(".dt-yan .bc-kart li", root).forEach(li => li.classList.toggle("yanik", +li.dataset.satir === ip.satir));
        if (q.hesapYanlis >= 2) { bitir(0); return false; }
        fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = `<div><b>Henüz değil.</b> ${esc(ip.m)}</div><div class="ek">Pisi'nin kartında yanan satıra bak, sonra yeniden yaz.</div>`; SES.konus(ip.m);
        return false;
      }, () => q.bitti);
      sonrakiDugme(); $("[data-dt-bitir]", root).onclick = () => { SES.dur(); dtAna(root); };
      adimCiz();
    };
    const turSonu = () => {
      const kk = dtKayit.get(), s = kk.sev[sv.no] = kk.sev[sv.no] || { turlar: [], gecti: false };
      const n = liste.length, c = v => st.sonuc.filter(x => x && x.r === v).length, d = c(1) + c(2);
      const hs = {}; st.sonuc.forEach(x => { if (x && x.h) hs[x.h] = (hs[x.h] || 0) + 1; });
      s.turlar = [...s.turlar, { t: Date.now(), d, n, i: c(1), h: hs }].slice(-10);
      const si2 = sonIki(s, BC_MIN_TUR), yeniAcildi = !s.gecti && si2.tur >= BC_MIN_TUR && si2.oran >= BC_ESIK;
      if (yeniAcildi) s.gecti = true;
      if (sv.no === DT_SEV[DT_SEV.length - 1].no && s.gecti) {
        const G = 864e5;
        if (yeniAcildi || !kk.tekrar) kk.tekrar = { n: 0, sonraki: Date.now() + 3 * G };
        else if (Date.now() >= kk.tekrar.sonraki) { const iyi = d / n >= BC_ESIK; kk.tekrar = { n: kk.tekrar.n + (iyi ? 1 : 0), sonraki: Date.now() + (iyi ? [10, 30, 30][Math.min(kk.tekrar.n, 2)] : 2) * G }; }
      }
      dtKayit.set(kk); renderNav();
      KAYIT.olay("dedektif-tur", { seviye: sv.no, dogru: d, ilk: c(1), toplam: n, sureDk: Math.round((simdi() - st.t0) / 6000) / 10, hatalar: Object.keys(hs).length ? hs : undefined });
      const sonraki = DT_SEV[si + 1], oran = d / n, enCok = Object.entries(hs).sort((a, b) => b[1] - a[1])[0];
      const mesaj = yeniAcildi ? (sonraki ? `Harika dedektif! ${sv.ad} seviyesini geçtin, ${sonraki.no}. seviye açıldı: ${sonraki.ad}.` : dtTanim(S.dt.id).bitis)
        : oran >= BC_ESIK ? "Çok iyi! İpuçlarını dikkatle topladın." : `İyi çalıştın. ${enCok ? `Sıradaki hedefin: ${((S.dt.id === "carpma" || S.dt.id === "kesir") && enCok[0] === "neden" ? "ne olduğunu bulmak: çarp mı, böl mü" : DT_HATA_AD[enCok[0]]) || enCok[0]}. ` : ""}Bir tur daha yaparsan daha kolay gelecek.`;
      root.innerHTML = `<div class="stage"><div class="kicker">İşlem Dedektifi · ${sv.no}. seviye · Tur sonucu</div><h3>${yeniAcildi ? "Yeni seviye açıldı!" : oran >= BC_ESIK ? "Dedektiflik tamam!" : "Tur bitti!"}</h3>${robotDer(mesaj)}
        <div class="done-stats"><div class="stat"><b>${c(1)}</b><span>hepsi ilk seferde</span></div><div class="stat"><b>${c(2)}</b><span>ipucuyla doğru</span></div><div class="stat"><b>${c(0)}</b><span>birlikte öğrendik</span></div></div>
        <p class="ek">Bu seviyede ${si2.tur} tur · bu turda ${yuzde(si2.oran)} doğru${s.gecti ? "" : ` · sonraki seviye için bir turda ${yuzde(BC_ESIK)}`}.</p>
        <div class="row">${yeniAcildi && sonraki ? `<button class="btn primary" data-yeni>${sonraki.no}. seviyeyi dene</button>` : ""}<button class="btn${yeniAcildi && sonraki ? " ghost" : " primary"}" data-tekrar>Bir tur daha</button><button class="btn ghost" data-ana>Seviyelere dön</button></div></div>`;
      SES.konus(mesaj);
      siraDugme($(".stage .row", root), dtHash(S.dt.id));
      $("[data-tekrar]", root).onclick = () => { SES.dur(); dtTur(root, si); };
      $("[data-ana]", root).onclick = () => { SES.dur(); dtAna(root); };
      const yb = $("[data-yeni]", root); if (yb) yb.onclick = () => { SES.dur(); dtBasla(root, si + 1); };
    };
    ciz();
  }

  // 🔊 düğmesi metni robotun sesiyle okur: HTML'den düz metne çevrilir, {{İngilizce}} parçalar korunur (İngilizce sesle okunur).
  const balonOku = h => String(h).replace(/<span class="en"[^>]*>(.*?)<\/span>/g, "{{$1}}").replace(/<(button|svg)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, " ")
    .replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, " ").trim();
  const robotDer = (metin, cls = "") => { const b = (S.ders && S.ders.bot) || {};
    return `<div class="robot-der ${cls}"><div class="rd-mask" aria-hidden="true">${b.svg || ""}</div><div class="rd-balon">${b.ad ? `<b class="rd-ad">${esc(b.ad)}</b>` : ""}<button class="rd-ses" type="button" data-say="${esc(balonOku(metin))}" aria-label="${esc(b.ad || "Robot")} okusun" ${tts.voice ? "" : "hidden"}>${ICON.ses}</button><div class="rd-metin">${metin}</div></div></div>`; };
  const davetMetni = o => {
    const dogru = qKind(o) === "secim" ? (o.secenekler || [])[o.dogru] : qKind(o) === "nokta" ? o.nokta : o.cevap;
    return `Bu soruyu anlamadım: "${kisa(o.soru, 200)}" Doğru cevap: "${kisa(dogru, 120)}". Bu cevap neden doğru, kısaca ve adım adım açıklar mısın?`;
  };

  // Her soruyu izler: süre, ilk cevap, ipucu, yanlış şıklar; sonucu kaydeder ve robot koça haber verir.
  function izle(el, o, opts) {
    const st = opts.state = opts.state || { wrong: [], result: undefined };
    if (opts.izlendi || st.result !== undefined) return;          // geri yüklenen (zaten kaydedilmiş) soru
    opts.izlendi = true;
    const t0 = simdi(); let ilk = null;
    el.addEventListener("click", e => {
      if (ilk === null && e.target.closest(".opt, .cumle, .kp-k, .kp-ok, .sd-hit")) ilk = simdi();
    }, true);
    const asil = opts.onDone;
    opts.onDone = r => {
      const sn = (simdi() - t0) / 1000, ilkSn = ilk ? (ilk - t0) / 1000 : sn, esik = okumaEsik(soruKelime(o));
      const bayrak = ilkSn < esik ? ["hizli"] : [];
      KAYIT.olay("soru", { soru: kisa(o.soru), tur: qKind(o), sonuc: r, sureSn: +sn.toFixed(1), ilkSn: +ilkSn.toFixed(1), esikSn: +esik.toFixed(1),
        ipucu: st.yardim || 0, yanlis: (st.wrong || []).map(j => kisa((o.secenekler || [])[j], 40)), kanit: st.kanit,
        tekrar: !!opts.tekrar, eski: !!opts.eski, kavram: (opts.kavram && opts.kavram.ad) || o.kavram || "", bayrak,
        // Dikkat paketi: aynı kayıtta analiz için — kalp: 1 ilk dokunuşta, 2 ikinci, 0 gösterildi, -1 bulmasız (seri ödülü), -2 bulmasız (okuma yaklaşımı: Öğren ve metinli sorular, soru kelimesi sarı), -3 bulmasız (Test: soru öncesi adım kapalı);
        // ne: "Bu soru senden ne istiyor?" adımı (1 ilk seçimde, 2 ikincide); ikiz: ikiz sorunun çift adı; metinli; tuzak: seçilen tuzak şık sayısı
        ...(S.data && S.data.dikkat ? { dikkat: true, kalp: st.kalp, ne: st.ne, ikiz: o.ikiz, metinli: !!(o.serit && kanitli(o)), tuzak: (st.wrong || []).filter(j => (o.tuzak || []).includes(j)).length } : {}) });
      KAYIT.sayac(s => { s.soru = (s.soru || 0) + 1; if (r === 1) s.ilk = (s.ilk || 0) + 1; if (r === 2 && st.yardim) s.ipucu = (s.ipucu || 0) + 1; });
      if (st.kalp === -3 && S.data && S.data.dikkat) onAdimKaydet("soru", r === 1);   // soru öncesi adım kapalıyken (kademeli: geri açılma ölçüsü)
      asil && asil(r);
      KOC.soruSonrasi(o, r, bayrak, opts);
    };
  }

  // Oyunlarda art arda hızlı yanlış dokunuş → "Dur, düşün" (+ veli ayarıyla 3 sn düşünme molası)
  const OYUN = { son: 0, art: 0 };
  function oyunHata(box, oyun) {
    const t = simdi(), hizli = t - OYUN.son < 1500; OYUN.son = t;
    OYUN.art = hizli ? OYUN.art + 1 : 0;
    if (OYUN.art < 1) return;
    OYUN.art = 0; KAYIT.olay("oyun-rastgele", { oyun });
    KOC.goster("rastgele", "Dur, önce düşün. Kartı oku, eşini zihninde bul, sonra dokun. Rastgele dokunmak yıldız kazandırmaz.");
    if (ayar().oyunKilit && box) { box.classList.add("dusun-mola"); setTimeout(() => box.classList.remove("dusun-mola"), 3000); }
  }

  // ---------- Çoklu deneme soru bileşeni ----------
  // o: {soru, secenekler, dogru, ipucu, aciklama}; opts: {onDone(result), backToInfo, classMode}
  // Soru türleri: seçenekli (secenekler + dogru), sayı doğrusunda nokta seçme (nokta + sayiDogrusu),
  // sayı yazma (cevap; tuş takımıyla). sayiDogrusu seçenekli ve yazmalı sorularda da yalnızca gösterim olarak eklenebilir.
  const qKind = o => o.nokta !== undefined ? "nokta" : o.cevap !== undefined ? "girdi" : "secim";
  // ---------- Paragraf ve "Kanıtı bul" (Okuma Dedektifi) ----------
  // Soruya isteğe bağlı: "metin" (cümle dizisi; paragraflı metinde dizi dizisi; diyalogda {"kim", "s"}),
  // "tablo" ({baslik?, basliklar, satirlar}), "metinBaslik", "kanit" (kanıt cümlelerinin sırası, 0'dan; tablo satırı "t0", "t1"…),
  // "kanitIpucu". kanit varsa önce kanıt cümlesine dokunulur, sonra şıklar açılır (2 hak; 2. yanlışta kanıt gösterilir).
  // "ima": true → seçenekler "açıkça yazıyor / ima ediliyor" olur (secenekler verilmezse).
  const IMA_SEC = ["Metinde açıkça yazıyor.", "Metinde yazmıyor, ima ediliyor."];
  const cumleMetin = c => typeof c === "string" ? c : (c && c.s) || "";
  const paragraflar = m => !m || !m.length ? [] : Array.isArray(m[0]) ? m : [m];
  const kanitli = o => !!(o.kanit && o.kanit.length && (o.metin || o.tablo));
  // ders.json "olumsuzVurgu": true → soru kökündeki olumsuz ifadeler kırmızı işaretlenir
  const OLUMSUZ_RE = /(?<!\p{L})(değildir|değinilmemiştir|değinilmez|söz edilmemiştir|bahsedilmemiştir|yer verilmemiştir|çıkarılamaz|ulaşılamaz|söylenemez|yer almaz|bulunmaz|yoktur|olamaz|yanlıştır|gösterilemez|desteklemez|yapmaz|söylenmemiştir|yer almamaktadır)(?!\p{L})/giu;
  const soruMetni = o => { const h = rx(o.soru); return S.ders && S.ders.olumsuzVurgu ? h.replace(OLUMSUZ_RE, '<mark class="olumsuz">$1</mark>') : h; };
  function pasajHTML(o) {
    if (!o.metin && !o.tablo) return "";
    const kl = kanitli(o), dk = kl ? ' role="button" tabindex="0"' : "", ps = paragraflar(o.metin);
    let i = 0;
    // Kanıtlı metinde {{İngilizce}} cümle dokununca okunmaz (dokunuş kanıt seçimidir); metnin tamamı "Dinle" ile İngilizce sesle okunur (ing1 dikkat paketi)
    const cm = c => `<span class="cumle" data-c="${i++}"${dk}>${kl ? fx(esc(cumleMetin(c)).replace(EN_RE, '<span lang="en">$1</span>')) : rx(cumleMetin(c))}</span>`;
    const govde = ps.map(p => p.some(c => c && c.kim) ? `<div class="diyalog">${p.map(c => `<p>${c.kim ? `<b class="kim">${esc(c.kim)}:</b> ` : ""}${cm(c)}</p>`).join("")}</div>`
      : `<p class="pasaj-p">${p.map(cm).join(" ")}</p>`).join("");
    const t = o.tablo, tablo = t ? `<div class="tablo-wrap"><table class="pasaj-tablo">${t.baslik ? `<caption>${esc(t.baslik)}</caption>` : ""}<thead><tr>${t.basliklar.map(h => `<th>${esc(h)}</th>`).join("")}</tr></thead>
      <tbody>${t.satirlar.map((r, j) => `<tr class="cumle" data-c="t${j}"${dk}>${r.map(x => `<td>${esc(x)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>` : "";
    const oku = [o.metinBaslik, ...ps.flat().map(c => (c && c.kim ? c.kim + ": " : "") + cumleMetin(c))].filter(Boolean).join(" ");
    return `<div class="pasaj${kl ? " kanitli" : ""}">${o.metinBaslik ? `<div class="pasaj-bas">${esc(o.metinBaslik)}</div>` : ""}${govde}${tablo}${o.metin ? `<div class="row">${listenBtn(oku)}</div>` : ""}</div>`;
  }
  // Soru/adım görseli (isteğe bağlı o.svg; Matematik Tema 2 ile eklendi): kavram çizimlerinden farklı viewBox, şeffaf zemin
  function gorselHTML(o) { return o && o.svg ? `<div class="q-gorsel">${o.svg}</div>` : ""; }
  function questionHTML(o, idx) {
    const kind = qKind(o);
    if (o.ima && !o.secenekler) o.secenekler = IMA_SEC;
    const kl = kind === "secim" && kanitli(o);
    const body = kind === "nokta" ? `<div class="sd-wrap sd-pick">${sdHTML(o.sayiDogrusu || {}, true)}</div>`
      : kind === "girdi" ? `${o.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(o.sayiDogrusu)}</div>` : ""}${keypadHTML(o)}`
      : `${o.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(o.sayiDogrusu)}</div>` : ""}${kl ? `<div class="kanit-adim" aria-live="polite">${ICON.bak}<span><b>Kanıtı bul:</b> ${o.tablo ? "Metinde ya da tabloda cevabı gösteren yere dokun." : "Metinde cevabı gösteren cümleye dokun."}</span></div>` : ""}<div class="opts"${kl ? " hidden" : ""}>${o.secenekler.map((s, j) => `<button class="opt" data-o="${j}">${"abcd"[j]}) ${fx(esc(String(s).replace(EN_RE, "$1")))}</button>`).join("")}</div>`;
    return `<div class="q q-${kind}">${pasajHTML(o)}
      <p class="q-text">${idx ? `<span class="qn">${idx}.</span>` : ""}<span>${soruMetni(o)}</span></p>${gorselHTML(o)}
      <div class="yardim-satir"><button class="yardim-btn" type="button" data-yardim hidden>${ICON.ampul}İpucu</button></div><div class="yardim" hidden></div>
      ${o.dinle ? `<div class="q-listen"><button class="say-en big" data-say-en="${esc(o.dinle)}" ${tts.en ? "" : "hidden"}>${ICON.ses}<span>Dinle</span></button><button class="say-en slow" data-say-en="${esc(o.dinle)}" data-slow ${tts.en ? "" : "hidden"}>${ICON.yavas}<span>Yavaş</span></button></div>` : ""}
      ${body}
      <div class="fb" hidden></div></div>`;
  }
  // ---------- İpucu (soru cevaplanmadan önce isteğe bağlı yardım) ----------
  // Sırayla açılır: 1) Hatırla: bağlı kavramın kısa anlatımı (o.yardim.hatirla ya da opts.kavram),
  // 2) çözüme yönlendiren adımlar (o.yardim.adimlar; yoksa o.ipucu). Cevabı söylemez.
  // İpucu kullanılırsa doğru cevap "ipucuyla doğru" (2) sayılır. İlk yanlışta açılmamış sıradaki adım kendiliğinden açılır.
  function wireYardim(el, o, opts, state) {
    const btn = $("[data-yardim]", el), box = $(".yardim", el);
    const none = { used: false, yanlis: () => false, bitti() {} };
    if (!btn || !box) return none;
    const kv = opts.kavram, y = o.yardim || {};
    const hat = y.hatirla ? { metin: y.hatirla } : kv && (kv.aciklama || kv.akilda) ? { ad: kv.ad, metin: kv.aciklama || "", akilda: kv.akilda, svg: kv.svg } : null;
    const adim = y.adimlar && y.adimlar.length ? y.adimlar : o.ipucu ? [o.ipucu] : [];
    const parca = [...(hat ? [{ t: "hat", ...hat }] : []), ...adim.map((m, i) => ({ t: "adim", m, i, n: adim.length }))];
    if (!parca.length) return none;
    state.yardim = state.yardim || 0;
    const ciz = () => {
      box.hidden = !state.yardim;
      box.innerHTML = `<div class="y-kicker">${ICON.ampul}İpucu</div>` + parca.slice(0, state.yardim).map(p => p.t === "hat"
        ? `<div class="y-hat">${p.svg || ""}<div><b>Hatırla${p.ad ? ": " + (isEn() ? `<span lang="en">${esc(p.ad)}</span>` : esc(p.ad)) : ""}</b>${p.metin ? `<p>${rx(p.metin)}</p>` : ""}${p.akilda ? `<span class="key"><b>Akılda kalsın</b>${rx(p.akilda)}</span>` : ""}</div></div>`
        : `<div class="y-adim">${p.n > 1 ? `<span class="y-no">${p.i + 1}</span>` : ""}<p>${rx(p.m)}</p></div>`).join("")
        + (state.yardim ? `<div class="row">${listenBtn(parca.slice(0, state.yardim).map(p => p.t === "hat" ? `${p.ad || ""}. ${p.metin} ${p.akilda || ""}` : p.m).join(". "))}</div>` : "");
      btn.hidden = !!state.bitti || state.yardim >= parca.length;
      btn.innerHTML = `${ICON.ampul}${state.yardim ? "Bir ipucu daha" : "İpucu"}`;
    };
    btn.onclick = () => { state.yardim++; ciz(); box.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
    ciz();
    return {
      get used() { return state.yardim > 0; },
      // "yeni": panelde yeni bir adım açıldı; "hepsi": ipuçlarının hepsi zaten açık; false: ipucu hiç kullanılmadı
      yanlis() { if (!state.yardim) return false; if (state.yardim < parca.length) { state.yardim++; ciz(); return "yeni"; } return "hepsi"; },
      bitti() { state.bitti = true; btn.hidden = true; }
    };
  }
  const yanlisMetin = (o, yr) => yr === "yeni" ? "İpucuna yeni bir adım ekledim. Ona bak ve tekrar dene."
    : yr === "hepsi" ? "İpucunu bir kez daha, adım adım oku. Sonra tekrar dene." : rx(o.ipucu || "Bilgiyi bir kez daha düşün.");

  // ---------- Sorunun kalbi (dikkat pilotu, d.dikkat) ----------
  // Soru vurgusuz gelir; şıklar gizlidir. Ela sorunun asıl sorulan kısmına (o.bolge: soruda birebir geçen ifadeler; yoksa o.tetik)
  // dokunur. Doğru yer → bölge kırmızı olur, devam açılır. Yanlış yer → yön ipucu; 2. yanlışta bölge kendiliğinden gösterilir. Bekleme çubuğu yok.
  // Seri: 5 kez üst üste ilk dokunuşta bulursa sonraki 3 soru bulmasız (olumsuz sorular hariç). Olaylar: kalp-bul, kalp-seri.
  const KALP_OLUMSUZ = /DEĞİL|değil|ARANMAZ|aranmaz|yanlıştır|YANLIŞTIR|kullanmaz|KULLANMAZ|önermedi|yapılmaz|yapamaz|olamaz/u;
  const kalpBolge = o => ((o.bolge && o.bolge.length ? o.bolge : o.tetik) || []).filter(t => t && String(o.soru || "").includes(t));
  const kalpOlumsuz = o => KALP_OLUMSUZ.test(o.soru || "") || String(o.soru || "").search(OLUMSUZ_RE) >= 0;   // Türkçe'deki olumsuz kökler de (değinilmemiştir, söylenemez…)
  const kalpSeri = () => { S.kalpSeri = S.kalpSeri || {}; return (S.kalpSeri[S.konu] = S.kalpSeri[S.konu] || { n: 0, serbest: 0 }); };
  // Bölge sorunun bütün kelimelerini kapsıyorsa (kısa soru: "Enzim nedir?") bulma adımı yok: her yere dokunmak doğru olurdu, düşünmeden dokunma alışkanlığı yapar.
  // İngilizce derslerde {{…}} parçası soru metninin bağlamıdır: kelimeleri sayılmaz, dokunulacak yer değildir (ing1, 6 Kasım 2026).
  const kalpTum = o => { const kel = s => (String(s).match(/[\p{L}\p{N}]+/gu) || []); const b = new Set(kalpBolge(o).flatMap(kel)); return kel(String(o.soru).replace(EN_RE, " ")).every(w => b.has(w)); };
  const kalpDuz = o => !!o.soru && !/[<\[]/.test(o.soru) && kalpBolge(o).length > 0 && !kalpTum(o);   // yalnız düz metinli ve bölgesi seçici sorularda
  // Bu soruda bulma adımı var mı? Seri ödülü hakkını ilk sorulduğunda tüketir; state.kalp = -1 → bu soru bulmasız.
  function kalpGerek(o, state) {
    if (state.kalp !== undefined) return state.kalp !== -1;
    const s = kalpSeri();
    if (s.serbest > 0 && !kalpOlumsuz(o)) { s.serbest--; state.kalp = -1; return false; }
    return true;
  }
  // Soruyu kelime kelime çizer; bul=true → kelimeler dokunulabilir, bul=false → yalnız bölge kırmızı.
  function kalpCiz(alan, o, bul, bolgeler, cls = "kalp") {
    const soru = String(o.soru), ar = [], tk = [];
    (bolgeler || kalpBolge(o)).forEach(b => { const i = soru.indexOf(b); if (i >= 0) ar.push([i, i + b.length]); });
    // {{İngilizce}} parçası tek blok: renkli, dokununca okunur, sorunun kalbi olamaz (tıklama .kk aramadığı için bulma sayılmaz)
    soru.replace(/(\{\{.+?\}\})|((?:(?!\{\{)\S)+)|(\s+)/g, (m, en, kel, bos, ofs) => { if (en) tk.push({ en }); else tk.push({ kel, bos, ic: !!kel && ar.some(([a, b]) => ofs < b && ofs + kel.length > a) }); return m; });
    // Bölgedeki ardışık kelimeler tek bir "kk-run" içinde: vurgu kesintisiz görünür
    let h = "", w = 0, run = false;
    tk.forEach((t, i) => {
      if (t.en) { if (run) { h += "</span>"; run = false; } h += rx(t.en); }
      else if (t.kel) {
        if (t.ic && !run) { h += `<span class="kk-run${bul ? "" : " " + cls}">`; run = true; }
        h += `<span class="kk${t.ic ? " kk-b" : ""}" data-w="${w++}"${bul ? ' role="button" tabindex="0"' : ""}>${esc(t.kel)}</span>`;
        const sonraki = tk[i + 2];
        if (run && !(tk[i + 1] && tk[i + 1].bos && sonraki && sonraki.ic)) { h += "</span>"; run = false; }
      } else h += t.bos;
    });
    alan.innerHTML = h; alan.classList.add("kalp-alan"); if (!bul) alan.classList.add("kalp-tamam");
  }
  function kalpBul(alan, o, state, onTamam) {
    if (!alan || !kalpDuz(o)) { onTamam(-1); return; }
    if (state.kalp !== undefined && state.kalp !== -1) { kalpCiz(alan, o, false); onTamam(state.kalp); return; }
    kalpCiz(alan, o, true);
    const kap = alan.closest(".q-text, .og-soru") || alan, not = document.createElement("p");
    not.className = "kalp-not"; not.setAttribute("role", "status");
    not.innerHTML = `${ICON.bak}<span><b>Soru neyi soruyor?</b> Sorunun kalbine (asıl sorulan kısma) dokun.</span>`;
    kap.after(not);
    const bs = $$(".kk-b", alan), bw = bs.map(x => +x.dataset.w);
    let yanlis = 0, bitti = false; const t0 = simdi();
    const tamam = sonuc => {
      bitti = true; state.kalp = sonuc;
      $$(".kk-run", alan).forEach(x => x.classList.add("kalp")); alan.classList.add("kalp-tamam");
      $$(".kk", alan).forEach(x => { x.removeAttribute("role"); x.removeAttribute("tabindex"); });
      const s = kalpSeri(); let seri = false;
      if (sonuc === 1) { if (++s.n >= 5) { s.n = 0; s.serbest = 3; seri = true; } } else s.n = 0;
      not.className = "kalp-not ok";
      not.innerHTML = seri ? `<span><b>★ Sorunun kalbini 5 kez üst üste ilk seferde buldun!</b> Sonraki 3 soruyu kendi başına çöz.</span>`
        : `<span><b>${sonuc === 1 ? "Evet, sorunun kalbi burası!" : sonuc === 2 ? "Buldun!" : "Sorunun kalbi burası."}</b> Şimdi ne istendiğini aklında tut.</span>`;
      KAYIT.olay("kalp-bul", { soru: kisa(o.soru), sonuc, yanlis, sureSn: +((simdi() - t0) / 1000).toFixed(1) });
      if (seri) KAYIT.olay("kalp-seri", {});
      onTamam(sonuc);
    };
    const dok = k => {
      if (!k || bitti) return;
      if (k.classList.contains("kk-b")) return tamam(yanlis ? 2 : 1);
      yanlis++; k.classList.add("kk-x");
      if (yanlis >= 2) return tamam(0);
      const w = +k.dataset.w, yakin = bw.reduce((a, x) => Math.abs(x - w) < Math.abs(a - w) ? x : a, bw[0]);   // en yakın bölge kelimesine göre yön
      not.innerHTML = `<span><b>Burası değil.</b> ${w < yakin ? "Biraz daha ileriye bak." : "Biraz geriye bak."}</span>`;
      ogSalla(not);
    };
    alan.onclick = e => dok(e.target.closest(".kk"));
    alan.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { const k = e.target.closest(".kk"); if (k) { e.preventDefault(); dok(k); } } };
  }
  // ---------- Kalıplı yazma ipucu: doğru cümleyi seçtir (11 Kasım 2026) ----------
  // Eskiden doğru cümle iki çeldiriciyle karışık, işaretsiz bir liste olarak "Sadece oku" diye gösteriliyordu: Ela yanlış cümleleri de
  // bilgi gibi okuyordu (Kemal fark etti). Artık her parça için "Hangisi doğru?" sorulur; yanlış dokunuş kapanır, 2. yanlışta doğru gösterilir.
  // Bütün parçalar bitince "Anladım, şimdi yazacağım" açılır; yalnız doğru cümle ekranda kalır. Olay: ipucu-sec (dogru 1 ilk dokunuşta, 0 değil).
  const ipSecHTML = (ps, sira) => ps.map((p, j) => `<div class="og-p-ip ip-sec"><b>${esc(p.bas)}</b> <span class="ip-sec-s">Hangisi doğru? Dokun.</span>
    <div class="ip-sec-ops">${(sira[j] || [p.ornek]).map(x => `<button type="button" class="ip-sec-o" data-d="${x === p.ornek ? 1 : 0}">${esc(x)}</button>`).join("")}</div><p class="ip-sec-not" hidden></p></div>`).join("");
  document.addEventListener("click", e => {
    const b = e.target.closest(".ip-sec-o"); if (!b || b.disabled) return;
    const kap = b.closest(".ip-sec"); if (!kap || kap.classList.contains("tamam")) return;
    const bitir = ilk => {
      kap.classList.add("tamam"); $$(".ip-sec-o", kap).forEach(x => { if (x.dataset.d === "1") { x.classList.add("ip-ok"); x.disabled = true; } else x.remove(); });
      const s0 = $(".ip-sec-s", kap); if (s0) s0.textContent = ilk ? "✓ Doğru buldun." : "✓ Doğru cümle bu.";
      const n = $(".ip-sec-not", kap); if (n) n.hidden = true;
      KAYIT.olay("ipucu-sec", { parca: ($("b", kap) || {}).textContent || "", dogru: ilk ? 1 : 0 });
      const kok = kap.parentElement; if (kok && !$(".ip-sec:not(.tamam)", kok)) { const a = $("[data-anladim]", kok.closest(".og-ipucu, .yz-ipucu-kutu") || kok); if (a) a.disabled = false; }
    };
    if (b.dataset.d === "1") return bitir(!$(".ip-x", kap));
    b.disabled = true; b.classList.add("ip-x");
    if ($$(".ip-x", kap).length >= 2) return bitir(false);
    const n = $(".ip-sec-not", kap); n.hidden = false; n.textContent = "Bu değil. Parçanın başlığını bir daha oku.";
  });

  // ---------- Okuma pilotu (ders.json "okuPilot": true; ilk kullanım fen1, 11 Kasım 2026; Kemal'in kararı) ----------
  // Sorunun kalbi hep cümle sonunda olduğu için dokunma adımı "sona dokun" refleksine dönebiliyordu. Pilot derste:
  //  • Öğren'deki kavram sorularında bulma adımı YOK: soru kelimesi (o.vurgu, yoksa o.tetik) sarı fosforlu gelir, şıklar açıktır (state.kalp = -2).
  //  • Test'te o.ne = [doğru, yanlış] olan sorularda dokunma yerine iki seçenekli "Bu soru senden ne istiyor?" adımı (state.ne: 1 ilk seçimde, 2 ikincide).
  //    Doğru seçilince soru kelimesi sarı olur, şıklar açılır. o.ne yoksa eski sorunun kalbi adımı çalışır.
  //  • İkiz sorular (o.ikiz aynı olan iki soru: aynı kök, tek kelime farkı) testte art arda gelir (ikizYanyana, testSec).
  const okuPilot = () => !(S.ders && S.ders.okuPilot === false);   // 12 Kasım 2026: bütün derslerin dikkat paketli konularında varsayılan; kapatmak için ders.json "okuPilot": false
  const vurguBolge0 = o => ((o.vurgu && o.vurgu.length ? o.vurgu : o.tetik) || []).filter(t => t && String(o.soru || "").includes(t));
  const vurguBolge = o => { const v = vurguBolge0(o); return v.length || !kanitli(o) ? v : kalpBolge(o); };   // metinli/kanıtlı soru: vurgu yoksa sorunun kalbi bölgesi sarı
  const vurguDuz = o => !!o.soru && !/[<\[]/.test(o.soru);
  function vurguCiz(alan, o) {
    if (!alan || !vurguDuz(o)) return;
    if (vurguBolge(o).length) kalpCiz(alan, o, false, vurguBolge(o), "vurgu");
    alan.classList.remove("kalp-tamam"); alan.classList.add("vurgu-alan");
  }
  // ---------- Soru öncesi adım (17 Kasım 2026, Kemal'in kararı) ----------
  // Test'te şıklardan önceki adım ("Bu soru senden ne istiyor?", o.ne yoksa sorunun kalbine dokunma) ders ders Veli Paneli'nden seçilir:
  //  kademeli (varsayılan): adım açık başlar; son 10 adımın en az %75'i ilk denemede bulunursa o derste kapanır (soru kelimesi sarı, şıklar açık).
  //    Kapalıyken son 10 sorunun ilk deneme doğruluğu %60'ın altına düşerse yeniden açılır. Durum ela7:<kod>:onadim (buluta eşitlenir), olay "onadim".
  //  acik: hep açık · kapali: hiç yok (Öğren'deki gibi soru kelimesi sarı). Ayar ayar().onAdim[kod]. İkiz sorular her durumda kalır.
  //  Eşikler kalibre değil: Ela'nın kayıtları geldikçe ON_ADIM ile ayarlanır.
  const ON_ADIM = { pencere: 10, kapan: 0.75, acil: 0.60 };
  const ON_ADIM_SECENEK = [["kademeli", "Kademeli (varsayılan)", "Ela ne istendiğini son 10 soruda en az %75 ilk seferde bulunca adım kendiliğinden kapanır; ilk denemede doğruları %60'ın altına düşerse geri gelir."],
    ["acik", "Hep açık", "Her test sorusunda önce “Bu soru senden ne istiyor?” adımı gelir."],
    ["kapali", "Kapalı", "Ön adım yok: soru kelimesi sarı vurgulu gelir, şıklar hemen açılır."]];
  const onAdimSecim = (kod, a) => { const v = ((a || ayar()).onAdim || {})[kod || (S.ders && S.ders.kod)]; return ON_ADIM_SECENEK.some(x => x[0] === v) ? v : "kademeli"; };
  const onAdimDurum = () => store.get(key("onadim"), null) || { durum: "acik", son: [] };
  const onAdimAcik = () => { const s = onAdimSecim(); return s === "acik" || (s === "kademeli" && onAdimDurum().durum !== "kapali"); };
  // tur "adim": ön adımın sonucu (adım açıkken; basari = ilk denemede bulundu). tur "soru": sorunun ilk deneme sonucu (adım kapalıyken).
  // Durum değişirse "kapandi" / "acildi" döner.
  function onAdimKaydet(tur, basari) {
    if (!S.ders || onAdimSecim() !== "kademeli") return "";
    const d = onAdimDurum(), acik = d.durum !== "kapali";
    if ((tur === "adim") !== acik) return "";
    d.son = [...(d.son || []), basari ? 1 : 0].slice(-ON_ADIM.pencere);
    let deg = "";
    if (d.son.length >= ON_ADIM.pencere) {
      const oran = d.son.reduce((a, b) => a + b, 0) / d.son.length;
      if (acik && oran >= ON_ADIM.kapan) deg = "kapandi";
      else if (!acik && oran < ON_ADIM.acil) deg = "acildi";
      if (deg) { d.durum = deg === "kapandi" ? "kapali" : "acik"; d.ts = simdi(); d.son = []; d.not = deg === "acildi";
        KAYIT.olay("onadim", { durum: d.durum, oran: +oran.toFixed(2), pencere: ON_ADIM.pencere }); }
    }
    store.set(key("onadim"), d);
    return deg;
  }
  const ON_KAPANDI = `<div class="on-adim-not"><b>★ Son ${ON_ADIM.pencere} soruda ne istendiğini çok iyi buldun!</b> Bu adım artık dinlenecek: soru kelimesi sarı gelecek, şıklar hemen açılacak.</div>`;
  function neAdim(el, o, state, onTamam, say) {   // say: Test sorusu (kademeli sayaca yazılır)
    const qt = $(".q-text", el), kut = document.createElement("div"); kut.className = "ne-adim"; qt.after(kut);
    const [dogru, yanlis] = o.ne;
    const bitti = () => {
      kut.classList.add("tamam");
      kut.innerHTML = `<span class="ne-tik">✓</span><span>${state.ne === 1 ? "<b>Soruyu çok iyi okudun.</b> " : ""}Soru senden şunu istiyor: <b>${rx(dogru)}</b></span>${deg === "kapandi" ? ON_KAPANDI : ""}`;
      vurguCiz($(".q-text > span:last-child", el), o); onTamam();
    };
    let deg = "";
    if (state.ne !== undefined) return bitti();
    const dn = say && S.ders && onAdimSecim() === "kademeli" ? onAdimDurum() : null;   // adım yeniden açıldıysa ilk soruda kısa not
    const yeniden = !!(dn && dn.not); if (yeniden) { dn.not = false; store.set(key("onadim"), dn); }
    const sira = shuffle([[dogru, 1], [yanlis, 0]]), t0 = simdi(); let hata = 0;
    kut.innerHTML = `${yeniden ? `<p class="on-adim-not">Bir süre bu adımı yeniden yapalım. Soruyu yavaşça oku.</p>` : ""}<p class="ne-s">${ICON.bak}<b>Bu soru senden ne istiyor?</b></p><div class="ne-opts">${sira.map(([t, d]) => `<button class="ne-opt" type="button" data-d="${d}">${rx(t)}</button>`).join("")}</div><p class="ne-not" hidden></p>`;
    kut.onclick = e => {
      const b = e.target.closest(".ne-opt"); if (!b || b.disabled) return;
      if (b.dataset.d === "1") { state.ne = hata ? 2 : 1; KAYIT.olay("ne-bul", { soru: kisa(o.soru), sonuc: state.ne, sureSn: +((simdi() - t0) / 1000).toFixed(1) }); deg = say ? onAdimKaydet("adim", state.ne === 1) : ""; return bitti(); }
      hata++; b.disabled = true; b.classList.add("ne-x");
      const n = $(".ne-not", kut); n.hidden = false; n.innerHTML = "<b>Henüz değil.</b> Soruyu baştan, yavaşça bir daha oku.";
    };
  }
  // İkizler art arda: listede ikizinden ayrı düşen soru, eşinin hemen arkasına alınır.
  function ikizYanyana(l) {
    const out = [], gor = new Set();
    l.forEach(x => { if (gor.has(x)) return; out.push(x); gor.add(x);
      const k = x.q && x.q.ikiz; if (k) l.forEach(y => { if (!gor.has(y) && y.q && y.q.ikiz === k) { out.push(y); gor.add(y); } }); });
    return out;
  }
  // Test için n soru seç: ikiz çiftleri bölünmez; en çok ⌊n/3⌋ çift, kalanı tek sorular (havuz n'den büyükse her çözüşte sorular değişir).
  // sabitMi (isteğe bağlı): her zaman sorulacak sorular (metinli bölümü olmayan Türkçe konularında kanıtlı sorular); n'ye dahil.
  function testSec(sorular, n, sabitMi) {
    const hepsi = sorular.map((q, i) => ({ q, n: i })), sabit = sabitMi ? hepsi.filter(x => sabitMi(x.q)) : [], it = hepsi.filter(x => !sabit.includes(x)), cift = {}, tek = [];
    n = Math.max(1, n - sabit.length);
    it.forEach(x => { if (x.q.ikiz) (cift[x.q.ikiz] = cift[x.q.ikiz] || []).push(x); else tek.push(x); });
    const ciftler = shuffle(Object.values(cift).filter(c => c.length === 2)); Object.values(cift).filter(c => c.length !== 2).forEach(c => tek.push(...c));
    const sec = [], kalanCift = [];
    ciftler.forEach(c => { if (sec.length / 2 < Math.floor(n / 3) && sec.length + 2 <= n) sec.push(...shuffle(c)); else kalanCift.push(c); });
    const yedek = shuffle([...tek, ...kalanCift.map(c => shuffle(c)[0])]);
    while (sec.length < n && yedek.length) sec.push(yedek.shift());
    return [...sec, ...sabit];
  }

  // Yanlış cevaptan sonra: bölgeyi (gerekirse yeniden) kırmızı gösterip yanıp söndürür; hatırlatma satırını döndürür.
  function kalpHatirlat(el, o) {
    const alan = $(".q-text > span:last-child, .og-soru-m", el); if (!alan) return "";
    if (alan.classList.contains("vurgu-alan")) {
      $$(".kk-run", alan).forEach(x => { x.classList.remove("yanip"); void x.offsetWidth; x.classList.add("yanip"); });
      return vurguBolge(o).length ? `<div class="kalp-hatir">Sarı kelimeye tekrar bak: <b>“${esc(vurguBolge(o).join(" … "))}”</b></div>` : "";
    }
    if (!kalpDuz(o)) return "";
    if (!$(".kk-run", alan)) kalpCiz(alan, o, false);
    $$(".kk-run", alan).forEach(x => { x.classList.add("kalp"); x.classList.remove("yanip"); void x.offsetWidth; x.classList.add("yanip"); });
    return `<div class="kalp-hatir">Sorunun kalbine tekrar bak: <b>“${esc(kalpBolge(o).join(" … "))}”</b></div>`;
  }

  function wireQuestion(el, o, opts = {}) {
    const kind = qKind(o);
    izle(el, o, opts);
    if (kind !== "secim") return wireMathQuestion(el, o, opts, kind);
    let tries = 0, finished = false, picked = null;
    const state = opts.state || { wrong: [], result: undefined };
    // Veli ayarı "sikBekle": şıklar, soru okunacak kadar (en çok 5 sn) bekledikten sonra açılır (Kanıtı bul sorularında gerekmez).
    // Dikkat pilotu (S.data.dikkat): bekleme çubuğu yok; şıklar "sorunun kalbi" bulununca açılır. Metinli soruda (kanıtlı) önce soru,
    // sonra metin + "Aradığın" şeridi + kanıt adımı gelir.
    const dikkat = !!(S.data && S.data.dikkat) && !opts.classMode && !document.body.classList.contains("sinif");
    const sikBekleAcik = !dikkat && ayar().sikBekle && !kanitli(o) && state.result === undefined && !state.wrong.length && !opts.classMode;
    if (sikBekleAcik) {
      const ob = $(".opts", el);
      ob.classList.add("bekle"); $$(".opt", ob).forEach(b => b.disabled = true);
      const ms = Math.min(5000, Math.max(1200, okumaEsik(kelimeSay(o.soru)) * 1000));
      setTimeout(() => { ob.classList.remove("bekle"); $$(".opt", ob).forEach(b => { if (!b.classList.contains("wrong") && !finished) b.disabled = false; }); }, ms);
    }
    const pilot = dikkat && okuPilot() && !kanitli(o) && vurguDuz(o);
    // Soru öncesi adım kapalı (veli ayarı ya da kademeli): Test sorusu Öğren'deki gibi gelir — soru kelimesi sarı, şıklar açık (state.kalp = -3)
    const onKapali = pilot && opts.test && (state.kalp === -3 || (state.ne === undefined && state.kalp === undefined && state.result === undefined && !state.wrong.length && !onAdimAcik()));
    // Metinli/kanıtlı soru (17 Kasım 2026): dokunma yok — soru kelimesi sarı, metin + "Aradığın" şeridi + "Kanıtı bul" hemen açık (state.kalp = -2)
    const okuMetin = dikkat && okuPilot() && kanitli(o) && vurguDuz(o);
    if (pilot && opts.ogren) { vurguCiz($(".q-text > span:last-child", el), o); state.kalp = -2; }   // Öğren: bulma yok, soru kelimesi fosforlu
    else if (onKapali) { vurguCiz($(".q-text > span:last-child", el), o); state.kalp = -3; }
    // "Ne istiyor" verisi olmayan Test sorusu (17 Kasım 2026, Kemal'in onayı): sorunun kalbine dokunma yok, soru kelimesi sarı, şıklar açık (state.kalp = -2).
    // Ön adım yalnız "ne istiyor" verisi yazılmış sorularda (ikizler) çıkar. Matematik tuş takımı / sayı doğrusu soruları ayrı (wireMathQuestion: dokunma kalır).
    else if (pilot && opts.test && !(o.ne && o.ne.length === 2)) { vurguCiz($(".q-text > span:last-child", el), o); if (state.kalp === undefined) state.kalp = -2; }
    else if (okuMetin) {
      const pas = $(".pasaj", el), ka = $(".kanit-adim", el), qt = $(".q-text", el);
      vurguCiz($(".q-text > span:last-child", el), o); if (state.kalp === undefined) state.kalp = -2;
      if (pas && qt && !$(".kalp-serit", el)) {
        const sr = document.createElement("div"); sr.className = "kalp-serit";
        sr.innerHTML = `<b>Aradığın:</b> ${esc(o.serit || vurguBolge(o).join(" … "))}`;
        qt.after(sr); sr.after(pas); if (ka) pas.after(ka);
      }
    }
    else if (pilot && o.ne && o.ne.length === 2) {   // Test: "Bu soru senden ne istiyor?" (iki seçenek)
      const ob = $(".opts", el), taze = state.ne === undefined && state.result === undefined && !state.wrong.length;
      if (taze) ob.hidden = true; else if (state.ne === undefined) state.ne = 0;
      if (state.ne === 0) vurguCiz($(".q-text > span:last-child", el), o);
      else neAdim(el, o, state, () => { ob.hidden = false; if (taze) ob.scrollIntoView({ block: "nearest", behavior: "smooth" }); }, !!opts.test);
    }
    else if (dikkat && kalpDuz(o)) {
      const ob = $(".opts", el), pas = $(".pasaj", el), ka = $(".kanit-adim", el), qt = $(".q-text", el), kl0 = kanitli(o);
      const tazeSoru = state.result === undefined && !state.wrong.length && state.kanit === undefined;
      const ac = () => {
        if (kl0 && pas && qt && !$(".kalp-serit", el)) {
          const sr = document.createElement("div"); sr.className = "kalp-serit";
          sr.innerHTML = `<b>Aradığın:</b> ${esc(o.serit || kalpBolge(o).join(" … "))}`;
          qt.after(sr); sr.after(pas); pas.hidden = false; if (ka) { ka.hidden = false; pas.after(ka); }
        }
        if (!kl0) ob.hidden = false;
      };
      if (!tazeSoru || !kalpGerek(o, state)) { if (state.kalp >= 0) kalpCiz($(".q-text > span:last-child", el), o, false); ac(); }
      else {
        ob.hidden = true; if (kl0) { if (pas) pas.hidden = true; if (ka) ka.hidden = true; }
        kalpBul($(".q-text > span:last-child", el), o, state, sonuc => { if (sonuc >= 0 && opts.test && okuPilot()) onAdimKaydet("adim", sonuc === 1); ac(); const h = kl0 ? (ka || pas) : ob; if (h) h.scrollIntoView({ block: "nearest", behavior: "smooth" }); });
      }
    }
    const fb = $(".fb", el), yr = wireYardim(el, o, opts, state);
    // Kanıt adımı: önce kanıt cümlesi, sonra şıklar. state.kanit: 1 ilk denemede, 2 ikinci denemede, 0 gösterildi.
    const kl = kanitli(o) && $(".pasaj.kanitli", el), kb = $(".kanit-adim", el);
    if (kl) {
      const dogruK = o.kanit.map(String);
      state.kanitSecilen = state.kanitSecilen || [];
      const kanitBitti = () => {
        dogruK.forEach(c => { const x = $(`.cumle[data-c="${c}"]`, el); if (x) x.classList.add("kanit-ok"); });
        kl.classList.remove("kanitli"); kl.classList.add("kanit-tamam");
        kb.classList.add("tamam");
        kb.innerHTML = `${ICON.bak}<span><b>${state.kanit === 0 ? "Kanıt cümlesi bu." : state.kanit === 1 ? "Kanıtı buldun!" : "Kanıtı buldun, pes etmedin!"}</b> Şimdi şıkları ele: metinde yazan, metinden çıkarılabilen, metinde olmayan.</span>`;
        $(".opts", el).hidden = false; fb.hidden = true;
      };
      const sec = c => {
        if (state.kanit !== undefined || finished) return;
        const x = $(`.cumle[data-c="${c}"]`, el); if (!x || x.classList.contains("kanit-yanlis")) return;
        if (dogruK.includes(c)) { state.kanit = state.kanitSecilen.length ? 2 : 1; return kanitBitti(); }
        x.classList.add("kanit-yanlis"); state.kanitSecilen.push(c);
        if (state.kanitSecilen.length >= 2) { state.kanit = 0; return kanitBitti(); }
        const y = yr.yanlis();
        fb.hidden = false; fb.className = "fb hint";
        fb.innerHTML = `<div><b>Bu cümle cevabı göstermiyor.</b> ${y === "yeni" ? "İpucuna yeni bir adım ekledim. Ona bak ve tekrar dene." : rx(o.kanitIpucu || "Soru kökündeki anahtar kelimeyi metinde ara. O kelimenin geçtiği cümleyi oku.")}</div>`;
      };
      kl.addEventListener("click", e => { if (e.target.closest("[data-say-en], .listen")) return; const c = e.target.closest(".cumle"); if (c) sec(c.dataset.c); });
      kl.addEventListener("keydown", e => { if (e.key !== "Enter" && e.key !== " ") return; const c = e.target.closest(".cumle"); if (c) { e.preventDefault(); sec(c.dataset.c); } });
      state.kanitSecilen.forEach(c => { const x = $(`.cumle[data-c="${c}"]`, el); if (x) x.classList.add("kanit-yanlis"); });
      if (state.kanit !== undefined) kanitBitti();
    }
    const finish = (result, silent) => {
      if (kl && state.kanit === 0 && result === 1) result = 2;   // kanıt gösterildiyse "ilk denemede" sayılmaz
      finished = true; state.result = result; yr.bitti();
      $$(".opt", el).forEach((b, j) => { b.disabled = true; if (j === o.dogru) b.classList.add("right"); });
      fb.hidden = false;
      if (result === 0) {
        fb.className = "fb show";
        fb.innerHTML = `<div><b>${pick(PRAISE.shown)}</b></div><div>${rx(o.aciklama)}</div>` + (S.data && S.data.dikkat && kalpDuz(o) && !$(".vurgu-alan", el) ? `<div class="kalp-hatir">Sorunun kalbi: <b>“${esc(kalpBolge(o).join(" … "))}”</b></div>` : "");
      } else {
        fb.className = "fb ok";
        fb.innerHTML = `<div><b>${result === 1 ? pick(PRAISE.first) : tries === 0 ? "Doğru! İpucunu iyi kullandın." : pick(PRAISE.second)}</b></div><div>${rx(o.aciklama)}</div>`;
      }
      if (!silent) opts.onDone && opts.onDone(result);
    };
    const answer = j => {
      if (finished) return;
      if (j === o.dogru) return finish(tries === 0 && !yr.used ? 1 : 2);
      tries++; if (!state.wrong.includes(j)) state.wrong.push(j);
      const b = $$(".opt", el)[j]; b.classList.add("wrong"); b.disabled = true;
      if (tries >= 2) return finish(0);
      fb.hidden = false; fb.className = "fb hint";
      const yy = yr.yanlis(), tz = (o.tuzak || []).includes(j), dk = !!(S.data && S.data.dikkat);
      fb.innerHTML = (tz ? `<div><b>Bu bir tuzak şık!</b> İçinde metindeki kelimeler var ama soruya cevap vermiyor. ${o.serit ? "Şerit ne diyordu? " : ""}Tekrar dene.</div>`
        : `<div><b>Henüz değil.</b> ${yanlisMetin(o, yy)}</div>`) + (dk ? kalpHatirlat(el, o) : "") +
        (opts.backToInfo ? `<div><button class="btn ghost" data-back>Bilgi kartına bak</button></div>` : "");
      const bk = $("[data-back]", fb); if (bk) bk.onclick = opts.backToInfo;
    };
    $(".opts", el).addEventListener("click", e => {
      const b = e.target.closest(".opt"); if (!b || b.disabled || finished) return;
      const j = +b.dataset.o;
      if (opts.classMode) {           // sınıf modu: önce seç, sonra "Cevabı göster"
        $$(".opt", el).forEach(x => x.classList.remove("picked")); b.classList.add("picked"); picked = j;
        let rv = $(".reveal", el);
        if (!rv) { rv = document.createElement("div"); rv.className = "row reveal"; rv.innerHTML = `<button class="btn primary">Cevabı göster</button>`; el.appendChild(rv);
          $("button", rv).onclick = () => { rv.remove(); $$(".opt", el).forEach(x => x.classList.remove("picked"));
            if (picked === o.dogru) finish(yr.used ? 2 : 1); else { $$(".opt", el)[picked].classList.add("wrong"); finish(0); } }; }
        return;
      }
      answer(j);
    });
    // önceki denemeleri geri yükle (bilgi kartına dönüp gelince soru sıfırlanmasın)
    if (state.result !== undefined) { state.wrong.forEach(j => $$(".opt", el)[j].classList.add("wrong")); finish(state.result, true); }
    else if (state.wrong.length) { const w = state.wrong.slice(); state.wrong = []; w.forEach(j => answer(j)); }
    return { get finished() { return finished; } };
  }

  // ---------- Öğren (adım adım) ----------
  function buildSteps(d, isinma, eski) {   // eski: sade Öğren öncesi düzen (kayıtlı adımı yeni düzene taşımak için)
    // izle: anlatımlı animasyon giriş adımının yerine gelir; her bölüm ayrı Öğren adımı (pilot: Fen u3k1, u3k2; 2. tur, 3 Aralık 2026)
    const bas = izSayi(d) ? Array.from({ length: izSayi(d) }, (_, b) => ({ t: "izle", b })) : [{ t: "giris" }];
    // Beceri konunun önündeyse Hazır mısın? yok: beceri hazırlıyor (Matematik, 6 Aralık 2026)
    const sade = S.ders.ogrenSade && !eski, beceriOnce = !eski && BCL().some(b => b.once === d.id && !b.hazirlikKalsin);   // u1k1: beceri başka şeyi hazırlıyor, Hazır mısın? kalır
    const steps = !beceriOnce && d.hazirlik && d.hazirlik.maddeler && d.hazirlik.maddeler.length ? [{ t: "hazir" }, ...bas] : bas;
    if (isinma) steps.unshift({ t: "isinma" });
    d.kavramlar.forEach((k, i) => {
      steps.push({ t: "bilgi", k: i });
      if (k.cozum) steps.push({ t: "cozum", k: i, f: "cozum" });
      if (k.sende) steps.push({ t: "cozum", k: i, f: "sende" });
      if (k.soru && !(k.sende && sade)) steps.push({ t: "soru", k: i });   // ogrenSade: "Sıra sende" olan kavramda ayrıca kavram sorusu yok (bilgi kartları aynen kalır)
      if (!d.dikkat && !sade && (i + 1) % 3 === 0 && i < d.kavramlar.length - 1) steps.push({ t: "hatirla", from: i - 2, to: i });
    });
    const n = d.kavramlar.length;
    if (n && !d.dikkat && !sade) { const from = n % 3 === 0 ? n - 3 : n - (n % 3); steps.push({ t: "hatirla", from, to: n - 1 }); }
    steps.push(d.tekrar && d.tekrar.length ? { t: "htekrar" } : { t: "ozet" });   // htekrar: Hatırla ve Tekrarla (bu konu), pilot
    if (isEn()) steps.push({ t: "duvar" });
    if (d.kisaCevap && d.kisaCevap.length) steps.push({ t: "kisa" });   // kisa: Kısa Cevap (Düşün ve Yaz'ın yerine), pilot
    else if (d.dusunVeYaz && d.dusunVeYaz.length) steps.push({ t: "yaz" });
    steps.push({ t: "bitis" });
    return steps;
  }

  // Sade Öğren (ders.json ogrenSade) gelince adım sayısı değişti: eski kayıtlı adım no'su (adim:<konu>) aynı adıma taşınır, bir kez (adim-v:<konu> = 2).
  // Kaldırılan adımda kalındıysa (Isınma, Hazır mısın?, kavram sorusu, Hatırlayalım) sıradaki ilk karşılık gelen adıma gider.
  function ogrenPos(d, id) {
    const pk = key("adim:" + id), vk = key("adim-v:" + id), p = store.get(pk, 0);
    if (!S.ders.ogrenSade || !p || store.get(vk, 0) === 2) return p;
    const isOld = !!store.get(key("isinma-adim:" + id), false), eski = buildSteps(d, isOld, true), yeni = buildSteps(d, false);
    const o = eski[Math.min(p, eski.length - 1)];
    let j = yeni.findIndex(s => s.t === o.t && s.k === o.k && s.f === o.f && s.b === o.b);
    if (j < 0) {
      const hedef = o.t === "hatirla" ? o.to + 1 : o.t === "soru" ? o.k + 1 : o.k;
      j = o.t === "isinma" || o.t === "hazir" ? 0 : hedef !== undefined ? yeni.findIndex(s => s.k !== undefined ? s.k >= hedef : ["ozet", "htekrar", "duvar", "yaz", "kisa", "bitis"].includes(s.t)) : 0;
      if (j < 0) j = 0;
    }
    store.set(pk, j); store.set(vk, 2); return j;
  }

  function renderOgren(root) {
    const d = S.data, posKey = key("adim:" + S.konu), isKey = key("isinma-adim:" + S.konu);
    // Isınma: konuya ilk başlarken (ya da önceki seferde Isınma ile başlandıysa adımlar kaymasın diye) önceki konulardan 2–3 soru
    S.isinma = S.isinma || {};
    if (!S.isinma[S.konu]) S.isinma[S.konu] = TEKRAR.sec(3);
    ogrenPos(d, S.konu);
    const isinmaVar = d.isinma !== false && S.ders.isinma !== false && S.isinma[S.konu].length > 0 && (store.get(posKey, 0) === 0 || store.get(isKey, false));
    if (isinmaVar) store.set(isKey, true);
    const steps = buildSteps(d, isinmaVar);
    let pos = Math.min(store.get(posKey, 0), steps.length - 1);
    const qstate = {}, kartGoruldu = new Set();
    let adimT0 = simdi(), hizliGecis = 0, oto = false;   // oto: adıma dokunuşla gelindi (tarayıcı sesi ancak dokunuştan sonra açar)
    // Adımdan çıkarken süreyi kaydet; bilgi kartı okunacak kadar açık kalmadan geçildiyse "hizli-gecis" bayrağı.
    const adimBirak = yeni => {
      const st = steps[pos], sn = (simdi() - adimT0) / 1000; adimT0 = simdi();
      if (yeni === pos || !st) return;
      const k = st.k !== undefined ? d.kavramlar[st.k] : null, bayrak = [];
      if (st.t === "bilgi" && yeni > pos && sn < Math.max(3, okumaEsik(kelimeSay([k.aciklama, k.ek || "", k.akilda])))) bayrak.push("hizli-gecis");
      KAYIT.olay("adim", { adim: pos + 1, toplam: steps.length, adimTur: st.t, kavram: k ? k.ad : "", sureSn: +sn.toFixed(1), bayrak });
      if (bayrak.length) { if (++hizliGecis >= 2) { hizliGecis = 0; KOC.goster("hizli-gecis", "Kartları çok hızlı geçiyorsun. Her kartta önce açıklamayı oku, sonra “Akılda kalsın” kısmını kendine sesli söyle."); } }
      else if (st.t === "bilgi") hizliGecis = 0;
    };

    root.innerHTML = `<div class="stepper"><div class="progress"><span id="pgTxt"></span><div class="bar"><i id="pgBar"></i></div></div><div id="stage"></div></div>`;
    const go = p => { SES.dur(); p = Math.max(0, Math.min(steps.length - 1, p)); adimBirak(p); pos = p; store.set(posKey, pos); if (S.ders.ogrenSade) store.set(key("adim-v:" + S.konu), 2); oto = true; draw(); $("#stage").scrollIntoView({ block: "nearest", behavior: "smooth" }); };

    function nav(nextLabel, nextEnabled = true, extra = "") {
      return `<div class="stage-nav"><button class="btn ghost" data-prev ${pos === 0 ? "disabled" : ""}>Geri</button>${extra}
        <button class="btn primary" data-next ${nextEnabled ? "" : "disabled"}>${nextLabel}</button></div>`;
    }
    function draw() {
      const st = steps[pos], stage = $("#stage");
      $("#pgTxt").textContent = `Adım ${pos + 1} / ${steps.length}`;
      $("#pgBar").style.width = ((pos + 1) / steps.length * 100) + "%";
      let html = "";
      if (st.t === "isinma") {
        const sec = S.isinma[S.konu], bitti = sec.every((x, j) => qstate["is" + j] && qstate["is" + j].result !== undefined);
        html = `<div class="stage"><div class="kicker">Isınma · önceki konulardan</div><h3>Aklında kalmış mı?</h3>
          ${robotDer(`Yeni konuya geçmeden önce önceki konulardan ${sec.length} kısa soru. Hatırlamazsan sorun değil; ipucu ve açıklama yardım eder.`)}
          ${sec.map((x, j) => `<div class="isinma-q" data-iq="${j}"><div class="isinma-etiket">${konuNoOf(x.konu)}. konu · ${esc((S.cache[x.konu] || {}).baslik || "")}</div>${questionHTML(x.q)}</div>`).join("")}
          ${nav("Konuya geçelim", bitti)}</div>`;
      } else if (st.t === "hazir") {
        html = `<div class="stage hz"><div id="hzBox" class="stage-body"></div>${nav("Konuya başla")}</div>`;
      } else if (st.t === "izle") {
        const n = izSayi(d), son = st.b === n - 1;
        html = `<div class="stage iz-stage"><div class="kicker">İzle · Bölüm ${st.b + 1} / ${n}<span class="iz-bas" id="izBas"></span></div><div id="izBox"></div>${nav(son ? "Kavram kartlarına geç" : "Devam", izBitti(S.konu, st.b))}</div>`;
      } else if (st.t === "cozum") {
        const k = d.kavramlar[st.k], c = k[st.f], sende = st.f === "sende";
        const doldu = qstate[pos] && qstate[pos].bitti;
        html = `<div class="stage"><div class="kicker">${sende ? "Sıra sende" : "Birlikte çözelim"} · ${esc(k.ad)}</div>
          <h3>${rx(c.baslik || (sende ? "Şimdi sen dene" : "Adım adım bakalım"))}</h3>
          ${sende ? `${robotDer(`Boş adımları sen dolduracaksın. Takılırsan bir önceki örneğe bakabilirsin.`, "kucuk")}` : ""}
          <div id="cozBox"></div>${nav("Devam", !!doldu)}</div>`;
      } else if (st.t === "giris") {
        html = `<div class="stage"><div class="kicker">Bu konuda neler var?</div><h3>${esc(d.baslik)}</h3>
          ${robotDer(`${rx(d.giris)}`)}
          <div class="chips">${d.kavramlar.map(k => `<span class="chip"${isEn() ? ` lang="en" role="button" tabindex="0" data-say-en="${esc(k.ad)}"` : ""}>${k.svg}${esc(k.ad)}</span>`).join("")}</div>
          <div class="row">${listenBtn(d.baslik + ". " + d.giris)}</div>
          ${nav("Başlayalım")}</div>`;
      } else if (st.t === "bilgi" && izSayi(d)) {   // İzle'li konu: kart Kuark sesiyle okunur, resim animasyonun işaretli karesi
        const k = d.kavramlar[st.k];
        let i = 0; const cs = s => sesCumleler(s).map(c => `<span data-okc="${++i}">${rx(c)}</span>`).join(" ");
        const ac = cs(k.aciklama), ek = cs(k.ek || "");
        html = `<div class="stage iz-kart"><div class="info-grid"><div class="iz-kare" id="izKare">${k.svg}</div><div class="stage-body">
          <div class="kicker">Kavram ${st.k + 1} / ${d.kavramlar.length}</div>
          <h3 style="color:${esc(k.renk || "inherit")}"><span data-okc="0">${esc(k.ad)}</span></h3>
          <p class="big">${ac}</p>${ek ? `<p class="ek">${ek}</p>` : ""}
          <div class="row"><span class="key"><b>Akılda kalsın</b><span data-okc="${i + 1}">${rx(k.akilda)}</span></span>
          <button type="button" class="listen iz-oku" data-kart-oku aria-pressed="true">${ICON.ses}Ses açık</button></div>
          </div></div>${nav(k.soru ? "Anladım, soru gelsin" : "Devam")}</div>`;
      } else if (st.t === "bilgi") {
        const k = d.kavramlar[st.k], oku = kartOkuVar(d);   // sesli kart (5 Aralık 2026): robot kartı okur, okunan cümle sarı
        let i = 0; const cs = s => oku ? sesCumleler(s).map(c => `<span data-okc="${++i}">${rx(c)}</span>`).join(" ") : rx(s);
        const ac = cs(k.aciklama), ek = k.ek ? cs(k.ek) : "";
        html = `<div class="stage${oku ? " iz-kart" : ""}"><div class="info-grid">${k.svg}<div class="stage-body">
          <div class="kicker">Kavram ${st.k + 1} / ${d.kavramlar.length}</div>
          <h3 style="color:${esc(k.renk || "inherit")}"${isEn() ? ' lang="en"' : ""}>${oku ? `<span data-okc="0">${esc(k.ad)}</span>${isEn() ? enBtns(k.ad, true) + recBtn(k.ad) : ""}` : adHTML(k, true)}</h3>
          <p class="big">${ac}</p>${formulHTML(k.formul)}${ek ? `<p class="ek">${ek}</p>` : ""}${ornekHTML(k)}
          <div class="row"><span class="key"><b>Akılda kalsın</b>${oku ? `<span data-okc="${i + 1}">${rx(k.akilda)}</span>` : rx(k.akilda)}</span>${oku ? `<button type="button" class="listen iz-oku" data-kart-oku aria-pressed="true">${ICON.ses}Ses açık</button>` : listenBtn(kSay(k))}</div>
          </div></div>${k.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(k.sayiDogrusu)}</div>` : ""}${nav(k.cozum ? "Bir örnekle bakalım" : k.soru ? "Anladım, soru gelsin" : "Devam")}</div>`;
      } else if (st.t === "soru") {
        const k = d.kavramlar[st.k];
        html = `<div class="stage"><div class="kicker">Soru · ${esc(k.ad)}</div><div id="qbox">${questionHTML(k.soru)}</div>${nav("Devam", !!(qstate[pos] && qstate[pos].result !== undefined))}</div>`;
      } else if (st.t === "hatirla") {
        const ks = d.kavramlar.slice(st.from, st.to + 1);
        html = `<div class="stage"><div class="kicker">Hatırlayalım</div><h3>Aklında kaldı mı?</h3>
          ${robotDer(`Her karta dokun. Önce kendin hatırlamaya çalış, sonra cevabı gör.`)}
          <div class="recall">${ks.map(k => `<button data-reveal>${k.svg}<span>${esc(k.ad)} → <span class="ans" hidden>${esc(plain(k.akilda))}</span><span class="q-mark">?</span></span></button>`).join("")}</div>
          ${nav("Devam")}</div>`;
      } else if (st.t === "ozet") {
        html = `<div class="stage"><div class="kicker">Özet</div><h3>Akılda Kalsın</h3>
          <ul class="remember">${d.akildaKalsin.map(a => `<li>${rx(a)}</li>`).join("")}</ul>
          <div class="row">${listenBtn(d.akildaKalsin.join(". "))}</div>${nav("Devam")}</div>`;
      } else if (st.t === "htekrar") {
        html = `<div class="stage og-ht"><div id="htBox"></div>${nav("Devam", false)}</div>`;
      } else if (st.t === "kisa") {
        html = `<div class="stage og-kisa"><div id="kisaBox"></div>${nav("Devam", false)}</div>`;
      } else if (st.t === "duvar") {
        html = `<div class="stage"><div class="kicker">Kelime Duvarı</div><h3>Bu konunun kelimeleri</h3>
          ${robotDer(`Her kutuya dokun: kart döner, kelimeyi duyarsın. Biliyorsan ✓, zorlanıyorsan ↻ işaretle. 🎤 ile kendi sesini kaydedip karşılaştırabilirsin.`)}
          <div id="wallBox"></div>${nav("Devam")}</div>`;
      } else if (st.t === "yaz") {
        const y = d.dusunVeYaz[0];
        html = `<div class="stage"><div class="kicker">Düşün ve Yaz · isteğe bağlı</div><h3>${rx(y.soru)}</h3>
          ${robotDer(`Not verilmez. Kendi cümlelerinle yaz, sonra örnek cevapla karşılaştır.`, "kucuk")}
          <textarea id="yazText" placeholder="Cevabını buraya yaz…"></textarea>
          <div class="row"><button class="btn" id="yazCheck">Örnek cevabı göster</button></div>
          <div id="yazOut" hidden></div>${nav("Devam", true)}</div>`;
      } else if (st.t === "bitis") {
        if (!store.get(key("ogren-bitti:" + S.konu), false)) { store.set(key("ogren-bitti:" + S.konu), true); KAYIT.olay("ogren-bitti", { toplam: steps.length }); KOC.ozet(); setTimeout(renderNav, 0); }
        const r = results.all(), vals = d.kavramlar.filter(k => k.soru).map(k => r[k.ad]);
        const c1 = vals.filter(v => v === 1).length, c2 = vals.filter(v => v === 2).length, c0 = vals.filter(v => v === 0).length;
        const msg = c0 === 0 && c2 === 0 ? "Harika bir dikkatle çalıştın!" : c0 === 0 ? "İpuçlarını kullanarak hepsini buldun. Bu, iyi çalışmanın işareti." : `Her yanlış, yeni bir şey öğrenmek demek. ${tekrarVar() ? "Tekrar bölümünde bunlar öne çıkacak." : "Konuya Bak'ta bunlara yeniden bakabilirsin."}`;
        html = `<div class="stage"><div class="kicker">Konu tamam</div><h3>Konuyu bitirdin!</h3>${robotDer(`${msg}`)}
          <div class="done-stats"><div class="stat"><b>${c1}</b><span>ilk denemede doğru</span></div>
          <div class="stat"><b>${c2}</b><span>ipucuyla doğru</span></div><div class="stat"><b>${c0}</b><span>birlikte öğrendik</span></div></div>
          <div class="siradaki"><span>Sıradaki</span><button class="btn primary" data-goto="bak">Konuya Bak →</button></div>
          <div class="row">${tekrarVar() ? `<button class="btn ghost" data-goto="tekrar">Tekrar</button>` : ""}<button class="btn ghost" data-goto="test">Test</button>
          <button class="btn ghost" data-restart>Baştan başla</button></div></div>`;
      }
      stage.innerHTML = html;

      const prev = $("[data-prev]", stage), next = $("[data-next]", stage);
      if (prev) prev.onclick = () => go(pos - 1);
      if (next) next.onclick = () => go(pos + 1);
      // Odaklı mod (kartBekle): bilgi kartı ilk kez açıldığında "Sonraki", kart okunacak kadar (4–15 sn) kapalı kalır. Öğren bir kez bittiyse beklemez.
      if (st.t === "bilgi" && kartOkuVar(d)) kartOkuKur(stage, d, d.kavramlar[st.k], next, () => go(pos + 1), oto);
      if (st.t === "bilgi" && !kartOkuVar(d) && next && ayar().kartBekle && !kartGoruldu.has(pos) && !store.get(key("ogren-bitti:" + S.konu), false) && !document.body.classList.contains("sinif")) {
        const k = d.kavramlar[st.k], ms = Math.round(Math.min(15000, Math.max(4000, okumaEsik(kelimeSay([k.aciklama, k.ek || "", k.akilda])) * 1000)));
        if (!d.dikkat) { next.classList.add("kilitli"); next.setAttribute("aria-disabled", "true"); }   // dikkat: görünür kilit/çubuk yok
        $(".stage-nav", stage).insertAdjacentHTML("beforebegin", d.dikkat ? `<div class="kb-not sessiz" hidden><span>Önce kartı oku. “Akılda kalsın” kısmını kendine söyle, sonra geç.</span></div>` : `<div class="kb-not" style="--kb-sure:${ms}ms"><span>Kartı dikkatle oku. “Akılda kalsın” kısmını kendine söyle; düğme birazdan açılır.</span><i class="kb-cubuk" aria-hidden="true"></i></div>`);
        let acik = false;
        next.onclick = () => {
          if (acik) return go(pos + 1);
          KAYIT.olay("kart-bekle", { kavram: k.ad });
          const n = $(".kb-not", stage); if (n) { n.hidden = false; n.classList.remove("salla"); void n.offsetWidth; n.classList.add("salla"); }
        };
        const p0 = pos;
        setTimeout(() => { kartGoruldu.add(p0); acik = true; if (next.isConnected) { next.classList.remove("kilitli"); next.removeAttribute("aria-disabled"); const n = $(".kb-not", stage); if (n) n.classList.add("bitti"); } }, ms);
      }
      if (st.t === "soru") {
        const k = d.kavramlar[st.k];
        qstate[pos] = qstate[pos] || { wrong: [], result: undefined };
        wireQuestion($("#qbox .q", stage), k.soru, {
          state: qstate[pos], kavram: k, ogren: true,
          onDone: res => { results.set(k.ad, res); $("[data-next]", stage).disabled = false; },
          backToInfo: () => go(pos - 1)
        });
      }
      $$("[data-reveal]", stage).forEach(b => b.onclick = () => { $(".ans", b).hidden = false; $(".q-mark", b).hidden = true; });
      if (st.t === "hazir") renderHazirlik($("#hzBox", stage), d.hazirlik, () => go(pos + 1));
      if (st.t === "izle") izleOynat($("#izBox", stage), S.konu, d, st.b, { oto: oto && !izBitti(S.konu, st.b), basYer: $("#izBas", stage),
        onDone: () => { const n = $("[data-next]", stage); if (n) n.disabled = false; } });
      if (st.t === "isinma") S.isinma[S.konu].forEach((x, j) => {
        const k = "is" + j; qstate[k] = qstate[k] || { wrong: [], result: undefined };
        wireQuestion($(`[data-iq="${j}"] .q`, stage), x.q, { state: qstate[k], kavram: x.kavram, eski: true, onDone: r => {
          TEKRAR.isle(x.konu, x.kavram.ad, r === 1);
          if (S.isinma[S.konu].every((y, i) => qstate["is" + i] && qstate["is" + i].result !== undefined)) $("[data-next]", stage).disabled = false;
        } });
      });
      if (st.t === "cozum") {
        qstate[pos] = qstate[pos] || {};
        runCozum($("#cozBox", stage), d.kavramlar[st.k][st.f], qstate[pos], () => { const n = $("[data-next]", stage); if (n) n.disabled = false; }, d.kavramlar[st.k]);
      }
      if (st.t === "yaz") wireWrite(stage, d.dusunVeYaz[0]);
      const devamAc = () => { const n = $("[data-next]", stage); if (n) n.disabled = false; };
      if (st.t === "htekrar") ogrenHT($("#htBox", stage), d, devamAc, () => !!store.get(key("ht:" + S.konu), null));
      if (st.t === "kisa") {
        if (store.get(key("kisa-ok:" + S.konu), false)) devamAc();
        ogrenKisa($("#kisaBox", stage), d, () => { store.set(key("kisa-ok:" + S.konu), true); devamAc(); });
      }
      if (st.t === "duvar") renderWall($("#wallBox", stage), wordsOf(d), { baslik: `${d.unite} — ${d.baslik}`, kartlar: kartlarOf(S.konu) });
      $$("[data-goto]", stage).forEach(b => b.onclick = () => gitSekme(b.dataset.goto));
      const rs = $("[data-restart]", stage); if (rs) rs.onclick = () => { for (const k in qstate) delete qstate[k]; go(0); };
    }
    oto = false; draw();
  }

  // ---------- İzle: anlatımlı animasyon (pilot: Fen u3k1, u3k2; Kemal, 3 Aralık 2026; 2. tur aynı gün) ----------
  // Konu dosyasında `izle: <bölüm sayısı>` varsa Öğren'in giriş adımının yerine her bölüm ayrı bir Öğren adımı olur; veri `izle/<konu>.json`
  // (üretici araclar/izle/uret.py, rehber docs/izle.md). Biçim: {baslik, bolumler:[{baslik, sahne: svg, bas?, adimlar:[{s, ac, kapa, vurgu,
  //   sinif, yol, isaret?, sure?}], sor}], kartlar:{kavram adı: {bolum, kadar, vurgu, klip:[ilk, son]}}}
  // Kuark her adımı sesli anlatır (SES: önceden üretilmiş robot sesi → tarayıcı sesi → alt yazı) ve anlattığı yeri işaret eder
  // (ayar kuarkIsaret). Bölüm sonunda tek soru; ilk izleyişte Öğren'in Devam'ı soru cevaplanınca açılır (store izle:<konu>).
  const izSayi = d => typeof d.izle === "number" ? d.izle : d.izle ? 1 : 0;
  // Sesli kart (5 Aralık 2026, Kemal'in onayı): bütün derslerde kavram kartını ders robotu okur (İzle'li konuda her zaman; ötekilerde ayar kartOku, varsayılan açık).
  const kartOkuVar = d => !!izSayi(d) || ayar().kartOku !== false;
  const botAd = () => ((S.ders || {}).bot || {}).ad || "Robot";
  const izBitti = (konu, b) => { const v = store.get(key("izle:" + konu), 0); return v === -1 || b < v; };
  async function izVeri(konu) {
    S.izleVeri = S.izleVeri || {};
    if (S.izleVeri[konu] === undefined) {
      try { const r = await fetch("izle/" + konu + ".json", { cache: "no-cache" }); S.izleVeri[konu] = r.ok ? await r.json() : null; } catch (e) { S.izleVeri[konu] = null; }
    }
    return S.izleVeri[konu];
  }
  const IZ_ALT = "ela7:izle-altyazi";   // alt yazı tercihi (cihazda; varsayılan kapalı)
  const izYazi = e => e.tagName === "text" || (e.querySelector("text") && !e.querySelector("path, circle, rect, ellipse, polygon"));
  // Sahneye eylemlerin anında etkisi (kare çizimi, duraklat/baştan): aç/kapa, sınıf, nesneyi yolun sonuna koy.
  function izAnlik(sv, ad) {
    const el = id => sv.querySelector("#" + CSS.escape(id));
    (ad.kapa || []).forEach(id => { const e = el(id); if (e) { e.classList.remove("iz-acik"); e.classList.add("iz-kapali"); } });
    (ad.ac || []).forEach(id => { const e = el(id); if (e) { e.classList.remove("iz-kapali"); e.classList.add("iz-acik"); } });
    Object.entries(ad.sinif || {}).forEach(([id, s]) => { const e = el(id); if (e) s.split(/\s+/).forEach(c => c && e.classList[c[0] === "-" ? "remove" : "add"](c.slice(1))); });
    if (ad.yol) {
      const son = [...(ad.yol.p || [])].reverse().map(s => typeof s === "string" ? { p: s, a: 0, b: 1 } : { a: 0, b: 1, ...s }).find(s => el(s.p));
      const n = el(ad.yol.n);
      if (son && n) { const p = el(son.p), pt = p.getPointAtLength(p.getTotalLength() * son.b); n.setAttribute("transform", `translate(${pt.x.toFixed(1)} ${pt.y.toFixed(1)})`); }
    }
  }
  // Kuark'ı hedefin yanına götürür (ok hedefe bakar): sağ/sol (yakın kenar önce), sığmazsa alt, üst; hiçbiri sığmazsa en yakın yer.
  // Hedef yoksa köşesine döner (soru gelince: cevabı göstermesin).
  function izIsaret(sahne, hedef) {
    const r = $(".iz-robot", sahne); if (!r) return;
    const R = sahne.getBoundingClientRect(), w = r.offsetWidth || 40, H = R.height || 1, W = R.width || 1;
    const koy = (x, y, ok) => { r.style.left = (x / W * 100).toFixed(2) + "%"; r.style.top = (y / H * 100).toFixed(2) + "%";
      r.classList.remove("isaret", "ok-sol", "ok-sag", "ok-ust", "ok-alt"); if (ok) r.classList.add("isaret", "ok-" + ok); };
    const t = hedef && ayar().kuarkIsaret !== false ? hedef.getBoundingClientRect() : null;
    if (!t || !(t.width || t.height)) return koy(W - w - 8, H - w - 6, null);
    const L = t.left - R.left, Rt = t.right - R.left, T = t.top - R.top, B = t.bottom - R.top, cx = (L + Rt) / 2, cy = (T + B) / 2, g = 8;
    const sag = { x: Rt + g, y: cy - w / 2, ok: "sol" }, sol = { x: L - w - g, y: cy - w / 2, ok: "sag" };
    const alt = { x: cx - w / 2, y: B + g, ok: "ust" }, ust = { x: cx - w / 2, y: T - w - g, ok: "alt" };
    const aday = cx < W / 2 ? [sag, sol, alt, ust] : [sol, sag, alt, ust];
    const c = aday.find(c => c.x >= 4 && c.x <= W - w - 4 && c.y >= 4 && c.y <= H - w - 4) || aday[0];
    koy(Math.max(4, Math.min(W - w - 4, c.x)), Math.max(4, Math.min(H - w - 4, c.y)), c.ok);
  }
  function izHedef(sv, ad) {
    const el = id => id && sv.querySelector("#" + CSS.escape(id));
    if ("isaret" in ad) return el(ad.isaret) || null;
    const v = (ad.vurgu || []).map(el).filter(Boolean);
    return v.find(e => !izYazi(e)) || v[0] || (ad.yol && el(ad.yol.n)) || undefined;   // undefined: yerinde kal
  }

  // Bir bölümü oynatır. o.oto: hemen başla (dokunuşla gelindi); o.klip [ilk, son]: kartta kısa parça (soru yok); o.onDone: soru bitti.
  // Ara Durak tekrarı (Hatırla ve İzle): o.hizKat ses + animasyon hız çarpanı; o.sira klipte yalnız oynanacak adımlar (ötekiler anında uygulanır);
  // o.soruOnce: animasyon oynamadan başlangıç sahnesinde soru sorulur, ilerleme yazılmaz, cevap o.onCevap(1/2/0)'a gider (4 Aralık 2026'dan beri kullanılmıyor).
  // o.sira + o.tekrar: Ara Durak özeti (yalnız seçili adımlar oynar, sonda soru).
  // o.tekrar (konudaki Hızlı Tekrar): bölüm oynar, sonra soru; ilerleme yazılmaz, cevap o.onCevap'a gider.
  async function izleOynat(box, konu, d, b, o = {}) {
    if (!box.isConnected) return;
    box.innerHTML = `<p class="ek">Yükleniyor…</p>`;
    const V = await izVeri(konu);
    if (!box.isConnected) return;
    if (!V || !V.bolumler[b]) { box.innerHTML = robotDer(rx(d.giris)); if (o.onDone) o.onDone(); return; }   // veri gelmezse eski giriş metni
    const bol = V.bolumler[b], bot = (S.ders && S.ders.bot) || {}, iKey = key("izle:" + konu), klip = o.klip;
    const ilk = klip ? klip[0] : 0, sonA = klip ? klip[1] : bol.adimlar.length, hk = o.hizKat || 1, sira = o.sira || null;
    if (o.basYer) o.basYer.textContent = " · " + bol.baslik;
    let alt = store.get(IZ_ALT, false), a = ilk, durum = "bekle", calisan = 0, t0 = 0, rafId = 0, zaman = [], sesli = false;
    const temizle = () => { calisan++; zaman.forEach(clearTimeout); zaman = []; cancelAnimationFrame(rafId); SES.dur(); };
    const sonra = (fn, ms) => { const c = calisan; zaman.push(setTimeout(() => { if (c === calisan && box.isConnected) fn(); }, ms)); };
    const bitti = () => izBitti(konu, b);
    box.innerHTML = `<div class="iz${klip ? " iz-klip" : ""}">
      <div class="iz-sahne">${bol.sahne}<div class="iz-robot" aria-hidden="true">${bot.svg || ""}</div>
        ${o.oto ? "" : `<button type="button" class="iz-baslat" data-iz="baslat">▶<span>${klip ? "Animasyonda izle" : bitti() ? "Bölümü tekrar izle" : b === 0 ? "İzlemeye başla" : "Bölümü başlat"}</span></button>`}</div>
      <div class="iz-altyazi" hidden></div>
      <div class="iz-kontrol"><button type="button" class="btn ghost" data-iz="dur" disabled>⏸ Duraklat</button>
        <button type="button" class="btn ghost" data-iz="bastan" disabled>↺ ${klip ? "Tekrar izle" : "Bölümü baştan"}</button>
        <button type="button" class="btn ghost iz-alt-b" data-iz="alt" aria-pressed="${alt}">💬 Alt yazı: ${alt ? "açık" : "kapalı"}</button></div>
      ${klip ? "" : `<div class="iz-soru" hidden></div>`}</div>`;
    const sahne = $(".iz-sahne", box), altK = $(".iz-altyazi", box), robot = $(".iz-robot", sahne);
    const sv = () => $(".iz-sahne svg", box);
    const el = id => sv().querySelector("#" + CSS.escape(id));
    const isaret = h => { if (h !== undefined) { izIsaret(sahne, h); sonra(() => izIsaret(sahne, h), 1300); } };   // kamera/geçiş bitince yeniden ölç
    const bas = $("[data-iz=baslat]", box);
    if (bas) bas.onclick = () => { bas.remove(); oynat(ilk); };
    $("[data-iz=dur]", box).onclick = () => durum === "oynuyor" ? durdur() : oynat(a);
    $("[data-iz=bastan]", box).onclick = () => { const q = $(".iz-soru", box); if (q) q.hidden = true; oynat(ilk); };
    $("[data-iz=alt]", box).onclick = e => { alt = !alt; store.set(IZ_ALT, alt); e.currentTarget.setAttribute("aria-pressed", alt); e.currentTarget.textContent = `💬 Alt yazı: ${alt ? "açık" : "kapalı"}`; altK.hidden = !alt || !altK.textContent; };
    function uygula(ad, sure) {   // hareketli uygulama (oynarken)
      $$(".iz-vurgu, .iz-vurgu-yazi", sahne).forEach(e => e.classList.remove("iz-vurgu", "iz-vurgu-yazi"));
      const { yol, ...anlik } = ad; izAnlik(sv(), anlik);
      (ad.vurgu || []).forEach(id => { const e = el(id); if (e) e.classList.add(izYazi(e) ? "iz-vurgu-yazi" : "iz-vurgu"); });
      isaret(izHedef(sv(), ad));
      if (!yol) return;
      const ss = (yol.p || []).map(s => typeof s === "string" ? { p: s, a: 0, b: 1 } : { a: 0, b: 1, ...s }).filter(s => el(s.p));
      if (!ss.length || !el(yol.n)) return;
      const uz = ss.map(s => el(s.p).getTotalLength() * Math.abs(s.b - s.a)), top = uz.reduce((x, y) => x + y, 0) || 1;
      const nk = (s, f) => { const p = el(s.p); return p.getPointAtLength(p.getTotalLength() * (s.a + (s.b - s.a) * f)); };
      const t1 = performance.now(), c = calisan;
      const adim = now => {
        if (c !== calisan || !box.isConnected) return;
        let f = Math.min(1, (now - t1) / sure), m = f * top, i = 0;
        while (i < uz.length - 1 && m > uz[i]) { m -= uz[i]; i++; }
        const pt = nk(ss[i], uz[i] ? Math.min(1, m / uz[i]) : 1);
        el(yol.n).setAttribute("transform", `translate(${pt.x.toFixed(1)} ${pt.y.toFixed(1)})`);
        if (f < 1) rafId = requestAnimationFrame(adim);
      };
      rafId = requestAnimationFrame(adim);
    }
    function sahneKur(kadar) {   // sahneyi baştan çizip `kadar` adımın etkisini anında uygular
      const yeni = document.createElement("div"); yeni.innerHTML = bol.sahne; sv().replaceWith(yeni.firstElementChild);
      if (bol.bas) izAnlik(sv(), bol.bas);
      for (let i = 0; i < kadar; i++) izAnlik(sv(), bol.adimlar[i]);
    }
    const sureTahmin = s => Math.max(1800, kelimeSay(s) * 430 + 300);
    function oynat(x) {
      temizle(); durum = "oynuyor"; a = x; if (x === ilk) t0 = simdi();
      sahneKur(x);
      const dur = $("[data-iz=dur]", box); dur.disabled = false; dur.textContent = "⏸ Duraklat"; $("[data-iz=bastan]", box).disabled = false;
      adimOyna();
    }
    function durdur() { temizle(); durum = "durdu"; robot.classList.remove("konusuyor"); $("[data-iz=dur]", box).textContent = "▶ Devam et"; }
    function adimOyna() {
      while (sira && a < sonA && !sira.includes(a)) { izAnlik(sv(), bol.adimlar[a]); a++; }   // özette oynanmayan adım: sahneye anında
      const ad = a < sonA ? bol.adimlar[a] : null;
      if (!ad) return klip ? klipBitti() : soruGoster();
      const sure = (ad.sure || sureTahmin(ad.s)) / hk;
      uygula(ad, sure);
      robot.classList.add("konusuyor");
      altK.textContent = plain(ad.s); altK.hidden = !alt;
      let ses = false, anim = !ad.yol;
      const ileri = () => { if (ses && anim) { a++; sonra(adimOyna, 300 / hk); } };   // 250 ms baş sessizliği dosyada (uret.py)
      if (ad.yol) sonra(() => { anim = true; ileri(); }, sure);
      const c = calisan;
      SES.konus(ad.s, { hizKat: hk, sessiz: () => { if (c === calisan) altK.hidden = false; },   // ses yoksa alt yazı kendiliğinden açılır
        bitti: s => { if (c !== calisan) return; if (s) sesli = true; ses = true; ileri(); } });
    }
    function klipBitti() {
      durum = "bitti"; robot.classList.remove("konusuyor"); $("[data-iz=dur]", box).disabled = true; altK.hidden = true;
      if (o.onDone) o.onDone();
    }
    function soruGoster() {
      durum = "soru"; temizle();
      $$(".iz-vurgu, .iz-vurgu-yazi", sahne).forEach(e => e.classList.remove("iz-vurgu", "iz-vurgu-yazi"));   // parıltı cevabı ele vermesin
      robot.classList.remove("konusuyor"); izIsaret(sahne, null);   // Kuark köşesine döner: cevabı göstermesin
      $("[data-iz=dur]", box).disabled = true; altK.hidden = true;
      const q = bol.sor, kutu = $(".iz-soru", box);
      let yanlis = 0, tamam = false;
      kutu.hidden = false;
      kutu.innerHTML = `${robotDer(`<b>Soru:</b> ${rx(q.soru)}${q.hedef ? " <small>(Resimde dokun.)</small>" : ""}`, "kucuk")}
        ${q.secenekler ? `<div class="iz-sec">${q.secenekler.map((s, i) => `<button type="button" class="btn iz-sec-b" data-izs="${i}">${rx(s)}</button>`).join("")}</div>` : ""}
        <div class="iz-geri" aria-live="polite"></div><div class="iz-son"></div>`;
      SES.konus(q.soru, { hizKat: hk });
      const svg = sv();
      if (q.hedef) { svg.classList.add("iz-dokun"); $$("[id^='e-'], [id^='l-']", svg).forEach(e => e.classList.add("iz-kapali")); }   // organ adları cevabı ele vermesin
      const sonuc = (dogru, hedefEl) => {
        if (tamam) return;
        if (dogru) {
          tamam = true;
          const g = izGeri(q, yanlis === 0 ? "dogru" : "dogru-ipucu");
          $(".iz-geri", kutu).innerHTML = `<p class="iz-ok">✓ ${rx(g)}</p>`; SES.konus(g, { hizKat: hk });
          kapan(yanlis === 0 ? 1 : 2);
        } else if (++yanlis === 1) {
          const g = izGeri(q, "yanlis");
          $(".iz-geri", kutu).innerHTML = `<p class="iz-no">${rx(g)}</p>`; SES.konus(g, { hizKat: hk });
          if (hedefEl) { hedefEl.classList.add("iz-yanlis"); setTimeout(() => hedefEl.classList.remove("iz-yanlis"), 900); }
        } else {
          tamam = true;
          const g = izGeri(q, "dogrusu");
          $(".iz-geri", kutu).innerHTML = `<p class="iz-no">${rx(g)} Birlikte öğrendik.</p>`; SES.konus(g, { hizKat: hk });
          if (q.hedef) { const h = el(q.hedef); if (h) h.classList.add("iz-vurgu"); }
          else { const x = $(`[data-izs="${q.dogru}"]`, kutu); if (x) x.classList.add("dogru"); }
          kapan(0);
        }
      };
      function kapan(r) {
        svg.classList.remove("iz-dokun");
        $$("[data-izs]", kutu).forEach(x => x.disabled = true);
        if (o.soruOnce || o.tekrar) { if (o.onCevap) o.onCevap(r); return; }   // Ara Durak tekrarı ve Hızlı Tekrar: ilerleme yazılmaz, kaydı çağıran tutar
        const son = b === V.bolumler.length - 1, once = bitti();
        KAYIT.olay("izle", { izBolum: b + 1, toplam: V.bolumler.length, sonuc: r, sureSn: Math.round((simdi() - t0) / 1000), sesli, altyazi: alt, tekrar: once });
        if (!once) store.set(iKey, son ? -1 : Math.max(store.get(iKey, 0), b + 1));
        if (son && !store.get(key("izle-bitti:" + konu), false)) { store.set(key("izle-bitti:" + konu), true); KAYIT.olay("izle-bitti", { toplam: V.bolumler.length }); }
        $(".iz-son", kutu).innerHTML = robotDer(son ? `Animasyon bitti. Şimdi aynı bilgileri kartlarda göreceksin; kartları da ben okuyacağım.` : `Aşağıdaki <b>Devam</b> düğmesine dokun; sıradaki bölüm başlasın.`, "kucuk");
        if (o.onDone) o.onDone();
      }
      $$("[data-izs]", kutu).forEach(x => x.onclick = () => sonuc(+x.dataset.izs === q.dogru, null));
      if (q.hedef) $$("[data-tik]", svg).forEach(x => x.onclick = () => sonuc(x.id === q.hedef, x));
    }
    if (bol.bas) izAnlik(sv(), bol.bas);
    if (klip) for (let i = 0; i < ilk; i++) izAnlik(sv(), bol.adimlar[i]);
    requestAnimationFrame(() => izIsaret(sahne, null));
    if (o.soruOnce) { $(".iz-kontrol", box).hidden = true; sahneKur(0);
      const ts = V.bolumler[bol.tekrarSahne];   // bölümün kendi sahnesi cevabı ele veriyorsa (ör. ayrıntılı çizilmiş mide) başka bölümün sahnesi
      if (ts && bol.tekrarSahne !== b) { const y = document.createElement("div"); y.innerHTML = ts.sahne; sv().replaceWith(y.firstElementChild); if (ts.bas) izAnlik(sv(), ts.bas); }
      t0 = simdi(); soruGoster(); return; }   // başlangıç sahnesi: bölüm sonundaki yazılar cevabı ele vermesin
    if (o.oto) oynat(ilk);
  }

  // Kavram kartının resmi: animasyonun ilgili karesi (organ işaretli) + "Animasyonda izle" (o kavramın kısa parçası).
  async function izKare(box, konu, d, k) {
    const V = await izVeri(konu), kk = V && V.kartlar && V.kartlar[k.ad];
    if (!kk || !box.isConnected) return;
    const bol = V.bolumler[kk.bolum], bot = (S.ders && S.ders.bot) || {};
    const ciz = () => {
      box.innerHTML = `<div class="iz-sahne iz-mini">${bol.sahne}<div class="iz-robot" aria-hidden="true">${bot.svg || ""}</div></div>
        ${kk.klip ? `<button type="button" class="btn ghost iz-klip-b" data-iz-klip>▶ Animasyonda izle</button>` : ""}`;
      const sahne = $(".iz-sahne", box), sv = $("svg", sahne);
      if (bol.bas) izAnlik(sv, bol.bas);
      for (let i = 0; i < kk.kadar; i++) izAnlik(sv, bol.adimlar[i]);
      $$(".iz-calkala, .iz-dondur, .iz-kipir", sv).forEach(e => e.classList.remove("iz-calkala", "iz-dondur", "iz-kipir"));   // durağan kare kıpırdamasın
      const vs = (kk.vurgu || []).map(id => sv.querySelector("#" + CSS.escape(id))).filter(Boolean);
      vs.forEach(e => e.classList.add(izYazi(e) ? "iz-vurgu-yazi" : "iz-vurgu"));
      requestAnimationFrame(() => izIsaret(sahne, vs.find(e => !izYazi(e)) || vs[0] || null));
      const kb = $("[data-iz-klip]", box);
      if (kb) kb.onclick = () => {
        KAYIT.olay("izle-klip", { kavram: k.ad, izBolum: kk.bolum + 1 });
        const ob = document.querySelector("[data-kart-oku]"); if (ob) ob.classList.remove("okuyor");
        box.innerHTML = `<div class="iz-klip-kutu"></div><button type="button" class="btn ghost iz-klip-b" data-iz-kare>⬚ Kareye dön</button>`;
        $("[data-iz-kare]", box).onclick = () => { SES.dur(); ciz(); };
        izleOynat($(".iz-klip-kutu", box), konu, d, kk.bolum, { klip: kk.klip, oto: true });
      };
    };
    ciz();
  }

  // İzle'li konuda bilgi kartı: Kuark kartı cümle cümle okur, okunan cümle sarı. İlk okumada Devam okuma bitince açılır
  // (bekleme çubuğunun yerine; Öğren bir kez bittiyse beklemez). Dokunuşla gelinmediyse (sayfa yenilendi) ses düğmesine ("Dinlemek için dokun") dokunulur.
  function kartOkuKur(stage, d, k, next, ileri, oto) {
    const okKey = key("kart-okundu:" + S.konu), okundu = store.get(okKey, {}), kilit = !okundu[k.ad] && !store.get(key("ogren-bitti:" + S.konu), false) && !document.body.classList.contains("sinif");
    if (izSayi(d)) izKare($("#izKare", stage), S.konu, d, k);
    const L = kartCumleler(k), btn = $("[data-kart-oku]", stage);
    let acik = !kilit;
    if (kilit && next) {
      next.classList.add("kilitli"); next.setAttribute("aria-disabled", "true");
      $(".stage-nav", stage).insertAdjacentHTML("beforebegin", `<div class="kb-not sessiz iz-kart-not" hidden><span>${esc(botAd())} kartı okuyor. Sen de yazıyı takip et; okuma bitince devam edebilirsin.</span></div>`);
      next.onclick = () => {
        if (acik) return ileri();
        KAYIT.olay("kart-bekle", { kavram: k.ad, izle: true });
        const n = $(".iz-kart-not", stage); if (n) { n.hidden = false; n.classList.remove("salla"); void n.offsetWidth; n.classList.add("salla"); }
        if (btn && !btn.classList.contains("okuyor")) btn.classList.add("dikkat");
      };
    }
    const isle = i => $$("[data-okc]", stage).forEach(e => e.classList.toggle("okunuyor", +e.dataset.okc === i));
    // Ses açık / kapalı (5 Aralık 2026, Kemal: "… okusun" düğmesi anlamsızdı; dokununca baştan okuyordu). Seçim cihazda (ela7:kartSes).
    // Kapalıyken ilk okumada Devam, kart okunacak kadar (4–15 sn) bekler; açılınca kart baştan okunur.
    const t0 = simdi(), acKilit = () => { if (acik) return; acik = true; okundu[k.ad] = 1; store.set(okKey, okundu);
      if (next && next.isConnected) { next.classList.remove("kilitli"); next.removeAttribute("aria-disabled"); } const n = $(".iz-kart-not", stage); if (n) n.hidden = true; };
    let calisma = 0, zaman = 0;
    const sesAcik = () => store.get("ela7:kartSes", true) !== false;
    const etiket = (ac, bekle) => { btn.innerHTML = `${ac ? ICON.ses : "🔇 "}${bekle ? "Dinlemek için dokun" : ac ? "Ses açık" : "Ses kapalı"}`;
      btn.setAttribute("aria-pressed", ac ? "true" : "false"); btn.title = ac ? `${botAd()} kartı okuyor. Kapatmak için dokun.` : `Sesi açınca ${botAd()} kartı okur.`;
      btn.classList.toggle("sessiz", !ac); };
    const sureliAc = () => { clearTimeout(zaman); if (acik) return;   // ses kapalı: okuma süresi kadar sonra Devam açılır
      const ms = Math.min(15000, Math.max(4000, okumaEsik(kelimeSay(L.join(" "))) * 1000)) - (simdi() - t0);
      zaman = setTimeout(() => { if (stage.isConnected) acKilit(); }, Math.max(0, ms));
      const n = $(".iz-kart-not span", stage); if (n) n.textContent = "Kartı kendin oku. “Akılda kalsın” kısmını kendine söyle; düğme birazdan açılır."; };
    const dur = () => { calisma++; SES.dur(); isle(-1); btn.classList.remove("okuyor"); };
    const oku = () => {
      const c = ++calisma; let i = 0; clearTimeout(zaman); btn.classList.add("okuyor"); btn.classList.remove("dikkat"); etiket(true);
      const n = $(".iz-kart-not span", stage); if (n) n.textContent = `${botAd()} kartı okuyor. Sen de yazıyı takip et; okuma bitince devam edebilirsin.`;
      const tek = () => {
        if (!stage.isConnected || c !== calisma) return;
        isle(i);
        if (i >= L.length) { btn.classList.remove("okuyor"); acKilit(); return; }
        SES.konus(L[i], { bitti: () => { i++; tek(); } });
      };
      tek();
    };
    btn.onclick = () => {
      if (btn.classList.contains("okuyor")) { store.set("ela7:kartSes", false); dur(); etiket(false); KAYIT.olay("kart-ses", { durum: "kapali", kavram: k.ad }); sureliAc(); return; }
      if (!sesAcik()) { store.set("ela7:kartSes", true); KAYIT.olay("kart-ses", { durum: "acik", kavram: k.ad }); }
      SES.dur(); oku();
    };
    if (!sesAcik()) { etiket(false); sureliAc(); }
    else if (oto) oku();
    else { etiket(true, true); if (kilit) btn.classList.add("dikkat"); }   // dokunuşla gelinmedi (sayfa yenilendi): tarayıcı sesi için bir dokunuş gerekir
  }

  function wireWrite(scope, y) {
    $("#yazCheck", scope).onclick = () => {
      const txt = lower($("#yazText", scope).value);
      const out = $("#yazOut", scope); out.hidden = false;
      out.innerHTML = `<div class="model"><b>Örnek cevap:</b> ${rx(y.ornekCevap)}</div>
        <p class="ek" style="margin:8px 0 6px">Bu anahtar kelimeleri kullandın mı? Yeşil olanları yazmışsın.</p>
        <div class="kw">${y.anahtarlar.map(a => `<span class="${txt.includes(lower(a)) ? "hit" : ""}">${esc(a)}</span>`).join("")}</div>`;
    };
  }

  // ---------- Hatırla ve Tekrarla (bu konu) · Kısa Cevap · Çalışma kâğıdı (pilot: Fen u1k1, u1k2; Kemal, 5 Kasım 2026) ----------
  // Konu dosyasında `tekrar` [{c, s}] varsa Öğren'in "Özet" adımı yerine Hatırla ve Tekrarla (o konunun kendi bilgisi: önce kart, sonra
  // boşluklu cümleler); `kisaCevap` varsa "Düşün ve Yaz" yerine Kısa Cevap adımı gelir. `dikkat: true` konularda ayrıca soru kelimesine
  // dokunma (wireQuestion) ve hızlı tık koruması çalışır. Veri biçimi için bkz. docs/motor-notlari.md "Pilot: Hatırla ve Tekrarla".
  // Sadeleştirme: Türkçe harfler ve noktalama atılır, "dünya'dan" ile "dunyadan" aynı sayılır.
  const ogNorm = s => lower(plain(String(s ?? ""))).replace(/ı/g, "i").replace(/ş/g, "s").replace(/ğ/g, "g").replace(/ü/g, "u").replace(/ö/g, "o").replace(/ç/g, "c").replace(/[’'`´.,;:!?()[\]"“”]/g, "").replace(/\s+/g, " ").trim();
  const ogParca = c => c.split(/(\{[^{}]+\})/).map(p => /^\{.*\}$/.test(p) ? { o: p.slice(1, -1).split("|").map(x => x.trim()) } : p);
  const ogDuz = c => c.replace(/\{([^{}|]+)[^{}]*\}/g, "$1");   // boşlukları doğru kelimeyle doldurulmuş düz cümle (okuma süresi ve anahtar için)
  const ogSalla = el => { if (!el) return; el.classList.remove("salla"); void el.offsetWidth; el.classList.add("salla"); };

  function ogrenHT(box, d, onDone, onceTamam) {
    const tum = d.tekrar.map(t => ({ p: ogParca(t.c), s: t.s, duz: ogDuz(t.c) }));
    let tur = 1, sira = tum.map((_, i) => i), st = null, hizliSay = 0;
    const yeni = () => {
      st = { c: 0, b: {}, ilk: 0, top: 0, kacir: new Set(), t0: simdi(), yanlisSonra: false };
      sira.forEach(ci => tum[ci].p.forEach((p, pi) => { if (typeof p !== "string") { st.top++; st.b[`${ci}-${pi}`] = { kalan: shuffle(p.o), hata: 0, son: null }; } }));
    };
    const ck = () => { const b = $("[data-ck]", box); if (b) b.onclick = () => konuKagitSec(); };
    const kart = () => {
      const ms = Math.round(Math.min(15000, Math.max(4000, okumaEsik(kelimeSay(d.akildaKalsin.join(" "))) * 1000))), bekle = false;   // kart kilidi kaldırıldı (5 Kasım 2026): boşluk doldurma okuyup okumadığını zaten gösteriyor
      box.innerHTML = `<div class="kicker">Hatırla ve Tekrarla</div><h3>${esc(d.baslik)}</h3>
        ${robotDer(`Bu konunun en önemli noktaları burada. Önce oku, sonra cümlelerdeki boşlukları sen dolduracaksın.`)}
        <ul class="remember">${d.akildaKalsin.map(a => `<li>${rx(a)}</li>`).join("")}</ul>
        ${bekle ? `<div class="kb-not" style="--kb-sure:${ms}ms"><span>Maddeleri dikkatle oku; düğme birazdan açılır.</span><i class="kb-cubuk" aria-hidden="true"></i></div>` : ""}
        <div class="row">${listenBtn(d.akildaKalsin.join(". "))}<button class="btn ghost" type="button" data-ck>${ICON.yazdir}Çalışma kâğıdı</button><button class="btn primary${bekle ? " kilitli" : ""}" type="button" data-basla${bekle ? ' aria-disabled="true"' : ""}>Okudum, şimdi tekrarla →</button></div>`;
      ck();
      const bt = $("[data-basla]", box); let acik = !bekle;
      bt.onclick = () => { if (!acik) { ogSalla($(".kb-not", box)); KAYIT.olay("kart-bekle", { kavram: "Hatırla ve Tekrarla" }); return; } yeni(); ciz(); };
      if (bekle) setTimeout(() => { acik = true; if (bt.isConnected) { bt.classList.remove("kilitli"); bt.removeAttribute("aria-disabled"); const n = $(".kb-not", box); if (n) n.classList.add("bitti"); } }, ms);
      if (onceTamam()) onDone();   // daha önce bitirildiyse "Devam" açık gelir
    };
    const ciz = () => {
      const bitti = ci => tum[ci].p.every((p, pi) => typeof p === "string" || st.b[`${ci}-${pi}`].son);
      const cumle = ci => tum[ci].p.map((p, pi) => { if (typeof p === "string") return esc(p); const b = st.b[`${ci}-${pi}`];
        if (b.son) return `<b class="yz-ht-${b.son}">${esc(p.o[0])}</b>`;
        return `<select class="yz-ht-sec${b.hata ? " hata" : ""}" data-b="${ci}-${pi}" aria-label="Boşluk"><option value="">— seç —</option>${b.kalan.map(o => `<option>${esc(o)}</option>`).join("")}</select>`; }).join("");
      const son = st.c >= sira.length, oran = st.top ? st.ilk / st.top : 1, tamam = son && (oran >= 0.7 || tur >= 2);
      box.innerHTML = `<div class="kicker">Hatırla ve Tekrarla · ${tur}. tur</div><h3>${esc(d.baslik)}</h3>
        <div class="progress"><span>Cümle ${Math.min(st.c + 1, sira.length)} / ${sira.length}</span><div class="bar"><i style="width:${Math.min(st.c + 1, sira.length) / sira.length * 100}%"></i></div></div>
        <ol class="yz-ht-l">${sira.slice(0, st.c + 1).map(ci => `<li class="${bitti(ci) ? "tamam" : "simdi"}"><span>${cumle(ci)}</span>${bitti(ci) ? ` <small class="yz-ht-s">(${esc(tum[ci].s)})</small>` : ""}</li>`).join("")}</ol>
        <p class="og-ht-not" role="status" hidden></p>
        ${son ? (tamam
          ? robotDer(`${st.ilk} / ${st.top} kelimeyi ilk denemede buldun. ${st.ilk === st.top ? "Bu konunun önemli noktaları aklında!" : "Turuncu kelimeler bir dahaki sefere ilk denemede gelsin."}`) + `<div class="row"><button class="btn ghost" type="button" data-yeniden>Bu konuyu yeniden tekrarla</button><button class="btn ghost" type="button" data-kart>Hatırla kartına bak</button><button class="btn ghost" type="button" data-ck>${ICON.yazdir}Çalışma kâğıdı</button></div>`
          : robotDer(`${st.ilk} / ${st.top} kelimeyi ilk denemede buldun. Olsun! Birlikte bir tur daha yapalım; bu kez yalnız takıldığın cümleler gelecek.`) + `<div class="row"><button class="btn ghost" type="button" data-kart>Hatırla kartına bak</button><button class="btn primary" type="button" data-ikinci>İkinci tur →</button></div>`) : ""}`;
      $$("select[data-b]", box).forEach(se => { se.onchange = () => {
        const v = se.value; if (!v) return;
        const [ci, pi] = se.dataset.b.split("-").map(Number), b = st.b[se.dataset.b], dogru = tum[ci].p[pi].o[0];
        // Hızlı tık koruması: cümleyi okumaya yetmeyecek kadar kısa sürede seçilen şık sayılmaz (ilk seçimde okuma süresinin %40'ı, yanlıştan sonra 1,5 sn).
        const gec = (simdi() - st.t0) / 1000, enAz = st.yanlisSonra ? 1.5 : Math.max(1.5, 0.4 * okumaEsik(kelimeSay(tum[ci].duz)));
        if (d.dikkat && gec < enAz) {
          se.value = "";
          const n = $(".og-ht-not", box); n.hidden = false; n.textContent = "Çok hızlı! Önce cümleyi sonuna kadar oku (içinden ya da sesli). Sonra seç.";
          ogSalla(n); KAYIT.olay("hizli-tik", { yer: "htekrar", kavram: d.baslik, sureSn: +gec.toFixed(1), esikSn: +enAz.toFixed(1) });
          if (++hizliSay >= 2) { hizliSay = 0; KOC.goster("hizli-tik", "Seçimi cümleyi okumadan yapıyorsun. Cümleyi önce içinden oku, boşlukta ne olması gerektiğini düşün, sonra listeden seç."); }
          return;
        }
        if (v === dogru) { b.son = b.hata ? "gec" : "ok"; if (!b.hata) st.ilk++; else st.kacir.add(ci); }
        else { b.hata++; st.kacir.add(ci); b.kalan = b.kalan.filter(x => x !== v); st.t0 = simdi(); st.yanlisSonra = true; if (b.hata >= 2 || b.kalan.length <= 1) b.son = "goster"; }
        if (bitti(sira[st.c])) { st.c++; st.t0 = simdi(); st.yanlisSonra = false; }
        ciz();
        const bitis = st.c >= sira.length, gecti = bitis && ((st.top ? st.ilk / st.top : 1) >= 0.7 || tur >= 2);
        if (gecti) {
          store.set(key("ht:" + S.konu), { t: Date.now(), r: +(st.ilk / (st.top || 1)).toFixed(2), tur });
          KAYIT.olay("ogren-ht", { ilk: st.ilk, toplam: st.top, tur });
          onDone();
        } else if (bitis) KAYIT.olay("ogren-ht", { ilk: st.ilk, toplam: st.top, tur, tamam: false });
        else { const s2 = $("select[data-b]", box); if (s2) { s2.closest("li").scrollIntoView({ block: "nearest", behavior: "smooth" }); if (v !== dogru && !b.son) s2.focus(); } }
      }; });
      const bs = (q, f) => { const e = $(q, box); if (e) e.onclick = f; };
      bs("[data-yeniden]", () => { tur = 1; sira = tum.map((_, i) => i); yeni(); ciz(); });
      bs("[data-ikinci]", () => { tur = 2; sira = [...st.kacir].sort((a, b) => a - b); if (!sira.length) sira = tum.map((_, i) => i); yeni(); ciz(); });
      bs("[data-kart]", kart);
      ck();
    };
    kart();
  }

  // Kısa Cevap: (1) "Bu soru senden ne istiyor?" (soru kelimesi sarı, şıklar hemen açık) → (2) kalıpla yaz (cümle başları hazır, İpucu açıkken yazı alanı gizli)
  // → (3) kontrol (anahtar parçalar + "Bu kadarı yeter" + katlı uzun örnek) → isteğe bağlı kalıpsız yaz. Yapay zekâ yok; Ela kendi kendini kontrol eder.
  function ogrenKisa(box, d, onDone) {
    const L = d.kisaCevap, biten = new Set(); let i = 0;
    const vurgu = q => { const t = document.createElement("span"); t.className = "og-soru-m"; if (okuPilot()) vurguCiz(t, q); else kalpCiz(t, q, false); return t.outerHTML; };
    const bas = () => `<div class="kicker">Kısa cevap · ${i + 1} / ${L.length}</div>`;
    // Ön soru: "Soru senden ne istiyor?" — şıklar sorunun yeniden söylenmiş halleri (doğrusu okut[0]). Okuma yaklaşımında (17 Kasım 2026)
    // sorunun kalbine dokunma yok: soru kelimesi sarı, şıklar hemen açık (iki ön adım tek adıma indi). okuPilot: false olan derste eski dokunma sürer.
    const okut = () => {
      const q = L[i], t0 = simdi(), st = {}; let yanlis = 0;
      box.innerHTML = `${bas()}<h3>Bu soru senden ne istiyor?</h3><p class="og-soru"><span class="og-soru-m">${esc(q.soru)}</span></p>
        <div class="opts og-okut" hidden></div><div class="fb" hidden></div>`;
      const ob = $(".opts", box), fb = $(".fb", box);
      const okutAc = kaydir => {
        ob.hidden = false;
        ob.innerHTML = `<p class="ek og-okut-s">Soru senden ne istiyor?</p>` + shuffle(q.okut.map((t, j) => [t, j])).map(([t, j]) => `<button class="opt" type="button" data-j="${j}">${esc(t.charAt(0).toLocaleUpperCase("tr") + t.slice(1))}</button>`).join("");
        if (kaydir) ob.scrollIntoView({ block: "nearest", behavior: "smooth" });
      };
      if (okuPilot()) { vurguCiz($(".og-soru-m", box), q); st.kalp = -2; okutAc(false); }
      else kalpBul($(".og-soru-m", box), q, st, () => okutAc(true));
      ob.onclick = e => {
        const b = e.target.closest(".opt"); if (!b || b.disabled) return;
        if (b.dataset.j === "0") {
          KAYIT.olay("ogren-kisa-oku", { soru: kisa(q.soru), yanlis, sureSn: +((simdi() - t0) / 1000).toFixed(1) });
          ob.hidden = true; fb.hidden = false; fb.className = "fb ok";
          fb.innerHTML = `<div><b>Evet!</b> Soru senden şunu istiyor: ${esc(q.okut[0])}.</div><div class="row"><button class="btn primary" type="button" data-yaz>Yazmaya başla →</button></div>`;
          $("[data-yaz]", fb).onclick = kalip;
        } else {
          yanlis++; b.disabled = true; b.classList.add("wrong");
          fb.hidden = false; fb.className = "fb hint";
          fb.innerHTML = `<div><b>Henüz değil.</b> ${okuPilot() ? "Soruyu baştan, yavaşça bir daha oku." : "Kırmızı kısmı tekrar oku."} Soru tam olarak ne yapmanı istiyor?</div>${kalpHatirlat(box, q)}`;
        }
      };
    };
    const kalip = () => {
      const q = L[i], t0 = simdi(); let ipucu = 0;
      box.innerHTML = `${bas()}<h3>Kalıpla yaz</h3><p class="og-soru">${vurgu(q)}</p><p class="kn">💡 Soru senden şunu istiyor: ${esc(q.okut[0])}.</p>
        <div class="og-yaz">${q.parcalar.map((p, k) => `<label class="og-p"><span>${esc(p.bas)}</span><input type="text" data-p="${k}" autocomplete="off" placeholder="Buraya yaz…"></label>`).join("")}</div>
        <div class="og-ipucu" hidden><p class="ek">Her parça için doğru cümleye dokun. Sonra bakmadan, aklında kalanı yazacaksın.</p>
          ${ipSecHTML(q.parcalar, q.parcalar.map(p => shuffle([p.ornek, ...p.havuz])))}
          <button class="btn" type="button" data-anladim disabled>Anladım, şimdi yazacağım</button></div>
        <div class="row og-dug"><button class="btn ghost" type="button" data-ip>${ICON.ampul}İpucu</button><button class="btn primary" type="button" data-kontrol>Kontrol et</button></div>`;
      const yaz = $(".og-yaz", box), ip = $(".og-ipucu", box), dug = $(".og-dug", box);
      $("[data-ip]", box).onclick = () => { ipucu++; yaz.hidden = true; dug.hidden = true; ip.hidden = false; };
      $("[data-anladim]", box).onclick = () => { ip.hidden = true; yaz.hidden = false; dug.hidden = false; const x = $("input", yaz); if (x) x.focus(); };
      $("[data-kontrol]", box).onclick = () => kontrol($$("input", yaz).map(x => x.value).join(" "), { ipucu, sure: +((simdi() - t0) / 1000).toFixed(1), serbest: false });
    };
    const serbest = () => {
      const q = L[i], t0 = simdi();
      box.innerHTML = `${bas()}<h3>Şimdi kalıpsız dene</h3><p class="og-soru">${vurgu(q)}</p>
        <textarea class="og-ta" placeholder="Cevabını kendi cümlelerinle yaz…"></textarea><div class="row"><button class="btn primary" type="button" data-kontrol>Kontrol et</button></div>`;
      $("[data-kontrol]", box).onclick = () => kontrol($(".og-ta", box).value, { ipucu: 0, sure: +((simdi() - t0) / 1000).toFixed(1), serbest: true });
    };
    const kontrol = (metin, o) => {
      const q = L[i], t = ogNorm(metin), isa = q.anahtarlar.map(a => ({ a, ok: a.k.some(x => t.includes(ogNorm(x))) })), oran = isa.filter(x => x.ok).length / isa.length;
      KAYIT.olay("ogren-kisa", { soru: kisa(q.soru), oran: +oran.toFixed(2), ipucu: o.ipucu, serbest: o.serbest, sureSn: o.sure });
      biten.add(i);
      const son = i === L.length - 1, ileri = son ? "Bitir →" : "Sıradaki soru →";
      box.innerHTML = `${bas()}<h3>Kontrol</h3><p class="og-soru">${vurgu(q)}</p>
        <p class="ek" style="margin:8px 0 6px">Puan getiren parçalar (yeşil olanları yazmışsın):</p>
        <div class="kw">${isa.map(x => `<span class="${x.ok ? "hit" : ""}">${esc(x.a.ad)}</span>`).join("")}</div>
        ${robotDer(oran === 1 ? "Puan getiren parçaların hepsi var. Dikkatle çalıştın!" : oran > 0 ? "Güzel bir başlangıç. Boş kalan parçayı aşağıdaki kısa cevaptan tamamla." : "Olsun! Kısa cevaba bak; bir dahaki sefere bu parçaları yazarsın.", "kucuk")}
        <div class="model"><b>Bu kadarı yeter:</b> ${esc(q.kisa)} <small>(${esc(q.sayfa)})</small></div>
        <details class="og-uzun"><summary>Uzun örnek cevap</summary><p>${esc(q.cevap)}</p></details>
        <div class="row">${o.serbest || d.dikkat ? "" : `<button class="btn ghost" type="button" data-serbest>Kalıpsız dene (isteğe bağlı)</button>`}<button class="btn primary" type="button" data-ileri>${ileri}</button></div>`;
      const sb = $("[data-serbest]", box); if (sb) sb.onclick = serbest;
      $("[data-ileri]", box).onclick = () => { if (son) { box.innerHTML = `${robotDer("Kısa cevapları bitirdin. Cevabı kısa tutmak, sınavda da en çok puan getiren yoldur.")}`; onDone(); } else { i++; okut(); } };
      if (biten.size === L.length) onDone();
    };
    okut();
  }

  // Çalışma kâğıdı (konu): Hatırla kartı + boşluklu cümleler + kısa cevap soruları; kâğıtta çalışmak için. Yeni sekmede A4, yazdırma penceresi açılır.
  function konuKagitSec() {
    const d = S.data, eski = $("#yzCk"); if (eski) eski.remove();
    const z = document.createElement("div"); z.id = "yzCk"; z.className = "yz-ck-zemin";
    z.innerHTML = `<div class="yz-ck-kutu" role="dialog" aria-modal="true" aria-labelledby="yzCkB"><h2 id="yzCkB">${ICON.yazdir}Çalışma kâğıdı · ${esc(d.baslik)}</h2>
      <fieldset class="yz-ck-s"><legend>Sürüm</legend>
        <label><input type="radio" name="ckSurum" value="ipuclu" checked> <b>İpuçlu</b> · Hatırla kartı üstte, boşlukların yanında seçenekler, kısa cevapta cümle başları</label>
        <label><input type="radio" name="ckSurum" value="sinav"> <b>Sınav gibi</b> · yalnız boşluk ve soru</label></fieldset>
      <label class="yz-ck-c"><input type="checkbox" data-ck-anahtar checked> Cevap anahtarı (son sayfada)</label>
      <label class="yz-ck-c"><input type="checkbox" data-ck-deg checked> Kendimi değerlendir kutusu</label>
      <p class="ek">Yazdırma penceresinde <b>Hedef: “PDF olarak kaydet”</b> seçersen PDF iner; yazıcıyı seçersen doğrudan basılır.</p>
      <div class="row"><button class="btn ghost" type="button" data-ck-iptal>Vazgeç</button><button class="btn primary" type="button" data-ck-yap>Kâğıdı oluştur</button></div></div>`;
    document.body.appendChild(z);
    const kapat = () => z.remove();
    z.onclick = e => { if (e.target === z || e.target.closest("[data-ck-iptal]")) kapat(); };
    z.onkeydown = e => { if (e.key === "Escape") kapat(); };
    $("[data-ck-yap]", z).onclick = () => { konuKagit({ surum: $("input[name=ckSurum]:checked", z).value, anahtar: $("[data-ck-anahtar]", z).checked, deg: $("[data-ck-deg]", z).checked }); kapat(); };
    $("[data-ck-yap]", z).focus();
  }
  function konuKagit(o) {
    const d = S.data, ip = o.surum === "ipuclu", alan = n => `<div class="alan cizgili" style="height:${n * 9}mm"></div>`;
    const deg = ne => o.deg ? `<p class="deg">${esc(ne)}: ☐ kendim yaptım &nbsp; ☐ ipucuyla yaptım &nbsp; ☐ yapamadım</p>` : "";
    const bos = c => esc(c.replace(/\{([^{}]+)\}/g, "\u0001$1\u0002")).replace(/\u0001([^\u0002]+)\u0002/g, (x, b) => `<span class="bos"></span>${ip ? `<small class="sec">(${shuffle(b.split("|").map(v => v.trim())).map(esc).join(" / ")})</small>` : ""}`);
    const tetikli = q => { let h = esc(q.soru); if (ip) kalpBolge(q).forEach(t => { h = h.replace(esc(t), `<u><b>${esc(t)}</b></u>`); }); return h; };
    let govde = "", anahtar = "";
    if (ip) govde += `<section class="s"><h3>Hatırla</h3><ul class="hk">${d.akildaKalsin.map(a => `<li>${esc(plain(a))}</li>`).join("")}</ul></section>`;
    govde += `<section class="s"><h3>Hatırla ve Tekrarla</h3><p class="yon">Boşlukları doldur.${ip ? " Parantezdeki seçeneklerden doğrusunu yaz." : ""}</p><ol class="ht">${d.tekrar.map(t => `<li>${bos(t.c)} <small class="sy">(${esc(t.s)})</small></li>`).join("")}</ol>${deg("Bu bölümü")}</section>`;
    anahtar += `<div class="ak"><h4>Hatırla ve Tekrarla</h4><ol class="ht">${d.tekrar.map(t => `<li>${esc(t.c.replace(/\{([^|{}]+)[^{}]*\}/g, "【$1】")).replace(/【([^】]+)】/g, "<b><u>$1</u></b>")}</li>`).join("")}</ol></div>`;
    (d.kisaCevap || []).forEach((q, n) => {
      govde += `<section class="s sq"><h3>Kısa cevap ${n + 1}</h3><p class="ms">${tetikli(q)}</p>${ip ? `<p class="kn">💡 Soru senden şunu istiyor: ${esc(q.okut[0])}.</p><div class="ps">${q.parcalar.map(p => `<div class="p"><span>${esc(p.bas)}</span><i></i></div>`).join("")}</div>` : alan(4)}${deg("Bu soruyu")}</section>`;
      anahtar += `<div class="ak"><h4>Kısa cevap ${n + 1}</h4><p><b>Bu kadarı yeter:</b> ${esc(q.kisa)}</p><p class="uz">Uzun örnek: ${esc(q.cevap)}</p><p class="uz">Puan getiren parçalar: ${q.anahtarlar.map(a => "☐ " + esc(a.ad)).join(" &nbsp; ")}</p><p class="uz">(${esc(q.sayfa)})</p></div>`;
    });
    const w = open("", "_blank");
    if (!w) { alert("Yazdırma penceresi açılamadı. Tarayıcının açılır pencere engelini kapatıp tekrar dene."); return; }
    w.document.write(`<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>${esc(S.ders.ders)} · ${esc(d.baslik)} · Çalışma kâğıdı</title><style>
      body{font-family:Nunito,Segoe UI,Arial,sans-serif;color:#111;margin:14mm;font-size:12.5pt;line-height:1.45}
      header{display:flex;justify-content:space-between;gap:12px;border-bottom:2px solid #111;padding-bottom:6px;margin-bottom:10px} header small{display:block;color:#444} h1{font-size:15pt;margin:0}
      .bilgi{text-align:right;font-size:11pt;white-space:nowrap} h3{margin:12px 0 4px;font-size:13pt} .s{break-inside:avoid-page;margin-bottom:10px;padding-bottom:6px;border-bottom:1px dashed #bbb}
      .ms{margin:4px 0} .kn{margin:2px 0 4px;font-size:11pt;background:#fff6d6;border-left:3px solid #e0b100;padding:3px 8px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
      .ps .p{display:flex;align-items:flex-end;gap:6px;margin:8px 0} .ps .p span{white-space:nowrap;font-weight:600} .ps .p i{flex:1;border-bottom:1.5px solid #555;height:22px}
      .alan{border:1px solid #9aa4b5;border-radius:6px;margin:4px 0} .cizgili{background-image:repeating-linear-gradient(transparent 0,transparent calc(9mm - 1px),#b8c0cf calc(9mm - 1px),#b8c0cf 9mm);-webkit-print-color-adjust:exact;print-color-adjust:exact}
      .deg{font-size:10.5pt;color:#333;margin:6px 0 0} .yon{margin:2px 0;color:#333} .ht li{margin:8px 0} .bos{display:inline-block;min-width:34mm;border-bottom:1.5px solid #333;height:1em;vertical-align:baseline} .sec{color:#555} .sy{color:#888;font-size:9pt}
      .hk{font-size:11.5pt;margin:2px 0} .anahtar{break-before:page} .anahtar h2{font-size:14pt;border-bottom:2px solid #111;padding-bottom:4px} .ak{break-inside:avoid-page;margin:8px 0;padding-bottom:6px;border-bottom:1px dashed #ccc} .ak h4{margin:4px 0} .ak p{margin:2px 0} .uz{font-size:10.5pt;color:#333}
      @media print{body{margin:10mm 12mm}}</style></head><body>
      <header><div><h1>${esc(S.ders.ders)} · ${esc(d.baslik)}</h1><small>${esc(d.unite)} · ${esc(d.sayfalar)} · ${ip ? "İpuçlu" : "Sınav gibi"}</small></div><div class="bilgi">Ad: ______________<br>Tarih: ____ / ____</div></header>
      ${govde}
      ${o.anahtar ? `<section class="anahtar"><h2>Cevap anahtarı · ${esc(d.baslik)}</h2>${anahtar}</section>` : ""}
      <script>window.onload=()=>setTimeout(()=>print(),400)<\/script></body></html>`);
    w.document.close();
    KAYIT.olay("konu-kagit", { surum: o.surum, konu: S.konu });
  }

  // ---------- Konuya Bak ----------
  function renderBak(root) {
    const d = S.data, icon = {}; d.kavramlar.forEach(k => icon[k.ad] = k.svg);
    const h = [];
    h.push(`<section>${robotDer(`${rx(d.giris)}`, "buyuk")}</section>`);
    if (d.tekrar && d.tekrar.length) h.push(`<section class="row"><button class="btn ghost" type="button" data-konu-ck>${ICON.yazdir}Çalışma kâğıdı (yazdır)</button></section>`);
    if (d.hazirlik && d.hazirlik.maddeler) h.push(`<section><div class="sec-title"><h3>Önce Hatırla</h3><span>Bu konu için gereken eski bilgiler</span></div><div class="merak hz-bak">` +
      d.hazirlik.maddeler.map(m => `<details><summary>${esc(m.ad)}${m.sinif ? ` <small>· ${esc(m.sinif)}</small>` : ""}</summary><p>${rx(m.anlatim)}</p>${m.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(m.sayiDogrusu)}</div>` : ""}${m.ornek ? cozumStatik(m.ornek) : ""}</details>`).join("") + `</div></section>`);
    h.push(`<section><div class="sec-title"><h3>Kavramlar</h3><span>${d.kavramlar.length} kavram</span></div><div class="cards${d.kavramlar.some(k => k.sayiDogrusu || k.cozum) ? " genis" : ""}">` +
      d.kavramlar.map(k => `<article class="card" data-ad="${esc(k.ad)}">${k.svg}<div><h4 style="color:${esc(k.renk || "inherit")}"${isEn() ? ' lang="en"' : ""}>${adHTML(k)}</h4>
        <p>${rx(k.aciklama)}</p>${formulHTML(k.formul)}${k.ek ? `<p class="ek">${rx(k.ek)}</p>` : ""}${ornekHTML(k)}<span class="key"><b>Akılda kalsın</b>${rx(k.akilda)}</span>
        ${k.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(k.sayiDogrusu)}</div>` : ""}${k.cozum ? `<details class="coz-ac"><summary>Örnek çözümü gör</summary>${cozumStatik(k.cozum)}</details>` : ""}</div></article>`).join("") + `</div></section>`);
    if (d.gruplar && d.gruplar.length) h.push(`<section><div class="sec-title"><h3>Gruplar</h3></div><div class="groups">` +
      d.gruplar.map(g => `<div class="group"><h4>${esc(g.soru)}</h4><div class="boxes">` + g.kutular.map(b => `<div class="box"><div class="lbl">${esc(b.etiket)}</div><div class="chips">` +
        b.uyeler.map(m => `<span class="chip">${icon[m] || ""}${esc(m)}</span>`).join("") + `</div></div>`).join("") + `</div></div>`).join("") + `</div></section>`);
    if (d.biliyorMusun && d.biliyorMusun.length) h.push(`<section class="facts"><div class="eyebrow">Biliyor musun?</div>${d.biliyorMusun.map(f => `<p>${rx(f)}</p>`).join("")}</section>`);
    if (isEn()) h.push(`<section><div class="sec-title"><h3>Kelime Duvarı</h3><span>Kutuya dokun, kart dönsün</span></div><div id="bakWall"></div></section>`);
    h.push(`<section><div class="sec-title"><h3>Akılda Kalsın</h3></div><ul class="remember">${d.akildaKalsin.map(a => `<li>${rx(a)}</li>`).join("")}</ul></section>`);
    if (d.merakKutusu && d.merakKutusu.length) h.push(`<section><div class="sec-title"><h3>Merak Kutusu</h3><span>Soruya dokun, cevabı aç</span></div><div class="merak">` +
      d.merakKutusu.map(m => `<details><summary>${rx(m.soru)}</summary><p>${rx(m.cevap)}</p></details>`).join("") + `</div></section>`);
    h.push(`<p class="src">Kaynak: ${esc(S.ders.kaynak || `MEB ${S.ders.ders} ${S.ders.sinif} Ders Kitabı`)}, ${esc(d.sayfalar)}.<br>Hazırlayan: Kemal BEYDİLLİ - Eylül 2026</p>`);
    root.innerHTML = h.join("");
    bakSlayt(root);
    if (isEn()) renderWall($("#bakWall", root), wordsOf(d), { baslik: `${d.unite} — ${d.baslik}`, kartlar: kartlarOf(S.konu) });
    if (tekrarVar()) siradaki(root, "Tekrar", () => gitSekme("tekrar")); else siradaki(root, "Test", () => gitSekme("test"));
    const kck = $("[data-konu-ck]", root); if (kck) kck.onclick = konuKagitSec;
    // Ara Durak'tan "Konuda bak" ile gelindiyse ilgili kavram kartını göster ve vurgula
    if (S.hedef) {
      const c = $$(".card", root).find(x => x.dataset.ad === S.hedef); S.hedef = null;
      const sl = c && c.closest(".bak-slayt"); if (sl && root.bakGit) root.bakGit(+sl.dataset.s);
      if (c) { c.classList.add("vurgu"); setTimeout(() => c.scrollIntoView({ block: "center", behavior: "smooth" }), 200); setTimeout(() => c.classList.remove("vurgu"), 3500); }
    }
  }

  // Konuya Bak slayt düzeni (bütün dersler, 6 Aralık 2026; Kemal: Ela uzun sayfayı okumadan kaydırıyor). Bloklar tek tek açılır:
  // giriş (+ çalışma kâğıdı, Önce Hatırla) → kavramlar ikişer → gruplar + Biliyor musun → Kelime Duvarı → Akılda Kalsın + Merak Kutusu.
  // "Hepsini göster" (cihazda hatırlanır: ela7:bak-hepsi) ve sınıf modu eski tek sayfa düzenidir. Olay: bak-slayt.
  function bakSlayt(root) {
    if (document.body.classList.contains("sinif")) return;
    const bolumler = [...root.children].filter(x => !x.classList.contains("src"));
    const kv = bolumler.find(x => $(".cards", x)); if (!kv || bolumler.length < 2) return;
    const once = bolumler.slice(0, bolumler.indexOf(kv)), sonra = bolumler.slice(bolumler.indexOf(kv) + 1), kartlar = $$(".cards > .card", kv);
    const slaytlar = [];
    if (once.length) slaytlar.push({ ad: "Giriş", el: once });
    const cardsCls = $(".cards", kv).className;
    for (let i = 0; i < kartlar.length; i += 2) {
      const parca = kartlar.slice(i, i + 2), s = document.createElement("section");
      s.innerHTML = `<div class="sec-title"><h3>Kavramlar</h3><span>${i + 1}${parca.length > 1 ? `–${i + parca.length}` : ""} / ${kartlar.length}</span></div><div class="${cardsCls}"></div>`;
      parca.forEach(c => $(".cards", s).appendChild(c)); slaytlar.push({ ad: "Kavramlar", el: [s] });
    }
    kv.remove();
    const birlestir = (a, b) => a && b && ((a.classList.contains("facts") || $(".groups", a)) && (b.classList.contains("facts") || $(".groups", b)) || $(".remember", a) && $(".merak", b));
    for (let i = 0; i < sonra.length; i++) { if (birlestir(sonra[i], sonra[i + 1])) { slaytlar.push({ ad: "", el: [sonra[i], sonra[i + 1]] }); i++; } else slaytlar.push({ ad: "", el: [sonra[i]] }); }
    if (slaytlar.length < 2) return;
    const kap = document.createElement("div"); kap.className = "bak-slaytlar";
    slaytlar.forEach((s, i) => { const w = document.createElement("div"); w.className = "bak-slayt"; w.dataset.s = i; s.el.forEach(e => w.appendChild(e)); kap.appendChild(w); });
    const nav = document.createElement("div"); nav.className = "bak-nav";
    nav.innerHTML = `<button class="btn ghost" data-bs="-1">← Önceki</button><div class="bak-orta"><div class="bak-noktalar">${slaytlar.map((_, i) => `<button class="bak-nokta" data-bn="${i}" aria-label="${i + 1}. bölüm"></button>`).join("")}</div><span class="bak-say"></span></div><button class="btn primary" data-bs="1">Sonraki →</button>`;
    const hepsi = document.createElement("label"); hepsi.className = "bak-hepsi"; hepsi.innerHTML = `<input type="checkbox"> Hepsini tek sayfada göster`;
    const src = $(".src", root); root.insertBefore(kap, src); root.insertBefore(nav, src); root.insertBefore(hepsi, src);
    let cur = 0;
    const git = (i, kayit) => {
      cur = Math.max(0, Math.min(slaytlar.length - 1, i));
      $$(".bak-slayt", kap).forEach((w, j) => w.hidden = !kap.classList.contains("hepsi") && j !== cur);
      $$(".bak-nokta", nav).forEach((b, j) => b.setAttribute("aria-current", String(j === cur)));
      $(".bak-say", nav).textContent = `${cur + 1} / ${slaytlar.length}`;
      $("[data-bs='-1']", nav).disabled = cur === 0; $("[data-bs='1']", nav).disabled = cur === slaytlar.length - 1;
      root.classList.toggle("bak-son-degil", !kap.classList.contains("hepsi") && cur < slaytlar.length - 1);   // "Sıradaki" son slaytta (slaytları atlamaya çağırmasın)
      if (kayit) { KAYIT.olay("bak-slayt", { adim: cur + 1, toplam: slaytlar.length }); const r = kap.getBoundingClientRect(); if (r.top < 0) kap.scrollIntoView({ block: "start", behavior: "smooth" }); }
    };
    const hepsiUygula = on => { kap.classList.toggle("hepsi", on); nav.hidden = on; $("input", hepsi).checked = on; git(cur); };
    nav.onclick = e => { const b = e.target.closest("[data-bs]"); if (b && !b.disabled) return git(cur + +b.dataset.bs, true); const n = e.target.closest("[data-bn]"); if (n) git(+n.dataset.bn, true); };
    $("input", hepsi).onchange = e => { store.set("ela7:bak-hepsi", e.target.checked); hepsiUygula(e.target.checked); };
    root.bakGit = i => { if (!kap.classList.contains("hepsi")) git(i); };
    hepsiUygula(!!store.get("ela7:bak-hepsi", false));
  }

  // ---------- Tekrar ----------
  // Matematik (Kemal, 6 Aralık 2026): Hafıza Kartları / Eşleştir matematiği ezbere çeviriyor → ders.json "tekrarYok": konuda Tekrar sekmesi, Ara Durak'ta Oyunlar yok
  const tekrarVar = () => !(S.ders && S.ders.tekrarYok);
  const durakOyun = d => d.oyunlar !== false && tekrarVar();
  function renderTekrar(root) {
    const d = S.data;
    // Dikkat pilotu (d.dikkat): Hatırla ve Tekrarla kart + boşluk işini yaptığı için burada yalnız Eşleştir kalır.
    const games = d.dikkat ? [["eslestir", "Eşleştir"]] : [["kart", "Hafıza Kartları"], ["eslestir", "Eşleştir"]];
    if (!d.dikkat && d.gruplar && d.gruplar.length) games.push(["grupla", "Gruplayalım"]);
    if (isEn() && d.kelimeOyunlari !== false) games.push(["dinle", "Dinle ve Bul"], ["kur", "Kelimeyi Kur"]); // dilbilgisi konularında kapatılır
    if (d.cumleler && d.cumleler.length) games.push(["cumle", "Cümle Kur"]);
    if (d.resimEslestir) games.push(["resim", "Resim Eşleştir"]);
    if (d.hatalar && d.hatalar.length) games.push(["hata", "Hatayı Bul"]);
    let g = store.get(key("oyun"), "kart"); if (!games.some(x => x[0] === g)) g = games[0][0];
    root.innerHTML = `<div class="subtabs"${games.length < 2 ? " hidden" : ""}>${games.map(([k, n]) => `<button class="subtab" data-g="${k}" aria-pressed="${k === g}">${n}</button>`).join("")}</div><div id="game"></div>`;
    if (S.durakAsil) { if (sinavVar(S.durakAsil)) siradaki(root, "Sınav Provası", () => gitSekme("sinav")); else { const n = sonrakiKonu(); if (n) siradaki(root, n.baslik, () => { S.donus = null; openKonu(n.id, true); }); } }
    else siradaki(root, "Test", () => gitSekme("test"));
    $$(".subtab", root).forEach(b => b.onclick = () => { g = b.dataset.g; store.set(key("oyun"), g); $$(".subtab", root).forEach(x => x.setAttribute("aria-pressed", x === b)); run(); });
    const run = () => { const box = $("#game", root); KAYIT.olay("oyun-ac", { oyun: g }); ({ kart: gameCards, eslestir: gameMatch, grupla: gameGroup, dinle: gameListen, kur: gameSpell, cumle: gameSentence, resim: gamePicture, hata: gameErrors })[g](box); };
    run();
  }

  function gameCards(box) {
    const d = S.data; let order = results.weakFirst(d.kavramlar), pos = 0;
    box.innerHTML = `<div class="flash">${robotDer(`Zorlandığın kavramlar önce gelir.`, "kucuk")}
      <button class="fcard" id="fcard" aria-label="Kartı çevir"><div class="inner"><div class="face front" id="ffront"></div><div class="face back" id="fback"></div></div></button>
      <div class="row" style="justify-content:center">${isEn() ? `<button class="btn" id="fsay" ${tts.en ? "" : "hidden"}>${ICON.ses}Dinle</button>` : ""}<button class="btn" id="fprev">Önceki</button><span class="count" id="fcount"></span><button class="btn" id="fnext">Sonraki</button><button class="btn ghost" id="fmix">Karıştır</button></div></div>`;
    const card = $("#fcard", box);
    const show = () => {
      const k = order[pos]; card.classList.remove("flipped");
      $("#ffront", box).innerHTML = `${k.svg}<div class="fname"${isEn() ? ' lang="en"' : ""}>${esc(k.ad)}</div>${results.isWeak(k.ad) ? '<div class="weak">Tekrar et</div>' : ""}<div class="hintline">Önce hatırla, sonra dokun</div>`;
      $("#fback", box).innerHTML = `<div class="bigk">${esc(plain(k.akilda))}</div><p>${esc(plain(k.aciklama))}</p>${k.ornek ? `<p class="ornek-en" lang="en">${esc(plain(k.ornek))}</p>` : ""}`;
      $("#fcount", box).textContent = `${pos + 1} / ${order.length}`;
      const fs = $("#fsay", box); if (fs) fs.dataset.sayEn = k.ad;
    };
    card.onclick = () => card.classList.toggle("flipped");
    $("#fprev", box).onclick = () => { pos = (pos - 1 + order.length) % order.length; show(); };
    $("#fnext", box).onclick = () => { pos = (pos + 1) % order.length; show(); };
    $("#fmix", box).onclick = () => { order = shuffle(d.kavramlar); pos = 0; show(); };
    show();
  }

  function gameMatch(box) {
    const d = S.data, ks = d.kavramlar;
    const left = shuffle(ks.map((k, i) => i)), right = shuffle(ks.map((k, i) => i));
    let sel = null, done = 0, yanlis = 0; const t0 = simdi();
    box.innerHTML = `${robotDer(`Soldan bir kavram seç, sonra sağdan ona uyan "akılda kalsın" ifadesine dokun.`, "kucuk")}
      <div class="match"><div class="col">${left.map(i => `<button class="mitem" data-l="${i}">${ks[i].svg}${esc(ks[i].ad)}</button>`).join("")}</div>
      <div class="col">${right.map(i => `<button class="mitem" data-r="${i}">${esc(plain(ks[i].akilda))}</button>`).join("")}</div></div>
      <p class="game-msg" id="mmsg"></p>`;
    box.onclick = e => {
      const l = e.target.closest("[data-l]"), r = e.target.closest("[data-r]");
      if (l && !l.classList.contains("done")) { $$("[data-l]", box).forEach(x => x.classList.remove("sel")); l.classList.add("sel"); sel = +l.dataset.l; }
      if (r && !r.classList.contains("done")) {
        if (sel === null) { $("#mmsg", box).textContent = "Önce soldan bir kavram seç."; return; }
        if (+r.dataset.r === sel) {
          r.classList.add("done"); const lb = $(`[data-l="${sel}"]`, box); lb.classList.remove("sel"); lb.classList.add("done"); sel = null; done++;
          $("#mmsg", box).textContent = done === ks.length ? "Hepsini eşleştirdin! Harika dikkat." : "Doğru eşleşme!";
          if (done === ks.length) { KAYIT.olay("oyun", { oyun: "eslestir", oge: ks.length, yanlis, sureSn: Math.round((simdi() - t0) / 1000) }); const b = document.createElement("button"); b.className = "btn"; b.textContent = "Yeniden oyna"; b.onclick = () => gameMatch(box); box.appendChild(b); }
        } else { yanlis++; oyunHata(box, "eslestir"); r.classList.add("shake"); setTimeout(() => r.classList.remove("shake"), 400); $("#mmsg", box).textContent = "Bu ikisi eşleşmiyor. Bilgiyi hatırla ve tekrar dene."; }
      }
    };
  }

  function gameGroup(box) {
    const d = S.data, icon = {}; d.kavramlar.forEach(k => icon[k.ad] = k.svg);
    let gi = 0;
    const play = () => {
      const g = d.gruplar[gi], items = shuffle(g.kutular.flatMap((b, bi) => b.uyeler.map(m => ({ m, bi }))));
      let sel = null, placed = 0, yanlis = 0; const t0 = simdi();
      box.innerHTML = `${robotDer(`Soru ${gi + 1} / ${d.gruplar.length}. Bir karta dokun, sonra doğru kutuya dokun.`, "kucuk")}
        <div class="group"><h4>${esc(g.soru)}</h4><div class="pool chips" id="pool">${items.map((it, i) => `<span class="chip pick" role="button" tabindex="0" data-i="${i}">${icon[it.m] || ""}${esc(it.m)}</span>`).join("")}</div>
        <div class="boxes" style="margin-top:12px">${g.kutular.map((b, bi) => `<div class="box" data-b="${bi}" role="button" tabindex="0"><div class="lbl">${esc(b.etiket)}</div><div class="chips"></div></div>`).join("")}</div></div>
        <p class="game-msg" id="gmsg"></p><div class="row" id="gnext"></div>`;
      const selChip = c => { $$(".chip.pick", box).forEach(x => x.classList.remove("sel")); if (c) { c.classList.add("sel"); sel = +c.dataset.i; $$(".box", box).forEach(b => b.classList.add("target")); } };
      box.onclick = e => {
        const c = e.target.closest(".chip.pick"); if (c && c.parentElement.id === "pool") { selChip(c); return; }
        const b = e.target.closest(".box");
        if (b && sel !== null) {
          const it = items[sel], chip = $(`[data-i="${sel}"]`, box);
          if (+b.dataset.b === it.bi) {
            chip.classList.remove("sel", "pick"); chip.classList.add("okc"); $(".chips", b).appendChild(chip); placed++;
            $("#gmsg", box).textContent = placed === items.length ? "Hepsi doğru kutuda!" : "Doğru!";
            if (placed === items.length) {
              KAYIT.olay("oyun", { oyun: "grupla", oge: items.length, yanlis, sureSn: Math.round((simdi() - t0) / 1000) });
              $("#gnext", box).innerHTML = gi < d.gruplar.length - 1 ? `<button class="btn primary">Sonraki gruplama</button>` : `<button class="btn">Baştan oyna</button>`;
              $("#gnext button", box).onclick = () => { gi = gi < d.gruplar.length - 1 ? gi + 1 : 0; play(); };
            }
          } else { yanlis++; oyunHata(box, "grupla"); chip.classList.add("shake"); setTimeout(() => chip.classList.remove("shake"), 400); $("#gmsg", box).textContent = "Bu kutu değil. Kavramın özelliğini hatırla."; }
          sel = null; selChip(null); $$(".box", box).forEach(x => x.classList.remove("target"));
        }
      };
    };
    play();
  }

  // ---------- İngilizce oyunları ----------
  // Dinle ve Bul: kelime okunur, 3 karttan doğrusu seçilir. Kısa tur: 6 kelime.
  function gameListen(box) {
    const d = S.data, ks = d.kavramlar, tur = shuffle(ks).slice(0, Math.min(6, ks.length));
    let i = 0, ilk = 0, tries = 0;
    if (!tts.en) { box.innerHTML = `<p class="game-msg">Bu cihazda İngilizce ses bulunamadı. Oyunu oynamak için siteyi Chrome ya da Edge ile aç.</p>`; return; }
    const draw = () => {
      if (i >= tur.length) {
        box.innerHTML = `<div class="game-end"><div class="stars">${"★".repeat(ilk)}${"☆".repeat(tur.length - ilk)}</div>
          <p class="game-msg">${KAYIT.olay("oyun", { oyun: "dinle", oge: tur.length, dogru: ilk }) && ""}${tur.length} kelimenin ${ilk} tanesini ilk dinleyişte buldun. Kulağın alışıyor!</p>
          <button class="btn primary" id="lagain">Yeni tur</button></div>`;
        $("#lagain", box).onclick = () => gameListen(box); return;
      }
      const k = tur[i], opts = shuffle([k, ...shuffle(ks.filter(x => x !== k)).slice(0, 2)]); tries = 0;
      box.innerHTML = `${robotDer(`Kelime ${i + 1} / ${tur.length}. Dinle, sonra duyduğun kelimeye dokun.`, "kucuk")}
        <div class="listen-play"><button class="say-en big" data-say-en="${esc(k.ad)}">${ICON.ses}<span>Dinle</span></button>
        <button class="say-en slow" data-say-en="${esc(k.ad)}" data-slow>${ICON.yavas}<span>Yavaş</span></button></div>
        <div class="listen-opts">${opts.map(o => `<button class="mitem lopt" data-a="${esc(o.ad)}">${o.svg}<span lang="en">${esc(o.ad)}</span></button>`).join("")}</div>
        <p class="game-msg" id="lmsg"></p>`;
      tts.sayEn(k.ad);
      box.onclick = e => {
        const b = e.target.closest(".lopt"); if (!b || b.disabled) return;
        if (b.dataset.a === k.ad) {
          b.classList.add("done"); if (tries === 0) ilk++;
          $("#lmsg", box).innerHTML = `${tries === 0 ? "Doğru! Dikkatle dinledin." : "Doğru! Tekrar dinlemen işe yaradı."} <b lang="en">${esc(k.ad)}</b> = ${esc(plain(k.akilda))}`;
          $$(".lopt", box).forEach(x => x.disabled = true); setTimeout(() => { i++; draw(); }, 1400);
        } else {
          tries++; oyunHata(box, "dinle"); b.classList.add("shake"); b.disabled = true; setTimeout(() => b.classList.remove("shake"), 400);
          $("#lmsg", box).textContent = tries >= 2 ? "Doğru kelime yeşil oldu. Bir kez daha dinle." : "Bu değil. Bir kez daha dinle, istersen yavaş dinle.";
          if (tries >= 2) { const r = $(`.lopt[data-a="${CSS.escape(k.ad)}"]`, box); r.classList.add("done"); tts.sayEn(k.ad, true); $$(".lopt", box).forEach(x => x.disabled = true); setTimeout(() => { i++; draw(); }, 2200); }
          else tts.sayEn(k.ad);
        }
      };
    };
    draw();
  }

  // Kelimeyi Kur: resim + Türkçe anlam verilir, karışık harflerden İngilizce kelime sırayla kurulur.
  function gameSpell(box) {
    const d = S.data, tur = shuffle(d.kavramlar.filter(k => k.ad.replace(/[^a-z]/gi, "").length <= 12)).slice(0, 5);
    let i = 0, temiz = 0;
    const draw = () => {
      if (i >= tur.length) {
        box.innerHTML = `<div class="game-end"><div class="stars">${"★".repeat(temiz)}${"☆".repeat(tur.length - temiz)}</div>
          <p class="game-msg">${tur.length} kelimeyi kurdun, ${temiz} tanesinde hiç hata yapmadın. Harika dikkat!</p>
          <button class="btn primary" id="sagain">Yeni tur</button></div>`;
        $("#sagain", box).onclick = () => gameSpell(box); return;
      }
      const k = tur[i], harf = [...k.ad], hedef = harf.filter(c => /\S/.test(c));
      let pos = 0, hata = 0, tiles = shuffle(hedef.map((c, j) => ({ c, j })));
      if (tiles.every((t, j) => t.j === j) && tiles.length > 1) tiles.reverse();
      box.innerHTML = `${robotDer(`Kelime ${i + 1} / ${tur.length}. Harflere sırayla dokun.`, "kucuk")}
        <div class="spell-q">${k.svg}<div><div class="bigk">${esc(plain(k.akilda))}</div>${enBtns(k.ad)}</div></div>
        <div class="slots" lang="en">${harf.map(c => /\S/.test(c) ? `<span class="slot"></span>` : `<span class="gap"></span>`).join("")}</div>
        <div class="tiles" lang="en">${tiles.map((t, n) => `<button class="tile" data-n="${n}">${esc(t.c)}</button>`).join("")}</div>
        <p class="game-msg" id="smsg"></p>`;
      const slots = $$(".slot", box);
      box.onclick = e => {
        const b = e.target.closest(".tile"); if (!b || b.disabled) return;
        const t = tiles[+b.dataset.n];
        if (t.c.toLowerCase() === hedef[pos].toLowerCase()) {
          slots[pos].textContent = hedef[pos]; slots[pos].classList.add("on"); b.disabled = true; b.classList.add("used"); pos++;
          if (pos === hedef.length) {
            if (!hata) temiz++;
            $("#smsg", box).textContent = hata ? "Kelimeyi kurdun! Pes etmedin." : "Hatasız kurdun! Çok dikkatliydin.";
            tts.sayEn(k.ad); setTimeout(() => { i++; draw(); }, 1600);
          } else $("#smsg", box).textContent = "";
        } else {
          hata++; b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400);
          $("#smsg", box).textContent = hata >= 3 ? `Sıradaki harf: "${hedef[pos]}"` : "Bu harf sırada değil. Kelimeyi dinleyip tekrar dene.";
        }
      };
    };
    draw();
  }

  // =================================================================
  // ---------- İngilizce pekiştirme modülü (yalnızca ders.json "dil": "en") ----------
  // Kelime Duvarı, Kelime Defterim, yazdırılabilir afiş, Günün Tekrarı (aralıklı tekrar),
  // Cümle Kur, Resim Eşleştir, Oku ve Dinle, kendi sesini kaydet.
  // =================================================================

  // Konunun kelimeleri: kavram kartları + "kelimeler" listesindeki ek kelimeler.
  function wordsOf(d) {
    const out = [], seen = new Set();
    const add = w => { const k = lower(w.en); if (!seen.has(k)) { seen.add(k); out.push(w); } };
    d.kavramlar.forEach(k => add({ en: k.ad, tr: plain(k.akilda), svg: k.svg, ornek: k.ornek ? plain(k.ornek) : "", ornekTr: k.ornekTr || "", konu: d.id, ana: true }));
    (d.kelimeler || []).forEach(w => add({ en: w.en, tr: w.tr, svg: w.svg || "", ornek: w.ornek || "", ornekTr: w.ornekTr || "", konu: d.id, ana: false }));
    return out;
  }
  // Resmi olmayan kelime için harf rozeti
  const RENK = ["#3cc47c", "#4ea8de", "#ff5a8a", "#ffb03a", "#9b7bff", "#ff7a33", "#2bb3a3"];
  const wordPic = w => w.svg || `<svg viewBox='0 0 120 120' xmlns='http://www.w3.org/2000/svg' role='img'><rect width='120' height='120' rx='22' fill='#1b2340'/><text x='60' y='80' text-anchor='middle' font-family='Baloo 2, sans-serif' font-weight='800' font-size='58' fill='${RENK[w.en.length % RENK.length]}'>${esc(w.en[0].toUpperCase())}${esc((w.en[1] || "").toLowerCase())}</text></svg>`;

  // ---------- Aralıklı tekrar (Leitner kutuları) ----------
  // Her kelime: k = kutu (0–5), n = bir sonraki tekrar günü (YYYY-MM-DD), z = zorlandı mı
  const ARALIK = [1, 1, 3, 7, 14, 30];
  const gun = (ek = 0) => { const t = new Date(); t.setDate(t.getDate() + ek); return `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, "0")}-${String(t.getDate()).padStart(2, "0")}`; };
  const srs = {
    all() { return store.get(key("srs"), {}); },
    save(s) { store.set(key("srs"), s); },
    add(words) { const s = srs.all(); let ch = false; words.forEach(w => { if (!s[w.en]) { s[w.en] = { k: 0, n: gun(1) }; ch = true; } }); if (ch) srs.save(s); },
    get(en) { return srs.all()[en] || null; },
    grade(en, ok) {
      const s = srs.all(), e = s[en] || { k: 0, n: gun() };
      if (ok) { e.k = Math.min(e.k + 1, 5); e.n = gun(ARALIK[e.k]); e.z = false; } else { e.k = 0; e.n = gun(1); e.z = true; }
      s[en] = e; srs.save(s);
    },
    biliyorum(en) { const s = srs.all(), e = s[en] || { k: 0 }; e.k = Math.max(e.k, 2); e.n = gun(ARALIK[e.k]); e.z = false; s[en] = e; srs.save(s); },
    tekrarEt(en) { const s = srs.all(), e = s[en] || { k: 0 }; e.k = 0; e.n = gun(); e.z = true; s[en] = e; srs.save(s); },
    due() { const s = srs.all(), t = gun(); return Object.keys(s).filter(en => s[en].n <= t).sort((a, b) => s[a].n < s[b].n ? -1 : 1); }
  };

  // Hazır bütün konuları yükle (Defter ve Günün Tekrarı için)
  async function loadAll() {
    const ready = allTopics().filter(k => k.hazir && !isDurak(k));
    await Promise.all(ready.map(async t => {
      if (S.cache[t.id]) return;
      try { const r = await fetch("konular/" + t.id + ".json", { cache: "no-cache" }); if (r.ok) S.cache[t.id] = await r.json(); } catch (e) {}
    }));
    const map = new Map();
    ready.forEach(t => { const d = S.cache[t.id]; if (d) wordsOf(d).forEach(w => { if (!map.has(w.en)) map.set(w.en, { ...w, konuAd: d.baslik }); }); });
    return map;
  }

  // ---------- Kendi sesini kaydet ve karşılaştır ----------
  // Kayıt yalnızca bu cihazda tutulur; hiçbir yere gönderilmez.
  const recBtn = text => ("MediaRecorder" in window && navigator.mediaDevices) ? `<button class="say-en rec" data-rec="${esc(text)}" aria-label="Kendi sesini kaydet">${ICON.mik}</button>` : "";
  const rec = {
    panel: null, url: null, busy: false,
    show(text, html) {
      if (!rec.panel) { rec.panel = document.createElement("div"); rec.panel.className = "rec-panel"; document.body.appendChild(rec.panel); }
      rec.panel.innerHTML = `<div class="rec-word" lang="en">${esc(text)}</div><div class="rec-body">${html}</div><button class="rec-x" aria-label="Kapat">×</button>`;
      rec.panel.hidden = false;
      $(".rec-x", rec.panel).onclick = () => { rec.panel.hidden = true; tts.stop(); };
    },
    async start(text) {
      if (rec.busy) return; rec.busy = true; tts.stop();
      let stream;
      try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
      catch (e) { rec.busy = false; rec.show(text, `<p>Mikrofon açılamadı. Tarayıcı izin isterse <b>İzin ver</b>'e dokun, sonra tekrar dene.</p>`); return; }
      const parts = [], mr = new MediaRecorder(stream), sure = Math.min(6, 2 + Math.ceil(text.split(/\s+/).length * .5));
      mr.ondataavailable = e => e.data.size && parts.push(e.data);
      let kalan = sure;
      rec.show(text, `<p class="rec-live"><span class="dot"></span>Şimdi söyle… <b id="recSay">${kalan}</b></p>`);
      const tick = setInterval(() => { kalan--; const el = $("#recSay"); if (el) el.textContent = Math.max(kalan, 0); }, 1000);
      mr.onstop = () => {
        clearInterval(tick); stream.getTracks().forEach(t => t.stop()); rec.busy = false;
        if (rec.url) URL.revokeObjectURL(rec.url);
        rec.url = URL.createObjectURL(new Blob(parts, { type: mr.mimeType || "audio/webm" }));
        rec.show(text, `<p>Önce kendi sesini, sonra doğrusunu dinle. Benziyor mu?</p>
          <div class="row"><button class="btn" id="recMe">${ICON.ses}Benim sesim</button><button class="btn" id="recOk">${ICON.ses}Doğrusu</button><button class="btn ghost" id="recAgain">${ICON.mik}Tekrar söyle</button></div>`);
        const me = new Audio(rec.url);
        $("#recMe").onclick = () => { tts.stop(); me.currentTime = 0; me.play(); };
        $("#recOk").onclick = () => { me.pause(); tts.sayEn(text); };
        $("#recAgain").onclick = () => { me.pause(); rec.start(text); };
        me.onended = () => { if (!rec.panel.hidden && !me.dataset.done) { me.dataset.done = 1; setTimeout(() => tts.sayEn(text), 300); } };
        me.play().catch(() => {});
      };
      mr.start(); setTimeout(() => mr.state !== "inactive" && mr.stop(), sure * 1000);
    }
  };
  document.addEventListener("click", e => { const b = e.target.closest("[data-rec]"); if (b) { e.stopPropagation(); rec.start(b.dataset.rec); } }, true);

  // ---------- Kelime Duvarı (konu sonu) / Kelime Defterim (bütün ders) ----------
  // Kutuya dokun: kart döner, anlamı, örnek cümlesi, dinleme ve kayıt düğmeleri görünür.
  function renderWall(box, words, opts = {}) {
    const durum = en => { const e = srs.get(en); return !e ? "" : e.z ? "z" : e.k >= 2 ? "b" : ""; };
    let filtre = opts.filtre || "hepsi";
    const draw = () => {
      const list = words.filter(w => filtre === "hepsi" || (filtre === "zor" ? durum(w.en) === "z" : durum(w.en) !== "b"));
      const nB = words.filter(w => durum(w.en) === "b").length, nZ = words.filter(w => durum(w.en) === "z").length;
      box.innerHTML = `<div class="wall-bar"><span class="wall-say"><b>${words.length}</b> kelime · <b class="okc">${nB}</b> biliyorum · <b class="zc">${nZ}</b> tekrar edilecek</span>
          <div class="wall-filters">${[["hepsi", "Hepsi"], ["ogren", "Öğreneceklerim"], ["zor", "Zorlandıklarım"]].map(([k, n]) => `<button class="subtab" data-f="${k}" aria-pressed="${k === filtre}">${n}</button>`).join("")}</div>
          <button class="btn ghost" data-print>${ICON.yazdir}Afişi yazdır</button>${opts.kartlar ? kartlarBtn(opts.kartlar) : ""}</div>
        ${list.length ? `<div class="wall">${list.map(w => `<div class="wtile ${durum(w.en)}" data-w="${esc(w.en)}">
          <button class="wface" aria-label="${esc(w.en)} kartını çevir">${wordPic(w)}<span class="wen" lang="en">${esc(w.en)}</span>${opts.konuAdi && w.konuAd ? `<span class="wkonu">${esc(w.konuAd)}</span>` : ""}</button>
          <div class="wback"><div class="wtr">${esc(w.tr)}</div>
            ${w.ornek ? `<div class="wex" lang="en">${esc(w.ornek)}</div>` : ""}
            <div class="wbtns">${enBtns(w.en)}${recBtn(w.en)}</div>
            <div class="wmark"><button class="mk ok" data-bil>✓ Biliyorum</button><button class="mk z" data-tek>↻ Tekrar et</button></div></div></div>`).join("")}</div>`
        : `<p class="game-msg">${filtre === "zor" ? "Zorlandığın kelime yok. Harika!" : "Bu listede kelime kalmadı. Hepsini biliyorsun!"}</p>`}`;
    };
    box.onclick = e => {
      const f = e.target.closest("[data-f]"); if (f) { filtre = f.dataset.f; draw(); return; }
      if (e.target.closest("[data-print]")) { printPoster(opts.baslik || "Kelime Afişi", words); return; }
      const t = e.target.closest(".wtile"); if (!t) return;
      const en = t.dataset.w;
      if (e.target.closest("[data-bil]")) { srs.biliyorum(en); draw(); return; }
      if (e.target.closest("[data-tek]")) { srs.tekrarEt(en); draw(); return; }
      if (e.target.closest(".wface")) { const open = t.classList.toggle("open"); if (open) tts.sayEn(en); }
    };
    draw();
  }

  // ---------- Ünite kelime kartları (PDF) ----------
  // ders.json'da ünitenin "kartlar" alanı (ör. "kartlar/unite1.pdf"): kesip katlanan kelime kartları, önceden üretilmiş PDF.
  function kartlarOf(id) { const t = allTopics().find(k => k.id === id); return t ? S.ders.uniteler[t.ui].kartlar || "" : ""; }
  const kartlarBtn = url => `<a class="btn ghost" href="${esc(url)}" target="_blank" rel="noopener">${ICON.yazdir}Kelime kartları (PDF)</a>`;

  // ---------- Yazdırılabilir afiş (A4; tarayıcıda "PDF olarak kaydet" ile PDF olur) ----------
  function printPoster(baslik, words) {
    let area = $("#printArea"); if (!area) { area = document.createElement("div"); area.id = "printArea"; document.body.appendChild(area); }
    area.innerHTML = `<h1>${esc(baslik)}</h1><p class="psub">${esc(S.ders.ders)} · ${esc(S.ders.sinif)} — Ela'nın Ders Defteri</p>
      <div class="pgrid">${words.map(w => `<div class="pcell">${wordPic(w)}<div><b lang="en">${esc(w.en)}</b><span>${esc(w.tr)}</span>${w.ornek ? `<i lang="en">${esc(w.ornek)}</i>` : ""}</div></div>`).join("")}</div>`;
    document.body.classList.add("printing");
    const bitti = () => { document.body.classList.remove("printing"); removeEventListener("afterprint", bitti); };
    addEventListener("afterprint", bitti);
    setTimeout(() => window.print(), 50);
  }

  async function openDefter() {
    tts.stop(); S.data = null; S.konu = null; renderNav();
    $("#content").innerHTML = `<div class="notice">Kelimeler yükleniyor…</div>`;
    const map = await loadAll(), words = [...map.values()];
    srs.add(words.filter(w => store.get(key("acildi:" + w.konu), false)));
    $("#content").innerHTML = `<section class="konu-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">${words.length} kelime</span></div>
      <h2>Kelime Defterim</h2><p class="ek">Bütün konulardaki kelimeler burada. Kutuya dokun: kart döner, kelimeyi dinlersin. Biliyorsan ✓, zorlanıyorsan ↻ işaretle; ↻ işaretlediklerin Günün Tekrarı'nda öne gelir.</p></section>
      <div class="panel" id="wallPanel"></div>`;
    renderWall($("#wallPanel"), words, { baslik: `${S.ders.ders} — Kelime Defterim`, konuAdi: true });
  }

  // ---------- Günün Tekrarı ----------
  // Bugün sırası gelen kelimeler (en çok 8). Soru türleri sırayla değişir: dinle-bul, Türkçe→İngilizce, İngilizce→Türkçe.
  async function openGunluk(ekstra) {
    tts.stop(); S.data = null; S.konu = null; renderNav();
    const c = $("#content"); c.innerHTML = `<div class="notice">Kelimeler yükleniyor…</div>`;
    const map = await loadAll();
    srs.add([...map.values()].filter(w => store.get(key("acildi:" + w.konu), false)));
    let list = srs.due().filter(en => map.has(en)).slice(0, 8);
    if (ekstra) list = shuffle([...map.keys()].filter(en => srs.get(en))).slice(0, 5);
    const head = `<section class="konu-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">${gun().split("-").reverse().join(".")}</span></div><h2>Günün Tekrarı</h2></section>`;
    if (!list.length) {
      const hepsi = Object.keys(srs.all()).length;
      c.innerHTML = head + `<div class="stage"><h3>${hepsi ? "Bugünlük tekrar yok!" : "Henüz kelimen yok"}</h3>
        ${robotDer(`${hepsi ? "Bugün sırası gelen kelime kalmadı. Kelimeler 1, 3, 7 ve 14 gün arayla geri gelir; böyle tekrar etmek akılda kalmasını sağlar." : "Bir konu açıp öğrendiğinde kelimeleri ertesi gün burada tekrar edeceksin."}`)}
        ${hepsi ? `<div class="row"><button class="btn primary" id="gEkstra">Yine de 5 kelime çalış</button></div>` : ""}</div>`;
      const b = $("#gEkstra"); if (b) b.onclick = () => openGunluk(true);
      return;
    }
    const all = [...map.values()];
    let i = 0, ilk = 0;
    const draw = () => {
      if (i >= list.length) {
        const yarin = Object.values(srs.all()).filter(e => e.n <= gun(1)).length, kalan = srs.due().filter(en => map.has(en)).length;
        c.innerHTML = head + `<div class="stage game-end"><div class="stars">${"★".repeat(ilk)}${"☆".repeat(list.length - ilk)}</div>
          <h3>Bugünkü tekrar bitti!</h3>${robotDer(`${list.length} kelimenin ${ilk} tanesini ilk denemede bildin. Her gün biraz tekrar, kelimeleri kalıcı yapar.`)}
          <p class="ek">${kalan ? `Bugün ${kalan} kelime daha var. İstersen mola verip sonra devam et.` : `Yarın ${yarin} kelime seni bekliyor.`}</p>
          <div class="row" style="justify-content:center">${kalan ? `<button class="btn primary" data-tur>Bir tur daha</button>` : ""}<a class="btn" href="defter" data-defter>Kelime Defterim</a></div></div>`;
        const tb = $("[data-tur]", c); if (tb) tb.onclick = () => openGunluk();
        $("[data-defter]", c).onclick = e => { e.preventDefault(); location.hash = "defter"; };
        return;
      }
      const w = map.get(list[i]), tip = (!tts.en && i % 3 === 0) ? 1 : i % 3;
      const yan = shuffle(all.filter(x => x.en !== w.en)).slice(0, 2), sec = shuffle([w, ...yan]);
      const soru = tip === 0 ? `<p class="big">Dinle ve doğru kelimeyi seç.</p><div class="listen-play"><button class="say-en big" data-say-en="${esc(w.en)}">${ICON.ses}<span>Dinle</span></button><button class="say-en slow" data-say-en="${esc(w.en)}" data-slow>${ICON.yavas}<span>Yavaş</span></button></div>`
        : tip === 1 ? `<div class="spell-q">${wordPic(w)}<div><p class="ek" style="margin:0">Bunun İngilizcesi hangisi?</p><div class="bigk">${esc(w.tr)}</div></div></div>`
        : `<div class="spell-q">${wordPic(w)}<div><p class="ek" style="margin:0">Bu kelime ne demek?</p><div class="bigk" lang="en">${esc(w.en)}</div>${enBtns(w.en)}</div></div>`;
      const yazi = x => tip === 2 ? esc(x.tr) : `<span lang="en">${esc(x.en)}</span>`;
      c.innerHTML = head + `<div class="stage"><div class="progress"><span>Kelime ${i + 1} / ${list.length}</span><div class="bar"><i style="width:${(i + 1) / list.length * 100}%"></i></div></div>
        ${soru}<div class="listen-opts">${sec.map(x => `<button class="mitem gopt" data-a="${esc(x.en)}">${yazi(x)}</button>`).join("")}</div><p class="game-msg" id="gmsg"></p></div>`;
      if (tip === 0) tts.sayEn(w.en);
      let deneme = 0;
      c.onclick = e => {
        const b = e.target.closest(".gopt"); if (!b || b.disabled) return;
        if (b.dataset.a === w.en) {
          b.classList.add("done"); $$(".gopt", c).forEach(x => x.disabled = true);
          if (deneme === 0) ilk++; srs.grade(w.en, deneme === 0);
          $("#gmsg", c).innerHTML = `${deneme === 0 ? "Doğru! İyi hatırladın." : "Doğru! İkinci denemede buldun."} <b lang="en">${esc(w.en)}</b> = ${esc(w.tr)}`;
          tts.sayEn(w.en); setTimeout(() => { i++; draw(); }, 1500);
        } else {
          deneme++; oyunHata(c, "gunluk"); b.disabled = true; b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400);
          if (deneme >= 2) {
            srs.grade(w.en, false); $$(".gopt", c).forEach(x => { x.disabled = true; if (x.dataset.a === w.en) x.classList.add("done"); });
            $("#gmsg", c).innerHTML = `Doğrusu: <b lang="en">${esc(w.en)}</b> = ${esc(w.tr)}. Bu kelime yarın yine gelecek.`;
            tts.sayEn(w.en, true); setTimeout(() => { i++; draw(); }, 2400);
          } else $("#gmsg", c).textContent = tip === 0 ? "Bu değil. Bir daha dinle." : "Bu değil. Resme bakıp tekrar düşün.";
        }
      };
    };
    draw();
  }

  // ---------- Cümle Kur: kelimelere dokunarak (ya da sürükleyerek) cümle kurma ----------
  function gameSentence(box) {
    const tur = shuffle(S.data.cumleler).slice(0, 5);
    let i = 0, temiz = 0;
    const draw = () => {
      if (i >= tur.length) {
        box.innerHTML = `<div class="game-end"><div class="stars">${"★".repeat(temiz)}${"☆".repeat(tur.length - temiz)}</div>
          <p class="game-msg">${tur.length} cümle kurdun, ${temiz} tanesini ilk denemede doğru kurdun. Pes etmedin!</p><button class="btn primary" id="cagain">Yeni tur</button></div>`;
        $("#cagain", box).onclick = () => gameSentence(box); return;
      }
      const c = tur[i], hedef = c.en.split(/\s+/);
      let pool = shuffle(hedef.map((t, j) => ({ t, j })));
      if (pool.length > 1 && pool.every((p, j) => p.t === hedef[j])) pool.reverse();
      const placed = [], kilit = []; let hata = 0;
      box.innerHTML = `${robotDer(`Cümle ${i + 1} / ${tur.length}. Kelimelere sırayla dokun ya da sürükle. Yanlış yere koyduğuna dokunursan geri gelir.`, "kucuk")}
        <div class="cumle-tr">${rx(c.tr)}</div>
        <div class="cumle-hat" id="hat" lang="en"></div>
        <div class="cumle-havuz" id="havuz" lang="en"></div>
        <div class="row"><button class="btn" id="cDinle" hidden>${ICON.ses}İpucu: dinle</button></div>
        <p class="game-msg" id="cmsg"></p>`;
      const hat = $("#hat", box), havuz = $("#havuz", box);
      const ciz = () => {
        hat.innerHTML = placed.length ? placed.map((p, n) => `<button class="tok${kilit[n] ? " ok" : ""}" data-h="${n}" draggable="${!kilit[n]}">${esc(p.t)}</button>`).join("") : `<span class="hat-bos">Cümle burada oluşacak</span>`;
        havuz.innerHTML = pool.map((p, n) => `<button class="tok" data-p="${n}" draggable="true">${esc(p.t)}</button>`).join("");
      };
      const kontrol = () => {
        if (pool.length) return;
        const dogru = placed.every((p, n) => p.t === hedef[n]);
        if (dogru) {
          placed.forEach((p, n) => kilit[n] = true); ciz();
          if (!hata) temiz++;
          $("#cmsg", box).textContent = hata ? "Doğru! Denemeye devam ettin ve buldun." : "Harika! İlk denemede doğru kurdun.";
          tts.sayEn(c.en); setTimeout(() => { i++; draw(); }, 2200); return;
        }
        hata++;
        placed.forEach((p, n) => { kilit[n] = p.t === hedef[n] && placed.slice(0, n).every((q, m) => q.t === hedef[m]); });
        ciz(); $$(".tok:not(.ok)", hat).forEach(t => t.classList.add("bad"));
        $("#cmsg", box).textContent = hata >= 3 ? "Doğru cümle aşağıda. Dinle ve bir sonrakine geç." : "Yeşil kelimeler doğru yerde. Diğerleri havuza dönüyor, tekrar dene.";
        $("#cDinle", box).hidden = false;
        setTimeout(() => {
          if (hata >= 3) {
            placed.length = 0; hedef.forEach(t => placed.push({ t })); hedef.forEach((t, n) => kilit[n] = true); pool = []; ciz();
            tts.sayEn(c.en); const n = document.createElement("button"); n.className = "btn primary"; n.textContent = "Sonraki cümle"; n.onclick = () => { i++; draw(); }; $("#cmsg", box).after(n); return;
          }
          for (let n = placed.length - 1; n >= 0; n--) if (!kilit[n]) pool.push(...placed.splice(n, 1));
          ciz();
        }, 1100);
      };
      const koy = n => { const p = pool.splice(n, 1)[0]; if (p) { placed.push(p); ciz(); kontrol(); } };
      const geri = n => { if (kilit[n]) return; const p = placed.splice(n, 1)[0]; kilit.splice(n, 1); pool.push(p); ciz(); };
      box.onclick = e => {
        const p = e.target.closest("[data-p]"); if (p) return koy(+p.dataset.p);
        const h = e.target.closest("[data-h]"); if (h) return geri(+h.dataset.h);
        if (e.target.closest("#cDinle")) tts.sayEn(c.en);
      };
      // Sürükle-bırak (fare): havuzdan hatta, hattan havuza
      box.ondragstart = e => { const t = e.target.closest(".tok"); if (!t) return; e.dataTransfer.setData("text/plain", t.dataset.p !== undefined ? "p" + t.dataset.p : "h" + t.dataset.h); };
      [hat, havuz].forEach(z => { z.ondragover = e => { e.preventDefault(); z.classList.add("over"); }; z.ondragleave = () => z.classList.remove("over"); });
      hat.ondrop = e => { e.preventDefault(); hat.classList.remove("over"); const v = e.dataTransfer.getData("text/plain"); if (v[0] === "p") koy(+v.slice(1)); };
      havuz.ondrop = e => { e.preventDefault(); havuz.classList.remove("over"); const v = e.dataTransfer.getData("text/plain"); if (v[0] === "h") geri(+v.slice(1)); };
      ciz();
    };
    draw();
  }

  // ---------- Resim Eşleştir (somut kelimeli konular: "resimEslestir": true) ----------
  function gamePicture(box) {
    const ks = shuffle(S.data.kavramlar).slice(0, 6), left = shuffle(ks.map((k, i) => i)), right = shuffle(ks.map((k, i) => i));
    let sel = null, done = 0, ilk = 0, yanlis = new Set();
    box.innerHTML = `${robotDer(`Bir resme dokun, sonra ona uyan İngilizce kelimeye dokun.`, "kucuk")}
      <div class="pmatch"><div class="pics">${left.map(i => `<button class="pic" data-l="${i}" aria-label="Resim ${i + 1}">${ks[i].svg}</button>`).join("")}</div>
      <div class="col">${right.map(i => `<button class="mitem" data-r="${i}" lang="en">${esc(ks[i].ad)}</button>`).join("")}</div></div><p class="game-msg" id="pmsg"></p>`;
    box.onclick = e => {
      const l = e.target.closest("[data-l]"), r = e.target.closest("[data-r]");
      if (l && !l.classList.contains("done")) { $$("[data-l]", box).forEach(x => x.classList.remove("sel")); l.classList.add("sel"); sel = +l.dataset.l; }
      if (r && !r.classList.contains("done")) {
        if (sel === null) { $("#pmsg", box).textContent = "Önce bir resme dokun."; return; }
        if (+r.dataset.r === sel) {
          r.classList.add("done"); const lb = $(`[data-l="${sel}"]`, box); lb.classList.remove("sel"); lb.classList.add("done");
          if (!yanlis.has(sel)) ilk++; tts.sayEn(ks[sel].ad); sel = null; done++;
          $("#pmsg", box).textContent = done === ks.length ? `Hepsini eşleştirdin! ${ilk} tanesini ilk denemede buldun.` : "Doğru!";
          if (done === ks.length) { const b = document.createElement("button"); b.className = "btn"; b.textContent = "Yeniden oyna"; b.onclick = () => gamePicture(box); box.appendChild(b); }
        } else { yanlis.add(sel); oyunHata(box, "resim"); r.classList.add("shake"); setTimeout(() => r.classList.remove("shake"), 400); $("#pmsg", box).textContent = "Bu resim o kelime değil. Tekrar dene."; }
      }
    };
  }

  // ---------- Oku ve Dinle: kitaptaki okuma metni, cümle cümle sesli ve vurgulu ----------
  // Okuma metni: isteğe bağlı "bolumler" (uzun metin parçalara bölünür) ve "sozluk" (zor kelimeye dokununca Türkçesi).
  // Eski biçim (okuma.cumleler + okuma.sorular) tek bölüm olarak çalışır.
  const reEsc = x => x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  function glossify(text, sozluk) {
    const keys = Object.keys(sozluk || {}).sort((a, b) => b.length - a.length);
    if (!keys.length) return esc(text);
    const map = {}; keys.forEach(k => map[lower(k)] = sozluk[k]);
    const re = new RegExp(`\\b(${keys.map(k => reEsc(esc(k))).join("|")})\\b`, "gi");
    return esc(text).replace(re, m => `<span class="gl" role="button" tabindex="0" data-tr="${esc(map[lower(m)] || "")}">${m}</span>`);
  }
  function renderOkuma(root) {
    const o = S.data.okuma;
    const bolumler = o.bolumler && o.bolumler.length ? o.bolumler : [{ cumleler: o.cumleler, sorular: o.sorular }];
    let bi = Math.min(store.get(key("okuma:" + S.konu), 0), bolumler.length - 1), yavas = false, tr = false, calan = -1, zaman = null;
    const ciz = () => {
      const bl = bolumler[bi], cs = bl.cumleler, qs = bl.sorular || [];
      root.innerHTML = `<div class="stage"><div class="kicker">Oku ve Dinle · ${esc(o.sayfa || "")}</div><h3 lang="en">${esc(o.baslik || "Reading")}</h3>
        ${bolumler.length > 1 ? `<div class="subtabs okuma-bol">${bolumler.map((x, n) => `<button class="subtab" data-b="${n}" aria-pressed="${n === bi}">Bölüm ${n + 1}${x.baslik ? ` · ${esc(x.baslik)}` : ""}</button>`).join("")}</div>` : ""}
        ${robotDer(`Bir cümleye dokun, o cümle okunur. "Baştan oku" bu bölümü okur ve okunan cümle renklenir.${o.sozluk ? " Altı noktalı kelimeye dokunursan Türkçesi çıkar." : ""} Önce Türkçesine bakmadan anlamaya çalış.`, "kucuk")}
        <div class="row okuma-ctl"><button class="btn primary" id="oPlay">${ICON.ses}Baştan oku</button><button class="btn" id="oStop">Durdur</button>
          <button class="btn ghost" id="oSlow" aria-pressed="${yavas}">${ICON.yavas}Yavaş</button><button class="btn ghost" id="oTr" aria-pressed="${tr}">Türkçesini göster</button></div>
        <div class="okuma${tr ? " show-tr" : ""}" lang="en">${cs.map((c, n) => `<p class="oc" data-i="${n}"><span class="oen">${glossify(c.en, o.sozluk)}</span><span class="otr" lang="tr">${rx(c.tr)}</span></p>`).join("")}</div>
        ${bi < bolumler.length - 1 ? `<div class="row"><button class="btn" id="oNext">Bölüm ${bi + 2}'ye geç</button></div>` : ""}</div>
        ${qs.length ? `<div class="stage"><div class="kicker">${bolumler.length > 1 ? `Bölüm ${bi + 1}: ` : ""}Metni anladın mı?</div><div class="tests">${qs.map((q, n) => `<div class="card-q" data-q="${n}">${questionHTML(q, n + 1)}</div>`).join("")}</div></div>` : ""}`;
      const isaretle = n => $$(".oc", root).forEach((p, j) => p.classList.toggle("now", j === n));
      const dur = () => { calan = -1; clearTimeout(zaman); tts.stop(); isaretle(-1); };
      const oku = (n, devam) => {
        if (!tts.en || n >= cs.length) { dur(); return; }
        calan = n; isaretle(n);
        const txt = cs[n].en;
        let gitti = false;
        const sonraki = () => { if (gitti || calan !== n) return; gitti = true; clearTimeout(zaman); if (devam) setTimeout(() => calan === n && oku(n + 1, true), 350); else isaretle(-1); };
        sesBaslat(() => { if (calan === n) tts.utter(txt, tts.en, yavas ? .6 : .85).onend = sonraki; });
        zaman = setTimeout(sonraki, (txt.split(/\s+/).length * 520 + 1200) / (yavas ? .6 : .85)); // bazı seslerde onend gelmeyebilir
      };
      const git = n => { dur(); bi = n; store.set(key("okuma:" + S.konu), n); ciz(); };
      $("#oPlay", root).onclick = () => oku(0, true);
      $("#oStop", root).onclick = dur;
      $("#oSlow", root).onclick = e => { yavas = !yavas; e.currentTarget.setAttribute("aria-pressed", yavas); };
      $("#oTr", root).onclick = e => { tr = !tr; e.currentTarget.setAttribute("aria-pressed", tr); root.querySelector(".okuma").classList.toggle("show-tr", tr); };
      $$(".okuma-bol .subtab", root).forEach(x => x.onclick = () => git(+x.dataset.b));
      const nx = $("#oNext", root); if (nx) nx.onclick = () => { git(bi + 1); root.scrollIntoView({ behavior: "smooth", block: "start" }); };
      $(".okuma", root).onclick = e => {
        const g = e.target.closest(".gl");
        if (g) { const ac = !g.classList.contains("open"); $$(".gl.open", root).forEach(x => x.classList.remove("open")); if (ac) { g.classList.add("open"); tts.sayEn(g.textContent); } return; }
        if (e.target.closest(".en")) return;
        const p = e.target.closest(".oc"); if (p) { p.classList.add("peek"); oku(+p.dataset.i, false); }
      };
      $$(".card-q", root).forEach(el => wireQuestion($(".q", el), qs[+el.dataset.q], {}));
      if (!tts.en) $(".okuma-ctl", root).insertAdjacentHTML("afterend", `<p class="game-msg">Bu cihazda İngilizce ses bulunamadı; metni okuyabilirsin ama dinleyemezsin.</p>`);
    };
    ciz();
  }

  // ---------- Formül şeridi (dilbilgisi kalıbı renkli bloklarla) ----------
  // kavram.formul = [[{t, r, alt?}, …], …] — her iç dizi bir satır. r (rol): ozne, yard, fiil, ek, kelime, sonuc, olumsuz, diger.
  // Bloklar arasında "+", "sonuc" bloğundan önce "=" yazılır.
  function formulHTML(f) {
    if (!f || !f.length) return "";
    return `<div class="formul" aria-label="Kalıp">${f.map(row => `<div class="frow">${row.map((b, n) =>
      `${n ? `<span class="fop">${b.r === "sonuc" ? "=" : "+"}</span>` : ""}<span class="fblok fr-${esc(b.r || "diger")}"><b lang="en">${esc(b.t)}</b>${b.alt ? `<small>${esc(b.alt)}</small>` : ""}</span>`).join("")}</div>`).join("")}</div>`;
  }

  // =================================================================
  // ---------- Matematik modülü (yalnızca konu dosyasında ilgili alan varsa çalışır) ----------
  // sayiDogrusu: sayı doğrusu çizimi · nokta / cevap: sayı doğrusunda seçme ve tuş takımıyla yazma soruları
  // cozum / sende: adım adım çözüm ve boşluklu "sıra sende" örneği · hazirlik: konu başı "Hazır mısın?" kontrolü
  // =================================================================
  const sayiYaz = (v, isaretli) => { const n = Number(v), t = Number.isInteger(n) ? String(Math.abs(n)) : String(Math.abs(n)).replace(".", ","); return n < 0 ? "−" + t : n > 0 && isaretli ? "+" + t : t; };
  // Kesirli yazımı sayıya çevirir: 2,5 · "-13/5" · "9/-3" · "−2 3/5" (tam sayılı kesir; eksi bütüne aittir)
  const kesirSayi = v => {
    if (typeof v === "number") return v;
    const s = String(v).trim().replace(/[−–]/g, "-").replace(",", ".");
    const m = s.match(/^(-?)(?:(\d+)\s+)?(-?\d+)\/(-?\d+)$/);
    if (!m) return s === "" || s === "-" ? NaN : Number(s);
    if (+m[4] === 0) return NaN;
    return (m[1] ? -1 : 1) * ((m[2] ? +m[2] : 0) + (+m[3]) / (+m[4]));
  };
  const ayniSayi = (a, b) => { const x = kesirSayi(a), y = kesirSayi(b); return isFinite(x) && isFinite(y) && Math.abs(x - y) < 1e-6; };
  // Ara çizgideki noktayı tam sayılı kesir olarak yazar: -2.6 (bolme 5) → "−2 3/5"
  const kesirYaz = (v, bol) => { const a = Math.abs(v), t = Math.floor(a + 1e-9), p = Math.round((a - t) * bol);
    return p === 0 || p === bol ? sayiYaz(Math.round(v)) : `${v < 0 ? "−" : ""}${t ? t + " " : ""}${p}/${bol}`; };
  let sdSay = 0;
  // c: {min, max, dikey, bolme, isaretli, sifirEtiketi, isaretler:[{x, etiket, renk}], oklar:[{bas, son, etiket, renk}], gizle:[sayı]}
  // bolme > 1 (yatay): ara çizgiler çizilir; seçme sorusunda ara çizgilere de dokunulur (nokta: -2.6 ya da "-13/5").
  function sdHTML(c, pick) {
    const min = c.min ?? -5, max = c.max ?? 5, n = Math.max(1, max - min), dikey = !!c.dikey, bol = c.bolme || 1;
    const is = c.isaretler || [], ok = c.oklar || [], gizle = new Set(c.gizle || []), id = "sd" + (++sdSay);
    const renk = r => r || "#ff7a33";
    const defs = `<defs>${ok.map((o, i) => `<marker id="${id}m${i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${esc(renk(o.renk))}"/></marker>`).join("")}</defs>`;
    const cls = v => v < 0 ? "sd-neg" : v > 0 ? "sd-pos" : "sd-0";
    const tam = []; for (let v = min; v <= max; v++) tam.push(v);
    if (!dikey) {
      const dar = window.innerWidth < 640, U0 = dar ? Math.max(27, Math.min(44, 340 / n)) : Math.max(30, Math.min(58, 640 / n)), pad = dar ? 22 : 26;  // telefonda yazılar küçülmesin
      const U = bol > 1 ? Math.max(U0, Math.min((dar ? 340 : 640) / n, bol * (dar ? 26 : 40))) : U0;  // ara çizgiler parmakla seçilebilecek kadar aralıklı
      const archMax = ok.reduce((m, o) => Math.max(m, Math.min(52, 16 + Math.abs(o.son - o.bas) * U * .22)), 0);
      const Ly = (ok.length ? archMax + 22 : 0) + (is.some(p => p.etiket) ? 30 : 14), W = n * U + pad * 2, H = Ly + (c.sifirEtiketi ? 52 : 36);
      const X = v => pad + (v - min) * U;
      let g = `<line x1="${pad - 16}" y1="${Ly}" x2="${W - pad + 16}" y2="${Ly}" class="sd-line"/><path d="M${pad - 22} ${Ly}l9-5v10z M${W - pad + 22} ${Ly}l-9-5v10z" class="sd-uc"/>`;
      if (bol > 1) for (let v = min; v < max; v++) for (let k = 1; k < bol; k++) g += `<line x1="${X(v + k / bol)}" y1="${Ly - 4}" x2="${X(v + k / bol)}" y2="${Ly + 4}" class="sd-tick"/>`;
      tam.forEach(v => { g += `<line x1="${X(v)}" y1="${Ly - 8}" x2="${X(v)}" y2="${Ly + 8}" class="sd-tick${v === 0 ? " sd-tick0" : ""}"/>`;
        if (!gizle.has(v)) g += `<text x="${X(v)}" y="${Ly + 27}" text-anchor="middle" class="sd-num ${cls(v)}">${sayiYaz(v, c.isaretli)}</text>`; });
      if (c.sifirEtiketi && min <= 0 && max >= 0) g += `<text x="${X(0)}" y="${Ly + 45}" text-anchor="middle" class="sd-lbl">${esc(c.sifirEtiketi)}</text>`;
      ok.forEach((o, i) => { const a = X(o.bas), b = X(o.son), h = Math.min(52, 16 + Math.abs(o.son - o.bas) * U * .22), m = (a + b) / 2;
        g += `<path d="M${a} ${Ly - 9} Q${m} ${Ly - 9 - h * 2} ${b} ${Ly - 9}" fill="none" stroke="${esc(renk(o.renk))}" stroke-width="3" stroke-linecap="round" marker-end="url(#${id}m${i})"/>`;
        if (o.etiket) g += `<text x="${m}" y="${Ly - 13 - h}" text-anchor="middle" class="sd-ok" fill="${esc(renk(o.renk))}">${esc(o.etiket)}</text>`; });
      is.forEach(p => { g += `<circle cx="${X(p.x)}" cy="${Ly}" r="7.5" fill="${esc(renk(p.renk))}" class="sd-pt"/>`;
        if (p.etiket) g += `<text x="${X(p.x)}" y="${Ly - 15}" text-anchor="middle" class="sd-ptl" fill="${esc(renk(p.renk))}">${esc(p.etiket)}</text>`; });
      if (pick) tam.forEach(v => { for (let k = 0; k < bol && (k === 0 || v < max); k++) {
        const x = +(v + k / bol).toFixed(6), w = U / bol;
        g += `<g class="sd-hit" data-x="${x}" role="button" tabindex="0" aria-label="${k ? kesirYaz(x, bol) : sayiYaz(v)}"><rect x="${X(x) - w / 2}" y="0" width="${w}" height="${H}" fill="transparent"/><circle cx="${X(x)}" cy="${Ly}" r="${k ? 8 : 12}" class="sd-ring"/></g>`; } });
      return `<svg class="sd" viewBox="0 0 ${W} ${H}" style="max-width:${Math.round(W * 1.15)}px" role="img" aria-label="Sayı doğrusu">${defs}${g}</svg>`;
    }
    // Dikey sayı doğrusu: pozitifler yukarıda (deniz seviyesi, termometre, asansör)
    const U = c.birim || 30, pad = 18, Lx = 58, uzun = Math.max(0, ...is.map(p => String(p.etiket || "").length), String(c.sifirEtiketi || "").length), W = Math.max(200, Lx + 30 + uzun * 9.5 + (ok.length ? 70 : 0)), H = n * U + pad * 2;
    const Y = v => pad + (max - v) * U;
    let g = `<line x1="${Lx}" y1="${pad - 12}" x2="${Lx}" y2="${H - pad + 12}" class="sd-line"/><path d="M${Lx} ${pad - 18}l-5 9h10z M${Lx} ${H - pad + 18}l-5-9h10z" class="sd-uc"/>`;
    if (c.sifirEtiketi && min <= 0 && max >= 0) g += `<line x1="${Lx}" y1="${Y(0)}" x2="${W - 4}" y2="${Y(0)}" class="sd-sifir"/><text x="${W - 6}" y="${Y(0) - 6}" class="sd-lbl" text-anchor="end">${esc(c.sifirEtiketi)}</text>`;
    tam.forEach(v => { g += `<line x1="${Lx - 8}" y1="${Y(v)}" x2="${Lx + 8}" y2="${Y(v)}" class="sd-tick${v === 0 ? " sd-tick0" : ""}"/>`;
      if (!gizle.has(v)) g += `<text x="${Lx - 14}" y="${Y(v) + 6}" class="sd-num ${cls(v)}" text-anchor="end">${sayiYaz(v, c.isaretli)}</text>`; });
    ok.forEach((o, i) => { const a = Y(o.bas), b = Y(o.son), h = Math.min(46, 14 + Math.abs(o.son - o.bas) * U * .2), m = (a + b) / 2;
      g += `<path d="M${Lx + 10} ${a} Q${Lx + 10 + h * 2} ${m} ${Lx + 10} ${b}" fill="none" stroke="${esc(renk(o.renk))}" stroke-width="3" stroke-linecap="round" marker-end="url(#${id}m${i})"/>`;
      if (o.etiket) g += `<text x="${Lx + 18 + h}" y="${m + 5}" class="sd-ok" text-anchor="start" fill="${esc(renk(o.renk))}">${esc(o.etiket)}</text>`; });
    is.forEach(p => { g += `<circle cx="${Lx}" cy="${Y(p.x)}" r="7.5" fill="${esc(renk(p.renk))}" class="sd-pt"/>`;
      if (p.etiket) g += `<text x="${Lx + 16}" y="${Y(p.x) + 6}" class="sd-ptl" text-anchor="start" fill="${esc(renk(p.renk))}">${esc(p.etiket)}</text>`; });
    if (pick) tam.forEach(v => { g += `<g class="sd-hit" data-x="${v}" role="button" tabindex="0" aria-label="${sayiYaz(v)}"><rect x="0" y="${Y(v) - U / 2}" width="${W}" height="${U}" fill="transparent"/><circle cx="${Lx}" cy="${Y(v)}" r="11" class="sd-ring"/></g>`; });
    return `<svg class="sd sd-dikey" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="width:${W}px;max-width:100%" role="img" aria-label="Dikey sayı doğrusu">${defs}${g}</svg>`;
  }

  // Tuş takımı: tablette klavye açılmadan, büyük tuşlarla sayı yazma (eksi işareti ve virgül dahil)
  function keypadHTML(o) {
    const t = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "−", "0", o.kesir ? "/" : ","];  // kesir: true → virgül yerine kesir çizgisi
    return `<div class="kp"><div class="kp-ekran" tabindex="0" role="textbox" aria-label="Cevabın">${o.onEk ? `<span class="kp-ek">${esc(o.onEk)}</span>` : ""}<span class="kp-txt"></span><span class="kp-imlec"></span>${o.birim ? `<span class="kp-ek">${esc(o.birim)}</span>` : ""}</div>
      <div class="kp-tus">${t.map(k => `<button class="kp-k${k === "−" ? " kp-eksi" : ""}" data-k="${k}">${k}</button>`).join("")}
      <button class="kp-k kp-sil" data-k="sil" aria-label="Sil">⌫</button><button class="btn primary kp-ok" data-k="ok">Kontrol et</button></div></div>`;
  }
  const normSayi = s => String(s).replace(/\s/g, "").replace(/[−–]/g, "-").replace(/\./g, ",").replace(/^\+/, "").replace(/^-0$/, "0");

  function wireMathQuestion(el, o, opts, kind) {
    let tries = 0, finished = false, buf = "";
    const state = opts.state || { wrong: [], result: undefined };
    const fb = $(".fb", el), txt = $(".kp-txt", el), ekran = $(".kp-ekran", el), yr = wireYardim(el, o, opts, state);
    // Dikkat paketi (S.data.dikkat): tuş takımı / sayı doğrusu, "sorunun kalbi" bulununca açılır (seçmeli sorulardaki gibi; yalnız düz metinli sorularda).
    const dikkat = !!(S.data && S.data.dikkat) && !opts.classMode && !document.body.classList.contains("sinif");
    const cevapAlan = kind === "nokta" ? $(".sd-pick", el) : $(".kp", el), kalpAlan = $(".q-text > span:last-child", el);
    const taze = state.result === undefined && !(state.wrong || []).length;
    // Tuş takımı ve sayı doğrusu sorularında sorunun kalbine dokunma her zaman kalır (Kemal'in kararı, 17 Kasım 2026: problemde ne istendiğini
    // bulmak çözümün parçası). Soru öncesi adım ayarından etkilenmez, kademeli sayaca yazılmaz; seçmeli matematik soruları genel kurala uyar.
    if (dikkat && cevapAlan && kalpAlan && kalpDuz(o)) {
      if (!taze || !kalpGerek(o, state)) { if (state.kalp >= 0) kalpCiz(kalpAlan, o, false); }
      else { cevapAlan.hidden = true; kalpBul(kalpAlan, o, state, () => { cevapAlan.hidden = false; cevapAlan.scrollIntoView({ block: "nearest", behavior: "smooth" }); }); }
    }
    // denk: true → değeri aynı olan her yazım kabul (2/4 = 1/2); yoksa yalnızca cevap ve kabul listesi
    const dogruMu = v => kind === "nokta" ? ayniSayi(v, o.nokta) : [o.cevap, ...(o.kabul || [])].some(c => normSayi(c) === normSayi(v) || (o.denk && ayniSayi(c, v)));
    const dogruYazi = kind === "nokta" ? (typeof o.nokta === "string" ? o.nokta.replace(/-/g, "−") : sayiYaz(o.nokta)) : String(o.cevap).replace(/-/g, "−");
    const ciz = () => { if (txt) txt.textContent = buf.replace(/^-/, "−"); };
    const finish = (result, silent) => {
      finished = true; state.result = result; yr.bitti();
      if (kind === "nokta") { $$(".sd-hit", el).forEach(g => { g.classList.add("kapali"); if (ayniSayi(g.dataset.x, o.nokta)) g.classList.add("on"); }); }
      else { buf = String(o.cevap); ciz(); ekran.classList.add(result === 0 ? "goster" : "dogru"); $$(".kp-k, .kp-ok", el).forEach(b => b.disabled = true); }
      fb.hidden = false;
      fb.className = result === 0 ? "fb show" : "fb ok";
      fb.innerHTML = `<div><b>${result === 0 ? pick(PRAISE.shown) : result === 1 ? pick(PRAISE.first) : tries === 0 ? "Doğru! İpucunu iyi kullandın." : pick(PRAISE.second)}</b>${result === 0 ? ` Doğru cevap: <b class="dc">${esc(dogruYazi)}</b>` : ""}</div><div>${rx(o.aciklama || "")}</div>`;
      if (!silent) opts.onDone && opts.onDone(result);
    };
    const answer = v => {
      if (finished) return;
      if (dogruMu(v)) return finish(tries === 0 && !yr.used ? 1 : 2);
      tries++;
      if (kind === "nokta") { const g = $(`.sd-hit[data-x="${v}"]`, el); if (g) g.classList.add("bad"); }
      else { ekran.classList.add("shake", "yanlis"); setTimeout(() => ekran.classList.remove("shake"), 400); }
      if (tries >= 2) return finish(0);
      fb.hidden = false; fb.className = "fb hint";
      fb.innerHTML = `<div><b>Henüz değil.</b> ${yanlisMetin(o, yr.yanlis())}</div>` + (dikkat ? kalpHatirlat(el, o) : "") +
        (opts.backToInfo ? `<div><button class="btn ghost" data-back>Bilgi kartına bak</button></div>` : "");
      const bk = $("[data-back]", fb); if (bk) bk.onclick = opts.backToInfo;
      if (kind === "girdi") { buf = ""; setTimeout(() => { ekran.classList.remove("yanlis"); ciz(); }, 700); }
    };
    if (kind === "nokta") {
      const svg = $(".sd", el);
      svg.addEventListener("click", e => { const g = e.target.closest(".sd-hit"); if (g && !g.classList.contains("bad")) answer(+g.dataset.x); });
      svg.addEventListener("keydown", e => { const g = e.target.closest(".sd-hit"); if (g && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); answer(+g.dataset.x); } });
    } else {
      const bas = k => {
        if (finished) return;
        if (k === "ok") { if (!buf || buf === "-" || buf.endsWith("/")) { fb.hidden = false; fb.className = "fb hint"; fb.innerHTML = "<div><b>Önce cevabını yaz.</b> Tuşlara dokunarak sayıyı yaz.</div>"; return; } return answer(buf); }
        if (k === "sil") buf = buf.slice(0, -1);
        else if (k === "−" || k === "-") buf = buf.startsWith("-") ? buf.slice(1) : "-" + buf;
        else if (k === "," || k === ".") { if (!buf.includes(",") && !buf.includes("/")) buf += (buf === "" || buf === "-" ? "0" : "") + ","; }
        else if (k === "/") { if (o.kesir && /\d$/.test(buf) && !buf.includes("/") && !buf.includes(",")) buf += "/"; }
        else if (/^\d$/.test(k) && buf.replace(/[-,/]/g, "").length < 7) buf += k;
        ekran.classList.remove("yanlis"); ciz();
      };
      $(".kp-tus", el).addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && !b.disabled) bas(b.dataset.k); });
      ekran.addEventListener("keydown", e => {
        const m = { Enter: "ok", Backspace: "sil" }[e.key] || e.key;
        if (/^[\d,.\-−/]$/.test(m) || m === "ok" || m === "sil") { e.preventDefault(); bas(m); }
      });
      ekran.addEventListener("click", () => ekran.focus());
    }
    if (state.result !== undefined) finish(state.result, true);
    return { get finished() { return finished; } };
  }

  // Adım adım çözüm. c: {baslik, problem, sayiDogrusu, adimlar:[{metin, islem, sayiDogrusu, soru}], sonuc}
  // Adımda "soru" varsa (Sıra sende) adım boş gelir; öğrenci cevaplayınca işlem satırı açılır ve sonraki adıma geçilir.
  function adimHTML(a, n, acik) {
    return `<li class="adim${a.soru ? " bos" : ""}" data-n="${n}"><div class="adim-no">${n + 1}</div><div class="adim-ic">
      <p>${rx(a.metin || "")}</p>${gorselHTML(a)}${a.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(a.sayiDogrusu)}</div>` : ""}
      ${a.soru ? `<div class="adim-soru">${questionHTML(a.soru)}</div>` : ""}
      ${a.islem ? `<div class="islem"${a.soru && !acik ? " hidden" : ""}>${rx(a.islem)}</div>` : ""}</div></li>`;
  }
  function cozumStatik(c) {
    return `<div class="cozum statik">${c.problem ? `<div class="problem">${rx(c.problem)}</div>` : ""}${gorselHTML(c)}${c.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(c.sayiDogrusu)}</div>` : ""}
      <ol class="adimlar">${c.adimlar.map((a, n) => adimHTML({ ...a, soru: null }, n, true)).join("")}</ol>${c.sonuc ? `<div class="sonuc">${rx(c.sonuc)}</div>` : ""}</div>`;
  }
  // st: {acik: kaç adım açıldı, q: {adım: soru durumu}}; bitti(): bütün adımlar açılınca bir kez çağrılır
  function runCozum(box, c, st, bitti, kavram) {
    const yan = c.sayiDogrusu && c.sayiDogrusu.dikey;   // dikey sayı doğrusu adımların yanında durur (geniş ekranda)
    box.innerHTML = `<div class="cozum${yan ? " yan" : ""}">${c.problem ? `<div class="problem">${rx(c.problem)}</div>` : ""}${gorselHTML(c)}
      <div class="coz-govde">${c.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(c.sayiDogrusu)}</div>` : ""}<div class="coz-adim">
      <ol class="adimlar"></ol><div class="row"><button class="btn primary" data-adim>Sonraki adım</button>${listenBtn([c.problem, ...c.adimlar.map(a => `${a.metin || ""} ${a.islem || ""}`)].join(". "))}</div>
      <div class="sonuc" hidden>${rx(c.sonuc || "")}</div></div></div></div>`;
    const ol = $(".adimlar", box), btn = $("[data-adim]", box);
    st.q = st.q || {};
    const guncelle = () => {
      const son = c.adimlar[st.acik - 1], bekliyor = son && son.soru && !(st.q[st.acik - 1] && st.q[st.acik - 1].result !== undefined);
      btn.hidden = st.acik >= c.adimlar.length || bekliyor;
      if (st.acik >= c.adimlar.length && !bekliyor) { if (c.sonuc) $(".sonuc", box).hidden = false; if (!st.bitti) { st.bitti = true; bitti && bitti(); } }
    };
    const ac = n => {
      const a = c.adimlar[n]; ol.insertAdjacentHTML("beforeend", adimHTML(a, n, false));
      const li = ol.lastElementChild;
      if (a.soru) {
        st.q[n] = st.q[n] || { wrong: [], result: undefined };
        wireQuestion($(".q", li), a.soru, { state: st.q[n], kavram, onDone: res => {
          // sade Öğren: "Sıra sende" olan kavramın ayrı sorusu yok → ilk boş adımın sonucu kavramın sonucu sayılır (zayıf kavram, bitiş sayıları)
          if (kavram && kavram.sende === c && S.ders.ogrenSade && !st.sonucYaz) { st.sonucYaz = true; results.set(kavram.ad, res); }
          const i = $(".islem", li); if (i) i.hidden = false; li.classList.remove("bos"); guncelle(); } });
        if (st.q[n].result !== undefined) { const i = $(".islem", li); if (i) i.hidden = false; li.classList.remove("bos"); }
      }
    };
    st.acik = Math.max(1, st.acik || 0);
    for (let n = 0; n < st.acik; n++) ac(n);
    btn.onclick = () => { ac(st.acik); st.acik++; guncelle(); ol.lastElementChild.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
    guncelle();
  }

  // ---------- Hazır mısın? (konu başı ön koşul kontrolü) ----------
  // d.hazirlik = {baslik, giris, maddeler:[{ad, sinif, svg, anlatim, akilda, sayiDogrusu, ornek: cozum, sorular:[soru, yedek soru]}]}
  // Her madde için bir soru sorulur; sonuçta eksik görülen maddeler için kısa hatırlatma + yeni soru önerilir.
  function renderHazirlik(box, h, ilerle) {
    const sk = key("hazirlik:" + S.konu);
    let kayit = store.get(sk, null);     // {r: [1|2|0], t: [true: tekrar edip doğru yaptı]}
    const ms = h.maddeler, kaydet = () => store.set(sk, kayit);
    const durum = i => kayit.t[i] ? "tamam" : kayit.r[i] === 1 ? "tamam" : kayit.r[i] === 2 ? "orta" : "eksik";
    const giris = () => {
      box.innerHTML = `<div class="kicker">Başlamadan önce</div><h3>${esc(h.baslik || "Hazır mısın?")}</h3>
        ${robotDer(`${rx(h.giris || "Bu konu, daha önce öğrendiğin bazı bilgilerin üzerine kuruluyor. Önce onları hatırlıyor musun bakalım. Not yok; sadece nereden başlayacağımızı bulacağız.")}`)}
        <div class="hz-liste">${ms.map((m, i) => `<span class="hz-chip">${m.svg || ""}<span><b>${esc(m.ad)}</b>${m.sinif ? `<small>${esc(m.sinif)}</small>` : ""}</span></span>`).join("")}</div>
        <div class="row"><button class="btn primary" data-hz-basla>Kontrol edelim (${ms.length} soru)</button><button class="btn ghost" data-hz-atla>Bu bölümü geç</button></div>`;
      $("[data-hz-basla]", box).onclick = () => { kayit = { r: [], t: [] }; soru(0); };
      $("[data-hz-atla]", box).onclick = ilerle;
    };
    const soru = i => {
      if (i >= ms.length) { kaydet(); return rapor(); }
      const m = ms[i], q = m.sorular[0];
      box.innerHTML = `<div class="kicker">Hazır mısın? · Soru ${i + 1} / ${ms.length}</div><h3>${esc(m.ad)}</h3>
        <div id="hzq">${questionHTML(q)}</div><div class="row"><button class="btn primary" data-hz-devam hidden>${i < ms.length - 1 ? "Sonraki soru" : "Sonucu gör"}</button></div>`;
      wireQuestion($("#hzq .q", box), q, { kavram: { ad: m.ad, aciklama: m.anlatim, akilda: m.akilda, svg: m.svg }, onDone: r => { kayit.r[i] = r; $("[data-hz-devam]", box).hidden = false; } });
      $("[data-hz-devam]", box).onclick = () => soru(i + 1);
    };
    const rapor = () => {
      const eksik = ms.filter((m, i) => durum(i) === "eksik"), orta = ms.filter((m, i) => durum(i) === "orta");
      const adlar = l => { const a = l.map(m => `"${m.ad}"`); return a.length > 1 ? a.slice(0, -1).join(", ") + " ve " + a[a.length - 1] : a[0]; };
      const mesaj = eksik.length ? `Önce şunlara birlikte tekrar bakalım: <b>${esc(adlar(eksik))}</b>. Her birinde kısa bir hatırlatma ve yeni bir soru var. Hazır hissedince bu yılki konuya başla.`
        : orta.length ? `Hazırsın! Yalnızca <b>${esc(adlar(orta))}</b> konusuna bir göz atmak iyi olur. İstersen hemen başlayabilirsin.`
        : "Hazırsın! Gereken bilgileri hatırlıyorsun. Bu yılki konuya başlayabilirsin.";
      box.innerHTML = `<div class="kicker">Hazır mısın? · Sonuç</div><h3>${eksik.length ? "Biraz hatırlayalım" : "Harika, hazırsın!"}</h3>
        ${robotDer(`${mesaj}`)}
        <div class="hz-rapor">${ms.map((m, i) => { const d_ = durum(i);
          return `<div class="hz-satir ${d_}"><span class="hz-ik" aria-hidden="true">${d_ === "tamam" ? "✓" : d_ === "orta" ? "~" : "!"}</span>
          <span class="hz-ad"><b>${esc(m.ad)}</b><small>${kayit.t[i] ? "Tekrar ettin, şimdi biliyorsun" : d_ === "tamam" ? "Biliyorsun" : d_ === "orta" ? "İpucuyla buldun" : "Tekrar etmek iyi olur"}${m.sinif ? ` · ${esc(m.sinif)}` : ""}</small></span>
          <button class="btn${d_ === "eksik" ? " primary" : " ghost"}" data-hz-tekrar="${i}">${d_ === "tamam" ? "Hatırlatmayı aç" : "Tekrar bak"}</button></div>`; }).join("")}</div>
        <div class="row"><button class="btn${eksik.length ? "" : " primary"}" data-hz-ilerle>${eksik.length ? "Yine de konuya başla" : "Konuya başla"}</button><button class="btn ghost" data-hz-yeniden>Kontrolü baştan yap</button></div>`;
      $$("[data-hz-tekrar]", box).forEach(b => b.onclick = () => tekrar(+b.dataset.hzTekrar));
      $("[data-hz-ilerle]", box).onclick = ilerle;
      $("[data-hz-yeniden]", box).onclick = () => { kayit = { r: [], t: [] }; soru(0); };
    };
    const tekrar = i => {
      const m = ms[i], q2 = m.sorular[1] || m.sorular[0];
      box.innerHTML = `<div class="kicker">Hatırlayalım · ${esc(m.sinif || "")}</div>
        <div class="info-grid">${m.svg || ""}<div class="stage-body"><h3>${esc(m.ad)}</h3><p class="big">${rx(m.anlatim)}</p>
        ${m.akilda ? `<div class="row"><span class="key"><b>Akılda kalsın</b>${rx(m.akilda)}</span>${listenBtn(m.ad + ". " + m.anlatim)}</div>` : ""}</div></div>
        ${m.sayiDogrusu ? `<div class="sd-wrap">${sdHTML(m.sayiDogrusu)}</div>` : ""}
        ${m.ornek ? `<div class="kicker">Örnek</div><div id="hzOrnek"></div>` : ""}
        <div id="hzSoru" ${m.ornek ? "hidden" : ""}><div class="kicker">Şimdi sen dene</div>${questionHTML(q2)}</div>
        <div class="row"><button class="btn ghost" data-hz-geri>Listeye dön</button></div>`;
      if (m.ornek) runCozum($("#hzOrnek", box), m.ornek, {}, () => { $("#hzSoru", box).hidden = false; });
      wireQuestion($("#hzSoru .q", box), q2, { kavram: { ad: m.ad, aciklama: m.anlatim, akilda: m.akilda, svg: m.svg }, onDone: r => { if (r) { kayit.t[i] = true; kaydet(); } } });
      $("[data-hz-geri]", box).onclick = rapor;
      box.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    if (kayit && kayit.r && kayit.r.length === ms.length) rapor(); else giris();
  }

  // ---------- Hatayı Bul: cümledeki yanlış kelime(ler)e dokun, sonra doğrusunu seç ----------
  // d.hatalar = [{cumle, yanlis, secenekler[3], dogru, tr?, aciklama}] — "yanlis" cümlede birebir geçen parça.
  function gameErrors(box) {
    const tur = shuffle(S.data.hatalar).slice(0, 6);
    let i = 0, temiz = 0;
    const draw = () => {
      if (i >= tur.length) {
        box.innerHTML = `<div class="game-end"><div class="stars">${"★".repeat(temiz)}${"☆".repeat(tur.length - temiz)}</div>
          <p class="game-msg">${tur.length} hatayı düzelttin, ${temiz} tanesini hiç yanılmadan buldun. Dedektif gibi dikkatliydin!</p><button class="btn primary" id="hagain">Yeni tur</button></div>`;
        $("#hagain", box).onclick = () => gameErrors(box); return;
      }
      const h = tur[i], k = h.cumle.indexOf(h.yanlis);
      const once = h.cumle.slice(0, k).split(/\s+/).filter(Boolean), sonra = h.cumle.slice(k + h.yanlis.length).split(/\s+/).filter(Boolean);
      const parca = [...once.map(t => ({ t })), { t: h.yanlis, hedef: true }, ...sonra.map(t => ({ t }))];
      let bulDeneme = 0, secDeneme = 0;
      box.innerHTML = `${robotDer(`Cümle ${i + 1} / ${tur.length}. Bu cümlede bir hata var. Yanlış olan kelimeye dokun.`, "kucuk")}
        <div class="hata-cumle" lang="en">${parca.map((p, n) => !p.hedef && /^[^\p{L}\p{N}]+$/u.test(p.t) ? `<span class="hpunc">${esc(p.t)}</span>` : `<button class="tok htok" data-n="${n}">${esc(p.t)}</button>`).join("")}</div>
        ${h.tr ? `<p class="ek hata-tr" hidden>${rx(h.tr)}</p>` : ""}
        <div id="hsec"></div><p class="game-msg" id="hmsg"></p>`;
      const msg = t => $("#hmsg", box).innerHTML = t;
      box.onclick = e => {
        const t = e.target.closest(".htok"); if (!t || t.disabled || $("#hsec .opts", box)) return;
        const p = parca[+t.dataset.n];
        if (!p.hedef) {
          bulDeneme++; oyunHata(box, "hata"); t.classList.add("shake"); setTimeout(() => t.classList.remove("shake"), 400);
          if (bulDeneme >= 2) { const tr = $(".hata-tr", box); if (tr) tr.hidden = false; $(`.htok[data-n="${once.length}"]`, box).classList.add("ipucu"); msg("İpucu: Türkçesini oku. Hatalı kelime parlayan kutuda."); }
          else msg("Bu kelime doğru. Cümleyi bir daha oku, hangi kelime yanlış duruyor?");
          return;
        }
        t.classList.add("bad"); t.classList.remove("ipucu");
        msg(bulDeneme ? "Buldun! Şimdi doğrusunu seç." : "Harika, hatayı hemen buldun! Şimdi doğrusunu seç.");
        $("#hsec", box).innerHTML = `<div class="opts">${h.secenekler.map((s, j) => `<button class="opt" data-o="${j}" lang="en">${"abc"[j]}) ${esc(s)}</button>`).join("")}</div>`;
        $("#hsec .opts", box).onclick = ev => {
          const b = ev.target.closest(".opt"); if (!b || b.disabled) return;
          const j = +b.dataset.o;
          const bitir = ok => {
            $$("#hsec .opt", box).forEach((x, n) => { x.disabled = true; if (n === h.dogru) x.classList.add("right"); });
            t.textContent = h.secenekler[h.dogru]; t.classList.remove("bad"); t.classList.add("ok");
            if (ok && !bulDeneme && !secDeneme) temiz++;
            msg(`<b>${ok ? (secDeneme ? "Doğru! İkinci denemede buldun." : "Doğru!") : "Doğrusu yeşil olan."}</b> ${rx(h.aciklama || "")}`);
            tts.sayEn(h.cumle.slice(0, k) + h.secenekler[h.dogru] + h.cumle.slice(k + h.yanlis.length));
            const n = document.createElement("button"); n.className = "btn primary"; n.textContent = "Sonraki cümle"; n.onclick = () => { i++; draw(); }; $("#hmsg", box).after(n);
          };
          if (j === h.dogru) return bitir(true);
          secDeneme++; b.classList.add("wrong"); b.disabled = true;
          if (secDeneme >= 2) return bitir(false);
          msg("Henüz değil. Cümlenin anlamını ve kuralı düşün, bir daha dene.");
        };
      };
    };
    draw();
  }

  // ---------- Serpiştirilmiş tekrar: Isınma (Öğren başı) ve "Eski konudan" (Test) ----------
  // Ayrı bir "Günün Tekrarı" düğmesi yerine, aynı dersin önceki konularından sorular normal akışa serpiştirilir.
  // Seçim puanı: zayıf kavram (Isınma/Test/Tarama/Sınav Provası/Hatırla'da yanlış) > Öğren'de ilk denemede bulunamayan >
  // uzun süredir sorulmayan. Kayıt cihazda: ela7:<kod>:zayif {konu|kavram: {n, t}}, ela7:<kod>:gor {konu|kavram: tarih}.
  const gunFark = s => Math.round((new Date(gun()) - new Date(s)) / 864e5);
  const TEKRAR = {
    zayif() { return store.get(key("zayif"), {}) || {}; },
    gor() { return store.get(key("gor"), {}) || {}; },
    isle(konu, kavram, dogru) {
      if (!konu || !kavram) return;
      const k = konu + "|" + kavram, z = this.zayif(), g = this.gor();
      g[k] = gun(); store.set(key("gor"), g);
      if (dogru) { if (z[k] && !--z[k].n) delete z[k]; }
      else z[k] = { n: Math.min(3, ((z[k] || {}).n || 0) + 1), t: gun() };
      store.set(key("zayif"), z);
    },
    oncekiler(id = S.konu) { const a = allTopics().filter(k => k.hazir && !isDurak(k)), i = a.findIndex(k => k.id === id); return i > 0 ? a.slice(Math.max(0, i - 12), i).map(k => k.id) : []; },
    sec(n, haric = new Set()) {
      const z = this.zayif(), g = this.gor(), aday = [];
      this.oncekiler().forEach(id => {
        const d = S.cache[id]; if (!d || !d.kavramlar) return; const r = sonucOf(id);
        d.kavramlar.filter(k => k.soru && !haric.has(k.soru.soru)).forEach(k => {
          const kk = id + "|" + k.ad;
          const puan = (z[kk] ? 100 + z[kk].n * 10 : 0) + (k.ad in r && r[k.ad] !== 1 ? 50 : 0) + (g[kk] ? Math.min(30, gunFark(g[kk]) * 3) : 35) + Math.random() * 10;
          aday.push({ q: k.soru, konu: id, kavram: k, puan });
        });
      });
      aday.sort((a, b) => b.puan - a.puan);
      const sec = [], konular = new Set();
      aday.forEach(a => { if (sec.length < n && !konular.has(a.konu)) { sec.push(a); konular.add(a.konu); } });   // önce her konudan en çok bir soru
      aday.forEach(a => { if (sec.length < n && !sec.includes(a)) sec.push(a); });
      return sec;
    }
  };

  // ---------- Ara Durak (konu tarama ve gözden geçirme) ----------
  // ders.json'da konu listesine {"id": "u1t1", "tur": "tarama", ...} olarak girer; konu dosyası:
  // {id, tur: "tarama", unite, baslik, sayfalar, giris, buyukResim?, kapsar: [konu id],
  //  hatirla?: [{konu, maddeler: [3 kısa özet]}]  (yoksa konunun ilk 3 "akildaKalsin" maddesi),
  //  eskiSoru?: 4 (kapsanan konuların kendi sorularından seçilecek soru sayısı; zorlanılan kavramlar önce),
  //  sorular: [konuları birleştiren yeni sorular; her biri "kaynak": [{konu, kavram?}]]}
  // Sonuç cihazda tutulur; başarı ≥ %80 ise tekrar 3 → 10 → 30 gün sonra, değilse 2 gün sonra önerilir.
  const isDurak = k => !!(k && k.tur === "tarama");
  const DURAK_ARALIK = [3, 10, 30];
  const AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  const tarihYaz = s => { if (s === gun()) return "bugün"; const [, a, g] = String(s).split("-"); return `${+g} ${AYLAR[+a - 1]}`; };
  const sonucOf = id => store.get(key("sonuc:" + id), {});
  const durakKayit = {
    get(id) { return store.get(key("durak:" + id), null); },
    zaman(id) { const r = durakKayit.get(id); return !!(r && r.n && r.n <= gun()); },
    kaydet(id, sonuc) {
      const eski = durakKayit.get(id) || {}, dogru = sonuc.filter(x => x.r === 1).length, iyi = dogru / sonuc.length >= .8;
      const k = iyi ? Math.min((eski.k ?? -1) + 1, DURAK_ARALIK.length - 1) : 0;
      const r = { t: gun(), sonuc, dogru, toplam: sonuc.length, k, n: gun(iyi ? DURAK_ARALIK[k] : 2), kez: (eski.kez || 0) + 1 };
      store.set(key("durak:" + id), r); return r;
    }
  };
  // Ünite içindeki konu sırası (ara duraklar sayılmaz)
  const konuNoOf = id => { const t = allTopics().find(k => k.id === id); if (!t) return ""; return S.ders.uniteler[t.ui].konular.slice(0, t.ki + 1).filter(k => !isDurak(k)).length; };
  const durakDurum = r => `<div class="dk-durum"><b>Son tarama:</b> ${tarihYaz(r.t)} · ${r.dogru} / ${r.toplam} ilk denemede doğru<br><b>Sonraki tekrar:</b> ${r.n <= gun() ? "<span class=\"dk-simdi\">şimdi</span>" : tarihYaz(r.n)}</div>`;

  // Ara Durak'tan bir konuya (ve kavramına) git; konuda "Ara Durak'a dön" düğmesi görünür.
  function gitKonu(id, kavram) { store.set(key("sekme:" + id), "bak"); S.hedef = kavram || null; S.donus = S.konu; openKonu(id, true); }

  async function yukleKonular(ids) {
    await Promise.all(ids.map(async id => {
      if (S.cache[id]) return;
      try { const r = await fetch("konular/" + id + ".json", { cache: "no-cache" }); if (r.ok) S.cache[id] = await r.json(); } catch (e) {}
    }));
  }

  function renderDurak() {
    const d = S.data;
    $("#content").innerHTML = `<section class="konu-head durak-head"><div class="meta"><span>${esc(d.unite)}</span><span class="pill">${ICON.durak}Ara Durak</span><span class="pill">${esc(d.sayfalar)}</span></div>
      <h2>${esc(d.baslik)}</h2>
      <div class="tabs" role="tablist">
        ${durakIzleVar(d) ? `<button class="tab" role="tab" data-tab="izle">🎬 Hatırla ve İzle</button>` : ""}<button class="tab" role="tab" data-tab="hatirla">${ICON.bak}Hatırla</button>
        <button class="tab" role="tab" data-tab="tarama">${ICON.test}Tarama Testi</button>${!durakOyun(d) ? "" : `<button class="tab" role="tab" data-tab="oyunlar">${ICON.tekrar}Oyunlar</button>`}${sinavVar(d) ? `<button class="tab" role="tab" data-tab="sinav">${ICON.durak}Sınav Provası</button>` : ""}</div></section>
      <div class="panel" id="panel"></div>`;
    $$(".tab").forEach(b => b.onclick = () => setTab(b.dataset.tab));
    S.durakAsil = d;
    const izV = durakIzleVar(d);   // Hatırla ve İzle varsa varsayılan açılış o (zorunlu değil)
    let sk = store.get(key("sekme:" + S.konu), izV ? "izle" : "hatirla"); if (sk !== "tarama" && !(sk === "izle" && izV) && !(sk === "oyunlar" && durakOyun(d)) && !(sk === "sinav" && sinavVar(d))) sk = izV ? "izle" : "hatirla";
    setTab(sk);
    S.onKonu && S.onKonu();
  }

  // Oyunlar sekmesi: kapsanan konuların tekrar oyunları karışık oynanır (kart, eşleştir, gruplama; İngilizcede kelime ve cümle oyunları).
  // Kavramlardan "oyunKavram" kadarı (varsayılan 8) seçilir: zorlanılanlar önce, konulara dengeli dağıtılarak.
  function durakOyunVerisi(d) {
    const ks = d.kapsar.map(id => S.cache[id]).filter(Boolean), n = d.oyunKavram || 8;
    const havuz = ks.map(k => { const r = sonucOf(k.id), zor = x => x.ad in r && r[x.ad] !== 1; return [...shuffle(k.kavramlar.filter(zor)), ...shuffle(k.kavramlar.filter(x => !zor(x)))]; });
    const sec = []; for (let t = 0; sec.length < n && havuz.some(h => h.length); t++) { const h = havuz[t % havuz.length]; if (h.length) sec.push(h.shift()); }
    const hepsi = f => ks.flatMap(k => k[f] || []);
    return { ...d, kavramlar: shuffle(sec), gruplar: [...(d.gruplar || []), ...hepsi("gruplar")],   // durağın kendi (konular arası) gruplamaları önce
      cumleler: hepsi("cumleler"), hatalar: hepsi("hatalar"), kelimeler: hepsi("kelimeler"),
      resimEslestir: ks.some(k => k.resimEslestir), kelimeOyunlari: ks.every(k => k.kelimeOyunlari !== false) };
  }

  function renderHatirla(root) {
    const d = S.data, kayit = durakKayit.get(S.konu), h = [];
    const kart = kartlarOf(S.konu);
    h.push(`<section>${robotDer(`${rx(d.giris)}`, "buyuk")}${kayit ? durakDurum(kayit) : ""}${kart ? `<div class="row dk-kart">${kartlarBtn(kart)}<span class="ek">Yazdır, kes, ortadan katla: önde İngilizce, arkada Türkçe.</span></div>` : ""}</section>`);
    if (d.buyukResim) h.push(`<section class="facts"><div class="eyebrow">Büyük resim</div><p>${rx(d.buyukResim)}</p></section>`);
    d.kapsar.forEach(id => {
      const k = S.cache[id]; if (!k) return;
      const hm = (d.hatirla || []).find(x => x.konu === id), maddeler = hm ? hm.maddeler : k.akildaKalsin.slice(0, 3), r = sonucOf(id);
      // Önce hatırla, sonra bak: kartlar kapalı; açınca "Hatırladım / Hatırlamadım". Özet en sonda, katlanmış.
      h.push(`<section class="durak-konu"><div class="sec-title"><h3><span class="dk-no">${konuNoOf(id)}</span>${esc(k.baslik)}</h3>
        <button class="btn ghost" data-git="${esc(id)}">Konuya git</button></div>
        ${robotDer(`Önce kendin hatırlamaya çalış, sonra karta dokun ve cevabı gör. Dürüst ol: hatırlamadıkların sonraki derslerde karşına yine çıkacak.`, "kucuk")}
        <div class="recall hk-liste">${k.kavramlar.map(kv => `<div class="hk" data-konu="${esc(id)}" data-kv="${esc(kv.ad)}"><button data-reveal>${kv.svg}<span>${esc(kv.ad)}${kv.ad in r && r[kv.ad] !== 1 ? ' <small class="dk-zor">zorlanmıştın</small>' : ""} → <span class="ans" hidden>${rx(kv.akilda)}</span><span class="q-mark">?</span></span></button>
          <div class="hk-oy" hidden><button data-hk="1">✓ Hatırladım</button><button data-hk="0">✗ Hatırlamadım</button></div></div>`).join("")}</div>
        <details class="dk-ozet"><summary>Konunun özetini göster</summary><ul class="remember">${maddeler.map(a => `<li>${rx(a)}</li>`).join("")}</ul></details></section>`);
    });
    h.push(`<div class="row"><button class="btn primary" data-goto="tarama">Tarama testine geç</button></div>`);
    root.innerHTML = h.join("");
    $$("[data-reveal]", root).forEach(b => b.onclick = () => { $(".ans", b).hidden = false; $(".q-mark", b).hidden = true; const oy = b.parentElement.querySelector(".hk-oy"); if (oy && !b.parentElement.dataset.oy) oy.hidden = false; });
    $$("[data-hk]", root).forEach(b => b.onclick = () => {
      const kart = b.closest(".hk"), v = b.dataset.hk === "1";
      kart.dataset.oy = v ? "1" : "0"; kart.classList.add(v ? "hk-evet" : "hk-hayir"); $(".hk-oy", kart).hidden = true;
      TEKRAR.isle(kart.dataset.konu, kart.dataset.kv, v);
      KAYIT.olay("hatirla", { kavram: kart.dataset.kv, kaynakKonu: kart.dataset.konu, sonuc: v ? 1 : 0 });
    });
    $$("[data-git]", root).forEach(b => b.onclick = () => gitKonu(b.dataset.git));
    $$("[data-goto]", root).forEach(b => b.onclick = () => setTab(b.dataset.goto));
  }

  // ---------- Ara Durak → Hatırla ve İzle (3 Aralık 2026, Kemal'in onayı) ----------
  // Kapsanan İzle'li konuların her bölümü için (4 Aralık 2026'dan beri, Kemal'in onayı: her yerde önce izle, sonra soru):
  // önce kısa özet (izle verisinde bolum.ozet; yoksa "Akılda kalsın" + son adım; oynanmayan adımlar sahneye anında), sonda bölümün sorusu;
  // ilk seferde doğru değilse bölümün tamamı oynar ve soru yeniden sorulur. Soru, Hızlı Tekrar'daki gibi bölüm sonu sahnesinde.
  // Tekrar hızlı: ses ve animasyon normal hızın 1,15 katı (1,1 × 1,15 ≈ 1,25). Yeni ses gerekmez: hepsi konunun kendi cümleleri.
  const IZT_HIZ = 1.15;
  const durakIzleVar = d => (d.kapsar || []).some(id => S.cache[id] && S.cache[id].izle);
  const izOzet = bol => bol.ozet || [...new Set([...bol.adimlar.map((a, i) => /^Akılda kalsın/.test(a.s) ? i : -1).filter(i => i >= 0), bol.adimlar.length - 1])].sort((x, y) => x - y);
  async function renderIzleTekrar(root) {
    const d = S.data, liste = [];
    for (const id of d.kapsar) { const k = S.cache[id]; if (!k || !k.izle) continue; const V = await izVeri(id); if (V) V.bolumler.forEach((bol, b) => liste.push({ id, k, V, bol, b })); }
    if (!root.isConnected) return;
    if (!liste.length) { root.innerHTML = robotDer("Bu durağın konularında animasyon yok.", "kucuk"); return; }
    const sonuc = [];
    root.innerHTML = `<section class="izt">${robotDer(`Konuların animasyonlarını hatırlayalım. Her bölümün önce <b>kısa özetini</b> izleyeceksin, sonra tek bir soru gelecek. Bilemezsen o bölümü birlikte baştan izleriz. Bu tekrar biraz daha hızlı.`, "buyuk")}
      <div class="kicker izt-baslik" id="iztBas"></div><div id="iztBox"></div><div class="izt-geri" id="iztGeri" aria-live="polite"></div>
      <div class="row izt-alt"><button class="btn primary" id="iztDevam" hidden>Devam</button></div></section>`;
    const box = $("#iztBox", root), geri = $("#iztGeri", root), devam = $("#iztDevam", root);
    const bas = (x, ne) => { $("#iztBas", root).innerHTML = `${esc(x.k.baslik)} · Bölüm ${x.b + 1} / ${x.V.bolumler.length}: ${esc(x.bol.baslik)}<span class="izt-sayac">${liste.indexOf(x) + 1} / ${liste.length}</span>${ne ? ` <span class="pill">${ne}</span>` : ""}`; };
    const ileri = (fn, yazi = "Devam") => { devam.textContent = yazi; devam.hidden = false; devam.onclick = () => { devam.hidden = true; geri.innerHTML = ""; fn(); }; };
    const kaydet = (x, r, sonra, tam, t0) => { sonuc.push(r); KAYIT.olay("izle-tekrar", { kaynakKonu: x.id, izBolum: x.b + 1, toplam: x.V.bolumler.length, sonuc: r, sonra, tam, sureSn: Math.round((simdi() - t0) / 1000) }); };
    function bolum(i) {
      if (i >= liste.length) return bitis();
      const x = liste[i], t0 = simdi(), son = i + 1 < liste.length ? "Sonraki bölüm" : "Bitir";
      bas(x, "Özet"); devam.hidden = true; geri.innerHTML = "";
      izleOynat(box, x.id, x.k, x.b, { oto: true, tekrar: true, sira: izOzet(x.bol), hizKat: IZT_HIZ, onCevap: r => {
        if (r === 1) { kaydet(x, 1, null, false, t0); geri.innerHTML = robotDer("Harika, hatırladın!", "kucuk"); ileri(() => bolum(i + 1), son); return; }
        geri.innerHTML = robotDer("Bu bölümü birlikte baştan izleyelim; sonra soruyu yeniden soracağım.", "kucuk");
        setTimeout(() => { if (!box.isConnected) return; geri.innerHTML = ""; bas(x, "Baştan izle");
          izleOynat(box, x.id, x.k, x.b, { oto: true, tekrar: true, hizKat: IZT_HIZ,
            onCevap: r2 => { kaydet(x, r, r2, true, t0); ileri(() => bolum(i + 1), son); } }); }, 1800);
      } });
    }
    function bitis() {
      SES.dur(); const ilk = sonuc.filter(r => r === 1).length;
      $("#iztBas", root).textContent = "Hatırla ve İzle bitti"; box.innerHTML = "";
      geri.innerHTML = robotDer(`${liste.length} bölümün <b>${ilk}</b> tanesini ilk seferde hatırladın.${ilk < liste.length ? " Hatırlayamadıklarını birlikte yeniden izledik." : " Çok iyi!"} Şimdi kavramlara bakalım.`, "buyuk");
      ileri(() => setTab("hatirla"), "Hatırla'ya geç");
    }
    bolum(0);
  }

  // ---------- Konu → 🎬 Hızlı Tekrar ve 🎬 Animasyonlar (4 Aralık 2026, Kemal'in kararı) ----------
  // Ödevden önce hızlı tekrar: önce bölümün animasyonu (1,25 kat), sonra bölümün sorusu (2 hak, ipucu; yanlışta zorla tekrar yok:
  // "hemen soruyla başlarsak birkaç bilemeyince morali bozulur"). Öğren ilerlemesine ve tamamlanma işaretine yazmaz; yeni ses yok.
  // Adres: #<konu>/hizli (sekme hatırlanmaz). Liste: #animasyon (ders.json "animasyon": true → başlıkta düğme; araclar/izle/uret.py ekler).
  async function renderHizli(root) {
    const id = S.konu, d = S.data, V = await izVeri(id);
    if (!root.isConnected || S.konu !== id) return;
    if (!V) { root.innerHTML = robotDer("Bu konunun animasyonu açılamadı. Sayfayı yenile.", "kucuk"); return; }
    const n = V.bolumler.length, sonuc = {};
    let t0 = 0;
    root.innerHTML = `<section class="izt hzt"><div class="hzt-sec">${robotDer(`Bu konunun animasyonlarını <b>biraz daha hızlı</b> izleyeceğiz. Her bölümün sonunda tek bir soru var. İstersen hepsini izle, istersen bir bölüm seç.`, "buyuk")}
      <div class="row hzt-hepsi"><button class="btn primary" data-hz-bas="0">▶ Hepsini izle (${n} bölüm)</button></div>
      <div class="hzt-bolumler">${V.bolumler.map((b, i) => `<button class="btn ghost" data-hz-bas="${i}">${i + 1}. ${esc(b.baslik)}</button>`).join("")}</div></div>
      <div class="kicker izt-baslik" id="hztBas"></div><div id="hztBox"></div><div class="izt-geri" id="hztGeri" aria-live="polite"></div>
      <div class="row izt-alt"><button class="btn primary" id="hztDevam" hidden>Devam</button></div></section>`;
    const box = $("#hztBox", root), geri = $("#hztGeri", root), devam = $("#hztDevam", root);
    const bas = i => { $("#hztBas", root).innerHTML = `Bölüm ${i + 1} / ${n}: ${esc(V.bolumler[i].baslik)}<span class="izt-sayac">🎬 Hızlı Tekrar</span>`; };
    function bolum(i) {
      if (i >= n) return bitis();
      const b0 = simdi(); bas(i); devam.hidden = true; geri.innerHTML = "";
      izleOynat(box, id, d, i, { oto: true, tekrar: true, hizKat: IZT_HIZ, onCevap: r => {
        if (!(i in sonuc)) { sonuc[i] = r; KAYIT.olay("izle-tekrar", { kaynakKonu: id, izBolum: i + 1, toplam: n, sonuc: r, hizli: true, sureSn: Math.round((simdi() - b0) / 1000) }); }
        devam.textContent = i + 1 < n ? "Sonraki bölüm" : "Bitir"; devam.hidden = false;
        devam.onclick = () => { devam.hidden = true; bolum(i + 1); };
      } });
    }
    function bitis() {
      SES.dur(); const k = Object.keys(sonuc).length, ilk = Object.values(sonuc).filter(r => r === 1).length;
      KAYIT.olay("hizli-bitti", { toplam: k, ilk, sureSn: Math.round((simdi() - t0) / 1000) });
      $("#hztBas", root).textContent = "Hızlı Tekrar bitti"; box.innerHTML = "";
      geri.innerHTML = robotDer(`Tekrarı bitirdin! ${k} sorunun <b>${ilk}</b> tanesini ilk seferde bildin. ${ilk === k ? "Harika dikkat!" : "İpuçlarını da iyi kullandın."} Artık hazırsın.`, "buyuk");
      devam.textContent = "Baştan izle"; devam.hidden = false; devam.onclick = () => renderHizli(root);
      siraDugme(devam.parentElement, S.konu);
    }
    $$("[data-hz-bas]", root).forEach(x => x.onclick = () => {
      $(".hzt-sec", root).remove(); t0 = simdi(); const b = +x.dataset.hzBas;
      KAYIT.olay("hizli-basla", { izBolum: b + 1, toplam: n }); bolum(b);
    });
  }

  // Animasyon ve Beceri sayfası: ders sırasıyla beceriler (konunun önünde) ve animasyonlu konular; "Sırayla tekrar et" hepsini arka arkaya açar,
  // her parçanın sonunda "Sıradaki" düğmesi (Kemal, 6 Aralık 2026: testten önce tek sayfadan sırayla tekrar). Sıra S.sira = {liste, i}.
  const beceriTekrarSev = id => { const k = bcKayit.get(id), SV = bcTanim(id).sev; if (bcTamam(k, id)) return SV.length - 1;
    let i = 0; SV.forEach((sv, j) => { if (j === 0 || (k.sev[SV[j - 1].no] || {}).gecti) i = j; }); return i; };
  function siraAc(i) {
    const L = S.sira && S.sira.liste; if (!L) return;
    if (i >= L.length) { KAYIT.olay("tekrar-sira-bitti", { toplam: L.length }); S.sira = null; S.siraBitti = true; return openAnimasyon(); }
    S.sira.i = i; const x = L[i];
    if (x.tur === "beceri") { openBeceri(x.bc); bcBasla($("#panel"), beceriTekrarSev(x.bc)); }
    else if (x.tur === "dedektif") { openDedektif(x.dt); dtBasla($("#panel"), dtTekrarSev()); }
    else { S.hizliAc = true; openKonu(x.id, true); }
  }
  function siraDugme(kap, id) {
    const L = S.sira && S.sira.liste; if (!kap || !L || !L[S.sira.i] || L[S.sira.i].id !== id) return;
    const n = L[S.sira.i + 1];
    kap.insertAdjacentHTML("beforeend", `<button class="btn primary sira-ileri" type="button">${n ? `Sıradaki: ${esc(n.baslik)} →` : "Tekrarı bitir ✓"}</button><span class="ek sira-say">${S.sira.i + 1} / ${L.length}</span>`);
    $(".sira-ileri", kap).onclick = () => { SES.dur(); siraAc(S.sira.i + 1); };
  }
  async function openAnimasyon() {
    SES.dur(); yazilidanCik();
    const baslik = BCL().length ? "Animasyon ve Beceri" : "Animasyonlar";
    S.konu = "animasyon"; S.data = null; S.durakAsil = null; S.botBaslik = baslik; renderNav();
    if (location.hash.slice(1) !== "animasyon") history.replaceState(null, "", "#animasyon");
    $$(".head-actions a").forEach(a => a.getAttribute("href") === "#animasyon" ? a.setAttribute("aria-pressed", "true") : a.removeAttribute("aria-pressed"));
    $("#content").innerHTML = `<section class="konu-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">Hızlı tekrar</span></div>
      <h2>🎬 ${baslik}</h2></section><div class="panel" id="panel"><p class="ek">Yükleniyor…</p></div>`;
    S.seritGuncelle && S.seritGuncelle(); S.onKonu && S.onKonu();
    KAYIT.olay("konu-ac");
    const konular = allTopics().filter(k => k.hazir && !isDurak(k));
    await yukleKonular(konular.map(k => k.id));
    if (S.konu !== "animasyon") return;
    const liste = [];
    konular.forEach(k => {
      BCL().filter(b => b.once === k.id).forEach(b => liste.push({ tur: "beceri", bc: b.id, id: bcHash(b.id), baslik: `Beceri: ${b.ad || "Hazırlık"}`, ui: k.ui }));
      const dtL = d => ({ tur: "dedektif", dt: d.id, id: dtHash(d.id), baslik: `Beceri: ${d.ad || "İşlem Dedektifi"}`, ui: k.ui });
      DTL().filter(d => d.once === k.id).forEach(d => liste.push(dtL(d)));
      if (S.cache[k.id] && izSayi(S.cache[k.id])) liste.push({ tur: "izle", id: k.id, baslik: k.baslik, ui: k.ui, n: izSayi(S.cache[k.id]) });
      DTL().filter(d => d.sonra === k.id).forEach(d => liste.push(dtL(d)));
    });
    const p = $("#panel");
    if (!liste.length) { p.innerHTML = robotDer("Bu derste henüz animasyonlu konu yok.", "kucuk"); return; }
    const bitti = S.siraBitti; S.siraBitti = false; S.sira = null;
    const uniteler = [...new Set(liste.map(x => x.ui))];
    p.innerHTML = `${robotDer(bitti ? "Tekrarı bitirdin! Hepsine sırayla baktın. Artık hazırsın." : `Ödevinden ya da testten önce hızlıca tekrar et. <b>Sırayla tekrar et</b> düğmesine dokun${BCL().length ? "; becerilerde bir tur, animasyonlarda" : ";"} izle ve soruları cevapla. Tek tek de seçebilirsin.`, "buyuk")}
      <div class="row"><button class="btn primary" data-sira>▶ Sırayla tekrar et (${liste.length} parça)</button></div>
      ${uniteler.map(ui => `<section class="anim-unite"><div class="eyebrow">${esc(S.ders.uniteler[ui].ad)}</div>
        <div class="anim-liste">${liste.filter(x => x.ui === ui).map(x => x.tur === "dedektif"
          ? (dd => `<button type="button" class="anim-satir beceri" data-sdedektif="${esc(x.dt)}"><span class="anim-no">🕵️</span><span class="anim-ad"><b>${esc(x.baslik)}</b><small>Bir tur problem${dd.tamam ? " · tamamlandı ✓" : dd.basladi ? " · başladın" : ""}${dd.zaman ? " · tekrar zamanı" : ""}</small></span><span class="anim-oyna">▶</span></button>`)(dtMenuDurum(x.dt))
          : x.tur === "beceri"
          ? (bd => `<button type="button" class="anim-satir beceri" data-sbeceri="${esc(x.bc)}"><span class="anim-no">🧮</span><span class="anim-ad"><b>${esc(x.baslik)}</b><small>Bir tur alıştırma${bd.tamam ? " · tamamlandı ✓" : bd.basladi ? " · başladın" : ""}${bd.zaman ? " · tekrar zamanı" : ""}</small></span><span class="anim-oyna">▶</span></button>`)(bcMenuDurum(x.bc))
          : `<button type="button" class="anim-satir" data-anim="${esc(x.id)}"><span class="anim-no">${konuNoOf(x.id)}</span>
            <span class="anim-ad"><b>🎬 ${esc(x.baslik)}</b><small>${x.n} bölüm${izBitti(x.id, x.n - 1) ? " · Öğren'de izlendi ✓" : ""}</small></span><span class="anim-oyna">▶</span></button>`).join("")}</div></section>`).join("")}`;
    $$("[data-anim]", p).forEach(b => b.onclick = () => { S.hizliAc = true; openKonu(b.dataset.anim, true); });
    $$("[data-sbeceri]", p).forEach(b => b.onclick = () => { openBeceri(b.dataset.sbeceri); bcBasla($("#panel"), beceriTekrarSev(b.dataset.sbeceri)); });
    $$("[data-sdedektif]", p).forEach(b => b.onclick = () => { openDedektif(b.dataset.sdedektif); dtBasla($("#panel"), dtTekrarSev()); });
    $("[data-sira]", p).onclick = () => { S.sira = { liste, i: 0 }; KAYIT.olay("tekrar-sira", { toplam: liste.length }); siraAc(0); };
  }

  // Soru listesi: kapsanan konuların kendi sorularından (zorlanılan kavramlar önce, konulara dağıtılarak) + yeni sorular, sırayla karışık.
  function durakSorulari(d) {
    const yeni = (d.sorular || []).map(q => ({ q, kaynak: q.kaynak || [] }));
    const havuz = d.kapsar.map(id => {
      const k = S.cache[id]; if (!k) return [];
      const r = sonucOf(id), zor = ad => ad in r && r[ad] !== 1;
      const kv = k.kavramlar.filter(x => x.soru).map(x => ({ q: x.soru, kaynak: [{ konu: id, kavram: x.ad }], zor: zor(x.ad) }));
      const ts = (k.sorular || []).map(q => ({ q, kaynak: [{ konu: id }] }));
      return [...shuffle(kv.filter(x => x.zor)), ...shuffle([...kv.filter(x => !x.zor), ...ts])];
    });
    const eski = [], n = d.eskiSoru ?? 4;
    for (let t = 0; eski.length < n && havuz.some(h => h.length); t++) { const h = havuz[t % havuz.length]; if (h.length) eski.push(h.shift()); }
    const e = shuffle(eski), liste = [];
    while (e.length || yeni.length) { if (e.length) liste.push(e.shift()); if (yeni.length) liste.push(yeni.shift()); }
    return liste;
  }

  function renderTarama(root) {
    const d = S.data;
    const toplam = (d.sorular || []).length + (d.eskiSoru ?? 4);
    // Yanlış ya da ipucuyla bulunan soruda: ilgili kavramın kısa hatırlatması ve konuya dönüş düğmesi
    const hatirlat = (box, it) => {
      const parca = (it.kaynak || []).slice(0, 2).map(x => {
        const k = S.cache[x.konu]; if (!k) return "";
        const kv = x.kavram && k.kavramlar.find(y => y.ad === x.kavram);
        return kv ? `<div class="dk-hat-ic">${kv.svg}<div><b>${esc(kv.ad)}</b> <small>· ${konuNoOf(x.konu)}. konu</small><p>${rx(kv.aciklama)}</p>
            <div class="row"><span class="key"><b>Akılda kalsın</b>${rx(kv.akilda)}</span><button class="btn ghost" data-git="${esc(x.konu)}" data-kv="${esc(kv.ad)}">Konuda bak</button></div></div></div>`
          : `<div class="dk-hat-ic"><div><b>${esc(k.baslik)}</b> <small>· ${konuNoOf(x.konu)}. konu</small><ul class="remember">${k.akildaKalsin.slice(0, 2).map(a => `<li>${rx(a)}</li>`).join("")}</ul>
            <div class="row"><button class="btn ghost" data-git="${esc(x.konu)}">Konuya bak</button></div></div></div>`;
      }).join("");
      if (parca) box.insertAdjacentHTML("beforeend", `<div class="dk-hat"><div class="kicker">Hatırlatma</div>${parca}</div>`);
      $$("[data-git]", box).forEach(b => b.onclick = () => gitKonu(b.dataset.git, b.dataset.kv));
    };
    const rapor = (kayit, basla) => {
      const sonuc = kayit.sonuc, c = v => sonuc.filter(x => x.r === v).length;
      const satirlar = d.kapsar.map(id => {
        const k = S.cache[id], ilgili = sonuc.filter(x => x.kaynak.some(y => y.konu === id));
        if (!k || !ilgili.length) return "";
        const bir = ilgili.filter(x => x.r === 1).length, durum = ilgili.some(x => x.r === 0) ? "eksik" : ilgili.some(x => x.r === 2) ? "orta" : "tamam";
        return `<div class="hz-satir ${durum}"><span class="hz-ik" aria-hidden="true">${durum === "tamam" ? "✓" : durum === "orta" ? "~" : "!"}</span>
          <span class="hz-ad"><b>${konuNoOf(id)}. ${esc(k.baslik)}</b><small>${bir} / ${ilgili.length} ilk denemede · ${durum === "tamam" ? "İyi hatırlıyorsun" : durum === "orta" ? "İpuçlarıyla buldun" : "Kısa bir tekrar iyi olur"}</small></span>
          <button class="btn${durum === "eksik" ? " primary" : " ghost"}" data-git="${esc(id)}">Konuya git</button></div>`;
      }).join("");
      const zayif = []; sonuc.filter(x => x.r !== 1).forEach(x => x.kaynak.forEach(y => { if (y.kavram && !zayif.some(z => z.konu === y.konu && z.kavram === y.kavram)) zayif.push(y); }));
      const eksikVar = sonuc.some(x => x.r === 0), iyi = kayit.dogru / kayit.toplam >= .8;
      const mesaj = iyi ? "Harika! Bu konuları iyi hatırlıyorsun. Öğrendiklerin yerine oturmuş."
        : eksikVar ? "Çok iyi çalıştın; yanlış yaptığın soruları tekrar geldiğinde düzelttin. Aşağıda ! olan konulara kısa bir tekrar yapalım."
        : "İpuçlarını kullanarak hepsini buldun. Bu, iyi çalışmanın işareti. Turuncu kavramlara bir göz atman yeter.";
      root.innerHTML = `<div class="stage"><div class="kicker">Ara Durak · Sonuç</div><h3>${iyi ? "Aklında kalmış!" : "Neredeyse tamam!"}</h3>${robotDer(`${mesaj}`)}
        <div class="done-stats"><div class="stat"><b>${c(1)}</b><span>ilk denemede doğru</span></div><div class="stat"><b>${c(2)}</b><span>ipucuyla doğru</span></div><div class="stat"><b>${c(0)}</b><span>tekrar gelince çalıştın</span></div></div>
        <div class="hz-rapor">${satirlar}</div>
        ${zayif.length ? `<div><div class="kicker">Tekrar bakman gereken kavramlar</div><div class="dk-liste">${zayif.map(z => `<button data-git="${esc(z.konu)}" data-kv="${esc(z.kavram)}">${konuNoOf(z.konu)}. konu · ${esc(z.kavram)}</button>`).join("")}</div></div>` : ""}
        <p class="dk-sonraki">${ICON.tekrar}<span>Bu durağı <b>${tarihYaz(kayit.n)}</b> tekrar tara. Zamanı gelince konu listesinde haber vereceğim.</span></p>
        <div class="siradaki">${durakOyun(d) ? `<span>Sıradaki</span><button class="btn primary" data-goto-s="oyunlar">Oyunlar →</button>` : sinavVar(d) ? `<span>Sıradaki</span><button class="btn primary" data-goto-s="sinav">Sınav Provası →</button>` : siradakiKonuBtn()}</div>
        <div class="row"><button class="btn ghost" data-yeniden>Testi yeniden yap</button><button class="btn ghost" data-goto="hatirla">Hatırla'ya dön</button></div></div>`;
      siradakiKonuBagla(root); const gs = $("[data-goto-s]", root); if (gs) gs.onclick = () => gitSekme(gs.dataset.gotoS);
      $$("[data-git]", root).forEach(b => b.onclick = () => gitKonu(b.dataset.git, b.dataset.kv));
      $("[data-yeniden]", root).onclick = basla;
      $("[data-goto]", root).onclick = () => setTab("hatirla");
    };
    soruAkisi(root, {
      anahtar: "akis:" + S.konu, tur: "tarama", birak: "Sonra devam et",
      hazirla: () => durakSorulari(d).map((it, n) => ({ q: it.q, n, kaynak: it.kaynak })),
      kicker: it => { const konular = [...new Set(it.kaynak.map(x => x.konu))].map(id => `${konuNoOf(id)}. konu`).join(" + "); return `${it.kaynak.length > 1 ? "Konuları birleştir" : "Hatırla"}${konular ? " · " + esc(konular) : ""}`; },
      kavram: it => { const k0 = it.kaynak.find(x => x.kavram) || {}; if (k0.konu && S.cache[k0.konu]) return S.cache[k0.konu].kavramlar.find(y => y.ad === k0.kavram) || null;
        const k1 = (it.kaynak[0] || {}).konu; return it.q.kavram && S.cache[k1] ? S.cache[k1].kavramlar.find(y => y.ad === it.q.kavram) || null : null; },
      sonuc: (box, it, r, yeni) => { if (yeni) it.kaynak.filter(x => x.kavram).forEach(x => TEKRAR.isle(x.konu, x.kavram, r === 1)); if (r !== 1) hatirlat(box, it); },
      giris: (basla, devam) => {
        const kayit = durakKayit.get(S.konu);
        root.innerHTML = `<div class="stage"><div class="kicker">Tarama testi</div><h3>${devam ? "Yarım kalan tarama" : kayit ? "Tekrar tarayalım" : "Neler aklında kalmış?"}</h3>
          ${robotDer(`${devam ? "Taramayı yarıda bırakmıştın. Kaldığın yerden devam edelim." : `${toplam} soru var. Bazıları konulardaki sorulardan, bazıları konuları birleştiren yeni sorular. Her soruda 2 hakkın var. Yanlış yaptığın soru birkaç soru sonra yeniden gelir. Not yok; sonunda hangi konuya tekrar bakman gerektiğini göstereceğim.`}`)}
          ${kayit && !devam ? durakDurum(kayit) : ""}
          <div class="row">${devam ? `<button class="btn primary" data-devam>Kaldığın yerden devam et</button>` : `<button class="btn primary" data-basla>Başla</button>`}${kayit && !devam ? `<button class="btn ghost" data-rapor>Son sonucu gör</button>` : ""}</div></div>`;
        const bb = $("[data-basla]", root); if (bb) bb.onclick = basla;
        const dv = $("[data-devam]", root); if (dv) dv.onclick = devam;
        const rb = $("[data-rapor]", root); if (rb) rb.onclick = () => rapor(kayit, basla);
      },
      bitis: (st, oz, basla) => {
        const asil = st.liste.filter(x => !x.tekrar).sort((a, b) => a.n - b.n);
        const kayit = durakKayit.kaydet(S.konu, asil.map(x => ({ r: st.ilk[x.n] ?? 0, kaynak: x.kaynak })));
        renderNav(); rapor(kayit, basla);
      }
    });
  }

  // ---------- Soru akışı (Test ve Ara Durak taraması) ----------
  // Sorular tek tek gelir; soru ve şık sırası her başlangıçta karışır. İki yanlıştan sonra cevap açıklamasıyla gösterilir ve
  // soru 3 soru sonra şıkları yeniden karışmış olarak tekrar gelir (en çok 2 kez). "Baştan başla" yalnızca bitişte.
  // Durum cihazda tutulur: sayfa yenilense ya da sekme değişse de kaldığı yerden devam eder (baştan başlatarak "hepsi doğru" yapılamaz).
  // İlk deneme sonucu (st.ilk[n]) kalıcıdır; tekrar gelen sorunun sonucu yalnızca st.son'a yazılır.
  const karistir = q => {
    if (qKind(q) !== "secim" || q.ima || !Array.isArray(q.secenekler) || q.secenekler.length < 2) return { ...q };
    const p = shuffle(q.secenekler.map((x, j) => j));
    return { ...q, secenekler: p.map(j => q.secenekler[j]), dogru: p.indexOf(q.dogru), ...(q.tuzak ? { tuzak: q.tuzak.map(t => p.indexOf(t)) } : {}) };
  };
  // ---------- Yanlıştan sonra: açıklamayı okuma beklemesi + "Neden yanlış yaptın?" (ayar: hataDur) ----------
  // Cevabı gösterilen yanlışta ilerleme düğmeleri açıklamanın uzunluğuna göre 5–12 sn kilitli kalır (sayı gösterilmez,
  // dolan çubuk). Sonra Ela dört nedenden birini seçer; seçmeden geçemez. Erken tıklamada robot uyarır. Olay: hata-neden.
  const HATA_NEDEN = [["bilmiyordum", "Bilmiyordum"], ["yanlis-okudum", "Soruyu yanlış okudum"], ["karistirdim", "İki şeyi karıştırdım"], ["acele", "Acele ettim"]];
  const HATA_CEVAP = { bilmiyordum: "Olsun, şimdi öğrendin. Bu soru ileride yine karşına çıkacak; o zaman bileceksin.",
    "yanlis-okudum": "Bir dahakine soruyu sonuna kadar oku. “değildir, yanlıştır” gibi kelimelere özellikle dikkat et.",
    karistirdim: "Açıklamadaki farkı aklında tut. İstersen konuya dönüp iki kavrama yan yana bakabilirsin.",
    acele: "Acele yok! Bir sonraki soruda önce soruyu sonuna kadar oku, sonra cevaba bak." };
  const hataNedenAd = k => (HATA_NEDEN.find(x => x[0] === k) || [])[1] || k;
  // box: kutunun ekleneceği yer; o: {metin, soru, kavram, tur, neden?}; ileri: kilitlenecek düğmeler; bitti(neden)
  function hataDurak(box, o, ileri, bitti) {
    if (o.neden) { box.insertAdjacentHTML("beforeend", `<div class="hn tamam">${robotDer(`<b>Neden yanlış yaptın?</b> “${esc(hataNedenAd(o.neden))}” dedin. ${esc(HATA_CEVAP[o.neden] || "")}`, "kucuk")}</div>`); return; }
    const ms = Math.round(Math.min(12000, Math.max(5000, okumaEsik(kelimeSay(o.metin || "")) * 1000))), bas = simdi();
    box.insertAdjacentHTML("beforeend", `<div class="hn">${robotDer(`<b>Neden yanlış yaptın?</b> Önce açıklamayı dikkatle oku, sonra aşağıdan birini seç.`, "kucuk")}
      <div class="hn-dug bekle" style="--hn-sure:${ms}ms" aria-disabled="true">${HATA_NEDEN.map(([k, a]) => `<button class="btn ghost" type="button" data-hn="${k}">${esc(a)}</button>`).join("")}<i class="hn-cubuk" aria-hidden="true"></i></div></div>`);
    const kutu = box.lastElementChild, dug = $(".hn-dug", kutu);
    let hazir = false, bitmis = false;
    const salla = () => { kutu.classList.remove("salla"); void kutu.offsetWidth; kutu.classList.add("salla"); kutu.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
    const uyar = e => {
      if (bitmis) return;
      e.preventDefault(); e.stopImmediatePropagation(); salla();
      KOC.goster("hata-oku", hazir ? "Geçmeden önce “Neden yanlış yaptın?” sorusuna cevap ver. Hatanı bilmek, aynı hatayı tekrar yapmamanı sağlar."
        : "Bu soruyu yanlış yaptın. Önce açıklamayı oku; aynı hatayı tekrar yapmanı istemem.");
      KAYIT.olay("hata-acele", { soru: kisa(o.soru || ""), kavram: o.kavram || "", hazir });
    };
    ileri.filter(Boolean).forEach(b => { b.classList.add("kilitli"); b.setAttribute("aria-disabled", "true"); b.addEventListener("click", uyar, true); });
    setTimeout(() => { hazir = true; dug.classList.remove("bekle"); dug.removeAttribute("aria-disabled"); }, ms);
    dug.onclick = e => {
      const b = e.target.closest("[data-hn]"); if (!b || bitmis) return;
      if (!hazir) return uyar(e);
      bitmis = true; const n = b.dataset.hn;
      $$("[data-hn]", dug).forEach(x => { x.disabled = x !== b; x.classList.toggle("secili", x === b); });
      kutu.classList.add("tamam");
      $(".rd-metin", kutu).innerHTML = `<b>“${esc(hataNedenAd(n))}”</b> ${esc(HATA_CEVAP[n] || "")}`;
      ileri.filter(Boolean).forEach(x => { x.classList.remove("kilitli"); x.removeAttribute("aria-disabled"); x.removeEventListener("click", uyar, true); });
      KAYIT.olay("hata-neden", { neden: n, soru: kisa(o.soru || ""), kavram: o.kavram || "", tur: o.tur || "", sureSn: Math.round((simdi() - bas) / 1000) });
      bitti && bitti(n);
    };
  }

  function soruAkisi(root, c) {
    const k = key(c.anahtar);
    let st = store.get(k, null);
    const kaydet = () => store.set(k, st);
    const basla = () => {
      const kar = ikizYanyana(shuffle(c.hazirla())), sira = [...kar.filter(x => !x.son), ...kar.filter(x => x.son)];   // "son" (metinli sorular) en sona
      st = { v: 1, bas: simdi(), liste: sira.map(it => ({ ...it, q: karistir(it.q), tekrar: 0 })), i: 0, ilk: {}, son: {}, q: {} };
      kaydet(); KAYIT.olay("test-basla", { tur: c.tur, toplam: st.liste.length }); ciz();
    };
    const ciz = () => {
      const it = st.liste[st.i];
      root.innerHTML = `<div class="stage akis"><div class="progress"><span>Soru ${st.i + 1} / ${st.liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / st.liste.length * 100}%"></i></div></div>
        <div class="kicker">${it.tekrar ? `<span class="tekrar-etiket">${ICON.tekrar}Tekrar geldi · şıklar yer değiştirdi</span>` : c.kicker ? c.kicker(it) : "Soru"}</div>
        <div id="sq">${questionHTML(it.q)}</div><div id="sqEk"></div>
        <div class="stage-nav">${c.birak ? `<button class="btn ghost" data-birak>${esc(c.birak)}</button>` : "<span></span>"}<button class="btn primary" data-sonraki disabled>${st.i === st.liste.length - 1 ? "Sonucu gör" : "Sonraki soru"}</button></div></div>`;
      const qs = st.q[st.i] = st.q[st.i] || { wrong: [], result: undefined }, sonraki = $("[data-sonraki]", root), ek = $("#sqEk", root);
      const bitti = (r, yeni) => {
        sonraki.disabled = false;
        if (yeni) {
          if (!(it.n in st.ilk)) st.ilk[it.n] = r;
          st.son[it.n] = r;
          if (r === 0 && it.tekrar < 2) {
            let yer = Math.min(st.i + 3, st.liste.length);   // tekrar gelen soru bir ikiz çiftinin arasına girmesin
            const iz = x => x && !x.tekrar && x.q && x.q.ikiz; if (yer < st.liste.length && iz(st.liste[yer]) && iz(st.liste[yer - 1]) === iz(st.liste[yer])) yer++;
            st.liste.splice(yer, 0, { ...it, q: karistir(it.q), tekrar: it.tekrar + 1 });
          }
          kaydet();
          sonraki.textContent = st.i === st.liste.length - 1 ? "Sonucu gör" : "Sonraki soru";
        }
        if (r === 0 && it.tekrar < 2) ek.insertAdjacentHTML("afterbegin", `<p class="tekrar-not">${ICON.tekrar}<span>Bu soru birkaç soru sonra yeniden gelecek. Açıklamayı dikkatle oku.</span></p>`);
        c.sonuc && c.sonuc(ek, it, r, yeni);
        if (r === 0 && ayar().hataDur && !(S.data && S.data.dikkat))   // dikkat pilotunda "Neden yanlış yaptın?" yok (bilgi vermiyordu)
          hataDurak(ek, { neden: qs.neden, metin: [it.q.aciklama || "", it.q.soru || ""].join(" "), soru: it.q.soru, kavram: it.q.kavram || it.kavramAd || "", tur: c.tur }, [sonraki], n => { qs.neden = n; kaydet(); });
      };
      wireQuestion($("#sq .q", root), it.q, { state: qs, kavram: c.kavram ? c.kavram(it) : null, tekrar: !!it.tekrar, eski: !!it.eski, davet: true, test: true, onDone: r => bitti(r, true) });
      $("#sq", root).addEventListener("click", () => setTimeout(kaydet, 0));   // yanlış şık / kanıt / ipucu durumu da saklansın
      if (qs.result !== undefined) bitti(qs.result, false);
      sonraki.onclick = () => {
        tts.stop();
        if (st.i < st.liste.length - 1) { st.i++; kaydet(); ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); return; }
        bitir();
      };
      const bk = $("[data-birak]", root); if (bk) bk.onclick = () => { kaydet(); tts.stop(); S.akisBirak = c.anahtar; c.giris(basla, devam); };
    };
    const devam = () => { S.akisBirak = null; ciz(); };
    const bitir = () => {
      const v = Object.values(st.ilk), say = x => v.filter(y => y === x).length;
      const oz = { toplam: v.length, ilk1: say(1), ilk2: say(2), ilk0: say(0), tekrarSoru: st.liste.filter(x => x.tekrar).length, sureDk: +((simdi() - st.bas) / 60000).toFixed(1) };
      const son = st; st = null; try { localStorage.removeItem(k); } catch (e) {}
      KAYIT.olay("test-bitti", { tur: c.tur, ...oz });
      c.bitis(son, oz, basla);
      KOC.ozet();
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    if (st && st.liste && st.i < st.liste.length) {
      if (S.akisBirak === c.anahtar) return c.giris(basla, devam);
      ciz();
      if (st.i > 0 || st.q[0] && st.q[0].wrong && st.q[0].wrong.length) KOC.goster("devam", "Kaldığın yerden devam ediyoruz. Baştan başlamana gerek yok; yanlış yaptığın soru birazdan yine gelecek.");
    } else c.giris(basla, null);
  }

  // =================================================================
  // ---------- Sınav Provası (okul koşulları; Ara Durak ve ünite sonu taramalarında sekme) ----------
  // Soru havuzu: public/<kod>/sinav/u<ünite no>.json → {"sorular": [{id, konu, kavram?, tur, …, aciklama}]}.
  // Türler: secim (4 şık; "onculler" + "kok" ile I–II–III biçimi; "metin"/"tablo" ile paragraf/tablo), dy (Doğru/Yanlış),
  // dytablo (birden çok ifade), bosluk (kelime havuzundan seçerek), kisa (kısa cevap yazma), eslestir (kavram–tanım).
  // İki biçim (veli ayarı sinavAnlik): "hemen göster" (varsayılan) — tek tek, ipucu yok, tek hak, "Cevabı kontrol et" ile anında sonuç ve
  // açıklama; "sonda göster" — okuldaki gibi sorular arasında gidip gelinir, sonuçlar sonda. Sonuçta yanlışlar tek tek incelenir
  // (sinavKontrolHTML + sinavGeriHTML) ve "Yanlışlarını yeniden çöz" turu yapılır. Son prova: ela7:<kod>:sinav-son:<durak>.
  // Her provada havuzdan konulara dengeli soru seçilir; az görülen sorular önce (ela7:<kod>:sinav-gor).
  // Yanlış kavramlar serpiştirilmiş tekrara (TEKRAR) gider. Durum cihazda: ela7:<kod>:sinav:<durakId>.
  // =================================================================
  const ROMA = ["I", "II", "III", "IV", "V"], HARF = "ABCDE";
  const SINAV_TUR = { secim: "Çoktan seçmeli", dy: "Doğru mu, yanlış mı?", dytablo: "Doğru / Yanlış", bosluk: "Boşluk doldurma", kisa: "Kısa cevap", eslestir: "Eşleştirme" };
  const normYazi = s => (S.ders && S.ders.dil === "en" ? String(s ?? "").toLowerCase() : lower(String(s ?? ""))).replace(/[’']/g, "").replace(/[^\p{L}\p{N}\s]/gu, " ").replace(/\s+/g, " ").trim();
  const lev = (a, b) => { const d = [...Array(b.length + 1).keys()]; for (let i = 1; i <= a.length; i++) { let p = d[0]; d[0] = i; for (let j = 1; j <= b.length; j++) { const t = d[j]; d[j] = Math.min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] === b[j - 1] ? 0 : 1)); p = t; } } return d[b.length]; };
  // Kısa cevap: birebir, Türkçe ek almış hâli (en çok 4 harf fazla: "bulutsudur") ya da tek harf yazım hatası (5+ harfli cevapta) kabul.
  // sayi: true → sayısal cevap: yalnızca değeri aynı olan yazım kabul (12 ≠ 125; 0,5 = 1/2)
  const harfSade = s => s.replace(/[çğıöşüâîû]/g, c => ({ ç: "c", ğ: "g", ı: "i", ö: "o", ş: "s", ü: "u", â: "a", î: "i", û: "u" }[c]));
  const kisaKontrol = (q, v) => {
    if (q.sayi) { const t = normSayi(v); if (!t) return { ok: false }; return { ok: [q.yanit, ...(q.kabul || [])].some(h => normSayi(h) === t || ayniSayi(h, t)) }; }
    const t = normYazi(v); if (!t) return { ok: false };
    for (const h of [q.yanit, ...(q.kabul || [])].map(normYazi)) {
      if (t === h || (t.startsWith(h) && t.length - h.length <= 4)) return { ok: true };
      if (h.length >= 5 && lev(t, h) <= 1) return { ok: true, yazim: true };
      const ft = harfSade(t), fh = harfSade(h);   // Türkçe harfsiz yazım (caldiran = çaldıran): kabul, yazım uyarısıyla
      if (ft === fh || (ft.startsWith(fh) && ft.length - fh.length <= 4)) return { ok: true, yazim: true };
    }
    return { ok: false };
  };
  const sinavParca = q => q.tur === "grupla" ? q.kutular.reduce((t, b) => t + b.uyeler.length, 0) : q.tur === "doldur" ? 1 : q.tur === "dytablo" ? q.ifadeler.length : q.tur === "bosluk" ? q.cumleler.length : q.tur === "eslestir" ? q.ciftler.length : 1;
  const sinavDolu = (q, c) => q.tur === "doldur" ? !!c && Object.values(c).some(x => String(x || "").trim()) : c !== undefined && c !== null && c !== "" && (typeof c !== "object" || Object.values(c).filter(x => x !== "" && x !== null && x !== undefined).length >= sinavParca(q));
  function sinavPuan(it, c) {
    const q = it.q;
    if (c === undefined || c === null || c === "" || (typeof c === "object" && !Object.keys(c).length)) return { r: 0, bos: true, kismi: 0 };
    const parca = (n, top) => ({ r: n === top ? 1 : 0, kismi: n / top });
    if (q.tur === "dy") return { r: c === q.dogru ? 1 : 0 };
    if (q.tur === "dytablo") return parca(q.ifadeler.filter((x, i) => c[i] === x.d).length, q.ifadeler.length);
    if (q.tur === "bosluk") return parca(q.cumleler.filter((x, i) => c[i] === x.cevap).length, q.cumleler.length);
    if (q.tur === "eslestir") return parca(q.ciftler.filter((x, i) => +c[i] === i).length, q.ciftler.length);
    if (q.tur === "grupla") { const l = q.kutular.flatMap((b, bi) => b.uyeler.map(m => [m, bi])); return parca(l.filter(([m, bi]) => c[m] === bi).length, l.length); }
    if (q.tur === "doldur") { const l = ddBosluklar(q); return parca(l.filter(x => ddDogru(x.b, c[x.a])).length, l.length); }
    if (q.tur === "kisa") { const k = kisaKontrol(q, c); return { r: k.ok ? 1 : 0, yazim: k.yazim }; }
    return { r: c === q.dogru ? 1 : 0 };
  }
  const tabloHTML = t => t ? `<div class="tablo-wrap"><table class="pasaj-tablo">${t.baslik ? `<caption>${esc(t.baslik)}</caption>` : ""}<thead><tr>${t.basliklar.map(h => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${t.satirlar.map(r => `<tr>${r.map(x => `<td>${rx(String(x))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>` : "";
  const metinHTML = q => gorselHTML(q) + (q.metin || q.tablo ? `<div class="pasaj">${q.metinBaslik ? `<div class="pasaj-bas">${esc(q.metinBaslik)}</div>` : ""}${q.metin ? paragraflar(q.metin).map(p => `<p class="pasaj-p">${p.map(c => rx(cumleMetin(c))).join(" ")}</p>`).join("") : ""}${tabloHTML(q.tablo)}</div>` : "");

  // Yazılı için kâğıt biçimli iki tür (İngilizce Own It d1y1, 10 Kasım 2026; başka veri kullanmıyor):
  // "grupla": {soru, kutular:[{etiket, uyeler}]} kelimeleri kutulara sürükle ya da dokun-yerleştir; cevap {kelime: kutu no}.
  // "doldur": {soru, cumleler:[{c: "… ___ …", b:[{cevap, kabul?, k?, secenekler?}]}]} her ___ bir boşluk; secenekler varsa
  //   daire içine alma düğmeleri, yoksa yazı kutusu; k = kabul edilen kökler (Türkçe anlam). Cevap {"i.j": değer}.
  const ddSade = v => String(v || "").replace(/İ/g, "i").toLowerCase().replace(/[’‘`´]/g, "'").replace(/[ıçğöşüâ]/g, h => "icgosua"["ıçğöşüâ".indexOf(h)]).replace(/[.!?\s]+$/, "").replace(/\s+/g, " ").trim();
  // hepsi: bu köklerin hepsi geçmeli (tam cümle cevaplar; own1 d1y2); k varsa ayrıca biri geçmeli.
  const ddDogru = (b, v) => { const n = ddSade(v); if (!n) return false; const kk = (b.k || []).some(k => n.includes(ddSade(k)));
    if (b.hepsi) return b.hepsi.every(k => n.includes(ddSade(k))) && (!b.k || kk);
    return kk || [b.cevap, ...(b.kabul || [])].some(x => ddSade(x) === n); };
  const ddBosluklar = q => q.cumleler.flatMap((x, i) => x.b.map((b, j) => ({ a: `${i}.${j}`, b })));
  const gruplaHTML = (q, c, sel) => { c = c || {}; const tum = q.kelimeler || q.kutular.flatMap(b => b.uyeler);
    const chip = m => `<span class="chip pick gr-chip${sel === m ? " sel" : ""}" role="button" tabindex="0" draggable="true" data-gm="${esc(m)}">${esc(m)}</span>`;
    return `<div class="q sinav-q"><p class="q-text">${rx(q.soru || "Kelimeleri doğru kutuya yerleştir.")}</p>
      <div class="pool chips gr-pool" data-gk="-1">${tum.filter(m => c[m] === undefined).map(chip).join("") || `<small class="gr-bos">Hepsi yerleştirildi. Kontrol etmeden önce kutulara bir daha bak.</small>`}</div>
      <div class="boxes gr-boxes">${q.kutular.map((b, bi) => `<div class="box gr-box${sel ? " target" : ""}" data-gk="${bi}" role="button" tabindex="0"><div class="lbl">${esc(b.etiket)}</div><div class="chips">${tum.filter(m => c[m] === bi).map(chip).join("")}</div></div>`).join("")}</div>
      <p class="ek">Bir kelimeye dokun, sonra kutusuna dokun (ya da sürükle). Yanlış koyduysan kelimeye dokunup geri al.</p></div>`; };
  const ddSatir = (x, i, c, kontrol) => { let j = -1;
    return x.c.split("___").map(esc).reduce((h, parca, n) => { if (!n) return parca; j++; const b = x.b[j], a = `${i}.${j}`, v = (c || {})[a];
      if (kontrol) { const ok = ddDogru(b, v); return h + (ok ? `<b class="kd-dogru dd-k">${esc(v)}</b>` : `${v ? `<s class="kd-yanlis">${esc(v)}</s> ` : `<span class="kd-bos">boş</span> `}<b class="kd-dogru dd-k">${esc(b.cevap)}</b>`) + parca; }
      const kutu = b.secenekler ? `<span class="dd-daireler">${b.secenekler.map((o, n2) => `${n2 ? `<span class="dd-ayrac">/</span>` : ""}<button type="button" class="dd-daire" data-dd="${a}" data-v="${esc(o)}" aria-pressed="${v === o}">${esc(o)}</button>`).join("")}</span>`
        : `<input class="dd-in${b.genis ? " dd-genis" : ""}" data-dd="${a}" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" value="${esc(v || "")}" size="${Math.max(6, Math.min(14, (b.cevap || "").length + 2))}" aria-label="Boşluk">`;
      return h + kutu + parca; }, ""); };
  const doldurHTML = (q, c, kontrol) => `<div class="q sinav-q${kontrol ? " kontrol" : ""}"><p class="q-text">${rx(q.soru || "Boşlukları doldur.")}</p>
      ${q.kutu ? `<div class="kelime-havuz dd-kutu"><b>${esc(q.kutuBaslik || "Box")}:</b> ${q.kutu.map(w => `<span class="chip">${esc(w)}</span>`).join("")}</div>` : ""}
      <ol class="bosluk-liste dd-liste${kontrol ? " kd-liste" : ""}"${q.harfler ? ` type="a" start="${q.harfBas || 1}"` : ""}>${q.cumleler.map((x, i) => { const ok = kontrol && x.b.every((b, j) => ddDogru(b, (c || {})[`${i}.${j}`]));
        return `<li class="${kontrol ? (ok ? "kd-ok" : "kd-no") : ""}">${kontrol ? (ok ? `<b class="ok-i" aria-label="doğru">✓</b> ` : `<b class="no-i" aria-label="yanlış">✗</b> `) : ""}${ddSatir(x, i, c, kontrol)}</li>`; }).join("")}</ol></div>`;

  function sinavSoruHTML(it, c) {
    const q = it.q;
    if (q.tur === "grupla") return gruplaHTML(q, c, it.sel);
    if (q.tur === "doldur") return doldurHTML(q, c, false);
    if (q.tur === "dy") return `<div class="q sinav-q"><p class="q-text">Aşağıdaki ifade doğru mu, yanlış mı?</p>${gorselHTML(q)}<div class="dy-ifade">${rx(q.ifade)}</div>
      <div class="opts dy-opts"><button class="opt" data-v="1" aria-pressed="${c === true}">Doğru</button><button class="opt" data-v="0" aria-pressed="${c === false}">Yanlış</button></div></div>`;
    if (q.tur === "dytablo") return `<div class="q sinav-q">${metinHTML(q)}<p class="q-text">${rx(q.soru || "Her ifade için Doğru ya da Yanlış seç.")}</p>
      <div class="tablo-wrap"><table class="dy-tablo"><thead><tr><th>İfade</th><th>D</th><th>Y</th></tr></thead><tbody>${q.ifadeler.map((x, i) => `<tr><td>${rx(x.s)}</td>
        <td><button class="dy-b" data-r="${i}" data-v="1" aria-pressed="${(c || {})[i] === true}" aria-label="Doğru">D</button></td><td><button class="dy-b" data-r="${i}" data-v="0" aria-pressed="${(c || {})[i] === false}" aria-label="Yanlış">Y</button></td></tr>`).join("")}</tbody></table></div></div>`;
    if (q.tur === "bosluk") return `<div class="q sinav-q"><p class="q-text">${rx(q.soru || "Cümlelerdeki boşlukları kelime havuzundan uygun olanla doldur.")}</p>
      <div class="kelime-havuz"><b>Kelime havuzu:</b> ${it.havuz.map(w => `<span class="chip">${esc(w)}</span>`).join("")}</div>
      <ol class="bosluk-liste">${q.cumleler.map((x, i) => `<li>${x.c.split("___").map(esc).join(`<select data-b="${i}" aria-label="Boşluk ${i + 1}"><option value="">……</option>${it.havuz.map(w => `<option ${(c || {})[i] === w ? "selected" : ""}>${esc(w)}</option>`).join("")}</select>`)}</li>`).join("")}</ol></div>`;
    if (q.tur === "kisa") return `<div class="q sinav-q">${metinHTML(q)}<p class="q-text">${rx(q.soru)}</p>
      <input class="kisa-in" data-k type="text" ${q.sayi ? `inputmode="decimal"` : ""} autocomplete="off" spellcheck="false" maxlength="60" placeholder="${q.sayi ? "Sayıyı yaz" : "Cevabını yaz"}" value="${esc(c || "")}"><p class="ek">${q.sayi ? "Yalnızca sayıyı yaz (kesir için 3/4, ondalık için 0,5)." : "Bir ya da birkaç kelime yeterli."}</p></div>`;
    if (q.tur === "eslestir") return `<div class="q sinav-q"><p class="q-text">${rx(q.soru || "Kavramları açıklamalarıyla eşleştir.")}</p>
      <ol class="eslestir-sag" type="a">${it.perm.map(j => `<li>${rx(q.ciftler[j].sag)}</li>`).join("")}</ol>
      <div class="eslestir-liste">${q.ciftler.map((x, i) => `<label><span>${rx(x.sol)}</span><select data-e="${i}"><option value="">Seç…</option>${it.perm.map((j, n) => `<option value="${j}" ${(c || {})[i] !== undefined && +(c || {})[i] === j ? "selected" : ""}>${"abcdef"[n]})</option>`).join("")}</select></label>`).join("")}</div></div>`;
    return `<div class="q sinav-q">${metinHTML(q)}<p class="q-text">${soruMetni(q)}</p>
      ${q.onculler ? `<ol class="oncul">${q.onculler.map((o, i) => `<li><b>${ROMA[i]}.</b> ${rx(o)}</li>`).join("")}</ol>${q.kok ? `<p class="q-text oncul-kok">${soruMetni({ soru: q.kok })}</p>` : ""}` : ""}
      <div class="opts">${q.secenekler.map((x, j) => `<button class="opt" data-o="${j}" aria-pressed="${c === j}">${HARF[j]}) ${fx(esc(String(x)))}</button>`).join("")}</div></div>`;
  }
  // Cevabın ve doğru cevabın düz yazısı (sonuç satırları ve kayıt için)
  const sinavCevapYazi = (q, c) => c === undefined || c === null || c === "" ? "boş" : q.tur === "secim" ? `${HARF[c]}) ${q.secenekler[c]}` : q.tur === "dy" ? (c ? "Doğru" : "Yanlış") : String(c);
  const sinavDogruYazi = q => q.tur === "secim" ? `${HARF[q.dogru]}) ${q.secenekler[q.dogru]}` : q.tur === "dy" ? (q.dogru ? "Doğru" : "Yanlış") : q.tur === "kisa" ? q.yanit : "";
  // Kontrol edilmiş soru: kilitli ve renkli görünüm (yeşil doğru, kırmızı Ela'nın yanlışı)
  function sinavKontrolHTML(it, c, p) {
    const q = it.q, o = c || {}, isr = ok => ok ? `<b class="ok-i" aria-label="doğru">✓</b>` : `<b class="no-i" aria-label="yanlış">✗</b>`;
    const bosMu = v => v === undefined || v === null || v === "";
    if (q.tur === "dy") return `<div class="q sinav-q kontrol"><p class="q-text">Aşağıdaki ifade doğru mu, yanlış mı?</p>${gorselHTML(q)}<div class="dy-ifade">${rx(q.ifade)}</div>
      <div class="opts dy-opts">${[true, false].map(v => `<div class="opt${v === q.dogru ? " right" : c === v ? " wrong" : " soluk"}">${v ? "Doğru" : "Yanlış"}</div>`).join("")}</div>
      ${!p.r && q.duzeltme ? `<p class="kd-duz"><b>Doğrusu:</b> ${rx(q.duzeltme)}</p>` : ""}</div>`;
    if (q.tur === "dytablo") return `<div class="q sinav-q kontrol">${metinHTML(q)}<p class="q-text">${rx(q.soru || "Her ifade için Doğru ya da Yanlış seç.")}</p>
      <div class="tablo-wrap"><table class="dy-tablo kd-tablo"><thead><tr><th>İfade</th><th>Senin</th><th>Doğrusu</th></tr></thead><tbody>${q.ifadeler.map((x, i) => { const ok = o[i] === x.d;
        return `<tr class="${ok ? "kd-ok" : "kd-no"}"><td>${rx(x.s)}</td><td>${bosMu(o[i]) ? "–" : o[i] ? "D" : "Y"} ${isr(ok)}</td><td><b>${x.d ? "D" : "Y"}</b></td></tr>`; }).join("")}</tbody></table></div></div>`;
    if (q.tur === "bosluk") return `<div class="q sinav-q kontrol"><p class="q-text">${rx(q.soru || "Cümlelerdeki boşlukları kelime havuzundan uygun olanla doldur.")}</p>
      <ol class="bosluk-liste kd-liste">${q.cumleler.map((x, i) => { const ok = o[i] === x.cevap;
        return `<li class="${ok ? "kd-ok" : "kd-no"}">${isr(ok)} ${x.c.split("___").map(esc).join(ok ? `<b class="kd-dogru">${esc(x.cevap)}</b>` : `${bosMu(o[i]) ? `<span class="kd-bos">boş</span>` : `<s class="kd-yanlis">${esc(o[i])}</s>`} <b class="kd-dogru">${esc(x.cevap)}</b>`)}</li>`; }).join("")}</ol></div>`;
    if (q.tur === "eslestir") return `<div class="q sinav-q kontrol"><p class="q-text">${rx(q.soru || "Kavramları açıklamalarıyla eşleştir.")}</p>
      <ul class="kd-liste kd-eslestir">${q.ciftler.map((x, i) => { const ok = !bosMu(o[i]) && +o[i] === i;
        return `<li class="${ok ? "kd-ok" : "kd-no"}">${isr(ok)} <span><b>${rx(x.sol)}</b> → ${rx(x.sag)}${ok ? "" : `<small>Senin seçtiğin: ${bosMu(o[i]) ? "boş" : rx(q.ciftler[+o[i]].sag)}</small>`}</span></li>`; }).join("")}</ul></div>`;
    if (q.tur === "doldur") return doldurHTML(q, c, true);
    if (q.tur === "grupla") { const l = q.kutular.flatMap((b, bi) => b.uyeler.map(m => [m, bi]));
      return `<div class="q sinav-q kontrol"><p class="q-text">${rx(q.soru || "Kelimeleri doğru kutuya yerleştir.")}</p><div class="boxes gr-boxes">${q.kutular.map((b, bi) => `<div class="box gr-box"><div class="lbl">${esc(b.etiket)}</div><div class="chips">${b.uyeler.map(m => `<span class="chip ${o[m] === bi ? "okc" : "gr-no"}">${o[m] === bi ? "✓" : "✗"} ${esc(m)}</span>`).join("")}</div></div>`).join("")}</div>
        ${l.some(([m, bi]) => o[m] !== bi) ? `<p class="sg-not">✗ olanları yanlış kutuya koymuştun; burada doğru kutularında görünüyorlar.</p>` : ""}</div>`; }
    if (q.tur === "kisa") return `<div class="q sinav-q kontrol">${metinHTML(q)}<p class="q-text">${rx(q.soru)}</p>
      <div class="kd-kisa ${p.r ? "kd-ok" : "kd-no"}">${isr(!!p.r)} Yazdığın: <b>${esc(bosMu(c) ? "boş" : c)}</b></div></div>`;
    return `<div class="q sinav-q kontrol">${metinHTML(q)}<p class="q-text">${soruMetni(q)}</p>
      ${q.onculler ? `<ol class="oncul">${q.onculler.map((x, i) => `<li><b>${ROMA[i]}.</b> ${rx(x)}</li>`).join("")}</ol>${q.kok ? `<p class="q-text oncul-kok">${soruMetni({ soru: q.kok })}</p>` : ""}` : ""}
      <div class="opts">${q.secenekler.map((x, j) => `<div class="opt${j === q.dogru ? " right" : c === j ? " wrong" : " soluk"}">${HARF[j]}) ${fx(esc(String(x)))}</div>`).join("")}</div></div>`;
  }
  // Kontrolden sonra: doğru/yanlış, "Senin cevabın / Doğru cevap" ve robotun "Neden?" açıklaması
  function sinavGeriHTML(it, c, p, konuBtn) {
    const q = it.q, tek = ["secim", "dy", "kisa"].includes(q.tur);
    const bas = p.r ? `<div class="sg-bas ok">✓ Doğru!${p.yazim ? ` <small>Yazımına dikkat: “${esc(q.yanit)}”</small>` : ""}</div>`
      : `<div class="sg-bas no">${p.bos ? "Boş bıraktın." : p.kismi ? "Bir kısmı yanlış." : "✗ Yanlış."}</div>`;
    const satir = p.r ? "" : tek ? `<div class="sg-satirlar"><div class="sg-s no"><span>Senin cevabın</span><b>${fx(esc(sinavCevapYazi(q, c)))}</b></div><div class="sg-s ok"><span>Doğru cevap</span><b>${fx(esc(sinavDogruYazi(q)))}</b></div></div>`
      : `<p class="sg-not">Kırmızı ✗ olanlar yanlış; doğrusu yeşil yazıyor.</p>`;
    return `<div class="sg ${p.r ? "ok" : "no"}">${bas}${satir}${q.aciklama ? robotDer(`<b>Neden?</b> ${rx(q.aciklama)}`, "kucuk") : ""}
      ${!p.r && konuBtn && q.kavram ? `<div class="row"><button class="btn ghost" data-git="${esc(q.konu)}" data-kv="${esc(q.kavram)}">Konuda bak: ${esc(q.kavram)}</button></div>` : ""}</div>`;
  }
  // Soru girdilerini bağla (şık, D/Y, seçme kutusu, kısa cevap); al() o anki cevap, yaz(v) yeni cevap
  function sinavGirdi(ss, q, al, yaz) {
    const obj = () => ({ ...(al() || {}) });
    if (q.tur === "grupla") {
      let sel = null;
      const ciz = () => { ss.innerHTML = gruplaHTML(q, al(), sel); };
      const koy = (m, bi) => { const c = obj(); if (bi < 0) delete c[m]; else c[m] = bi; sel = null; yaz(c); ciz(); };
      // Havuzdaki kelime: seç (ya da seçimi değiştir). Seçiliyken kutuya (içindeki bir kelimeye de) dokunmak: oraya koy.
      // Seçim yokken kutudaki kelimeye dokunmak: havuza geri al.
      ss.onclick = e => { const ch = e.target.closest("[data-gm]"), bx = e.target.closest("[data-gk]"), gk = bx ? +bx.dataset.gk : null;
        if (ch && gk === -1) { sel = sel === ch.dataset.gm ? null : ch.dataset.gm; return ciz(); }
        if (sel && bx) return koy(sel, gk);
        if (ch && (al() || {})[ch.dataset.gm] !== undefined) return koy(ch.dataset.gm, -1); };
      ss.ondragstart = e => { const ch = e.target.closest("[data-gm]"); if (ch) e.dataTransfer.setData("text/plain", ch.dataset.gm); };
      ss.ondragover = e => { if (e.target.closest("[data-gk]")) e.preventDefault(); };
      ss.ondrop = e => { const bx = e.target.closest("[data-gk]"), m = e.dataTransfer.getData("text/plain"); if (bx && m) { e.preventDefault(); koy(m, +bx.dataset.gk); } };
      return;
    }
    if (q.tur === "doldur") {
      ss.onclick = e => { const d = e.target.closest(".dd-daire"); if (!d) return; const c = obj(); c[d.dataset.dd] = d.dataset.v;
        $$(`.dd-daire[data-dd="${d.dataset.dd}"]`, ss).forEach(x => x.setAttribute("aria-pressed", x === d)); yaz(c); };
      ss.oninput = e => { const i = e.target.closest(".dd-in"); if (!i) return; const c = obj(); c[i.dataset.dd] = i.value; yaz(c); };
      ss.onkeydown = e => { const i = e.target.closest(".dd-in"); if (!i || e.key !== "Enter") return; e.preventDefault(); const l = $$(".dd-in", ss), n = l.indexOf(i); if (l[n + 1]) l[n + 1].focus(); };
      const ilk = $(".dd-in", ss); if (ilk && !ilk.value) ilk.focus({ preventScroll: true });
      return;
    }
    ss.onclick = e => {
      const o = e.target.closest(".opt"); if (o) { $$(".opt", ss).forEach(x => x.setAttribute("aria-pressed", x === o)); yaz(q.tur === "dy" ? o.dataset.v === "1" : +o.dataset.o); return; }
      const b = e.target.closest(".dy-b"); if (b) { const c = obj(); c[b.dataset.r] = b.dataset.v === "1"; $$(`.dy-b[data-r="${b.dataset.r}"]`, ss).forEach(x => x.setAttribute("aria-pressed", x === b)); yaz(c); }
    };
    ss.onchange = e => {
      const s1 = e.target.closest("[data-b]"); if (s1) { const c = obj(); c[s1.dataset.b] = s1.value; yaz(c); }
      const s2 = e.target.closest("[data-e]"); if (s2) { const c = obj(); c[s2.dataset.e] = s2.value === "" ? "" : +s2.value; yaz(c); }
    };
    const ki = $("[data-k]", ss); if (ki) { ki.oninput = () => yaz(ki.value); ki.focus(); }
  }
  // Tek soru, anında sonuç: cevapla → "Cevabı kontrol et" → renkli çözüm + açıklama (yanlışta okuma beklemesi ve "Neden?")
  // a: {it, ust, kicker, ileriEt, konuBtn, cevap(), kontrol(), neden(), onYaz(v), onKontrol(p), onNeden(n), onIleri()}
  function sinavTek(root, a) {
    const it = a.it, q = it.q;
    const ciz = () => {
      const k = a.kontrol(), c = a.cevap(), p = k ? sinavPuan(it, c) : null;
      root.innerHTML = `<div class="stage sinav anlik">${a.ust}<div class="kicker">${a.kicker}</div>
        <div id="ss">${k ? sinavKontrolHTML(it, c, p) : sinavSoruHTML(it, c)}</div><div id="sgBox">${k ? sinavGeriHTML(it, c, p, a.konuBtn) : ""}</div>
        <div class="stage-nav">${k ? `<span></span><button class="btn primary" data-ileri>${esc(a.ileriEt)}</button>`
          : `<button class="btn ghost" data-gec>Bilmiyorum, geç</button><button class="btn primary" data-kontrol ${sinavDolu(q, c) ? "" : "disabled"}>Cevabı kontrol et</button>`}</div></div>`;
      if (k) {
        const ileri = $("[data-ileri]", root), gitler = $$("[data-git]", root);
        ileri.onclick = () => { tts.stop(); a.onIleri(); };
        gitler.forEach(b => b.onclick = () => gitKonu(b.dataset.git, b.dataset.kv));
        if (!p.r && ayar().hataDur && !a.beklemesiz) hataDurak($("#sgBox", root), { neden: a.neden(), metin: `${q.aciklama || ""} ${sinavDogruYazi(q)}`, soru: q.soru || q.ifade || q.kok || "", kavram: q.kavram, tur: "sinav-" + q.tur }, [ileri, ...gitler], n => a.onNeden(n));
        return;
      }
      const kb = $("[data-kontrol]", root);
      sinavGirdi($("#ss", root), q, a.cevap, v => { a.onYaz(v); kb.disabled = !sinavDolu(q, v); });
      const kontrolEt = () => { tts.stop(); a.onKontrol(sinavPuan(it, a.cevap())); ciz(); const sg = $("#sgBox", root); if (sg) sg.scrollIntoView({ block: "nearest", behavior: "smooth" }); };
      kb.onclick = kontrolEt;
      $("[data-gec]", root).onclick = () => { a.onYaz(undefined); kontrolEt(); };
    };
    ciz();
  }
  // Yeniden çözmek için soruyu tazele: şıklar, kelime havuzu ve eşleştirme sırası yeniden karışır
  const sinavTazele = it => ({ q: it.q.tur === "secim" && !it.q.onculler ? karistir(it.q) : { ...it.q }, ...(it.havuz ? { havuz: shuffle(it.havuz) } : {}), ...(it.perm ? { perm: shuffle(it.perm) } : {}) });

  const sinavDosya = id => { const t = allTopics().find(k => k.id === id); if (!t) return null; const u = S.ders.uniteler[t.ui]; return `sinav/u${u.no ?? t.ui + 1}.json`; };
  async function sinavYukle(id) {
    const f = sinavDosya(id); S.havuz = S.havuz || {};
    if (!f || f in S.havuz) return;
    try { const r = await fetch(f, { cache: "no-cache" }); S.havuz[f] = r.ok ? await r.json() : null; } catch (e) { S.havuz[f] = null; }
  }
  const sinavHavuz = d => { const h = (S.havuz || {})[sinavDosya(S.konu)]; return h && h.sorular ? h.sorular.filter(q => (d.kapsar || []).includes(q.konu)) : []; };
  const sinavVar = d => sinavHavuz(d).length >= 8;

  function sinavSec(havuz, n) {
    const gor = store.get(key("sinav-gor"), {}) || {}, konular = [...new Set(havuz.map(q => q.konu))];
    const grup = konular.map(k => shuffle(havuz.filter(q => q.konu === k)).sort((a, b) => (gor[a.id] || 0) - (gor[b.id] || 0)));
    const sec = []; for (let t = 0; sec.length < n && grup.some(g => g.length); t++) { const g = grup[t % grup.length]; if (g.length) sec.push(g.shift()); }
    return shuffle(sec).map(q => {
      const it = { q: q.tur === "secim" && !q.onculler ? karistir(q) : { ...q } };
      if (q.tur === "bosluk") it.havuz = shuffle([...new Set([...q.cumleler.map(x => x.cevap), ...(q.havuz || [])])]);
      if (q.tur === "eslestir") it.perm = shuffle(q.ciftler.map((x, i) => i));
      return it;
    });
  }

  function renderSinav(root) {
    const d = S.durakAsil || S.data, k = key("sinav:" + S.konu), sk = key("sinav-son:" + S.konu), havuz = sinavHavuz(d);
    let st = store.get(k, null), onay = false;
    const kaydet = () => store.set(k, st);
    const n = Math.min(havuz.length, d.sinavSoru || ((d.kapsar || []).length >= 5 ? 20 : 15));
    const ilerlemeHTML = (i, top, ad = "Soru") => `<div class="progress"><span>${ad} ${i + 1} / ${top}</span><div class="bar"><i style="width:${(i + 1) / top * 100}%"></i></div></div>`;
    const basla = () => { st = { v: 2, mod: ayar().sinavAnlik ? "anlik" : "sonda", bas: simdi(), liste: sinavSec(havuz, n), i: 0, cevap: {}, kontrol: {}, neden: {}, log: {} }; kaydet(); KAYIT.olay("sinav-basla", { toplam: st.liste.length, mod: st.mod }); ciz(); };
    const soruOlay = (it, c, p, ek = {}) => { const q = it.q;
      KAYIT.olay("sinav-soru", { soru: kisa(q.soru || q.ifade || q.kok || ""), tur: "sinav-" + q.tur, sonuc: p.r, kismi: p.kismi, bos: !!p.bos, kavram: q.kavram || "", kaynakKonu: q.konu, id: q.id,
        cevap: kisa(c === undefined ? "" : typeof c === "object" ? JSON.stringify(c) : sinavCevapYazi(q, c), 50), ...ek }); };
    const yanlislar = sonK => sonK.p.map((x, j) => j).filter(j => !sonK.p[j].r);
    const bekliyor = sonK => !!sonK && yanlislar(sonK).length > 0 && !(sonK.yeniden && sonK.yeniden.bitti);
    const giris = () => {
      const gec = store.get(key("sinavlar:" + S.konu), []), son = gec[gec.length - 1], sonK = store.get(sk, null), anlik = ayar().sinavAnlik;
      root.innerHTML = `<div class="stage"><div class="kicker">Sınav Provası</div><h3>Okuldaki gibi bir deneme</h3>
        ${robotDer(anlik ? `${n} soru. Okuldaki gibi ipucu yok, her soruda tek hakkın var. Cevabını seçip “Cevabı kontrol et”e dokununca doğru mu yanlış mı hemen görürsün. Yanlış yaptığında açıklamayı dikkatle oku. Acele yok; her soruyu sonuna kadar oku.`
          : `${n} soru. Okuldaki sınavlar gibi: ipucu yok, her soruda tek cevap, doğru mu yanlış mı sonunda görürsün. Sorular arasında gidip gelebilir, cevabını değiştirebilirsin. Acele yok; her soruyu sonuna kadar oku.`)}
        <ul class="sinav-turler">${[...new Set(havuz.map(q => q.tur))].map(t => `<li>${esc(SINAV_TUR[t] || t)}</li>`).join("")}</ul>
        ${son ? `<div class="dk-durum"><b>Son provan:</b> ${tarihYaz(son.t)} · ${son.dogru} / ${son.toplam} doğru${son.yeniden ? ` · yanlışlarını yeniden çözünce ${son.yeniden.dogru} / ${son.yeniden.toplam}` : ""}${gec.length > 1 ? ` · ${gec.length}. prova` : ""}</div>` : ""}
        <div class="row">${bekliyor(sonK) ? `<button class="btn primary" data-sonuc>Son provanın yanlışlarına dön</button><button class="btn ghost" data-basla>Yeni prova başlat</button>`
          : `<button class="btn primary" data-basla>${son ? "Yeni prova başlat" : "Başla"}</button>${sonK ? `<button class="btn ghost" data-sonuc>Son sonucu gör</button>` : ""}`}</div>
        <p class="ek">Her provada sorular değişir; daha önce görmediğin sorular önce gelir.</p></div>`;
      $("[data-basla]", root).onclick = basla;
      const sb = $("[data-sonuc]", root); if (sb) sb.onclick = () => sonucCiz(sonK);
    };
    // Anında sonuç: tek tek, geri dönülmez
    const cizAnlik = () => {
      const i = st.i, it = st.liste[i], son = i === st.liste.length - 1;
      sinavTek(root, { it, ust: ilerlemeHTML(i, st.liste.length), kicker: `Sınav Provası · ${esc(SINAV_TUR[it.q.tur] || "")}`, ileriEt: son ? "Sonucu gör" : "Sonraki soru",
        cevap: () => st.cevap[i], kontrol: () => !!st.kontrol[i], neden: () => st.neden[i],
        onYaz: v => { if (v === undefined) delete st.cevap[i]; else st.cevap[i] = v; kaydet(); },
        onKontrol: p => { st.kontrol[i] = true; st.log[i] = true; kaydet(); soruOlay(it, st.cevap[i], p); },
        onNeden: x => { st.neden[i] = x; kaydet(); },
        onIleri: () => { if (son) return bitir(); st.i++; kaydet(); cizAnlik(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } });
    };
    // Sonda göster (okul koşulu): sorular arasında gidip gelinir, sonuç sonda
    const cizSonda = () => {
      const it = st.liste[st.i], son = st.i === st.liste.length - 1;
      root.innerHTML = `<div class="stage sinav"><div class="sinav-ust"><span>Soru ${st.i + 1} / ${st.liste.length}</span>
          <div class="sinav-noktalar" aria-label="Sorular">${st.liste.map((x, j) => `<button data-sg="${j}" class="${sinavDolu(x.q, st.cevap[j]) ? "dolu" : ""}${j === st.i ? " su" : ""}" aria-label="Soru ${j + 1}">${j + 1}</button>`).join("")}</div></div>
        <div class="kicker">Sınav Provası · ${esc(SINAV_TUR[it.q.tur] || "")}</div>
        <div id="ss">${sinavSoruHTML(it, st.cevap[st.i])}</div>
        <div class="stage-nav"><button class="btn ghost" data-sonce ${st.i === 0 ? "disabled" : ""}>← Önceki</button>${son ? `<button class="btn primary" data-sbitir>Sınavı bitir</button>` : `<button class="btn primary" data-ssonra>Sonraki →</button>`}</div>
        ${son ? "" : `<div class="sinav-bitir"><button class="btn ghost" data-sbitir>Sınavı bitir</button></div>`}<p class="ek sinav-uyari" id="sUyari"></p></div>`;
      const q = it.q;
      sinavGirdi($("#ss", root), q, () => st.cevap[st.i], v => { st.cevap[st.i] = v; kaydet(); const nb = $(`[data-sg="${st.i}"]`, root); if (nb) nb.classList.toggle("dolu", sinavDolu(q, v)); onay = false; $("#sUyari", root).textContent = ""; });
      const git = j => { tts.stop(); st.i = j; kaydet(); cizSonda(); root.scrollIntoView({ block: "start", behavior: "smooth" }); };
      $$("[data-sg]", root).forEach(b => b.onclick = () => git(+b.dataset.sg));
      const on = $("[data-sonce]", root); if (on) on.onclick = () => git(st.i - 1);
      const sn = $("[data-ssonra]", root); if (sn) sn.onclick = () => git(st.i + 1);
      $$("[data-sbitir]", root).forEach(b => b.onclick = () => {
        const bos = st.liste.filter((x, j) => !sinavDolu(x.q, st.cevap[j])).length;
        if (bos && !onay) { onay = true; $("#sUyari", root).innerHTML = `<b>${bos} soru boş ya da yarım.</b> Numaralardan boş olanlara dönebilirsin. Yine de bitirmek için “Sınavı bitir”e bir daha dokun.`; return; }
        bitir();
      });
    };
    const ciz = () => (st.mod === "anlik" ? cizAnlik : cizSonda)();
    const bitir = () => {
      const p = st.liste.map((it, j) => sinavPuan(it, st.cevap[j])), dogru = p.filter(x => x.r).length, bos = p.filter(x => x.bos).length, toplam = st.liste.length;
      const sureDk = +((simdi() - st.bas) / 60000).toFixed(1);
      const gor = store.get(key("sinav-gor"), {}) || {};
      st.liste.forEach((it, j) => {
        const q = it.q; gor[q.id] = (gor[q.id] || 0) + 1;
        if (q.kavram) TEKRAR.isle(q.konu, q.kavram, !!p[j].r);
        if (!(st.log || {})[j]) soruOlay(it, st.cevap[j], p[j]);
      });
      store.set(key("sinav-gor"), gor);
      const gec = store.get(key("sinavlar:" + S.konu), []); gec.push({ t: gun(), dogru, toplam, bos, sureDk, mod: st.mod || "sonda" }); store.set(key("sinavlar:" + S.konu), gec.slice(-20));
      KAYIT.olay("sinav-bitti", { tur: "sinav", dogru, toplam, bos, sureDk, mod: st.mod || "sonda" });
      const sonK = { t: simdi(), mod: st.mod || "sonda", liste: st.liste, cevap: st.cevap, neden: st.neden || {}, p, incelendi: st.mod === "anlik", yeniden: null };
      store.set(sk, sonK);
      st = null; try { localStorage.removeItem(k); } catch (e) {}
      sonucCiz(sonK);
      renderNav();
    };
    const sonucCiz = sonK => {
      const p = sonK.p, toplam = p.length, dogru = p.filter(x => x.r).length, bos = p.filter(x => x.bos).length, kism = p.filter(x => !x.r && x.kismi > 0).length, yan = toplam - dogru - bos - kism;
      const yl = yanlislar(sonK), y = sonK.yeniden, bekle = bekliyor(sonK);
      const konular = [...new Set(sonK.liste.map(x => x.q.konu))].sort((a, b) => konuNoOf(a) - konuNoOf(b));
      const satir = konular.map(id => {
        const ilg = sonK.liste.map((x, j) => ({ x, r: p[j].r })).filter(z => z.x.q.konu === id), dg = ilg.filter(z => z.r).length, k_ = S.cache[id];
        const durum = dg === ilg.length ? "tamam" : dg / ilg.length >= .5 ? "orta" : "eksik";
        return `<div class="hz-satir ${durum}"><span class="hz-ik" aria-hidden="true">${durum === "tamam" ? "✓" : durum === "orta" ? "~" : "!"}</span>
          <span class="hz-ad"><b>${konuNoOf(id)}. ${esc(k_ ? k_.baslik : id)}</b><small>${dg} / ${ilg.length} doğru</small></span>
          <button class="btn ghost" data-git="${esc(id)}">Konuya git</button></div>`;
      }).join("");
      const oran = dogru / toplam;
      const mesaj = (oran >= .85 ? "Harika! Okul sınavına hazırsın gibi görünüyor." : oran >= .6 ? "İyi gidiyorsun, emeğine sağlık." : "Emek verdin, bu önemli. Okul soruları zor olabilir; yanlışlar öğrenmenin parçası.")
        + (!yl.length ? " Hepsi doğru!" : !sonK.incelendi ? " Önce yanlışlarını tek tek inceleyelim, sonra onları yeniden çözeceksin."
          : y && y.bitti ? ` Yanlışlarını yeniden çözdün: ${y.dogru} / ${y.toplam} doğru. ${y.dogru < y.toplam ? "Yanlış kalanlar birkaç gün sonra Isınma'da yeniden karşına çıkacak." : "Hepsini düzelttin!"}`
          : " Şimdi yanlış yaptığın soruları bir kez daha çöz; öğrendiğini görelim.");
      root.innerHTML = `<div class="stage"><div class="kicker">Sınav Provası · Sonuç</div><h3>${toplam} sorudan ${dogru} doğru</h3>${robotDer(mesaj)}
        <div class="done-stats"><div class="stat"><b>${dogru}</b><span>doğru</span></div>${kism ? `<div class="stat"><b>${kism}</b><span>kısmen doğru</span></div>` : ""}<div class="stat"><b>${yan}</b><span>yanlış</span></div>${bos ? `<div class="stat"><b>${bos}</b><span>boş</span></div>` : ""}${y && y.bitti ? `<div class="stat"><b>${y.dogru} / ${y.toplam}</b><span>yeniden çözünce</span></div>` : ""}</div>
        ${yl.length ? `<div class="sy-kart"><div class="kicker">Yanlışların · ${yl.length} soru</div><div class="row">${!sonK.incelendi ? `<button class="btn primary" data-incele>Yanlışlarını incele (${yl.length})</button>`
          : y && y.bitti ? `<button class="btn ghost" data-incele>Yanlışlarına bir daha bak</button>`
          : `<button class="btn primary" data-yeniden>${y ? "Yeniden çözmeye devam et" : `Yanlışlarını yeniden çöz (${yl.length})`}</button><button class="btn ghost" data-incele>Yanlışlarına bir daha bak</button>`}</div></div>` : ""}
        <div class="kicker">Konulara göre</div><div class="hz-rapor">${satir}</div>
        ${dogru ? `<details class="sy-dogru"><summary>Doğru yaptıkların (${dogru})</summary><ul>${sonK.liste.map((it, j) => p[j].r ? `<li><b class="ok-i">✓</b> ${esc(kisa(it.q.soru || it.q.ifade || it.q.kok || SINAV_TUR[it.q.tur], 90))}</li>` : "").join("")}</ul></details>` : ""}
        ${bekle ? "" : `<div class="siradaki">${siradakiKonuBtn()}</div>`}
        <div class="row"><button class="btn ghost" data-yeni>Yeni prova</button><button class="btn ghost" data-goto="hatirla">Hatırla'ya dön</button></div></div>`;
      $$("[data-git]", root).forEach(b => b.onclick = () => gitKonu(b.dataset.git, b.dataset.kv));
      $("[data-yeni]", root).onclick = basla; $("[data-goto]", root).onclick = () => gitSekme("hatirla");
      const ib = $("[data-incele]", root); if (ib) ib.onclick = () => incele(sonK, 0);
      const yb = $("[data-yeniden]", root); if (yb) yb.onclick = () => yeniden(sonK);
      if (!bekle) siradakiKonuBagla(root);
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    // Yanlışları tek tek incele (her ekranda bir soru)
    const incele = (sonK, m) => {
      const yl = yanlislar(sonK), j = yl[m], it = sonK.liste[j], c = sonK.cevap[j], p = sonK.p[j], son = m === yl.length - 1;
      root.innerHTML = `<div class="stage sinav anlik">${ilerlemeHTML(m, yl.length, "Yanlış")}<div class="kicker">Yanlışlarını incele · ${esc(SINAV_TUR[it.q.tur] || "")}</div>
        <div id="ss">${sinavKontrolHTML(it, c, p)}</div><div id="sgBox">${sinavGeriHTML(it, c, p, true)}</div>
        <div class="stage-nav"><button class="btn ghost" data-geri>← Sonuca dön</button><button class="btn primary" data-ileri>${son ? "İncelemeyi bitir" : "Sonraki yanlış →"}</button></div></div>`;
      const ileri = $("[data-ileri]", root), gitler = $$("[data-git]", root);
      gitler.forEach(b => b.onclick = () => gitKonu(b.dataset.git, b.dataset.kv));
      $("[data-geri]", root).onclick = () => { tts.stop(); sonucCiz(sonK); };
      ileri.onclick = () => {
        tts.stop();
        if (!son) { incele(sonK, m + 1); root.scrollIntoView({ block: "start", behavior: "smooth" }); return; }
        if (!sonK.incelendi) { sonK.incelendi = true; store.set(sk, sonK); KAYIT.olay("sinav-inceleme", { toplam: yl.length }); }
        sonucCiz(sonK);
      };
      if (ayar().hataDur) hataDurak($("#sgBox", root), { neden: sonK.neden[j], metin: `${it.q.aciklama || ""} ${sinavDogruYazi(it.q)}`, soru: it.q.soru || it.q.ifade || it.q.kok || "", kavram: it.q.kavram, tur: "sinav-" + it.q.tur }, [ileri, ...gitler], x => { sonK.neden[j] = x; store.set(sk, sonK); });
    };
    // Yanlışları yeniden çöz: şıklar karışık, tek hak; yine yanlışsa kavram zayıf listesine bir daha işlenir
    const yeniden = sonK => {
      if (!sonK.yeniden) { sonK.yeniden = { bas: simdi(), liste: shuffle(yanlislar(sonK)).map(j => sinavTazele(sonK.liste[j])), i: 0, cevap: {}, kontrol: {}, neden: {}, bitti: false }; store.set(sk, sonK); }
      const y = sonK.yeniden, kay = () => store.set(sk, sonK);
      const ciz_ = () => {
        const i = y.i, it = y.liste[i], son = i === y.liste.length - 1;
        sinavTek(root, { it, ust: ilerlemeHTML(i, y.liste.length), kicker: `Yanlışlarını yeniden çöz · ${esc(SINAV_TUR[it.q.tur] || "")}`, ileriEt: son ? "Bitir" : "Sonraki soru", konuBtn: true,
          cevap: () => y.cevap[i], kontrol: () => !!y.kontrol[i], neden: () => y.neden[i],
          onYaz: v => { if (v === undefined) delete y.cevap[i]; else y.cevap[i] = v; kay(); },
          onKontrol: p => { y.kontrol[i] = true; kay(); soruOlay(it, y.cevap[i], p, { yeniden: true }); if (!p.r && it.q.kavram) TEKRAR.isle(it.q.konu, it.q.kavram, false); },
          onNeden: x => { y.neden[i] = x; kay(); },
          onIleri: () => { if (son) return bitirY(); y.i++; kay(); ciz_(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } });
      };
      const bitirY = () => {
        y.toplam = y.liste.length; y.dogru = y.liste.filter((it, i) => sinavPuan(it, y.cevap[i]).r).length; y.bitti = true; kay();
        const gec = store.get(key("sinavlar:" + S.konu), []); if (gec.length) { gec[gec.length - 1].yeniden = { dogru: y.dogru, toplam: y.toplam }; store.set(key("sinavlar:" + S.konu), gec); }
        KAYIT.olay("sinav-yeniden", { dogru: y.dogru, toplam: y.toplam });
        sonucCiz(sonK); renderNav();
      };
      if (y.i >= y.liste.length) return bitirY();
      ciz_();
    };
    if (!havuz.length) { root.innerHTML = `<div class="notice">Bu durak için sınav sorusu henüz yok.</div>`; return; }
    if (st && st.liste && st.liste.length) { st.mod = st.mod || "sonda"; st.kontrol = st.kontrol || {}; st.neden = st.neden || {}; st.log = st.log || {}; ciz(); } else giris();
  }

  // ---------- Test ----------
  // Öğrenci modu: sorular tek tek (soruAkisi). Sınıf modu: bütün sorular tek sayfada, "Cevabı göster" ile (öğretmen tahtada kullanır).
  const ogrenBitti = id => { if (store.get(key("ogren-bitti:" + id), false)) return true; const d = S.cache[id]; return !!d && ogrenPos(d, id) >= buildSteps(d).length - 1; };
  function renderTest(root) {
    const d = S.data;
    if (document.body.classList.contains("sinif")) return renderTestListe(root);
    if (!d.sorular || !d.sorular.length) { root.innerHTML = `<div class="notice">Bu konunun testi yok.</div>`; return; }
    if (ayar().ogrenKilit && !ogrenBitti(S.konu)) {
      root.innerHTML = `<div class="stage"><div class="kicker">Test</div><h3>Önce Öğren'i bitirelim</h3>${robotDer(`Test, Öğren bölümünü bitirince açılır. Kaldığın adımdan devam edebilirsin.`)}<div class="row"><button class="btn primary" data-goto="ogren">Öğren'e git</button></div></div>`;
      $("[data-goto]", root).onclick = () => setTab("ogren"); return;
    }
    soruAkisi(root, {
      anahtar: "akis:test:" + S.konu, tur: "test",
      hazirla: () => [...(d.dikkat && d.metinli && d.metinli.length   // metinli sorular kısa soruların yerine geçer; toplam soru sayısı aynı
          ? [...testSec(d.sorular, Math.max(1, (d.testSoru || d.sorular.length) - d.metinli.length)), ...d.metinli.map((q, i) => ({ q, n: 500 + i, son: true }))]
          : d.dikkat && d.testSoru && d.testSoru < d.sorular.length   // metinli bölümü yok ama havuz ikizlerle büyüdü (Türkçe): kanıtlı sorular hep sorulur
            ? testSec(d.sorular, d.testSoru, kanitli)
            : d.sorular.map((q, n) => ({ q, n }))),
        ...(d.eskiKonu === false || S.ders.eskiKonu === false ? [] : TEKRAR.sec(2, new Set((S.isinma && S.isinma[S.konu] || []).map(x => x.q.soru)))).map((x, i) => ({ q: x.q, n: 1000 + i, eski: true, konu: x.konu, kavramAd: x.kavram.ad }))],
      kicker: it => it.eski ? `<span class="eski-etiket">${ICON.tekrar}Eski konudan · ${konuNoOf(it.konu)}. konu</span>` : "Konu testi",
      kavram: it => it.eski ? ((S.cache[it.konu] || {}).kavramlar || []).find(x => x.ad === it.kavramAd) || null : it.q.kavram ? d.kavramlar.find(x => x.ad === it.q.kavram) || null : null,
      sonuc: (box, it, r, yeni) => { if (yeni && it.eski) TEKRAR.isle(it.konu, it.kavramAd, r === 1); },
      giris: (basla, devam) => {
        const gec = store.get(key("testler:" + S.konu), []), ilk = gec[0], son = gec[gec.length - 1];
        root.innerHTML = `<div class="stage"><div class="kicker">Konu testi</div><h3>${d.testSoru || d.sorular.length} soru</h3>
          ${robotDer(`Sorular tek tek gelecek. Her soruda 2 hakkın var; ilk yanlışta ipucu gelir. Yanlış yaptığın soru birkaç soru sonra, şıkları yer değiştirmiş olarak yeniden gelir.${d.eskiKonu !== false && S.ders.eskiKonu !== false && TEKRAR.oncekiler().length ? " Araya önceki konulardan 2 soru da karışacak." : ""} Test, hepsini doğru yapınca biter.`)}
          ${son ? `<div class="dk-durum"><b>İlk çözüşün:</b> ${tarihYaz(ilk.t)} · ${ilk.ilk1} / ${ilk.toplam} ilk denemede doğru${gec.length > 1 ? `<br><b>Son çözüşün:</b> ${tarihYaz(son.t)} · ${son.ilk1} / ${son.toplam} ilk denemede doğru` : ""}</div>` : ""}
          <div class="row">${devam ? `<button class="btn primary" data-devam>Kaldığın yerden devam et</button>` : `<button class="btn primary" data-basla>${son ? "Testi yeniden çöz" : "Başla"}</button>`}</div></div>`;
        const bb = $("[data-basla]", root); if (bb) bb.onclick = basla;
        const dv = $("[data-devam]", root); if (dv) dv.onclick = devam;
      },
      bitis: (st, oz, basla) => {
        const gec = store.get(key("testler:" + S.konu), []); gec.push({ t: gun(), ...oz }); store.set(key("testler:" + S.konu), gec.slice(-20));
        renderNav();
        const esik = tamamEsik(), oran = oz.toplam ? oz.ilk1 / oz.toplam : 0, tamam = oran >= esik - 1e-9, gerek = Math.ceil(oz.toplam * esik - 1e-9);
        // Dikkat pilotu: sorunun kalbini ilk dokunuşta bulduğu sorulardaki başarı (yalnız veri bunu gösteriyorsa)
        let kn = 0, km = 0;
        if (d.dikkat) st.liste.forEach((x, i) => { if (x.tekrar) return; const q = st.q[i]; if (q && (q.kalp === 1 || q.ne === 1)) { kn++; if (st.ilk[x.n] === 1) km++; } });
        const kalpKart = kn >= 4 && km / kn >= 0.7 ? `<div class="kalp-kart">${robotDer(`Bu testte <b>ne istendiğini ilk seferde bulduğun ${kn} sorunun ${km} tanesini</b> ilk denemede doğru yaptın. Soruyu anlayınca doğru cevap geliyor!`, "kucuk")}</div>` : "";
        const tikNot = tamam ? `<div class="tik-not ok"><span class="tik tik-tamam" aria-hidden="true">✓</span><span><b>Konu tamamlandı!</b> Konu listesinde bu konunun yanında artık yeşil tik var.</span></div>`
          : `<div class="tik-not"><span class="tik tik-ogrendi" aria-hidden="true">✓</span><span>Yeşil tik için ilk denemede en az <b>${gerek} / ${oz.toplam}</b> soruyu bulman gerekiyor; sen <b>${oz.ilk1}</b> buldun. Testi yeniden çözerek yeşil tiki kazanabilirsin.</span></div>`;
        // Odaklı mod: ilk denemede bulunamayan soruların kavramları (eski konudan gelenler dahil) kısa tekrar olarak gösterilir
        const zayif = [];
        st.liste.filter(x => !x.tekrar && st.ilk[x.n] !== 1).forEach(x => {
          const kv = x.eski ? ((S.cache[x.konu] || {}).kavramlar || []).find(y => y.ad === x.kavramAd) : d.kavramlar.find(y => y.ad === x.q.kavram);
          if (kv && !zayif.includes(kv)) zayif.push(kv);
        });
        if (ayar().hedefliTekrar && !tamam && zayif.length && !document.body.classList.contains("sinif")) {
          KAYIT.olay("hedefli-tekrar", { kavramlar: zayif.map(k => k.ad), oran: +oran.toFixed(2), esik });
          const ms = Math.round(Math.min(25000, zayif.reduce((a, k) => a + Math.max(3000, okumaEsik(kelimeSay([k.aciklama, k.akilda])) * 1000), 0)));
          root.innerHTML = `<div class="stage"><div class="kicker">Konu testi · Kısa tekrar</div><h3>Önce şu ${zayif.length} kavrama bir daha bakalım</h3>
            ${robotDer(`İlk denemede ${oz.toplam} sorudan ${oz.ilk1} tanesini buldun. Yanlış yaptığın soruların kavramları aşağıda. Her kartı dikkatle oku, sonra testi yeniden çöz. Bu sefer yeşil tiki kazanabilirsin!`)}
            ${tikNot}
            <div class="cards hedefli">${zayif.map(k => `<article class="card">${k.svg}<div><h4 style="color:${esc(k.renk || "inherit")}"${isEn() ? ' lang="en"' : ""}>${adHTML(k)}</h4><p>${rx(k.aciklama)}</p>${formulHTML(k.formul)}<span class="key"><b>Akılda kalsın</b>${rx(k.akilda)}</span></div></article>`).join("")}</div>
            <div class="kb-not" style="--kb-sure:${ms}ms"><span>Kartları oku; “Testi yeniden çöz” düğmesi birazdan açılır.</span><i class="kb-cubuk" aria-hidden="true"></i></div>
            <div class="row"><button class="btn primary kilitli" aria-disabled="true" data-yeniden>Testi yeniden çöz</button><button class="btn ghost" data-goto="bak">Konuya Bak'ta incele</button></div></div>`;
          const yb = $("[data-yeniden]", root); let acik = false;
          yb.onclick = () => { if (acik) return basla(); const n = $(".kb-not", root); n.classList.remove("salla"); void n.offsetWidth; n.classList.add("salla"); };
          setTimeout(() => { acik = true; if (yb.isConnected) { yb.classList.remove("kilitli"); yb.removeAttribute("aria-disabled"); const n = $(".kb-not", root); if (n) n.classList.add("bitti"); } }, ms);
          $("[data-goto]", root).onclick = () => gitSekme("bak");
          return;
        }
        const msg = !oz.ilk0 && !oz.ilk2 ? "Hepsini ilk denemede buldun. Çok dikkatli çalıştın!"
          : !oz.ilk0 ? "Hepsini buldun! Bazılarında ipucunu ya da ikinci hakkını iyi kullandın."
          : "Hepsini tamamladın! Yanlış yaptığın sorular tekrar geldiğinde üzerinde çalıştın. Düzeltmek de öğrenmek.";
        root.innerHTML = `<div class="stage"><div class="kicker">Konu testi · Sonuç</div><h3>${oz.toplam} sorunun hepsini tamamladın!</h3>${robotDer(`${msg}`)}
          <div class="done-stats"><div class="stat"><b>${oz.ilk1}</b><span>ilk denemede doğru</span></div><div class="stat"><b>${oz.ilk2}</b><span>ipucuyla / ikinci denemede</span></div><div class="stat"><b>${oz.ilk0}</b><span>tekrar gelince çalıştın</span></div></div>
          ${tikNot}${kalpKart}
          ${gec.length > 1 ? `<p class="ek">İlk çözüşünde ${gec[0].ilk1} / ${gec[0].toplam} soruyu ilk denemede bulmuştun.</p>` : ""}
          <div class="siradaki">${siradakiKonuBtn()}</div>
          <div class="row"><button class="btn ghost" data-goto="tekrar">${tekrarVar() ? "Tekrar'a dön" : "Konuya Bak'a dön"}</button><button class="btn ghost" data-yeniden>Testi yeniden çöz</button></div></div>`;
        $("[data-goto]", root).onclick = () => gitSekme(tekrarVar() ? "tekrar" : "bak"); siradakiKonuBagla(root);
        $("[data-yeniden]", root).onclick = basla;
      }
    });
  }
  function renderTestListe(root) {
    const d = S.data;
    root.innerHTML = `<div class="scorebar"><span id="score"></span><div class="meter"><i id="meter"></i></div><button class="btn" id="qreset">Baştan başla</button></div>
      <p class="ek" style="margin:0">Sınıf modu: seçenek seçilince cevap gizli kalır, "Cevabı göster" ile açılır.</p>
      <div class="tests">${d.sorular.map((q, i) => `<div class="card-q" data-q="${i}">${questionHTML(q, i + 1)}</div>`).join("")}</div>`;
    let first = 0, answered = 0;
    const upd = () => { $("#score", root).textContent = `${first} / ${d.sorular.length} ilk denemede doğru · ${answered} cevaplandı`; $("#meter", root).style.width = (first / d.sorular.length * 100) + "%"; };
    const kvBul = q => q.kavram ? d.kavramlar.find(k => k.ad === q.kavram) : null;
    $$(".card-q", root).forEach(el => wireQuestion($(".q", el), d.sorular[+el.dataset.q], { kavram: kvBul(d.sorular[+el.dataset.q]), classMode: qKind(d.sorular[+el.dataset.q]) === "secim", onDone: r => { answered++; if (r === 1) first++; upd(); } }));
    $("#qreset", root).onclick = () => renderTestListe(root);
    upd();
  }

  // ---------- Okuma Atölyesi (ders.json "atolye": true → ./atolye.json; adres #atolye) ----------
  // Dersten bağımsız okuma becerisi: 4 uzunluk seviyesi; bir turda seviyenin "turMetin" kadar metni (en az oynananlar önce).
  // Uzun metin "bolumler" ile parça parça okunur (her parçadan sonra durak sorusu), "sorular" bütün metin için sorulur.
  // Seviye açma: o seviyede en az 2 tur ve son 2 turda doğru oranı (ipucuyla doğru dahil) ≥ %80. Kayıt cihazda: ela7:<kod>:atolye.
  const ATOLYE_KV = { ad: "Okuma Dedektifi", aciklama: "1) Soru ne istiyor? 2) Anahtar kelime ne? 3) Kanıt nerede? 4) Şıkları ele.", akilda: "Sor, bul, kanıtla, ele" };
  const ATOLYE_ESIK = .8, ATOLYE_MIN_TUR = 2;
  const atolyeKayit = {
    get() { const k = store.get(key("atolye"), null) || {}; return { sev: k.sev || {}, metin: k.metin || {} }; },
    set(v) { store.set(key("atolye"), v); }
  };
  const sonIki = (s, m = ATOLYE_MIN_TUR) => { const t = (s && s.turlar || []).slice(-m), d = t.reduce((a, x) => a + x.d, 0), n = t.reduce((a, x) => a + x.n, 0); return { tur: (s && s.turlar || []).length, oran: n ? d / n : null }; };
  const sevAcik = (A, k, i) => i === 0 || !!(k.sev[A.seviyeler[i - 1].no] || {}).gecti;
  const yuzde = x => "%" + Math.round(x * 100);
  const sEk = (n, ek) => "S" + n + ({ i: { 1: "'i", 2: "'yi", 3: "'ü", 4: "'ü" }, de: { 1: "'de", 2: "'de", 3: "'te", 4: "'te" } }[ek][n] || "");

  async function openAtolye() {
    tts.stop();
    if (!S.atolye) {
      try { const r = await fetch("atolye.json", { cache: "no-cache" }); if (!r.ok) throw 0; S.atolye = await r.json(); }
      catch (e) { $("#content").innerHTML = `<div class="notice">Okuma Atölyesi açılamadı. İnternet bağlantını kontrol edip sayfayı yenile.</div>`; return; }
    }
    yazilidanCik();
    S.konu = "atolye"; S.data = null; S.durakAsil = null; S.botBaslik = "Okuma Atölyesi"; renderNav();
    if (location.hash.slice(1) !== "atolye") history.replaceState(null, "", "#atolye");
    $$(".head-actions a[href='#atolye']").forEach(a => a.setAttribute("aria-pressed", "true"));
    $("#content").innerHTML = `<section class="konu-head atolye-head"><div class="meta"><span>${esc(S.ders.ders)}</span><span class="pill">${ICON.okuma}Her gün biraz</span></div>
      <h2>${esc(S.atolye.baslik || "Okuma Atölyesi")}</h2></section><div class="panel" id="panel"></div>`;
    atolyeAna($("#panel"));
    S.seritGuncelle && S.seritGuncelle();
    S.onKonu && S.onKonu();
  }

  function atolyeAna(root) {
    const A = S.atolye, k = atolyeKayit.get();
    S.konu = "atolye"; S.botBaslik = "Okuma Atölyesi"; S.onKonu && S.onKonu();
    const kart = (sv, i) => {
      const acik = sevAcik(A, k, i), s = k.sev[sv.no] || {}, si = sonIki(s), n = sv.metinler.length;
      const durum = s.gecti ? `<span class="sev-rozet">✓ Geçtin</span>` : !acik ? `<span class="sev-rozet kilit">Kilitli</span>` : "";
      const bilgi = !acik ? `${sEk(A.seviyeler[i - 1].no, "de")} 2 tur ve ${yuzde(ATOLYE_ESIK)} doğruya ulaşınca açılır.`
        : si.tur === 0 ? "Henüz tur yok. Hadi başlayalım!"
        : `${si.tur} tur · son ${Math.min(si.tur, ATOLYE_MIN_TUR)} turda ${yuzde(si.oran)} doğru${s.gecti ? "" : si.tur < ATOLYE_MIN_TUR ? ` · bir tur daha` : si.oran < ATOLYE_ESIK ? ` · hedef ${yuzde(ATOLYE_ESIK)}` : ""}`;
      return `<div class="sev-kart${acik ? "" : " kilitli"}${s.gecti ? " gecti" : ""}">
        <div class="sev-no">S${sv.no}</div>
        <div class="sev-bilgi"><div class="sev-ad"><b>${esc(sv.ad)}</b>${durum}</div><small>${esc(sv.uzunluk)} · ${n} metin · turda ${Math.min(sv.turMetin || 3, n)} metin</small>
          ${acik && si.oran !== null ? `<div class="sev-bar" aria-hidden="true"><i style="width:${Math.round(si.oran * 100)}%"></i><b style="left:${ATOLYE_ESIK * 100}%"></b></div>` : ""}
          <span class="sev-not">${bilgi}</span></div>
        ${acik ? `<button class="btn${s.gecti ? " ghost" : " primary"}" data-sev="${i}">Tur başlat</button>` : ""}</div>`;
    };
    root.innerHTML = `<section>${robotDer(`${rx(A.giris || "")}`, "buyuk")}</section>
      <section class="facts atolye-adim"><div class="eyebrow">Okuma Dedektifi · Sor, bul, kanıtla, ele</div>
        <ol><li><b>Soru ne istiyor?</b> Soru kökünü oku. Kırmızı kelimeler olumsuz: dikkat!</li><li><b>Anahtar kelime ne?</b></li><li><b>Kanıt nerede?</b> Cevabı gösteren cümleye dokun.</li><li><b>Şıkları ele:</b> metinde yazan / metinden çıkarılabilen / metinde olmayan.</li></ol></section>
      <div class="sev-liste">${A.seviyeler.map(kart).join("")}</div>`;
    $$("[data-sev]", root).forEach(b => b.onclick = () => atolyeTur(root, +b.dataset.sev));
  }

  function atolyeTur(root, si) {
    const A = S.atolye, sv = A.seviyeler[si], k = atolyeKayit.get();
    const say = id => k.metin[id] || 0;
    const metinler = shuffle(sv.metinler).sort((a, b) => say(a.id) - say(b.id)).slice(0, sv.turMetin || 3);
    const liste = [];
    metinler.forEach((m, mi) => {
      const ust = { metin: mi, toplamMetin: metinler.length, m };
      if (m.bolumler) {
        m.bolumler.forEach((b, bi) => (b.sorular || []).forEach(q => liste.push({ ...ust, etiket: `Bölüm ${bi + 1} / ${m.bolumler.length} · durak sorusu`,
          o: { ...q, metin: b.metin, tablo: b.tablo, metinBaslik: `${m.baslik} · Bölüm ${bi + 1}` } })));
        (m.sorular || []).forEach(q => liste.push({ ...ust, etiket: "Bütün metin", o: { ...q, metin: m.bolumler.map(b => b.metin), tablo: m.tablo || (m.bolumler.find(b => b.tablo) || {}).tablo, metinBaslik: m.baslik } }));
      } else (m.sorular || []).forEach(q => liste.push({ ...ust, etiket: "", o: { ...q, metin: m.metin, tablo: m.tablo, metinBaslik: m.baslik } }));
    });
    const st = { i: 0, q: [], sonuc: [] };
    const ciz = () => {
      const it = liste[st.i], son = st.i === liste.length - 1, m = it.m;
      S.konu = "atolye:" + m.id; S.botBaslik = "Okuma Atölyesi: " + m.baslik; S.onKonu && S.onKonu();
      root.innerHTML = `<div class="stage atolye-stage"><div class="progress"><span>Soru ${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">S${sv.no} · Metin ${it.metin + 1} / ${it.toplamMetin}${m.alan ? " · " + esc(m.alan) : ""}${it.etiket ? " · " + esc(it.etiket) : ""}</div>
        <div id="aq">${questionHTML(it.o)}</div>
        <div class="stage-nav"><button class="btn ghost" data-bitir>Turu bırak</button><button class="btn primary" data-sonraki disabled>${son ? "Sonucu gör" : "Sonraki soru"}</button></div></div>`;
      st.q[st.i] = st.q[st.i] || { wrong: [], result: undefined };
      const qs = st.q[st.i], sonraki = $("[data-sonraki]", root);
      wireQuestion($("#aq .q", root), it.o, { state: qs, kavram: ATOLYE_KV, onDone: r => { st.sonuc[st.i] = { r, kanit: qs.kanit }; sonraki.disabled = false; } });
      if (qs.result !== undefined) sonraki.disabled = false;
      sonraki.onclick = () => { tts.stop(); if (!son) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else bitir(); };
      $("[data-bitir]", root).onclick = () => { tts.stop(); atolyeAna(root); };
    };
    const bitir = () => {
      const kk = atolyeKayit.get(), s = kk.sev[sv.no] = kk.sev[sv.no] || { turlar: [], gecti: false };
      const d = st.sonuc.filter(x => x && x.r > 0).length, n = liste.length, c = v => st.sonuc.filter(x => x && x.r === v).length;
      const kn = st.sonuc.filter(x => x && x.kanit !== undefined), k1 = kn.filter(x => x.kanit === 1).length;
      s.turlar = [...s.turlar, { t: Date.now(), d, n }].slice(-10);
      metinler.forEach(m => kk.metin[m.id] = (kk.metin[m.id] || 0) + 1);
      const si2 = sonIki(s), yeniAcildi = !s.gecti && si2.tur >= ATOLYE_MIN_TUR && si2.oran >= ATOLYE_ESIK;
      if (yeniAcildi) s.gecti = true;
      atolyeKayit.set(kk); KAYIT.olay("atolye-tur", { seviye: sv.no, dogru: d, toplam: n });
      const sonraki = A.seviyeler[si + 1], oran = d / n;
      const mesaj = yeniAcildi ? (sonraki ? `Harika! ${sEk(sv.no, "i")} geçtin, S${sonraki.no} açıldı. Daha uzun metinlere hazırsın.` : "Harika! En uzun metinleri de geçtin. Artık gerçek bir okuma dedektifisin.")
        : oran >= ATOLYE_ESIK ? (si2.tur < ATOLYE_MIN_TUR ? "Çok iyi! Bir tur daha bu kadar dikkatli okursan sonraki seviye açılacak." : "Çok iyi! Dikkatlice okudun.")
        : "İyi çalıştın. Kanıt cümlesini bulmak zaman ister. Bir tur daha yaparsan daha kolay gelecek.";
      root.innerHTML = `<div class="stage"><div class="kicker">Okuma Atölyesi · S${sv.no} · Tur sonucu</div><h3>${yeniAcildi ? "Yeni seviye açıldı!" : oran >= ATOLYE_ESIK ? "Dikkatli okudun!" : "Tur bitti!"}</h3>${robotDer(`${mesaj}`)}
        <div class="done-stats"><div class="stat"><b>${c(1)}</b><span>ilk denemede doğru</span></div><div class="stat"><b>${c(2)}</b><span>ipucuyla doğru</span></div><div class="stat"><b>${c(0)}</b><span>birlikte öğrendik</span></div>${kn.length ? `<div class="stat"><b>${k1} / ${kn.length}</b><span>kanıtı ilk dokunuşta buldun</span></div>` : ""}</div>
        <p class="ek">Bu seviyede ${si2.tur} tur · son ${Math.min(si2.tur, ATOLYE_MIN_TUR)} turda ${yuzde(si2.oran)} doğru${s.gecti ? "" : ` · sonraki seviye için 2 tur ve ${yuzde(ATOLYE_ESIK)}`}.</p>
        <div class="row">${yeniAcildi && sonraki ? `<button class="btn primary" data-yeni>${sEk(sonraki.no, "i")} dene</button>` : ""}<button class="btn${yeniAcildi && sonraki ? " ghost" : " primary"}" data-tekrar>Bir tur daha</button><button class="btn ghost" data-ana>Seviyelere dön</button></div></div>`;
      $("[data-tekrar]", root).onclick = () => atolyeTur(root, si);
      $("[data-ana]", root).onclick = () => atolyeAna(root);
      const yb = $("[data-yeni]", root); if (yb) yb.onclick = () => atolyeTur(root, si + 1);
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    ciz();
  }

  // =================================================================
  // ---------- Yazılıya Hazırlık (ders.json "yazili": [{id, baslik, dosya}]; veri public/<kod>/yazili/<id>.json) ----------
  // Okulun seçtiği MEB senaryosuna göre: Harita → Hatırla → Cevap Kalıpları → MEB Soruları (önce ısınma/iskele, sonra yazarak
  // cevap; "Benzerini çöz" ikizleri) → Kuark'ın Hatası → Prova Yazılıları (ekranda ya da kâğıtta; rubrikle puan).
  // Açık uçlu cevaplar anahtar köklerle otomatik işaretlenir, Ela kendisi onaylar (yapay zekâ yok; robot paneli gizlenir).
  // Kayıt: ela7:<kod>:yazili:<id> (kaz: kazanım denemeleri, meb, ikizGor, prova, hatirla, kalip, kuark);
  // ekranda prova taslağı ela7:<kod>:yazili-taslak:<id>:<prova>. Olaylar: yazili-ac, yazili-madde, yazili-prova, yazili-kuark.
  // =================================================================
  const YZ = { d: null, id: null };
  const yzHtml = s => esc(s).replace(/&lt;(\/?)b&gt;/g, "<$1b>");          // veri metninde yalnız <b> izinli
  const yzDuz = s => String(s ?? "").replace(/<[^>]+>/g, "");
  const YZ_HARF = { ı: "i", ç: "c", ğ: "g", ö: "o", ş: "s", ü: "u", â: "a", î: "i", û: "u" };
  const yzSade = s => String(s ?? "").replace(/[−–]/g, "-").replace(/-\s+(?=\d)/g, "-").replace(/\s*\/\s*/g, "/").replace(/I/g, "ı").replace(/İ/g, "i").toLocaleLowerCase("tr").replace(/[ıçğöşüâîû]/g, c => YZ_HARF[c]).normalize("NFD").replace(/[̀-ͯ]/g, "");
  // Sıra anahtarı: her öğe (alternatif kökler) bir öncekinden sonra geçmeli (araclar/yazili/yazili.py sira_tamam ile aynı)
  const yzSira = (t, sira) => { let i = 0; for (const alt of sira) { const y = alt.map(x => t.indexOf(yzSade(x), i)).filter(v => v >= 0); if (!y.length) return false; i = Math.min(...y) + 1; } return true; };
  // Basamak 2 parça kontrolü (araclar/yazili/yazili.py parca_ok ile aynı): k kökü / hepsi (bütün gruplar) / sira / serbest (boş olmasın)
  const yzParcaOk = (p, v) => { const t = yzSade(v).trim(); if (!t) return false; if (p.serbest) return t.length >= 3;
    if (p.hepsi) return p.hepsi.every(g => g.some(x => t.includes(yzSade(x)))); if (p.sira) return yzSira(t, p.sira); return (p.k || []).some(x => t.includes(yzSade(x))); };
  const yzVar = (metin, a) => { const t = yzSade(metin); return a.sira ? yzSira(t, a.sira) : (a.k || []).some(x => t.includes(yzSade(x))); };
  const yzKayit = {
    get() { const v = store.get(key("yazili:" + YZ.id), null) || {}; return { kaz: {}, meb: {}, ikizGor: {}, prova: {}, hatirla: {}, ...v }; },
    set(v) { store.set(key("yazili:" + YZ.id), v); }
  };
  // Öncelik (Kemal, 3 Kasım 2026; her derste kullanılabilir): MEB sorusunda "oncelik": 3 banko (kaçırma), 2 puan topla, 1 bir adımını yaz.
  const YZ_ONC = { 3: ["★★★", "Banko", "Kaçırma: tam puan hedefi"], 2: ["★★", "Puan topla", "Çoğunu al"], 1: ["★", "Bir adım yaz", "İlk adımı yazmak bile puan getirir"] };
  const yzOncVar = () => YZ.d.mebSorular.some(q => q.oncelik);
  const yzOncRozet = (q, uzun) => { const o = q && YZ_ONC[q.oncelik]; return o ? `<span class="yz-onc yz-onc${q.oncelik}" title="${o[2]}">${o[0]} ${o[1]}</span>${uzun ? ` <small class="yz-onc-not">${o[2]}</small>` : ""}` : ""; };
  const yzKaz = kod => YZ.d.kazanimlar.find(k => k.kod === kod) || { kisa: kod, kod, maddeler: [], renk: "#5a6280" };
  const yzKazEkle = (k, kod, r, kaynak) => { (k.kaz[kod] = k.kaz[kod] || []).push({ t: Date.now(), r: +r.toFixed(2), kaynak }); k.kaz[kod] = k.kaz[kod].slice(-12); };
  // Yanlış defteri: tam puan almayan maddeler. Anahtar "meb|m3|a", "ikiz|m3i1|b", "prova|p1|2|a"; tam yapılınca silinir.
  const yzEksikYaz = (k, anahtar, r, kazanim) => { k.eksik = k.eksik || {}; if (r >= 1) delete k.eksik[anahtar]; else k.eksik[anahtar] = { r: +r.toFixed(2), t: Date.now(), kazanim }; };
  const yzEksikSay = () => Object.keys(yzKayit.get().eksik || {}).length;
  // Anahtardan soruyu bul: {q (gövde: metin, svg, kazanim), m (madde), ana (MEB sorusu, ikizde ana), baslik}
  function yzEksikBul(anahtar) {
    const [tur, id, a, b] = anahtar.split("|"), D = YZ.d;
    if (tur === "prova") { const p = D.provalar.find(x => x.id === id), q = p && p.sorular[+a], m = q && q.maddeler.find(x => x.harf === b); return m && { q, m, baslik: `${p.ad} · Soru ${+a + 1}${b}` }; }
    for (const ana of D.mebSorular) {
      const q = tur === "meb" ? (ana.id === id ? ana : null) : (ana.ikizler || []).find(z => z.id === id);
      if (q) { const m = q.maddeler.find(x => x.harf === a); return m && { q: { ...q, kazanim: q.kazanim || ana.kazanim }, m, ana, baslik: tur === "meb" ? `${yzSoruE()} ${ana.no}${a}` : `${yzSoruE()} ${ana.no} benzeri · ${a}` }; }
    }
    return null;
  }
  const yzHazir = kod => { const l = (yzKayit.get().kaz[kod] || []).slice(-4); return l.length ? l.reduce((a, x) => a + x.r, 0) / l.length : null; };
  const yzYuzde = r => r === null || r === undefined ? "–" : "%" + Math.round(r * 100);
  const yzHalka = r => `<span class="yz-halka${r === null ? " bos" : r >= .8 ? " iyi" : r >= .5 ? " orta" : " zayif"}" style="--p:${r === null ? 0 : Math.round(r * 100)}">${yzYuzde(r)}</span>`;
  const yzSoruSay = () => Object.values(YZ.d.dagilim || {}).reduce((a, b) => a + b, 0);
  const yzUst = (baslik, ck) => ck ? `<div class="yz-h1-sat"><h1 class="yz-h1">${esc(baslik)}</h1><button class="btn ghost yz-ck-b" data-ck="${ck}">${ICON.yazdir}Çalışma kâğıdı</button></div>` : `<h1 class="yz-h1">${esc(baslik)}</h1>`;
  const yzGorsel = q => q.svg ? `<div class="q-gorsel">${q.svg}</div>` : "";
  // İngilizce yazılı (veride sozluk varsa): altı noktalı kelimeye dokununca Türkçesi çıkar (glossify, Oku ve Dinle ile aynı), metin İngilizce sesle dinlenir.
  // Prova sınav gibi kalsın diye orada ikisi de kapalı (yzMetin(q, true)).
  const yzEnMetin = q => q.metin.map((p, i) => (i ? p : p.replace(/\s*\([^()]*\)/g, "")).replace(/_{2,}/g, ", ")).join(" ");   // ilk satırdaki Türkçe yönerge parantezi okunmaz
  const yzMetin = (q, sade) => { if (!(q.metin || []).length) return ""; const soz = !sade && isEn() && YZ.d.sozluk;
    return `<div class="pasaj${soz ? " yz-sozluklu" : ""}">${q.metin.map(p => `<p class="pasaj-p">${soz ? glossify(p, soz) : esc(p)}</p>`).join("")}${soz ? `<div class="q-listen"><button class="say-en big" type="button" data-say-en="${esc(yzEnMetin(q))}" ${tts.en ? "" : "hidden"}>${ICON.ses}<span>Dinle</span></button><button class="say-en slow" type="button" data-say-en="${esc(yzEnMetin(q))}" data-slow ${tts.en ? "" : "hidden"}>${ICON.yavas}<span>Yavaş</span></button></div>` : ""}</div>`; };
  // İngilizce derste Hatırla kartını okurken İngilizce parçalar (kalın ve tırnaklı, Türkçe harfsiz) İngilizce sesle okunur.
  const yzEnParca = x => /[çğıöşüÇĞİÖŞÜ]/.test(x) ? x : `{{${x.replace(/\s*(?:\/|→|\+)\s*/g, ", ")}}}`;
  const yzOkuSes = s => isEn() ? yzDuz(String(s).replace(/<b>(.*?)<\/b>/g, (m, x) => yzEnParca(x)).replace(/“([^”]+)”/g, (m, x) => x.includes("{{") ? m : yzEnParca(x))) : yzDuz(s);
  const yzOkuKelime = w => { if (!isEn()) return w; const [a, ...b] = String(w).split(/\s*=\s*/); return b.length ? `{{${a}}}, ${b.join(" ")}` : yzEnParca(w); };
  const yzKonuAd = id => (allTopics().find(t => t.id === id) || {}).baslik || id;
  // Ders defterine bağlantı yalnız özetin yetmediği yerde ve yeni sekmede: yazılıdaki yer kaybolmaz
  const yzDefterLink = z => (z.konular || []).length ? `<p class="yz-defter">Kartta yoksa konuyu ders defterinde aç (yeni sekmede): ${z.konular.map(c => `<a href="${esc(location.pathname)}#${esc(c)}" target="_blank" rel="noopener">${esc(yzKonuAd(c))}</a>`).join(", ")}</p>` : "";
  // Dersin robotu (Fen: Kuark, Teknoloji ve Tasarım: Fikri…) ve soru bölümünün adı veriden: soruBaslik / soruEtiket / soruGiris
  const yzBot = () => (S.ders.bot && S.ders.bot.ad) || "Kuark";
  // İngilizce adın sonundaki y (Polly) "i" okunur: Polly'nin, Polly'ye
  const yzEk = (ad, tur) => { const t = ad.toLocaleLowerCase("tr").replace(/([^aeıioöuü])y$/, "$1i"), sesli = t.match(/[aeıioöuü]/g) || ["a"], son = sesli[sesli.length - 1], unluBit = /[aeıioöuü]$/.test(t);
    const h = { a: "ı", ı: "ı", e: "i", i: "i", o: "u", u: "u", ö: "ü", ü: "ü" }[son]; return ad + "'" + (tur === "in" ? (unluBit ? "n" : "") + h + "n" : (unluBit ? "y" : "") + h); };
  const yzBotHata = () => yzEk(yzBot(), "in") + " Hatası";
  // Yeni biçim (madde "tamamla" alanı): "Kuark'ın Cevabını Düzelt"; eski biçim (bil1): "Fikri'nin Hatası"
  const yzDuzeltVar = () => YZ.d.kuarkHata.some(h => h.tamamla);
  const yzKuarkAd = () => yzDuzeltVar() ? yzEk(yzBot(), "in") + " Cevabını Düzelt" : yzBotHata();
  // Kısa cevap kartları: MEB maddelerinin kısa cevapları (kisaCevap olan dersler)
  const yzKartlar = () => YZ.d.mebSorular.flatMap(q => q.maddeler.filter(m => m.kisaCevap).map(m => ({ a: `${q.id}|${m.harf}`, q, m })));
  const yzKartVar = () => yzKartlar().length > 0;
  const yzKartOturdu = k => yzKartlar().filter(x => ((k.kart || {})[x.a] || {}).kutu >= 2).length;
  // Soru kelimesi → cevap kalıbı: tetik ifadeleri soru metninde vurgulanır
  const yzTetikli = m => { let h = esc(m.soru); (m.tetik || []).forEach(t => { h = h.replace(esc(t), `<mark class="yz-tetik">${esc(t)}</mark>`); }); return h; };
  const yzKalipNot = m => m.kalipNot ? `<p class="yz-kalip-not"><b>Soru kelimesi → cevap kalıbı:</b> ${esc(m.kalipNot)}</p>` : "";
  const yzSoruB = () => YZ.d.soruBaslik || "MEB Soruları", yzSoruE = () => YZ.d.soruEtiket || "MEB Soru";
  const yzKazAd = () => YZ.d.kazanimAd || "kazanım";   // Hatırla kartlarının adı (Teknoloji ve Tasarım: "konu")
  const yzIkizVar = () => YZ.d.mebSorular.some(q => (q.ikizler || []).length);
  const yzDefteraDon = () => { const r = allTopics().filter(k => k.hazir && !isDurak(k)), son = store.get(key("son")), t = r.find(k => k.id === son) || r[r.length - 1]; if (t) { S.donus = null; openKonu(t.id, true); } };

  async function openYazili(id) {
    tts.stop();
    const liste = S.ders.yazili || [], y = liste.find(x => x.id === id) || liste[liste.length - 1]; if (!y) return;
    if (YZ.id !== y.id || !YZ.d) {
      try { const r = await fetch(y.dosya || `yazili/${y.id}.json`, { cache: "no-cache" }); if (!r.ok) throw 0; YZ.d = await r.json(); YZ.id = y.id; }
      catch (e) { document.documentElement.classList.remove("yz-yukle"); $("#content").innerHTML = `<div class="notice">Yazılıya Hazırlık açılamadı. İnternet bağlantını kontrol edip sayfayı yenile.</div>`; return; }
    }
    S.konu = "yazili:" + y.id; S.data = null; S.durakAsil = null; S.botBaslik = "Yazılıya Hazırlık"; S.tab = "yazili"; renderNav();
    document.body.classList.add("yazili-mod");
    const yh = (S.ders.yazili.length > 1 && S.ders.yazili.some(x => x.hash)) ? yaziliHash(y) : "yazili";
    if (location.hash.slice(1) !== yh) history.replaceState(null, "", "#" + yh);
    $$(".head-actions a").forEach(a => a.getAttribute("href") === "#" + yh ? a.setAttribute("aria-pressed", "true") : a.removeAttribute("aria-pressed"));
    yzKabuk(); document.documentElement.classList.remove("yz-yukle");
    KAYIT.olay("yazili-ac");
    yzAna($("#yzSayfa")); scrollTo(0, 0);
  }
  // ANKUZEF Defteri görünümü: solda kara tahta menü (tebeşir yazısı), sağda çizgili defter sayfası; telefonda menü ☰ ile açılır.
  // Sitenin üst bandı, konu menüsü ve içeriği yazılı modunda gizlenir (body.yazili-mod).
  function yzKabuk() {
    let k = $("#yzKabuk");
    if (!k) {
      if (!$("link[data-yz-font]")) document.head.insertAdjacentHTML("beforeend", `<link data-yz-font rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap">`);
      k = document.createElement("div"); k.id = "yzKabuk"; k.className = "yz-kabuk";
      k.innerHTML = `<div class="yz-ust-bar"><button class="yz-menu-ac" aria-expanded="false" aria-controls="yzMenu">☰</button><span class="yz-el">Yazılıya Hazırlık</span></div>
        <aside class="yz-menu" id="yzMenu"></aside><main class="yz-ana"><div class="yz-defter" id="yzSayfa"></div></main>`;
      document.body.appendChild(k);
      yzFxIzle(k);
      k.addEventListener("click", e => {
        const g = e.target.closest(".gl"), ac = g && !g.classList.contains("open");   // metin sözlüğü: dokununca Türkçesi çıkar, kelime okunur; başka yere dokununca kapanır
        $$(".gl.open", k).forEach(x => x.classList.remove("open"));
        if (ac) { g.classList.add("open"); tts.sayEn(g.textContent); }
        if (g) return;
        const b = e.target.closest("[data-ck]"); if (b) yzKagitSec(b.dataset.ck); });
      const ac = $(".yz-menu-ac", k);
      ac.onclick = () => { const a = !k.classList.contains("menu-acik"); k.classList.toggle("menu-acik", a); ac.setAttribute("aria-expanded", a); };
      $("#yzMenu", k).onclick = e => {
        const b = e.target.closest("[data-git]"); if (b) { k.classList.remove("menu-acik"); ac.setAttribute("aria-expanded", "false"); yzMenuGit(b.dataset.git); return; }
        if (e.target.closest("[data-defter]")) yzDefteraDon();
      };
    }
  }
  // Veri metinleri esc() ile yazıldığı için matematik yazımı ([[3/4]], [[u:2]], [[d:6]]) burada, metin düğümünde çevrilir; açılır liste ve yazı kutusunda düz yazım (plain).
  function yzFxUygula(el) {
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), l = [];
    while (w.nextNode()) if (w.currentNode.nodeValue.includes("[[")) l.push(w.currentNode);
    for (const n of l) {
      const p = n.parentNode; if (!p) continue;
      if (p.closest("option, textarea, script, style, title")) { n.nodeValue = plain(n.nodeValue); continue; }
      const t = document.createElement("template"); t.innerHTML = fx(esc(n.nodeValue)); p.replaceChild(t.content, n);
    }
  }
  function yzFxIzle(k) {
    yzFxUygula(k);
    new MutationObserver(ms => { for (const m of ms) m.addedNodes.forEach(n => { if (n.nodeType === 1) yzFxUygula(n); else if (n.nodeType === 3 && n.nodeValue.includes("[[") && n.parentNode) yzFxUygula(n.parentNode); }); }).observe(k, { childList: true, subtree: true });
  }
  function yzMenuGit(g) {
    const [ne, a] = g.split(":"), root = $("#yzSayfa"), D = YZ.d;
    if (ne === "meb" && a) { const q = D.mebSorular.find(x => x.id === a); tts.stop(); clearInterval(YZ.saat); yzSoruCoz(root, q, { tur: "meb", ana: q }); return scrollTo(0, 0); }
    if (ne === "tekrar" && a) { const i = D.kazanimlar.findIndex(z => z.kod === a); if (i >= 0) return yzTekrarBasla($("#yzSayfa"), i); }
    if (ne === "prova" && a) { tts.stop(); clearInterval(YZ.saat); yzProvaCoz(root, D.provalar.find(x => x.id === a)); return scrollTo(0, 0); }
    yzGit(root, ne, ...(a !== undefined && (ne === "hatirla" || ne === "htekrar") ? [+a] : []));
  }
  function yzMenuCiz() {
    const m = $("#yzMenu"); if (!m || !YZ.d) return;
    const D = YZ.d, k = yzKayit.get(), [ne, alt] = YZ.yer || ["ana"];
    const gun = D.tarih ? Math.round((new Date(D.tarih + "T00:00") - new Date(new Date().toDateString())) / 864e5) : null;
    const mini = r => `<span class="yz-mini-y${r === null || r === undefined ? "" : r >= .8 ? " iyi" : r >= .5 ? " orta" : " zayif"}">${yzYuzde(r)}</span>`;
    const mi = (id, no, ad, bitti, altlar) => `<li><button class="yz-mi${bitti ? " bitti" : ""}" data-git="${id}" ${ne === id ? 'aria-current="page"' : ""}><span class="yz-mno${/^\D$/.test(no) ? " ikon" : ""}">${bitti ? "✓" : no}</span><span>${esc(ad)}</span></button>
      ${altlar && ne === id ? `<ul class="yz-alt-menu">${altlar}</ul>` : ""}</li>`;
    let no = 1;
    const al = (git, ad, sag, simdi) => `<li><button data-git="${git}" ${simdi ? 'aria-current="page"' : ""}><span>${esc(ad)}</span>${sag}</button></li>`;
    m.innerHTML = `<div class="yz-marka"><span class="yz-el">Yazılıya Hazırlık</span><small>${esc(S.ders.ders)} · ${esc(D.baslik)}</small><small>${esc(D.senaryo || "")} · ${yzSoruSay()} soru · ${D.sure || 40} dk</small></div>
      ${gun !== null && gun >= 0 ? `<div class="yz-menu-sayac">${gun === 0 ? "Yazılı bugün!" : gun === 1 ? "Yazılı <b>yarın</b>!" : `Yazılıya <b>${gun}</b> gün`}</div>` : ""}
      <nav aria-label="Yazılıya Hazırlık"><ol>
        ${mi("ana", "⌂", "Başlangıç", false)}
        ${mi("hatirla", "1", yzHTVar() ? "Hatırla ve Tekrarla" : "Hatırla", D.kazanimlar.every(z => k.hatirla[z.kod] && (!(z.tekrar || []).length || (k.htekrar || {})[z.kod])), D.kazanimlar.map((z, i) => al(`hatirla:${i}`, z.kisa, mini((z.tekrar || []).length ? ((k.htekrar || {})[z.kod] || {}).r ?? null : yzHazir(z.kod)), alt === i)).join(""))}
        ${mi("meb", String(++no), yzSoruB(), D.mebSorular.every(q => k.meb[q.id]), D.mebSorular.map(q => al(`meb:${q.id}`, `${q.oncelik ? YZ_ONC[q.oncelik][0] + " " : ""}Soru ${q.no} · ${yzKaz(q.kazanim).kisa}`, mini(k.meb[q.id] ? k.meb[q.id].r : null), alt === q.id)).join(""))}
        ${yzTekrarVar() ? mi("tekrar", String(++no), "Konu Tekrarı", D.kazanimlar.every(z => (k.tekrar || {})[z.kod] || !yzTekrarSira(z.kod).length), D.kazanimlar.filter(z => yzTekrarSira(z.kod).length).map(z => al(`tekrar:${z.kod}`, z.kisa, mini(((k.tekrar || {})[z.kod] || {}).r ?? null), alt === z.kod)).join("")) : ""}
        ${mi("kuark", String(++no), yzKuarkAd(), !!k.kuark)}
      </ol>
      <div class="yz-menu-grup">Araçlar</div><ol>
        <li><button class="yz-mi" data-git="eksik" ${ne === "eksik" ? 'aria-current="page"' : ""}><span class="yz-mno ikon">✎</span><span>Yanlış Defterim</span>${yzEksikSay() ? `<span class="yz-mini-y orta">${yzEksikSay()}</span>` : ""}</button></li>
        ${yzKartVar() ? `<li><button class="yz-mi" data-git="kart" ${ne === "kart" ? 'aria-current="page"' : ""}><span class="yz-mno ikon">◧</span><span>Sınav Sabahı Kartları</span></button></li>` : ""}
        ${!D.provalar.length ? "" : mi("prova", "✍", "Prova Yazılıları", D.provalar.every(p => (k.prova[p.id] || []).length), D.provalar.map(p => { const l = k.prova[p.id] || []; return al(`prova:${p.id}`, p.ad, `<span class="yz-mini-y${l.length ? "" : " bos"}">${l.length ? l[l.length - 1].puan : "–"}</span>`, alt === p.id); }).join(""))}
        <li><button class="yz-mi" data-git="ozet" ${ne === "ozet" ? 'aria-current="page"' : ""}><span class="yz-mno ikon">☰</span><span>Sınav Öncesi Özet</span></button></li>
      </ol></nav>
      <div class="yz-menu-alt"><button data-defter>← Ders defterine dön</button></div>`;
  }
  const yazilidanCik = () => { document.body.classList.remove("yazili-mod", "yz-sinav"); $$(".head-actions a.yz-btn").forEach(a => a.removeAttribute("aria-pressed")); clearInterval(YZ.saat); };
  function yzGit(root, ne, ...a) {
    tts.stop(); clearInterval(YZ.saat); document.body.classList.remove("yz-sinav");
    ({ ana: yzAna, hatirla: yzHatirla, htekrar: yzHTekrar, kalip: yzKalip, meb: yzMebListe, tekrar: yzTekrar, kart: yzKart, kuark: yzKuark, prova: yzProvaListe, eksik: yzEksik, ozet: yzOzet })[ne](root, ...a);
    root.scrollIntoView({ block: "start", behavior: "smooth" });
  }
  const yzAnaBagla = root => { $$("[data-yz-ana]", root).forEach(b => b.onclick = () => yzGit(root, "ana")); yzMenuCiz(); };

  // MEB kapsamı (Kemal, 5 Kasım 2026): dokümandaki soruların kaçı burada, hariç olanlar hangileri ve neden (MEB'in kendi eşlemesine göre).
  // Veri: mebToplam, mebHaric [{no, kazanim, ad, sinir?}]; sinir = bağlamı senaryodaki konulara benzeyen hariç soru.
  const yzAralik = l => { const s = [...l].sort((a, b) => a - b), p = []; for (let i = 0; i < s.length; i++) { let j = i; while (j + 1 < s.length && s[j + 1] === s[j] + 1) j++; if (j - i >= 2) p.push(`${s[i]}–${s[j]}`); else p.push(...s.slice(i, j + 1)); i = j; } return p.length > 1 ? `${p.slice(0, -1).join(", ")} ve ${p[p.length - 1]}` : p.join(""); };
  const yzHaricGrup = () => { const g = {}; (YZ.d.mebHaric || []).forEach(x => (g[x.kazanim] = g[x.kazanim] || { ad: x.ad, no: [], sinir: [] }).no.push(x.no) && x.sinir && g[x.kazanim].sinir.push(x.no)); return g; };
  const yzHaricLi = () => Object.entries(yzHaricGrup()).map(([k, x]) => `<li>MEB örneğinin ${yzAralik(x.no)}. soruları (${esc(k)} · ${esc(x.ad)}): bu kazanım senaryoda yok.${x.sinir.length ? ` <b>${yzAralik(x.sinir)}. sorular sınırda</b>: bağlamı senaryodaki konulara benziyor; vaktin olursa kâğıtta bak.` : ""}</li>`).join("");
  const yzKapsamNot = () => { const D = YZ.d; if (!D.mebToplam) return "";
    const n = D.mebSorular.length, g = yzHaricGrup();
    return `<p class="yz-not yz-kapsam">${n === D.mebToplam ? `MEB örneğindeki <b>${n} sorunun hepsi</b> burada; hepsi bu senaryoya giriyor.` : `MEB örneğinde ${D.mebToplam} soru var; bu senaryoya giren <b>${n} tanesi</b> burada. ${Object.entries(g).map(([k, x]) => `${yzAralik(x.no)}. sorular ${esc(k)} kazanımından, o kazanım senaryoda yok${x.sinir.length ? ` (${yzAralik(x.sinir)}. sorular sınırda: bağlamı benzer)` : ""}.`).join(" ")}`}</p>`; };

  // ---------- Harita ----------
  function yzAna(root) {
    YZ.yer = ["ana"];
    const D = YZ.d, k = yzKayit.get();
    const gun = D.tarih ? Math.round((new Date(D.tarih + "T00:00") - new Date(new Date().toDateString())) / 864e5) : null;
    const mebBitti = D.mebSorular.filter(q => k.meb[q.id]).length;
    const provaSon = D.provalar.map(p => (k.prova[p.id] || []).slice(-1)[0]).filter(Boolean);
    const sonProva = D.provalar.map(p => ({ p, s: (k.prova[p.id] || []).slice(-1)[0] })).filter(x => x.s).sort((a, b) => b.s.t - a.s.t)[0];
    const adim = [
      ["hatirla", yzHTVar() ? "Hatırla ve Tekrarla" : "Hatırla", yzHTVar() ? `${D.kazanimlar.filter(z => (k.htekrar || {})[z.kod]).length} / ${D.kazanimlar.length} ${yzKazAd()} · önce oku, hemen ardından boşlukları doldur` : `${D.kazanimlar.length} ${yzKazAd()} kartı · sınavda ne sorulur?`, D.kazanimlar.every(z => k.hatirla[z.kod] && (!(z.tekrar || []).length || (k.htekrar || {})[z.kod]))],
      ["meb", yzSoruB(), `${mebBitti} / ${D.mebSorular.length} soru çözüldü${yzIkizVar() ? " · benzerleriyle tekrar" : ""}`, mebBitti === D.mebSorular.length],
      ...(yzTekrarVar() ? [["tekrar", "Konu Tekrarı", (() => { const l = D.kazanimlar.filter(z => yzTekrarSira(z.kod).length), b = l.filter(z => (k.tekrar || {})[z.kod]).length; return `${b} / ${l.length} konu · ısınma + MEB soruları + benzer sorular`; })(), D.kazanimlar.every(z => (k.tekrar || {})[z.kod] || !yzTekrarSira(z.kod).length)]] : []),
      ...(!yzTekrarVar() && yzKartVar() ? [["kart", "Kısa Cevap Kartları", `${yzKartOturdu(k)} / ${yzKartlar().length} kısa cevap oturdu · her gün bir tur`, yzKartOturdu(k) === yzKartlar().length]] : []),
      ["kuark", yzKuarkAd(), k.kuark ? `Son tur: ${k.kuark.d} / ${k.kuark.n}` : yzDuzeltVar() ? `${yzBot()} yarım ya da yanlış yazdı; düzelt, tamamla` : `${yzBot()} yanlış cevap yazdı, hatasını bul`, !!k.kuark],
      ...(yzTekrarVar() || !D.provalar.length ? [] : [["prova", "Prova Yazılıları", sonProva ? `${provaSon.length} / ${D.provalar.length} prova · son puan ${sonProva.s.puan}` : `${D.provalar.length} deneme · gerçek yazılı gibi ${D.sure || 40} dk`, provaSon.length === D.provalar.length]])
    ];
    const sirada = Math.max(0, adim.findIndex(a => !a[3]));
    root.innerHTML = `${yzUst("Yazılıya Hazırlık")}<section>${robotDer(yzHtml(D.giris), "buyuk")}</section>
      ${gun !== null && gun >= 0 ? `<div class="yz-sayac"><b>${gun === 0 ? "Yazılı bugün!" : gun === 1 ? "Yazılı yarın!" : gun + " gün kaldı"}</b><span>Her gün 1–2 adım yeter.</span></div>` : ""}
      <section class="yz-yol">${adim.map(([id, ad, alt, ok], i) => { const sira = i === sirada;
        return `<button class="yz-adim${ok ? " bitti" : ""}${sira ? " sirada" : ""}" data-yz="${id}"><span class="yz-no">${ok ? "✓" : i + 1}</span><span class="yz-adim-m"><b>${esc(ad)}${sira ? ` <span class="yz-sirada">Sıradaki</span>` : ""}</b><small>${esc(alt)}</small></span><span class="yz-ok" aria-hidden="true">→</span></button>`; }).join("")}</section>
      ${yzOncVar() ? `<section class="yz-onc-kart"><b>Önce hangi sorular?</b>${[3, 2, 1].map(o => { const l = D.mebSorular.filter(q => q.oncelik === o); return l.length ? `<div class="yz-onc-satir">${yzOncRozet({ oncelik: o })}<span>${l.map(q => `<button class="yz-onc-no" data-onc-meb="${esc(q.id)}">${esc(yzSoruE())} ${q.no}${k.meb[q.id] ? ` ${k.meb[q.id].r >= .8 ? "✓" : "~"}` : ""}</button>`).join("")}</span><small>${YZ_ONC[o][2]}</small></div>` : ""; }).join("")}</section>` : ""}
      ${yzTekrarVar() ? `<div class="yz-araclar"><button class="btn ghost" data-yz="kart">Sınav Sabahı Kartları</button><button class="btn ghost" data-yz="prova">Prova Yazılıları (isteğe bağlı)</button><button class="btn ghost" data-yz="ozet">Sınav Öncesi Özet</button></div>` : ""}
      ${yzEksikSay() ? `<button class="yz-adim yz-eksik-k" data-yz="eksik"><span class="yz-no">✎</span><span class="yz-adim-m"><b>Yanlış Defterim</b><small>${yzEksikSay()} madde tam puan bekliyor · yeniden yaz</small></span><span class="yz-ok" aria-hidden="true">→</span></button>` : ""}
      <details class="yz-disi"><summary>Bu yazılıda olmayanlar: bunlara çalışma</summary><ul>${(D.kapsamDisi || []).map(x => `<li>${esc(x)}</li>`).join("")}${yzHaricLi()}</ul></details>`;
    $$("[data-yz]", root).forEach(b => b.onclick = () => yzGit(root, b.dataset.yz));
    $$("[data-onc-meb]", root).forEach(b => b.onclick = () => { const q = D.mebSorular.find(x => x.id === b.dataset.oncMeb); yzSoruCoz(root, q, { tur: "meb", ana: q }); scrollTo(0, 0); });
    yzAnaBagla(root);
  }

  // ---------- Hatırla: kazanım başına tek ekran ----------
  const yzHatirlaIc = z => `${z.svg ? `<div class="q-gorsel">${z.svg}</div>` : ""}
      <ul class="yz-maddeler">${z.maddeler.map(m => `<li>${yzHtml(m)}</li>`).join("")}</ul>
      <div class="yz-kelime"><b>Puan getiren kelimeler</b><div class="chips">${(z.kelimeler || []).map(w => `<span class="chip yz-chip">${esc(w)}</span>`).join("")}</div></div>
      <div class="yz-hatalar"><b>Sık yapılan hatalar</b>${(z.hatalar || []).map(h => `<div class="yz-hata"><p class="no">✗ ${esc(h.yanlis)}</p><p class="ok">✓ ${esc(h.dogru)}</p></div>`).join("")}</div>`;
  function yzHatirla(root, i = 0) {
    YZ.yer = ["hatirla", i];
    const D = YZ.d, z = D.kazanimlar[i], k = yzKayit.get(), son = i === D.kazanimlar.length - 1;
    k.hatirla[z.kod] = Date.now(); yzKayit.set(k);
    const meb = D.mebSorular.find(q => q.kazanim === z.kod);
    const oku = `${z.kisa}. ${z.maddeler.map(yzOkuSes).join(" ")} Puan getiren kelimeler: ${(z.kelimeler || []).map(yzOkuKelime).join(", ")}.`;
    root.innerHTML = `${yzUst(yzHTVar() ? "Hatırla ve Tekrarla" : "Hatırla", "hatirla")}<div class="stage yz-hatirla" style="--kr:${esc(z.renk || "#5a6280")}">
      <div class="progress"><span>${yzKazAd()[0].toLocaleUpperCase("tr") + yzKazAd().slice(1)} ${i + 1} / ${D.kazanimlar.length}</span><div class="bar"><i style="width:${(i + 1) / D.kazanimlar.length * 100}%"></i></div></div>
      <div class="kicker">${esc(z.kod)} · ${esc(z.soruNot || `Yazılıda ${z.soru} soru`)} · ${esc(z.sayfa || "")}</div><h3>${esc(z.kisa)}</h3><p class="ek yz-kazad">${esc(z.ad)}</p>
      ${yzHatirlaIc(z)}
      <div class="row">${listenBtn(oku)}</div>
      <div class="stage-nav"><button class="btn ghost" data-onceki ${i ? "" : "disabled"}>← Önceki</button>${meb ? `<button class="btn" data-meb="${esc(meb.id)}">${YZ.d.soruBaslik ? `Bu konunun sorusu: Soru ${meb.no}` : "Bu kazanımın MEB sorusu"}</button>` : ""}${(z.tekrar || []).length ? `<button class="btn primary" data-ht>Okudum, şimdi tekrarla →</button>` : `<button class="btn primary" data-sonraki>${son ? `${esc(yzSoruB())} →` : `Sonraki ${yzKazAd()} →`}</button>`}</div></div>`;
    yzAnaBagla(root);
    $("[data-onceki]", root).onclick = () => yzGit(root, "hatirla", i - 1);
    const sb = $("[data-sonraki]", root); if (sb) sb.onclick = () => son ? yzGit(root, "meb") : yzGit(root, "hatirla", i + 1);
    const ht = $("[data-ht]", root); if (ht) ht.onclick = () => yzGit(root, "htekrar", i);
    const mb = $("[data-meb]", root); if (mb) mb.onclick = () => { tts.stop(); yzSoruCoz(root, meb, { tur: "meb", ana: meb }); };
  }

  // ---------- Hatırladığını Tekrarla: Hatırla cümleleri boşluklu, puan getiren kelime açılır listeden ----------
  // Kemal (1 Kasım 2026): düz okumada Ela göz gezdiriyor. Cümleler sırayla açılır (biri bitmeden sonraki görünmez);
  // yanlış seçilen şık listeden düşer, 2. yanlışta doğrusu turuncu dolar. Kayıt htekrar[kod] = {t, r} (ilk denemede doğru oranı).
  const yzHTVar = () => YZ.d.kazanimlar.some(z => (z.tekrar || []).length);
  const yzHTParca = c => c.split(/(\{[^{}]+\})/).map(p => /^\{.*\}$/.test(p) ? { o: p.slice(1, -1).split("|").map(x => x.trim()) } : p);
  function yzHTekrar(root, i = 0) {
    const D = YZ.d, l = D.kazanimlar.map((z, j) => j).filter(j => (D.kazanimlar[j].tekrar || []).length);
    if (!l.includes(i)) i = l[0];
    YZ.yer = ["hatirla", i];
    const z = D.kazanimlar[i], cm = z.tekrar.map(t => ({ p: yzHTParca(t.c), s: t.s })), st = { c: 0, b: {}, ilk: 0, top: 0 };
    cm.forEach((c, ci) => c.p.forEach((p, pi) => { if (typeof p !== "string") { st.top++; st.b[`${ci}-${pi}`] = { kalan: shuffle([...p.o]), hata: 0, son: null }; } }));
    const sonKon = l[l.length - 1] === i, sonraki = l[l.indexOf(i) + 1];
    const cumle = (c, ci) => c.p.map((p, pi) => { if (typeof p === "string") return esc(p); const b = st.b[`${ci}-${pi}`];
      if (b.son) return `<b class="yz-ht-${b.son}">${esc(p.o[0])}</b>`;
      return `<select class="yz-ht-sec${b.hata ? " hata" : ""}" data-b="${ci}-${pi}" aria-label="Boşluk"><option value="">— seç —</option>${b.kalan.map(o => `<option>${esc(o)}</option>`).join("")}</select>`; }).join("");
    const bitti = ci => cm[ci].p.every((p, pi) => typeof p === "string" || st.b[`${ci}-${pi}`].son);
    const ciz = () => {
      root.innerHTML = `${yzUst(`Hatırla ve Tekrarla · ${esc(z.kisa)}`)}<div class="stage yz-ht" style="--kr:${esc(z.renk || "#5a6280")}">
        <div class="progress"><span>${esc(z.kisa)} · Cümle ${Math.min(st.c + 1, cm.length)} / ${cm.length}</span><div class="bar"><i style="width:${Math.min(st.c + 1, cm.length) / cm.length * 100}%"></i></div></div>
        <ol class="yz-ht-l">${cm.slice(0, st.c + 1).map((c, ci) => `<li class="${bitti(ci) ? "tamam" : "simdi"}"><span>${cumle(c, ci)}</span>${bitti(ci) ? ` <small class="yz-ht-s">(${esc(c.s)})</small>` : ""}</li>`).join("")}</ol>
        ${st.c >= cm.length ? robotDer(`${st.ilk} / ${st.top} kelimeyi ilk denemede buldun. ${st.ilk === st.top ? "Bu konunun puan getiren kelimeleri aklında!" : "Turuncu kelimeler bir dahaki sefere ilk denemede gelsin; bir tur daha yapabilirsin."}`) + `
          <div class="row"><button class="btn${st.ilk === st.top ? " ghost" : ""}" data-yeniden>Bu konuyu yeniden tekrarla</button><button class="btn ghost" data-hat>Hatırla kartına bak</button><button class="btn primary" data-sonraki>${sonKon ? `${esc(yzSoruB())} →` : `Sıradaki konu: ${esc(D.kazanimlar[sonraki].kisa)} (Hatırla) →`}</button></div>` : ""}</div>`;
      yzAnaBagla(root);
      $$("select[data-b]", root).forEach(se => { se.onchange = () => {
        const b = st.b[se.dataset.b], [ci, pi] = se.dataset.b.split("-").map(Number), dogru = cm[ci].p[pi].o[0], v = se.value; if (!v) return;
        if (v === dogru) { b.son = b.hata ? "gec" : "ok"; if (!b.hata) st.ilk++; }
        else { b.hata++; b.kalan = b.kalan.filter(x => x !== v); if (b.hata >= 2 || b.kalan.length <= 1) b.son = "goster"; }
        if (bitti(st.c)) st.c++;
        ciz();
        if (st.c >= cm.length) { const k = yzKayit.get(); k.htekrar = k.htekrar || {}; k.htekrar[z.kod] = { t: Date.now(), r: +(st.ilk / st.top).toFixed(2) }; yzKayit.set(k); yzMenuCiz(); KAYIT.olay("yazili-htekrar", { kazanim: z.kod, ilk: st.ilk, toplam: st.top }); }
        else { const s2 = $(`select[data-b]`, root); if (s2) { s2.closest("li").scrollIntoView({ block: "nearest", behavior: "smooth" }); if (v !== dogru && !b.son) s2.focus(); } }
      }; });
      const b = (q, f) => { const e = $(q, root); if (e) e.onclick = f; };
      b("[data-yeniden]", () => yzHTekrar(root, i));
      b("[data-hat]", () => yzGit(root, "hatirla", i));
      b("[data-sonraki]", () => sonKon ? yzGit(root, "meb") : yzGit(root, "hatirla", sonraki));
    };
    ciz();
  }

  // ---------- Cevap kalıpları ----------
  function yzKalip(root) {
    YZ.yer = ["kalip"];
    const D = YZ.d, k = yzKayit.get(); k.kalip = Date.now(); yzKayit.set(k);
    root.innerHTML = `${yzUst("Cevap Kalıpları")}<div class="stage">
      ${robotDer("Yazılıda puanı <b>bilgi + gerekçe</b> getirir. Tek kelimeyle cevap verme; sorunun istediği kalıbı kullan. Soruda “açıklayınız, neden” varsa mutlaka <b>çünkü</b> yaz.", "kucuk")}
      <div class="yz-kaliplar">${D.formuller.map(f => `<div class="yz-kalip-k"><div class="yz-kalip-ad">${esc(f.ad)}</div><div class="yz-kalip">${esc(f.kalip)}</div><small>${esc(f.ne)}</small><p><b>Örnek:</b> ${esc(f.ornek)}</p></div>`).join("")}</div>
      <div class="stage-nav"><button class="btn ghost" data-yz-ana>← Harita</button><button class="btn primary" data-meb>${esc(yzSoruB())} →</button></div></div>`;
    yzAnaBagla(root);
    $("[data-meb]", root).onclick = () => yzGit(root, "meb");
  }

  // ---------- MEB soruları listesi ----------
  function yzMebListe(root) {
    YZ.yer = ["meb"];
    const D = YZ.d, k = yzKayit.get();
    root.innerHTML = `${yzUst(yzSoruB(), "meb")}<div class="stage">
      ${robotDer(yzHtml(D.soruGiris || "Bunlar MEB'in yayımladığı örnek sorular. Yazılıda <b>benzerleri</b> çıkacak. Önce ısınma sorusunu çöz, sonra cevabı <b>yazarak</b> ver. Eksik kalırsa “Benzerini çöz” ile aynı kalıpta yeni bir soru gelir."), "kucuk")}
      <div class="yz-liste">${(yzOncVar() ? [3, 2, 1, 0].flatMap(o => D.mebSorular.filter(q => (q.oncelik || 0) === o)) : D.mebSorular).map((q, j, l) => { const s = k.meb[q.id], z = yzKaz(q.kazanim), kalan = (q.ikizler || []).filter(x => !k.ikizGor[x.id]).length;
        return `${yzOncVar() && (q.oncelik || 0) !== ((l[j - 1] || {}).oncelik || 0) ? `<div class="yz-onc-baslik">${q.oncelik ? `${yzOncRozet(q)} <span>${YZ_ONC[q.oncelik][2]}</span>` : "Diğer sorular"}</div>` : ""}<div class="yz-li" style="--kr:${esc(z.renk || "#5a6280")}">${yzHalka(s ? s.r : null)}<div class="yz-li-m"><b>${esc(yzSoruE())} ${q.no} ${yzOncRozet(q)}</b><small>${esc(z.kisa)} · ${q.maddeler.length} madde</small></div>
          <div class="yz-li-b"><button class="btn${s ? " ghost" : " primary"}" data-coz="${esc(q.id)}">${s ? "Tekrar çöz" : "Çöz"}</button>${s && (q.ikizler || []).length ? `<button class="btn" data-ikiz="${esc(q.id)}">Benzerini çöz${kalan ? ` (${kalan} yeni)` : ""}</button>` : ""}</div></div>`; }).join("")}</div>
      ${yzKapsamNot()}
      <div class="stage-nav"><button class="btn ghost" data-yz-ana>← Harita</button><button class="btn primary" data-kuark>${esc(yzTekrarVar() ? "Konu Tekrarı" : yzKartVar() ? "Kısa Cevap Kartları" : yzKuarkAd())} →</button></div></div>`;
    yzAnaBagla(root);
    $("[data-kuark]", root).onclick = () => yzGit(root, yzTekrarVar() ? "tekrar" : yzKartVar() ? "kart" : "kuark");
    $$("[data-coz]", root).forEach(b => b.onclick = () => { const q = D.mebSorular.find(x => x.id === b.dataset.coz); yzSoruCoz(root, q, { tur: "meb", ana: q }); });
    $$("[data-ikiz]", root).forEach(b => b.onclick = () => yzIkizAc(root, D.mebSorular.find(x => x.id === b.dataset.ikiz)));
  }
  function yzIkizAc(root, ana) {
    const gor = yzKayit.get().ikizGor, l = shuffle(ana.ikizler || []).sort((a, b) => (gor[a.id] || 0) - (gor[b.id] || 0));
    if (l.length) yzSoruCoz(root, { ...l[0], kazanim: l[0].kazanim || ana.kazanim }, { tur: "ikiz", ana });
  }

  // ---------- Konu Tekrarı: konu başına 1 MEB sorusu (basamaklı) + 2–3 benzer soru (doğrudan yazma, hafif ipucu) ----------
  // Kemal (1 Kasım 2026): önce MEB sorusu normal adımlarıyla, sonra benzerleri; pekişme ve hatırlama için.
  // MEB seçimi: konunun birden çok MEB sorusu varsa en zayıfı (çözülmemiş önce). Benzerler: o sorunun 2 benzeri + konunun öbür MEB sorusundan 1.
  const yzTekrarVar = () => yzIkizVar();
  function yzTekrarSira(kod) {
    const D = YZ.d, k = yzKayit.get(), gor = k.ikizGor;
    const mebler = D.mebSorular.filter(q => q.kazanim === kod); if (!mebler.length) return [];
    const puan = q => k.meb[q.id] ? k.meb[q.id].r : -1;
    void puan;
    // Kemal: MEB soruları bütün öğretmenlerin örnek aldığı sorular → konunun hepsi; benzer toplam 2 (iki MEB varsa her birine 1, tek MEB varsa 2).
    const az = l => shuffle(l || []).sort((a, b) => (gor[a.id] || 0) - (gor[b.id] || 0));
    const kac = mebler.length >= 2 ? 1 : 2, l = [];
    mebler.forEach(o => { l.push({ q: o, ana: o, tur: "meb" }); az(o.ikizler).slice(0, kac).forEach(z => l.push({ q: { ...z, kazanim: z.kazanim || o.kazanim }, ana: o, tur: "ikiz" })); });
    return l;
  }
  function yzTekrar(root) {
    YZ.yer = ["tekrar"];
    const D = YZ.d, k = yzKayit.get(), tk = k.tekrar || {};
    root.innerHTML = `${yzUst("Konu Tekrarı", "tekrar")}<div class="stage">
      ${robotDer("Her konuda önce kısa bir <b>ısınma</b>: soruyu oku, doğru kısa cevabı seç. Sonra <b>MEB soruları</b> adım adım, ardından <b>benzer sorular</b>: hikâye değişir, cevap kalıbı aynı kalır.", "kucuk")}
      <div class="yz-liste">${D.kazanimlar.map((z, i) => { const t = tk[z.kod], l = yzTekrarSira(z.kod), n = l.length; if (!n) return ""; const nm = l.filter(x => x.tur === "meb").length;
        return `<div class="yz-li" style="--kr:${esc(z.renk || "#5a6280")}">${yzHalka(t ? t.r : null)}<div class="yz-li-m"><b>${esc(z.kisa)}</b><small>Isınma · ${nm} ${esc(/Soru$/.test(yzSoruE()) ? yzSoruE().replace(/Soru$/, "sorusu") : yzSoruE())} + ${n - nm} benzer soru${t ? ` · ${t.n} kez tekrar edildi` : ""}</small></div>
          <div class="yz-li-b"><button class="btn${t ? " ghost" : " primary"}" data-tk="${i}">${t ? "Yeniden tekrar et" : "Başla"}</button></div></div>`; }).join("")}</div>
      <div class="stage-nav"><button class="btn ghost" data-yz-ana>← Harita</button><button class="btn primary" data-sonra>${esc(yzKuarkAd())} →</button></div></div>`;
    yzAnaBagla(root);
    $$("[data-tk]", root).forEach(b => b.onclick = () => yzTekrarBasla(root, +b.dataset.tk));
    $("[data-sonra]", root).onclick = () => yzGit(root, "kuark");
  }
  function yzTekrarBasla(root, i) {
    tts.stop(); clearInterval(YZ.saat);
    const D = YZ.d, z = D.kazanimlar[i], sira = yzTekrarSira(z.kod), sonuc = [];
    const adim = j => {
      const x = sira[j], ad = x.tur === "meb" ? `${yzSoruE()} ${x.q.no}` : `${yzSoruE()} ${x.ana.no} benzeri`;
      yzSoruCoz(root, x.q, { tur: x.tur, ana: x.ana, yer: ["tekrar", z.kod], baslik: `Konu Tekrarı ${j + 1}/${sira.length} · ${ad}`,
        sonra: r => { sonuc.push(r); j + 1 < sira.length ? ara(j + 1, r) : son(); } });
      scrollTo(0, 0);
    };
    const ara = (j, r) => {
      const x = sira[j], ilk = x.tur === "ikiz" && !sira.slice(0, j).some(y => y.tur === "ikiz");
      root.innerHTML = `${yzUst("Konu Tekrarı")}<div class="stage"><div class="kicker">${esc(z.kisa)} · ${j} / ${sira.length} bitti</div>
        <div class="progress"><span>Soru ${j + 1} / ${sira.length}</span><div class="bar"><i style="width:${j / sira.length * 100}%"></i></div></div>
        ${robotDer((r >= .75 ? "Güzel yazdın! " : "Eksik parçaları gördün. ") + (x.tur === "meb" ? `Sıradaki <b>${esc(yzSoruE())} ${x.q.no}</b>: adım adım çözeceğiz.` : ilk ? `Şimdi <b>benzer soru</b> (${esc(yzSoruE())} ${x.ana.no} benzeri): hikâye değişiyor, cevap kalıbı aynı. Bu sefer basamak yok; doğrudan sınavdaki gibi yaz.` : `Bir benzer soru daha (${esc(yzSoruE())} ${x.ana.no} benzeri). Kalıbı hatırla, doğrudan yaz.`))}
        <div class="stage-nav"><button class="btn ghost" data-liste>Konu listesine dön</button><button class="btn primary" data-devam>${x.tur === "meb" ? `${esc(yzSoruE())} ${x.q.no}'e geç →` : "Benzer soruya geç →"}</button></div></div>`;
      yzAnaBagla(root);
      $("[data-devam]", root).onclick = () => adim(j);
      $("[data-liste]", root).onclick = () => yzGit(root, "tekrar");
      scrollTo(0, 0);
    };
    const son = () => {
      const r = sonuc.reduce((a, x) => a + x, 0) / sonuc.length, k = yzKayit.get(); k.tekrar = k.tekrar || {};
      k.tekrar[z.kod] = { t: Date.now(), r: +r.toFixed(2), n: ((k.tekrar[z.kod] || {}).n || 0) + 1 }; yzKayit.set(k);
      KAYIT.olay("yazili-tekrar", { kazanim: z.kod, oran: +r.toFixed(2), soru: sonuc.length });
      const sonraki = D.kazanimlar.slice(i + 1).findIndex(x => yzTekrarSira(x.kod).length), si = sonraki < 0 ? -1 : i + 1 + sonraki;
      const mesaj = r >= .8 ? "Bu konunun kalıbı oturdu. Yazılıda benzer bir soru gelirse ne yazacağını biliyorsun." : r >= .5 ? "İyi gidiyor. Eksik parçalar Yanlış Defterim'e gitti; yarın bir kez daha yazarsan kalıcı olur." : "Bu konu biraz daha tekrar istiyor. Hatırla kartına bak, sonra konuyu yeniden tekrar et.";
      root.innerHTML = `${yzUst("Konu Tekrarı")}<div class="stage"><div class="kicker">${esc(z.kisa)} · Sonuç</div><h3>${r >= .8 ? "Konu tamam!" : "Konu tekrarı bitti!"}</h3>${robotDer(mesaj)}
        <div class="yz-sonuc">${sira.map((x, j) => `<div class="yz-sonuc-s">${yzHalka(sonuc[j] ?? 0)}<span><b>${x.tur === "meb" ? `${esc(yzSoruE())} ${x.q.no}` : `${esc(yzSoruE())} ${x.ana.no} benzeri`}</b> ${esc(kisa(x.q.maddeler[0].soru, 60))}</span></div>`).join("")}</div>
        <div class="row">${si >= 0 ? `<button class="btn primary" data-sonraki>Sıradaki konu: ${esc(D.kazanimlar[si].kisa)} →</button>` : ""}${r < .5 ? `<button class="btn" data-hatirla>Hatırla: ${esc(z.kisa)}</button>` : ""}<button class="btn ghost" data-liste>Konu listesi</button></div></div>`;
      yzAnaBagla(root);
      const b = (s, f) => { const e = $(s, root); if (e) e.onclick = f; };
      b("[data-sonraki]", () => yzTekrarBasla(root, si));
      b("[data-hatirla]", () => yzGit(root, "hatirla", i));
      b("[data-liste]", () => yzGit(root, "tekrar"));
      scrollTo(0, 0);
    };
    yzIsinma(root, z, sira, () => adim(0));
  }
  // Isınma (Konu Tekrarı başı): konunun soru maddeleri seçmeli; soru tam görünür, 3 kısa cevaptan biri seçilir.
  // Yanlış şıklar aynı konunun başka maddelerinin kısa cevapları ("hangi cevap hangi soruya") → soruyu okumadan bulunmaz.
  function yzIsinma(root, z, sira, sonra) {
    const D = YZ.d, tum = sira.flatMap(x => x.q.maddeler.filter(m => m.kisaCevap).map(m => ({ q: x.q, m })));
    const havuz = [...new Set([...tum.map(x => x.m.kisaCevap), ...D.mebSorular.filter(q => q.kazanim === z.kod).flatMap(q => [q, ...(q.ikizler || [])]).flatMap(q => q.maddeler.map(m => m.kisaCevap))].filter(Boolean))];
    const kuyruk = shuffle(tum).slice(0, 6); if (kuyruk.length < 2) return sonra();
    const st = { i: 0, d: 0 };
    const ciz = () => {
      if (st.i >= kuyruk.length) return son();
      const c = kuyruk[st.i];
      const yan = shuffle(havuz.filter(x => x !== c.m.kisaCevap)), dis = shuffle(D.mebSorular.filter(q => q.kazanim !== z.kod).flatMap(q => q.maddeler.map(m => m.kisaCevap)).filter(Boolean));
      const l = [c.m.kisaCevap, ...[...yan, ...dis].filter((x, i, a) => a.indexOf(x) === i).slice(0, 2)];
      c.o = c.o || karistir({ soru: "Bu sorunun kısa cevabı hangisi?", secenekler: l, dogru: 0, ipucu: c.m.kalipNot ? `Soru ne istiyor? ${c.m.kalipNot}` : "Soru kelimesini bul: ne isteniyor?", aciklama: `Kısa cevap: ${c.m.kisaCevap}` });
      c.s = c.s || { wrong: [], result: undefined };
      root.innerHTML = `${yzUst(`Konu Tekrarı · Isınma`)}<div class="stage yz-kart" style="--kr:${esc(z.renk || "#5a6280")}">
        <div class="progress"><span>Isınma ${st.i + 1} / ${kuyruk.length}</span><div class="bar"><i style="width:${(st.i + 1) / kuyruk.length * 100}%"></i></div></div>
        ${yzMetin(c.q)}${yzGorsel(c.q)}<p class="q-text yz-madde-soru"><span>${esc(c.m.soru)}</span></p>
        <div id="yzKQ">${questionHTML(c.o)}</div>
        <div class="stage-nav"><button class="btn ghost" data-atla>Isınmayı geç</button><button class="btn primary" data-sonraki ${c.s.result === undefined ? "disabled" : ""}>${st.i < kuyruk.length - 1 ? "Sonraki →" : "Yazmaya geç →"}</button></div></div>`;
      yzAnaBagla(root);
      const nb = $("[data-sonraki]", root);
      wireQuestion($("#yzKQ .q", root), c.o, { state: c.s, onDone: r => { nb.disabled = false; if (r === 1) st.d++; KAYIT.olay("yazili-kart", { soru: kisa(c.m.soru), kazanim: z.kod, sonuc: r, isinma: true }); } });
      nb.onclick = () => { st.i++; ciz(); scrollTo(0, 0); };
      $("[data-atla]", root).onclick = sonra;
    };
    const son = () => {
      root.innerHTML = `${yzUst("Konu Tekrarı · Isınma")}<div class="stage"><div class="kicker">${esc(z.kisa)} · Isınma bitti</div>
        ${robotDer(`${st.d} / ${kuyruk.length} soruda doğru cevabı ilk denemede buldun. Şimdi aynı soruları <b>yazarak</b> cevaplayacaksın; cevap görünmeyecek.`)}
        <div class="stage-nav"><span></span><button class="btn primary" data-devam>Yazmaya başla →</button></div></div>`;
      yzAnaBagla(root); $("[data-devam]", root).onclick = sonra; scrollTo(0, 0);
    };
    ciz();
  }

  // ---------- Açık uçlu cevabı değerlendirme (anahtar kontrol listesi) ----------
  // metin: Ela'nın yazdığı (kâğıt modunda null → kutular boş gelir); hepsi Ela'nın onayıyla değişebilir.
  function yzDegHTML(m, metin, ad) {
    const an = m.anahtarlar || [];
    return `<ul class="yz-anahtar">${an.map((a, j) => { const v = metin ? yzVar(metin, a) : false;
      return `<li><label><input type="checkbox" data-an="${ad}-${j}" ${v ? "checked" : ""}><span>${esc(a.ad)}</span>${metin !== null ? `<small class="${v ? "bul" : "yok"}">${v ? "cevabında buldum" : "bulamadım · yazdıysan işaretle"}</small>` : ""}</label></li>`; }).join("")}</ul>`;
  }
  const yzOran = (scope, ad, n) => n ? $$(`[data-an^="${ad}-"]`, scope).filter(x => x.checked).length / n : 0;
  const yzOtoOran = (m, metin) => { const an = m.anahtarlar || []; return an.length && metin ? an.filter(a => yzVar(metin, a)).length / an.length : 0; };

  // ---------- Bir soruyu madde madde çöz (MEB ya da benzeri) ----------
  function yzSoruCoz(root, q, ctx) {
    YZ.yer = ctx.yer || (ctx.tur === "eksik" ? ["eksik"] : ["meb", ctx.ana.id]);
    clearInterval(YZ.saat);
    const z = yzKaz(q.kazanim), st = { i: 0, faz: null, sonuc: [] };
    const tekrar = ctx.tur === "eksik" || (ctx.tur === "meb" && !!yzKayit.get().meb[q.id]);   // ısınma yalnız ilk çözümde
    // Basamaklar (madde.basamak): b1 tam cevabı tanı → b2 parça parça kur → b3 kalıpla yaz → yaz (sınavdaki gibi).
    // Başlangıç seviyesi kayıttan (basamak["<soru>|<harf>"]); sınavdaki hâlde ≥ %75 ve geri inmeden → bir üst, < %50 → bir alt.
    const BAS_FAZ = ["b1", "b2", "b3", "yaz"], BAS_AD = ["Tam cevabı tanı", "Parça parça kur", "Kalıpla yaz", "Sınavdaki gibi yaz"];
    const bKey = m => `${q.id}|${m.harf}`;
    const fazIlk = m => {
      if (m.basamak && !m.basamak.sec) { st.L = null; return "yaz"; }   // benzer soru: hafif destek, doğrudan sınavdaki gibi
      if (m.basamak) { st.L = (yzKayit.get().basamak || {})[bKey(m)] || 1; st.indi = false; return BAS_FAZ[st.L - 1]; }
      return m.iskele && !(tekrar && m.cevap) ? "iskele" : "yaz";
    };
    // Geri basamağa gitmek yerine aynı ekranda kademeli ipucu (Kemal: geri-ileri gidip aynı şeyi yeniden cevaplamak sıkıyor).
    // İpucu kullanılırsa madde bir dahaki sefere üst basamaktan başlamaz (st.indi).
    const ipucuHTML = (m, seviye) => { const ps = m.basamak.parcalar; if (!seviye) return "";
      st.hvI = st.hvI || ps.map(p => shuffle([p.ornek, ...p.havuz]));
      return `<div class="yz-ipucu-kutu">${ICON.ampul}<div>${seviye >= 1 && st.faz === "yaz" ? `<p><b>Cümle başları:</b> ${ps.map(p => esc(p.bas)).join(" · ")}</p>` : ""}
        ${seviye >= (st.faz === "yaz" ? 2 : 1) ? ipSecHTML(ps, st.hvI) : ""}
        <div class="row"><button class="btn primary" data-anladim${seviye >= (st.faz === "yaz" ? 2 : 1) ? " disabled" : ""}>Anladım, şimdi yazacağım</button></div></div></div>`; };
    // İpucu açıkken yazı kutusu gizlenir (Kemal: ipucuna bakarak kopyalamasın); "Anladım" ile kapanır, Ela aklında kalanla yazar.
    const ipucuKapali = () => `<p class="yz-ipucu-not">${ICON.ampul}İpucuna baktın. Şimdi bakmadan, aklında kalanla yaz.</p>`;
    const ipucuMax = () => st.faz === "yaz" ? 2 : 1;
    const merdiven = m => { if (!m.basamak || !m.basamak.sec) return ""; const c = { b1: 0, b2: 1, b3: 2, deg3: 2, yaz: 3, deg: 3 }[st.faz];
      return `<ol class="yz-merdiven" aria-label="Basamaklar">${BAS_AD.map((a, j) => `<li class="${j < c ? "gecti" : j === c ? "simdi" : ""}"><b>${j + 1}</b><span>${a}</span></li>`).join("")}</ol>`; };
    const baslik = ctx.baslik || (ctx.tur === "meb" ? `${yzSoruE()} ${q.no}` : `Benzer soru · ${yzSoruE()} ${ctx.ana.no} benzeri`);
    // Önce soruyu okut (Kemal, 1 Kasım 2026: Ela soruyu okumadan cevap alanına geçiyordu). "Bu soru senden ne istiyor?" 3 kalıp notundan biri;
    // şıklar okuma süresinden sonra açılır, yanlışta kaybolur ("Soruyu tekrar dikkatle oku"), 10–15 sn sonra karışık döner; 2. yanlışta soru kelimesi yanıp söner.
    const okuGerek = m => !!m.kalipNot && !st.okundu;
    const ciz = () => {
      const m = q.maddeler[st.i]; st.faz = st.faz || fazIlk(m); const ok = !okuGerek(m);
      root.innerHTML = `${yzUst(baslik)}<div class="stage yz-soru" style="--kr:${esc(z.renk || "#5a6280")}">
        <div class="progress"><span>Madde ${st.i + 1} / ${q.maddeler.length}</span><div class="bar"><i style="width:${(st.i + 1) / q.maddeler.length * 100}%"></i></div></div>
        ${(ctx.ana || q).oncelik && ctx.tur !== "prova" ? `<p class="yz-onc-sat">${yzOncRozet(ctx.ana || q, true)}</p>` : ""}${yzMetin(q)}${yzGorsel(q)}
        <p class="q-text yz-madde-soru"><span class="qn">${m.harf})</span><span class="yz-ms">${ok ? yzTetikli(m) : esc(m.soru)}</span></p>${ok ? yzKalipNot(m) + merdiven(m) : ""}</div><div id="yzM"></div>`;
      yzAnaBagla(root);
      const kutu = $("#yzM", root);
      if (!ok) return oku(kutu, m);
      if (st.faz === "iskele") return iskele(kutu, m);
      if (st.faz === "b1") return b1(kutu, m);
      if (st.faz === "b2") return b2(kutu, m);
      if (st.faz === "b3") return b3(kutu, m);
      if (st.faz === "yaz") return yaz(kutu, m);
      return deg(kutu, m, st.faz === "deg3");
    };
    const oku = (kutu, m) => {
      const D = YZ.d, tum = [...D.mebSorular, ...D.mebSorular.flatMap(x => x.ikizler || [])].flatMap(x => x.maddeler.map(mm => ({ n: mm.kalipNot, kaz: x.kazanim || D.mebSorular.find(y => (y.ikizler || []).includes(x))?.kazanim }))).filter(x => x.n && x.n !== m.kalipNot);
      const tek = l => [...new Set(l.map(x => x.n))];
      const ayni = shuffle(tek(tum.filter(x => x.kaz === q.kazanim))), diger = shuffle(tek(tum.filter(x => x.kaz !== q.kazanim)));
      const yanlis = [...ayni.slice(0, 1), ...diger].filter((x, i, a) => a.indexOf(x) === i).slice(0, 2);
      const uz = ((q.metin || []).join(" ") + m.soru).length, ilk = Math.min(12000, Math.max(4000, uz * 40)), bekle = Math.min(15000, Math.max(10000, uz * 50));
      st.okuH = st.okuH || 0;
      kutu.innerHTML = `<div class="stage yz-oku"><p class="yz-oku-s">Bu soru senden ne istiyor?</p><div class="yz-oku-bar" aria-hidden="true"><i></i></div>
        <div class="yz-oku-sec" hidden></div><p class="yz-oku-msg" aria-live="polite">Önce soruyu baştan sona oku.</p></div>`;
      const sec = $(".yz-oku-sec", kutu), msg = $(".yz-oku-msg", kutu), bar = $(".yz-oku-bar i", kutu);
      const dolsun = ms => { bar.style.transition = "none"; bar.style.width = "0"; void bar.offsetWidth; bar.style.transition = `width ${ms}ms linear`; bar.style.width = "100%"; };
      const goster = () => { if (!document.body.contains(sec)) return;
        $(".yz-ms", root).innerHTML = esc(m.soru);
        sec.innerHTML = shuffle([m.kalipNot, ...yanlis]).map(x => `<button class="btn yz-oku-b" data-k="${esc(x)}">${esc(x)}</button>`).join("");
        sec.hidden = false; msg.textContent = "";
        $$("[data-k]", sec).forEach(b => b.onclick = () => {
          if (b.dataset.k === m.kalipNot) { st.okundu = true; KAYIT.olay("yazili-oku", { soru: kisa(m.soru), kazanim: q.kazanim, yanlis: st.okuH }); ciz(); return; }
          st.okuH++; sec.hidden = true; msg.textContent = "Soruyu tekrar dikkatle oku.";
          if (st.okuH >= 2 && (m.tetik || []).length) $(".yz-ms", root).innerHTML = yzTetikli(m).replace(/class="yz-tetik"/g, 'class="yz-tetik yz-tetik-yanip"');
          dolsun(bekle); clearTimeout(st.okuT); st.okuT = setTimeout(goster, bekle);
        });
      };
      dolsun(ilk); clearTimeout(st.okuT); st.okuT = setTimeout(goster, ilk);
    };
    const ileri = () => { st.i++; st.faz = null; st.okundu = false; st.okuH = 0; clearTimeout(st.okuT); st.ic = undefined; st.ik = false; st.neden = undefined; st.yazi = ""; st.o1 = st.s1 = st.p = st.hv = st.yazi3 = st.hvI = null; st.ip = 0; st.ipAcik = false; if (st.i < q.maddeler.length) { ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else bitir(); };
    const kaydet = (m, r, oto) => {
      st.sonuc[st.i] = r;
      { const k = yzKayit.get(); yzEksikYaz(k, ctx.eksikAnahtar || `${ctx.tur}|${q.id}|${m.harf}`, r, q.kazanim); yzKayit.set(k); }
      KAYIT.olay("yazili-madde", { soru: kisa(m.soru), kazanim: q.kazanim, tur: "yazili-" + ctx.tur, oran: +r.toFixed(2), otomatik: oto === undefined ? undefined : +oto.toFixed(2) });
    };
    const iskele = (kutu, m) => {
      const t = m.iskele, it = { q: t.tur === "secim" && !t.sabit ? karistir(t) : { ...t } };
      if (t.tur === "bosluk") it.havuz = shuffle([...new Set([...t.cumleler.map(x => x.cevap), ...(t.havuz || [])])]);
      if (t.tur === "eslestir") it.perm = shuffle(t.ciftler.map((x, j) => j));
      sinavTek(kutu, { it, ust: "", kicker: m.cevap ? `${m.harf}) Isınma · önce seçerek` : `${m.harf}) Cevapla`, ileriEt: m.cevap ? "Şimdi yazarak cevapla →" : st.i < q.maddeler.length - 1 ? "Sonraki madde →" : "Sonucu gör",
        konuBtn: false, beklemesiz: !!YZ.d.beklemesiz, cevap: () => st.ic, kontrol: () => st.ik, neden: () => st.neden,
        onYaz: v => st.ic = v, onKontrol: p => { st.ik = true; st.ip = p; }, onNeden: n => st.neden = n,
        onIleri: () => { if (m.cevap) { st.faz = "yaz"; ciz(); $("#yzM", root).scrollIntoView({ block: "nearest", behavior: "smooth" }); } else { kaydet(m, st.ip.r ? 1 : st.ip.kismi || 0); ileri(); } } });
    };
    const b1 = (kutu, m) => {
      const s1 = m.basamak.sec;
      st.o1 = st.o1 || karistir({ soru: "Hangisi tam puanlık bir cevap?", secenekler: s1.secenekler, dogru: s1.dogru, ipucu: s1.ipucu, aciklama: s1.aciklama });
      st.s1 = st.s1 || { wrong: [], result: undefined };
      kutu.innerHTML = `<div class="stage"><div id="yzQ1">${questionHTML(st.o1)}</div>
        <div class="stage-nav"><span></span><button class="btn primary" data-ileri disabled>Parça parça kuralım →</button></div></div>`;
      const nb = $("[data-ileri]", kutu);
      wireQuestion($("#yzQ1 .q", kutu), st.o1, { state: st.s1, onDone: () => nb.disabled = false });
      if (st.s1.result !== undefined) nb.disabled = false;
      nb.onclick = () => { st.faz = "b2"; ciz(); };
    };
    const b2 = (kutu, m) => {
      const ps = m.basamak.parcalar;
      st.p = st.p || ps.map(() => ({ v: "", hata: 0, ok: false, goster: false, havuz: false }));
      st.hv = st.hv || ps.map(p => shuffle([p.ornek, ...p.havuz]));
      const bitti = st.p.every(d => d.ok || d.goster);
      const satir = (p, j) => { const d = st.p[j], kapali = d.ok || d.goster;
        return `<div class="yz-parca${d.ok ? " ok" : d.goster ? " goster" : d.hata ? " hata" : ""}"><label><span class="yz-parca-bas">${esc(p.bas)}</span>
          <input class="yz-parca-in" data-pi="${j}" value="${esc(d.ok ? d.v : d.goster ? p.ornek : d.v)}" ${kapali ? "disabled" : ""} autocomplete="off" placeholder="…">${d.ok ? `<b class="ok-i" aria-label="doğru">✓</b>` : ""}</label>
          ${d.goster ? `<small class="yz-parca-not">Bunu birlikte öğrendik; bir dahaki sefere sen yazacaksın.</small>` : ""}
          ${!kapali && d.havuz ? `<div class="chips yz-havuz">${st.hv[j].map(w => `<button class="chip pick" data-hv="${j}" data-hw="${esc(plain(w))}">${esc(w)}</button>`).join("")}</div>` : ""}</div>`; };
      kutu.innerHTML = `<div class="stage yz-b2">
        ${ps.map(satir).join("")}
        ${bitti ? robotDer(`<b>İşte cevabını kendin kurdun:</b> ${ps.map((p, j) => `${esc(p.bas)} ${esc(st.p[j].ok ? st.p[j].v : p.ornek)}`).join(" ")}`, "kucuk") : ""}
        <div class="stage-nav">${bitti ? `<span></span><button class="btn primary" data-ileri>Kalıpla yazalım →</button>` : `<button class="btn ghost" data-havuz>Kelime havuzu</button><button class="btn primary" data-kontrol>Kontrol et</button>`}</div></div>`;
      $$("[data-pi]", kutu).forEach(i => i.oninput = () => { st.p[+i.dataset.pi].v = i.value; });
      $$("[data-hv]", kutu).forEach(b => b.onclick = () => { const j = +b.dataset.hv; st.p[j].v = b.dataset.hw; $(`[data-pi="${j}"]`, kutu).value = b.dataset.hw; });   // kesirli şıkta textContent "−74" olurdu
      const hb = $("[data-havuz]", kutu); if (hb) hb.onclick = () => { st.p.forEach(d => { if (!d.ok && !d.goster) d.havuz = true; }); b2(kutu, m); };
      const kb = $("[data-kontrol]", kutu);
      if (kb) kb.onclick = () => { st.p.forEach((d, j) => { if (d.ok || d.goster || !d.v.trim()) return; if (yzParcaOk(ps[j], d.v)) d.ok = true; else { d.hata++; d.havuz = true; if (d.hata >= 2) d.goster = true; } }); b2(kutu, m); };
      const ib = $("[data-ileri]", kutu); if (ib) ib.onclick = () => { st.faz = "b3"; st.yazi3 = null; ciz(); };
    };
    const b3 = (kutu, m) => {
      const ps = m.basamak.parcalar;
      if (st.yazi3 === null || st.yazi3 === undefined) st.yazi3 = ps.map(p => p.bas + " ").join("\n");
      kutu.innerHTML = `<div class="stage yz-yaz">
        ${st.ipAcik ? ipucuHTML(m, st.ip || 0) : st.ip ? ipucuKapali() : ""}<textarea class="yz-ta" rows="${Math.max(3, ps.length + 1)}" spellcheck="true"${st.ipAcik ? " hidden" : ""}>${esc(st.yazi3)}</textarea>
        <div class="stage-nav"${st.ipAcik ? " hidden" : ""}>${(st.ip || 0) < ipucuMax() ? `<button class="btn ghost" data-ipucu>${ICON.ampul}İpucu: kelime havuzu</button>` : "<span></span>"}<button class="btn primary" data-kontrol>Kontrol et</button></div></div>`;
      const ta = $(".yz-ta", kutu); ta.oninput = () => st.yazi3 = ta.value;
      if (!st.ipAcik) { ta.focus(); if (!st.ip) { const c = ps[0].bas.length + 1; try { ta.setSelectionRange(c, c); } catch (e) {} } }
      const ib3 = $("[data-ipucu]", kutu); if (ib3) ib3.onclick = () => { st.yazi3 = ta.value; st.ip = (st.ip || 0) + 1; st.ipAcik = true; st.indi = true; b3(kutu, m); };
      const an3 = $("[data-anladim]", kutu); if (an3) an3.onclick = () => { st.ipAcik = false; b3(kutu, m); };
      $("[data-kontrol]", kutu).onclick = () => { st.yazi = ta.value.trim(); st.ip = 0; st.ipAcik = false; st.faz = "deg3"; ciz(); };
    };
    const yaz = (kutu, m) => {
      const f = YZ.d.formuller.find(x => x.id === m.formul);
      kutu.innerHTML = `<div class="stage yz-yaz">
        ${f && !m.kalipNot ? `<div class="yz-formul-ipucu"><b>Kalıp: ${esc(f.ad)}</b> <span>${esc(f.kalip)}</span></div>` : ""}
        ${m.basamak ? (st.ipAcik ? ipucuHTML(m, st.ip || 0) : st.ip ? ipucuKapali() : "") : ""}<textarea class="yz-ta" rows="4" placeholder="Cevabını tam cümleyle yaz…" spellcheck="true"${st.ipAcik ? " hidden" : ""}>${esc(st.yazi || "")}</textarea>
        <div class="stage-nav"${st.ipAcik ? " hidden" : ""}>${m.basamak ? ((st.ip || 0) < ipucuMax() ? `<button class="btn ghost" data-ipucu>${ICON.ampul}${st.ip ? "Bir ipucu daha: kelime havuzu" : "İpucu: cümle başları"}</button>` : "<span></span>") : `<button class="btn ghost" data-bilmiyorum>Bilmiyorum, örneğe bak</button>`}<button class="btn primary" data-kontrol disabled>Cevabımı kontrol et</button></div></div>`;
      const ta = $(".yz-ta", kutu), kb = $("[data-kontrol]", kutu);
      const durum = () => kb.disabled = ta.value.trim().length < 3;
      ta.oninput = () => { st.yazi = ta.value; durum(); }; durum(); if (!st.ipAcik) ta.focus();
      kb.onclick = () => { st.yazi = ta.value.trim(); st.ip = 0; st.ipAcik = false; st.faz = "deg"; ciz(); };
      const bl = $("[data-bilmiyorum]", kutu); if (bl) bl.onclick = () => { st.yazi = ""; st.faz = "deg"; ciz(); };
      const ib4 = $("[data-ipucu]", kutu); if (ib4) ib4.onclick = () => { st.yazi = ta.value; st.ip = (st.ip || 0) + 1; st.ipAcik = true; st.indi = true; yaz(kutu, m); };
      const an4 = $("[data-anladim]", kutu); if (an4) an4.onclick = () => { st.ipAcik = false; yaz(kutu, m); };
    };
    const deg = (kutu, m, ara) => {
      const metin = st.yazi || "", n = (m.anahtarlar || []).length;
      kutu.innerHTML = `<div class="stage yz-deg"><div class="kicker">${m.harf}) Kendini kontrol et${ara ? " · kalıpla yazdın" : ""}</div>
        <div class="yz-senin"><span>Senin cevabın</span><p>${metin ? esc(metin) : "<i>Boş bıraktın.</i>"}</p></div>
        <p class="yz-not">Puan getiren parçalar aşağıda. Cevabında bulduklarımı işaretledim; sen de kontrol et. <b>Dürüst ol</b>: yazmadığını işaretleme.</p>
        ${yzDegHTML(m, metin, "m")}
        <div class="yz-oran" aria-live="polite"></div>
        ${m.kisaCevap ? robotDer(`<b>Bu kadarı yeter:</b> ${esc(m.kisaCevap)}`, "kucuk") + `<details class="yz-ornek"><summary>Uzun örnek cevap</summary><p>${esc(m.cevap)}</p></details>` : robotDer(`<b>Örnek cevap:</b> ${esc(m.cevap)}`, "kucuk")}
        <details class="yz-mini"><summary>Anlamadıysan: Hatırla kartına bak (${esc(yzKaz(q.kazanim).kisa)})</summary>${yzHatirlaIc(yzKaz(q.kazanim))}${yzDefterLink(yzKaz(q.kazanim))}</details>
        <div class="stage-nav"><button class="btn ghost" data-tekrar-yaz>${ara ? "Kalıpla yeniden yaz" : "Cevabımı düzelt"}</button><button class="btn primary" data-kaydet>${ara ? "Şimdi kalıpsız yaz →" : st.i < q.maddeler.length - 1 ? "Kaydet, sonraki madde →" : "Kaydet, sonucu gör"}</button></div></div>`;
      const oranCiz = () => { const r = yzOran(kutu, "m", n); $(".yz-oran", kutu).innerHTML = `<b>${Math.round(r * n)} / ${n}</b> parça · ${r === 1 ? "Tam puanlık cevap!" : r >= .5 ? "Yarısından fazlası tamam, eksik parçayı örnek cevapta gör." : ctx.sonra ? "Örnek cevabı oku; sıradaki benzer soruda aynı kalıbı yeniden yazacaksın." : (ctx.ana.ikizler || []).length ? "Örnek cevabı oku, sonra Benzerini çöz ile tekrar dene." : "Örnek cevabı oku, sonra Cevabımı düzelt ile yeniden yaz."}`; };
      $$("input[data-an]", kutu).forEach(x => x.onchange = oranCiz); oranCiz();
      $("[data-tekrar-yaz]", kutu).onclick = () => { st.faz = ara ? "b3" : "yaz"; ciz(); };
      $("[data-kaydet]", kutu).onclick = () => {
        if (ara) { KAYIT.olay("yazili-basamak", { soru: kisa(m.soru), kazanim: q.kazanim, oran: +yzOran(kutu, "m", n).toFixed(2), basamak: 3 }); st.yazi = ""; st.ip = 0; st.faz = "yaz"; return ciz(); }
        const r = yzOran(kutu, "m", n);
        if (m.basamak && m.basamak.sec) { const kk = yzKayit.get(), L = st.L || 1; kk.basamak = kk.basamak || {}; kk.basamak[bKey(m)] = r >= .75 && !st.indi ? Math.min(4, L + 1) : r < .5 ? Math.max(1, L - 1) : L; yzKayit.set(kk); }
        kaydet(m, r, yzOtoOran(m, metin)); ileri();
      };
    };
    const bitir = () => {
      if (ctx.tur === "eksik") return ctx.sonra(st.sonuc[0] || 0);
      const r = st.sonuc.reduce((a, x) => a + (x || 0), 0) / q.maddeler.length, k = yzKayit.get();
      if (ctx.tur === "meb") k.meb[q.id] = { t: Date.now(), r: +r.toFixed(2) };
      else k.ikizGor[q.id] = (k.ikizGor[q.id] || 0) + 1;
      yzKazEkle(k, q.kazanim, r, ctx.tur); yzKayit.set(k);
      if (ctx.sonra) return ctx.sonra(r, st.sonuc);
      const sonraki = ctx.tur === "meb" ? YZ.d.mebSorular[YZ.d.mebSorular.indexOf(q) + 1] : null;
      const ikizli = (ctx.ana.ikizler || []).length;
      const mesaj = r === 1 ? "Bütün parçaları yazdın. Yazılıda tam puan alacak bir cevap!" : r >= .6 ? (ikizli ? "Çok iyi çalıştın. Eksik parçayı bir benzer soruda tekrar yazarsan kalıcı olur." : "Çok iyi çalıştın. Eksik parçalar Yanlış Defterim'e gitti; yarın bir kez daha yazarsan kalıcı olur.") : (ikizli ? "Bu kalıbı öğrenmek zaman ister. Hatırla kartına bak, sonra benzer bir soruyu çöz." : "Bu cevabı öğrenmek zaman ister. Hatırla kartına bak, sonra soruyu tekrar çöz.");
      root.innerHTML = `${yzUst(baslik)}<div class="stage"><div class="kicker">${esc(baslik)} · Sonuç</div><h3>${r === 1 ? "Tam puan!" : "Soru bitti!"}</h3>${robotDer(mesaj)}
        <div class="yz-sonuc">${q.maddeler.map((m, j) => `<div class="yz-sonuc-s">${yzHalka(st.sonuc[j] ?? 0)}<span><b>${m.harf})</b> ${esc(kisa(m.soru, 70))}</span></div>`).join("")}</div>
        <div class="row">${(ctx.ana.ikizler || []).length ? `<button class="btn${r < 1 ? " primary" : ""}" data-ikiz>Benzerini çöz</button>` : ""}<button class="btn${r < 1 && !ikizli ? " primary" : " ghost"}" data-tekrar>Bu soruyu tekrar çöz</button>
          ${r < .6 ? `<button class="btn ghost" data-hatirla>Hatırla: ${esc(z.kisa)}</button>` : ""}${sonraki ? `<button class="btn${r >= 1 || !ikizli ? " primary" : ""}" data-sonraki>Sıradaki: ${esc(yzSoruE())} ${sonraki.no} →</button>` : ""}<button class="btn ghost" data-liste>${esc(yzSoruB())} listesine dön</button></div></div>`;
      yzAnaBagla(root);
      const b = (s, f) => { const e = $(s, root); if (e) e.onclick = f; };
      b("[data-ikiz]", () => yzIkizAc(root, ctx.ana));
      b("[data-tekrar]", () => yzSoruCoz(root, q, ctx));
      b("[data-hatirla]", () => yzGit(root, "hatirla", YZ.d.kazanimlar.indexOf(z)));
      b("[data-sonraki]", () => yzSoruCoz(root, sonraki, { tur: "meb", ana: sonraki }));
      b("[data-liste]", () => yzGit(root, "meb"));
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    };
    ciz();
  }

  // ---------- Kuark'ın Cevabını Düzelt (yeni biçim: tamamla) / Kuark'ın Hatası (eski biçim) ----------
  // Yeni biçimde çoğu madde "eksik cevap": Kuark'ın cevabı doğru ama yarım. Yanılgılar yalnız Hatırla'daki klasikler.
  // Ela önce eksiği/hatayı seçer, sonra tam cevabın boşluğunu kendisi yazar; Kuark'ın cevabı çizilir ya da tamamlanır.
  // Son gördüğü ve yaptığı şey doğru cevap olur (Kemal'in kaygısı: yanlış cümle akılda kalmasın).
  function yzKuark(root) {
    YZ.yer = ["kuark"];
    const D = YZ.d, yeni = yzDuzeltVar(), ad = yzKuarkAd();
    const liste = yeni ? (() => { const e = shuffle(D.kuarkHata.filter(h => h.tur !== "yanilgi")), y = shuffle(D.kuarkHata.filter(h => h.tur === "yanilgi"));
      return shuffle([...e.slice(0, 4), ...y.slice(0, 2)]).slice(0, 6); })() : shuffle(D.kuarkHata).slice(0, 6);
    const st = { i: 0, q: [], r: [], t: [] };
    const ciz = () => {
      const h = liste[st.i], son = st.i === liste.length - 1, z = yzKaz(h.kazanim);
      st.q[st.i] = st.q[st.i] || { o: karistir({ soru: yeni ? `${yzEk(yzBot(), "in")} cevabında ne eksik ya da yanlış?` : `${yzEk(yzBot(), "in")} hatası ne?`, secenekler: h.secenekler, dogru: h.dogru, ipucu: h.ipucu, aciklama: h.aciklama }), s: { wrong: [], result: undefined } };
      st.t[st.i] = st.t[st.i] || { v: "", hata: 0, ok: false, goster: false, havuz: false, hv: h.tamamla ? shuffle([h.tamamla.ornek, ...h.tamamla.havuz]) : [] };
      const { o, s } = st.q[st.i], tm = st.t[st.i], secti = s.result !== undefined, bitti = !h.tamamla || tm.ok || tm.goster;
      const kuarkCevap = `<b>Benim cevabım:</b> <span class="yz-kuark-c${secti && h.tamamla ? (h.tur === "yanilgi" ? " cizik" : " yarim") : ""}">“${esc(h.kuark)}”</span>${secti && h.tamamla ? (h.tur === "yanilgi" ? ` <span class="yz-etiket no">yanlış</span>` : ` <span class="yz-etiket orta">yarım</span>`) : ""}`;
      const tamamlaHTML = !h.tamamla || !secti ? "" : `<div class="yz-tamamla${tm.ok ? " ok" : tm.goster ? " goster" : tm.hata ? " hata" : ""}"><div class="kicker">Şimdi tam cevabı sen tamamla</div>
          <p class="yz-tamamla-c">${esc(h.tamamla.once)} <input class="yz-parca-in" data-ti value="${esc(tm.ok ? tm.v : tm.goster ? h.tamamla.ornek : tm.v)}" ${tm.ok || tm.goster ? "disabled" : ""} autocomplete="off" placeholder="…"> ${esc(h.tamamla.sonra)}${tm.ok ? ` <b class="ok-i">✓</b>` : ""}</p>
          ${!bitti && tm.havuz ? `<div class="chips yz-havuz">${tm.hv.map(w => `<button class="chip pick" data-thv="${esc(plain(w))}">${esc(w)}</button>`).join("")}</div>` : ""}
          ${!bitti ? `<div class="row"><button class="btn ghost" data-thavuz>Kelime havuzu</button><button class="btn primary" data-tkontrol>Kontrol et</button></div>` : ""}</div>`;
      root.innerHTML = `${yzUst(ad, st.i ? "" : "kuark")}<div class="stage yz-kuark"><div class="progress"><span>${st.i + 1} / ${liste.length}</span><div class="bar"><i style="width:${(st.i + 1) / liste.length * 100}%"></i></div></div>
        <div class="kicker">${esc(z.kisa)} · Öğretmen gibi oku</div>
        <div class="yz-kuark-soru"><span>Yazılı sorusu</span><p>${esc(h.soru)}</p></div>
        ${robotDer(kuarkCevap, "kucuk")}
        <div id="yzQ">${questionHTML(o)}</div>${tamamlaHTML}
        <div class="yz-dogrusu"${secti && bitti ? "" : " hidden"}><b>Tam puanlık cevap:</b> <span class="yz-dogru-buyuk">${esc(h.dogruCevap)}</span></div>
        <div class="stage-nav"><button class="btn ghost" data-yz-ana>Turu bırak</button><button class="btn primary" data-sonraki ${secti && bitti ? "" : "disabled"}>${son ? "Sonucu gör" : "Sonraki →"}</button></div></div>`;
      yzAnaBagla(root);
      wireQuestion($("#yzQ .q", root), o, { state: s, kavram: { ad: z.kisa, aciklama: yzDuz(z.maddeler[0] || ""), akilda: (z.kelimeler || []).slice(0, 2).join(", ") },
        onDone: r => { st.r[st.i] = r; ciz(); const t = $(".yz-tamamla [data-ti]", root); if (t) { t.focus(); t.scrollIntoView({ block: "center", behavior: "smooth" }); } } });
      const ti = $("[data-ti]", root); if (ti) ti.oninput = () => tm.v = ti.value;
      $$("[data-thv]", root).forEach(b => b.onclick = () => { tm.v = b.dataset.thv; ti.value = b.dataset.thv; });
      const hb = $("[data-thavuz]", root); if (hb) hb.onclick = () => { tm.havuz = true; ciz(); };
      const kb = $("[data-tkontrol]", root);
      if (kb) kb.onclick = () => { if (!tm.v.trim()) return; if (yzParcaOk(h.tamamla, tm.v)) tm.ok = true; else { tm.hata++; tm.havuz = true; if (tm.hata >= 2) tm.goster = true; } ciz(); };
      $("[data-sonraki]", root).onclick = () => { tts.stop(); if (!son) { st.i++; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } else bitir(); };
    };
    const bitir = () => {
      const d = st.r.filter(x => x > 0).length, ilk = st.r.filter(x => x === 1).length, yazdi = st.t.filter(t => t && t.ok).length, k = yzKayit.get();
      k.kuark = { t: Date.now(), d, n: liste.length }; yzKayit.set(k); KAYIT.olay("yazili-kuark", { dogru: d, toplam: liste.length, ilk1: ilk, ...(yeni ? { tamamladi: yazdi } : {}) });
      root.innerHTML = `${yzUst(ad)}<div class="stage"><div class="kicker">${esc(ad)} · Sonuç</div><h3>${d === liste.length ? "Öğretmen gibi okudun!" : "Tur bitti!"}</h3>
        ${robotDer(yeni ? "Yazılıda kendi cevabına da böyle bak: bilgi doğru mu, soru ne istiyorsa hepsini yazdın mı, “çünkü” var mı?" : "Hata bulmak dikkat ister, iyi çalıştın. Yazılıda kendi cevabını da böyle kontrol et.")}
        <div class="done-stats"><div class="stat"><b>${ilk}</b><span>ilk denemede buldun</span></div><div class="stat"><b>${d - ilk}</b><span>ipucuyla buldun</span></div>${yeni ? `<div class="stat"><b>${yazdi} / ${liste.length}</b><span>tam cevabı kendin tamamladın</span></div>` : `<div class="stat"><b>${liste.length - d}</b><span>birlikte öğrendik</span></div>`}</div>
        <div class="row"><button class="btn" data-tekrar>Yeni tur</button><button class="btn primary" data-prova>${yzTekrarVar() || !YZ.d.provalar.length ? "Yanlış Defterim →" : "Prova Yazılıları →"}</button></div></div>`;
      yzAnaBagla(root);
      $("[data-tekrar]", root).onclick = () => yzKuark(root);
      $("[data-prova]", root).onclick = () => yzGit(root, yzTekrarVar() || !YZ.d.provalar.length ? "eksik" : "prova");
    };
    ciz();
  }

  // ---------- Kısa Cevap Kartları: soru → 3 kısa cevaptan doğrusunu seç ----------
  // Kemal: "Hatırladım"a okumadan hızlı dokunuyordu; şıktan seçmek hem dürüst ölçer hem pekiştirir.
  // Şıklar: doğru kısa cevap, basamak 1'deki eksik cevap, aynı kazanımdan başka bir sorunun kısa cevabı (hangi cevap hangi soruya: soru kelimesi → kalıp).
  // Kutu 0–3: ilk denemede doğru +1, değilse 0 ve turun sonunda bir kez daha. Turda 8 kart, en düşük kutu ve en eski önce. "Oturdu" = kutu ≥ 2.
  function yzKart(root) {
    YZ.yer = ["kart"];
    const kayit = yzKayit.get().kart || {}, tum = yzKartlar();
    const sira = shuffle(tum).sort((a, b) => { const x = kayit[a.a] || { kutu: 0, t: 0 }, y = kayit[b.a] || { kutu: 0, t: 0 }; return x.kutu - y.kutu || x.t - y.t; });
    const kuyruk = sira.slice(0, 8).map(x => ({ ...x, tekrar: false })), st = { i: 0, metin: false, ilk: 0, sonra: 0 };
    const siklar = c => {
      const dogru = c.m.kisaCevap, eksik = ((c.m.basamak || {}).sec || {}).secenekler, d1 = eksik && eksik[1] !== dogru ? eksik[1] : null;
      const diger = shuffle(tum.filter(x => x.a !== c.a && x.m.kisaCevap !== dogru)).sort((x, y) => (y.q.kazanim === c.q.kazanim) - (x.q.kazanim === c.q.kazanim));
      const l = [dogru, ...(d1 ? [d1] : [])]; for (const x of diger) { if (l.length >= 3) break; if (!l.includes(x.m.kisaCevap)) l.push(x.m.kisaCevap); }
      return karistir({ soru: "Bu sorunun tam cevabı hangisi?", secenekler: l, dogru: 0, ipucu: c.m.kalipNot ? `Soru kelimesine bak: ${c.m.kalipNot}` : "Sarı işaretli soru kelimesine bak.", aciklama: `Kısa cevap: ${dogru}` });
    };
    const ciz = () => {
      if (st.i >= kuyruk.length) return bitir();
      const c = kuyruk[st.i], z = yzKaz(c.q.kazanim), kutu = (yzKayit.get().kart || {})[c.a] || { kutu: 0 };
      c.o = c.o || siklar(c); c.s = c.s || { wrong: [], result: undefined };
      root.innerHTML = `${yzUst(yzTekrarVar() ? "Sınav Sabahı Kartları" : "Kısa Cevap Kartları")}<div class="stage yz-kart" style="--kr:${esc(z.renk || "#5a6280")}">
        <div class="progress"><span>Kart ${st.i + 1} / ${kuyruk.length}${c.tekrar ? " · tekrar" : ""}</span><div class="bar"><i style="width:${(st.i + 1) / kuyruk.length * 100}%"></i></div></div>
        <div class="kicker">${esc(z.kisa)} · ${esc(yzSoruE())} ${c.q.no}${c.m.harf} · <span class="yz-kutu">${"●".repeat(kutu.kutu)}${"○".repeat(3 - kutu.kutu)}</span></div>
        ${yzMetin(c.q)}${yzGorsel(c.q)}
        <p class="q-text yz-madde-soru"><span>${esc(c.m.soru)}</span></p>
        <div id="yzKQ">${questionHTML(c.o)}</div>
        <div class="yz-kart-arka"${c.s.result === undefined ? " hidden" : ""}><span>Kısa cevap</span><p>${esc(c.m.kisaCevap)}</p></div>
        <div class="stage-nav"><button class="btn ghost" data-yz-ana>Turu bırak</button><button class="btn primary" data-sonraki ${c.s.result === undefined ? "disabled" : ""}>${st.i < kuyruk.length - 1 ? "Sonraki kart →" : "Sonucu gör"}</button></div></div>`;
      yzAnaBagla(root);
      const nb = $("[data-sonraki]", root), arka = $(".yz-kart-arka", root);
      wireQuestion($("#yzKQ .q", root), c.o, { state: c.s, onDone: r => {
        nb.disabled = false; arka.hidden = false;
        const k = yzKayit.get(); k.kart = k.kart || {}; const e = k.kart[c.a] || { kutu: 0 };
        k.kart[c.a] = { kutu: r === 1 ? Math.min(3, e.kutu + 1) : 0, t: Date.now() }; yzKayit.set(k);
        if (r === 1) st.ilk++; else { st.sonra++; if (!c.tekrar) kuyruk.push({ a: c.a, q: c.q, m: c.m, tekrar: true }); }
        KAYIT.olay("yazili-kart", { soru: kisa(c.m.soru), kazanim: c.q.kazanim, sonuc: r, tekrar: c.tekrar });
      } });
      nb.onclick = () => { tts.stop(); st.i++; st.metin = false; ciz(); root.scrollIntoView({ block: "start", behavior: "smooth" }); };
    };
    const bitir = () => {
      const k = yzKayit.get(), oturdu = yzKartOturdu(k);
      root.innerHTML = `${yzUst(yzTekrarVar() ? "Sınav Sabahı Kartları" : "Kısa Cevap Kartları")}<div class="stage"><div class="kicker">Tur bitti</div><h3>${oturdu} / ${tum.length} kısa cevap oturdu</h3>
        ${robotDer(st.sonra ? "İlk denemede bulamadıkların bir sonraki turda önce gelecek. Her gün bir tur, yazılıya kadar hepsi oturur." : "Hepsini ilk denemede buldun. Yarın bir tur daha yaparsan kalıcı olur.")}
        <div class="done-stats"><div class="stat"><b>${st.ilk}</b><span>ilk denemede buldun</span></div><div class="stat"><b>${st.sonra}</b><span>tekrar geldi</span></div></div>
        <div class="row"><button class="btn" data-tekrar>Bir tur daha</button><button class="btn primary" data-kuark>${esc(yzTekrarVar() ? "Harita" : yzKuarkAd())} →</button></div></div>`;
      yzAnaBagla(root);
      $("[data-tekrar]", root).onclick = () => yzKart(root);
      $("[data-kuark]", root).onclick = () => yzGit(root, yzTekrarVar() ? "ana" : "kuark");
    };
    ciz();
  }

  // ---------- Yanlış defterim: eksik kalan maddeler, "Eksiklerimi yeniden yaz" turu ----------
  function yzEksik(root) {
    YZ.yer = ["eksik"];
    const D = YZ.d, e = yzKayit.get().eksik || {};
    const liste = Object.entries(e).map(([a, v]) => ({ a, v, x: yzEksikBul(a) })).filter(o => o.x).sort((p, q) => p.v.r - q.v.r);
    const grup = D.kazanimlar.map(z => ({ z, l: liste.filter(o => o.v.kazanim === z.kod) })).filter(g => g.l.length);
    root.innerHTML = `${yzUst("Yanlış Defterim")}
      ${robotDer(liste.length ? `Tam puan alamadığın <b>${liste.length} madde</b> burada. Hepsini yeniden yaz: tam yaptığın madde defterden silinir.` : "Defterin boş: şu ana kadar yazdığın bütün maddeler tam. ${esc(yzSoruB())} ya da bir provayı çözünce eksikler buraya gelir.", "kucuk")}
      ${liste.length ? `<div class="row"><button class="btn primary" data-tur>Eksiklerimi yeniden yaz (${Math.min(liste.length, 8)})</button></div>
        ${grup.map(g => `<div class="stage yz-eksik-g" style="--kr:${esc(g.z.renk || "#5a6280")}"><div class="kicker">${esc(g.z.kisa)} · ${g.l.length} madde</div>
          ${g.l.map(o => `<div class="yz-eksik-s">${yzHalka(o.v.r)}<span><b>${esc(o.x.baslik)}</b><small>${esc(kisa(o.x.m.soru, 90))}</small></span></div>`).join("")}</div>`).join("")}` : ""}`;
    yzAnaBagla(root);
    const tb = $("[data-tur]", root); if (tb) tb.onclick = () => yzEksikTur(root, liste.slice(0, 8));
  }
  function yzEksikTur(root, liste) {
    const st = { i: 0, r: [] };
    const sonraki = () => {
      if (st.i >= liste.length) return bitti();
      const o = liste[st.i], x = yzEksikBul(o.a);
      yzSoruCoz(root, { ...x.q, maddeler: [x.m] }, { tur: "eksik", ana: x.ana || x.q, eksikAnahtar: o.a, baslik: `Yanlış defteri ${st.i + 1} / ${liste.length} · ${x.baslik}`,
        sonra: r => { st.r.push(r); st.i++; sonraki(); root.scrollIntoView({ block: "start", behavior: "smooth" }); } });
    };
    const bitti = () => {
      const tam = st.r.filter(r => r >= 1).length;
      root.innerHTML = `${yzUst("Yanlış Defterim")}<div class="stage"><div class="kicker">Tur bitti</div><h3>${tam} / ${liste.length} madde tam!</h3>
        ${robotDer(tam === liste.length ? "Hepsini tamamladın; bu maddeler defterinden silindi." : "Tam yaptıkların silindi. Kalanlar defterinde duruyor; yarın bir tur daha yap.")}
        <div class="row"><button class="btn primary" data-eksik>Yanlış defterine dön</button><button class="btn ghost" data-yz-ana>Başlangıç</button></div></div>`;
      yzAnaBagla(root); $("[data-eksik]", root).onclick = () => yzGit(root, "eksik");
    };
    sonraki();
  }
  function yzOzet(root) {
    YZ.yer = ["ozet"];
    const D = YZ.d;
    root.innerHTML = `${yzUst("Sınav Öncesi Özet")}
      <div class="row yz-yazdirma"><button class="btn primary" data-yazdir>${ICON.yazdir}Yazdır</button><span class="ek">Sınav sabahı 10 dakikalık son bakış. Bilmediğin bir şey kalmadıysa yeterli.</span></div>
      <div class="yz-ozet">${D.kazanimlar.map(z => `<section class="yz-ozet-k" style="--kr:${esc(z.renk || "#5a6280")}"><h3>${esc(z.kisa)} <small>${esc(z.kod)} · ${z.soru} soru</small></h3>
        <ul>${z.maddeler.map(m => `<li>${yzHtml(m)}</li>`).join("")}</ul>
        <p class="yz-ozet-kel"><b>Puan getiren:</b> ${(z.kelimeler || []).map(esc).join(" · ")}</p>
        <p class="yz-ozet-hata"><b>Dikkat:</b> ${(z.hatalar || []).map(h => esc(h.dogru)).join(" ")}</p></section>`).join("")}
        <section class="yz-ozet-k"><h3>Cevap kalıpları</h3><ul>${D.formuller.map(f => `<li><b>${esc(f.ad)}:</b> ${esc(f.kalip)} <small>(${esc(f.ne)})</small></li>`).join("")}</ul></section></div>`;
    yzAnaBagla(root);
    $("[data-yazdir]", root).onclick = () => { KAYIT.olay("yazili-yazdir", { mod: "ozet" }); print(); };
  }

  // ---------- Prova yazılıları ----------
  const yzTaslakKey = p => key(`yazili-taslak:${YZ.id}:${p.id}`);
  function yzProvaListe(root) {
    YZ.yer = ["prova"];
    const D = YZ.d, k = yzKayit.get();
    root.innerHTML = `${yzUst("Prova Yazılıları")}<div class="stage">
      ${robotDer(`Her prova gerçek yazılı gibi: <b>${yzSoruSay()} soru, ${D.sure || 40} dakika</b>, açık uçlu. Ekranda çözebilir ya da kâğıda yazdırıp elle yazabilirsin. Yazılıdan önceki son 1–2 provayı <b>kâğıtta</b> yap: gerçek sınav kâğıtta.`, "kucuk")}
      <div class="yz-liste">${D.provalar.map(p => { const l = k.prova[p.id] || [], son = l[l.length - 1], en = l.length ? Math.max(...l.map(x => x.puan)) : null, taslak = store.get(yzTaslakKey(p), null);
        return `<div class="yz-li yz-prova-li">${yzHalka(son ? son.puan / 100 : null)}<div class="yz-li-m"><b>${esc(p.ad)}</b><small>${l.length ? `${l.length} kez · son ${son.puan} · en iyi ${en}` : "henüz çözülmedi"}${taslak ? " · yarım kaldı" : ""}</small></div>
          <div class="yz-li-b"><button class="btn primary" data-ekran="${esc(p.id)}">${taslak ? "Devam et" : "Ekranda çöz"}</button><button class="btn" data-kagit="${esc(p.id)}">${ICON.yazdir}Kâğıda yazdır</button>
          <button class="btn ghost" data-puanla="${esc(p.id)}">Kâğıdı puanla</button><button class="btn ghost" data-anahtar="${esc(p.id)}">Cevap anahtarı</button></div></div>`; }).join("")}</div>
      <label class="yz-sinav-modu"><input type="checkbox" data-sinavmodu ${k.sinavModu ? "checked" : ""}><span><b>Sınav modu</b> (ekranda çözerken): menü kapanır, geri dönülmez, süre bitince kâğıt kendiliğinden toplanır ve puanlamaya geçilir.</span></label>
      <p class="ek">${esc(D.puanNotu || "")} Kâğıtta çözünce “Kâğıdı puanla” ile puanını gir; cevap anahtarını yetişkin biri yazdırıp kontrol edebilir.</p>
      <div class="stage-nav"><button class="btn ghost" data-yz-ana>← Harita</button><span></span></div></div>`;
    yzAnaBagla(root);
    const bul = id => D.provalar.find(p => p.id === id);
    $("[data-sinavmodu]", root).onchange = e => { const kk = yzKayit.get(); kk.sinavModu = e.target.checked; yzKayit.set(kk); };
    $$("[data-ekran]", root).forEach(b => b.onclick = () => yzProvaCoz(root, bul(b.dataset.ekran)));
    $$("[data-kagit]", root).forEach(b => b.onclick = () => yzYazdir(bul(b.dataset.kagit), false));
    $$("[data-anahtar]", root).forEach(b => b.onclick = () => yzYazdir(bul(b.dataset.anahtar), true));
    $$("[data-puanla]", root).forEach(b => b.onclick = () => yzProvaPuanla(root, bul(b.dataset.puanla), null, "kagit", null));
  }
  function yzProvaCoz(root, p) {
    YZ.yer = ["prova", p.id];
    const tk = yzTaslakKey(p), t = store.get(tk, null) || { bas: Date.now(), c: {} }; store.set(tk, t);
    const sure = YZ.d.sure || 40, sm = !!yzKayit.get().sinavModu;
    document.body.classList.toggle("yz-sinav", sm);
    root.innerHTML = `${yzUst(p.ad + (sm ? " · Sınav modu" : ""))}<div class="stage yz-prova">
      <div class="yz-prova-bas"><div><b>${esc(S.ders.ders)} · ${esc(YZ.d.baslik)} · ${esc(p.ad)}</b><small>${yzSoruSay()} soru · toplam 100 puan · cevaplar açık uçlu</small></div><div class="yz-saat" aria-live="off"></div></div>
      ${p.sorular.map((q, n) => `<section class="yz-p-soru"><div class="yz-p-no"><b>${n + 1}.</b><span class="pill">${q.puan} puan</span></div>${yzMetin(q, true)}${yzGorsel(q)}${sm ? "" : yzBenzerHTML(q)}
        ${q.maddeler.map(m => `<div class="yz-p-madde"><p class="q-text"><span class="qn">${m.harf})</span><span>${esc(m.soru)} <small class="yz-mp">(${m.puan} puan)</small></span></p>
          <textarea class="yz-ta" rows="3" data-c="${n}-${m.harf}" placeholder="Cevabını yaz…">${esc(t.c[`${n}-${m.harf}`] || "")}</textarea></div>`).join("")}</section>`).join("")}
      <div class="stage-nav">${sm ? "<span></span>" : `<button class="btn ghost" data-birak>Bırak (yazdıkların kalır)</button>`}<button class="btn primary" data-bitir>${sm ? "Kâğıdı teslim et" : "Sınavı bitir ve puanla"}</button></div></div>`;
    yzAnaBagla(root);
    $$(".yz-ta", root).forEach(ta => ta.oninput = () => { const v = store.get(tk, t); v.c[ta.dataset.c] = ta.value; store.set(tk, v); });
    const saat = $(".yz-saat", root);
    const teslim = () => { clearInterval(YZ.saat); document.body.classList.remove("yz-sinav"); const v = store.get(tk, t); yzProvaPuanla(root, p, v.c, sm ? "sinav" : "ekran", Math.max(1, Math.round((Date.now() - v.bas) / 60e3))); };
    const tik = () => { const dk = Math.floor((Date.now() - t.bas) / 60e3), kalan = sure - dk;
      if (sm && kalan <= 0) { KAYIT.olay("yazili-sure", { prova: p.id }); return teslim(); }
      saat.innerHTML = kalan > 0 ? `<b>${kalan} dk</b><small>kaldı</small>` : `<b>Süre doldu</b><small>istersen bitir</small>`; saat.classList.toggle("bitti", kalan <= 0); saat.classList.toggle("az", kalan > 0 && kalan <= 5); };
    const bb = $("[data-birak]", root); if (bb) bb.onclick = () => yzGit(root, "prova");
    $("[data-bitir]", root).onclick = () => {
      const v = store.get(tk, t), bos = p.sorular.flatMap((q, n) => q.maddeler.map(m => (v.c[`${n}-${m.harf}`] || "").trim())).filter(x => !x).length;
      if (bos && !confirm(`${bos} madde boş. Yine de ${sm ? "teslim edelim" : "bitirip puanlayalım"} mı?`)) return;
      teslim();
    };
    clearInterval(YZ.saat); YZ.saat = setInterval(() => { if (!document.body.contains(saat)) return clearInterval(YZ.saat); tik(); }, 20e3); tik();
  }
  // Prova köprüsü: provadaki soru hangi MEB sorusunun kalıbında? Cevap yok; yalnız soru numarası ve kalıp notları (sınav modunda gizli).
  const yzBenzerMeb = q => q.benzer ? YZ.d.mebSorular.find(x => x.id === q.benzer) : null;
  function yzBenzerHTML(q) {
    const b = yzBenzerMeb(q); if (!b) return "";
    const notlar = b.maddeler.filter(m => m.kalipNot).map(m => `<li><b>${m.harf})</b> ${esc(m.kalipNot)}</li>`).join("");
    return `<details class="yz-benzer"><summary>${ICON.ampul}Hangi ${esc(/Soru$/.test(yzSoruE()) ? yzSoruE().replace(/Soru$/, "sorusuna") : yzSoruE() + " sorusuna")} benziyor?</summary><p><b>${esc(yzSoruE())} ${b.no}</b> (${esc(yzKaz(b.kazanim).kisa)}) ile aynı kalıpta. O soruda nasıl cevap vermiştin, hatırla:</p>${notlar ? `<ul>${notlar}</ul>` : ""}</details>`;
  }
  // cevaplar: {"n-harf": metin} (ekran) ya da null (kâğıt: kutular boş gelir, puanı yetişkin ya da Ela işaretler)
  function yzProvaPuanla(root, p, cevaplar, mod, sureDk) {
    YZ.yer = ["prova", p.id];
    clearInterval(YZ.saat);
    root.innerHTML = `${yzUst(p.ad + " · Puanlama")}<div class="stage yz-puanla">
      ${robotDer(mod === "kagit" ? "Kâğıttaki cevabına bak. Her madde için yazdığın parçaları işaretle. Örnek cevap her maddenin altında." : "Cevabında bulduğum parçaları işaretledim. Sen de kontrol et; yazmadığını işaretleme, yazdığını işaretle.", "kucuk")}
      <div class="yz-toplam" aria-live="polite"></div>
      ${p.sorular.map((q, n) => `<section class="yz-p-soru"><div class="yz-p-no"><b>${n + 1}.</b><span class="pill">${q.puan} puan</span><small>${esc(yzKaz(q.kazanim).kisa)}</small></div>
        ${q.maddeler.map(m => { const metin = cevaplar ? (cevaplar[`${n}-${m.harf}`] || "") : null;
          return `<div class="yz-p-madde"><p class="q-text"><span class="qn">${m.harf})</span><span>${esc(m.soru)}</span></p>
            ${cevaplar ? `<div class="yz-senin"><span>Senin cevabın</span><p>${metin ? esc(metin) : "<i>Boş</i>"}</p></div>` : ""}
            ${yzDegHTML(m, metin, `${n}${m.harf}`)}<div class="yz-mpuan" data-mp="${n}${m.harf}"></div>
            <details class="yz-ornek"><summary>Örnek cevap</summary><p>${esc(m.cevap)}</p></details></div>`; }).join("")}</section>`).join("")}
      <div class="stage-nav"><button class="btn ghost" data-geri>${cevaplar ? "← Cevaplara dön" : "← Provalar"}</button><button class="btn primary" data-kaydet>Puanı kaydet</button></div></div>`;
    yzAnaBagla(root);
    const hesap = () => {
      let top = 0; const kaz = {}, sor = p.sorular.map(() => [0, 0]);
      p.sorular.forEach((q, n) => q.maddeler.forEach(m => {
        const ad = `${n}${m.harf}`, r = yzOran(root, ad, (m.anahtarlar || []).length), pu = Math.round(m.puan * r * 2) / 2;
        top += pu; sor[n][0] += pu; sor[n][1] += m.puan; const kz = kaz[q.kazanim] = kaz[q.kazanim] || [0, 0]; kz[0] += pu; kz[1] += m.puan;
        $(`[data-mp="${ad}"]`, root).textContent = `${pu} / ${m.puan} puan`;
      }));
      return { puan: Math.round(top), kaz, sor };
    };
    const ciz = () => { const h = hesap(); $(".yz-toplam", root).innerHTML = `<b>${h.puan}</b><span>/ 100 puan</span>`; };
    $$("input[data-an]", root).forEach(x => x.onchange = ciz); ciz();
    $("[data-geri]", root).onclick = () => cevaplar ? yzProvaCoz(root, p) : yzGit(root, "prova");
    $("[data-kaydet]", root).onclick = () => {
      const h = hesap(), k = yzKayit.get(), oto = cevaplar ? p.sorular.reduce((a, q, n) => a + q.maddeler.reduce((b, m) => b + m.puan * yzOtoOran(m, cevaplar[`${n}-${m.harf}`] || ""), 0), 0) : null;
      (k.prova[p.id] = k.prova[p.id] || []).push({ t: Date.now(), puan: h.puan, mod, sureDk, kaz: h.kaz });
      Object.entries(h.kaz).forEach(([kod, [a, b]]) => yzKazEkle(k, kod, b ? a / b : 0, "prova"));
      p.sorular.forEach((q, n) => q.maddeler.forEach(m => yzEksikYaz(k, `prova|${p.id}|${n}|${m.harf}`, yzOran(root, `${n}${m.harf}`, (m.anahtarlar || []).length), q.kazanim)));
      yzKayit.set(k); store.set(yzTaslakKey(p), null);
      KAYIT.olay("yazili-prova", { prova: p.id, puan: h.puan, toplam: 100, mod, sureDk, otomatik: oto === null ? undefined : Math.round(oto) });
      yzProvaSonuc(root, p, h);
    };
  }
  function yzProvaSonuc(root, p, h) {
    YZ.yer = ["prova", p.id];
    const sira = Object.entries(h.kaz).map(([kod, [a, b]]) => ({ z: yzKaz(kod), a, b, r: b ? a / b : 0 })).sort((x, y) => x.r - y.r);
    const zayif = sira.find(x => x.r < .8), l = yzKayit.get().prova[p.id] || [], once = l.length > 1 ? l[l.length - 2].puan : null;
    const mesaj = h.puan >= 85 ? "Harika bir prova! Bu düzeyde yazarsan yazılıda da yüksek puan alırsın." : h.puan >= 70 ? "İyi çalıştın. Eksik parçaları tamamlarsan puanın daha da yükselir." : "Prova yapmak cesaret ister, iyi ki denedin. Zayıf konunun Hatırla kartına bakıp soruları tekrar çöz.";
    root.innerHTML = `${yzUst(p.ad + " · Sonuç")}<div class="stage"><div class="kicker">${esc(p.ad)} · Sonuç</div>
      <div class="yz-buyuk-puan"><b>${h.puan}</b><span>/ 100${once !== null ? ` · önceki ${once}` : ""}</span></div>${robotDer(mesaj)}
      <div class="yz-kaz-bar">${sira.map(x => `<div class="yz-kb"><span>${esc(x.z.kisa)}</span><div class="bar"><i style="width:${Math.round(x.r * 100)}%;background:${esc(x.z.renk || "var(--accent)")}"></i></div><b>${x.a} / ${x.b}</b></div>`).join("")}</div>
      ${(() => { const l = (h.sor || []).map(([a, b], n) => ({ n, r: b ? a / b : 1, m: yzBenzerMeb(p.sorular[n]) })).filter(x => x.r < .8 && x.m);
        const g = []; l.forEach(x => { const o = g.find(y => y.m === x.m); o ? o.n.push(x.n + 1) : g.push({ m: x.m, n: [x.n + 1] }); });
        return g.length ? `<div class="yz-kopru"><b>Eksik kalan sorular ve benzedikleri ${esc(yzSoruB())}</b><br><small>Benzediği soruyu adım adım çözmek, provadaki eksiği kapatmanın en kısa yolu.</small><div class="row">${g.map(x => `<button class="btn" data-kopru="${esc(x.m.id)}">${x.n.join(" ve ")}. soru → ${esc(yzSoruE())} ${x.m.no}</button>`).join("")}</div></div>` : ""; })()}
      <p class="ek">${esc(YZ.d.puanNotu || "")}</p>
      <div class="row">${zayif ? `<button class="btn primary" data-hatirla>Hatırla: ${esc(zayif.z.kisa)}</button>` : ""}<button class="btn${zayif ? "" : " primary"}" data-prova>Provalara dön</button><button class="btn ghost" data-yz-ana>Harita</button></div></div>`;
    yzAnaBagla(root);
    $("[data-prova]", root).onclick = () => yzGit(root, "prova");
    const hb = $("[data-hatirla]", root); if (hb) hb.onclick = () => yzGit(root, "hatirla", YZ.d.kazanimlar.indexOf(zayif.z));
    $$("[data-kopru]", root).forEach(b => b.onclick = () => { const q = YZ.d.mebSorular.find(x => x.id === b.dataset.kopru); yzSoruCoz(root, q, { tur: "meb", ana: q }); });
    root.scrollIntoView({ block: "start", behavior: "smooth" });
  }
  // ---------- Çalışma kâğıdı (Kemal, 3 Kasım 2026): her bölüm başında, Ela kâğıt üstünde de çalışsın ----------
  // Yazdırma penceresiyle (Hedef: "PDF olarak kaydet" ya da yazıcı). Kesir, devirli sayı ve SVG ekrandaki gibi basılır.
  // Sürüm: ipuçlu (cümle başları / seçenekler basılı) ya da sınav gibi (boş alan). Cevap anahtarı ayrı sayfada. Kendimi değerlendir kutusu.
  // Cevap alanı: sayısal derste kareli (ders kodu mat… ya da veride kagit: "kareli"), diğerlerinde çizgili.
  const yzK = s => fx(esc(s));
  const YZ_KESIR_CSS = `.kesir-w{display:inline-flex;align-items:center;gap:1px;vertical-align:middle;white-space:nowrap}.kesir{display:inline-grid;text-align:center;font-size:.82em;line-height:1.05;margin:0 2px;vertical-align:middle}.kesir>span:first-child{border-bottom:1.5px solid currentColor;padding:0 3px 1px}.kesir>span:last-child{padding:1px 3px 0}sup.us{font-size:.68em;font-weight:800;vertical-align:super;line-height:0}.devir{text-decoration:overline;text-decoration-thickness:1.5px}`;
  const YZ_CK = { hatirla: "Hatırla ve Tekrarla", meb: null, tekrar: "Konu Tekrarı · Benzer Sorular", kuark: null };
  function yzKagitSec(bolum) {
    const D = YZ.d, eski = $("#yzCk"); if (eski) eski.remove();
    const ad = bolum === "meb" ? yzSoruB() : bolum === "kuark" ? yzKuarkAd() : YZ_CK[bolum];
    const simdi = YZ.yer && YZ.yer[0] === "hatirla" && typeof YZ.yer[1] === "number" ? D.kazanimlar[YZ.yer[1]] : null;
    const konular = D.kazanimlar.filter(z => bolum === "hatirla" ? (z.tekrar || []).length : bolum === "meb" ? D.mebSorular.some(q => q.kazanim === z.kod) : bolum === "tekrar" ? D.mebSorular.some(q => q.kazanim === z.kod && (q.ikizler || []).length) : D.kuarkHata.some(h => h.kazanim === z.kod));
    const d = document.createElement("div"); d.id = "yzCk"; d.className = "yz-ck-zemin";
    d.innerHTML = `<div class="yz-ck-kutu" role="dialog" aria-modal="true" aria-labelledby="yzCkB"><h2 id="yzCkB">${ICON.yazdir}Çalışma kâğıdı · ${esc(ad)}</h2>
      <label class="yz-ck-s"><span>Konu</span><select data-ck-konu><option value="">Hepsi${yzOncVar() && bolum === "meb" ? " (önce banko sorular)" : ""}</option>${konular.map(z => `<option value="${esc(z.kod)}"${simdi && simdi.kod === z.kod ? " selected" : ""}>${esc(z.kisa)}</option>`).join("")}</select></label>
      <fieldset class="yz-ck-s"><legend>Sürüm</legend>
        <label><input type="radio" name="ckSurum" value="ipuclu" checked> <b>İpuçlu</b> · ${bolum === "hatirla" ? "boşlukların yanında seçenekler" : bolum === "kuark" ? "seçenekler ve tamamlanacak cümle" : "kalıp notu ve cümle başları basılı"}</label>
        <label><input type="radio" name="ckSurum" value="sinav"> <b>Sınav gibi</b> · ${bolum === "hatirla" ? "yalnız boşluk" : "yalnız soru ve boş alan"}</label></fieldset>
      <label class="yz-ck-c"><input type="checkbox" data-ck-anahtar checked> Cevap anahtarı (son sayfada, istersen yazdırma)</label>
      <label class="yz-ck-c"><input type="checkbox" data-ck-deg checked> Kendimi değerlendir kutusu</label>
      <p class="ek">Yazdırma penceresinde <b>Hedef: “PDF olarak kaydet”</b> seçersen PDF iner; yazıcıyı seçersen doğrudan basılır.</p>
      <div class="row"><button class="btn ghost" data-ck-iptal>Vazgeç</button><button class="btn primary" data-ck-yap>Kâğıdı oluştur</button></div></div>`;
    document.body.appendChild(d);
    const kapat = () => d.remove();
    d.onclick = e => { if (e.target === d || e.target.closest("[data-ck-iptal]")) kapat(); };
    d.onkeydown = e => { if (e.key === "Escape") kapat(); };
    $("[data-ck-yap]", d).onclick = () => { const o = { konu: $("[data-ck-konu]", d).value, surum: $("input[name=ckSurum]:checked", d).value, anahtar: $("[data-ck-anahtar]", d).checked, deg: $("[data-ck-deg]", d).checked };
      if (yzKagit(bolum, o, ad) !== false) kapat(); };
    $("[data-ck-yap]", d).focus();
  }
  function yzKagit(bolum, o, ad) {
    const D = YZ.d, ip = o.surum === "ipuclu", kareli = (D.kagit || (/^mat/.test(S.ders.kod || "") ? "kareli" : "cizgili")) === "kareli";
    const secK = z => !o.konu || z === o.konu, kaz = kod => yzKaz(kod).kisa;
    const gun = D.tarih ? Math.round((new Date(D.tarih + "T00:00") - new Date(new Date().toDateString())) / 864e5) : null;
    const alan = (n, sinif = "") => `<div class="alan ${kareli ? "kareli" : "cizgili"} ${sinif}" style="height:${n * 9}mm"></div>`;
    const deg = (ne = "Bu soruyu") => o.deg ? `<p class="deg">${esc(ne)}: ☐ kendim yaptım &nbsp; ☐ ipucuyla yaptım &nbsp; ☐ yapamadım</p>` : "";
    const tetikli = m => { let h = yzK(m.soru); if (ip) (m.tetik || []).forEach(t => { h = h.replace(yzK(t), `<u><b>${yzK(t)}</b></u>`); }); return h; };
    const onc = q => q.oncelik && YZ_ONC[q.oncelik] ? ` <span class="onc o${q.oncelik}">${YZ_ONC[q.oncelik][0]} ${YZ_ONC[q.oncelik][1]}</span>` : "";
    const soruBlok = (q, baslik, ana) => `<section class="s sq"><div class="ust"><h3>${baslik}${onc(ana || q)} <small>${esc(kaz(q.kazanim || (ana || {}).kazanim))}</small></h3>
      ${(q.metin || []).map(x => `<p>${yzK(x)}</p>`).join("")}${q.svg ? `<div class="g">${q.svg}</div>` : ""}</div>
      ${q.maddeler.map(m => { const ps = (m.basamak || {}).parcalar || [];
        return `<div class="m"><p class="ms"><b>${m.harf})</b> ${tetikli(m)}</p>
        ${ip && m.kalipNot ? `<p class="kn">💡 ${yzK(m.kalipNot)}</p>` : ""}
        ${ip && ps.length ? `<div class="ps">${ps.map(p => `<div class="p"><span>${yzK(p.bas)}</span><i></i></div>`).join("")}</div>${alan(2)}` : alan(Math.min(8, 3 + Math.max(ps.length, 1)))}</div>`; }).join("")}${deg()}</section>`;
    const anahtarBlok = (q, baslik) => `<div class="ak"><h4>${baslik}</h4>${q.maddeler.map(m => `<p><b>${m.harf})</b> ${m.kisaCevap ? `<b>Bu kadarı yeter:</b> ${yzK(m.kisaCevap)}` : yzK(m.cevap || "")}</p>
      ${m.kisaCevap && m.cevap ? `<p class="uz">Uzun örnek: ${yzK(m.cevap)}</p>` : ""}${(m.anahtarlar || []).length ? `<p class="uz">Puan getiren parçalar: ${m.anahtarlar.map(a => "☐ " + yzK(a.ad)).join(" &nbsp; ")}</p>` : ""}`).join("")}</div>`;
    let govde = "", anahtar = "", say = 0;
    if (bolum === "hatirla") {
      D.kazanimlar.filter(z => secK(z.kod) && (z.tekrar || []).length).forEach(z => { say++;
        const cumle = t => yzK(t.c.replace(/\{([^{}]+)\}/g, "\u0001$1\u0002")).replace(/\u0001([^\u0002]+)\u0002/g, (x, b) => `<span class="bos"></span>${ip ? `<small class="sec">(${shuffle(b.split("|").map(v => v.trim())).join(" / ")})</small>` : ""}`);
        govde += `<section class="s"><h3>${esc(z.kisa)} <small>${esc(z.kod)}</small></h3><p class="yon">Boşlukları doldur.${ip ? " Parantezdeki seçeneklerden doğrusunu yaz." : ""}</p>
          <ol class="ht">${z.tekrar.map(t => `<li>${cumle(t)} <small class="sy">(${esc(t.s)})</small></li>`).join("")}</ol>${deg("Bu konuyu")}</section>`;
        anahtar += `<div class="ak"><h4>${esc(z.kisa)}</h4><ol class="ht">${z.tekrar.map(t => `<li>${yzK(t.c.replace(/\{([^|{}]+)[^{}]*\}/g, "【$1】")).replace(/【([^】]+)】/g, "<b><u>$1</u></b>")}</li>`).join("")}</ol>
          <p class="uz"><b>Hatırla kartı:</b></p><ul class="hk">${z.maddeler.map(m => `<li>${yzK(m).replace(/&lt;(\/?)b&gt;/g, "<$1b>")}</li>`).join("")}</ul></div>`; });
    } else if (bolum === "meb" || bolum === "tekrar") {
      const mebler = (yzOncVar() ? [3, 2, 1, 0].flatMap(x => D.mebSorular.filter(q => (q.oncelik || 0) === x)) : D.mebSorular).filter(q => secK(q.kazanim));
      mebler.forEach(q => {
        if (bolum === "meb") { say++; govde += soruBlok(q, `${esc(yzSoruE())} ${q.no}`); anahtar += anahtarBlok(q, `${esc(yzSoruE())} ${q.no}`); return; }
        (q.ikizler || []).forEach((z, j) => { say++; const b = `Benzer soru ${say} <small>(${esc(yzSoruE())} ${q.no} benzeri)</small>`;
          govde += soruBlok({ ...z, kazanim: z.kazanim || q.kazanim }, b, q); anahtar += anahtarBlok(z, `Benzer soru ${say}`); }); });
    } else {
      D.kuarkHata.filter(h => secK(h.kazanim)).forEach(h => { say++;
        const t = h.tamamla;
        govde += `<section class="s"><h3>${say}. <small>${esc(kaz(h.kazanim))}</small></h3><p class="ms"><b>Yazılı sorusu:</b> ${yzK(h.soru)}</p>
          <p class="pisi"><b>${esc(yzEk(yzBot(), "in"))} cevabı:</b> “${yzK(h.kuark)}”</p>
          <p class="ms"><b>a)</b> ${esc(yzEk(yzBot(), "in"))} cevabında ne eksik ya da yanlış?</p>
          ${ip ? `<ul class="sk">${shuffle(h.secenekler.slice()).map(x => `<li>☐ ${yzK(x)}</li>`).join("")}</ul>` : alan(2)}
          <p class="ms"><b>b)</b> Tam puanlık cevabı yaz.</p>
          ${ip && t ? `<p class="tm">${yzK(t.once)} <span class="bos uzun"></span> ${yzK(t.sonra)}</p>` : alan(3)}${deg()}</section>`;
        anahtar += `<div class="ak"><h4>${say}.</h4><p><b>a)</b> ${yzK(h.secenekler[h.dogru])}</p><p><b>b)</b> ${yzK(h.dogruCevap)}</p></div>`; });
    }
    if (!say) { alert("Bu seçimde basılacak soru yok."); return false; }
    const w = open("", "_blank");
    if (!w) { alert("Yazdırma penceresi açılamadı. Tarayıcının açılır pencere engelini kapatıp tekrar dene."); return false; }
    const konuAd = o.konu ? kaz(o.konu) : "Bütün konular";
    w.document.write(`<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>${esc(S.ders.ders)} · ${esc(ad)} · ${esc(konuAd)} · Çalışma kâğıdı</title><style>
      body{font-family:Nunito,Segoe UI,Arial,sans-serif;color:#111;margin:14mm 14mm;font-size:12.5pt;line-height:1.45}
      header{display:flex;justify-content:space-between;gap:12px;border-bottom:2px solid #111;padding-bottom:6px;margin-bottom:10px} header small{display:block;color:#444} h1{font-size:15pt;margin:0}
      .bilgi{text-align:right;font-size:11pt;white-space:nowrap}
      h3{margin:12px 0 4px;font-size:13pt} h3 small,h4 small{font-weight:400;color:#555;font-size:10pt} .s{break-inside:avoid-page;margin-bottom:10px;padding-bottom:6px;border-bottom:1px dashed #bbb} .s.sq{break-inside:auto} .ust{break-inside:avoid-page;break-after:avoid-page} .m{break-inside:avoid-page}
      .m{margin:4px 0 8px} .ms{margin:4px 0} .kn{margin:2px 0 4px;font-size:11pt;background:#fff6d6;border-left:3px solid #e0b100;padding:3px 8px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
      .ps .p{display:flex;align-items:flex-end;gap:6px;margin:6px 0} .ps .p span{white-space:nowrap;font-weight:600} .ps .p i{flex:1;border-bottom:1.5px solid #555;height:20px}
      .alan{border:1px solid #9aa4b5;border-radius:6px;margin:4px 0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
      .kareli{background-image:linear-gradient(#cfd7e6 1px,transparent 1px),linear-gradient(90deg,#cfd7e6 1px,transparent 1px);background-size:5mm 5mm}
      .cizgili{background-image:repeating-linear-gradient(transparent 0,transparent calc(9mm - 1px),#b8c0cf calc(9mm - 1px),#b8c0cf 9mm)}
      .g{background:#1b2340;border-radius:10px;padding:6px;max-width:400px;margin:4px 0;-webkit-print-color-adjust:exact;print-color-adjust:exact} .g svg{width:100%;height:auto;display:block}
      .onc{font-size:9.5pt;border:1px solid #333;border-radius:999px;padding:0 6px;font-weight:700} .o3{background:#d3f9d8} .o2{background:#fff3bf} .o1{background:#f1f3f5}
      .deg{font-size:10.5pt;color:#333;margin:6px 0 0} .yon{margin:2px 0;color:#333}
      .ht li{margin:7px 0} .bos{display:inline-block;min-width:34mm;border-bottom:1.5px solid #333;height:1em;vertical-align:baseline} .bos.uzun{min-width:60mm} .sec{color:#555} .sy{color:#888;font-size:9pt}
      .pisi{background:#f1f3f8;border-radius:8px;padding:4px 10px;margin:4px 0;-webkit-print-color-adjust:exact;print-color-adjust:exact} .sk{list-style:none;padding-left:6px;margin:2px 0} .sk li{margin:3px 0} .tm{margin:6px 0}
      .anahtar{break-before:page} .anahtar h2{font-size:14pt;border-bottom:2px solid #111;padding-bottom:4px} .ak{break-inside:avoid-page;margin:8px 0;padding-bottom:6px;border-bottom:1px dashed #ccc} .ak h4{margin:4px 0} .ak p{margin:2px 0} .uz{font-size:10.5pt;color:#333} .hk{font-size:10.5pt;margin:2px 0}
      ${YZ_KESIR_CSS}
      @media print{body{margin:10mm 12mm}}</style></head><body>
      <header><div><h1>${esc(S.ders.ders)} · ${esc(ad)}</h1><small>${esc(D.baslik)} · ${esc(konuAd)} · ${ip ? "İpuçlu" : "Sınav gibi"}${gun !== null && gun >= 0 ? ` · ${gun === 0 ? "Yazılı bugün" : gun === 1 ? "Yazılı yarın" : `Yazılıya ${gun} gün`}` : ""}</small></div>
        <div class="bilgi">Ad: ______________<br>Tarih: ____ / ____</div></header>
      ${govde}
      ${o.anahtar ? `<section class="anahtar"><h2>Cevap anahtarı · ${esc(ad)}</h2>${anahtar}</section>` : ""}
      <script>window.onload=()=>setTimeout(()=>print(),400)<\/script></body></html>`);
    w.document.close();
    KAYIT.olay("yazili-yazdir", { mod: "ck-" + bolum, surum: o.surum, konu: o.konu || "hepsi" });
  }

  // Yazdır: soru kâğıdı (cevap satırlarıyla) ya da cevap anahtarı (örnek cevap + puanlama listesi)
  function yzYazdir(p, anahtar) {
    const w = open("", "_blank");
    if (!w) { alert("Yazdırma penceresi açılamadı. Tarayıcının açılır pencere engelini kapatıp tekrar dene."); return; }
    const satir = n => `<div class="sat"></div>`.repeat(n);
    const esc = yzK;   // kesir/devirli yazımı kâğıtta da ([[7/4]] → alt alta)
    const govde = p.sorular.map((q, n) => `<section class="s"><h3>${n + 1}. <small>(${q.puan} puan)</small></h3>${(q.metin || []).map(x => `<p>${esc(x)}</p>`).join("")}
      ${q.svg ? `<div class="g">${q.svg}</div>` : ""}
      ${q.maddeler.map(m => `<div class="m"><p><b>${m.harf})</b> ${esc(m.soru)} <small>(${m.puan} puan)</small></p>
        ${anahtar ? `<div class="cv"><b>Örnek cevap:</b> ${esc(m.cevap)}</div><ul class="rb">${(m.anahtarlar || []).map(a => `<li>☐ ${esc(a.ad)} <small>(${Math.round(m.puan / m.anahtarlar.length * 10) / 10} puan)</small></li>`).join("")}</ul>` : satir(4)}</div>`).join("")}</section>`).join("");
    w.document.write(`<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>${esc(p.ad)}${anahtar ? " · Cevap Anahtarı" : ""}</title><style>
      body{font-family:Nunito,Segoe UI,Arial,sans-serif;color:#111;margin:18mm 16mm;font-size:13pt;line-height:1.45}
      header{display:flex;justify-content:space-between;gap:12px;border-bottom:2px solid #111;padding-bottom:8px;margin-bottom:14px} header small{display:block;color:#444}
      h1{font-size:16pt;margin:0} h3{margin:14px 0 6px} .s{break-inside:avoid-page;margin-bottom:10px} .m{margin:6px 0 12px} .sat{border-bottom:1px solid #999;height:28px}
      .g{background:#1b2340;border-radius:10px;padding:6px;max-width:440px;-webkit-print-color-adjust:exact;print-color-adjust:exact} .g svg{width:100%;height:auto;display:block}
      .cv{background:#f1f3f8;border-radius:8px;padding:6px 10px;-webkit-print-color-adjust:exact;print-color-adjust:exact} .rb{margin:4px 0 0;padding-left:18px;list-style:none} .not{color:#444;font-size:10pt;margin-top:16px}
      ${YZ_KESIR_CSS}
      @media print{body{margin:12mm}}</style></head><body>
      <header><div><h1>${esc(S.ders.ders)} · ${esc(YZ.d.baslik)} · ${esc(p.ad)}${anahtar ? " · CEVAP ANAHTARI" : ""}</h1><small>${yzSoruSay()} soru · ${YZ.d.sure || 40} dakika · toplam 100 puan</small></div>${anahtar ? "" : "<div>Ad Soyad: ____________________<br>Puan: ______</div>"}</header>
      ${govde}<p class="not">${esc(YZ.d.puanNotu || "")} ${anahtar ? "Her işaretli parça, maddenin puanının eşit bir payını alır." : ""}</p>
      <script>window.onload=()=>setTimeout(()=>print(),300)<\/script></body></html>`);
    w.document.close();
    KAYIT.olay("yazili-yazdir", { prova: p.id, mod: anahtar ? "anahtar" : "kagit" });
  }

  // ---------- Kuark / ders botu ----------
  function setupBot() {
    const b = S.ders.bot; if (!b) return;
    const hist = {};
    const fab = document.createElement("button");
    fab.className = "bot-fab"; fab.innerHTML = `${b.svg}<span>${esc(b.dugme || b.ad + "'a sor")}</span>`;
    const panel = document.createElement("section");
    panel.className = "bot-panel"; panel.hidden = true; panel.setAttribute("aria-label", b.ad);
    panel.innerHTML = `<div class="bot-head">${b.svg}<div class="t"><b>${esc(b.ad)}</b><small>${esc(S.ders.ders)} robotu</small></div><button aria-label="Kapat" id="botClose">×</button></div>
      <div class="bot-note">Yapay zekâ ile çalışır (Google Gemini). Kişisel bilgi yazma. Cevaplar yanlış olabilir, kitapla kontrol et.</div>
      <div class="bot-msgs" id="botMsgs" aria-live="polite"></div>
      <div class="bot-sugg" id="botSugg"></div>
      <form class="bot-form" id="botForm"><input id="botIn" maxlength="500" autocomplete="off" placeholder="Sorunu yaz…"><button class="btn primary" type="submit">Sor</button></form>`;
    document.body.append(fab, panel);

    const msgs = $("#botMsgs"), input = $("#botIn");
    const add = (cls, text) => { const m = document.createElement("div"); m.className = "msg " + cls; m.textContent = text; msgs.appendChild(m); msgs.scrollTop = msgs.scrollHeight; return m; };
    const drawHist = () => {
      msgs.innerHTML = ""; const h = hist[S.konu] || [];
      add("bot", b.karsilama.replace("{konu}", S.data ? S.data.baslik : S.botBaslik || ""));
      h.forEach(x => add(x.rol === "user" ? "me" : "bot", x.metin));
      $("#botSugg").innerHTML = (b.oneriler || []).map(s => `<button type="button">${esc(s)}</button>`).join("");
    };
    const open = () => {
      if (!store.get("ela7:bot-onay", false)) return consent(open);
      panel.hidden = false; fab.hidden = true; drawHist(); input.focus();
    };
    const close = () => { panel.hidden = true; fab.hidden = false; };
    fab.onclick = open; $("#botClose").onclick = close;
    $("#botSugg").onclick = e => { const s = e.target.closest("button"); if (s) send(s.textContent); };
    $("#botForm").onsubmit = e => { e.preventDefault(); const t = input.value.trim(); if (t) send(t); };
    S.onKonu = () => { if (!panel.hidden) drawHist(); };
    // Robot koçun "Birlikte bakalım" düğmesi: paneli açar ve soruyu bağlamıyla gönderir
    S.botSor = text => { const go = () => { KOC.kapat(); panel.hidden = false; fab.hidden = true; drawHist(); send(text); }; if (!store.get("ela7:bot-onay", false)) return consent(go); go(); };

    let busy = false;
    async function send(text) {
      if (S.konu === "animasyon") { input.value = ""; add("me", text); add("bot", `Önce listeden bir konu seç; o konudaki sorularını cevaplarım.`); return; }
      if (busy) return; busy = true; input.value = "";
      const h = hist[S.konu] = hist[S.konu] || [];
      h.push({ rol: "user", metin: text }); add("me", text); KAYIT.olay("robot-soru", { metin: kisa(text, 80) });
      const w = add("bot wait", `${b.ad} düşünüyor…`);
      try {
        const r = await fetch("/api/sor", { method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ ders: S.ders.kod, konu: S.konu === "beceri" ? ((S.bc || {}).botKonu || "u1k6") : S.konu === "dedektif" ? ((S.dt || {}).botKonu || "u1k6") : S.konu, mesajlar: h.slice(-8) }) });
        const j = await r.json().catch(() => ({}));
        w.remove();
        if (!r.ok || !j.cevap) throw new Error(j.hata || "hata");
        h.push({ rol: "bot", metin: j.cevap }); add("bot", j.cevap);
      } catch (err) {
        w.remove(); h.pop();
        add("bot err", err.message && err.message !== "hata" ? err.message : `${b.ad} şu an cevap veremiyor. Biraz sonra tekrar dene. Bu arada "Konuya Bak" bölümündeki Merak Kutusu'na bakabilirsin.`);
      }
      busy = false;
    }
    function consent(then) {
      const m = document.createElement("div"); m.className = "modal";
      m.innerHTML = `<div class="modal-box" role="dialog" aria-modal="true"><h3>${esc(b.ad)} ile konuşmadan önce</h3>
        <ul><li>${esc(b.ad)} bir yapay zekâ robotudur, insan değildir.</li>
        <li>Google Gemini ile çalışır. Yazdıkların Google tarafından ürünlerini geliştirmek için kullanılabilir ve Google çalışanları tarafından okunabilir.</li>
        <li>Adını, soyadını, adresini, telefonunu, okulunu ve şifreni yazma.</li>
        <li>Sadece ${esc(S.ders.ders)} dersiyle ilgili sorulara cevap verir. Cevaplar bazen yanlış olabilir, kitabınla kontrol et.</li></ul>
        <div class="row"><button class="btn primary" id="okBot">Anladım</button><button class="btn ghost" id="noBot">Vazgeç</button></div></div>`;
      document.body.appendChild(m);
      $("#okBot", m).onclick = () => { store.set("ela7:bot-onay", true); m.remove(); then(); };
      $("#noBot", m).onclick = () => m.remove();
      $("#okBot", m).focus();
    }
  }

  // =================================================================
  // ---------- Veli raporu (#rapor, PIN'li) — geçici rapor; ileride Veli Paneli'ne taşınacak ----------
  // Son 7 günün oturumları, gün özeti, zorlanılan sorular, ayarlar ve yedek (indir / geri yükle / CSV).
  // =================================================================
  const sha = async t => { try { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("ela7:" + t)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join(""); } catch (e) { return "x" + t; } };
  const dersAd = k => (DERS_LISTE.find(x => x[0] === k) || [])[1] || k || "—";
  const saat = ts => { const d = new Date(ts); return `${p2(d.getHours())}:${p2(d.getMinutes())}`; };
  const GUNLER = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"];
  const gunAdi = ts => { const d = new Date(ts); return `${d.getDate()} ${AYLAR[d.getMonth()]} ${GUNLER[d.getDay()]}`; };
  const dk = ms => Math.round(ms / 60000);

  // Olaylardan oturum özetleri (yedek dosyasına da yazılır)
  function ozetle(olaylar) {
    const m = new Map();
    olaylar.forEach(o => {
      let z = m.get(o.oturum);
      if (!z) m.set(o.oturum, z = { oturum: o.oturum, cihaz: o.cihaz, bas: o.ts, bit: o.ts, aktifMs: 0, dersler: {}, soru: 0, ilkSoru: 0, ilk1: 0, ilk2: 0, ilk0: 0, ipucu: 0, hizli: 0, hizliYanlis: 0, rastgele: 0, hizliGecis: 0, atlama: 0, robot: 0, robotSoru: 0, nasil: {}, testler: [], sinavlar: [], _son: o.ts });
      const ara = o.ts - z._son; if (ara > 0) z.aktifMs += Math.min(ara, BOSLUK_TAVAN); z._son = o.ts; z.bit = o.ts;
      if (o.ders && o.olay !== "rapor-ac") { const dd = z.dersler[o.ders] = z.dersler[o.ders] || {}; if (o.konuBaslik) dd[o.konuBaslik] = (dd[o.konuBaslik] || 0) + 1; }
      if (o.olay === "soru") { z.soru++; if (!o.tekrar) { z.ilkSoru++; z["ilk" + o.sonuc]++; } if (o.ipucu) z.ipucu++; if ((o.bayrak || []).includes("hizli")) { z.hizli++; if (o.sonuc !== 1) z.hizliYanlis++; } }
      if (o.olay === "oyun-rastgele") z.rastgele++;
      if (o.olay === "adim" && (o.bayrak || []).includes("hizli-gecis")) z.hizliGecis++;
      if (o.olay === "atlama") z.atlama++;
      if (o.olay === "robot") z.robot++;
      if (o.olay === "robot-soru") z.robotSoru++;
      if (o.olay === "robot-cevap" && o.mesaj === "nasil") z.nasil[o.secim] = (z.nasil[o.secim] || 0) + 1;
      if (o.olay === "sinav-bitti") z.sinavlar.push({ ders: o.ders, konu: o.konuBaslik, dogru: o.dogru, toplam: o.toplam, sureDk: o.sureDk });
      if (o.olay === "hatirla") { z.hatirla = (z.hatirla || 0) + 1; if (!o.sonuc) z.hatirlamadi = (z.hatirlamadi || 0) + 1; }
      if (o.olay === "test-bitti") z.testler.push({ ders: o.ders, konu: o.konuBaslik, tur: o.tur, ilk1: o.ilk1, toplam: o.toplam, sureDk: o.sureDk });
    });
    return [...m.values()].map(z => { const { _son, ...r } = z; return { ...r, basT: yerelZaman(z.bas), aktifDk: dk(z.aktifMs) }; });
  }

  const indir = (ad, icerik, tip) => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([icerik], { type: tip })); a.download = ad; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); };
  const CSV_ALAN = ["t", "ders", "konu", "konuBaslik", "bolum", "olay", "soru", "tur", "sonuc", "sureSn", "ilkSn", "esikSn", "ipucu", "yanlis", "kanit", "tekrar", "bayrak", "kavram", "adim", "adimTur", "oyun", "yanlis", "mesaj", "secim", "metin", "ilk1", "ilk2", "ilk0", "toplam", "oturum", "cihaz"];
  async function yedekIndir() {
    KAYIT.bosalt(); await new Promise(r => setTimeout(r, 300));
    const olaylar = await KDB.hepsi(), ilerleme = {};
    try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith("ela7:") && k !== "ela7:pin") ilerleme[k] = localStorage.getItem(k); } } catch (e) {}
    const veri = { tur: "ela7dersleri-yedek", v: KAYIT_V, olusturma: yerelZaman(simdi()), kaynak: location.origin, cihaz: cihazId,
      okuma: "Claude için: önce 'sozluk'u oku. 'oturumlar' her çalışma oturumunun özeti, 'olaylar' ayrıntılı kayıt, 'ilerleme' sitenin cihazda tuttuğu durum (geri yükleme için).",
      sozluk: KAYIT_SOZLUK, oturumlar: ozetle(olaylar), olaylar, ilerleme };
    indir(`ela7-yedek-${gun()}.json`, JSON.stringify(veri, null, 1), "application/json");
  }
  async function yedekYukle(dosya, durum) {
    try {
      const v = JSON.parse(await dosya.text());
      if (v.tur !== "ela7dersleri-yedek") throw new Error("Bu dosya bir Ela'nın Defteri yedeği değil.");
      if (!confirm(`${v.olusturma} tarihli yedek yüklenecek. Bu cihazdaki ilerleme yedektekiyle değiştirilecek, kayıtlar birleştirilecek. Devam edilsin mi?`)) return;
      Object.entries(v.ilerleme || {}).forEach(([k, x]) => { try { localStorage.setItem(k, x); } catch (e) {} });
      const var_ = new Set((await KDB.hepsi()).map(o => o.k));
      await KDB.yaz((v.olaylar || []).filter(o => o && o.k && !var_.has(o.k)));
      durum.textContent = "Yedek yüklendi. Sayfa yenileniyor…"; setTimeout(() => location.reload(), 900);
    } catch (e) { durum.textContent = "Yüklenemedi: " + (e.message || "dosya okunamadı"); }
  }

  // Ders sayfalarındaki eski #rapor adresi Veli Paneli'ne yönlenir.
  function openRapor() { location.href = "../veli/"; }

  // =================================================================
  // ---------- Veli Paneli (/veli/, body data-sayfa="veli") ----------
  // Bu cihazdaki bütün derslerin kaydını tek yerde gösterir: Genel sekmesi + her ders için ayrı sekme.
  // PIN'li. Rapor seçilen dersler ve dönem için JSON (Claude için, alan sözlüğüyle) ya da CSV (Excel) olarak iner.
  // Faz 3'te veri kaynağı Firebase olacak; görünüm aynı kalacak.
  // =================================================================
  const DERS_LISTE = [["tr1", "Türkçe", "#c99a06"], ["mat1", "Matematik", "#1f9e8f"], ["fen1", "Fen Bilimleri", "#ff7a33"],
    ["ing1", "İngilizce (MEB)", "#1d6fa3"], ["own1", "İngilizce (Own It)", "#7a5ce0"], ["sos1", "Sosyal Bilgiler", "#2f8f5f"],
    ["din1", "Din Kültürü", "#1a7f86"], ["bil1", "Teknoloji ve Tasarım", "#9b3fa6"]];
  const dersRenk = k => (DERS_LISTE.find(x => x[0] === k) || [])[2] || "#8a8fa3";
  const gunKey = ts => yerelZaman(ts).slice(0, 10);
  const yuzde2 = (a, b) => b ? `%${Math.round(a / b * 100)}` : "—";

  // Aktif süreyi gün ve derse dağıt: aynı oturumda ardışık olaylar arası boşluk (en çok 3 dk) sonraki olayın dersine yazılır.
  function aktifDagit(olaylar) {
    const m = {}, son = {};
    olaylar.forEach(o => {
      const s = son[o.oturum]; son[o.oturum] = o.ts;
      if (s === undefined || !o.ders) return;
      const g = gunKey(o.ts); (m[g] = m[g] || {})[o.ders] = (m[g][o.ders] || 0) + Math.min(o.ts - s, BOSLUK_TAVAN);
    });
    return m;
  }

  // Bir dersin konu konu durumu (panelde tablo, raporda "konuDurumu")
  function konuDurumu(kod, ders, olaylar) {
    const g = k => VELI.oku(`ela7:${kod}:${k}`), satir = [], esik = esikOf(VELI.ayar());
    (ders.uniteler || []).forEach(u => u.konular.filter(k => k.hazir).forEach(k => {
      const sonIs = olaylar.filter(o => o.ders === kod && o.konu === k.id).reduce((a, o) => Math.max(a, o.ts), 0) || null;
      if (k.tur === "tarama") {
        const r = g("durak:" + k.id), yarim = !!g("akis:" + k.id);
        const sv = g("sinavlar:" + k.id) || [], sl = sv[sv.length - 1];
        satir.push({ unite: u.ad, id: k.id, baslik: k.baslik, tur: "durak", durum: konuIsaretHesap(g, k, esik) || "baslanmadi", tarama: r ? { tarih: r.t, dogru: r.dogru, toplam: r.toplam, kez: r.kez, sonraki: r.n } : null, yarim, sonIs,
          sinav: sl ? { tarih: sl.t, dogru: sl.dogru, toplam: sl.toplam, kez: sv.length, ilk: { dogru: sv[0].dogru, toplam: sv[0].toplam }, yeniden: sl.yeniden || null, mod: sl.mod || "sonda" } : null });
      } else {
        const tl = g("testler:" + k.id) || [], sn = g("sonuc:" + k.id) || {};
        const zorEv = olaylar.filter(o => o.ders === kod && o.konu === k.id && o.olay === "soru" && o.sonuc === 0 && o.kavram).map(o => o.kavram);
        satir.push({ unite: u.ad, id: k.id, baslik: k.baslik, tur: "konu", durum: konuIsaretHesap(g, k, esik) || "baslanmadi",
          ogren: g("ogren-bitti:" + k.id) ? "bitti" : g("adim:" + k.id) !== null ? `${g("adim:" + k.id) + 1}. adımda` : "başlamadı",
          testIlk: tl[0] ? { tarih: tl[0].t, ilk1: tl[0].ilk1, toplam: tl[0].toplam } : null,
          testSon: tl.length > 1 ? { tarih: tl[tl.length - 1].t, ilk1: tl[tl.length - 1].ilk1, toplam: tl[tl.length - 1].toplam, kez: tl.length } : null,
          testYarim: !!g("akis:test:" + k.id),
          zorlandigi: [...new Set([...Object.keys(sn).filter(a => sn[a] !== 1), ...zorEv])], sonIs });
      }
    }));
    return satir;
  }

  // Seçilen dersler ve dönem için rapor dosyası
  async function raporIndir(dersler, gunSay, bicim) {
    KAYIT.bosalt(); await new Promise(r => setTimeout(r, 300));
    const sinir = gunSay ? simdi() - gunSay * 864e5 : 0, hepsi = VELI.bulut ? VELI.olaylar : (await KDB.hepsi()).filter(o => o.olay !== "rapor-ac");
    const ev = hepsi.filter(o => o.ts >= sinir && (dersler.includes(o.ders)));
    const ad = dersler.length === DERS_LISTE.length ? "tum" : dersler.join("-"), tarih = gun();
    if (bicim === "csv") {
      const alan = [...new Set(CSV_ALAN)], h = v => { const t = Array.isArray(v) ? v.join(" | ") : v ?? ""; return /[;"\n]/.test(String(t)) ? `"${String(t).replace(/"/g, '""')}"` : String(t); };
      return indir(`ela7-rapor-${ad}-${tarih}.csv`, "﻿" + [alan.join(";"), ...ev.map(o => alan.map(a => h(o[a])).join(";"))].join("\r\n"), "text/csv");
    }
    const konular = {};
    for (const kod of dersler) { const d = VELI.dersler[kod]; if (d) konular[kod] = { ders: d.ders, konular: konuDurumu(kod, d, hepsi) }; }
    const hd = hepsi.filter(o => dersler.includes(o.ders) || o.olay === "mod"), ay = VELI.ayar(), { isaretler = [], ...ayarlar } = ay;
    const kullanim = { mod: modBul(ay), modAdi: modAdi(modBul(ay)), ayarlar, tamamEsik: esikOf(ay),
      modlar: Object.fromEntries(MOD_SIRA.map(m => [m, { ad: MODLAR[m].ad, aciklama: MODLAR[m].kisa, ayar: MODLAR[m].ayar }])),
      isaretler: [...isaretler].sort((a, b) => a.ts - b.ts).map(i => ({ tarih: i.g, not: i.not, tur: i.tur || "elle" })) };
    const olcumler = { tanim: OLCUM_TANIM, son14Gun: olcum(hd.filter(o => o.ts >= simdi() - 14 * 864e5)), haftalik: haftalik(hd, 12),
      isaretKarsilastirma: [...isaretler].sort((a, b) => a.ts - b.ts).map(i => ({ tarih: i.g, not: i.not, ...karsilastir(hd, i.ts) })),
      seviyeOnerisi: (({ tur, hedef, metin }) => ({ tur, hedef: hedef || null, metin: metin.replace(/<[^>]+>/g, "") }))(seviyeOneri(hd, ay)) };
    const veri = { tur: "ela7dersleri-analiz", v: KAYIT_V, olusturma: yerelZaman(simdi()), kaynak: VELI.bulut ? `bulut (öğrenci: ${VELI.bulut.ogr.takmaAd}, bütün bağlı cihazlar)` : location.origin, cihaz: VELI.bulut ? "hepsi" : cihazId,
      kapsam: { dersler: dersler.map(k => `${k} (${dersAd(k)})`), donem: gunSay ? `son ${gunSay} gün` : "bütün kayıt" },
      okuma: "Claude için analiz paketi: önce 'sozluk'u oku. 'kullanim' kullanım modu, mod tanımları ve değişiklik işaretleri (mod değişimleri ve velinin elle koyduğu tarihler). 'olcumler' son 14 gün, haftalık gidiş (son 12 hafta) ve her işaret için önceki/sonraki 14 günün karşılaştırması ('tanim' alanlarda); amaç yapılan değişikliklerin işe yarayıp yaramadığını görmek. 'konuDurumu' her dersin konu konu durumu (durum: tamam = son test ilk denemede ≥ kullanim.tamamEsik, ogrendi, yarim, baslanmadi; Öğren; test ilk/son çözüş; zorlandığı kavramlar; tarama ve Sınav Provası). 'oturumlar' oturum özetleri, 'olaylar' seçilen dönemin ayrıntılı kaydı.",
      sozluk: KAYIT_SOZLUK, kullanim, olcumler, konuDurumu: konular, oturumlar: ozetle(ev), olaylar: ev };
    indir(`ela7-analiz-${ad}-${tarih}.json`, JSON.stringify(veri, null, 1), "application/json");
  }

  // PIN kapısı (bir kez belirlenir; oturum boyunca açık kalır)
  function pinKapi(c, devam) {
    const pin = store.get("ela7:pin", null);
    try { if (pin && sessionStorage.getItem("ela7:pin-ok") === pin) return devam(); } catch (e) {}
    c.innerHTML = `<div class="stage rp-pin"><p class="big">${pin ? "Veli PIN'ini yaz." : "Bu cihaz için bir veli PIN'i belirle (4–8 rakam). Ela bu paneli ve ayarları PIN olmadan açamaz."}</p>
      <form id="pinF" class="row"><input id="pin1" type="password" inputmode="numeric" pattern="[0-9]{4,8}" maxlength="8" placeholder="PIN" autocomplete="off" required>
      ${pin ? "" : `<input id="pin2" type="password" inputmode="numeric" pattern="[0-9]{4,8}" maxlength="8" placeholder="PIN tekrar" autocomplete="off" required>`}
      <button class="btn primary">${pin ? "Aç" : "Belirle ve aç"}</button></form><p class="ek" id="pinMsg"></p></div>`;
    $("#pinF").onsubmit = async e => {
      e.preventDefault(); const a = $("#pin1").value, b = $("#pin2") ? $("#pin2").value : a;
      if (!/^\d{4,8}$/.test(a)) return $("#pinMsg").textContent = "PIN 4–8 rakam olmalı.";
      if (a !== b) return $("#pinMsg").textContent = "İki PIN aynı değil.";
      const hs = await sha(a);
      if (pin && hs !== pin) return $("#pinMsg").textContent = "PIN yanlış.";
      if (!pin) store.set("ela7:pin", hs);
      try { sessionStorage.setItem("ela7:pin-ok", hs); } catch (e) {}
      devam();
    };
    $("#pin1").focus();
  }

  // Son N günün günlük aktif süresi, derslere göre yığılmış sütun grafiği (SVG)
  function grafikHTML(dagilim, gunSay, dersler) {
    const gunler = [...Array(gunSay)].map((_, i) => { const t = simdi() - (gunSay - 1 - i) * 864e5; return { g: gunKey(t), ts: t }; });
    const top = gunler.map(x => dersler.reduce((a, k) => a + ((dagilim[x.g] || {})[k] || 0), 0) / 60000);
    const mx = Math.max(10, Math.ceil(Math.max(...top) / 10) * 10), W = 700, H = 200, L = 34, B = 26, bw = (W - L) / gunSay;
    const y = v => H - B - v / mx * (H - B - 10);
    let s = `<svg class="rp-grafik" viewBox="0 0 ${W} ${H}" role="img" aria-label="Son ${gunSay} günün günlük çalışma süresi">`;
    [0, mx / 2, mx].forEach(v => s += `<line x1="${L}" x2="${W}" y1="${y(v)}" y2="${y(v)}" class="rp-izgara"/><text x="${L - 6}" y="${y(v) + 4}" text-anchor="end" class="rp-eks">${v}</text>`);
    gunler.forEach((x, i) => {
      let alt = 0; const X = L + i * bw + bw * .18, w = bw * .64;
      dersler.forEach(k => { const v = ((dagilim[x.g] || {})[k] || 0) / 60000; if (!v) return; s += `<rect x="${X}" y="${y(alt + v)}" width="${w}" height="${y(alt) - y(alt + v)}" fill="${dersRenk(k)}" rx="2"><title>${esc(dersAd(k))}: ${Math.round(v)} dk</title></rect>`; alt += v; });
      if (top[i] >= 1) s += `<text x="${X + w / 2}" y="${y(top[i]) - 4}" text-anchor="middle" class="rp-deger">${Math.round(top[i])}</text>`;
      s += `<text x="${X + w / 2}" y="${H - 8}" text-anchor="middle" class="rp-eks">${new Date(x.ts).getDate()}</text>`;
    });
    return s + `</svg><div class="rp-lejant">${dersler.map(k => `<span><i style="background:${dersRenk(k)}"></i>${esc(dersAd(k))}</span>`).join("")}<span class="rp-not">dakika · olaylar arası boşluklar (en çok 3 dk) toplanır</span></div>`;
  }

  // Veri kaynağı: VELI.bulut boşsa bu cihazın kaydı (PIN'li), doluysa veli hesabındaki öğrencinin bulut kaydı (bütün bağlı cihazlar).
  const VELI = { dersler: {}, sekme: "genel", bulut: null, olaylar: [], oku: k => store.get(k, null), ayar: () => ayar(), ayarYaz: a => store.set("ela7:ayar", a) };
  const yerelKaynak = () => Object.assign(VELI, { bulut: null, oku: k => store.get(k, null), ayar: () => ayar(), ayarYaz: a => store.set("ela7:ayar", a) });
  const HATA_TR = { "auth/invalid-credential": "E-posta ya da şifre yanlış.", "auth/wrong-password": "E-posta ya da şifre yanlış.", "auth/user-not-found": "Bu e-postayla kayıtlı hesap yok.",
    "auth/invalid-email": "E-posta adresi geçerli değil.", "auth/missing-password": "Şifreyi yaz.", "auth/weak-password": "Şifre en az 6 karakter olmalı.", "auth/email-already-in-use": "Bu e-postayla zaten hesap var. Giriş yap.",
    "auth/too-many-requests": "Çok fazla deneme yapıldı. Biraz bekleyip yeniden dene.", "auth/network-request-failed": "İnternet bağlantısı yok gibi görünüyor.",
    "auth/operation-not-allowed": "Bu giriş yöntemi Firebase'de açık değil (Authentication → Sign-in method).", "auth/admin-restricted-operation": "Anonim giriş Firebase'de açık değil (Authentication → Sign-in method → Anonymous).",
    "permission-denied": "İzin yok: Firestore kuralları yayımlanmamış ya da bu kayıt sana ait değil.", "unavailable": "Sunucuya ulaşılamadı. İnternet bağlantısını kontrol et." };
  const hataYaz = e => HATA_TR[e && e.code] || HATA_TR[String(e && e.code).replace("firestore/", "")] || (e && e.message) || "Bilinmeyen hata";
  const zamanOnce = ts => { if (!ts) return "henüz yok"; const d = Math.round((simdi() - ts) / 60000); return d < 1 ? "az önce" : d < 60 ? `${d} dk önce` : d < 1440 ? `${Math.round(d / 60)} saat önce` : tarihYaz(gunKey(ts)); };

  async function bootVeli() {
    if (!VELI.ilk) { VELI.ilk = 1; drawStars(); addEventListener("resize", drawStars); }
    const c = $("#content");
    c.innerHTML = `<div class="notice">Panel açılıyor…</div>`;
    let m = null;
    try { m = await BULUT.yukle(); } catch (e) { VELI.bulutHata = hataYaz(e); }
    if (m && m.veli()) return veliBulut(c, m);
    veliKapi(c, m);
  }

  // Giriş ekranı: veli hesabı + bu cihazın öğrenci bağlantısı + bulutsuz (bu cihaz, PIN'li) görünüm
  function veliKapi(c, m) {
    const b = BULUT.bilgi();
    c.innerHTML = `<div class="vk">
      <section class="vk-kart"><h3>Veli girişi</h3>
        ${m ? `<p class="ek">Hesabınla girince bütün bağlı cihazlardaki çalışmayı görürsün.</p>
        <form id="vkF" class="vk-form"><label>E-posta<input id="vkE" type="email" autocomplete="username" required></label>
          <label>Şifre<input id="vkS" type="password" autocomplete="current-password" minlength="6" required></label>
          <div class="row"><button class="btn primary" id="vkGir">Giriş yap</button><button class="btn" type="button" id="vkKayit">Yeni hesap aç</button><button class="btn ghost" type="button" id="vkUnut">Şifremi unuttum</button></div></form>
        <p class="ek vk-msg" id="vkMsg" role="status"></p>` : `<div class="notice">Bulut bağlantısı kurulamadı${VELI.bulutHata ? `: ${esc(VELI.bulutHata)}` : ""}. Aşağıdan bu cihazın kaydını açabilirsin.</div>`}
      </section>
      <section class="vk-kart"><h3>Öğrenci cihazı</h3>${cihazKartHTML(b, !!m)}</section>
      <p class="vk-yerel"><button class="btn ghost" id="vkYerel">Bu cihazın kaydını aç (PIN'le, bulutsuz)</button></p></div>`;
    $("#vkYerel").onclick = () => { yerelKaynak(); pinKapi(c, () => veliCiz(c)); };
    cihazKartBagla(c, () => veliKapi(c, m));
    if (!m) return;
    const msg = t => $("#vkMsg").textContent = t, deg = () => [$("#vkE").value.trim(), $("#vkS").value];
    const yap = async f => { msg("Bekle…"); try { await f(); bootVeli(); } catch (e) { msg(hataYaz(e)); } };
    $("#vkF").onsubmit = e => { e.preventDefault(); const [a, p] = deg(); yap(() => m.veliGiris(a, p)); };
    $("#vkKayit").onclick = () => { const [a, p] = deg(); if (!a || p.length < 6) return msg("E-posta yaz ve en az 6 karakterli bir şifre belirle."); yap(() => m.veliKayit(a, p)); };
    $("#vkUnut").onclick = async () => { const [a] = deg(); if (!a) return msg("Önce e-posta adresini yaz."); try { await m.sifreSifirla(a); msg("Şifre yenileme bağlantısı e-postana gönderildi (gereksiz/spam klasörüne de bak)."); } catch (e) { msg(hataYaz(e)); } };
  }

  // Bu cihazın öğrenci bağlantısı (giriş ekranında ve veli hesabının Cihazlar bölümünde)
  function cihazKartHTML(b, bulutVar, formYok) {
    if (b) return `<p>Bu cihaz <b>${esc(b.takmaAd || "öğrenci")}</b> için bağlı. Çalışmalar buluta gönderiliyor.</p>
      <p class="ek">Son eşitleme: <b id="ckSon">${zamanOnce(b.t)}</b>${b.hata ? ` · <span class="rp-k">son deneme başarısız: ${esc(b.hata)}</span>` : ""}</p>
      <div class="row"><button class="btn" id="ckEsitle" ${bulutVar ? "" : "disabled"}>Şimdi eşitle</button><button class="btn ghost" id="ckBirak">Bu cihazın bağlantısını kaldır</button></div><p class="ek" id="ckMsg" role="status"></p>`;
    return `<p class="ek">Bu cihaz bir öğrenciye bağlı değil; çalışmalar yalnızca bu cihazda kalır. Ela'nın cihazıysa veli panelinde üretilen 6 haneli kodu yaz.</p>
      ${bulutVar && !formYok ? `<form id="ckF" class="row"><input id="ckKod" maxlength="7" placeholder="KOD" autocomplete="off" autocapitalize="characters" spellcheck="false" required><button class="btn primary">Bağla</button></form>` : ""}<p class="ek" id="ckMsg" role="status"></p>`;
  }
  function cihazKartBagla(c, yenile) {
    const msg = t => { const x = $("#ckMsg"); if (x) x.textContent = t; };
    if ($("#ckEsitle")) $("#ckEsitle").onclick = async () => { msg("Eşitleniyor…"); try { const r = await BULUT.esitle(); msg(`Tamam: ${r.gonderilen} yeni kayıt ve ${r.ilerlemeGiden} ilerleme bilgisi gönderildi, ${r.cekilen} bilgi alındı.`); $("#ckSon").textContent = "az önce"; } catch (e) { msg("Eşitlenemedi: " + hataYaz(e)); } };
    if ($("#ckBirak")) $("#ckBirak").onclick = () => { if (!confirm("Bu cihazın bağlantısı kaldırılsın mı? Bu cihazdaki kayıtlar silinmez, yalnızca buluta gönderilmez. Yeniden bağlamak için yeni kod gerekir.")) return; BULUT.birak(); yenile(); };
    if ($("#ckF")) $("#ckF").onsubmit = async e => { e.preventDefault(); msg("Bağlanıyor ve eşitleniyor… (eski kayıtlar da gönderildiği için biraz sürebilir)"); try { const r = await BULUT.bagla($("#ckKod").value); msg(`Bağlandı: ${r.takmaAd}.`); setTimeout(yenile, 900); } catch (e) { msg(hataYaz(e)); } };
  }

  // Veli hesabıyla: öğrenci seçimi, buluttaki kayıt
  async function veliBulut(c, m) {
    let liste;
    try { liste = await m.ogrenciler(); } catch (e) { c.innerHTML = `<div class="notice">Öğrenci listesi okunamadı: ${esc(hataYaz(e))}</div><p class="vk-yerel"><button class="btn ghost" id="vbCik">Çıkış yap</button></p>`; $("#vbCik").onclick = async () => { await m.cikis(); bootVeli(); }; return; }
    if (!liste.length) {
      c.innerHTML = `<div class="vk"><section class="vk-kart"><h3>Öğrencini ekle</h3><p class="ek">Gerçek ad yerine bir takma ad yeterli (ör. "Ela" ya da "E."). Panelde ve raporlarda bu ad görünür.</p>
        <form id="vbF" class="row"><input id="vbAd" maxlength="24" placeholder="Takma ad" required><button class="btn primary">Ekle</button></form><p class="ek" id="vbMsg"></p></section>
        <p class="vk-yerel">${esc(m.veli().email)} · <button class="btn ghost" id="vbCik">Çıkış yap</button></p></div>`;
      $("#vbCik").onclick = async () => { await m.cikis(); bootVeli(); };
      $("#vbF").onsubmit = async e => { e.preventDefault(); try { await m.ogrenciEkle($("#vbAd").value.trim()); veliBulut(c, m); } catch (x) { $("#vbMsg").textContent = hataYaz(x); } };
      return;
    }
    let sec; try { sec = sessionStorage.getItem("ela7:veli-ogr"); } catch (e) {}
    const ogr = liste.find(o => o.id === sec) || liste[0], bu = BULUT.bilgi(), buCihaz = bu && bu.ogr === ogr.id;
    c.innerHTML = `<div class="notice">${esc(ogr.takmaAd)} için kayıtlar buluttan alınıyor…</div>`;
    if (buCihaz) { try { await BULUT.esitle(); } catch (e) {} }
    try {
      const [ev, il] = await Promise.all([m.oturumlarOku(ogr.id, simdi() - KAYIT_GUN * 864e5), m.ilerlemeOku(ogr.id, "veli")]);
      const gor = new Set(); VELI.olaylar = ev.filter(o => o && o.k && o.olay !== "rapor-ac" && !gor.has(o.k) && gor.add(o.k)).sort((a, b) => a.ts - b.ts);
      VELI.oku = k => { const x = il[k]; if (!x || x.v == null) return null; try { return JSON.parse(x.v); } catch (e) { return null; } };
    } catch (e) { c.innerHTML = `<div class="notice">Kayıtlar okunamadı: ${esc(hataYaz(e))}</div>`; return; }
    VELI.bulut = { m, ogr, liste, buCihaz };
    VELI.ayar = () => ayarCoz(ogr.ayar, true);
    VELI.ayarYaz = async a => { ogr.ayar = a; if (buCihaz) store.set("ela7:ayar", a); try { await m.ayarYaz(ogr.id, a); } catch (e) { alert("Ayar kaydedilemedi: " + hataYaz(e)); } };
    veliCiz(c);
  }

  async function veliCiz(c) {
    c.innerHTML = `<div class="notice">Kayıtlar yükleniyor…</div>`;
    if (!VELI.bulut) { KAYIT.olay("rapor-ac"); KAYIT.bosalt(); await new Promise(r => setTimeout(r, 250)); VELI.olaylar = (await KDB.hepsi()).filter(o => o.olay !== "rapor-ac"); }
    await Promise.all(DERS_LISTE.map(async ([kod]) => { if (VELI.dersler[kod]) return; try { const r = await fetch(`../${kod}/ders.json`, { cache: "no-cache" }); if (r.ok) VELI.dersler[kod] = await r.json(); } catch (e) {} }));
    const olaylar = VELI.olaylar, vb = VELI.bulut;
    const kodlar = DERS_LISTE.map(x => x[0]).filter(k => VELI.dersler[k]);
    try { VELI.sekme = sessionStorage.getItem("ela7:veli-sekme") || "genel"; } catch (e) {}
    if (VELI.sekme !== "genel" && VELI.sekme !== "ses" && !kodlar.includes(VELI.sekme)) VELI.sekme = "genel";
    const ust = vb ? `${vb.liste.length > 1 ? `<select id="vbOgr" aria-label="Öğrenci">${vb.liste.map(o => `<option value="${esc(o.id)}" ${o.id === vb.ogr.id ? "selected" : ""}>${esc(o.takmaAd)}</option>`).join("")}</select>` : `<span><b>${esc(vb.ogr.takmaAd)}</b></span>`}
        <span>Bulut · ${(vb.ogr.cihazlar || []).length} bağlı cihaz</span><span class="pill">${esc(vb.m.veli().email)}</span><button class="btn ghost vb-cik" id="vbCik">Çıkış</button>`
      : `<span>Bu cihaz</span><span class="pill">Kayıt ${KAYIT_GUN} gün tutulur</span><button class="btn ghost vb-cik" id="vbGiris">Veli girişi</button>`;
    c.innerHTML = `<section class="konu-head"><div class="meta">${ust}</div>
      <div class="tabs" role="tablist"><button class="tab" role="tab" data-vs="genel">Genel</button>${kodlar.map(k => `<button class="tab" role="tab" data-vs="${k}"><i class="rp-nokta" style="background:${dersRenk(k)}"></i>${esc(dersAd(k))}</button>`).join("")}<button class="tab" role="tab" data-vs="ses">🔊 Ses</button></div></section>
      <div class="panel" id="panel"></div>`;
    if (vb) {
      $("#vbCik").onclick = async () => { await vb.m.cikis(); yerelKaynak(); bootVeli(); };
      if ($("#vbOgr")) $("#vbOgr").onchange = e => { try { sessionStorage.setItem("ela7:veli-ogr", e.target.value); } catch (x) {} veliBulut(c, vb.m); };
    } else $("#vbGiris").onclick = () => { try { sessionStorage.removeItem("ela7:pin-ok"); } catch (e) {} bootVeli(); };
    const sec = s => { VELI.sekme = s; try { sessionStorage.setItem("ela7:veli-sekme", s); } catch (e) {} $$("[data-vs]").forEach(b => b.setAttribute("aria-selected", b.dataset.vs === s)); if (s === "ses") veliSes($("#panel"), kodlar); else (s === "genel" ? veliGenel : veliDers)($("#panel"), olaylar, kodlar, s); };
    $$("[data-vs]").forEach(b => b.onclick = () => sec(b.dataset.vs));
    sec(VELI.sekme);
  }

  const kutucuk = (b, t, uyari) => `<div class="rp-kutu${uyari ? " uyari" : ""}"><b>${b}</b><span>${t}</span></div>`;
  function ozetKutular(ev) {
    const z = ozetle(ev), t = f => z.reduce((a, x) => a + x[f], 0);
    const soru = t("soru"), ilkSoru = t("ilkSoru"), ilk1 = t("ilk1"), hizli = t("hizli"), rast = t("rastgele"), gec = t("hizliGecis"), atl = t("atlama");
    const ak = Object.values(aktifDagit(ev)).reduce((a, g) => a + Object.values(g).reduce((x, y) => x + y, 0), 0);
    return `<div class="rp-kutular">${kutucuk(dk(ak) + " dk", "aktif çalışma")}${kutucuk(z.length, "oturum")}${kutucuk(soru, "soru")}${kutucuk(yuzde2(ilk1, ilkSoru), "ilk denemede doğru")}
      ${kutucuk(hizli, "hızlı cevap", hizli)}${kutucuk(rast, "rastgele dokunuş", rast)}${kutucuk(gec, "hızlı kart geçişi", gec)}${kutucuk(atl, "Öğren'i atlama", atl)}</div>`;
  }
  function olaySatir(o, dersGoster) {
    const ne = o.olay === "soru" ? `Soru ${o.sonuc === 1 ? "✓" : o.sonuc === 2 ? "~" : "✗"} ${esc(o.soru || "")} <small>${o.ilkSn ?? ""} sn${o.ipucu ? ` · ipucu ${o.ipucu}` : ""}${(o.bayrak || []).length ? ` · <b class="rp-k">${o.bayrak.join(", ")}</b>` : ""}${o.tekrar ? " · tekrar" : ""}</small>`
      : o.olay === "adim" ? `Öğren adım ${o.adim}/${o.toplam} (${esc(o.adimTur)}${o.kavram ? ": " + esc(o.kavram) : ""}) <small>${o.sureSn} sn${(o.bayrak || []).length ? ` · <b class="rp-k">hızlı geçiş</b>` : ""}</small>`
      : o.olay === "sekme" ? `Sekme: ${esc(o.bolum)}` : o.olay === "konu-ac" ? `<b>Konu açıldı: ${esc(o.konuBaslik)}</b>`
      : o.olay === "robot" ? `🤖 Robot: ${esc(o.metin || o.mesaj)}` : o.olay === "robot-cevap" ? `🤖 Ela'nın seçimi: “${esc(o.secim)}”` : o.olay === "robot-soru" ? `💬 Robota sordu: ${esc(o.metin)}`
      : o.olay === "test-bitti" ? `<b>${o.tur === "tarama" ? "Tarama" : "Test"} bitti: ${o.ilk1}/${o.toplam} ilk denemede, ${o.sureDk} dk</b>` : o.olay === "test-basla" ? `${o.tur === "tarama" ? "Tarama" : "Test"} başladı (${o.toplam} soru)`
      : o.olay === "oyun" ? `Oyun bitti: ${esc(o.oyun)}${o.yanlis !== undefined ? ` · ${o.yanlis} yanlış dokunuş` : ""}${o.sureSn ? ` · ${o.sureSn} sn` : ""}` : o.olay === "oyun-ac" ? `Oyun: ${esc(o.oyun)}`
      : o.olay === "oyun-rastgele" ? `<b class="rp-k">Rastgele dokunuş (${esc(o.oyun)})</b>` : o.olay === "atlama" ? `<b class="rp-k">Öğren bitmeden Test'e geçti</b>`
      : o.olay === "ogren-bitti" ? `<b>Öğren bitti</b>` : o.olay === "hizli-bitti" ? `<b>🎬 Hızlı Tekrar bitti: ${o.ilk}/${o.toplam} bölüm sorusu ilk seferde</b>` : o.olay === "hizli-basla" ? `🎬 Hızlı Tekrar başladı (${o.izBolum}. bölümden)` : o.olay === "atolye-tur" ? `Okuma Atölyesi S${o.seviye}: ${o.dogru}/${o.toplam}` : o.olay === "beceri-tur" ? `🧮 Beceri Atölyesi ${o.seviye}. seviye: ${o.dogru}/${o.toplam} (ilk denemede ${o.ilk})`
      : o.olay === "sinav-basla" ? `Sınav Provası başladı (${o.toplam} soru)` : o.olay === "sinav-bitti" ? `<b>Sınav Provası bitti: ${o.dogru}/${o.toplam} doğru${o.bos ? `, ${o.bos} boş` : ""}, ${o.sureDk} dk</b>`
      : o.olay === "sinav-soru" ? `${o.yeniden ? "Yeniden çözme" : "Sınav"} ${o.sonuc ? "✓" : o.bos ? "–" : "✗"} ${esc(o.soru || "")} <small>${esc((o.tur || "").replace("sinav-", ""))}${o.cevap ? ` · cevabı: ${esc(o.cevap)}` : ""}</small>`
      : o.olay === "hatirla" ? `Hatırla: ${esc(o.kavram)} → ${o.sonuc ? "hatırladım" : `<b class="rp-k">hatırlamadım</b>`}`
      : o.olay === "hata-neden" ? `Neden yanlış: <b>${esc(hataNedenAd(o.neden))}</b> <small>${esc(o.soru || "")} · ${o.sureSn} sn</small>` : o.olay === "hata-acele" ? `<b class="rp-k">Açıklamayı okumadan geçmeye çalıştı</b>`
      : o.olay === "sinav-inceleme" ? `Sınav Provası: ${o.toplam} yanlışını inceledi` : o.olay === "sinav-yeniden" ? `<b>Yanlışlarını yeniden çözdü: ${o.dogru}/${o.toplam}</b>` : esc(o.olay);
    return `<li><time>${saat(o.ts)}</time>${dersGoster ? `<span class="rp-d">${esc(dersAd(o.ders))}</span>` : ""}<span>${ne}</span></li>`;
  }
  function oturumListesi(ev, dersGoster) {
    const otur = ozetle(ev).sort((a, b) => b.bas - a.bas);
    if (!otur.length) return `<div class="notice">Bu dönemde kayıt yok.</div>`;
    return `<div class="rp-otur">${otur.map(z => { const e = ev.filter(o => o.oturum === z.oturum), nas = Object.entries(z.nasil).map(([k, v]) => `${esc(k)}: ${v}`).join(", ");
      return `<details><summary><b>${gunAdi(z.bas)} · ${saat(z.bas)}–${saat(z.bit)}</b> <span>${z.aktifDk} dk aktif${dersGoster ? " · " + Object.keys(z.dersler).map(dersAd).map(esc).join(", ") : ""} · ${z.soru} soru, ${yuzde2(z.ilk1, z.ilkSoru)} ilk denemede${z.hizli ? ` · <b class="rp-k">${z.hizli} hızlı cevap</b>` : ""}${z.rastgele ? ` · <b class="rp-k">${z.rastgele} rastgele</b>` : ""}</span></summary>
        <div class="rp-ic">${Object.entries(z.dersler).map(([d_, ks]) => `<p><b>${esc(dersAd(d_))}:</b> ${Object.keys(ks).map(esc).join(" · ")}</p>`).join("")}
        ${z.testler.length ? `<p><b>Testler:</b> ${z.testler.map(t => `${esc(t.konu)} ${t.ilk1}/${t.toplam}`).join(" · ")}</p>` : ""}
        ${z.sinavlar.length ? `<p><b>Sınav provaları:</b> ${z.sinavlar.map(t => `${esc(t.konu)} ${t.dogru}/${t.toplam}`).join(" · ")}</p>` : ""}
        ${z.hatirla ? `<p><b>Hatırla kartları:</b> ${z.hatirla - (z.hatirlamadi || 0)} / ${z.hatirla} hatırladı</p>` : ""}
        ${nas ? `<p><b>“Nasıl buldun?” cevapları:</b> ${nas}</p>` : ""}${z.robotSoru ? `<p><b>Robota ${z.robotSoru} soru sordu.</b></p>` : ""}
        <ol class="rp-olay${dersGoster ? "" : " tek"}">${e.map(o => olaySatir(o, dersGoster)).join("")}</ol></div></details>`; }).join("")}</div>`;
  }
  const zorSorular = ev => { const z = ev.filter(o => (o.olay === "soru" || o.olay === "sinav-soru") && o.sonuc === 0 && !o.bos).slice(-20).reverse();
    return z.length ? `<ul class="rp-zor">${z.map(o => `<li><span class="rp-d">${esc(dersAd(o.ders))} · ${esc(o.konuBaslik)} · ${gunAdi(o.ts)}${o.olay === "sinav-soru" ? " · Sınav Provası" : ""}</span>${esc(o.soru)}${o.yanlis && o.yanlis.length ? `<small>Seçtiği: ${o.yanlis.map(esc).join(" → ")}</small>` : o.cevap ? `<small>Cevabı: ${esc(o.cevap)}</small>` : ""}</li>`).join("")}</ul>` : `<p class="ek">Bu dönemde yanlış yapılan soru yok.</p>`; };

  // Yanlışların nedeni: Ela'nın "Neden yanlış yaptın?" seçimleri
  const nedenHTML = ev => {
    const n = ev.filter(o => o.olay === "hata-neden"), acele = ev.filter(o => o.olay === "hata-acele").length;
    if (!n.length && !acele) return `<p class="ek">Bu dönemde kayıt yok.</p>`;
    const say = HATA_NEDEN.map(([k, a]) => [a, n.filter(o => o.neden === k).length]), mx = Math.max(1, ...say.map(x => x[1]));
    return `<div class="rp-kart rp-neden">${say.map(([a, v]) => `<div class="rp-nd"><span>${esc(a)}</span><i style="width:${v / mx * 100}%"></i><b>${v}</b></div>`).join("")}
      <p class="ek">${n.length} yanlıştan sonra seçti${acele ? ` · <b class="rp-k">${acele} kez açıklamayı okumadan geçmeye çalıştı</b>` : ""}. “Acele ettim” ve “Soruyu yanlış okudum” çoksa sorun bilgi değil dikkat olabilir.</p></div>`;
  };
  // =================================================================
  // ---------- Gelişim ölçümleri: değişiklik işaretleri, önce/sonra karşılaştırma, seviye önerisi, özet ----------
  // İşaretler veli ayarında tutulur (ayar.isaretler: [{g: "YYYY-MM-DD", ts, not, tur?: "mod"}]); mod değişince işaret kendiliğinden eklenir.
  // Karşılaştırma: işaretten önceki 14 gün ile sonraki 14 gün. Ölçümler olay kaydından hesaplanır (KAYIT_SOZLUK).
  // =================================================================
  const yz = (a, b) => b ? Math.round(a / b * 100) : null;
  const ortY = a => a.length ? Math.round(a.reduce((x, y) => x + y, 0) / a.length * 100) : null;
  function olcum(ev) {
    const so = ev.filter(o => o.olay === "soru"), ilk = so.filter(o => !o.tekrar), bil = ev.filter(o => o.olay === "adim" && o.adimTur === "bilgi");
    const tt = ev.filter(o => o.olay === "test-bitti" && o.tur === "test" && o.toplam), ta = ev.filter(o => o.olay === "test-bitti" && o.tur === "tarama" && o.toplam);
    const sv = ev.filter(o => o.olay === "sinav-bitti" && o.toplam), nd = ev.filter(o => o.olay === "hata-neden");
    const ak = Object.values(aktifDagit(ev)).reduce((a, g) => a + Object.values(g).reduce((x, y) => x + y, 0), 0);
    return { gun: new Set(ev.filter(o => o.ders).map(o => gunKey(o.ts))).size, aktifDk: dk(ak), soru: so.length,
      ilkDogru: yz(ilk.filter(o => o.sonuc === 1).length, ilk.length),
      hizli: yz(so.filter(o => (o.bayrak || []).includes("hizli")).length, so.length),
      kartGecis: yz(bil.filter(o => (o.bayrak || []).includes("hizli-gecis")).length, bil.length),
      test: ortY(tt.map(o => o.ilk1 / o.toplam)), testSay: tt.length, tarama: ortY(ta.map(o => o.ilk1 / o.toplam)),
      sinav: ortY(sv.map(o => o.dogru / o.toplam)), sinavSay: sv.length,
      dikkat: yz(nd.filter(o => o.neden === "acele" || o.neden === "yanlis-okudum").length, nd.length), nedenSay: nd.length,
      rastgele: ev.filter(o => o.olay === "oyun-rastgele").length, atlama: ev.filter(o => o.olay === "atlama").length };
  }
  const OLCUM_TANIM = {
    gun: "Çalışılan gün sayısı", aktifDk: "Aktif çalışma süresi (dk; 3 dk'dan uzun boşluklar sayılmaz)", soru: "Cevaplanan soru (Öğren, Test, Tarama, Isınma)",
    ilkDogru: "İlk denemede doğru oranı (%; tekrar gelen sorular hariç)", hizli: "Hızlı cevap oranı (%; ilk dokunuş soru okuma süresinden — kelime/4,5 sn — önce)",
    kartGecis: "Okunmadan geçilen bilgi kartı oranı (%)", test: "Konu testi ilk deneme ortalaması (%)", testSay: "Biten konu testi", tarama: "Tarama ilk deneme ortalaması (%)",
    sinav: "Sınav Provası doğru ortalaması (%)", sinavSay: "Biten Sınav Provası", dikkat: "Yanlışlarda 'acele ettim' ya da 'yanlış okudum' seçme oranı (%)",
    nedenSay: "'Neden yanlış yaptın?' cevabı", rastgele: "Oyunda rastgele dokunuş", atlama: "Öğren bitmeden Test'e geçme" };
  // [alan, etiket, yön (1: yükselmesi iyi, -1: düşmesi iyi)]
  const OLCUM_SATIR = [["ilkDogru", "İlk denemede doğru", 1], ["test", "Konu testi ortalaması", 1], ["tarama", "Tarama ortalaması", 1], ["sinav", "Sınav Provası ortalaması", 1],
    ["hizli", "Hızlı cevap oranı", -1], ["kartGecis", "Okunmadan geçilen kart", -1], ["dikkat", "Yanlışta “acele / yanlış okudum”", -1]];
  const ADET_SATIR = [["gun", "Çalışılan gün"], ["aktifDk", "Aktif çalışma (dk)"], ["soru", "Cevaplanan soru"], ["testSay", "Biten konu testi"]];
  const gunTs = g => new Date(g + "T00:00:00").getTime();
  const karsilastir = (olaylar, ts, gs = 14) => ({ once: olcum(olaylar.filter(o => o.ts >= ts - gs * 864e5 && o.ts < ts)), sonra: olcum(olaylar.filter(o => o.ts >= ts && o.ts < ts + gs * 864e5)) });
  function haftalik(olaylar, n = 8) {
    const pzt = ts => { const d = new Date(ts); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return d.getTime(); };
    const bu = pzt(simdi()), r = [];
    for (let i = n - 1; i >= 0; i--) { const b = bu - i * 7 * 864e5; r.push({ hafta: gunKey(b), ...olcum(olaylar.filter(o => o.ts >= b && o.ts < b + 7 * 864e5)) }); }
    return r;
  }
  const yuzdeYaz = v => v === null || v === undefined ? "—" : `%${v}`;
  function karsTabloHTML(k) {
    const az = k.once.soru < 20 || k.sonra.soru < 20;
    const fark = (a, b, yon) => { if (a === null || b === null) return `<td>—</td>`; const d = b - a; if (Math.abs(d) < 3) return `<td class="kf-esit">≈</td>`;
      return `<td class="${d * yon > 0 ? "kf-iyi" : "kf-kotu"}">${d > 0 ? "▲" : "▼"} ${Math.abs(d)} puan</td>`; };
    return `<div class="rp-tablo-wrap"><table class="rp-tablo rp-kars"><thead><tr><th>Ölçüm</th><th>Önceki 14 gün</th><th>Sonraki 14 gün</th><th>Değişim</th></tr></thead><tbody>
      ${ADET_SATIR.map(([a, t]) => `<tr><td>${t}</td><td>${k.once[a]}</td><td>${k.sonra[a]}</td><td></td></tr>`).join("")}
      ${OLCUM_SATIR.map(([a, t, yon]) => `<tr><td>${t}</td><td>${yuzdeYaz(k.once[a])}</td><td>${yuzdeYaz(k.sonra[a])}</td>${fark(k.once[a], k.sonra[a], yon)}</tr>`).join("")}</tbody></table></div>
      ${az ? `<p class="ek"><b class="rp-k">Az veri:</b> iki dönemden birinde 20'den az soru var; değişimi birkaç gün daha çalıştıktan sonra yorumla.</p>` : ""}
      <p class="ek">Yeşil ▲/▼ iyiye, kırmızı kötüye gidiş. 3 puandan küçük farklar ≈ gösterilir.</p>`;
  }
  // Seviye önerisi: mod değiştiğinden beri (en çok son 14 gün) ölçümlere bakar. Kendiliğinden değiştirmez; veli uygular.
  function seviyeOneri(olaylar, ay) {
    const m = modBul(ay), modT = (ay.isaretler || []).filter(x => x.tur === "mod").reduce((a, x) => Math.max(a, x.ts || 0), 0);
    const bas = Math.max(modT, simdi() - 14 * 864e5), o = olcum(olaylar.filter(x => x.ts >= bas)), gunMod = modT ? Math.floor((simdi() - modT) / 864e5) : 99;
    const donem = modT && modT > simdi() - 14 * 864e5 ? `${modAdi(m)} moda geçtiğinden beri (${gunMod} gün)` : "son 14 günde";
    if (o.soru < 30) return { tur: "bekle", metin: `Öneri için biraz daha veri gerekiyor: ${donem} ${o.soru} soru cevaplandı (en az 30).`, o };
    const i = MOD_SIRA.indexOf(m), neden = [];
    if ((o.hizli ?? 0) > 25) neden.push(`hızlı cevap oranı yüksek (${yuzdeYaz(o.hizli)})`);
    if (o.test !== null && o.test < 70) neden.push(`konu testi ortalaması düşük (${yuzdeYaz(o.test)})`);
    if ((o.kartGecis ?? 0) > 30) neden.push(`bilgi kartlarının çoğu okunmadan geçiliyor (${yuzdeYaz(o.kartGecis)})`);
    const iyi = (o.hizli ?? 100) < 10 && (o.test ?? 0) >= 85 && (o.kartGecis ?? 100) < 15;
    if (neden.length && i >= 0 && i < MOD_SIRA.length - 1) return { tur: "yukari", hedef: MOD_SIRA[i + 1], metin: `${donem}: ${neden.join(", ")}. <b>${modAdi(MOD_SIRA[i + 1])}</b> moda geçmeyi düşünebilirsin.`, o };
    if (neden.length && i === MOD_SIRA.length - 1) return { tur: "devam", metin: `${donem}: ${neden.join(", ")}. En kapsamlı moddasın; analiz paketini Claude'a vererek birlikte değerlendirebilirsiniz.`, o };
    if (iyi && i > 0 && gunMod >= 14) return { tur: "asagi", hedef: MOD_SIRA[i - 1], metin: `${donem}: hızlı cevap az (${yuzdeYaz(o.hizli)}), test ortalaması yüksek (${yuzdeYaz(o.test)}). <b>${modAdi(MOD_SIRA[i - 1])}</b> moda inmeyi deneyebilirsin; geri dönmek tek dokunuş.`, o };
    if (iyi && i > 0) return { tur: "devam", metin: `${donem}: sonuçlar iyi. Kalıcı olduğundan emin olmak için bu modda en az 14 gün kalmak iyi olur (şu an ${gunMod} gün).`, o };
    return { tur: "devam", metin: `${donem}: belirgin bir sorun görünmüyor; ${m === "ozel" ? "özel ayarlarla" : modAdi(m) + " modda"} devam.`, o };
  }
  // Mod değiştir: kilit ayarlarını uygula, mod değiştiyse tarihli işaret ekle
  const modAyar = (a, m) => { const once = modBul(a), y = { ...a, ...MODLAR[m].ayar, mod: m, tamamEsik: Math.round(esikOf(a) * 100) };
    if (once !== m) y.isaretler = [...(a.isaretler || []), { g: gun(), ts: simdi(), not: `Mod: ${modAdi(once)} → ${modAdi(m)}`, tur: "mod" }];
    return y; };
  const ayarDegis = (a, k, v) => { const once = modBul(a), y = { ...a, [k]: v }, son = modBul(y); y.mod = son;
    if (once !== son) y.isaretler = [...(a.isaretler || []), { g: gun(), ts: simdi(), not: `Mod: ${modAdi(once)} → ${modAdi(son)}`, tur: "mod" }];
    return y; };
  // Konu tamamlanma sayıları (ders başına)
  const tamamlanma = (kodlar, olaylar) => Object.fromEntries(kodlar.filter(k => VELI.dersler[k]).map(kod => {
    const ks = konuDurumu(kod, VELI.dersler[kod], olaylar), konu = ks.filter(x => x.tur === "konu"), say = d_ => konu.filter(x => x.durum === d_).length;
    return [kod, { ders: dersAd(kod), toplam: konu.length, tamam: say("tamam"), ogrendi: say("ogrendi"), yarim: say("yarim"), baslanmadi: say("baslanmadi"),
      konular: ks.map(x => ({ id: x.id, baslik: x.baslik, tur: x.tur, durum: x.durum })) }];
  }));
  // Yazdırılabilir özet (doktor, öğretmen ya da kendi takibin için tek sayfa)
  function ozetYazdir(olaylar, kodlar) {
    const ay = VELI.ayar(), m = modBul(ay), is = [...(ay.isaretler || [])].sort((a, b) => a.ts - b.ts), son14 = olcum(olaylar.filter(o => o.ts >= simdi() - 14 * 864e5));
    const hf = haftalik(olaylar, 8), tm = tamamlanma(kodlar, olaylar), nd = olaylar.filter(o => o.olay === "hata-neden" && o.ts >= simdi() - 30 * 864e5);
    const ad = VELI.bulut ? VELI.bulut.ogr.takmaAd : "Bu cihaz";
    const tab = (bas, satirlar) => `<table><thead><tr>${bas.map(h => `<th>${h}</th>`).join("")}</tr></thead><tbody>${satirlar.map(r => `<tr>${r.map(x => `<td>${x}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    const kars = i => { const k = karsilastir(olaylar, i.ts); return tab(["Ölçüm", "Önceki 14 gün", "Sonraki 14 gün"],
      [...ADET_SATIR.map(([a, t]) => [t, k.once[a], k.sonra[a]]), ...OLCUM_SATIR.map(([a, t]) => [t, yuzdeYaz(k.once[a]), yuzdeYaz(k.sonra[a])])]); };
    const html = `<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Çalışma özeti · ${esc(ad)} · ${gun()}</title>
      <style>body{font:13px/1.45 system-ui,sans-serif;color:#1b2340;margin:24px;max-width:820px}h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;margin:22px 0 6px;border-bottom:2px solid #1b2340;padding-bottom:3px}
      table{border-collapse:collapse;width:100%;margin:4px 0}th,td{border:1px solid #c9cfdc;padding:4px 7px;text-align:left}th{background:#eef1f7}.k{color:#5c677d;font-size:11.5px}
      button{font:inherit;padding:6px 14px;margin:8px 0}@media print{button{display:none}body{margin:0}}</style></head><body>
      <button onclick="print()">Yazdır / PDF olarak kaydet</button>
      <h1>Ela'nın Ders Defteri — çalışma özeti</h1><p class="k">${esc(ad)} · ${tarihYaz(gun())} ${new Date().getFullYear()} · Kullanım modu: <b>${esc(modAdi(m))}</b> · Kaynak: ${VELI.bulut ? "bulut (bütün bağlı cihazlar)" : "bu cihaz"}</p>
      <h2>Son 14 gün</h2>${tab(["Ölçüm", "Değer"], [...ADET_SATIR.map(([a, t]) => [t, son14[a]]), ...OLCUM_SATIR.map(([a, t]) => [t, yuzdeYaz(son14[a])])])}
      <h2>Haftalık gidiş (son 8 hafta)</h2>${tab(["Hafta (Pzt)", "Gün", "Aktif dk", "Soru", "İlk denemede doğru", "Hızlı cevap", "Okunmadan geçilen kart", "Test ort."],
        hf.map(h => [tarihYaz(h.hafta), h.gun, h.aktifDk, h.soru, yuzdeYaz(h.ilkDogru), yuzdeYaz(h.hizli), yuzdeYaz(h.kartGecis), yuzdeYaz(h.test)]))}
      ${is.length ? `<h2>Değişiklik işaretleri</h2>${is.map(i => `<p><b>${tarihYaz(i.g)} ${String(i.g).slice(0, 4)}</b> — ${esc(i.not)}</p>${kars(i)}`).join("")}` : ""}
      <h2>Yanlışların nedeni (son 30 gün, Ela'nın kendi seçimi)</h2>${nd.length ? tab(["Neden", "Sayı"], HATA_NEDEN.map(([k, a]) => [a, nd.filter(o => o.neden === k).length])) : "<p>Kayıt yok.</p>"}
      <h2>Konu durumu</h2>${tab(["Ders", `Tamamlandı (test ≥ ${yuzdeEsik(esikOf(ay))})`, "Öğren bitti", "Yarım", "Başlanmadı", "Hazır konu"], Object.values(tm).filter(x => x.toplam).map(x => [esc(x.ders), x.tamam, x.ogrendi, x.yarim, x.baslanmadi, x.toplam]))}
      <p class="k">Ölçümler uygulamanın kendi kayıtlarından hesaplanır. Hızlı cevap: ilk dokunuşun soruyu okuma süresinden (kelime sayısı / 4,5 sn) önce olması. Okunmadan geçilen kart: Öğren'deki bilgi kartından okuma süresi dolmadan çıkılması. Bunlar dikkat davranışının göstergesidir, tanı aracı değildir.</p>
      </body></html>`;
    const w = window.open("", "_blank");
    if (!w) return alert("Yeni pencere açılamadı. Tarayıcının açılır pencere engelini bu site için kaldırıp yeniden dene.");
    w.document.open(); w.document.write(html); w.document.close();
  }
  // Veli Paneli bölümü: kullanım modu, seviye önerisi, değişiklik işaretleri ve önce/sonra karşılaştırması
  function gelisimHTML(olaylar, ay, kilit) {
    // Kademeli soru öncesi adımın kendiliğinden değiştiği anlar da işaret olarak görünür (silinemez; olay "onadim")
    const otoIs = olaylar.filter(o => o.olay === "onadim").map(o => ({ g: String(o.t || "").slice(0, 10) || gunKey(o.ts), ts: o.ts, oto: true,
      not: `Soru öncesi adım ${o.durum === "kapali" ? "kendiliğinden kapandı" : "yeniden açıldı"} (${dersAd(o.ders)}, kademeli)` }));
    const m = modBul(ay), on = seviyeOneri(olaylar, ay), is = [...(ay.isaretler || []), ...otoIs].sort((a, b) => b.ts - a.ts);
    const secK = is.length ? (VELI.karsSec && is.find(x => String(x.ts) === VELI.karsSec)) || is[0] : null;
    return `<section><div class="sec-title"><h3>Kullanım modu</h3><span>${VELI.bulut ? `${esc(VELI.bulut.ogr.takmaAd)} · bağlı bütün cihazlar` : "Bu cihaz"} · bağlı olmayan cihazlar (öğretmen, arkadaş) hep Normal</span></div>
      ${kilit ? `<p class="ek">Bu cihaz bağlı: mod veli hesabından gelir. Değiştirmek için veli girişi yap.</p>` : ""}
      <div class="mod-kartlar">${MOD_SIRA.map(k => `<button class="mod-kart" data-mod="${k}" aria-pressed="${m === k}" ${kilit ? "disabled" : ""}><b>${MODLAR[k].ad}${m === k ? " ✓" : ""}</b><span>${MODLAR[k].kisa}</span></button>`).join("")}</div>
      <div class="esik-sec"><label for="esikSec"><b>Tamamlanma eşiği</b> <small>Yeşil tik ve Odaklı moddaki kısa tekrar bu eşiğe göre: son testte ilk denemede en az</small></label>
        <select id="esikSec" ${kilit ? "disabled" : ""}>${ESIKLER.map(e => `<option value="${e}" ${Math.round(esikOf(ay) * 100) === e ? "selected" : ""}>%${e}</option>`).join("")}</select></div>
      <div class="esik-sec"><label for="menuSec"><b>Konu menüsü</b> <small>${esc((MENU_SECENEK.find(x => x[0] === (ay.menu || "acik")) || MENU_SECENEK[0])[2])} Ela menüdeki “« Daralt” düğmesiyle kendi cihazında değiştirebilir; bu ayar değişince onun seçimi sıfırlanır.</small></label>
        <select id="menuSec" ${kilit ? "disabled" : ""}>${MENU_SECENEK.map(([v, a]) => `<option value="${v}" ${(ay.menu || "acik") === v ? "selected" : ""}>${a}</option>`).join("")}</select></div>
      ${onAdimHTML(ay, kilit)}
      ${VELI.bulut && !(VELI.bulut.ogr.ayar || {}).mod ? `<p class="ek">Henüz mod seçilmediği için Ela'nın bağlı cihazlarında <b>Destekli</b> mod varsayılan olarak açık.</p>` : ""}
      ${m === "ozel" ? `<p class="ek">Şu an <b>Özel</b> ayarlar kullanılıyor (aşağıdaki Ayarlar bölümünde tek tek değiştirildi). Bir moda dokununca o modun ayarları uygulanır.</p>` : ""}
      <div class="oneri oneri-${on.tur}"><b>Seviye önerisi:</b> ${on.metin}${on.hedef && !kilit ? ` <button class="btn" data-mod="${on.hedef}">${modAdi(on.hedef)} moda geç</button>` : ""}</div></section>
      <section><div class="sec-title"><h3>Değişiklik işaretleri</h3><span>Önce/sonra karşılaştırması için tarih işaretle</span></div>
      <div class="rp-kart">${is.length ? `<ul class="isaret-liste">${is.map(i => `<li><b>${tarihYaz(i.g)}</b> <span>${esc(i.not)}</span>${kilit || i.oto ? "" : `<button class="btn ghost" data-is-sil="${i.ts}" aria-label="İşareti sil">×</button>`}</li>`).join("")}</ul>` : `<p class="ek">Henüz işaret yok. Mod değişince işaret kendiliğinden eklenir. Okulda, evde ya da tedavide bir değişiklik olduğunda da buraya tarih koyabilirsin.</p>`}
        ${kilit ? "" : `<div class="row isaret-ekle"><input type="date" id="isG" value="${gun()}" max="${gun()}" aria-label="Tarih"><input type="text" id="isNot" maxlength="80" placeholder="Ne değişti? (kısa not)" aria-label="Not"><button class="btn" id="isEkle">İşaret ekle</button></div>`}
        ${secK ? `<h4 class="rp-unite">Karşılaştırma ${is.length > 1 ? `<select id="karsSec" aria-label="İşaret seç">${is.map(i => `<option value="${i.ts}" ${i === secK ? "selected" : ""}>${tarihYaz(i.g)} · ${esc(kisa(i.not, 40))}</option>`).join("")}</select>` : `· ${tarihYaz(secK.g)} · ${esc(secK.not)}`}</h4>${karsTabloHTML(karsilastir(olaylar, secK.ts))}` : ""}
        <div class="row"><button class="btn" id="ozetYaz">Yazdırılabilir özet</button></div></div></section>`;
  }
  // Veli Paneli: soru öncesi adım, ders ders (17 Kasım 2026). Yalnız dikkat paketli konuların Test'inde çalışır.
  function onAdimHTML(ay, kilit) {
    const kodlar = DERS_LISTE.map(x => x[0]).filter(k => VELI.dersler[k] && VELI.dersler[k].okuPilot !== false);
    if (!kodlar.length) return "";
    const durum = kod => {
      const sec = onAdimSecim(kod, ay);
      if (sec !== "kademeli") return sec === "acik" ? "Her soruda var." : "Yok; soru kelimesi sarı.";
      const d = VELI.oku(`ela7:${kod}:onadim`), son = (d && d.son) || [], x = son.filter(Boolean).length, n = ON_ADIM.pencere;
      if (d && d.durum === "kapali") return `<b>Şu an kapalı</b>${d.ts ? ` (${tarihYaz(gunKey(d.ts))} itibarıyla)` : ""}. Kapalıyken ilk denemede doğru: ${x}/${son.length} soru (son ${n} soruda %${Math.round(ON_ADIM.acil * 100)}'ın altına düşerse geri açılır).`;
      return `<b>Şu an açık.</b> ${son.length ? `Son ${son.length} adımda ilk seferde: ${x}/${son.length}` : "Henüz ölçüm yok"} (son ${n} adımda en az %${Math.round(ON_ADIM.kapan * 100)} olunca kapanır).`;
    };
    return `<div class="esik-sec on-adim-sec"><label><b>Soru öncesi adım (Test)</b> <small>Şıklardan önce “Bu soru senden ne istiyor?” (verisi olmayan soruda sorunun kalbine dokunma). Ders ders seçilir; yalnız dikkat paketli konuların testinde çalışır. İkiz sorular her durumda kalır. ${esc(ON_ADIM_SECENEK[0][2])}</small></label>
      <table class="on-adim-tablo"><tbody>${kodlar.map(k => `<tr><th scope="row">${esc(dersAd(k))}</th><td><select data-onadim="${k}" aria-label="${esc(dersAd(k))}: soru öncesi adım" ${kilit ? "disabled" : ""}>${ON_ADIM_SECENEK.map(([v, a]) => `<option value="${v}" ${onAdimSecim(k, ay) === v ? "selected" : ""}>${a}</option>`).join("")}</select></td><td class="ek">${durum(k)}</td></tr>`).join("")}</tbody></table></div>`;
  }
  function gelisimBagla(p, olaylar, kodlar, yenile) {
    const yaz = async a => { await VELI.ayarYaz(a); yenile(); };
    $$("[data-mod]", p).forEach(b => b.onclick = () => { if (b.disabled) return; const m = b.dataset.mod; if (modBul(VELI.ayar()) === m) return; yaz(modAyar(VELI.ayar(), m)); });
    $$("[data-is-sil]", p).forEach(b => b.onclick = () => { if (!confirm("Bu işaret silinsin mi?")) return; const a = { ...VELI.ayar() }; a.isaretler = (a.isaretler || []).filter(x => String(x.ts) !== b.dataset.isSil); yaz(a); });
    const ek = $("#isEkle", p); if (ek) ek.onclick = () => { const g = $("#isG", p).value || gun(), not = $("#isNot", p).value.trim(); if (!not) { $("#isNot", p).focus(); return; }
      const a = { ...VELI.ayar() }, ts = g === gun() ? simdi() : gunTs(g); a.isaretler = [...(a.isaretler || []), { g, ts, not }]; VELI.karsSec = String(ts); yaz(a); };
    const ks = $("#karsSec", p); if (ks) ks.onchange = () => { VELI.karsSec = ks.value; yenile(); };
    const es = $("#esikSec", p); if (es) es.onchange = () => { const a = { ...VELI.ayar() }, once = Math.round(esikOf(a) * 100), yeni = +es.value; if (once === yeni) return;
      a.tamamEsik = yeni; a.mod = modBul(a); a.isaretler = [...(a.isaretler || []), { g: gun(), ts: simdi(), not: `Tamamlanma eşiği: %${once} → %${yeni}`, tur: "esik" }]; yaz(a); };
    const ms = $("#menuSec", p); if (ms) ms.onchange = () => { const a = { ...VELI.ayar() }, once = a.menu || "acik", yeni = ms.value; if (once === yeni) return;
      const ad = v => (MENU_SECENEK.find(x => x[0] === v) || [, v])[1];
      a.menu = yeni; a.mod = modBul(a); a.isaretler = [...(a.isaretler || []), { g: gun(), ts: simdi(), not: `Konu menüsü: ${ad(once)} → ${ad(yeni)}`, tur: "menu" }]; yaz(a); };
    $$("[data-onadim]", p).forEach(sel => sel.onchange = () => { const kod = sel.dataset.onadim, a = { ...VELI.ayar() }, once = onAdimSecim(kod, a), yeni = sel.value; if (once === yeni) return;
      const ad = v => (ON_ADIM_SECENEK.find(x => x[0] === v) || [, v])[1].replace(" (varsayılan)", "");
      a.onAdim = { ...(a.onAdim || {}), [kod]: yeni }; a.mod = modBul(a);
      a.isaretler = [...(a.isaretler || []), { g: gun(), ts: simdi(), not: `Soru öncesi adım (${dersAd(kod)}): ${ad(once)} → ${ad(yeni)}`, tur: "onadim" }]; yaz(a); });
    $("#ozetYaz", p).onclick = () => ozetYazdir(olaylar, kodlar);
  }

  // ---------- Veli Paneli → Ses: robot seslerini dene (OpenRouter; İzle 2. tur, 3 Aralık 2026) ----------
  // Anahtar yalnız bu cihazda (localStorage "or-anahtar:ela7"; "ela7:" ile başlamadığı için buluta eşitlenmez, yedeğe ve analiz paketine girmez).
  // Asıl üretim GitHub Action'da (araclar/ses/uret.py); seçim ders.json → bot.ses'e Claude tarafından işlenir ("Seçimi kopyala").
  const OR_API = "https://openrouter.ai/api/v1", OR_KEY = "or-anahtar:ela7", SES_SECIM = "ela7:ses-secim";
  const SES_MODELLER = ["google/gemini-3.8-flash-tts", "google/gemini-3.8-flash-lite-tts", "elevenlabs/eleven-v4", "elevenlabs/eleven-v4-turbo",
    "elevenlabs/eleven-multilingual-v2", "microsoft/mai-voice-2.1-flash", "mistralai/voxtral-mini-tts-2603", "x-ai/grok-voice-tts-1.0"];
  // Gemini TTS'in 30 hazır sesi (OpenRouter /models → supported_voices gelmezse yedek). Tanımlar Google'ın kendi etiketleri, Türkçeye çevrildi.
  const GEMINI_SESLER = { Zephyr: "parlak", Puck: "neşeli", Charon: "bilgilendirici", Kore: "kararlı", Fenrir: "heyecanlı", Leda: "genç", Orus: "kararlı", Aoede: "ferah",
    Callirrhoe: "rahat", Autonoe: "parlak", Enceladus: "nefesli", Iapetus: "net", Umbriel: "rahat", Algieba: "yumuşak", Despina: "yumuşak", Erinome: "net", Algenib: "kalın",
    Rasalgethi: "bilgilendirici", Laomedeia: "neşeli", Achernar: "yumuşak", Alnilam: "kararlı", Schedar: "dengeli", Gacrux: "olgun", Pulcherrima: "atılgan", Achird: "samimi",
    Zubenelgenubi: "gündelik", Vindemiatrix: "nazik", Sadachbia: "canlı", Sadaltager: "bilgili", Sulafat: "sıcak" };
  const sesBul = (o, ad) => {   // keşif yanıtında {voice: {enum: [...]}} benzeri alanı bulur (yapı sağlayıcıya göre değişebilir)
    if (!o || typeof o !== "object") return null;
    for (const [k, v] of Object.entries(o)) {
      if (k === ad && v) { if (Array.isArray(v) && v.every(x => typeof x === "string")) return v; if (Array.isArray(v.enum)) return v.enum; if (Array.isArray(v.values)) return v.values; }
      const r = sesBul(v, ad); if (r) return r;
    }
    return null;
  };
  const pcmWav = (buf, hz = 24000) => { const n = buf.byteLength, h = new DataView(new ArrayBuffer(44)), w = (i, s) => [...s].forEach((c, j) => h.setUint8(i + j, c.charCodeAt(0)));
    w(0, "RIFF"); h.setUint32(4, 36 + n, true); w(8, "WAVEfmt "); h.setUint32(16, 16, true); h.setUint16(20, 1, true); h.setUint16(22, 1, true);
    h.setUint32(24, hz, true); h.setUint32(28, hz * 2, true); h.setUint16(32, 2, true); h.setUint16(34, 16, true); w(36, "data"); h.setUint32(40, n, true);
    return new Blob([h.buffer, buf], { type: "audio/wav" }); };
  function veliSes(p, kodlar) {
    const robotlar = kodlar.map(k => ({ kod: k, d: VELI.dersler[k] })).filter(x => x.d && x.d.bot && x.d.bot.ad);
    const secim = store.get(SES_SECIM, {}), anah = () => { try { return localStorage.getItem(OR_KEY) || ""; } catch (e) { return ""; } };
    const varsay = r => ({ model: "google/gemini-3.8-flash-tts", ses: "Puck", talimat: "Sıcak, neşeli ve sabırlı bir robot öğretmen gibi konuş. 12 yaşında bir çocuğa anlatıyorsun: Türkçe, net ve biraz yavaş oku.", ...(r.d.bot.ses || {}), ...(secim[r.kod] || {}) });
    const ilkR = robotlar.find(r => r.kod === "fen1") || robotlar[0];
    p.innerHTML = `<section><div class="sec-title"><h3>Robot sesleri</h3><span>Animasyon ve kart anlatımları</span></div>
        <p class="ek">Robotlar animasyonlarda ve kartlarda önceden üretilmiş bir sesle konuşur; böylece her tarayıcıda aynı ses duyulur. Sesler GitHub otomasyonuyla bir kez üretilip siteye eklenir. Ses dosyası olmayan cümlede tarayıcının sesi kullanılır. Bu sayfada yalnız deneme yaparsın.</p>
        <table class="rp-tablo ses-tablo"><thead><tr><th>Robot</th><th>Ders</th><th>Şu anki ses</th></tr></thead><tbody>
        ${robotlar.map(r => `<tr><td>${esc(r.d.bot.ad)}</td><td>${esc(dersAd(r.kod))}</td><td>${r.d.bot.ses ? `${esc(r.d.bot.ses.model)} · <b>${esc(r.d.bot.ses.ses)}</b>` : "Tarayıcı sesi"}</td></tr>`).join("")}</tbody></table></section>
      <section><div class="sec-title"><h3>OpenRouter anahtarı</h3><span>Yalnız bu cihazda saklanır</span></div>
        <p class="ek">Anahtar yalnız bu tarayıcıda durur; siteye, buluta ya da GitHub'a gönderilmez. Bu iş için ayrı ve harcama sınırı konmuş bir anahtar kullan. Sesleri asıl üreten otomasyonun anahtarı GitHub'da ayrıca durur.</p>
        <div class="row"><input type="password" id="orKey" class="ses-input" placeholder="${anah() ? "Kayıtlı (değiştirmek için yeni anahtarı yapıştır)" : "sk-or-…"}" autocomplete="off">
        <button class="btn" id="orKaydet">Kaydet</button>${anah() ? `<button class="btn ghost" id="orSil">Anahtarı sil</button>` : ""}</div><p class="ek" id="orMsg" role="status"></p></section>
      <section><div class="sec-title"><h3>Ses dene</h3><span>Her yeni deneme bakiyeden çok az harcar; aynı seçimi yeniden dinlemek harcamaz</span></div>
        <div class="ses-form">
          <label><span>Robot</span><select id="sRobot">${robotlar.map(r => `<option value="${r.kod}" ${r === ilkR ? "selected" : ""}>${esc(r.d.bot.ad)} · ${esc(dersAd(r.kod))}</option>`).join("")}</select></label>
          <label><span>Model</span><select id="sModel"></select></label>
          <div class="row"><button class="btn ghost" id="sListe">Bütün ses modellerini listele</button></div>
          <label><span>Ses</span><select id="sSes"></select></label>
          <label id="sSesElK" hidden><span>Ses adı ya da kimliği (bu model için liste gelmedi)</span><input id="sSesEl" class="ses-input" autocomplete="off"></label>
          <p class="ek" id="sFiyat"></p>
          <label><span>Konuşma tarzı (talimat; her model dikkate almayabilir)</span><textarea id="sTalimat" rows="2"></textarea></label>
          <label><span>Örnek cümle</span><textarea id="sMetin" rows="2">Midedeki kaslar kasılıp gevşer. Besinler ezilir ve karışır. Bu, fiziksel sindirimdir.</textarea></label>
          <div class="row"><button class="btn primary" id="sDinle">▶ Dinle</button><button class="btn" id="sKopya">Seçimi kopyala</button></div>
          <p class="ek" id="sMsg" role="status"></p><audio id="sAudio" controls hidden></audio>
          <p class="ek">Beğendiğin sesi <b>Seçimi kopyala</b> ile kopyala ve Claude'a yapıştır. Ders dosyasına işlenir; otomasyon o robotun bütün cümlelerini yeni sesle üretir.</p>
        </div></section>`;
    const $p = s => $(s, p), msg = t => $p("#sMsg").textContent = t;
    let modeller = SES_MODELLER.slice();
    const modelCiz = sec_ => { if (sec_ && !modeller.includes(sec_)) modeller.unshift(sec_); $p("#sModel").innerHTML = modeller.map(m => `<option ${m === sec_ ? "selected" : ""}>${esc(m)}</option>`).join(""); };
    const dinlenen = {};   // model|ses|talimat|cümle → çalınmış ses (sayfa açıkken aynı seçimi yeniden dinlemek harcamaz)
    const kesif = {};   // model kimliği → OpenRouter /models kaydı (supported_voices, pricing); anahtar gerekmez
    let kesifSoz = null;
    const kesifYukle = () => kesifSoz || (kesifSoz = fetch(`${OR_API}/models?output_modalities=speech`).then(r => r.ok ? r.json() : {}).then(j => { (j.data || []).forEach(m => kesif[m.id] = m); return j.data || []; }).catch(() => []));
    const sesAd = () => $p("#sSesElK").hidden ? $p("#sSes").value : $p("#sSesEl").value.trim();
    async function sesler(model, istenen) {
      await kesifYukle();
      const m = kesif[model] || {}, ham = m.supported_voices || sesBul(m, "voice") || (/^google\/gemini/.test(model) ? Object.keys(GEMINI_SESLER) : []);
      const v = ham.map(x => typeof x === "string" ? { id: x, ad: x } : { id: x.id || x.voice_id || x.name, ad: x.name || x.id || x.voice_id }).filter(x => x.id);
      const sec_ = v.some(x => x.id === istenen) ? istenen : (v[0] || {}).id;
      $p("#sSes").innerHTML = v.map(x => `<option value="${esc(x.id)}" ${x.id === sec_ ? "selected" : ""}>${esc(x.ad)}${GEMINI_SESLER[x.id] && /^google\//.test(model) ? ` · ${GEMINI_SESLER[x.id]}` : ""}</option>`).join("");
      $p("#sSes").closest("label").hidden = !v.length; $p("#sSesElK").hidden = !!v.length;
      if (!v.length) $p("#sSesEl").value = istenen || "";
      const f = m.pricing || {}, gir = +f.prompt, cik = +f.completion;
      $p("#sFiyat").textContent = cik ? (/gemini/.test(model) ? `Fiyat: dakikası yaklaşık $${(cik * 1500).toFixed(4)} (ses saniyede 25 jeton; yavaş okuma süreyi ve fiyatı artırır).` : `Fiyat: giriş ${(gir * 1e6).toFixed(2)} $/M, çıkış ${(cik * 1e6).toFixed(2)} $/M.`)
        : gir ? `Fiyat: ${(gir * 1e6).toFixed(0)} $ / milyon karakter (okuma hızı fiyatı değiştirmez).` : "";
      return v.map(x => x.id);
    }
    const robot = () => robotlar.find(r => r.kod === $p("#sRobot").value);
    const yukle = () => { const v = varsay(robot()); modelCiz(v.model); $p("#sTalimat").value = v.talimat || ""; sesler(v.model, v.ses); };
    const sakla = () => { const s = store.get(SES_SECIM, {}); s[robot().kod] = { model: $p("#sModel").value, ses: sesAd(), talimat: $p("#sTalimat").value.trim() }; store.set(SES_SECIM, s); };
    yukle();
    $p("#sRobot").onchange = yukle;
    $p("#sModel").onchange = async () => { await sesler($p("#sModel").value, sesAd()); sakla(); };
    $p("#sSes").onchange = sakla; $p("#sSesEl").onchange = sakla; $p("#sTalimat").onchange = sakla;
    $p("#sListe").onclick = async () => {
      msg("Modeller getiriliyor…");
      const d = await kesifYukle();
      if (!d.length) { kesifSoz = null; msg("Modeller getirilemedi (internet bağlantısını kontrol et)."); return; }
      modeller = [...new Set([...SES_MODELLER, ...d.map(x => x.id)])]; modelCiz($p("#sModel").value); msg(`${modeller.length} ses modeli listelendi.`);
    };
    $p("#orKaydet").onclick = () => { const v = $p("#orKey").value.trim(); if (!/^sk-or-/.test(v)) { $p("#orMsg").textContent = "Anahtar “sk-or-” ile başlamalı."; return; }
      try { localStorage.setItem(OR_KEY, v); } catch (e) {} veliSes(p, kodlar); $("#orMsg", p).textContent = "Kaydedildi (yalnız bu cihazda)."; };
    if ($p("#orSil")) $p("#orSil").onclick = () => { try { localStorage.removeItem(OR_KEY); } catch (e) {} veliSes(p, kodlar); };
    $p("#sDinle").onclick = async () => {
      const k = anah(); if (!k) { msg("Önce OpenRouter anahtarını kaydet."); return; }
      const model = $p("#sModel").value, voice = sesAd(), metin = $p("#sMetin").value.trim(), tal = $p("#sTalimat").value.trim();
      if (!voice || !metin) { msg("Ses ve örnek cümle gerekli."); return; }
      sakla();
      const ok = [model, voice, tal, metin].join("\n"), au0 = $p("#sAudio");
      if (dinlenen[ok]) { au0.hidden = false; au0.src = dinlenen[ok]; au0.currentTime = 0; au0.play().catch(() => {}); msg(`Çalıyor (kayıttan, ücretsiz): ${model} · ${voice}.`); return; }
      msg("Ses üretiliyor…"); $p("#sDinle").disabled = true;
      const bicimler = (sesBul(kesif[model], "response_format") || ["mp3", "wav", "pcm"]).filter(x => ["mp3", "wav", "pcm"].includes(x)).sort((a, b) => ["mp3", "wav", "pcm"].indexOf(a) - ["mp3", "wav", "pcm"].indexOf(b));
      let son = "";
      try {
        for (const bicim of bicimler.length ? bicimler : ["mp3", "wav", "pcm"]) {
          for (const talimatli of tal ? [true, false] : [false]) {
            const r = await fetch(`${OR_API}/audio/speech`, { method: "POST", headers: { Authorization: "Bearer " + k, "Content-Type": "application/json", "X-Title": "Ela7 ses denemesi" },
              body: JSON.stringify({ model, input: metin, voice, response_format: bicim, ...(talimatli ? { instructions: tal } : {}) }) });
            if (r.ok) {
              const buf = await r.arrayBuffer(), blob = bicim === "pcm" ? pcmWav(buf) : new Blob([buf], { type: bicim === "mp3" ? "audio/mpeg" : "audio/wav" });
              const au = $p("#sAudio"); au.hidden = false; au.src = dinlenen[ok] = URL.createObjectURL(blob); au.play().catch(() => {});
              msg(`Çalıyor: ${model} · ${voice}${talimatli ? "" : tal ? " (talimatsız; model talimatı kabul etmedi)" : ""}.`); return;
            }
            son = `${r.status} ${(await r.text()).slice(0, 160)}`;
            if (r.status === 401 || r.status === 402 || r.status === 403) { msg(`OpenRouter reddetti (${r.status}): anahtarı ya da bakiyeyi kontrol et.`); return; }
          }
        }
        msg(`Ses üretilemedi: ${son}`);
      } catch (e) { msg("Bağlantı hatası: " + e.message); }
      finally { $p("#sDinle").disabled = false; }
    };
    $p("#sKopya").onclick = async () => {
      const r = robot(), t = `Ses seçimi — ${r.d.bot.ad} (${r.kod}): model ${$p("#sModel").value}, ses ${sesAd()}, talimat: ${$p("#sTalimat").value.trim() || "yok"}`;
      try { await navigator.clipboard.writeText(t); msg("Kopyalandı. Claude'a yapıştır: " + t); } catch (e) { msg("Kopyalanamadı; şu satırı elle kopyala: " + t); }
    };
  }

  function veliGenel(p, olaylar, kodlar) {
    const s7 = olaylar.filter(o => o.ts >= simdi() - 7 * 864e5), dag = aktifDagit(olaylar), ay = VELI.ayar(), vb = VELI.bulut, bagli = BULUT.bilgi();
    const ayarKilit = !vb && bagli;   // bağlı cihazda ayarlar veli hesabından gelir
    const gunler = new Map(); ozetle(s7).forEach(z => { const g = gunKey(z.bas); const x = gunler.get(g) || { ts: z.bas, soru: 0, ilkSoru: 0, ilk1: 0, hizli: 0, rastgele: 0, hizliGecis: 0, atlama: 0, dersler: new Set() }; ["soru", "ilkSoru", "ilk1", "hizli", "rastgele", "hizliGecis", "atlama"].forEach(f => x[f] += z[f]); Object.keys(z.dersler).forEach(d_ => x.dersler.add(dersAd(d_))); gunler.set(g, x); });
    const bay = (n, t) => n ? `<span class="rp-bay" title="${esc(t)}">${n}</span>` : `<span class="rp-sifir">0</span>`;
    p.innerHTML = `<section><div class="sec-title"><h3>Son 7 gün</h3><span>Bütün dersler</span></div>${ozetKutular(s7)}</section>
      ${gelisimHTML(olaylar, ay, ayarKilit)}
      <section><div class="sec-title"><h3>Günlük çalışma</h3><span>Son 14 gün</span></div><div class="rp-kart">${grafikHTML(dag, 14, kodlar)}</div></section>
      ${gunler.size ? `<section><div class="sec-title"><h3>Günler</h3><span>Son 7 gün</span></div><div class="rp-tablo-wrap"><table class="rp-tablo"><thead><tr><th>Gün</th><th>Aktif</th><th>Dersler</th><th>Soru</th><th>İlk denemede</th><th>Hızlı cevap</th><th>Rastgele dokunuş</th><th>Hızlı kart geçişi</th><th>Öğren'i atladı</th></tr></thead><tbody>
        ${[...gunler.entries()].sort((a, b) => b[1].ts - a[1].ts).map(([g, x]) => `<tr><td>${gunAdi(x.ts)}</td><td>${dk(Object.values(dag[g] || {}).reduce((a, b) => a + b, 0))} dk</td><td>${[...x.dersler].map(esc).join(", ")}</td><td>${x.soru}</td><td>${yuzde2(x.ilk1, x.ilkSoru)}</td><td>${bay(x.hizli, "Okuma süresinden kısa cevap")}</td><td>${bay(x.rastgele, "Oyunda art arda hızlı yanlış")}</td><td>${bay(x.hizliGecis, "Öğren kartını okumadan geçti")}</td><td>${bay(x.atlama, "Öğren bitmeden Test")}</td></tr>`).join("")}
      </tbody></table></div></section>` : ""}
      <section><div class="sec-title"><h3>Oturumlar</h3><span>Son 7 gün · ayrıntı için dokun</span></div>${oturumListesi(s7, true)}</section>
      <section><div class="sec-title"><h3>Yanlış yapılan sorular</h3><span>Son 7 gün · testte iki yanlıştan sonra ya da Sınav Provası'nda</span></div>${zorSorular(s7)}</section>
      <section><div class="sec-title"><h3>Yanlışların nedeni</h3><span>Son 30 gün · Ela'nın kendi seçimi</span></div>${nedenHTML(olaylar.filter(o => o.ts >= simdi() - 30 * 864e5))}</section>
      <section><div class="sec-title"><h3>Analiz paketi ve rapor</h3><span>Claude'a vermek ya da Excel'de açmak için</span></div>
        <p class="ek">“Analiz paketi” dosyasını Claude'a ver: konu durumu, kullanım modu, değişiklik işaretleri, haftalık ölçümler, önce/sonra karşılaştırmaları ve ayrıntılı oturum kaydı içinde. Ara ara (ör. iki haftada bir) vermen yeterli.</p>
        <div class="rp-indir"><div class="rp-secim">${kodlar.map(k => `<label><input type="checkbox" data-rd="${k}" checked> ${esc(dersAd(k))}</label>`).join("")}</div>
        <div class="row"><select id="rpDonem"><option value="7">Son 7 gün</option><option value="30" selected>Son 30 gün</option><option value="90">Son 90 gün</option><option value="0">Bütün kayıt</option></select>
        <button class="btn primary" id="rpJson">Analiz paketi (JSON, Claude için)</button><button class="btn" id="rpCsv">Kayıtlar (CSV, Excel)</button></div><p class="ek" id="rpMsg"></p></div></section>
      <section><div class="sec-title"><h3>Ayarlar</h3><span>${vb ? `${esc(vb.ogr.takmaAd)} · bağlı bütün cihazlar` : "Bu cihaz için"}</span></div>${ayarKilit ? `<p class="ek">Bu cihaz bağlı: ayarlar veli hesabından gelir. Değiştirmek için veli girişi yap.</p>` : vb ? `<p class="ek">Değişiklik, Ela'nın cihazında bir sonraki açılışta (ya da en geç birkaç dakika içinde) geçerli olur.</p>` : ""}<div class="rp-ayar">
        ${[["robotUyari", "Robot uyarıları ve yönlendirmeleri", "Hız uyarısı, “Dur, düşün”, Öğren'i atlama yönlendirmesi, “Nasıl buldun?”, oturum başı planı ve özet."],
           ["sikBekle", "Şıklar biraz beklesin", "Seçmeli sorularda şıklar, soru okunacak kadar (en çok 5 sn) sonra açılır."],
           ["oyunKilit", "Oyunda düşünme molası", "Art arda hızlı yanlış dokunuşta oyun 3 saniye durur."],
           ["ogrenKilit", "Öğren bitmeden Test kilitli", "Test sekmesi, Öğren'in son adımına gelinince açılır."],
           ["kartBekle", "Bilgi kartı okunmadan geçilmesin", "Öğren'de her bilgi kartı ilk açıldığında “Sonraki” düğmesi kart okunacak kadar (4–15 sn) kapalı kalır. Öğren bir kez bittiyse beklemez."],
           ["hedefliTekrar", "Testten sonra hedefli kısa tekrar", "Konu testinde ilk denemede tamamlanma eşiğinin altında kalınca yalnız yanlış yapılan kavramların kartları gösterilir; okuduktan sonra testi yeniden çözer."],
           ["hataDur", "Yanlıştan sonra açıklamayı okut", "Cevabı gösterilen yanlışta (Test, Tarama, Sınav Provası) ilerleme düğmesi açıklamanın uzunluğuna göre 5–12 sn kapalı kalır; Ela “Neden yanlış yaptın?” sorusunu cevaplayınca geçer."],
           ["kuarkIsaret", "Animasyonda robot anlattığı yeri işaret etsin", "İzle adımında ders robotu (ör. Kuark) anlattığı organın yanına süzülüp onu gösterir; soru gelince köşesine döner. Dikkatini dağıtıyorsa kapat."],
           ["kartOku", "Kavram kartlarını robot okusun", "Öğren'de her kavram kartını dersin robotu sesli okur, okunan cümle sarı olur; ilk okumada “Devam” okuma bitince açılır (Öğren bir kez bittiyse beklemez). İzle'li konularda her zaman açık. Kapalıysa eski düzen: “Dinle” düğmesi ve (açıksa) okuma beklemesi."],
           ["sinavAnlik", "Sınav Provası'nda cevabı hemen göster", "Açıksa her sorudan sonra doğru mu yanlış mı ve açıklaması görünür. Kapalıysa okuldaki gibi sonuçlar sınavın sonunda; yanlışlar sonuç sayfasında tek tek incelenir. Yeni başlayan provada geçerli olur."]].map(([k, a, t]) => `<label class="rp-sw"><input type="checkbox" data-ayar="${k}" ${ay[k] ? "checked" : ""} ${ayarKilit ? "disabled" : ""}><span><b>${a}</b><small>${t}</small></span></label>`).join("")}
      </div>
        <div class="rp-dses"><b>Robot sesleri (ders ders)</b><small>Hız: o dersin bütün sesleri (animasyondaki ücretli ses ve kartlardaki tarayıcı sesi; ses yeniden üretilmez, ücretsiz değişir). Tarayıcı sesi: kartlarda ve ücretli sesi olmayan yerlerde (Edge: Ahmet ya da Emel). Ücretli ses yalnız Fen ve Matematik animasyonlarında (Sosyal Edge Emel sesiyle). Ara Durak ve Hızlı Tekrar'da hızın 1,15 katı.</small>
          <table class="rp-dses-t"><tbody>${DERS_LISTE.map(([kod, ad]) => { const ds = (ay.dersSes || {})[kod] || {};
            return `<tr><td>${esc(ad)}</td><td><select data-dses="${kod}:hiz" ${ayarKilit ? "disabled" : ""}>${[[0, "Varsayılan (1,1)"], [0.9, "0,9"], [1, "1,0"], [1.1, "1,1"], [1.2, "1,2"], [1.3, "1,3"], [1.4, "1,4"]].map(([v, t]) => `<option value="${v}" ${(+ds.hiz || 0) === v ? "selected" : ""}>${t}</option>`).join("")}</select></td>
              <td><select data-dses="${kod}:ses" ${ayarKilit ? "disabled" : ""}>${["Ahmet", "Emel"].map(v => `<option ${(ds.ses || dersSesVars(kod)) === v ? "selected" : ""}>${v}</option>`).join("")}</select></td>
              <td><button type="button" class="btn ghost" data-dses-dinle="${kod}">▶ Dinle</button></td></tr>`; }).join("")}</tbody></table></div></section>
      ${vb ? `<section><div class="sec-title"><h3>Cihazlar</h3><span>${esc(vb.ogr.takmaAd)} için ${(vb.ogr.cihazlar || []).length} bağlı cihaz</span></div>
        <div class="vk-kart"><p class="ek">Ela'nın çalıştığı her cihazı (taslak ve canlı site ayrı sayılır) bir kez bağla. Bağlı olmayan cihazlar (ör. öğretmenler) buluta bir şey göndermez.</p>
          <div class="row">${vb.buCihaz ? "" : `<button class="btn primary" id="vbBagla">Bu cihazı ${esc(vb.ogr.takmaAd)} için bağla</button>`}<button class="btn" id="vbKod">Başka cihaz için kod üret</button>${(vb.ogr.cihazlar || []).length ? `<button class="btn ghost" id="vbSifirla">Bütün cihaz bağlantılarını kaldır</button>` : ""}</div>
          <div id="vbKodK"></div><p class="ek" id="vbMsg" role="status"></p>
          <h4 class="rp-unite">Bu cihaz</h4>${bagli ? cihazKartHTML(bagli, true) : `<p class="ek">Bu cihaz bağlı değil.</p>`}</div></section>` : `<section><div class="sec-title"><h3>Tam yedek</h3><span>Taslak siteden canlı siteye ya da başka cihaza geçerken</span></div>
        <p class="ek">Taslak ve canlı site tarayıcı için ayrı sitelerdir; ilerleme kendiliğinden taşınmaz. Tam yedeği indir, diğer sitede bu panelden geri yükle.</p>
        <div class="row"><button class="btn" id="rpYedek">Tam yedeği indir</button><label class="btn ghost rp-dosya">Yedekten geri yükle<input type="file" id="rpYukle" accept=".json,application/json" hidden></label></div><p class="ek" id="rpDurum"></p></section>
      <section><div class="row"><button class="btn ghost" id="rpPin">PIN'i değiştir</button><button class="btn ghost" id="rpKilit">Paneli kilitle</button></div></section>`}
      <p class="src">Toplam kayıt: ${olaylar.length} olay${vb ? ` · son ${KAYIT_GUN} gün, bulut` : ` · cihaz ${esc(cihazId)}`}.</p>`;
    const secili = () => $$("[data-rd]", p).filter(x => x.checked).map(x => x.dataset.rd);
    const indirBtn = bicim => () => { const d = secili(); if (!d.length) return $("#rpMsg").textContent = "En az bir ders seç."; $("#rpMsg").textContent = ""; raporIndir(d, +$("#rpDonem").value, bicim); };
    $("#rpJson").onclick = indirBtn("json"); $("#rpCsv").onclick = indirBtn("csv");
    $$("[data-ayar]", p).forEach(x => x.onchange = async () => { await VELI.ayarYaz(ayarDegis(VELI.ayar(), x.dataset.ayar, x.checked)); veliGenel(p, olaylar, kodlar); });
    $$("[data-ayar-sec]", p).forEach(x => x.onchange = async () => { await VELI.ayarYaz({ ...VELI.ayar(), [x.dataset.ayarSec]: +x.value }); veliGenel(p, olaylar, kodlar); });
    $$("[data-dses]", p).forEach(x => x.onchange = async () => {   // ders ders robot sesi
      const [kod, alan] = x.dataset.dses.split(":"), a = VELI.ayar(), ds = { ...(a.dersSes || {}) };
      ds[kod] = { ...(ds[kod] || {}), [alan]: alan === "hiz" ? +x.value : x.value };
      await VELI.ayarYaz({ ...a, dersSes: ds }); veliGenel(p, olaylar, kodlar); });
    $$("[data-dses-dinle]", p).forEach(x => x.onclick = () => {   // tarayıcı sesiyle örnek (seçili ses ve hız)
      const kod = x.dataset.dsesDinle, ds = (VELI.ayar().dersSes || {})[kod] || {}, v = dersSesV(kod, ds.ses || dersSesVars(kod));
      if (!v) return;
      const u = new SpeechSynthesisUtterance(mathSay("Merhaba Ela! I. Murad Dönemi'nde Edirne fethedildi. Hazırsan başlayalım."));
      u.voice = v; u.lang = v.lang.replace("_", "-"); u.rate = (+ds.hiz > 0.5 ? +ds.hiz : 1.1); sesBaslat(() => speechSynthesis.speak(u)); });
    if (!ayarKilit) gelisimBagla(p, olaylar, kodlar, () => veliGenel(p, olaylar, kodlar));
    else $("#ozetYaz", p).onclick = () => ozetYazdir(olaylar, kodlar);
    if (vb) {
      const msg = t => $("#vbMsg").textContent = t, c = $("#content");
      if ($("#vbBagla")) $("#vbBagla").onclick = async () => { msg("Bağlanıyor ve eşitleniyor… (bu cihazdaki eski kayıtlar da gönderiliyor)"); try { const k = await vb.m.kodUret(vb.ogr.id); await BULUT.bagla(k); msg("Bağlandı."); setTimeout(() => veliBulut(c, vb.m), 700); } catch (e) { msg(hataYaz(e)); } };
      $("#vbKod").onclick = async () => { msg(""); try { const k = await vb.m.kodUret(vb.ogr.id); $("#vbKodK").innerHTML = `<p class="vb-kod">${k.slice(0, 3)} ${k.slice(3)}</p><p class="ek">Ela'nın cihazında siteyi aç → ana sayfanın en altındaki <b>Veli</b> → <b>Öğrenci cihazı</b> bölümüne bu kodu yaz → <b>Bağla</b>. Kod 24 saat geçerli ve bir kez kullanılır.</p>`; } catch (e) { msg(hataYaz(e)); } };
      if ($("#vbSifirla")) $("#vbSifirla").onclick = async () => { if (!confirm("Bütün cihazların bağlantısı kaldırılsın mı? Buluttaki kayıtlar silinmez; cihazlar yeniden kodla bağlanana kadar veri gönderemez.")) return; try { await vb.m.cihazlariSifirla(vb.ogr.id); BULUT.birak(); veliBulut(c, vb.m); } catch (e) { msg(hataYaz(e)); } };
      cihazKartBagla(c, () => veliBulut(c, vb.m));
    } else {
      $("#rpYedek").onclick = yedekIndir;
      $("#rpYukle").onchange = e => { const f = e.target.files[0]; if (f) yedekYukle(f, $("#rpDurum")); };
      $("#rpPin").onclick = () => { store.set("ela7:pin", null); try { sessionStorage.removeItem("ela7:pin-ok"); } catch (e) {} yerelKaynak(); pinKapi($("#content"), () => veliCiz($("#content"))); };
      $("#rpKilit").onclick = () => { try { sessionStorage.removeItem("ela7:pin-ok"); } catch (e) {} bootVeli(); };
    }
  }

  function veliDers(p, olaylar, kodlar, kod) {
    const d = VELI.dersler[kod], ev = olaylar.filter(o => o.ders === kod), s7 = ev.filter(o => o.ts >= simdi() - 7 * 864e5), s30 = ev.filter(o => o.ts >= simdi() - 30 * 864e5);
    const ks = konuDurumu(kod, d, olaylar), tarihK = s => s ? tarihYaz(s) : "—";
    const uniteler = [...new Set(ks.map(x => x.unite))];
    const tamam = ks.filter(x => x.tur === "konu" && x.durum === "tamam").length, toplamK = ks.filter(x => x.tur === "konu").length;
    const satir = x => x.tur === "durak"
      ? `<tr class="rp-durak"><td>🚩 ${esc(x.baslik)} ${isaretHTML(x.durum, esikOf(VELI.ayar()))}</td><td colspan="2">${x.tarama ? `Son tarama ${tarihK(x.tarama.tarih)}: <b>${x.tarama.dogru}/${x.tarama.toplam}</b> ilk denemede${x.tarama.kez > 1 ? ` · ${x.tarama.kez}. kez` : ""}` : x.yarim ? "Yarım kaldı" : "Henüz yapılmadı"}</td>
        <td>${x.tarama ? `Sonraki tekrar: ${x.tarama.sonraki <= gun() ? `<b class="rp-k">şimdi</b>` : tarihK(x.tarama.sonraki)}` : ""}${x.sinav ? `<br>Sınav provası: <b>${x.sinav.dogru}/${x.sinav.toplam}</b>${x.sinav.yeniden ? ` → yanlışlarını yeniden çözünce <b>${x.sinav.yeniden.dogru}/${x.sinav.yeniden.toplam}</b>` : ""} <small>${tarihK(x.sinav.tarih)}${x.sinav.kez > 1 ? ` · ${x.sinav.kez}. prova (ilk: ${x.sinav.ilk.dogru}/${x.sinav.ilk.toplam})` : ""}</small>` : ""}</td><td>${x.sonIs ? gunAdi(x.sonIs) : "—"}</td></tr>`
      : `<tr><td>${esc(x.baslik)} ${isaretHTML(x.durum, esikOf(VELI.ayar()))}</td><td>${x.ogren === "bitti" ? `<span class="rp-ok">✓ bitti</span>` : esc(x.ogren)}</td>
        <td>${x.testIlk ? `<b>${x.testIlk.ilk1}/${x.testIlk.toplam}</b> <small>${tarihK(x.testIlk.tarih)}</small>${x.testSon ? ` → <b>${x.testSon.ilk1}/${x.testSon.toplam}</b> <small>${x.testSon.kez}. kez</small>` : ""}` : x.testYarim ? "yarım" : "—"}</td>
        <td>${x.zorlandigi.length ? x.zorlandigi.map(z => `<span class="rp-etiket">${esc(z)}</span>`).join(" ") : "—"}</td><td>${x.sonIs ? gunAdi(x.sonIs) : "—"}</td></tr>`;
    const at = kod === "tr1" || d.atolye ? VELI.oku(`ela7:${kod}:atolye`) : null;
    // Beceri Atölyesi (Matematik): her beceri için seviye turları, kademeli adım durumu, son 30 günün hata adımları (olay alanı bc; yoksa toplama)
    const bcListe = d.beceriler || (d.beceri ? [{ id: "toplama", ...d.beceri }] : []);
    const bcHtml = bcListe.map(b => { const t = BC_TANIM[b.id] || BC_TANIM.toplama, bc = VELI.oku(`ela7:${kod}:${bcKayitAd(b.id)}`);
      const HAD = { tani: "sayıyı işaretiyle görme", cevir: "çevirmedi (1. satır)", islem: "toplama/çıkarma karıştı", isaret: "sonucun işareti", hesap: "hesap hatası", kelime: "kelimeden işaret", sifir: "sıfır (başlangıç çizgisi)", sayi: "sayıyı okuma", ...(t.hataAd || {}) };
      const ev = s30.filter(o => o.olay === "beceri-soru" && (o.bc || "toplama") === b.id), hs = {}; ev.forEach(o => String(o.hata || "").split(",").filter(Boolean).slice(0, 1).forEach(h => hs[h] = (hs[h] || 0) + 1));
      const ilk = ev.filter(o => o.sonuc === 1).length;
      const kut = t.sev.map(sv => { const s = (bc && bc.sev || {})[sv.no], a = (bc && bc.adim || {})[sv.no], tl = (s && s.turlar) || [];
        return kutucuk(`${sv.no}. ${sv.ad}`, tl.length ? `${tl.length} tur${s.gecti ? " · geçti ✓" : ""} · son: ${tl[tl.length - 1].d}/${tl[tl.length - 1].n} (ilk denemede ${tl[tl.length - 1].i ?? "?"})${a && a.acik === false ? " · adımlar kapandı" : ""}` : "henüz tur yok"); }).join("");
      return `<section><div class="sec-title"><h3>🧮 Beceri Atölyesi</h3><span>${esc(t.baslik)}</span></div><div class="rp-kutular">${kut}</div>
        <p class="ek">Son 30 gün: ${ev.length} soru, ${ev.length ? Math.round(ilk / ev.length * 100) : 0}% ilk denemede doğru.${Object.keys(hs).length ? ` İlk yanlışın adımı: ${Object.entries(hs).sort((a, b) => b[1] - a[1]).map(([h, n]) => `${HAD[h] || h} ${n}`).join(", ")}.` : ""}</p></section>`; }).join("");
    // İşlem Dedektifi (Matematik Faz 2): seviye turları, son 30 günde ilk yanlışın adımı
    // İşlem Dedektifi (Matematik): her parça için seviye turları, son 30 günde ilk yanlışın adımı (olay alanı dt; yoksa tamsayi)
    const dtListe = d.dedektifler || (d.dedektif ? [{ id: "tamsayi", ...d.dedektif }] : []);
    const dtHtml = dtListe.map(x => { const t = DT_TANIM[x.id] || DT_TANIM.tamsayi, dt = VELI.oku(`ela7:${kod}:${dtHash(x.id)}`);
      const HAD = { neden: x.id === "carpma" || x.id === "kesir" ? "ne oluyor (çarp / böl / topla)" : "ne soruluyor", ifade: "işlemi seçmek", tahmin: "tahmin", hesap: "hesap", tani: "kelimeden işarete" };
      const ev = s30.filter(o => o.olay === "dedektif-soru" && (o.dt || "tamsayi") === x.id), hs = {}; ev.forEach(o => { const h = String(o.hata || "").split(",")[0].split(":")[0]; if (h) hs[h] = (hs[h] || 0) + 1; });
      const ilk = ev.filter(o => o.sonuc === 1).length;
      const kut = t.sev.map(sv => { const s = (dt && dt.sev || {})[sv.no], tl = (s && s.turlar) || [];
        return kutucuk(`${sv.no}. ${sv.ad}`, tl.length ? `${tl.length} tur${s.gecti ? " · geçti ✓" : ""} · son: ${tl[tl.length - 1].d}/${tl[tl.length - 1].n} (hepsi ilk seferde ${tl[tl.length - 1].i ?? "?"})` : "henüz tur yok"); }).join("");
      return `<section><div class="sec-title"><h3>🕵️ İşlem Dedektifi</h3><span>${esc(x.ad || t.baslik)}</span></div><div class="rp-kutular">${kut}</div>
        <p class="ek">Son 30 gün: ${ev.length} soru, ${ev.length ? Math.round(ilk / ev.length * 100) : 0}% bütün adımlar ilk seferde.${Object.keys(hs).length ? ` İlk yanlışın adımı: ${Object.entries(hs).sort((a, b) => b[1] - a[1]).map(([h, n]) => `${HAD[h] || h} ${n}`).join(", ")}.` : ""}</p></section>`; }).join("");
    p.innerHTML = `<section><div class="sec-title"><h3>${esc(dersAd(kod))} · son 7 gün</h3></div>${ozetKutular(s7)}</section>
      <section><div class="sec-title"><h3>Konular</h3><span>${tamam} / ${toplamK} konu tamamlandı (son test ilk denemede ${yuzdeEsik(esikOf(VELI.ayar()))} ve üstü)</span></div>
        <div class="rp-ilerleme" aria-hidden="true"><i style="width:${toplamK ? tamam / toplamK * 100 : 0}%;background:${dersRenk(kod)}"></i></div>
        ${uniteler.map(u => `<h4 class="rp-unite">${esc(u)}</h4><div class="rp-tablo-wrap"><table class="rp-tablo rp-konu"><thead><tr><th>Konu</th><th>Öğren</th><th>Test: ilk çözüş → son</th><th>Zorlandığı kavramlar</th><th>Son çalışma</th></tr></thead><tbody>${ks.filter(x => x.unite === u).map(satir).join("")}</tbody></table></div>`).join("") || `<div class="notice">Hazır konu yok.</div>`}
        <p class="ek">İşaretler: <span class="tik tik-tamam">✓</span> tamamlandı (son test ilk denemede ${yuzdeEsik(esikOf(VELI.ayar()))}+), <span class="tik tik-ogrendi">✓</span> Öğren bitti, <span class="tik tik-yarim"></span> yarım. Test sonuçları "ilk denemede doğru / soru sayısı". Zorlandığı kavramlar: Öğren sorularında ilk denemede bulamadığı ve testlerde cevabı gösterilen kavramlar.</p></section>
      ${at ? `<section><div class="sec-title"><h3>Okuma Atölyesi</h3></div><div class="rp-kutular">${Object.entries(at.sev || {}).map(([n, s]) => kutucuk(`S${n}`, `${(s.turlar || []).length} tur${s.gecti ? " · geçti ✓" : ""}${(s.turlar || []).length ? ` · son: ${s.turlar[s.turlar.length - 1].d}/${s.turlar[s.turlar.length - 1].n}` : ""}`)).join("") || `<p class="ek">Henüz tur yok.</p>`}</div></section>` : ""}
      ${bcHtml}${dtHtml}
      <section><div class="sec-title"><h3>Yanlış yapılan sorular</h3><span>Son 30 gün</span></div>${zorSorular(s30)}</section>
      <section><div class="sec-title"><h3>Yanlışların nedeni</h3><span>Son 30 gün · Ela'nın kendi seçimi</span></div>${nedenHTML(s30)}</section>
      <section><div class="sec-title"><h3>Oturumlar</h3><span>Son 7 gün · bu ders</span></div>${oturumListesi(s7, false)}</section>
      <section><div class="sec-title"><h3>Bu dersin raporu</h3></div><div class="row"><select id="rpDonem"><option value="7">Son 7 gün</option><option value="30" selected>Son 30 gün</option><option value="90">Son 90 gün</option><option value="0">Bütün kayıt</option></select>
        <button class="btn primary" id="rpJson">Analiz paketi (JSON, Claude için)</button><button class="btn" id="rpCsv">Kayıtlar (CSV, Excel)</button></div></section>`;
    $("#rpJson").onclick = () => raporIndir([kod], +$("#rpDonem").value, "json");
    $("#rpCsv").onclick = () => raporIndir([kod], +$("#rpDonem").value, "csv");
  }

  // ---------- Sayfa iskeleti ----------
  function allTopics() { return S.ders.uniteler.flatMap((u, ui) => u.konular.map((k, ki) => ({ ...k, ui, ki }))); }

  // ---------- "Sıradaki" düğmesi: Öğren → Konuya Bak → Tekrar → Test → sıradaki konu ----------
  const sonrakiKonu = () => { const a = allTopics().filter(k => k.hazir), i = a.findIndex(k => k.id === S.konu); return i >= 0 ? a[i + 1] || null : null; };
  const konuyaKaydir = () => { const c = $("#content"); if (c) c.scrollIntoView({ block: "start", behavior: "smooth" }); };
  const gitSekme = t => { setTab(t); konuyaKaydir(); };
  function siradaki(root, etiket, fn) {
    const d = document.createElement("div"); d.className = "siradaki";
    d.innerHTML = `<span>Sıradaki</span><button class="btn primary">${esc(etiket)} →</button>`;
    $("button", d).onclick = fn; root.appendChild(d);
  }
  const siradakiKonuBtn = () => { const n = sonrakiKonu(); return n ? `<button class="btn primary" data-sonraki-konu="${esc(n.id)}">Sıradaki: ${esc(n.baslik)} →</button>` : `<span class="ek">Bu dersin hazır konularının sonuna geldin!</span>`; };
  const siradakiKonuBagla = root => $$("[data-sonraki-konu]", root).forEach(b => b.onclick = () => { S.donus = null; openKonu(b.dataset.sonrakiKonu, true); });

  // ---------- Tamamlanma işareti ----------
  // g(son ek) → kayıt değeri. Konu: "tamam" (son test ilk denemede ≥ eşik; veli seçer, varsayılan %80), "ogrendi" (Öğren bitti ya da test yapıldı ama eşik altı),
  // "yarim" (Öğren'e başlandı). Ünite Sonu Taraması / Ara Durak: son tarama ≥ eşik → "tamam", altı → "ogrendi", yarım → "yarim".
  // Kayıtlar cihazda tutulur; bağlı cihazda buluttan gelir (bütün bağlı cihazlarda aynı), bağlı olmayan cihazda yalnız o cihazınki.
  function konuIsaretHesap(g, k, esik = tamamEsik()) {
    if (isDurak(k)) {
      const r = g("durak:" + k.id); if (r && r.toplam) return r.dogru / r.toplam >= esik - 1e-9 ? "tamam" : "ogrendi";
      return g("akis:" + k.id) ? "yarim" : "";
    }
    const tl = g("testler:" + k.id) || [], son = tl[tl.length - 1];
    if (son && son.toplam && son.ilk1 / son.toplam >= esik - 1e-9) return "tamam";
    if (son || g("ogren-bitti:" + k.id)) return "ogrendi";
    return g("adim:" + k.id) !== null && g("adim:" + k.id) !== undefined ? "yarim" : "";
  }
  const ISARET_AD = { tamam: e => `Tamamlandı: son testte ${yuzdeEsik(e)} ve üstü`, ogrendi: e => `Öğren bitti; yeşil tik için testte ${yuzdeEsik(e)} gerekli`, yarim: () => "Öğren'e başlandı, yarım" };
  const isaretHTML = (s, e = tamamEsik()) => ISARET_AD[s] ? `<span class="tik tik-${s}" title="${esc(ISARET_AD[s](e))}" aria-label="${esc(ISARET_AD[s](e))}">${s === "yarim" ? "" : "✓"}</span>` : "";
  const konuIsaret = k => k.hazir ? konuIsaretHesap(s => store.get(key(s), null), k) : "";

  // ---------- Konu menüsü (30 Ekim 2026): solda dikey ağaç menü ----------
  // Geniş ekranda (≥ 900 px) solda yapışkan ağaç: ünite başlıkları, yalnız açık ünite genişler. Dar ekranda aynı menü ☰ ile açılan çekmece.
  // Dar şerit ("menu-dar"): yalnız ünite numaraları + açık konunun numarası; ☰ ile menü üstte açılır (göz atma).
  // Veli ayarı "menu": acik (varsayılan, 11 Kasım 2026) / otomatik (Normal modda açık; Destekli/Odaklı/Özel modda konu açıkken dar) / dar.
  // Ela'nın "« Daralt" / "Açık kalsın" seçimi bu cihazda saklanır (MENU_YEREL); veli ayarı ya da mod değişince geçersiz olur.
  const MENU_YEREL = "ela7:menu-el";
  const MENU_SECENEK = [["acik", "Hep açık (varsayılan)", "Konu listesi solda hep açık durur."],
    ["otomatik", "Otomatik gizle", "Normal modda açık; Destekli, Odaklı ve Özel ayarlarda konu açılınca dar şeride iner."],
    ["dar", "Hep dar", "Solda yalnız ünite numaraları; ☰ ile açılır."]];
  const genisEkran = () => matchMedia("(min-width: 900px)").matches;
  const menuImza = a => `${a.menu || "acik"}|${modBul(a)}`;
  function menuDar() {
    const a = ayar(), y = store.get(MENU_YEREL, null);
    if (y && y.imza === menuImza(a)) return y.v === "dar";
    if (a.menu === "dar") return true;
    if (a.menu !== "otomatik") return false;   // "acik" ya da ayar yok: açık
    return modBul(a) !== "normal" && !!S.data;   // otomatik: Normal dışındaki her mod (Destekli, Odaklı, Özel)
  }
  const menuSec = v => { store.set(MENU_YEREL, { v, imza: menuImza(ayar()) }); KAYIT.olay("menu", { secim: v }); };
  const uniteNo = (u, i) => u.no > 0 ? String(u.no) : u.no === 0 ? u.ad.trim()[0] : String(i + 1);
  function agacHTML(acik) {
    const goz = document.body.classList.contains("menu-goz"), cek = !genisEkran();
    const bas = cek || goz ? `<button class="yan-kucuk" data-kapat aria-label="Menüyü kapat">✕ Kapat</button>${goz ? `<button class="yan-kucuk" data-sabit title="Menü açık kalsın">Açık kalsın »</button>` : ""}`
      : `<button class="yan-kucuk" data-dar title="Menüyü daralt">« Daralt</button>`;
    return `<div class="yan-bas"><span>Konular</span><span class="yan-bas-d">${bas}</span></div>` + S.ders.uniteler.map((u, i) => {
      const hz = u.konular.filter(k => k.hazir && !isDurak(k)), tm = hz.filter(k => konuIsaret(k) === "tamam").length, ac = i === acik;
      const say = hz.length ? `<span class="u-say${tm === hz.length ? " hepsi" : ""}" title="${tm} / ${hz.length} konu tamamlandı">${tm}/${hz.length}</span>` : "";
      let no = 0;
      const konular = !ac ? "" : `<div class="yan-konular">${u.konular.length ? u.konular.map(k => { const dk = isDurak(k); if (!dk) no++;
        const bcOnce = BCL().filter(bb => bb.once === k.id).map(bb => { const b = bcMenuDurum(bb.id), su = S.konu === "beceri" && S.bc && S.bc.id === bb.id;   // beceri konuya hazırlar: konunun önünde (Kemal'in kararı, 6 Aralık 2026)
          return `<button class="topic beceri" data-beceri="${esc(bb.id)}" aria-current="${su}"><span class="num">🧮</span><span class="t-ad">Beceri: ${esc(bb.ad || "Hazırlık")}</span>${b.zaman ? '<span class="due">tekrar zamanı</span>' : ""}${b.tamam ? '<span class="tik tik-tamam" title="Beceri tamamlandı">✓</span>' : b.basladi ? '<span class="tik tik-yarim" title="Beceriye başlandı"></span>' : ""}</button>${su ? sevAltHTML(BC_SEV, bcKayit.get(), S.bcSev, "bsevgit") : ""}`; }).join("");
        const dtSatir = d => { const b = dtMenuDurum(d.id), su = S.konu === "dedektif" && S.dt && S.dt.id === d.id;   // İşlem Dedektifi: konudan sonra (o konunun problemleri; Kemal, 6 Aralık 2026) ya da önce
          return `<button class="topic beceri" data-dedektif="${esc(d.id)}" aria-current="${su}"><span class="num">🕵️</span><span class="t-ad">Beceri: ${esc(d.ad || "İşlem Dedektifi")}</span>${b.zaman ? '<span class="due">tekrar zamanı</span>' : ""}${b.tamam ? '<span class="tik tik-tamam" title="Beceri tamamlandı">✓</span>' : b.basladi ? '<span class="tik tik-yarim" title="Beceriye başlandı"></span>' : ""}</button>${su ? sevAltHTML(DT_SEV, dtKayit.get(), S.dtSev, "dsevgit") : ""}`; };
        const dtOnce = DTL().filter(d => d.once === k.id).map(dtSatir).join(""), dtSonra = DTL().filter(d => d.sonra === k.id).map(dtSatir).join("");
        const ek = !k.hazir ? '<span class="soon">yakında</span>' : dk && durakKayit.zaman(k.id) ? '<span class="due">tekrar zamanı</span>' : "";
        return bcOnce + dtOnce + `<button class="topic${dk ? " durak" : ""}" data-id="${esc(k.id)}" ${k.hazir ? "" : "disabled"} aria-current="${S.konu === k.id}">
          <span class="num">${dk ? ICON.durak : no}</span><span class="t-ad">${esc(k.baslik)}</span>${ek}${isaretHTML(konuIsaret(k))}</button>` + dtSonra; }).join("")
        : `<div class="empty-unit">Bu ünitenin konuları sırası gelince eklenecek.</div>`}</div>`;
      return `<button class="yan-unite${i === S.unit ? " bu" : ""}" data-u="${i}" aria-expanded="${ac}"><span class="ok" aria-hidden="true"></span><span class="ad">${esc(u.ad)}</span>${say}</button>${konular}`;
    }).join("");
  }
  function rayHTML() {
    const t = S.data && allTopics().find(k => k.id === S.konu);
    return `<button class="ray-ac" data-ac aria-label="Konu listesini aç"><b aria-hidden="true">☰</b>Konular</button>` +
      S.ders.uniteler.map((u, i) => `<button class="ray-u" data-ru="${i}" aria-current="${i === S.unit}" title="${esc(u.ad)}">${esc(uniteNo(u, i))}</button>`).join("") +
      (t ? `<div class="ray-konu" title="${esc(t.baslik)}"><small>${isDurak(t) ? "Durak" : "Konu"}</small>${isDurak(t) ? ICON.durak : konuNoOf(t.id)}</div>` : "");
  }
  function menuUygula() {
    const dar = genisEkran() && menuDar();
    document.body.classList.toggle("menu-dar", dar);
    if (!dar) document.body.classList.remove("menu-goz");
    if (genisEkran()) document.body.classList.remove("cekmece-acik");
    const ac = document.body.classList.contains("menu-goz") || document.body.classList.contains("cekmece-acik");
    $(".yan-perde").hidden = !ac;
  }
  function renderNav() {
    const yan = $("#yan"); if (!yan || !S.ders) return;
    if (S.konu !== S.navKonu) { S.navKonu = S.konu; S.agacUnit = null; }   // yeni konu açılınca onun ünitesi genişler
    menuUygula();
    const tam = $(".yan-tam", yan), ust = tam.scrollTop;
    tam.innerHTML = agacHTML(S.agacUnit ?? S.unit); tam.scrollTop = ust;
    $(".yan-ray", yan).innerHTML = rayHTML();
    // Açık konu görünmüyorsa kaydır: mümkünse ünite başlığı da görünsün (Ela hangi ünitede olduğunu görsün)
    const cur = $(".topic[aria-current='true']", tam), gor = tam.clientHeight - 80;   // alttaki ~60 px bant yüzünden ilk ekranda görünmez
    if (cur && (cur.offsetTop < tam.scrollTop + 40 || cur.offsetTop + cur.offsetHeight > tam.scrollTop + gor)) {
      const ub = $(".yan-unite[aria-expanded='true']", tam), hedef = ub ? ub.offsetTop - 44 : cur.offsetTop - 120;
      tam.scrollTop = Math.max(0, cur.offsetTop + cur.offsetHeight - hedef > gor ? cur.offsetTop - 120 : hedef);
    }
  }
  const menuKapat = () => { document.body.classList.remove("menu-goz", "cekmece-acik"); renderNav(); };
  // Konu listesini aç: dar ekranda çekmece, dar şeritte göz atma; geniş ve açık menüde yalnız açık konuya kaydırır
  function menuAc(ui) {
    S.agacUnit = ui ?? S.unit;
    if (!genisEkran()) document.body.classList.add("cekmece-acik");
    else if (document.body.classList.contains("menu-dar")) document.body.classList.add("menu-goz");
    renderNav();
    const ilk = $("#yan .yan-tam .topic[aria-current='true']") || $("#yan .yan-tam .yan-unite[aria-expanded='true']"); if (ilk) ilk.focus({ preventScroll: true });
  }
  function setupYan() {
    const yan = $("#yan"); S.navKonu = S.konu;
    yan.onclick = e => {
      const u = e.target.closest(".yan-unite"); if (u) { const i = +u.dataset.u; S.agacUnit = (S.agacUnit ?? S.unit) === i ? -1 : i; renderNav(); return; }
      const sg = e.target.closest("[data-bsevgit], [data-dsevgit]");
      if (sg && !sg.disabled) { document.body.classList.remove("menu-goz", "cekmece-acik"); S.donus = null;
        if (sg.dataset.bsevgit !== undefined) { if (S.konu !== "beceri") openBeceri(S.bc && S.bc.id); bcBasla($("#panel"), +sg.dataset.bsevgit); }
        else { if (S.konu !== "dedektif") openDedektif(S.dt && S.dt.id); dtBasla($("#panel"), +sg.dataset.dsevgit); }
        return; }
      const db = e.target.closest("[data-dedektif]");
      if (db) { document.body.classList.remove("menu-goz", "cekmece-acik"); S.donus = null; const h = dtHash(db.dataset.dedektif); if (location.hash.slice(1) === h) openDedektif(db.dataset.dedektif); else location.hash = h; return; }
      const bb = e.target.closest("[data-beceri]");
      if (bb) { document.body.classList.remove("menu-goz", "cekmece-acik"); S.donus = null; const h = bcHash(bb.dataset.beceri); if (location.hash.slice(1) === h) openBeceri(bb.dataset.beceri); else location.hash = h; return; }
      const t = e.target.closest(".topic"); if (t && !t.disabled) { document.body.classList.remove("menu-goz", "cekmece-acik"); S.donus = null; openKonu(t.dataset.id, true); return; }
      if (e.target.closest("[data-dar]")) { menuSec("dar"); renderNav(); return; }
      if (e.target.closest("[data-sabit]")) { menuSec("acik"); document.body.classList.remove("menu-goz"); renderNav(); return; }
      if (e.target.closest("[data-kapat]")) { menuKapat(); return; }
      if (e.target.closest("[data-ac]")) { menuAc(); return; }
      const r = e.target.closest("[data-ru]"); if (r) menuAc(+r.dataset.ru);
    };
    $(".yan-perde").onclick = menuKapat;
    const hb = $("#yanAc"); if (hb) hb.onclick = () => menuAc();
    addEventListener("keydown", e => { if (e.key === "Escape" && (document.body.classList.contains("menu-goz") || document.body.classList.contains("cekmece-acik"))) menuKapat(); });
    let gen = genisEkran(); addEventListener("resize", () => { if (genisEkran() !== gen) { gen = genisEkran(); renderNav(); } });
  }

  // ---------- Kompakt şerit ----------
  // Konu başlığı ve sekmeler ekrandan çıkınca üstte ince bir şerit belirir: konu adı · sekmeler. Dar ekranda ve dar şeritte
  // başta "☰ Konular" da vardır (menüyü açar); geniş ekranda açık menü zaten solda durduğu için bu düğme gizlidir.
  function setupSerit() {
    const el = document.createElement("div"); el.className = "serit"; el.setAttribute("aria-hidden", "true");
    el.innerHTML = `<div class="wrap serit-ic"><button class="serit-konular">☰ Konular</button><span class="serit-ad"></span><div class="serit-tabs" role="tablist"></div></div>`;
    document.body.appendChild(el); S.serit = el;
    $(".serit-konular", el).onclick = () => menuAc();
    $(".serit-tabs", el).onclick = e => { const b = e.target.closest("[data-st]"); if (b) gitSekme(b.dataset.st); };
    let bekle = false;
    const kontrol = () => {
      bekle = false;
      const h = $("#content .konu-head"), t = h && ($(".tabs", h) || h), goster = !!t && t.getBoundingClientRect().bottom < 0;
      el.classList.toggle("acik", goster); el.setAttribute("aria-hidden", String(!goster));
    };
    addEventListener("scroll", () => { if (!bekle) { bekle = true; requestAnimationFrame(kontrol); } }, { passive: true });
    S.seritGuncelle = () => {
      const h = $("#content .konu-head"), no = h && $$(".meta .pill", h).map(x => x.textContent).find(x => /^Konu \d/.test(x));
      $(".serit-ad", el).textContent = h && $("h2", h) ? `${no ? no.replace("Konu ", "") + ". " : ""}${$("h2", h).textContent}` : "";
      $(".serit-tabs", el).innerHTML = h ? $$(".tabs .tab", h).map(b => `<button class="serit-tab" role="tab" data-st="${esc(b.dataset.tab)}" aria-selected="${b.getAttribute("aria-selected") === "true"}">${b.innerHTML}</button>`).join("") : "";
      kontrol();
    };
  }

  function setTab(t) {
    const once = S.tab;
    SES.dur(); S.tab = t; if (t !== "hizli") store.set(key("sekme:" + S.konu), t); // sekme her konu için ayrı hatırlanır (Hızlı Tekrar hariç)
    if (once !== t || !S.sekmeKayit) KAYIT.olay("sekme"); S.sekmeKayit = true;
    // Öğren bitmeden Test'e geçildiyse robot kibarca yönlendirir (veli ayarı "ogrenKilit" açıksa Test zaten kilitli)
    if (t === "test" && S.data && !isDurak(S.data) && !ogrenBitti(S.konu) && !document.body.classList.contains("sinif")) {
      KAYIT.olay("atlama");
      if (!ayar().ogrenKilit) KOC.goster("atlama", "Öğren bölümünde henüz görmediğin kartlar var. Önce onlara bakalım mı? Kartları gördükten sonra test çok daha kolay gelir.",
        [{ etiket: "Öğren'e dön", birincil: true, fn: () => setTab("ogren") }, { etiket: "Teste devam" }]);
    }
    if (S.durakAsil) S.data = t === "oyunlar" ? durakOyunVerisi(S.durakAsil) : S.durakAsil;   // Ara Durak oyunları birleşik veriyle çalışır
    $$(".tab").forEach(b => b.setAttribute("aria-selected", b.dataset.tab === t));
    const p = $("#panel");
    ({ ogren: renderOgren, bak: renderBak, tekrar: renderTekrar, test: renderTest, okuma: renderOkuma, hatirla: renderHatirla, izle: renderIzleTekrar, hizli: renderHizli, tarama: renderTarama, sinav: renderSinav, oyunlar: renderTekrar })[t](p);
    S.seritGuncelle && S.seritGuncelle();
  }

  // "Yazılıda çıkacak" rozeti: ders.json `yaziliRozet[konuId] = {kod, y1: true/false, y2: [senaryo no…]}` (MEB konu-soru dağılım tablosundan).
  // y1 = okulun seçtiği 1. ortak yazılı senaryosunda var; y2 = 2. ortak yazılıda bu kazanımın bulunduğu senaryolar (okulun seçimi henüz bilinmiyor).
  function yaziliRozet(id) {
    const r = S.ders && S.ders.yaziliRozet && S.ders.yaziliRozet[id]; if (!r) return "";
    const ayrinti = `${r.kod} · 1. ortak yazılı: ${r.y1 ? "var" : "yok"} · 2. ortak yazılı: ${r.y2 && r.y2.length ? `5 senaryonun ${r.y2.length}'inde (${r.y2.join(", ")})` : "yok"}`;
    // Ela'ya yalnız sade etiket; senaryo ayrıntısı üstüne gelince / uzun dokununca (title)
    if (r.y1) return `<div class="yz-rozet"><span class="yzr ok" title="${esc(ayrinti)}">Yazılıda çıkacak</span></div>`;
    if (r.y2 && r.y2.length) return `<div class="yz-rozet"><span class="yzr ok" title="${esc(ayrinti)}">Yazılıda çıkabilir</span></div>`;
    return "";
  }
  function renderKonu(no) {
    const d = S.data; S.durakAsil = null;
    const donus = S.donus && allTopics().find(k => k.id === S.donus && isDurak(k));
    const vade = !donus && allTopics().find(k => isDurak(k) && k.hazir && durakKayit.zaman(k.id));
    $("#content").innerHTML = `<section class="konu-head"><div class="meta"><span>${esc(d.unite)}</span><span class="pill">Konu ${no}</span><span class="pill">${esc(d.sayfalar)}</span>${yaziliRozet(S.konu)}${donus ? `<button class="btn ghost dk-don" data-donus>← Ara Durak'a dön</button>` : ""}</div>
      ${vade ? `<div class="dk-vade">${ICON.tekrar}<span><b>${esc(vade.baslik)}</b> için tekrar zamanı geldi.</span><button class="btn" data-vade="${esc(vade.id)}">Aç</button></div>` : ""}
      <h2>${esc(d.baslik)}</h2>
      <div class="tabs" role="tablist">
        <button class="tab" role="tab" data-tab="ogren">${ICON.ogren}Öğren</button>
        <button class="tab" role="tab" data-tab="bak">${ICON.bak}Konuya Bak</button>
        ${tekrarVar() ? `<button class="tab" role="tab" data-tab="tekrar">${ICON.tekrar}Tekrar</button>` : ""}
        <button class="tab" role="tab" data-tab="test">${ICON.test}Test</button>${d.okuma ? `<button class="tab" role="tab" data-tab="okuma">${ICON.okuma}Oku ve Dinle</button>` : ""}${izSayi(d) ? `<button class="tab" role="tab" data-tab="hizli">🎬 Hızlı Tekrar</button>` : ""}</div></section>
      <div class="panel" id="panel"></div>`;
    $$(".tab").forEach(b => b.onclick = () => setTab(b.dataset.tab));
    const db = $("[data-donus]"); if (db) db.onclick = () => { const id = S.donus; S.donus = null; openKonu(id, true); };
    const vb = $("[data-vade]"); if (vb) vb.onclick = () => openKonu(vb.dataset.vade, true);
    let sk = store.get(key("sekme:" + S.konu), "ogren"); if (sk === "okuma" && !d.okuma || sk === "tekrar" && !tekrarVar()) sk = "ogren";
    if (S.hizliAc) { S.hizliAc = false; if (izSayi(d)) sk = "hizli"; }   // #<konu>/hizli ya da Animasyonlar listesinden
    setTab(sk); // hiç açılmamış konu Öğren'den başlar
    S.onKonu && S.onKonu();
  }

  // Ders adresinde konu yokken açılacak yer. tur: "devam" (son konuda kalınan yer), "siradaki" (son konu tamam → sıradaki), "ilk" (hiç başlanmamış), "bitti" (hepsi tamam).
  function kaldiginYer(ready) {
    const g = s => store.get(key(s), null), son = g("son");
    let i = ready.findIndex(k => k.id === son), tur = "devam", once = null;
    if (i < 0) { tur = ready.some(k => konuIsaret(k)) ? "siradaki" : "ilk"; i = ready.findIndex(k => konuIsaret(k) !== "tamam"); if (i < 0) { i = ready.length - 1; tur = "bitti"; } }
    else if (konuIsaret(ready[i]) === "tamam") {
      const j = ready.findIndex((k, n) => n > i && konuIsaret(k) !== "tamam");
      if (j >= 0) { once = ready[i]; i = j; tur = "siradaki"; } else tur = "bitti";
    }
    const k = ready[i]; let sekme = null, durum = "";
    if (!isDurak(k) && tur !== "bitti") {
      if (g("akis:test:" + k.id)) { sekme = "test"; durum = "test-yarim"; }
      else if (!g("ogren-bitti:" + k.id)) { sekme = "ogren"; durum = g("adim:" + k.id) ? "ogren-yarim" : "ogren-bas"; }
      else { durum = "test-sira"; if (store.get(key("sekme:" + k.id), "ogren") === "ogren") sekme = "test"; }
    }
    return { k, tur, once, sekme, durum, adim: g("adim:" + k.id) };
  }
  function kalYerNot(kal) {
    const h = $("#content .konu-head"); if (!h || S.konu !== kal.k.id) return;
    const b = (S.ders && S.ders.bot) || {};
    const yer = { "test-yarim": "Testin yarım kalmıştı. <b>Kaldığın sorudan</b> devam ediyoruz.", "ogren-yarim": `Kaldığımız yer: <b>Öğren, ${(kal.adim || 0) + 1}. adım</b>. Buradan devam ediyoruz.`,
      "ogren-bas": "Bu konuya <b>Öğren</b> ile başlıyoruz.", "test-sira": "Öğren'i bitirmiştin. Sıra <b>Test</b>'te." }[kal.durum] || "";
    const m = kal.tur === "bitti" ? "Bu dersteki konuların hepsi tamam ✓. İstediğin konuya menüden bakabilirsin."
      : kal.tur === "siradaki" ? `${kal.once ? `<b>${esc(kal.once.baslik)}</b> tamam ✓. ` : ""}Sıradaki ${isDurak(kal.k) ? "durak" : "konu"} bu. ${yer}`
      : kal.tur === "ilk" ? `Bu derste ilk konudan başlıyoruz. ${yer}` : isDurak(kal.k) ? "Geçen sefer bu duraktaydık. Buradan devam ediyoruz." : yer || "Geçen sefer bu konudaydık.";
    const el = document.createElement("div"); el.className = "kal-yer"; el.setAttribute("role", "status");
    el.innerHTML = `${b.svg || ""}<span>${m}</span><button type="button" aria-label="Kapat">×</button>`;
    $(".meta", h).after(el); $("button", el).onclick = () => el.remove();
    KAYIT.olay("kal-yer", { tur: kal.tur, sekme: kal.sekme || undefined, durum: kal.durum || undefined });
  }
  async function openKonu(id, scroll) {
    const t = allTopics().find(k => k.id === id && k.hazir); if (!t) return;
    yazilidanCik(); SES.dur();
    S.konu = id; S.unit = t.ui; S.botBaslik = null; renderNav(); store.set(key("son"), id);
    $$(".head-actions a[href='#atolye'], .head-actions a[href='#animasyon'], .head-actions a[href='#beceri']").forEach(a => a.removeAttribute("aria-pressed"));
    if (location.hash.slice(1) !== id) history.replaceState(null, "", "#" + id);
    try {
      if (!S.cache[id]) { const r = await fetch("konular/" + id + ".json", { cache: "no-cache" }); if (!r.ok) throw 0; S.cache[id] = await r.json(); }
      S.data = S.cache[id];
      KAYIT.olay("konu-ac"); S.sekmeKayit = false;
      if (isDurak(S.data)) { S.donus = null; await Promise.all([yukleKonular(S.data.kapsar || []), sinavYukle(id)]); if (S.konu !== id) return; renderDurak(); }
      else { await yukleKonular(TEKRAR.oncekiler(id)); if (S.konu !== id) return; renderKonu(konuNoOf(id)); }
      renderNav();   // konu yüklendi: menü durumu (otomatikte dar şerit) ve şeritteki konu numarası güncellenir
      if (isEn() && !isDurak(S.data)) { store.set(key("acildi:" + id), true); srs.add(wordsOf(S.data)); }
      if (scroll) $("#content").scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (e) { $("#content").innerHTML = `<div class="notice">Bu konu açılamadı. İnternet bağlantını kontrol edip sayfayı yenile.</div>`; }
  }

  // Başlık bandı deseni: varsayılan yıldızlar; ders.json "tema.desen" ile değişir (ör. "harita").
  const DESEN = {
    yildiz(g, w, h, rnd) {
      for (let i = 0; i < Math.round(w / 6); i++) { g.globalAlpha = .35 + rnd() * .6; g.fillStyle = "#fff"; g.beginPath(); g.arc(rnd() * w, rnd() * h, rnd() * 1.4 + .3, 0, 7); g.fill(); }
    },
    // İngilizce (MEB) — "Airmail": süzülen konuşma balonları
    balon(g, w, h, rnd) {
      const sozler = ["Hello!", "Hi!", "?", "Yes!", "ABC", "Wow!", "OK", "Bye!", "!", "Aa"];
      const n = Math.max(5, Math.round(w / 150)), x0 = w > 700 ? w * .36 : 0;
      for (let i = 0; i < n; i++) {
        const x = x0 + (i + .15 + rnd() * .7) * (w - x0) / n, y = h * (.18 + rnd() * .62), s = .7 + rnd() * .7, t = sozler[Math.floor(rnd() * sozler.length)];
        g.save(); g.translate(x, y); g.rotate((rnd() - .5) * .35); g.scale(s, s);
        g.font = "800 15px 'Fredoka', 'Baloo 2', sans-serif"; const tw = g.measureText(t).width, bw = tw + 22, bh = 30;
        g.globalAlpha = .09 + rnd() * .1; g.fillStyle = "#fff"; g.beginPath();
        if (g.roundRect) g.roundRect(-bw / 2, -bh / 2, bw, bh, 14); else g.rect(-bw / 2, -bh / 2, bw, bh);
        g.moveTo(-6, bh / 2 - 1); g.lineTo(-12, bh / 2 + 9); g.lineTo(2, bh / 2 - 1); g.fill();
        g.globalAlpha = Math.min(.5, g.globalAlpha * 2.4); g.fillStyle = i % 3 === 0 ? "#ff8a7a" : "#bfe0ff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 0, 1);
        g.restore();
      }
      for (let i = 0; i < Math.round(w / 40); i++) { g.globalAlpha = .2 + rnd() * .35; g.fillStyle = "#fff"; g.beginPath(); g.arc(rnd() * w, rnd() * h, rnd() * 1.2 + .3, 0, 7); g.fill(); }
    },
    // İngilizce (Own It) — "Explorer notebook": ünite kelimeleri, yıldız ve ok karalamaları
    kelime(g, w, h, rnd) {
      const kel = ["inspire", "art", "words", "healthy", "planet", "create", "celebrate", "school", "travel", "brave", "music", "idea", "explore", "smile"];
      const n = Math.max(6, Math.round(w / 120));
      for (let i = 0; i < n; i++) {
        const x0 = w > 700 ? w * .36 : 0, x = x0 + (i + .1 + rnd() * .8) * (w - x0) / n, y = h * (.2 + rnd() * .65), sz = 13 + rnd() * 16; // geniş ekranda başlığın sağında
        g.save(); g.translate(x, y); g.rotate((rnd() - .5) * .5);
        g.globalAlpha = .1 + rnd() * .14; g.fillStyle = i % 4 === 0 ? "#ffd166" : "#e9e0ff";
        g.font = `700 ${sz}px 'Fredoka', 'Baloo 2', sans-serif`; g.textAlign = "center"; g.fillText(kel[Math.floor(rnd() * kel.length)], 0, 0);
        g.restore();
      }
      g.strokeStyle = "rgba(255,209,102,.35)"; g.lineWidth = 2; g.lineCap = "round"; g.lineJoin = "round";
      for (let i = 0; i < Math.max(2, Math.round(w / 420)); i++) {   // yıldız karalaması
        const cx = rnd() * w, cy = h * (.2 + rnd() * .6), r = 7 + rnd() * 6; g.beginPath();
        for (let k = 0; k <= 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, rr = k % 2 ? r * .45 : r; g.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); }
        g.stroke();
      }
      g.strokeStyle = "rgba(233,224,255,.22)";                          // kıvrımlı ok
      const y0 = h * .78; g.beginPath(); g.moveTo(w * .05, y0); g.bezierCurveTo(w * .25, y0 - 30, w * .4, y0 + 25, w * .58, y0 - 8); g.stroke();
      g.beginPath(); g.moveTo(w * .58 - 10, y0 - 14); g.lineTo(w * .58, y0 - 8); g.lineTo(w * .58 - 9, y0 + 2); g.stroke();
    },
    // Matematik — "Kareli defter": ince kare ızgara, süzülen sayılar/işaretler, altta sayı doğrusu
    sayi(g, w, h, rnd) {
      g.strokeStyle = "rgba(255,255,255,.06)"; g.lineWidth = 1;
      for (let x = 0; x < w; x += 22) { g.beginPath(); g.moveTo(x + .5, 0); g.lineTo(x + .5, h); g.stroke(); }
      for (let y = 0; y < h; y += 22) { g.beginPath(); g.moveTo(0, y + .5); g.lineTo(w, y + .5); g.stroke(); }
      const ks = ["−3", "+5", "0", "½", "−1", "+2", "¾", "−7", "×", "÷", "=", "+", "−", "|−4|", "0,5", "<", ">"];
      const x0 = w > 700 ? w * .38 : 0, n = Math.max(5, Math.round((w - x0) / 95));
      for (let i = 0; i < n; i++) {
        const x = x0 + (i + .15 + rnd() * .7) * (w - x0) / n, y = h * (.18 + rnd() * .5), sz = 16 + rnd() * 18, t = ks[Math.floor(rnd() * ks.length)];
        g.save(); g.translate(x, y); g.rotate((rnd() - .5) * .3);
        g.globalAlpha = .14 + rnd() * .16; g.fillStyle = t.startsWith("−") ? "#9fd8ff" : t.startsWith("+") ? "#ffb48a" : i % 3 ? "#ffffff" : "#ffd166";
        g.font = `700 ${sz}px 'Lexend', 'Baloo 2', sans-serif`; g.textAlign = "center"; g.fillText(t, 0, 0); g.restore();
      }
      const ly = h - 16, x1 = w > 700 ? w * .4 : w * .06, x2 = w - 20, adim = 34;   // sayı doğrusu
      g.globalAlpha = .45; g.strokeStyle = "#ffffff"; g.lineWidth = 2; g.beginPath(); g.moveTo(x1, ly); g.lineTo(x2, ly); g.stroke();
      const orta = Math.round(((x1 + x2) / 2 - x1) / adim) * adim + x1;
      for (let x = orta, k = 0; x > x1 + 4; x -= adim, k++) { g.beginPath(); g.moveTo(x, ly - 5); g.lineTo(x, ly + 5); g.strokeStyle = k ? "rgba(159,216,255,.85)" : "#fff"; g.stroke(); }
      for (let x = orta + adim; x < x2 - 4; x += adim) { g.beginPath(); g.moveTo(x, ly - 5); g.lineTo(x, ly + 5); g.strokeStyle = "rgba(255,180,138,.85)"; g.stroke(); }
      g.globalAlpha = 1;
    },
    // Türkçe — "Bal kovanı defteri": süzülen harfler ve noktalama işaretleri, petek altıgenleri, kesikli arı uçuşu
    harf(g, w, h, rnd) {
      const ks = ["Aa", "Çç", "Ğğ", "Şş", "İi", "Öö", "Üü", ";", "…", "!", "?", "“ ”", "he-ce", "kelime", "anlam", ","];
      const x0 = w > 700 ? w * .38 : 0, n = Math.max(5, Math.round((w - x0) / 100));
      for (let i = 0; i < n; i++) {
        const x = x0 + (i + .15 + rnd() * .7) * (w - x0) / n, y = h * (.2 + rnd() * .55), sz = 15 + rnd() * 17, t = ks[Math.floor(rnd() * ks.length)];
        g.save(); g.translate(x, y); g.rotate((rnd() - .5) * .3);
        g.globalAlpha = .13 + rnd() * .15; g.fillStyle = i % 3 === 0 ? "#f5c53d" : "#fbf6e6";
        g.font = `700 ${sz}px 'Andika', 'Baloo 2', sans-serif`; g.textAlign = "center"; g.fillText(t, 0, 0); g.restore();
      }
      const hx = (cx, cy, r) => { g.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 3 * k; g.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)); } g.closePath(); g.stroke(); };
      g.strokeStyle = "rgba(245,197,61,.28)"; g.lineWidth = 1.4;                     // petek kümesi (sağ alt)
      const r = 11, bx = w > 700 ? w * .66 : w - 30, by = h - 14;
      for (let c = 0; c < 4; c++) for (let rr = 0; rr < 2; rr++) hx(bx - c * r * 1.5, by - rr * r * 1.73 - (c % 2) * r * .87, r);
      g.strokeStyle = "rgba(251,246,230,.32)"; g.lineWidth = 1.6; g.setLineDash([3, 6]); g.lineCap = "round";   // arı uçuşu
      const y0 = h * .7, xa = w > 700 ? w * .4 : w * .05, xb = w * .82;
      g.beginPath(); g.moveTo(xa, y0); g.bezierCurveTo(xa + (xb - xa) * .3, y0 - 40, xa + (xb - xa) * .55, y0 + 30, xb, y0 - 14); g.stroke(); g.setLineDash([]);
      g.globalAlpha = .7; g.fillStyle = "#f5c53d"; g.beginPath(); g.ellipse(xb + 6, y0 - 16, 6, 4.5, 0, 0, 7); g.fill();
      g.fillStyle = "#3a2a12"; g.fillRect(xb + 4, y0 - 20, 2, 8); g.fillRect(xb + 8, y0 - 20, 2, 8);
      g.fillStyle = "rgba(234,246,255,.8)"; g.beginPath(); g.ellipse(xb + 4, y0 - 23, 3, 4.5, -.4, 0, 7); g.ellipse(xb + 9, y0 - 23, 3, 4.5, .4, 0, 7); g.fill();
      g.globalAlpha = 1;
    },
    // Teknoloji ve Tasarım — "Teknik çizim masası": mavi kâğıt ızgarası, gönye, pergel, ampul ve ölçü çizgileri (geniş ekranda başlığın sağında)
    cizim(g, w, h, rnd) {
      g.lineWidth = 1;
      for (let x = 0; x < w; x += 20) { g.strokeStyle = x % 100 ? "rgba(255,255,255,.05)" : "rgba(255,255,255,.1)"; g.beginPath(); g.moveTo(x + .5, 0); g.lineTo(x + .5, h); g.stroke(); }
      for (let y = 0; y < h; y += 20) { g.strokeStyle = y % 100 ? "rgba(255,255,255,.05)" : "rgba(255,255,255,.1)"; g.beginPath(); g.moveTo(0, y + .5); g.lineTo(w, y + .5); g.stroke(); }
      const x0 = w > 700 ? w * .42 : 0, ww = w - x0;
      g.lineCap = "round"; g.lineJoin = "round"; g.lineWidth = 1.8;
      const ciz = [
        (s) => { g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -60 * s); g.lineTo(46 * s, 0); g.closePath(); g.stroke();        // gönye
                 g.beginPath(); g.moveTo(10 * s, -10 * s); g.lineTo(10 * s, -36 * s); g.lineTo(28 * s, -10 * s); g.closePath(); g.stroke();
                 for (let k = 1; k < 6; k++) { g.beginPath(); g.moveTo(k * 7 * s, 0); g.lineTo(k * 7 * s, -4 * s); g.stroke(); } },
        (s) => { g.beginPath(); g.arc(0, -52 * s, 4 * s, 0, 7); g.stroke();                                                    // pergel
                 g.beginPath(); g.moveTo(-2 * s, -48 * s); g.lineTo(-20 * s, 0); g.moveTo(2 * s, -48 * s); g.lineTo(18 * s, -4 * s); g.stroke();
                 g.setLineDash([3, 4]); g.beginPath(); g.arc(-20 * s, 0, 38 * s, -1.1, -.15); g.stroke(); g.setLineDash([]); },
        (s) => { g.beginPath(); g.arc(0, -34 * s, 16 * s, Math.PI * .8, Math.PI * 2.2); g.lineTo(7 * s, -12 * s); g.lineTo(-7 * s, -12 * s); g.closePath(); g.stroke();  // ampul
                 g.beginPath(); g.moveTo(-6 * s, -7 * s); g.lineTo(6 * s, -7 * s); g.moveTo(-4 * s, -2 * s); g.lineTo(4 * s, -2 * s); g.stroke();
                 for (let k = 0; k < 5; k++) { const a = -Math.PI * (.1 + k * .2); g.beginPath(); g.moveTo(Math.cos(a) * 22 * s, -34 * s + Math.sin(a) * 22 * s); g.lineTo(Math.cos(a) * 28 * s, -34 * s + Math.sin(a) * 28 * s); g.stroke(); } },
        (s) => { g.strokeRect(-22 * s, -44 * s, 44 * s, 30 * s);                                                                // küp (perspektif)
                 g.beginPath(); g.moveTo(-22 * s, -44 * s); g.lineTo(-8 * s, -56 * s); g.lineTo(36 * s, -56 * s); g.lineTo(22 * s, -44 * s); g.moveTo(36 * s, -56 * s); g.lineTo(36 * s, -26 * s); g.lineTo(22 * s, -14 * s); g.stroke(); }
      ];
      const n = Math.max(4, Math.round(ww / 150));
      for (let i = 0; i < n; i++) {
        const x = x0 + (i + .25 + rnd() * .5) * ww / n, y = h * (.62 + rnd() * .22), s = .55 + rnd() * .35;
        g.save(); g.translate(x, y); g.rotate((rnd() - .5) * .25); g.globalAlpha = .2 + rnd() * .14;
        g.strokeStyle = i % 3 === 1 ? "#f2c14e" : i % 3 === 2 ? "#e4b7ea" : "#cfe3ff"; ciz[i % ciz.length](s); g.restore();
      }
      g.globalAlpha = .3; g.strokeStyle = "#cfe3ff"; g.fillStyle = "#cfe3ff"; g.lineWidth = 1;          // ölçü çizgisi
      const ly = h * .2, a1 = x0 + ww * .12, a2 = x0 + ww * .46;
      g.beginPath(); g.moveTo(a1, ly - 6); g.lineTo(a1, ly + 6); g.moveTo(a2, ly - 6); g.lineTo(a2, ly + 6); g.moveTo(a1, ly); g.lineTo(a2, ly); g.stroke();
      g.beginPath(); g.moveTo(a1, ly); g.lineTo(a1 + 7, ly - 3); g.lineTo(a1 + 7, ly + 3); g.fill(); g.beginPath(); g.moveTo(a2, ly); g.lineTo(a2 - 7, ly - 3); g.lineTo(a2 - 7, ly + 3); g.fill();
      g.font = "600 11px 'Quicksand', 'Baloo 2', sans-serif"; g.textAlign = "center"; g.fillText("120", (a1 + a2) / 2, ly - 5);
      g.globalAlpha = 1;
    },
    // Din Kültürü — "Çini": sekiz köşeli yıldızlar, lale çizgileri, altın noktalar (geniş ekranda başlığın sağında)
    cini(g, w, h, rnd) {
      const x0 = w > 700 ? w * .5 : 0;   // ders adı uzun: desen başlığın sağında başlasın
      const yildiz = (cx, cy, r) => { g.beginPath(); for (let k = 0; k < 16; k++) { const a = Math.PI / 8 * k - Math.PI / 2, rr = k % 2 ? r * .62 : r; g.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } g.closePath(); };
      const n = Math.max(4, Math.round((w - x0) / 130));
      for (let i = 0; i < n; i++) {
        const cx = x0 + (i + .2 + rnd() * .6) * (w - x0) / n, cy = h * (.25 + rnd() * .5), r = 12 + rnd() * 14;
        g.globalAlpha = .16 + rnd() * .16; g.strokeStyle = i % 3 === 0 ? "#d4a72c" : "#7fd3d8"; g.lineWidth = 1.6;
        yildiz(cx, cy, r); g.stroke(); g.beginPath(); g.arc(cx, cy, r * .3, 0, 7); g.stroke();
      }
      g.lineCap = "round"; g.lineJoin = "round";
      for (let i = 0; i < Math.max(2, Math.round((w - x0) / 320)); i++) {                    // lale
        const x = x0 + 30 + rnd() * (w - x0 - 60), y = h * (.55 + rnd() * .3), s = .8 + rnd() * .5;
        g.save(); g.translate(x, y); g.scale(s, s); g.globalAlpha = .28; g.strokeStyle = "#ff9a8c"; g.lineWidth = 1.6;
        g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(-11, -10, -6, -24); g.quadraticCurveTo(-3, -16, 0, -26); g.quadraticCurveTo(3, -16, 6, -24); g.quadraticCurveTo(11, -10, 0, 0); g.stroke();
        g.strokeStyle = "#7fd3d8"; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 18); g.moveTo(0, 12); g.quadraticCurveTo(-9, 6, -12, -2); g.stroke(); g.restore();
      }
      for (let i = 0; i < Math.round(w / 30); i++) { g.globalAlpha = .2 + rnd() * .3; g.fillStyle = "#f2d27a"; g.beginPath(); g.arc(rnd() * w, rnd() * h, rnd() * 1.3 + .3, 0, 7); g.fill(); }
      g.globalAlpha = 1;
    },
    harita(g, w, h, rnd) {
      const cream = "245,236,215";
      g.strokeStyle = `rgba(${cream},.07)`; g.lineWidth = 1; g.setLineDash([3, 5]);       // enlem-boylam ızgarası
      for (let x = 40; x < w; x += 90) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
      for (let y = 30; y < h; y += 45) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
      g.setLineDash([]);
      const n = Math.max(2, Math.round(w / 380));                                          // eş yükselti eğrileri
      for (let c = 0; c < n; c++) {
        const cx = (c + .3 + rnd() * .5) * w / n, cy = h * (.25 + rnd() * .6), p1 = rnd() * 6, p2 = rnd() * 6, base = 18 + rnd() * 16;
        for (let k = 0; k < 6; k++) {
          const R = base + k * 16; g.beginPath();
          for (let a = 0; a <= 6.3; a += .08) { const rr = R * (1 + .16 * Math.sin(3 * a + p1) + .07 * Math.sin(5 * a + p2)); const x = cx + rr * 1.5 * Math.cos(a), y = cy + rr * .8 * Math.sin(a); a ? g.lineTo(x, y) : g.moveTo(x, y); }
          g.closePath(); g.strokeStyle = `rgba(${cream},${.2 - k * .025})`; g.lineWidth = k === 0 ? 1.6 : 1.1; g.stroke();
        }
      }
      g.strokeStyle = `rgba(233,178,74,${w > 640 ? .75 : .5})`; g.lineWidth = 2.2; g.setLineDash([2, 7]); g.lineCap = "round";   // kesikli rota
      const pts = [[-10, h * .82], [w * .18, h * .55], [w * .38, h * .78], [w * .6, h * .4], [w + 10, h * .62]];
      g.beginPath(); g.moveTo(...pts[0]);
      for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i]; g.quadraticCurveTo((x0 + x1) / 2, y0 - 22, x1, y1); }
      g.stroke(); g.setLineDash([]);
      g.fillStyle = "rgba(233,178,74,.9)";
      pts.slice(1, -1).forEach(([x, y]) => { g.beginPath(); g.arc(x, y, 3.2, 0, 7); g.fill(); });
      if (w > 640) {                                                                        // pusula gülü
        const cx = w * .72, cy = h * .45, R = Math.min(38, h * .36); g.save(); g.translate(cx, cy); g.globalAlpha = .38;
        g.strokeStyle = `rgb(${cream})`; g.lineWidth = 1.2; g.beginPath(); g.arc(0, 0, R * .78, 0, 7); g.stroke();
        for (let i = 0; i < 8; i++) { const L = i % 2 ? R * .55 : R, s = i % 2 ? 3 : 5; g.rotate(Math.PI / 4); g.beginPath(); g.moveTo(0, -L); g.lineTo(s, 0); g.lineTo(-s, 0); g.closePath(); g.fillStyle = i === 7 ? "rgb(200,85,61)" : `rgb(${cream})`; g.fill(); }
        g.restore();
      }
    }
  };
  function drawStars() {
    const cv = $("#stars"); if (!cv) return;
    const r = cv.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
    cv.width = r.width * dpr; cv.height = r.height * dpr;
    const g = cv.getContext("2d"); g.scale(dpr, dpr);
    let seed = 7; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
    const desen = DESEN[S.ders && S.ders.tema && S.ders.tema.desen] || DESEN.yildiz;
    desen(g, r.width, r.height, rnd);
    // İnce bantta desen ders adının arkasına düşmesin: yazının altını yumuşakça sil
    const br = $(".masthead .brand"); if (br && r.width > 700) { const x = br.getBoundingClientRect().right - r.left + 16, gr = g.createLinearGradient(0, 0, x + 70, 0);
      gr.addColorStop(0, "rgba(0,0,0,.85)"); gr.addColorStop(x / (x + 70), "rgba(0,0,0,.85)"); gr.addColorStop(1, "rgba(0,0,0,0)");
      g.globalAlpha = 1; g.globalCompositeOperation = "destination-out"; g.fillStyle = gr; g.fillRect(0, 0, x + 70, r.height); g.globalCompositeOperation = "source-over"; }
  }

  // Derse özgü tema: ders.json'da "tema": {"ad": "...", "desen": "...", "font": "<Google Fonts family parametresi>"}.
  // Tema yoksa (ör. fen1) hiçbir şey değişmez.
  function applyTema(t) {
    if (!t || !t.ad) return;
    document.documentElement.dataset.tema = t.ad;
    if (t.font) { const l = document.createElement("link"); l.rel = "stylesheet"; l.href = `https://fonts.googleapis.com/css2?family=${t.font}&display=swap`; document.head.appendChild(l); }
  }

  const yaziliVar = () => !!(S.ders.yazili && S.ders.yazili.length);
  // Birden çok yazılı (own1, 11 Kasım 2026): her kayıt isteğe bağlı "hash" ("yazili2") ve "dugme" (başlık düğmesi) taşır.
  const yaziliHash = y => y.hash || "yazili";
  const yaziliBul = h => { const l = S.ders.yazili || []; if (!/^yazili\d*$/.test(h || "")) return null; return l.find(y => y.hash === h) || (h === "yazili" ? l[l.length - 1] : null); };
  async function boot() {
    tts.init(); addEventListener("resize", drawStars);
    try {
      const r = await fetch("ders.json", { cache: "no-cache" }); if (!r.ok) throw 0;
      S.ders = await r.json();
    } catch (e) { document.documentElement.classList.remove("yz-yukle"); drawStars(); $("#content").innerHTML = `<div class="notice">Ders bilgisi açılamadı. Sayfayı yenile.</div>`; return; }
    applyTema(S.ders.tema); drawStars();
    document.documentElement.dataset.dil = S.ders.dil || "tr";   // İngilizce derslerde büyük harf dönüşümü kapatılır (i → İ hatası)
    document.title = `${S.ders.ders} · ${S.ders.donem} — Ela'nın Defteri`;
    $("#dersBaslik").textContent = S.ders.ders;
    $("#dersEtiket").textContent = `${S.ders.sinif} · ${S.ders.donem}`;
    const sb = $("#sinifBtn");
    const applyClass = on => { document.body.classList.toggle("sinif", on); sb.setAttribute("aria-pressed", on); };
    applyClass(store.get("ela7:sinif", false));
    sb.onclick = () => { const on = !document.body.classList.contains("sinif"); store.set("ela7:sinif", on); applyClass(on); if (S.data && $("#panel")) setTab(S.tab); };
    const hizliYol = h => { const m = /^(u\d{1,2}k\d{1,2})\/hizli$/.exec(h || ""); return m ? m[1] : null; };
    const yol = h => hizliYol(h) ? (S.hizliAc = true, openKonu(hizliYol(h), true)) : h === "animasyon" && (S.ders.animasyon || BCL().length) ? openAnimasyon() : h === "rapor" ? openRapor() : h === "gunluk" && isEn() ? openGunluk() : h === "defter" && isEn() ? openDefter() : h === "atolye" && S.ders.atolye ? openAtolye() : bcHashId(h) ? openBeceri(bcHashId(h)) : dtHashId(h) ? openDedektif(dtHashId(h)) : yaziliVar() && yaziliBul(h) ? openYazili(yaziliBul(h).id) : openKonu(h, true);
    addEventListener("hashchange", () => yol(location.hash.slice(1)));
    if (isEn()) $(".head-actions").insertAdjacentHTML("afterbegin", `<a class="head-btn" href="#gunluk">Günün Tekrarı</a><a class="head-btn" href="#defter">Kelime Defterim</a>`);
    if (S.ders.atolye) $(".head-actions").insertAdjacentHTML("afterbegin", `<a class="head-btn" href="#atolye">${ICON.okuma}Okuma Atölyesi</a>`);
    if (S.ders.animasyon || BCL().length) $(".head-actions").insertAdjacentHTML("afterbegin", `<a class="head-btn" href="#animasyon">🎬 ${BCL().length ? "Animasyon ve Beceri" : "Animasyonlar"}</a>`);
    if (BCL().length) { $(".head-actions").insertAdjacentHTML("afterbegin", `<a class="head-btn" href="#beceri" data-bc-bas>🧮 Beceri Atölyesi</a>`);
      document.addEventListener("click", e => { const a = e.target.closest("[data-bc-bas]"); if (!a) return; e.preventDefault(); const id = bcSiradaki(), h = bcHash(id); if (location.hash.slice(1) === h) openBeceri(id); else location.hash = h; }); }
    if (yaziliVar()) { const l = S.ders.yazili, tek = l.length === 1 || !l.some(y => y.hash);
      (tek ? [l[l.length - 1]] : l).slice().reverse().forEach(y => $(".head-actions").insertAdjacentHTML("afterbegin", `<a class="head-btn yz-btn" href="#${tek ? "yazili" : yaziliHash(y)}">${ICON.test}${esc(y.dugme || "Yazılıya Hazırlık")}</a>`)); }
    $$(".head-actions a").forEach(l => l.onclick = e => { const h = l.getAttribute("href").slice(1); if (location.hash.slice(1) === h) { e.preventDefault(); yol(h); } });
    const ready = allTopics().filter(k => k.hazir);
    // Adreste konu varsa o açılır. Yoksa "kaldığın yer": son çalışılan konu; o tamamlandıysa sıradaki tamamlanmamış konu (11 Kasım 2026, Kemal'in kararı).
    const hashId = hizliYol(location.hash.slice(1)) || location.hash.slice(1);
    if (hizliYol(location.hash.slice(1))) S.hizliAc = true;
    const hashKonu = ready.find(k => k.id === hashId);
    const kal = !hashKonu && ready.length ? kaldiginYer(ready) : null;
    if (kal && kal.sekme) store.set(key("sekme:" + kal.k.id), kal.sekme);
    const first = hashKonu ? hashKonu.id : kal ? kal.k.id : null;
    setupYan(); renderNav(); setupBot(); setupSerit();
    const ozel = location.hash.slice(1);
    KDB.temizle();
    if (ozel === "rapor" || ((S.ders.animasyon || BCL().length) && ozel === "animasyon") || (isEn() && (ozel === "gunluk" || ozel === "defter")) || (S.ders.atolye && ozel === "atolye") || (BCL().length && bcHashId(ozel)) || (yaziliVar() && yaziliBul(ozel))) yol(ozel);
    else { document.documentElement.classList.remove("yz-yukle"); if (first) openKonu(first, false).then(() => kal && kalYerNot(kal)); else $("#content").innerHTML = `<div class="notice">Henüz eklenmiş konu yok.</div>`; }
    // KOC.plan (oturum başı "önce şuna bakalım mı?" önerisi) kaldırıldı: tek öneri "kaldığın yer" notudur; tekrar zamanı gelen Ara Durak başlıktaki şeritte ve menü rozetinde görünür.
    if (BULUT.bilgi()) {
      BULUT.planla(3000);
      setInterval(() => { if (BULUT.kirli && !document.hidden) BULUT.esitle().catch(() => {}); }, 120000);
      document.addEventListener("visibilitychange", () => { if (document.hidden && BULUT.kirli) BULUT.esitle().catch(() => {}); });
    }
  }
  if (document.body.dataset.sayfa === "veli") bootVeli(); else boot();
})();
