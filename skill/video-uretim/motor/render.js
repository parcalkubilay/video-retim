// Video üretim motoru.
//   node render.js render   <proje>            -> tüm sahneler + birleştirme + ses -> <proje>/cikti/video.mp4
//   node render.js render   <proje> <no>       -> yalnızca bir sahneyi yeniden üretir, sonra yeniden birleştirir
//   node render.js onizleme <proje> <no> <sn>.. -> <proje>/onizleme/ altına tam boy JPEG kareler (video sahneleri dahil)
// <proje>/sahneler.json biçimi: ../references/sahne-tipleri.md
const { chromium } = require('playwright');
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const FPS = 30;
const SR = 48000;
const ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS)];

function ff(args) {
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', ...args], { encoding: 'utf8', maxBuffer: 1 << 26 });
  if (r.status !== 0) throw new Error('ffmpeg hatası: ' + r.stderr);
}
function probeDur(f) {
  const r = spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], { encoding: 'utf8' });
  return parseFloat(r.stdout) || 0;
}

// ---------------- Kanal profili ----------------
// Proje klasöründen yukarı doğru ilk kanal.json bulunur (kanallar/<kanal>/kanal.json).
function kanalBul(dir) {
  let d = dir;
  for (let i = 0; i < 4; i++) {
    const f = path.join(d, 'kanal.json');
    if (fs.existsSync(f)) { // tema.fontlar dosya yolları kanal klasörüne göredir
      const k = JSON.parse(fs.readFileSync(f, 'utf8'));
      for (const fo of (k.tema && k.tema.fontlar) || []) if (!/^(file|https?):/.test(fo.dosya)) fo.dosya = 'file://' + path.resolve(d, fo.dosya);
      return k;
    }
    d = path.dirname(d);
  }
  return null;
}

function resolveMedia(s, dir) { // göreli dosya yollarını file:// adresine çevirir
  let out = { ...s };
  for (const k of ['gorsel', 'arkaplan']) if (out[k] && !/^(file|https?):/.test(out[k])) {
    const abs = path.resolve(dir, out[k]);
    if (!fs.existsSync(abs)) throw new Error(`Dosya yok: ${abs}`);
    out[k] = 'file://' + abs;
  }
  return out;
}

async function framesTo(page, s, n, sink, png = false) {
  await page.evaluate(s => setScene(s), s);
  for (let f = 0; f < n; f++) {
    await page.evaluate(t => renderAt(t), f / FPS);
    const buf = await page.screenshot(png ? { type: 'png', omitBackground: true } : { type: 'jpeg', quality: 92 });
    if (!sink.stdin.write(buf)) await new Promise(r => sink.stdin.once('drain', r));
  }
  sink.stdin.end();
}

async function renderBrowserScene(page, s, tmp) {
  const n = Math.round(s.dur * FPS);
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', ...ENC, tmp]);
  let err = ''; p.stderr.on('data', d => err += d);
  await framesTo(page, s, n, p);
  const code = await new Promise(r => p.on('close', r));
  if (code !== 0) throw new Error('ffmpeg: ' + err);
}

