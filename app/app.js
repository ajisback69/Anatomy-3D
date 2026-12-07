/* Anatomy 3D অ্যাপের খোলস: hash দিয়ে পাতা বদল (#/, #/s/<system>, #/o/<organ>[/<mode>], #/quiz, #/saved, #/settings)।
   Organ পেজ আগের 3D পেজই, iframe-এ ?app=1 দিয়ে খোলে (viewer.js তখন অ্যাপের চেহারা নেয়)।
   অগ্রগতি, saved আর theme ফোনেই থাকে (localStorage); না পারলে শুধু এই সেশনে। */
(function () {
  const C = window.CATALOG, $app = document.getElementById('app'), $tabs = document.getElementById('tabs');
  const SYS = Object.fromEntries(C.systems.map(s => [s.id, s]));
  const ORG = Object.fromEntries(C.organs.map(o => [o.id, o]));
  const KEY = 'a3d.state';
  let st = { seen: {}, done: {}, saved: {}, last: null };
  try { st = Object.assign(st, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} };
  const theme = () => document.documentElement.dataset.theme === 'light' ? 'light' : 'dark';
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const bn = n => String(n).replace(/\d/g, d => '০১২৩৪৫৬৭৮৯'[d]);
  const thumb = id => `thumbs/${id}.jpg`;

  const I = {
    home: '<path d="M4 11l8-7 8 7v9h-5v-6h-6v6H4z"/>',
    explore: '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    quiz: '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 12l3 3 5-6"/>',
    saved: '<path d="M7 4h10v17l-5-4-5 4z"/>',
    back: '<path d="M15 6l-6 6 6 6"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    next: '<path d="M9 6l6 6-6 6"/>',
    ask: '<path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 .9-1 1.7V15"/><circle cx="12" cy="18.5" r=".6" fill="currentColor"/>',
    thorax: '<path d="M12 4v16M8 6c-3 1-4 4-4 7M16 6c3 1 4 4 4 7M7 10h10M7 14h10"/>',
    abdomen: '<path d="M8 4c-2 3-3 6-1 9s1 6-2 7M15 4c3 2 4 5 2 8s-3 5 0 8"/><circle cx="12" cy="12" r="2.5"/>',
    limb: '<path d="M6 3l3 7-2 11M18 3l-3 7 2 11M9 10h6"/>',
    embryo: '<circle cx="12" cy="12" r="8"/><circle cx="10" cy="11" r="3"/><circle cx="15" cy="14" r="2"/>'
  };
  const svg = (k, w = 22, extra = '') => `<svg width="${w}" height="${w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${extra}>${I[k]}</svg>`;
  const status = id => st.done[id] ? ['b-done', 'পড়া শেষ'] : st.seen[id] ? ['b-mid', 'চলছে'] : ['b-new', 'নতুন'];
  const item = (o, hrefMode = '') => {
    const [c, t] = status(o.id);
    return `<a class="item" href="#/o/${o.id}${hrefMode}"><span class="th"><img src="${thumb(o.id)}" alt="" loading="lazy" onerror="this.replaceWith(Object.assign(document.createElement('i'),{style:'background:${o.dot}'}))"></span>
      <span class="tx"><b>${esc(o.t)}</b><span>${esc(o.sub)}</span></span><span class="badge ${c}">${t}</span></a>`;
  };

  function tabs(cur) {
    const T = [['home', '#/', 'Home'], ['explore', '#/explore', 'Explore'], ['quiz', '#/quiz', 'Quiz'], ['saved', '#/saved', 'Saved']];
    $tabs.innerHTML = T.map(([k, h, l]) => `<a href="${h}" ${k === cur ? 'aria-current="page"' : ''}>${svg(k)}${l}</a>`).join('');
    document.querySelector('.tabbar').hidden = cur === null;
  }

  function home() {
    const hr = new Date().getHours();
    const greet = hr < 12 ? 'শুভ সকাল' : hr < 17 ? 'শুভ দুপুর' : hr < 20 ? 'শুভ সন্ধ্যা' : 'শুভ রাত্রি';
    const last = ORG[st.last] || ORG.heart;
    const seenN = Object.keys(st.seen).length;
    $app.innerHTML = `<main class="scr">
      <div class="row"><div class="hello"><small>${greet}</small><b class="disp">আজ কী পড়বেন?</b></div>
        <a class="ibtn" href="#/settings" aria-label="Settings">${svg('user', 20)}</a></div>
      <label class="search">${svg('search', 18)}<input id="q" type="search" placeholder="Organ, bone বা structure খুঁজুন" aria-label="খুঁজুন"></label>
      <div id="res" hidden></div>
      <div id="main">
        <a class="hero" href="#/o/${last.id}"><div class="pic"><img src="${thumb(last.id)}" alt="${esc(last.t)}-এর 3D মডেল"><span class="tag">${st.last ? 'চালিয়ে যান' : 'শুরু করুন'}</span></div>
          <div class="body"><span class="tx"><b class="t disp">${esc(last.t)}</b><span class="s">${esc(last.sub)}</span></span><span class="play">${svg('next', 18)}</span></div></a>
        <div style="height:16px"></div>
        <div class="sec-h"><b class="disp">System</b><a href="#/explore">সব দেখুন</a></div>
        <div style="height:12px"></div>
        <div class="tiles">${C.systems.map(s => {
          const n = C.organs.filter(o => o.s === s.id).length;
          return `<a class="tile" href="#/s/${s.id}" style="background:${s.bg}"><span style="color:${s.stroke}">${svg(s.icon, 26)}</span>
            <span><b class="disp" style="color:${s.fg}">${esc(s.t)}</b><span style="color:${s.sub}">${bn(n)}টা পেজ</span></span></a>`;
        }).join('')}</div>
        <div style="height:16px"></div>
        <a class="card" href="#/quiz"><span class="ic">${svg('ask', 22)}</span><span class="tx"><b>Viva অনুশীলন</b><span>${seenN ? `যেগুলো পড়েছেন (${bn(seenN)}টা) সেগুলোর quiz` : 'প্রতিটা organ-এর quiz এক জায়গায়'}</span></span>${svg('next', 18)}</a>
      </div></main>`;
    const q = document.getElementById('q'), res = document.getElementById('res'), main = document.getElementById('main');
    q.addEventListener('input', () => {
      const v = q.value.trim().toLowerCase();
      if (!v) { res.hidden = true; main.hidden = false; return; }
      const hits = C.organs.filter(o => (o.t + ' ' + o.sub + ' ' + SYS[o.s].t).toLowerCase().includes(v));
      res.innerHTML = hits.length ? `<div class="list">${hits.map(o => item(o)).join('')}</div>` : '<p class="empty">কিছু পাওয়া যায়নি</p>';
      res.hidden = false; main.hidden = true;
    });
    tabs('home');
  }

  function explore() {
    $app.innerHTML = `<main class="scr"><b class="disp" style="font-size:26px">সব system</b>
      ${C.systems.map(s => `<div class="sec-h"><b class="disp">${esc(s.t)}</b><a href="#/s/${s.id}">খুলুন</a></div>
        <div class="list">${C.organs.filter(o => o.s === s.id).map(o => item(o)).join('')}</div>`).join('<div style="height:8px"></div>')}</main>`;
    tabs('explore');
  }

  function system(id, grp) {
    const s = SYS[id]; if (!s) return go('#/');
    const all = C.organs.filter(o => o.s === id);
    const list = grp ? all.filter(o => o.g === grp) : all;
    const hero = { thorax: 'heart', abdomen: 'peritoneum', upper: 'humerus', lower: 'femur', embryo: 'embryo-w1' }[id];
    $app.innerHTML = `<main class="scr">
      <div class="banner"><img src="${thumb(hero)}" alt=""><a class="ibtn back" href="#/" aria-label="ফিরে যান">${svg('back', 20)}</a>
        <div class="cap"><small style="color:${s.stroke}">${esc(s.vol)}</small><b class="disp">${esc(s.t)}</b><span>${bn(all.length)}টা পেজ · স্ক্যান থেকে মাপা</span></div></div>
      ${s.groups.length ? `<div class="chips" role="tablist">${[['', 'সব'], ...s.groups].map(([g, l]) => `<a class="chip" role="tab" href="#/s/${id}${g ? '/' + g : ''}" aria-selected="${(grp || '') === g}">${l}</a>`).join('')}</div>` : ''}
      <div class="list">${list.map(o => item(o)).join('')}</div></main>`;
    tabs('explore');
  }

  function organ(id, mode) {
    const o = ORG[id]; if (!o) return go('#/');
    st.seen[id] = Date.now(); st.last = id; save();
    const back = SYS[o.s] ? `#/s/${o.s}` : '#/';
    $app.innerHTML = `<div class="organ">
      <div class="obar"><a class="ibtn" href="${back}" aria-label="ফিরে যান">${svg('back', 20)}</a>
        <span class="ttl"><b class="disp">${esc(o.t)}</b><span>${esc(SYS[o.s].t)}</span></span>
        <button class="ibtn ${st.saved[id] ? 'on' : ''}" id="sv" aria-pressed="${!!st.saved[id]}" aria-label="Save">${svg('saved', 20, st.saved[id] ? 'fill="currentColor"' : '')}</button></div>
      <iframe title="${esc(o.t)}-এর 3D মডেল" src="${id}/index.html?app=1&theme=${theme()}${mode ? '&mode=' + encodeURIComponent(mode) : ''}" allow="fullscreen"></iframe>
      <button class="done" id="dn" aria-pressed="${!!st.done[id]}">${st.done[id] ? '✓ পড়া শেষ' : 'পড়া শেষ'}</button></div>`;
    document.getElementById('sv').onclick = () => { st.saved[id] = !st.saved[id]; if (!st.saved[id]) delete st.saved[id]; save(); organ(id, mode); };
    document.getElementById('dn').onclick = e => { st.done[id] = !st.done[id]; if (!st.done[id]) delete st.done[id]; save(); e.currentTarget.setAttribute('aria-pressed', !!st.done[id]); e.currentTarget.textContent = st.done[id] ? '✓ পড়া শেষ' : 'পড়া শেষ'; };
    tabs(null);
  }

  function quiz() {
    const seen = C.organs.filter(o => st.seen[o.id]), rest = C.organs.filter(o => !st.seen[o.id]);
    $app.innerHTML = `<main class="scr"><b class="disp" style="font-size:26px">Viva অনুশীলন</b>
      <p class="note" style="margin:0">প্রতিটা organ-এর 3D মডেলে বিন্দু দেখিয়ে প্রশ্ন। যেটা খুলবেন, সরাসরি Quiz mode-এ খুলবে।</p>
      ${seen.length ? `<div class="sec-h"><b class="disp">যেগুলো পড়েছেন</b></div><div class="list">${seen.map(o => item(o, '/quiz')).join('')}</div>` : ''}
      <div class="sec-h"><b class="disp">${seen.length ? 'বাকিগুলো' : 'সব organ'}</b></div><div class="list">${rest.map(o => item(o, '/quiz')).join('')}</div></main>`;
    tabs('quiz');
  }

  function saved() {
    const L = C.organs.filter(o => st.saved[o.id]);
    $app.innerHTML = `<main class="scr"><b class="disp" style="font-size:26px">Saved</b>
      ${L.length ? `<div class="list">${L.map(o => item(o)).join('')}</div>` : `<p class="empty">এখনো কিছু save করেননি। Organ পেজের উপরের ডানের চিহ্নে চাপ দিলে এখানে জমা হবে।</p>`}</main>`;
    tabs('saved');
  }

  function settings() {
    const t = theme(), n = Object.keys(st.done).length;
    $app.innerHTML = `<main class="scr">
      <div class="row"><a class="ibtn" href="#/" aria-label="ফিরে যান">${svg('back', 20)}</a><b class="disp" style="font-size:24px">Settings</b></div>
      <b>রং</b>
      <div class="set">${[['dark', 'Dark (ডিফল্ট)', 'রাতে পড়তে আরাম'], ['light', 'Light', 'দিনের আলোয় পরিষ্কার']].map(([k, l, d]) =>
        `<button class="opt" data-th="${k}" aria-pressed="${t === k}"><span class="dot"></span><span style="display:flex;flex-direction:column"><b>${l}</b><span class="note">${d}</span></span></button>`).join('')}</div>
      <b>অগ্রগতি</b>
      <p class="note" style="margin:0">${bn(n)}টা পেজ পড়া শেষ, ${bn(Object.keys(st.seen).length)}টা খুলেছেন। সব এই ফোনেই জমা থাকে।</p>
      <button class="opt" id="reset"><span style="display:flex;flex-direction:column"><b>অগ্রগতি মুছুন</b><span class="note">পড়া, saved আর শেষ খোলা পেজ মুছে যাবে</span></span></button>
      <b>সূত্র</b>
      <p class="note" style="margin:0">3D মেশ: BodyParts3D (CC BY-SA 2.1 Japan), একজন প্রাপ্তবয়স্ক পুরুষের MRI। লেখা: A.K. Datta, Essentials of Human Anatomy, আর Langman's Medical Embryology, নিজের ভাষায়, পৃষ্ঠা নম্বরসহ। স্ক্যানে যা নেই তা স্কিম্যাটিক, প্রতিটা পেজে লেখা আছে। সব পেজ খসড়া; শিক্ষকের রিভিউ বাকি।</p></main>`;
    $app.querySelectorAll('[data-th]').forEach(b => b.onclick = () => {
      const k = b.dataset.th; if (k === 'light') document.documentElement.dataset.theme = 'light'; else delete document.documentElement.dataset.theme;
      try { localStorage.setItem('a3d.theme', k); } catch (e) {}
      document.querySelector('meta[name=theme-color]').content = k === 'light' ? '#f4f7f6' : '#0b1211'; settings();
    });
    document.getElementById('reset').onclick = () => { if (confirm('সব অগ্রগতি মুছে ফেলবেন?')) { st = { seen: {}, done: {}, saved: {}, last: null }; save(); settings(); } };
    tabs(null);
  }

  function go(h) { location.hash = h; }
  function route() {
    const p = (location.hash || '#/').slice(2).split('/');
    window.scrollTo(0, 0);
    if (p[0] === 's') return system(p[1], p[2]);
    if (p[0] === 'o') return organ(p[1], p[2]);
    if (p[0] === 'explore') return explore();
    if (p[0] === 'quiz') return quiz();
    if (p[0] === 'saved') return saved();
    if (p[0] === 'settings') return settings();
    home();
  }
  addEventListener('hashchange', route);
  if (document.documentElement.dataset.theme === 'light') document.querySelector('meta[name=theme-color]').content = '#f4f7f6';
  route();
  if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => {});
})();
