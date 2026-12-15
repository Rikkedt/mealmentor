window.mmTerms = () => ({ en: '/en/terms/', es: '/es/terminos/' })[document.documentElement.lang] || '/vilkaar/';
window.mmPriv = () => ({ en: '/en/privacy/', es: '/es/privacidad/' })[document.documentElement.lang] || '/privatliv/';
/* Sprog: vælg /, /en/ eller /es/ ud fra valg eller telefonens sprog */
(function(){try{if(location.protocol==='file:')return;const p=location.pathname,m=p.match(/^\/(en|es)(\/|$)/),on=m?m[1]:'da';
  if(!/^\/(index\.html)?$|^\/(en|es)(\/(index\.html)?)?$/.test(p))return;
  let l=localStorage.getItem('mm-lang');if(!l){const n=(navigator.language||'da').toLowerCase();l=n.startsWith('da')?'da':n.startsWith('es')?'es':'en';}
  if(l!==on)location.replace((l==='da'?'/':'/'+l+'/')+location.search+location.hash);}catch(e){}})();
function daErr(e){const m=(e&&e.message)||'';let t;
  if((t=m.match(/after (\d+) seconds?/i)))return 'Espera '+t[1]+' segundos e inténtalo de nuevo.';
  if(/rate limit|too many/i.test(m))return 'Se han enviado demasiados correos ahora mismo. Inténtalo de nuevo en un momento.';
  if(/invalid.*email|email.*invalid|valid email/i.test(m))return 'Comprueba que el correo esté bien escrito.';
  if(/fetch|network/i.test(m))return 'Sin conexión. Revisa tu internet e inténtalo de nuevo.';
  return 'No se pudo enviar el correo. Inténtalo de nuevo en un momento.';}
/* Meal Mentor – kobler appen til Supabase (login + data) og /api/ai (Claude).
   Giver appen samme interface som prototypen: claude.use('sample'|'db'|'user'). */
