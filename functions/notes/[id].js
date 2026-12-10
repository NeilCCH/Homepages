import { shell, fsGet, esc, ymd, SITE, BRAND, htmlResponse } from "../_lib.js";

export async function onRequest(context) {
  const id = context.params.id;
  const p = await fsGet("posts", id);
  if (!p || !p.title) {
    return new Response(null, { status: 302, headers: { location: "/notes" } });
  }
  const bodyText = String(p.full || p.excerpt || "").trim();
  const paras = bodyText.split(/\n{2,}/).filter(Boolean)
    .map(x => `<p>${esc(x).replace(/\n/g, "<br>")}</p>`).join("") || `<p class="muted">（內文整理中）</p>`;
  const desc = bodyText.replace(/\s+/g, " ").slice(0, 110) || p.title;
  const canon = SITE + "/notes/" + id;
  const article = {
    "@context": "https://schema.org", "@type": "Article",
    "headline": p.title, "author": { "@type": "Person", "name": BRAND },
    "datePublished": p._created || undefined, "image": SITE + "/og-image.png",
    "mainEntityOfPage": canon, "inLanguage": "zh-Hant",
    "publisher": { "@type": "Person", "name": BRAND },
  };
  const meta = [ymd(p._created), p.category ? esc(p.category) : ""].filter(Boolean).join(" · ");
  const body = `<section class="phero"><div class="wrap"><span class="eyebrow">知識筆記</span>
    <h1>${esc(p.title)}</h1>
    ${meta ? `<p class="lede">${meta}</p>` : ""}</div></section>
    <section class="sec"><div class="wrap narrow prose">${paras}
    <p style="margin-top:34px"><a class="btn s" href="/notes">← 回知識筆記</a></p></div></section>`;
  return htmlResponse(shell({
    path: "/notes",
    canonical: canon,
    title: p.title + "｜鄭志弘 知識筆記",
    desc,
    body,
    jsonld: [article],
  }));
}