// Arşiv videosu: kırp, hızlandır, isteğe bağlı yakınlaştır; sert kesme (karartma yalnızca istenirse);
// etiket/ekler/kaynak varsa Chromium'da saydam katman çizilip videonun üstüne bindirilir.
// Yan yerleşim ölçüleri index.html'deki yanKutu ile aynıdır.
let ZEMIN = '#0C0F14';
const yanKutu = s => (!s.yerlesim || !String(s.yerlesim).startsWith('yan')) ? null : { x: s.yerlesim === 'yan-sol' ? 100 : 740, y: 150, w: 1080, h: 780 };
function videoFiltre(s) {
  const d = s.dur, z = s.yakinlik || 1, hiz = s.hiz || 1, Y = yanKutu(s);
  const W = Y ? Y.w : 1920, H = Y ? Y.h : 1080;
  const f = [`setpts=(PTS-STARTPTS)/${hiz}`, `scale=${Math.round(W * z)}:${Math.round(H * z)}:force_original_aspect_ratio=increase`, `crop=${W}:${H}`, `fps=${FPS}`,
    `eq=brightness=${s.parlaklik ?? -0.02}:saturation=${s.doygunluk ?? 0.95}:contrast=${s.kontrast ?? 1.04}`];
  if (s.bulanik) { // arka plan yumuşakça bulanıklaşıp kararır; video oynamaya devam eder
    const b = s.bulanik === true ? {} : s.bulanik, t0 = b.t ?? 0.5, sure = b.sure ?? 0.8, k = `min(1,max(0,(T-${t0})/${sure}))`;
    f.push(`split[bz1][bz2];[bz2]boxblur=${b.guc ?? 20}:2,eq=brightness=${-(b.karart ?? 0.2)}[bz3];[bz1][bz3]blend=all_expr='A*(1-${k})+B*${k}'`);
  }
  if (Y) f.push(`pad=1920:1080:${Y.x}:${Y.y}:color=${ZEMIN}`);
  if (s.gecis === 'flas') f.push('fade=t=in:st=0:d=0.22:color=white');
  if (s.giris_karartma) f.push('fade=t=in:st=0:d=0.5');
  if (s.son_karartma) f.push(`fade=t=out:st=${(d - 0.8).toFixed(2)}:d=0.8`);
  return f.join(',');
}
const katmanGerekli = s => !!(s.etiket || (s.ekler && s.ekler.length) || s.kaynak || yanKutu(s));
async function renderVideoScene(page, s, dir, tmp) {
  if (s.riskli && s.dur > (s.max_klip || 6)) console.warn(`UYARI: hak talebi riskli video sahnesi ${s.dur} sn; tek klip ${s.max_klip || 6} sn'yi geçmemeli.`);
  const src = path.resolve(dir, s.dosya);
  if (!fs.existsSync(src)) throw new Error(`Video yok: ${src}`);
  const inp = ['-stream_loop', '-1', '-ss', String(s.bas || 0), '-i', src];
  if (!katmanGerekli(s)) { ff([...inp, '-t', String(s.dur), '-vf', videoFiltre(s), '-an', ...ENC, tmp]); return; }
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', ...inp, '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-filter_complex', `[0:v]${videoFiltre(s)}[v];[v][1:v]overlay=format=auto:shortest=1,format=yuv420p[o]`, '-map', '[o]', '-t', String(s.dur), '-an', ...ENC, tmp]);
  let err = ''; p.stderr.on('data', d => err += d);
  await framesTo(page, { ...s, _overlay: true }, Math.round(s.dur * FPS), p, true);
  const code = await new Promise(r => p.on('close', r));
  if (code !== 0) throw new Error('ffmpeg: ' + err);
}