(function () {
  let sb = null, session = null, sbUrl = '', sbAnon = '';
  const ready = (async () => {
    /* Hent opsætningen. Mislykkes det (fx netværket er ikke helt vågent, når skærmen tændes igen), prøver vi igen og bruger ellers den gemte – så login-sessionen altid kan læses fra telefonen. */
    let c = null;
    for (let i = 0; i < 3 && !c; i++) { try { const r = await fetch('/api/config', { cache: 'no-store' }); if (r.ok) c = await r.json(); } catch (e) {} if (!c) await new Promise(r => setTimeout(r, 700 * (i + 1))); }
    if (c && c.url) { try { localStorage.setItem('mm-cfg', JSON.stringify({ url: c.url, anon: c.anon })); } catch (e) {} }
    else { try { c = JSON.parse(localStorage.getItem('mm-cfg') || 'null'); } catch (e) {} }
    if (!c || !c.url) throw new Error('config');
    sbUrl = c.url; sbAnon = c.anon;
    sb = supabase.createClient(c.url, c.anon, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: 'implicit' } });
    session = (await sb.auth.getSession()).data.session;
    try { const L = ['en', 'es'].includes(document.documentElement.lang) ? document.documentElement.lang : 'da'; if (session && (session.user.user_metadata || {}).lang !== L) sb.auth.updateUser({ data: { lang: L } }); } catch (e) {}
    if (/[?&](code|error)=/.test(location.search) || /access_token=|error_description=/.test(location.hash)) history.replaceState(null, '', location.pathname + '#vejleder');
    sb.auth.onAuthStateChange((ev, s) => {
      const had = !!session; session = s;
      if ((ev === 'SIGNED_IN' && !had) || ev === 'SIGNED_OUT') location.reload();
    });
  })();
  const fresh = async () => { await ready; session = (await sb.auth.getSession()).data.session; return session; };

  /* ---------- login ---------- */
  function emailDialog(note) {
    const d = document.createElement('dialog');
    d.className = 'mm-login';
    d.innerHTML = `<form method="dialog"><b>Iniciar sesión con correo</b><p class="mm-lead">${note ? note + ' ' : ''}Te enviaremos un código por correo.</p>
      <input class="mm-email" type="email" required placeholder="tu@correo.com" autocomplete="email">
      <input class="mm-code" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="10" placeholder="Código del correo" hidden>
      <div class="mm-row"><button value="cancel" formnovalidate class="ghost">Cancelar</button><button class="go mm-go" value="ok">Enviar código</button></div><p class="mm-msg"></p></form>`;
    document.body.append(d);
    const f = d.querySelector('form'), inp = d.querySelector('.mm-email'), code = d.querySelector('.mm-code'), msg = d.querySelector('.mm-msg'), go = d.querySelector('.mm-go'), lead = d.querySelector('.mm-lead');
    let sent = false;
    f.onsubmit = async e => {
      if (e.submitter && e.submitter.value === 'cancel') { d.close(); return; }
      e.preventDefault();
      if (inp.value.trim().toLowerCase() === 'appreview@mealmentorai.com') {
        if (code.hidden || !code.value) { sent = true; inp.readOnly = true; code.hidden = false; code.required = true; go.textContent = 'Iniciar sesión'; lead.textContent = 'Skriv koden til testkontoen.'; msg.textContent = ''; code.focus(); return; }
        msg.textContent = 'Iniciando sesión …';
        const r = await sb.auth.signInWithPassword({ email: 'appreview@mealmentorai.com', password: code.value.trim() });
        msg.textContent = r.error ? 'Koden passer ikke.' : 'Has iniciado sesión.';
        return;
      }
      if (!sent && !(code.value && !code.hidden)) {
        msg.textContent = 'Enviando …';
        const { error } = await sb.auth.signInWithOtp({ email: inp.value.trim(), options: { emailRedirectTo: location.origin + ({ en: '/en/', es: '/es/' }[document.documentElement.lang] || '/'), data: { lang: ['en', 'es'].includes(document.documentElement.lang) ? document.documentElement.lang : 'da' } } });
        if (error) {
          const w = ((error.message || '').match(/after (\d+) seconds?/i) || [])[1];
          if (w) {
            let n = +w; go.disabled = true;
            const tick = () => { if (code.value) { clearInterval(t); go.disabled = false; go.textContent = 'Iniciar sesión'; msg.textContent = ''; return; } if (n <= 0) { clearInterval(t); go.disabled = false; go.textContent = 'Enviar código'; msg.textContent = 'Ya puedes enviar un código nuevo.'; return; }
              go.textContent = `Espera ${n} s`; msg.textContent = `Se acaba de enviar un código. Revisa tu correo, o espera ${n} segundos y envía uno nuevo.`; n--; };
            const t = setInterval(tick, 1000); tick();
            code.hidden = false; code.placeholder = 'Código del correo'; code.oninput = () => { if (code.value) { go.disabled = false; go.textContent = 'Iniciar sesión'; } };
            return;
          }
          msg.textContent = daErr(error); return;
        }
        sent = true; inp.readOnly = true; code.hidden = false; code.required = true; go.textContent = 'Iniciar sesión';
        lead.textContent = 'Escribe aquí el código del correo. Llegará en un momento.'; msg.textContent = ''; code.focus();
      } else {
        const t = code.value.replace(/\D/g, '');
        if (t.length < 6) { msg.textContent = 'El código tiene 6 dígitos.'; return; }
        msg.textContent = 'Iniciando sesión …';
        let r = await sb.auth.verifyOtp({ email: inp.value.trim(), token: t, type: 'email' });
        if (r.error) r = await sb.auth.verifyOtp({ email: inp.value.trim(), token: t, type: 'signup' });
        msg.textContent = r.error ? 'El código no coincide o ha caducado. Revisa el correo e inténtalo de nuevo.' : 'Has iniciado sesión.';
      }
    };
    d.addEventListener('close', () => d.remove());
    d.showModal(); inp.focus();
  }
  let cfg = null;
  const providers = async () => {
    if (!cfg) { try { cfg = await fetch(`${sbUrl}/auth/v1/settings`, { headers: { apikey: sbAnon } }).then(r => r.json()); } catch (e) { cfg = {}; } }
    return (cfg && cfg.external) || {};
  };
  async function login(provider) {
    await ready;
    if (!provider || provider === 'email') return emailDialog();
    const on = await providers();
    if (!on[provider]) return emailDialog(`Iniciar sesión con ${provider === 'apple' ? 'Apple' : 'Google'} llegará pronto. Mientras tanto, inicia sesión con tu correo.`);
    // I Android-appen åbner web-login (Google/Apple) Chrome i stedet for appen, så her logger man ind med e-mail-kode.
    if (androidApp) {
      if (provider === 'google' && androidNative && plug('Browser')) {
        try { return await googleNative(); } catch (e) { return emailDialog('El inicio de sesión con Google no ha funcionado. Inicia sesión con tu correo.'); }
      }
      return emailDialog(`Iniciar sesión con ${provider === 'apple' ? 'Apple' : 'Google'} llegará pronto. Mientras tanto, inicia sesión con tu correo.`);
    }
    if (iosApp) {
      // I iPhone-appen bruges altid Apples eget login på telefonen – aldrig web-login (det kræver en web-opsætning hos Apple).
      try { if (provider === 'apple') return await appleNative(); if (provider === 'google' && plug('Browser')) return await googleNative(); }
      catch (e) {
        const msg = String((e && (e.message || e.code || e.errorMessage)) || e || '');
        if (/cancel|1001/i.test(msg)) return;
        console.warn('Login fejlede', provider, msg);
        emailDialog(`Iniciar sesión con ${provider === 'apple' ? 'Apple' : 'Google'} no ha funcionado ahora mismo${msg ? ' (' + msg.slice(0, 80) + ')' : ''}. Inicia sesión con tu correo.`);
        return;
      }
    }
    const { error } = await sb.auth.signInWithOAuth({ provider, options: { redirectTo: location.origin } });
    if (error) emailDialog('No ha funcionado. Inicia sesión con tu correo.');
  }

  /* ---------- login i iPhone-appen ---------- */
  const cap = window.Capacitor, iosApp = !!(cap && cap.isNativePlatform && cap.isNativePlatform() && cap.getPlatform && cap.getPlatform() === 'ios');
  const androidApp = !!(cap && cap.isNativePlatform && cap.isNativePlatform() && cap.getPlatform && cap.getPlatform() === 'android') || (/Android/.test(navigator.userAgent) && /; wv\)/.test(navigator.userAgent));
  const androidNative = !!(cap && cap.isNativePlatform && cap.isNativePlatform() && cap.getPlatform && cap.getPlatform() === 'android');
  const plug = n => { try { if (!(iosApp || androidNative) || !(cap.isPluginAvailable && cap.isPluginAvailable(n))) return null; return (cap.Plugins && cap.Plugins[n]) || (cap.registerPlugin && cap.registerPlugin(n)) || null; } catch (e) { return null; } };
  // Fjern iOS' grå bjælke (pil op/ned + flueben) over tastaturet.
  try { const kb = plug('Keyboard'); if (kb) { kb.setAccessoryBarVisible({ isVisible: false }).catch(() => {}); } } catch (e) {}
  const APP_CB = 'dk.sableandmons.mealmentor://auth';
  async function appleNative() {
    const raw = Array.from(crypto.getRandomValues(new Uint8Array(16)), b => b.toString(16).padStart(2, '0')).join('');
    const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(raw))), b => b.toString(16).padStart(2, '0')).join('');
    const apple = (cap.Plugins && cap.Plugins.SignInWithApple) || (cap.registerPlugin && cap.registerPlugin('SignInWithApple'));
    if (!apple) throw new Error('El inicio de sesión con Apple no está disponible en esta versión de la app');
    const r = await apple.authorize({ clientId: 'dk.sableandmons.mealmentor', redirectURI: location.origin, scopes: 'email name', nonce: hash });
    const tok = r && r.response && r.response.identityToken;
    if (!tok) throw new Error('no token');
    const { error } = await sb.auth.signInWithIdToken({ provider: 'apple', token: tok, nonce: raw });
    if (error) throw error;
    const g = r.response.givenName, f = r.response.familyName;
    if (g || f) { try { await sb.auth.updateUser({ data: { full_name: [g, f].filter(Boolean).join(' ') } }); } catch (e) {} }
  }
  async function googleNative() {
    // Android: Chrome åbner ikke altid appens eget link efter en omdirigering, så vi går via en lille side, der sender brugeren tilbage til appen.
    const { data, error } = await sb.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: androidNative ? 'https://mealmentorai.com/app-login/' : APP_CB, skipBrowserRedirect: true } });
    if (error || !data || !data.url) throw error || new Error('no url');
    await plug('Browser').open({ url: data.url, presentationStyle: 'popover' });
  }
  if ((iosApp || androidNative) && plug('App')) ready.then(() => plug('App').addListener('appUrlOpen', async ({ url }) => {
    if (!url || url.indexOf(APP_CB) !== 0) return;
    try { plug('Browser') && await plug('Browser').close(); } catch (e) {}
    const q = new URLSearchParams((url.split('#')[1] || '') + '&' + ((url.split('?')[1] || '').split('#')[0]));
    if (q.get('access_token') && q.get('refresh_token')) { const { error } = await sb.auth.setSession({ access_token: q.get('access_token'), refresh_token: q.get('refresh_token') }); if (!error) return; }
    else if (q.get('code')) { const { error } = await sb.auth.exchangeCodeForSession(q.get('code')); if (!error) return; }
    emailDialog('El inicio de sesión con Google no ha funcionado. Inicia sesión con tu correo.');
  }));

  /* ---------- push ---------- */
  const isIOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const pushOK = () => 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
  const swReg = () => navigator.serviceWorker.register('/sw.js').then(() => navigator.serviceWorker.ready);
  const authH = async () => { const s = await fresh(); if (!s) throw Object.assign(new Error('login'), { code: 'login' }); return { authorization: 'Bearer ' + s.access_token, 'content-type': 'application/json' }; };
  let lastPlan = '';
  /* ---------- påmindelser i appen (iPhone/Android): telefonen sender dem selv efter et skema, uden server ---------- */
  const capN = window.Capacitor, LN = capN && capN.isNativePlatform && capN.isNativePlatform() && capN.isPluginAvailable && capN.isPluginAvailable('LocalNotifications') && capN.Plugins.LocalNotifications;
  const LNK = 'mm-lpush';
  const lnLang = (document.documentElement.lang || 'da').slice(0, 2);
  const LN_TXT = {
    da: { sleep: ['¿Qué tal has dormido?', 'Log nattens søvn med to tryk.'], meal: ['Tid til at spise?', 'Tag et billede af maden, så holder mentoren styr på dagen.'], snack: ['Et lille mellemmåltid?', 'Et lille måltid nu gør aftenen lettere.'], pause: ['Spisepausen starter snart', 'Spis det sidste nu, hvis du er sulten. Derefter kun vand og te.'], checkin: ['¿Qué tal ha ido el día?', 'Tag aftenens check-in. Det tager 10 sekunder.'], work: ['¿10 minutos de entrenamiento?', 'Un programa corto ahora te da mejor sueño esta noche.'], weight: ['Tid til at veje dig?', 'Log vægten, så kan mentoren se ugen.'], dose: ['Husk din dosis', 'Log den i appen, når du har taget den.'], test: ['Meal Mentor AI', 'Sådan ser dine påmindelser ud.'] },
    en: { sleep: ['How did you sleep?', 'Log last night\'s sleep in two taps.'], meal: ['Time to eat?', 'Snap your meal so your mentor can follow your day.'], snack: ['A small snack?', 'A small meal now makes the evening easier.'], pause: ['Your eating pause starts soon', 'Eat the last bit now if you are hungry. After that only water and tea.'], checkin: ['How did today go?', 'Do the evening check-in. It takes 10 seconds.'], work: ['10 minutes of exercise?', 'A short workout now means better sleep tonight.'], weight: ['Time to weigh in?', 'Log your weight so your mentor can see the week.'], dose: ['Remember your dose', 'Log it in the app once you have taken it.'], test: ['Meal Mentor AI', 'This is how your reminders look.'] },
    es: { sleep: ['¿Cómo has dormido?', 'Registra el sueño de anoche en dos toques.'], meal: ['¿Hora de comer?', 'Haz una foto de tu comida para que tu mentor siga tu día.'], snack: ['¿Un pequeño tentempié?', 'Comer algo ahora hace la noche más fácil.'], pause: ['Tu pausa de comida empieza pronto', 'Come lo último ahora si tienes hambre. Después solo agua y té.'], checkin: ['¿Qué tal ha ido el día?', 'Haz el check-in de la noche. Son 10 segundos.'], work: ['¿10 minutos de ejercicio?', 'Un entrenamiento corto ahora te ayuda a dormir mejor.'], weight: ['¿Hora de pesarte?', 'Registra tu peso para que tu mentor vea la semana.'], dose: ['Recuerda tu dosis', 'Regístrala en la app cuando la hayas tomado.'], test: ['Meal Mentor AI', 'Así se ven tus recordatorios.'] }
  }[lnLang] || null;
  const lnTxt = k => (LN_TXT || {})[k] || (LN_TXT || {}).meal;
  const lnAt = (dayOffset, h) => { const d = new Date(); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() + dayOffset); d.setMinutes(Math.round(h * 60)); return d; };
  const lnOn = () => { try { return localStorage.getItem(LNK) === '1'; } catch (e) { return false; } };
  async function lnCancelAll() { try { const p = await LN.getPending(); if (p && p.notifications && p.notifications.length) await LN.cancel({ notifications: p.notifications.map(n => ({ id: n.id })) }); } catch (e) {} }
  async function lnSchedule(plan) {
    await lnCancelAll();
    const now = Date.now() + 60e3, list = [];
    /* i dag: dagens plan med mentorens egne tekster */
    (plan || []).forEach((p, i) => { const at = lnAt(0, p.h); if (at.getTime() > now) list.push({ id: 1000 + i, title: p.title, body: p.body, schedule: { at, allowWhileIdle: true }, extra: { key: p.key } }); });
    /* de næste 6 dage: faste tider ud fra dine indstillinger, så beskederne kommer, selv om appen ikke åbnes */
    const std = (window.mmPushStd && window.mmPushStd()) || [];
    for (let d = 1; d <= 6; d++) std.forEach((p, i) => { if (p.days && !p.days.includes(lnAt(d, 0).getDay())) return; const [title, body] = p.title ? [p.title, p.body || ''] : lnTxt(p.key); list.push({ id: 1000 + d * 50 + i, title, body, schedule: { at: lnAt(d, p.h), allowWhileIdle: true }, extra: { key: p.key } }); });
    if (list.length) await LN.schedule({ notifications: list.slice(0, 60) });
  }
  if (LN) { try { LN.addListener('localNotificationActionPerformed', a => { const k = a && a.notification && a.notification.extra && a.notification.extra.key; if (k === 'work') location.hash = '#traening'; else if (k === 'checkin' || k === 'sleep') location.hash = '#vejleder'; }); } catch (e) {} }
  const lnPush = {
    async state() { try { const p = await LN.checkPermissions(); if (p.display === 'denied') return 'denied'; return p.display === 'granted' && lnOn() ? 'on' : 'off'; } catch (e) { return 'off'; } },
    async enable(plan) { const p = await LN.requestPermissions(); if (p.display !== 'granted') throw Object.assign(new Error('denied'), { code: 'denied' }); try { localStorage.setItem(LNK, '1'); } catch (e) {} lastPlan = ''; await lnSchedule(plan); },
    async disable() { try { localStorage.removeItem(LNK); } catch (e) {} await lnCancelAll(); },
    async sync(plan) { if (!lnOn()) return; const sig = JSON.stringify([plan, new Date().toLocaleDateString('sv-SE'), window.mmPushStd && window.mmPushStd()]); if (sig === lastPlan) return; lastPlan = sig; await lnSchedule(plan); },
    async test() { const [title, body] = lnTxt('test'); await LN.schedule({ notifications: [{ id: 999, title, body, schedule: { at: new Date(Date.now() + 5000), allowWhileIdle: true } }] }); return true; }
  };
  const mmPush = LN ? lnPush : {
    async state() {
      if (window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform()) return 'native-soon';
      if (!pushOK()) return isIOS && !standalone ? 'ios-browser' : 'unsupported';
      if (Notification.permission === 'denied') return 'denied';
      const r = await navigator.serviceWorker.getRegistration('/'); const sub = r && await r.pushManager.getSubscription();
      return sub ? 'on' : 'off';
    },
    async enable(plan) {
      if (!pushOK()) throw Object.assign(new Error('unsupported'), { code: isIOS && !standalone ? 'ios-browser' : 'unsupported' });
      const p = await Notification.requestPermission(); if (p !== 'granted') throw Object.assign(new Error('denied'), { code: 'denied' });
      const reg = await swReg();
      const { key } = await fetch('/api/push/key').then(r => r.json());
      const raw = Uint8Array.from(atob(key.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((key.length + 3) % 4)), c => c.charCodeAt(0));
      const sub = (await reg.pushManager.getSubscription()) || await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: raw });
      lastPlan = '';
      await mmPush.sync(plan, sub, true);
    },
    async disable() {
      const r = await navigator.serviceWorker.getRegistration('/'); const sub = r && await r.pushManager.getSubscription();
      if (sub) { try { await fetch('/api/push/off', { method: 'POST', headers: await authH(), body: JSON.stringify({ endpoint: sub.endpoint }) }); } catch (e) {} await sub.unsubscribe(); }
    },
    async sync(plan, sub, force) {
      if (!pushOK()) return;
      if (!sub) { const r = await navigator.serviceWorker.getRegistration('/'); sub = r && await r.pushManager.getSubscription(); }
      if (!sub) return;
      const date = new Date().toLocaleDateString('sv-SE');
      const body = JSON.stringify({ sub: sub.toJSON(), plan, date, tz: Intl.DateTimeFormat().resolvedOptions().timeZone });
      const sig = JSON.stringify([plan, date]);
      if (!force && sig === lastPlan) return; lastPlan = sig;
      const r = await fetch('/api/push/sync', { method: 'POST', headers: await authH(), body });
      if (!r.ok) { lastPlan = ''; throw new Error('sync'); }
    },
    async test() { const r = await fetch('/api/push/test', { method: 'POST', headers: await authH() }); return r.ok; }
  };
  window.mmPush = mmPush;
  if ('serviceWorker' in navigator) navigator.serviceWorker.getRegistration('/').then(r => { if (r) r.update(); }).catch(() => {});
  window.mmAuth = { ready, login, logout: async () => { await ready; await sb.auth.signOut(); },
    canApple: () => !!(window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.SignInWithApple),
    deleteAccount: async () => { await ready; const { error } = await sb.rpc('delete_my_account'); if (error) throw error; try { await sb.auth.signOut({ scope: 'local' }); } catch (e) {} }, user: () => session && session.user, refresh: async () => { await ready; try { const { data } = await sb.auth.refreshSession(); if (data && data.session) session = data.session; } catch (e) {} } };

  /* ---------- data ---------- */
  const col = {
    async get() {
      const s = await fresh(); if (!s) throw Object.assign(new Error('login'), { code: 'login' });
      const { data, error } = await sb.from('docs').select('id,body');
      if (error) throw error;
      return { docs: data.map(r => ({ id: r.id, data: () => r.body })) };
    },
    doc(id) {
      return {
        async set(body) { const s = await fresh(); const { error } = await sb.from('docs').upsert({ user_id: s.user.id, id, body, updated_at: new Date().toISOString() }); if (error) throw error; },
        async delete() { const s = await fresh(); const { error } = await sb.from('docs').delete().eq('user_id', s.user.id).eq('id', id); if (error) throw error; }
      };
    },
    onSnapshot(cb) {
      const run = async () => { try { const sn = await col.get(); cb({ ...sn, metadata: { hasPendingWrites: false, fromCache: false } }); } catch (e) {} };
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') run(); });
      const t = setInterval(run, 60000);
      return () => clearInterval(t);
    }
  };
  const db = { collection: () => col };
  const user = {
    async id() { const s = await fresh(); return s ? s.user.id : null; },
    async me() { const s = await fresh(); const u = s && s.user; return u ? { name: (u.user_metadata && (u.user_metadata.full_name || u.user_metadata.name)) || u.email || '' } : null; }
  };

  /* ---------- AI ---------- */
  const toB64 = b => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res({ type: b.type || 'image/jpeg', data: String(r.result).split(',')[1] }); r.onerror = rej; r.readAsDataURL(b); });
  async function call(input, o = {}) {
    const s = await fresh();
    if (!s) throw Object.assign(new Error('login'), { code: 'login' });
    const images = await Promise.all((o.images || []).map(toB64));
    // Sprog: instruktionerne er skrevet på dansk, så AI'en svarer på dansk, medmindre vi beder om andet (Rikke, 7. dec. 2026)
    const LG = { en: 'Always answer in English (the instructions above are in Danish, but the user reads English).', es: 'Responde siempre en español (las instrucciones de arriba están en danés, pero el usuario lee español).' }[document.documentElement.lang];
    if (LG) { if (typeof input === 'string') input = input + '\n\n' + LG; else if (Array.isArray(input) && input.length) { const last = input[input.length - 1]; if (last && last.role === 'user') { input = input.slice(); input[input.length - 1] = { ...last, content: typeof last.content === 'string' ? last.content + '\n\n' + LG : Array.isArray(last.content) ? [...last.content, { type: 'text', text: LG }] : last.content }; } } }
    const body = { tier: o.modelTier || 'quick', images, json: !!o.json, system: o.system || undefined, ...(typeof input === 'string' ? { prompt: input } : { messages: input }) };
    const r = await fetch('/api/ai', { method: 'POST', headers: { 'content-type': 'application/json', authorization: 'Bearer ' + s.access_token }, body: JSON.stringify(body), signal: o.signal });
    if (r.status === 429) { const t = await r.text().catch(() => ''); throw Object.assign(new Error('rate'), { code: t === 'limit' ? 'daily_limit' : t === 'photo_limit' ? 'photo_limit' : 'rate_limited' }); }
    if (r.status === 401) throw Object.assign(new Error('login'), { code: 'login' });
    if (!r.ok) throw new Error('ai ' + r.status);
    const rd = r.body.getReader(), dec = new TextDecoder(); let buf = '', text = '';
    for (;;) {
      const { done, value } = await rd.read(); if (done) break;
      buf += dec.decode(value, { stream: true });
      let i; while ((i = buf.indexOf('\n')) >= 0) {
        const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
        if (!line.startsWith('data:')) continue;
        try { const ev = JSON.parse(line.slice(5)); if (ev.type === 'content_block_delta' && ev.delta && ev.delta.type === 'text_delta') { text += ev.delta.text; if (o.onText) o.onText({ text }); } else if (ev.type === 'error') throw new Error(ev.error && ev.error.message); } catch (e) { if (e.message && !/JSON/.test(e.message)) throw e; }
      }
    }
    return { text };
  }
  const sample = (input, o) => call(input, o);
  sample.json = async (input, o = {}) => {
    const r = await call(String(input) + '\n\nResponde SOLO con JSON válido, sin explicaciones ni markdown.', { ...o, json: true, onText: null });
    const m = r.text.match(/[\[{][\s\S]*[\]}]/);
    return JSON.parse(m ? m[0] : r.text);
  };

  window.claude = { use: async name => { await ready.catch(() => {}); return name === 'sample' ? sample : name === 'db' ? db : name === 'user' ? user : null; } };
})();

