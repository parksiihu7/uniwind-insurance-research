// Shared shell: site-config (links, CA, trading flag, disclaimer), header/footer behaviour, toast, scroll reveals.
(function(){
  const C = window.UNIWIND_CONFIG; const $$ = (s, r=document) => [...r.querySelectorAll(s)];
  const UW = window.UW = { cfg:C, site:{ machineFun:C.MACHINE_FUN, buyUrl:null, x:null, telegram:null, ca:null, tradingOpen:false, disclaimer:C.DISCLAIMER }, ready:null };

  UW.fetchJSON = async (path, opts={}) => {
    const ctl = new AbortController(), timer = setTimeout(() => ctl.abort(), opts.timeout || 4000);
    try {
      const res = await fetch(C.apiBase + path, { ...opts, signal: ctl.signal, headers:{ Accept:'application/json', ...(opts.headers||{}) } });
      const ct = res.headers.get('content-type') || '';
      const body = ct.includes('json') ? await res.json().catch(() => null) : await res.text().catch(() => null);
      if (!res.ok) throw Object.assign(new Error('HTTP ' + res.status), { status:res.status, body, retryAfter:res.headers.get('retry-after') });
      return body;
    } finally { clearTimeout(timer); }
  };

  // Accept a few spellings so small contract differences do not break the page. Unknown values stay null (never invented).
  const pick = (o, ...keys) => { for (const k of keys){ const v = k.split('.').reduce((a,p) => a && a[p], o); if (v) return v; } return null; };
  const httpUrl = u => typeof u === 'string' && /^https?:\/\//i.test(u) ? u : null;
  function normalize(raw){
    const r = raw || {}, s = UW.site;
    const mf = httpUrl(pick(r, 'links.machineFun', 'links.machine_fun', 'machineFunUrl', 'machineFun'));
    if (mf) s.machineFun = mf;
    s.buyUrl = httpUrl(pick(r, 'links.buy', 'links.buyOnMachineFun', 'buyUrl'));
    const x = pick(r, 'links.x', 'links.twitter', 'xUrl'); s.x = httpUrl(x);
    s.telegram = httpUrl(pick(r, 'links.telegram', 'telegramUrl'));
    const ca = pick(r, 'contractAddress', 'ca', 'CA', 'token.contractAddress', 'links.ca');
    s.ca = typeof ca === 'string' && /^[A-Za-z0-9]{12,}$/.test(ca.trim()) ? ca.trim() : null;
    s.tradingOpen = r.tradingOpen === true || (r.flags && r.flags.tradingOpen === true); // explicit opt-in only
    const d = pick(r, 'disclaimer'); if (typeof d === 'string' && d.trim()) s.disclaimer = d.trim();
  }

  const truncate = ca => ca.length > 14 ? ca.slice(0,6) + '…' + ca.slice(-4) : ca;
  function toast(msg){
    let t = document.querySelector('.toast');
    if (!t){ t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role','status'); t.setAttribute('aria-live','polite'); document.body.appendChild(t); }
    t.textContent = msg; t.classList.add('on'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), 1800);
  }
  UW.toast = toast;
  async function copyText(text){
    try { await navigator.clipboard.writeText(text); return true; } catch(e){}
    const ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly',''); ta.style.cssText = 'position:fixed;opacity:0';
    document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand('copy'); } catch(e){} ta.remove(); return ok;
  }

  function apply(){
    const s = UW.site;
    $$('.js-disclaimer').forEach(el => el.textContent = s.disclaimer);
    $$('.js-market').forEach(a => {
      const open = s.tradingOpen;
      a.href = open ? (s.buyUrl || s.machineFun) : s.machineFun;
      a.firstElementChild ? (a.firstElementChild.textContent = open ? 'Buy on machine.fun' : 'View on machine.fun') : (a.textContent = open ? 'Buy on machine.fun' : 'View on machine.fun');
      a.classList.toggle('btn-primary', open); a.classList.toggle('btn-ghost', !open);
    });
    $$('.js-trade-pill').forEach(p => p.hidden = s.tradingOpen);
    $$('.js-x').forEach(a => { a.hidden = !s.x; if (s.x) a.href = s.x; });
    $$('.js-tg').forEach(a => { a.hidden = !s.telegram; if (s.telegram) a.href = s.telegram; });
    $$('.js-ca').forEach(b => { b.hidden = !s.ca; if (s.ca){ b.querySelector('.ca-val').textContent = truncate(s.ca); b.title = s.ca; } });
    $$('.js-ca-todo').forEach(el => el.hidden = !!s.ca);
    document.dispatchEvent(new CustomEvent('uw:config', { detail:s }));
  }

  document.addEventListener('click', async e => {
    const b = e.target.closest('.js-ca'); if (!b || !UW.site.ca) return;
    const ok = await copyText(UW.site.ca); toast(ok ? 'Copied' : 'Copy failed. Select the address and copy it manually.');
    if (ok){ b.classList.add('copied'); b.querySelector('.ca-label').textContent = 'Copied'; setTimeout(() => { b.classList.remove('copied'); b.querySelector('.ca-label').textContent = 'CA'; }, 1600); }
  });

  // Header: menu toggle, scrolled state
  const menuBtn = document.querySelector('.menu-btn'), menu = document.getElementById('site-menu');
  if (menuBtn && menu){
    const set = open => { menu.classList.toggle('open', open); menuBtn.setAttribute('aria-expanded', open); menuBtn.querySelector('span').textContent = open ? 'Close' : 'Menu'; };
    menuBtn.addEventListener('click', () => set(!menu.classList.contains('open')));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')){ set(false); menuBtn.focus(); } });
    menu.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  }
  const hdr = document.querySelector('.site-header');
  if (hdr){ const f = () => hdr.classList.toggle('scrolled', scrollY > 8); addEventListener('scroll', f, { passive:true }); f(); }

  // Scroll reveals. Content stays visible unless JS opts an element into .will-reveal.
  // Held until the homepage intro has finished. Failsafe: nothing stays faded past 1.5s.
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function inViewport(el){
    const r = el.getBoundingClientRect(), vh = innerHeight || document.documentElement.clientHeight;
    return r.bottom > 0 && r.top < vh - 40;
  }
  function showReveal(el){ el.classList.add('shown'); el.classList.remove('will-reveal'); }
  function startReveals(){
    const els = $$('.reveal');
    if (reduceMotion || !('IntersectionObserver' in window)){ els.forEach(showReveal); return; }
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting){ showReveal(e.target); io.unobserve(e.target); }
    }), { threshold:.12, rootMargin:'0px 0px -40px 0px' });
    els.forEach(el => {
      if (inViewport(el)) showReveal(el);
      else { el.classList.add('will-reveal'); io.observe(el); }
    });
    UW.observeReveals = io;
    setTimeout(() => { els.forEach(showReveal); io.disconnect(); }, 1500);
  }
  UW.reveal = el => {
    el.classList.add('reveal');
    if (reduceMotion || !UW.observeReveals){ showReveal(el); return; }
    if (inViewport(el)) showReveal(el);
    else { el.classList.add('will-reveal'); UW.observeReveals.observe(el); }
  };
  if (document.documentElement.classList.contains('uw-intro-lock')){
    let fired = false; const go = () => { if (!fired){ fired = true; startReveals(); } };
    document.addEventListener('uwintrodone', go); setTimeout(go, reduceMotion ? 900 : 1750); // start as the overlay begins to dissolve
  } else startReveals();

  // Site config. Mock mode never calls the API, so a static preview stays console-clean.
  UW.ready = (C.mock ? Promise.resolve(null) : UW.fetchJSON('/v1/site-config').catch(() => null)).then(raw => { normalize(raw); apply(); return UW.site; });
  UW.apply = apply;
})();