// ---------------- Ses efektleri (kodla sentezlenir; lisans gerektirmez) ----------------
function rng(seed) { let x = seed >>> 0 || 1; return () => ((x ^= x << 13, x ^= x >>> 17, x ^= x << 5) >>> 0) / 4294967296 * 2 - 1; }
function sesUret(tip, sure = 0) {
  const R = rng(tip.length * 7919 + Math.round(sure * 100));
  const len = { whoosh: .5, flas: .45, pop: .14, tik: .09, hit: .7, cizgi: Math.min(sure || 1, 3) }[tip] || .3;
  const n = Math.round(len * SR), a = new Float32Array(n);
  let lp = 0, lp2 = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR, x = t / len;
    if (tip === 'whoosh' || tip === 'flas') {
      const fc = tip === 'flas' ? 2500 + 5000 * Math.sin(Math.PI * x) : 300 + 3200 * Math.sin(Math.PI * x);
      const k = 1 - Math.exp(-2 * Math.PI * fc / SR); lp += k * (R() - lp); lp2 += k * (lp - lp2);
      const env = Math.pow(Math.sin(Math.PI * Math.min(1, x * 1.15)), 1.6);
      a[i] = lp2 * env * (tip === 'flas' ? 0.9 : 1.1);
    } else if (tip === 'pop') {
      const f = 1100 * Math.exp(-t * 18) + 320; a[i] = Math.sin(2 * Math.PI * f * t) * Math.exp(-t * 34) * 0.55;
    } else if (tip === 'tik') {
      a[i] = (Math.sin(2 * Math.PI * 2200 * t) * 0.5 + R() * 0.25) * Math.exp(-t * 70) * 0.5;
    } else if (tip === 'hit') {
      const f = 48 + 90 * Math.exp(-t * 14);
      a[i] = (Math.sin(2 * Math.PI * f * t) * 0.9 * Math.exp(-t * 5.5) + R() * 0.35 * Math.exp(-t * 28)) * 0.85;
    } else if (tip === 'cizgi') {
      const k = 1 - Math.exp(-2 * Math.PI * (500 + 1500 * x) / SR); lp += k * (R() - lp);
      a[i] = lp * Math.sin(Math.PI * x) * 0.22;
    }
  }
  return a;
}
// Efekt politikası: seyrek ve kısık. Öncelik: hit > flas/whoosh > pop > diğerleri.
// Aynı anda/peş peşe gelen efektlerden yalnızca en önemlisi çalar.
const EFEKT_SEVIYE = { kapali: 0, az: 0.32, orta: 0.5 };
const EFEKT_ARALIK = { az: 2.5, orta: 1.4 };
const ONCELIK = { hit: 4, flas: 3, whoosh: 3, pop: 2, tik: 1, cizgi: 1 };
function efektSeyrelt(olaylar, seviye) {
  const aralik = EFEKT_ARALIK[seviye] ?? 2.5;
  const sirali = [...olaylar].sort((a, b) => (ONCELIK[b.ses] || 0) - (ONCELIK[a.ses] || 0) || a.t - b.t);
  const secilen = [];
  for (const o of sirali) if (!secilen.some(x => Math.abs(x.t - o.t) < aralik)) secilen.push(o);
  return secilen.sort((a, b) => a.t - b.t);
}
function sesIzi(olaylar, total, out) {
  const n = Math.ceil(total * SR), L = new Float32Array(n), Rr = new Float32Array(n);
  const cache = {};
  for (const o of olaylar) {
    const key = o.ses + (o.ses === 'cizgi' ? o.sure : '');
    const buf = cache[key] || (cache[key] = sesUret(o.ses, o.sure));
    const st = Math.round(o.t * SR), pan = o.ses === 'whoosh' ? 0.25 : 0;
    for (let i = 0; i < buf.length && st + i < n; i++) { if (st + i < 0) continue; L[st + i] += buf[i] * (1 - pan); Rr[st + i] += buf[i] * (1 + pan) * 0.9; }
  }
  let pk = 0; for (let i = 0; i < n; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(Rr[i]));
  const g = pk > 0.85 ? 0.85 / pk : 1;
  const b = Buffer.alloc(44 + n * 4);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 4, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22);
  b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 4, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 4, 40);
  for (let i = 0; i < n; i++) { b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, L[i] * g)) * 32767), 44 + i * 4); b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, Rr[i] * g)) * 32767), 46 + i * 4); }
  fs.writeFileSync(out, b);
}