/* Auto-opdatering: tjek om der er en ny version, når appen kommer frem igen */
(function () {
  const mine = () => (document.querySelector('meta[name="mm-version"]') || {}).content;
  let busy = false;
  async function check() {
    if (busy || document.hidden || !mine()) return; busy = true;
    try {
      const v = (await fetch('/version.txt?t=' + Date.now(), { cache: 'no-store' }).then(r => r.ok ? r.text() : '')).trim();
      const open = document.querySelector('dialog[open], .sheet:not([hidden])');
      if (v && v !== mine() && !open) location.reload();
    } catch (e) {} busy = false;
  }
  document.addEventListener('visibilitychange', check);
  window.addEventListener('focus', check);
  setTimeout(check, 3000); setInterval(check, 5 * 60 * 1000);
})();

/* Abonnement: 49 kr./md. i Danmark, 8 USD/md. i udlandet, via RevenueCat.
   - iPhone og Android: RevenueCat-pluginet (App Store / Google Play). Ældre app-builds uden pluginet bruger stadig Apple direkte.
   - Web: RevenueCat Web Billing (kort, Apple Pay, Google Pay). Slås til, når RC_WEB_PUBLIC_KEY er sat i Cloudflare.
   Brugerens Supabase-id er RevenueCats app_user_id, så ét abonnement gælder overalt. */
