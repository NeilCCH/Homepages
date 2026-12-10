import { shell, fsList, esc, ymd, htmlResponse } from "../_lib.js";

export async function onRequest() {
  const items = await fsList("media");
  const cards = items.map(m => {
    const meta = [m.source, ymd(m._created)].filter(Boolean).join(" · ");
    const url = esc(m.url || "#");
    return `<a class="card" href="${url}" target="_blank" rel="noopener" style="display:block">
      <h3>${esc(m.title || "（無標題）")} ↗</h3>
      ${meta ? `<p class="muted" style="font-size:13px;margin-top:8px">${esc(meta)}</p>` : ""}</a>`;
  }).join("");
  const empty = `<p class="muted" style="text-align:center;grid-column:1/-1;padding:20px 0">目前尚無媒體報導。</p>`;
  const body = `<section class="phero"><div class="wrap"><span class="eyebrow">媒體相關</span>
    <h1>媒體<span class="g">報導與露出</span></h1>
    <p class="lede">相關新聞與專訪連結。</p></div></section>
    <section class="sec"><div class="wrap"><div class="grid two">${cards || empty}</div></div></section>`;
  return htmlResponse(shell({
    path: "/media",
    title: "媒體相關｜鄭志弘",
    desc: "鄭志弘的媒體相關報導與專訪連結整理。",
    body,
  }));
}
