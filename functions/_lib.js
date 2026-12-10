// Shared helpers for the dynamic pages (/notes, /media, /offers).
// They render real server-side HTML from Firestore (public read) so crawlers
// and AI bots see the content, while you still edit it live via /admin.

export const SITE = "https://www.neocch.com";
export const PROJECT = "neo-homepages";
export const API_KEY = "AIzaSyAZg4UH4gx5LA50A_eDLeFHoEMVfWNOJFQ"; // public Firebase web key
export const BRAND = "鄭志弘";
export const TAGLINE = "資深業務協理・專業經理人";

export function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

// read a Firestore REST "fields" value object -> plain JS
function val(v) {
  if (!v) return undefined;
  if ("stringValue" in v) return v.stringValue;
  if ("integerValue" in v) return Number(v.integerValue);
  if ("doubleValue" in v) return v.doubleValue;
  if ("booleanValue" in v) return v.booleanValue;
  if ("timestampValue" in v) return v.timestampValue;
  return undefined;
}
function fields(doc) {
  const f = (doc && doc.fields) || {};
  const o = {};
  for (const k in f) o[k] = val(f[k]);
  o._id = (doc.name || "").split("/").pop();
  o._created = doc.createTime || o.createdAt || "";
  return o;
}

export async function fsList(collection) {
  const url = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents/${collection}?key=${API_KEY}&pageSize=100`;
  try {
    const r = await fetch(url, { cf: { cacheTtl: 120, cacheEverything: true } });
    if (!r.ok) return [];
    const j = await r.json();
    const docs = (j.documents || []).map(fields);
    docs.sort((a, b) => String(b._created).localeCompare(String(a._created)));
    return docs;
  } catch (e) { return []; }
}

export async function fsGet(collection, id) {
  const url = `https://firestore.googleapis.com/v1/projects/${PROJECT}/databases/(default)/documents/${collection}/${encodeURIComponent(id)}?key=${API_KEY}`;
  try {
    const r = await fetch(url, { cf: { cacheTtl: 120, cacheEverything: true } });
    if (!r.ok) return null;
    return fields(await r.json());
  } catch (e) { return null; }
}

export function ymd(ts) {
  try {
    const d = new Date(ts);
    if (isNaN(d)) return "";
    return d.getFullYear() + "." + String(d.getMonth() + 1).padStart(2, "0");
  } catch (e) { return ""; }
}

const NAV = [["/","首頁"],["/about","關於我"],["/expertise","專業能力"],["/leadership","領導成效"],
             ["/notes","知識筆記"],["/media","媒體相關"],["/offers","優惠連結"],["/contact","與我聯繫"]];

export function shell({ path, title, desc, body, jsonld = [], canonical }) {
  const canon = canonical || (SITE + path);
  const menu = NAV.map(([h, l]) =>
    `<a href="${h}"${h === path ? ' aria-current="page"' : ""}>${esc(l)}</a>`).join("");
  const ld = jsonld.map(b => `<script type="application/ld+json">${JSON.stringify(b)}</script>`).join("");
  return `<!doctype html><html lang="zh-Hant"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="${esc(canon)}">
<meta property="og:type" content="website">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${esc(canon)}">
<meta property="og:image" content="${SITE}/og-image.png">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="${esc(BRAND)}｜${esc(TAGLINE)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(title)}">
<meta name="twitter:description" content="${esc(desc)}">
<meta name="twitter:image" content="${SITE}/og-image.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Noto+Sans+TC:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="/assets/style.css">${ld}
</head><body>
<header class="site"><div class="nav"><a class="logo" href="/">鄭志弘 <b>Neil</b></a>
<nav class="menu" aria-label="主選單">${menu}</nav></div></header>
<main>${body}</main>
<footer class="site">© ${new Date().getFullYear()} ${esc(BRAND)}（Neil Cheng）</footer>
</body></html>`;
}

export function htmlResponse(html, maxAge = 120) {
  return new Response(html, {
    headers: {
      "content-type": "text/html; charset=utf-8",
      "cache-control": `public, max-age=${maxAge}`,
    },
  });
}