(function () {
  const cap = window.Capacitor, native = !!(cap && cap.isNativePlatform && cap.isNativePlatform());
  const platform = native && cap.getPlatform ? cap.getPlatform() : 'web';
  const EN = document.documentElement.lang === 'en';
  const T = (da, en) => EN ? en : da;
  const PRODUCT = 'mealmentor_monthly', ENTITLEMENT = 'premium';
  const CK = 'mm-sub-until';
  const cachedOk = () => { try { return +localStorage.getItem(CK) > Date.now(); } catch (e) { return false; } };
  const remember = until => { try { if (until) localStorage.setItem(CK, String(until)); else localStorage.removeItem(CK); } catch (e) {} };
  const cfgP = (async () => {
    for (let i = 0; i < 3; i++) { try { const r = await fetch('/api/config', { cache: 'no-store' }); if (r.ok) { const c = await r.json(); try { localStorage.setItem('mm-cfg-rc', JSON.stringify(c.rc || {})); } catch (e) {} return c; } } catch (e) {} await new Promise(r => setTimeout(r, 700 * (i + 1))); }
    try { return { rc: JSON.parse(localStorage.getItem('mm-cfg-rc') || '{}') }; } catch (e) { return {}; }
  })();

  /* ---- udbyder: iPhone/Android via RevenueCat ---- */
  function rcNative(key) {
    /* Appen henter siden fra serveren, så pluginet findes kun som window.Capacitor.Plugins.Purchases (registerPlugin findes ikke her). */
    const P = (cap.Plugins && cap.Plugins.Purchases) || (cap.registerPlugin && cap.registerPlugin('Purchases'));
    if (!P) throw new Error('Purchases plugin missing');
    let ready = null, pkg = null, info = null, plans = [];
    const init = () => ready || (ready = (async () => {
      const u = window.mmAuth.user();
      await P.configure({ apiKey: key, appUserID: u.id });
    })());
    const read = ci => {
      info = ci;
      const e = ci && ci.entitlements && ci.entitlements.active && ci.entitlements.active[ENTITLEMENT];
      const until = e ? (e.expirationDate ? Date.parse(e.expirationDate) : Date.now() + 3600e3) : 0;
      remember(until); return !!e;
    };
    return {
      store: platform === 'android' ? 'google' : 'apple',
      async active() { try { await init(); return read((await P.getCustomerInfo()).customerInfo); } catch (e) { return cachedOk(); } },
      async offer() {
        try {
          await init();
          const o = await P.getOfferings(), off = o.current || (o.all && o.all.default);
          const all = (off && off.availablePackages) || [];
          const m = all.find(x => x.packageType === 'MONTHLY') || all[0] || null, y = all.find(x => x.packageType === 'ANNUAL') || null;
          const tr = x => !!(x.product.introPrice || (x.product.defaultOption && x.product.defaultOption.freePhase));
          plans = [m && { id: 'month', price: m.product.priceString, trial: tr(m), pkg: m }, y && { id: 'year', price: y.product.priceString, trial: tr(y), pkg: y, perMonth: y.product.pricePerMonthString || '' }].filter(Boolean);
          pkg = m;
        } catch (e) { pkg = null; plans = []; }
        return pkg && { price: pkg.product.priceString, trial: plans[0].trial, plans };
      },
      async buy(planId) { await init(); const pl = plans.find(x => x.id === planId) || plans[0]; const r = await P.purchasePackage({ aPackage: pl ? pl.pkg : pkg }); return read(r.customerInfo); },
      async restore() { await init(); return read((await P.restorePurchases()).customerInfo); },
      manage() { const u = info && info.managementURL; if (u) window.open(u, '_blank'); }
    };
  }

  /* ---- udbyder: web via RevenueCat Web Billing ---- */
  function rcWeb(key) {
    let rc = null, pkg = null, info = null;
    const loadScript = src => new Promise((ok, bad) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = () => bad(new Error('rc')); document.head.append(s); });
    const init = async () => {
      if (rc) return rc;
      if (!window.Purchases) await loadScript('/vendor/purchases-1.72.0.umd.js');
      const u = window.mmAuth.user();
      rc = window.Purchases.Purchases.configure({ apiKey: key, appUserId: u.id });
      return rc;
    };
    const currency = () => { let tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {} return (tz === 'Europe/Copenhagen' || /^da\b/i.test(navigator.language || '')) ? 'DKK' : 'USD'; };
    const read = ci => {
      info = ci;
      const e = ci && ci.entitlements && ci.entitlements.active && ci.entitlements.active[ENTITLEMENT];
      const until = e ? (e.expirationDate ? Date.parse(e.expirationDate) : Date.now() + 3600e3) : 0;
      remember(until); return !!e;
    };
    return {
      store: 'web',
      async active() { try { return read(await (await init()).getCustomerInfo()); } catch (e) { return cachedOk(); } },
      async offer() {
        try {
          const o = await (await init()).getOfferings({ currency: currency() }), off = o.current || (o.all && o.all.default);
          pkg = off && (off.availablePackages || []).find(x => x.identifier === '$rc_monthly') || (off && (off.availablePackages || [])[0]) || null;
        } catch (e) { pkg = null; }
        const p = pkg && (pkg.webBillingProduct || pkg.rcBillingProduct);
        return pkg && { price: (p && p.currentPrice && p.currentPrice.formattedPrice) || '', trial: false };
      },
      async buy() {
        const u = window.mmAuth.user();
        try { await (await init()).purchase({ rcPackage: pkg, customerEmail: u && u.email, selectedLocale: EN ? 'en' : 'da', defaultLocale: EN ? 'en' : 'da' }); }
        catch (e) { if (e && (e.errorCode === 1 || /cancel/i.test(String(e.name) + String(e.message)))) return false; throw e; }
        return this.active();
      },
      async restore() { return this.active(); },
      manage() { const u = info && info.managementURL; if (u) window.open(u, '_blank'); }
    };
  }

  /* ---- udbyder: ældre iPhone-builds (Apple direkte) ---- */
  function appleLegacy() {
    const P = (cap.Plugins && cap.Plugins.NativePurchases) || (cap.registerPlugin && cap.registerPlugin('NativePurchases'));
    let product = null;
    return {
      store: 'apple',
      async active() {
        try {
          const r = await P.getPurchases({ productType: 'subs', onlyCurrentEntitlements: true });
          const now = Date.now();
          const t = (r.purchases || []).filter(p => p.productIdentifier === PRODUCT && (p.isActive || (p.expirationDate && Date.parse(p.expirationDate) > now)));
          const until = t.reduce((m, p) => Math.max(m, p.expirationDate ? Date.parse(p.expirationDate) : now + 3600e3), 0);
          if (!until && cachedOk()) return true; /* nyt køb, som Apple endnu ikke viser i listen */
          remember(until); return !!until;
        } catch (e) { return cachedOk(); }
      },
      async offer() {
        try { const r = await P.getProducts({ productIdentifiers: [PRODUCT], productType: 'subs' }); product = (r.products || [])[0] || null; } catch (e) {}
        return product && { price: product.priceString, trial: !!(product.introductoryPrice && product.introEligibility === 2) };
      },
      async buy() {
        const u = window.mmAuth && window.mmAuth.user();
        const t = await P.purchaseProduct({ productIdentifier: PRODUCT, productType: 'subs', quantity: 1, ...(u ? { appAccountToken: u.id } : {}) });
        /* Apple har gennemført købet og givet en transaktion: brug den med det samme. getPurchases kan være et øjeblik om at vise et nyt køb (især prøveperioden). */
        if (t && t.transactionId && (!t.productIdentifier || t.productIdentifier === PRODUCT)) {
          const exp = t.expirationDate ? Date.parse(t.expirationDate) : 0;
          remember(exp > Date.now() ? exp : Date.now() + 24 * 3600e3); return true;
        }
        for (let i = 0; i < 4; i++) { if (await this.active()) return true; await new Promise(r => setTimeout(r, 1500)); }
        return false;
      },
      async restore() { try { await P.restorePurchases(); } catch (e) {} return this.active(); },
      manage() { P.manageSubscriptions(); }
    };
  }

  function lockPage() {
    const show = () => {
      const d = document.createElement('div'); d.className = 'mm-gate';
      d.innerHTML = `<div class="mm-gate-in"><img src="/icon-192.png" alt="" width="72" height="72"><h1>Meal Mentor AI</h1>
        <p>${T('Meal Mentor AI es un mentor de alimentación con IA. Haz una foto de tu comida y obtén calorías y proteína, recibe sugerencias de cuándo y cuánto comer, registra el sueño y entrena 10 minutos al día.', 'Meal Mentor AI is an AI food mentor. Snap a photo of your meal to get calories and protein, get suggestions for when and how much to eat, log sleep and train 10 minutes a day.')}</p>
        <p>${T('Inicias sesión con Apple, Google o correo. Solo usamos tu nombre y tu correo para crear tu cuenta. Más información en la política de privacidad.', 'You sign in with Apple, Google or email. We only use your name and email to create your account. Read more in the privacy policy.')}</p>
        <p>${T('Meal Mentor AI es una app para iPhone y Android. Descárgala en App Store o Google Play. Si iniciaste sesión desde la app, vuelve a la app e inicia sesión con tu correo.', 'Meal Mentor AI is an app for iPhone and Android. Get it on the App Store or Google Play. If you signed in from the app, go back to the app and sign in with your email.')}</p>
        <p class="mm-gate-small"><a href="${window.mmPriv()}">${T('Política de privacidad', 'Privacy policy')}</a> · <a href="${window.mmTerms()}">${T('Términos', 'Terms')}</a> · <a href="mailto:info@mealmentorai.com">info@mealmentorai.com</a></p></div>`;
      document.body.append(d); document.documentElement.classList.add('mm-locked');
    };
    if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
  }

  async function pick() {
    const cfg = await cfgP, rc = cfg.rc || {};
    if (native) {
      const key = platform === 'android' ? rc.android : rc.ios;
      if (key && cap.isPluginAvailable && cap.isPluginAvailable('Purchases')) return rcNative(key);
      if (platform === 'ios' && cap.isPluginAvailable && cap.isPluginAvailable('NativePurchases')) return appleLegacy();
      return null;
    }
    if (location.protocol === 'file:') return null;
    /* Web: kun hvis web-betaling er sat op. ?web=1 slår web til på denne browser (til test). */
    try { if (/[?&]web=1/.test(location.search)) localStorage.setItem('mm-web', '1'); if (/[?&]web=0/.test(location.search)) localStorage.removeItem('mm-web'); } catch (e) {}
    let test = false; try { test = localStorage.getItem('mm-web') === '1'; } catch (e) {}
    if (rc.web) return rcWeb(rc.web);
    if (!test && !(/Android/.test(navigator.userAgent) && /; wv\)/.test(navigator.userAgent))) lockPage();
    return null;
  }

  let wall = null, provider = null;
  async function showWall(o) {
    if (wall) return;
    const cancelHow = provider.store === 'apple' ? T('Puedes cancelar cuando quieras en Ajustes → Cuenta de Apple → Suscripciones, al menos 24 horas antes del siguiente periodo.', 'Cancel any time in Settings → Apple Account → Subscriptions, at least 24 hours before the next period.')
      : provider.store === 'google' ? T('Puedes cancelar cuando quieras en Google Play → Pagos y suscripciones → Suscripciones.', 'Cancel any time in Google Play → Payments & subscriptions → Subscriptions.')
      : T('Puedes cancelar cuando quieras en Gestionar suscripción, al menos 24 horas antes del siguiente periodo.', 'Cancel any time under Manage subscription, at least 24 hours before the next period.');
    wall = document.createElement('div'); wall.className = 'mm-gate mm-pay';
    wall.innerHTML = `<div class="mm-gate-in"><img src="/icon-192.png" alt="" width="64" height="64"><h1>Meal Mentor AI</h1>
      <ul><li>${T('Escaneo de tu comida con IA', 'AI scanning of your food')}</li><li>${T('Mentor con ideas de comidas y recordatorios', 'Mentor with meal ideas and reminders')}</li><li>${T('Todos los programas de entrenamiento y audioguías', 'All training programmes and audio guides')}</li></ul>
      <div class="mm-plans" hidden></div>
      <p class="mm-price"></p>
      <button class="go mm-buy">${T('Continuar', 'Continue')}</button>
      <p class="mm-msg"></p>
      <p class="mm-gate-small">${T('La suscripción se renueva automáticamente cada mes hasta que la canceles. ', 'The subscription renews automatically every month until you cancel. ')}${cancelHow}</p>
      <p class="mm-gate-small"><a href="#" class="mm-restore">${T('Restaurar compras', 'Restore purchases')}</a> · <a href="https://mealmentorai.com${window.mmTerms()}">${T('Términos', 'Terms of Use')}</a> · <a href="https://mealmentorai.com${window.mmPriv()}">${T('Privacidad', 'Privacy')}</a> · <a href="#" class="mm-out">${T('Cerrar sesión', 'Log out')}</a></p></div>`;
    document.body.append(wall); document.documentElement.classList.add('mm-locked');
    const msg = wall.querySelector('.mm-msg'), buy = wall.querySelector('.mm-buy'), price = wall.querySelector('.mm-price');
    /* Måned eller år: vises kun, når butikken har begge planer. Året er valgt fra start. */
    const plans = (o.plans || []).filter(Boolean), box = wall.querySelector('.mm-plans'), small = wall.querySelector('.mm-gate-small');
    let sel = plans.find(x => x.id === 'year') ? 'year' : 'month';
    const drawPrice = () => {
      const pl = plans.find(x => x.id === sel) || { price: o.price, trial: o.trial, id: 'month' }, ps = pl.price || T('8 $', '$8');
      const per = pl.id === 'year' ? T('al año', 'per year') : T('al mes', 'per month');
      price.textContent = pl.trial ? T(`7 días gratis, después ${ps} ${per}`, `7 days free, then ${ps} ${per}`) : `${ps} ${per}`;
      buy.textContent = pl.trial ? T('Empieza 7 días gratis', 'Start 7 days free') : T('Suscribirse', 'Subscribe');
      small.firstChild.textContent = pl.id === 'year' ? T('Abonnementet fornyes automatisk hvert år, indtil du opsiger det. ', 'The subscription renews automatically every year until you cancel. ') : T('La suscripción se renueva automáticamente cada mes hasta que la canceles. ', 'The subscription renews automatically every month until you cancel. ');
      box.querySelectorAll('[data-plan]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.plan === sel)));
    };
    if (plans.length > 1) {
      box.hidden = false;
      box.innerHTML = plans.map(pl => `<button type="button" class="mm-plan" data-plan="${pl.id}" aria-pressed="false"><b>${pl.id === 'year' ? T('Anual', 'Yearly') : T('Mensual', 'Monthly')}</b><span>${pl.price}${pl.id === 'year' ? T(' al año', ' per year') : T(' al mes', ' per month')}</span>${pl.id === 'year' ? `<small>${pl.perMonth ? pl.perMonth + T(' al mes', ' per month') + ' · ' : ''}${T('Ahorra 40 %', 'Save 40%')}</small>` : ''}</button>`).join('');
      box.querySelectorAll('[data-plan]').forEach(b => b.onclick = () => { sel = b.dataset.plan; drawPrice(); });
      const yp = plans.find(x => x.id === 'year');
      if (yp && yp.perMonth) { const f = document.createElement('p'); f.className = 'mm-from'; f.textContent = T('Fra ', 'From ') + yp.perMonth + T(' al mes', ' per month'); box.before(f); }
    }
    drawPrice();
    const done = () => { wall.remove(); wall = null; document.documentElement.classList.remove('mm-locked'); };
    buy.onclick = async () => {
      buy.disabled = true; msg.textContent = '';
      try {
        if (await provider.buy(sel)) done();
        else if (await provider.active()) done();
        else msg.textContent = T('La compra aún no está confirmada. Prueba "Restaurar compras" en un momento.', 'The purchase is not confirmed yet. Try "Restore purchases" in a moment.');
      } catch (e) {
        if (!/cancel/i.test(String((e && (e.message || e.code)) || ''))) msg.textContent = T('La compra no se ha completado. Inténtalo de nuevo.', 'The purchase did not go through. Please try again.');
      }
      buy.disabled = false;
    };
    wall.querySelector('.mm-restore').onclick = async e => {
      e.preventDefault(); msg.textContent = T('Restaurando …', 'Restoring …');
      if (await provider.restore()) done(); else msg.textContent = T('No hemos encontrado ninguna suscripción activa en esta cuenta.', 'No active subscription was found on this account.');
    };
    wall.querySelector('.mm-out').onclick = async e => { e.preventDefault(); if (window.mmAuth) await window.mmAuth.logout(); };
  }
  /* Appen må ikke kunne bruges uden abonnement. Kan købet ikke hentes (gammel app-version eller fejl hos butikken), låses appen med en forklaring.
     Konti markeret som testere (app_metadata.tester i Supabase) er undtaget, så appen kan testes, mens butikkerne bliver sat op. */
  async function lockNoStore(code) {
    if (!window.mmAuth || wall) return;
    await window.mmAuth.ready.catch(() => {});
    if (!window.mmAuth.user()) return;
    if (window.mmAuth.refresh) await window.mmAuth.refresh(); /* hent nyeste markering som tester */
    const u = window.mmAuth.user(); if (!u || wall) return;
    if (await isOwner()) return;
    const store = platform === 'android' ? 'Google Play' : 'App Store';
    wall = document.createElement('div'); wall.className = 'mm-gate mm-pay';
    wall.innerHTML = `<div class="mm-gate-in"><img src="/icon-192.png" alt="" width="64" height="64"><h1>Meal Mentor AI</h1>
      <p>${T('No se puede cargar la suscripción en esta versión de la app. Actualiza la app en', 'The subscription cannot be loaded in this version of the app. Update the app in')} ${store}${T(' y vuelve a abrirla.', ', and open it again.')}</p>
      <button class="go mm-retry">${T('Reintentar', 'Try again')}</button>
      <p class="mm-gate-small">(${code}) · <a href="#" class="mm-out">${T('Cerrar sesión', 'Log out')}</a></p></div>`;
    document.body.append(wall); document.documentElement.classList.add('mm-locked');
    wall.querySelector('.mm-retry').onclick = () => location.reload();
    wall.querySelector('.mm-out').onclick = async e => { e.preventDefault(); if (window.mmAuth) await window.mmAuth.logout(); };
  }
  /* Ejerkonti: fuld adgang uden abonnement. Markeres med app_metadata.owner i Supabase (sættes af databasen, kan ikke ændres fra appen). */
  async function isOwner() {
    if (window.mmAuth.refresh) await window.mmAuth.refresh();
    const u = window.mmAuth.user(); if (!u) return false;
    const m = u.app_metadata || {};
    return !!(m.owner || m.tester || m.lifetime); /* lifetime: livslang gratis adgang, sættes i Supabase (app_metadata) */
  }
  async function gate() {
    if (!provider || !window.mmAuth) return;
    await window.mmAuth.ready.catch(() => {});
    if (!window.mmAuth.user()) return;
    const onb = document.getElementById('onb');
    if (onb && !onb.hidden) { new MutationObserver((m, o) => { if (onb.hidden) { o.disconnect(); gate(); } }).observe(onb, { attributes: true, attributeFilter: ['hidden'] }); return; }
    if (await isOwner()) return; /* ejere (Rikke, Michael) bruger appen gratis */
    if (await provider.active()) return;
    const o = await provider.offer();
    if (!o) { if (native) lockNoStore('B1'); return; } /* tilbuddet kunne ikke hentes fra butikken */
    showWall(o);
  }
  const btn = () => document.querySelector('.plans .plan button.go');
  const start = async () => {
    try { const b0 = btn(); if (b0) b0.textContent = T('Cargando suscripción …', 'Loading subscription …'); } catch (e) {}
    try { provider = await pick(); }
    catch (e) { const b = btn(); if (b) b.textContent = T('Las compras no funcionan', 'Purchases do not work') + ' (P1: ' + String((e && (e.message || e.code)) || e).slice(0, 60) + ')'; if (native) lockNoStore('P1'); return; }
    if (!provider) {
      /* Vis hvorfor køb ikke kan startes (hjælper fejlfinding af app-versioner): A1 = appen mangler Capacitor, A2 = mangler købs-pluginet, A3 = mangler nøgle */
      const cfg = await cfgP, rc = cfg.rc || {};
      const code = !native ? (/; wv\)/.test(navigator.userAgent) ? 'A1' : 'A0') : !(cap.isPluginAvailable && cap.isPluginAvailable('Purchases')) ? 'A2' : !(platform === 'android' ? rc.android : rc.ios) ? 'A3' : 'A4';
      const b = btn();
      if (b) b.textContent = T('Las compras no funcionan en esta versión de la app', 'Purchases do not work in this version of the app') + ' (' + code + ')';
      if (native || /; wv\)/.test(navigator.userAgent)) lockNoStore(code);
      return;
    }
    window.mmPay = { manage: () => provider.manage(), active: () => provider.active() };
    const b = btn(); if (b) { b.disabled = false; b.textContent = T('Gestionar suscripción', 'Manage subscription'); b.onclick = () => provider.manage(); }
    try { cap && cap.Plugins && cap.Plugins.App && cap.Plugins.App.addListener('resume', () => { if (!wall) gate(); }); } catch (e) {}
    gate().catch(e => { const b2 = btn(); if (b2) b2.textContent = T('Las compras no funcionan', 'Purchases do not work') + ' (G1: ' + String((e && (e.message || e.code)) || e).slice(0, 60) + ')'; });
  };;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
