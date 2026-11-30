// Meal Mentor – Cloudflare Worker: serverer appen fra /public og håndterer /api/*.
import { handleAI } from './ai.js';
import { handleConfig } from './config.js';
import { handlePush, runPushCron } from './push.js';

// mealmentorai.com viser landingssiden. Selve appen ligger på app-adressen
// (mealmentor.rikkedt.workers.dev), som app-skallen i App Store / Google Play åbner.
const SITE_HOST = 'mealmentorai.com';
const APP_HOST = 'mealmentor.rikkedt.workers.dev';
const LANDING = {
  '/': '/l/da/', '/index.html': '/l/da/',
  '/en': '/l/en/', '/en/': '/l/en/', '/en/index.html': '/l/en/',
  '/es': '/l/es/', '/es/': '/l/es/', '/es/index.html': '/l/es/'
};

export function landingFor(url) {
  if (url.hostname !== SITE_HOST) return null;
  // Svar fra login (Supabase) hører til appen, ikke landingssiden.
  const p = url.searchParams;
  if (p.has('code') || p.has('token_hash') || p.has('error_description')) {
    return { redirect: `https://${APP_HOST}${url.pathname}${url.search}` };
  }
  const page = LANDING[url.pathname];
  return page ? { page } : null;
}

// mealmentorai.com: rigtige filer (guides, privatliv, robots.txt, sitemap.xml …) serveres normalt.
// Findes siden ikke, svarer vi med en rigtig 404 i stedet for app-skallen (ellers ser Google
// tusindvis af "sider", der alle er appen).
async function siteAsset(request, env, url) {
  const res = await env.ASSETS.fetch(request);
  let missing = res.status === 404;
  if (!missing && res.status === 200 && (res.headers.get('Content-Type') || '').includes('text/html')) {
    const shell = await env.ASSETS.fetch(new Request(new URL('/', url), request));
    const a = res.headers.get('ETag'), b = shell.headers.get('ETag');
    missing = !!a && a === b; // SPA-fallback = app-skallen
  }
  if (!missing) return res;
  const nf = await env.ASSETS.fetch(new Request(new URL('/404.html', url), { method: 'GET' }));
  return new Response(nf.body, { status: 404, headers: { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex' } });
}

// App-adressen (workers.dev) skal ikke i Google – den er kun til app-skallen.
async function appAsset(request, env, url) {
  if (url.pathname === '/robots.txt') {
    return new Response('User-agent: *\nDisallow: /\n', { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  }
  const res = await env.ASSETS.fetch(request);
  const out = new Response(res.body, res);
  out.headers.set('X-Robots-Tag', 'noindex, nofollow');
  return out;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname.startsWith('www.')) { url.hostname = url.hostname.slice(4); return Response.redirect(url.toString(), 301); }
    if (url.pathname === '/api/config' && request.method === 'GET') return handleConfig(env);
    if (url.pathname === '/api/ai' && request.method === 'POST') return handleAI(request, env, ctx);
    if (url.pathname.startsWith('/api/push/')) return handlePush(request, env, url.pathname.slice(10));
    if (url.pathname.startsWith('/api/')) return new Response('Not found', { status: 404 });
    const landing = landingFor(url);
    if (landing && landing.redirect) return Response.redirect(landing.redirect, 302);
    if (landing && landing.page) return env.ASSETS.fetch(new Request(new URL(landing.page, url), request));
    if (url.hostname === SITE_HOST) return siteAsset(request, env, url);
    return appAsset(request, env, url);
  },
  async scheduled(event, env, ctx) { ctx.waitUntil(runPushCron(env)); }
};
