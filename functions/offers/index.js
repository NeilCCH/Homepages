import { shell, fsList, esc, ymd, htmlResponse } from "../_lib.js";

export async function onRequest() {
  const items = await fsList("promos");
  const blocks = items.map(m => {
    const href = esc(m.url || m.image || "#");
    const title = esc(m.title || "（無標題）");
    if (m.image) {
      return `<div class="card"><a href="${href}" target="_blank" rel="noopener" style="display:block">
        <h3 style="margin-bottom:12px">${title}</h3>
        <img src="${esc(m.image)}" alt="${title}" loading="lazy" decoding="async"
          style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--bd)"></a></div>`;
    }
    const meta = ymd(m._created);
    return `<a class="card" href="${href}" target="_blank" rel="noopener" style="display:block">
      <h3>${title} ↗</h3>${meta ? `<p class="muted" style="font-size:13px;margin-top:8px">${meta}</p>` : ""}</a>`;
  }).join("");
  const empty = `<p class="muted" style="text-align:center;grid-column:1/-1;padding:20px 0">目前尚無優惠資訊。</p>`;
  const body = `<section class="phero"><div class="wrap"><span class="eyebrow">優惠連結</span>
    <h1>活動與<span class="g">優惠資訊</span></h1>
    <p class="lede">最新活動、講座與合作優惠。</p></div></section>
    <section class="sec"><div class="wrap"><div class="grid two">${blocks || empty}</div></div></section>`;
  return htmlResponse(shell({
    path: "/offers",
    title: "優惠連結｜鄭志弘",
    desc: "鄭志弘的活動、講座與合作優惠資訊。",
    body,
  }));
}