// Ses tasarımı katmanı (sahneler.json → ses_katmani): gerçek efekt/ortam sesi dosyaları, videonun mutlak saniyesine yerleştirilir.
// {dosya, t, db (varsayılan -18), bas (dosya içi başlangıç), sure, giris, cikis}. Ortam sesleri -24…-30 dB, vurgu efektleri -12…-18 dB.
function sesKatmani(dir, liste, total, out) {
  const args = [], parts = [];
  liste.forEach((k, i) => {
    const f = path.resolve(dir, k.dosya); if (!fs.existsSync(f)) throw new Error(`Ses dosyası yok: ${f}`);
    args.push('-i', f);
    const sure = k.sure ?? Math.max(0.05, probeDur(f) - (k.bas || 0)), gi = k.giris ?? 0.02, ci = k.cikis ?? Math.min(0.4, sure / 3);
    parts.push(`[${i}:a]aresample=${SR},aformat=channel_layouts=stereo,atrim=${k.bas || 0}:${(k.bas || 0) + sure},asetpts=PTS-STARTPTS,` +
      `afade=t=in:d=${gi},afade=t=out:st=${Math.max(0, sure - ci).toFixed(3)}:d=${ci},volume=${k.db ?? -18}dB,adelay=${Math.round(k.t * 1000)}:all=1[k${i}]`);
  });
  ff([...args, '-filter_complex', parts.join(';') + ';' + liste.map((_, i) => `[k${i}]`).join('') + `amix=inputs=${liste.length}:duration=longest:normalize=0,apad,atrim=0:${total}[a]`, '-map', '[a]', '-c:a', 'pcm_s16le', out]);
}
function mixAudio(dir, video, total, out, sfx, efektSeviye = 0.32, katman = null) {
  const find = base => ['.mp3', '.wav', '.m4a', '.ogg'].map(e => path.join(dir, base + e)).find(fs.existsSync);
  const ses = find('ses'), muzik = find('muzik');
  const args = ['-i', video]; const parts = []; const labels = []; let idx = 1;
  if (ses) { args.push('-i', ses); parts.push(`[${idx}:a]aresample=${SR},loudnorm=I=-14:TP=-1.5,asplit=2[v][vk]`); labels.push('[v]'); idx++; }
  if (muzik) {
    args.push('-stream_loop', '-1', '-i', muzik);
    parts.push(ses ? `[${idx}:a]aresample=${SR},volume=0.22[m0];[m0][vk]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=500[m]` : `[${idx}:a]aresample=${SR},volume=0.35[m]`);
    labels.push('[m]'); idx++;
  } else if (ses) parts.push('[vk]anullsink');
  if (sfx) { args.push('-i', sfx); parts.push(`[${idx}:a]volume=${(ses ? efektSeviye * 0.7 : efektSeviye).toFixed(2)}[s]`); labels.push('[s]'); idx++; }
  if (katman) { args.push('-i', katman); parts.push(`[${idx}:a]anull[st]`); labels.push('[st]'); idx++; }
  let filter;
  if (!labels.length) { args.push('-f', 'lavfi', '-t', String(total), '-i', `anullsrc=r=${SR}:cl=stereo`); filter = '[1:a]anull[a]'; }
  else filter = parts.join(';') + ';' + labels.join('') + `amix=inputs=${labels.length}:duration=longest:normalize=0,atrim=0:${total},afade=t=out:st=${Math.max(0, total - 0.5)}:d=0.5,alimiter=limit=0.8:level=false[a]`;
  ff([...args, '-filter_complex', filter, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', String(total), '-movflags', '+faststart', out]);
  return { ses: !!ses, muzik: !!muzik, sfx: !!sfx };
}

function writeCredits(dir) {
  const f = path.join(dir, 'kaynakca.json');
  if (!fs.existsSync(f)) return null;
  const list = JSON.parse(fs.readFileSync(f, 'utf8'));
  const lines = list.map(c => `- ${c.baslik || c.dosya} · ${c.yazar || 'bilinmiyor'} · ${c.lisans} · ${c.kaynak_sayfa}`);
  const txt = 'Görsel ve video kaynakları:\n' + lines.join('\n') + '\n';
  fs.writeFileSync(path.join(dir, 'cikti', 'aciklama-kaynakca.txt'), txt);
  return lines.length;
}

(async () => {
  const [mode, projArg, ...rest] = process.argv.slice(2);
  if (!mode || !projArg) { console.log('Kullanım: node render.js render|onizleme <proje> [...]'); process.exit(1); }
  const dir = path.resolve(projArg);
  const spec = JSON.parse(fs.readFileSync(path.join(dir, 'sahneler.json'), 'utf8'));
  const scenes = spec.sahneler;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on('pageerror', e => console.error('Sayfa hatası:', e.message));
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.evaluate(() => document.fonts.ready);
  const kanal = kanalBul(dir);
  if (kanal && kanal.tema) { await page.evaluate(t => temaUygula(t), kanal.tema); await page.evaluate(() => document.fonts.ready); }
  if (kanal && kanal.tema && kanal.tema.zemin) ZEMIN = kanal.tema.zemin;
  const efektAyar = (kanal && kanal.efekt_sesi) || spec.efekt_sesi || 'az';

  if (mode === 'onizleme') {
    const i = +rest[0]; const s = resolveMedia(scenes[i], dir);
    fs.mkdirSync(path.join(dir, 'onizleme'), { recursive: true });
    if (s.tip === 'video') {
      for (const t of rest.slice(1).map(Number)) {
        const f = path.join(dir, 'onizleme', `s${i}_${t}.jpg`);
        const kare = path.join(dir, 'onizleme', '_kare.png'), kat = path.join(dir, 'onizleme', '_katman.png');
        ff(['-ss', String((s.bas || 0) + t * (s.hiz || 1)), '-i', path.resolve(dir, s.dosya), '-frames:v', '1', '-vf', videoFiltre({ ...s, gecis: null, giris_karartma: false, son_karartma: false }), kare]);
        if (katmanGerekli(s)) {
          await page.evaluate(s => setScene(s), { ...s, _overlay: true }); await page.evaluate(t => renderAt(t), t);
          await page.screenshot({ path: kat, type: 'png', omitBackground: true });
          ff(['-i', kare, '-i', kat, '-filter_complex', 'overlay', '-q:v', '3', f]);
        } else ff(['-i', kare, '-q:v', '3', f]);
        console.log(f);
      }
    } else {
      await page.evaluate(s => setScene(s), s);
      for (const t of rest.slice(1).map(Number)) {
        await page.evaluate(t => renderAt(t), t);
        const f = path.join(dir, 'onizleme', `s${i}_${t}.jpg`);
        await page.screenshot({ path: f, type: 'jpeg', quality: 92 });
        console.log(f);
      }
    }
  } else if (mode === 'render') {
    const outDir = path.join(dir, 'parcalar'); fs.mkdirSync(outDir, { recursive: true });
    fs.mkdirSync(path.join(dir, 'cikti'), { recursive: true });
    const only = rest[0] !== undefined ? +rest[0] : null;
    const olaylar = []; let t0s = 0;
    for (let i = 0; i < scenes.length; i++) {
      const fin = path.join(outDir, `s${String(i).padStart(3, '0')}.mp4`);
      const s = resolveMedia(scenes[i], dir);
      const ev = await page.evaluate(s => sahneOlaylari(s), s.tip === 'video' ? { ...s, tip: '_video' } : s);
      ev.filter(o => o.t < s.dur).forEach(o => olaylar.push({ ...o, t: o.t + t0s }));
      t0s += s.dur;
      if (only !== null && only !== i) { if (!fs.existsSync(fin)) throw new Error(`Eksik parça: ${fin}`); continue; }
      const tmp = fin.replace('.mp4', '.tmp.mp4'); const t0 = Date.now();
      if (s.tip === 'video') await renderVideoScene(page, s, dir, tmp); else await renderBrowserScene(page, s, tmp);
      fs.renameSync(tmp, fin);
      console.log(`sahne ${i} (${s.tip}, ${s.dur} sn): ${((Date.now() - t0) / 1000).toFixed(1)} sn`);
    }
    const list = path.join(outDir, 'liste.txt');
    fs.writeFileSync(list, scenes.map((_, i) => `file 's${String(i).padStart(3, '0')}.mp4'`).join('\n'));
    const joined = path.join(outDir, 'birlesik.mp4');
    ff(['-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', joined]);
    const total = probeDur(joined);
    let sfx = null;
    const seviye = efektAyar === false ? 'kapali' : efektAyar;
    const secilen = EFEKT_SEVIYE[seviye] ? efektSeyrelt(olaylar, seviye) : [];
    if (secilen.length) { sfx = path.join(outDir, 'efektler.wav'); sesIzi(secilen, total, sfx); }
    const out = path.join(dir, 'cikti', spec.cikti_adi || 'video.mp4');
    let katman = null;
    if (spec.ses_katmani && spec.ses_katmani.length) { katman = path.join(outDir, 'ses-katmani.wav'); sesKatmani(dir, spec.ses_katmani, total, katman); }
    const a = mixAudio(dir, joined, total, out, sfx, EFEKT_SEVIYE[seviye] || 0, katman);
    const c = writeCredits(dir);
    console.log(`BİTTİ: ${out} · ${total.toFixed(1)} sn · ses:${a.ses ? 'var' : 'yok'} müzik:${a.muzik ? 'var' : 'yok'} efekt:${a.sfx ? (secilen.length + '/' + olaylar.length + ' olay') : 'yok'} · kaynakça:${c ?? 'yok'}`);
  }
  await browser.close();
})().catch(e => { console.error('HATA:', e.message); process.exit(1); });
