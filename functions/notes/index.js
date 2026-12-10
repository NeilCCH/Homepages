import { shell, fsList, esc, ymd, htmlResponse } from "../_lib.js";

export async function onRequest() {
  const posts = await fsList("posts");
  const cards = posts.map(p => {
    const id = p._id;
    const cat = p.category ? `<span class="tag">${esc(p.category)}</span>` : "";
    const ex = String(p.excerpt || p.full || "").replace(/\s+/g, " ").slice(0, 90);
    return `<a class="card" href="/notes/${encodeURIComponent(id)}" style="display:block">
      ${cat}<h3>${esc(p.title || "（無標題）")}</h3>
      <p>${esc(ex)}${ex.length >= 90 ? "…" : ""}</p>
      <p class="muted" style="font-size:13px;margin-top:10px">${ymd(p._created)}</p></a>`;
  }).join("");
  const empty = `<p class="muted" style="text-align:center;grid-column:1/-1;padding:20px 0">目前尚無文章。</p>`;
  const body = `<section class="phero"><div class="wrap"><span class="eyebrow">知識筆記</span>
    <h1>管理與保險的<span class="g">實務筆記</span></h1>
    <p class="lede">分享團隊經營、人才培育與市場觀察的心得。</p></div></section>
    <section class="sec"><div class="wrap"><div class="grid">${cards || empty}</div></div></section>`;
  return htmlResponse(shell({
    path: "/notes",
    title: "知識筆記｜鄭志弘",
    desc: "鄭志弘的知識筆記：團隊經營、人才培育、績效管理與市場觀察的實務分享。",
    body,
  }));
}
