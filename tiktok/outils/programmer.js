// Fonctions à injecter (javascript_tool) dans TikTok Studio, page /tiktokstudio/upload. Mode d'emploi : PROGRAMMER.md
// Définir d'abord CAP = {"AAAA-MM-JJ": legende} depuis ../videos.json
const S = ms => new Promise(r => setTimeout(r, ms));
const btn = t => [...document.querySelectorAll('button')].find(b => b.innerText.trim() === t);

// zone de collage : reçoit "MPFILE:nom.mp4:base64" et le pose dans le champ fichier
window.paste = () => {
  const t = document.createElement('textarea');
  t.style = 'position:fixed;left:40px;top:300px;width:300px;height:80px;z-index:999999';
  document.body.appendChild(t); window.__got = null;
  t.addEventListener('paste', e => {
    e.preventDefault();
    const x = e.clipboardData.getData('text'); if (!x.startsWith('MPFILE:')) return;
    const [, name, b] = x.split(':'); const bin = atob(b); const u = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
    const dt = new DataTransfer(); dt.items.add(new File([u], name, {type: 'video/mp4'}));
    const inp = document.querySelector('input[type=file]'); inp.files = dt.files;
    inp.dispatchEvent(new Event('change', {bubbles: true})); window.__got = name; t.remove();
  });
};

window.addSound = async (prefs, db = -10) => {
  const items = () => [...document.querySelectorAll('.MusicPanelMusicItem__content')];
  for (let i = 0; i < 24 && !items().length; i++) await S(500);
  const title = e => e.querySelector('.MusicPanelMusicItem__infoBasicTitle').textContent;
  let it; for (const p of prefs) { it = items().find(e => title(e).startsWith(p)); if (it) break; }
  it = it || items()[0];
  const name = title(it);
  const bt = it.querySelectorAll('.MusicPanelMusicItem__operation button'); bt[bt.length - 1].click(); await S(3500);
  let p = [...document.querySelectorAll('*')].find(e => !e.childElementCount && e.textContent.trim() === 'Volume');
  while (p && !p.querySelector('input:not([type=range])')) p = p.parentElement;
  const inp = p.querySelector('input:not([type=range])'); inp.focus();
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, String(db));
  inp.dispatchEvent(new Event('input', {bubbles: true}));
  inp.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', keyCode: 13, bubbles: true}));
  inp.blur(); await S(800);
  return name + ' ' + inp.value;
};

window.sched = async date => {
  const [, m, d] = date.split('-').map(Number);
  const M = ['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre'];
  document.querySelector('input[value=schedule]').click(); await S(1000);
  const trig = i => document.querySelectorAll('.schedule-picker .Picker__trigger, .scheduled-picker .Picker__trigger')[i];
  trig(0).click(); await S(800);
  for (let k = 0; k < 3 && !document.querySelector('.DatePicker__title').innerText.includes(M[m - 1]); k++) {
    const nav = document.querySelectorAll('.DatePicker__header .DatePicker__nav'); nav[nav.length - 1].click(); await S(700);
  }
  const cells = [...document.querySelectorAll('.DatePicker__dayCell')];
  const cell = cells[cells.findIndex(c => c.innerText.trim() === '1') + d - 1];
  (cell.querySelector('.DatePicker__day') || cell).click(); await S(800);
  if (trig(1).innerText.trim() !== '18:00') {
    trig(1).click(); await S(700);
    const pick = (i, v) => [...document.querySelectorAll('.TimePicker__column')[i].querySelectorAll('.TimePicker__item')].find(e => e.textContent.trim() === v).click();
    pick(0, '18'); await S(400); pick(1, '00'); await S(400); trig(1).click(); await S(400);
  }
  return trig(0).innerText + ' ' + trig(1).innerText;
};

// V(date, sons) : fichier -> son à -10 dB -> légende (collage, jamais execCommand) -> vérification coupée -> date -> Programmer
window.V = async (date, prefs) => {
  for (let i = 0; i < 40 && !(window.__got || '').startsWith(date); i++) await S(500);
  if (!(window.__got || '').startsWith(date)) return {STOP: 'mauvais fichier ' + window.__got};
  for (let i = 0; i < 30 && !(btn('Sons') && document.querySelector('[contenteditable=true]')); i++) await S(500);
  await S(3000);
  const ok = btn('J’ai compris') || btn("J'ai compris"); if (ok) { ok.click(); await S(500); }
  [...document.querySelectorAll('button,div[role=button],div')].reverse().find(e => e.innerText && e.innerText.trim() === 'Sons').click();
  await S(5000);
  const snd = await addSound(prefs); btn('Enregistrer').click(); await S(6000);

  const ed = document.querySelector('[contenteditable=true]'); ed.focus();
  const r = document.createRange(); r.selectNodeContents(ed); getSelection().removeAllRanges(); getSelection().addRange(r); await S(500);
  const dt = new DataTransfer(); dt.setData('text/plain', CAP[date] + ' ');
  ed.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); await S(1500);
  if (ed.innerText.trim() !== CAP[date].trim()) return {STOP: 'légende', vu: ed.innerText};

  let p = [...document.querySelectorAll('*')].find(e => !e.childElementCount && e.textContent.trim() === 'Vérification de contenu simple');
  while (p && !p.querySelector('[role=switch],input[type=checkbox]')) p = p.parentElement;
  const sw = p && p.querySelector('[role=switch],input[type=checkbox]');
  if (sw && (sw.getAttribute('aria-checked') === 'true' || sw.checked)) { sw.click(); await S(1000); }

  const when = await sched(date);
  if (!when.includes('18:00') || !when.startsWith(Number(date.slice(8)) + ' ')) return {STOP: 'date', when};
  btn('Programmer').click(); await S(5000);
  return {fait: when, fichier: window.__got, son: snd};
};
