#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static-site generator for neocch.com SEO rebuild — Option B (modern landing).
Brand pages as plain static HTML (content in the HTML, readable with JS off):
sticky top nav, gradient hero, card sections, soft-dark theme. Dynamic pages
(notes/media/offers) are served by Cloudflare Pages Functions sharing the same
CSS. Contact details are read from the existing published index.html at build
time (no PII stored in this script)."""
import os, html, datetime, re, sys, json as JSON

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")
os.makedirs(OUT, exist_ok=True)
SRC_INDEX = sys.argv[1] if len(sys.argv) > 1 else "/home/user/homepages/index.html"

SITE = "https://www.neocch.com"
TODAY = datetime.date.today().isoformat()
BRAND, ALT, JOBTITLE = "鄭志弘", "Neil Cheng", "資深業務協理"
TAGLINE = "資深業務協理・專業經理人"
AWARDS = ["MDRT 百萬圓桌會員", "IDA 國際龍獎主管獎"]
FB_URL   = "https://www.facebook.com/neo0935"
IG_URL   = "https://www.instagram.com/neo_cch/"
LINE_URL = "https://line.me/ti/p/@764wjefe"
LI_URL   = "https://www.linkedin.com/in/neil-cheng-a27b06227/"
YT_URL   = "https://www.youtube.com/@IFAPDD"
SAMEAS = [LI_URL, FB_URL, IG_URL, LINE_URL, YT_URL]

_src = open(SRC_INDEX, encoding="utf-8").read()
_m = re.search(r'([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})', _src)
EMAIL = _m.group(1) if _m else ""
_c = re.search(r'https://calendar\.app\.google/[A-Za-z0-9]+', _src)
CAL = _c.group(0) if _c else ""

NAV = [("/","首頁"),("/about","關於我"),("/expertise","專業能力"),("/leadership","領導成效"),
       ("/notes","知識筆記"),("/media","媒體相關"),("/offers","優惠連結"),("/contact","與我聯繫")]

HERO_SUB = ("投身保險業逾三十載，專注於組織發展、績效管理與人才培育。深信卓越的團隊來自清晰的制度與真誠的陪伴，"
            "致力為夥伴與客戶創造長遠、穩健的價值。")
ABOUT_PARAS = [
 "水瓶座．A型 — 或許正是這樣理性又不安於現狀的性格，讓我在管理的路上始終保持好奇與行動力，也習慣用長遠的眼光看待團隊的成長。",
 "投身保險業超過三十年，從基層做起——外勤業務、內勤行政、內外勤團隊管理，歷練至今，一路見證團隊發展與個人經驗的成長，時至今日才得以管理數百人規模的團隊。",
 "現階段擔任高階經理人，著重在人員管理、業務推動、組織發展、人才招募與培訓等面向，並將宏觀的市場觀察視為附加優勢，協助團隊掌握趨勢。",
 "我始終相信，卓越的團隊來自合理的制度與真誠的溝通——制度給予方向，溝通建立信任。這些年帶領不管是內勤行政團隊或是業務團隊，皆締造亮眼成績佳績，常年獲得公司內部的典範主管金獎，也持續蟬聯 IDA國際龍獎主管獎榮譽。但比起數字，更讓我珍惜的是看著夥伴一步步從新人成長為獨當一面的主管，直至成功。",
 "工作之餘，我喜歡透過高爾夫球、氣瓶潛水與超慢跑來保持身心活力，享受休閒潛水時在水下世界的寧靜，也熱愛背起行囊自由行或獨旅，在旅途中沉澱思緒。此外，我也對 AI 科技充滿興趣，時常學習並嘗試各項 AI 工具的應用與圖像創作。慶幸這些豐富的生活體驗，都能在這份工作中得到平衡與滿足。如果您也在尋找值得託付的領導者與事業夥伴，或對保險行業有興趣，歡迎與我聯繫，討論如何協助您創造未來坦途。",
]
SKILLS = [
 ("團隊管理","兼具內、外勤團隊管理經驗，打造高績效團隊"),
 ("績效激勵與執行","明確目標，戮力前行，透過激勵，驅動組織持續成長"),
 ("活動企劃與執行","策劃各項活動，凝聚團隊士氣，建立卓越團隊"),
 ("人才招募","落實選才標準，擴充團隊優秀人才"),
 ("培訓發展","利用培訓系統，協助個人適性發展，提升團隊專業"),
 ("業務推動","基於專業做好客戶服務，為客戶需求提出最佳解決方案"),
 ("專業證照","人身保險業務員（投資型、外幣）、財產保險業務員、信託業務專業測驗合格、投信投顧業務員資格、永續發展基礎能力測驗合格"),
]
PORTFOLIO = [
 ("高資產市場洞察與策略","深度研析高淨值客群 (HNWI) 趨勢，結合 BCG 矩陣與零基預算等商管模型，制定精準的財富管理戰略。","策略建構"),
 ("跨界管理模組研發","打破傳統框架，參與研發全新命理與行為科學解析系統，為組織識人、用人與適性發展提供創新維度。","創新研發"),
 ("數位賦能與 AI 導入","推動團隊數位化轉型，親自運用 AI 工具優化社群行銷與知識傳遞，提升團隊整體數位競爭力。","數位轉型"),
 ("系統化實戰培訓 (OJT)","建構標準化的在職訓練與 MDRT 百萬圓桌培訓系統，陪伴新人穩健成長為獨當一面的主管。","人才培育"),
]

def esc(s): return html.escape(s, quote=True)

# brand icons (inline SVG), used for the contact social buttons
ICON_CAL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/>'
            '<path d="M3 9h18M8 3v4M16 3v4"/></svg>')
ICON_LI = ('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M6.5 8.6H3.9V21h2.6V8.6zM5.2 3.4A1.6 1.6 0 1 0 '
           '5.2 6.6 1.6 1.6 0 0 0 5.2 3.4zM21 21h-2.6v-6c0-1.5-.5-2.5-1.8-2.5-1 0-1.6.7-1.9 1.3-.1.2-.1.6-.1.9V21H12'
           's.1-10.1 0-11.1h2.6V11c.3-.5 1-1.3 2.5-1.3 1.8 0 3.2 1.2 3.2 3.8V21z"/></svg>')
ICON_FB = ('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M13.5 21v-8h2.7l.4-3h-3.1V8.1c0-.9.3-1.5 1.6-1.5'
           'H16.7V4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1V10H7.7v3h2.6v8h3.2z"/></svg>')
ICON_IG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" '
           'width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4"/>'
           '<circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>')
ICON_LINE = ('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 3.4c-5 0-9 3.2-9 7.2 0 3.6 3.2 6.6 7.5 '
             '7.2.3 0 .7.2.8.4.1.2.1.5 0 .7 0 0-.1.6-.1.8-.1.2-.3 1 .8.5 1.1-.5 5.9-3.5 8-6 1.3-1.4 1.9-2.9 '
             '1.9-4.6C21 6.6 17 3.4 12 3.4zM8.4 13.3H6.6c-.3 0-.5-.2-.5-.5V9.2c0-.3.2-.5.5-.5s.5.2.5.5v3.1h1.3'
             'c.3 0 .5.2.5.5s-.2.5-.5.5zm2-.5c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9.2c0-.3.2-.5.5-.5s.5.2.5.5v3.6zm4.3 0'
             'c0 .2-.1.4-.3.5h-.2c-.2 0-.3-.1-.4-.2l-1.5-2v1.7c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9.2c0-.2.1-.4.3-.5.2-.1.5 0 '
             '.6.2l1.5 2V9.2c0-.3.2-.5.5-.5s.5.2.5.5v3.6zm3-2.1c.3 0 .5.2.5.5s-.2.5-.5.5h-1.3v.6h1.3c.3 0 .5.2.5.5s-.2.5'
             '-.5.5h-1.8c-.3 0-.5-.2-.5-.5V9.2c0-.3.2-.5.5-.5h1.8c.3 0 .5.2.5.5s-.2.5-.5.5h-1.3v.6h1.3z"/></svg>')

ICON_YT = ('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M23 12s0-3.2-.4-4.7a2.5 2.5 0 0 0-1.8-1.8'
           'C19.3 5 12 5 12 5s-7.3 0-8.8.5A2.5 2.5 0 0 0 1.4 7.3C1 8.8 1 12 1 12s0 3.2.4 4.7a2.5 2.5 0 0 0 '
           '1.8 1.8C4.7 19 12 19 12 19s7.3 0 8.8-.5a2.5 2.5 0 0 0 1.8-1.8C23 15.2 23 12 23 12zM9.8 15V9l5.2 '
           '3-5.2 3z"/></svg>')

def social_icons():
    items = [("LinkedIn", LI_URL, "#0A66C2", ICON_LI),
             ("Facebook", FB_URL, "#1877F2", ICON_FB),
             ("Instagram", IG_URL, "#E1306C", ICON_IG),
             ("LINE", LINE_URL, "#06C755", ICON_LINE),
             ("YouTube", YT_URL, "#FF0000", ICON_YT)]
    out = ""
    for name, url, color, svg in items:
        out += (f'<a href="{url}" target="_blank" rel="noopener" aria-label="{name}" '
                f'title="{name}" style="color:{color}">{svg}</a>')
    return out

FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
 'family=Manrope:wght@400;500;600;700;800&amp;family=Noto+Sans+TC:wght@400;500;700;900&amp;display=swap">')

B_CSS = """
:root{--bg:#141C27;--bg2:#1B2636;--surf:#1E2A3B;--tx:#ECF1F6;--mut:#9DAEC0;--bd:#2C3B51;--a1:#5AA9E6;--a2:#49D6C4}
*{margin:0;padding:0;box-sizing:border-box}html{scroll-behavior:smooth}
body{background:radial-gradient(1200px 600px at 50% -220px,rgba(90,169,230,.14),transparent 70%),var(--bg);color:var(--tx);font-family:'Noto Sans TC','Manrope',-apple-system,BlinkMacSystemFont,'PingFang TC','Microsoft JhengHei',sans-serif;line-height:1.8;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:1040px;margin:0 auto;padding:0 24px}
.narrow{max-width:760px}
header.site{position:sticky;top:0;z-index:20;background:rgba(20,28,39,.72);backdrop-filter:blur(10px);border-bottom:1px solid var(--bd)}
.nav{display:flex;align-items:center;justify-content:space-between;gap:14px;height:66px;max-width:1040px;margin:0 auto;padding:0 24px}
.logo{font-weight:800;font-size:18px;letter-spacing:.04em;white-space:nowrap}
.logo b{background:linear-gradient(90deg,var(--a1),var(--a2));-webkit-background-clip:text;background-clip:text;color:transparent}
.menu{display:flex;gap:2px;flex-wrap:wrap;justify-content:flex-end}
.menu a{color:var(--mut);font-weight:600;font-size:14.5px;padding:8px 12px;border-radius:999px;white-space:nowrap}
.menu a:hover,.menu a[aria-current=page]{color:var(--tx);background:var(--surf)}
main{display:block}
.hero{text-align:center;padding:84px 0 56px}
.eyebrow{display:inline-block;color:var(--mut);font-weight:700;letter-spacing:.2em;font-size:12.5px;border:1px solid var(--bd);border-radius:999px;padding:7px 16px;margin-bottom:24px}
h1{font-size:clamp(34px,6.2vw,62px);font-weight:900;line-height:1.14;letter-spacing:.01em}
.hero h1 .g,.g{background:linear-gradient(90deg,var(--a1),var(--a2));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.lede{max-width:640px;margin:24px auto 0}
p.lede{color:var(--mut);font-size:clamp(16px,2.1vw,18px)}
.cta{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:32px}
.btn{font-weight:700;font-size:15px;padding:14px 28px;border-radius:12px;display:inline-block}
.btn.p{background:linear-gradient(90deg,var(--a1),var(--a2));color:#07131f}
.btn.s{border:1px solid var(--bd);color:var(--tx)}
.chips{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:38px}
.chip{border:1px solid var(--bd);background:var(--surf);border-radius:999px;padding:9px 17px;font-size:13.5px;font-weight:600;color:var(--mut)}
.phero{padding:66px 0 10px;text-align:center}
.phero h1{font-size:clamp(30px,5vw,46px)}
.phero p.lede{max-width:640px;margin:18px auto 0}
.sec{padding:34px 0 72px}
.sec h2{text-align:center;font-size:clamp(22px,3.4vw,30px);font-weight:800;margin-bottom:6px}
.sec .sub{text-align:center;color:var(--mut);margin-bottom:32px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid.two{grid-template-columns:repeat(2,1fr)}
.card{border:1px solid var(--bd);background:linear-gradient(180deg,var(--surf),var(--bg2));border-radius:16px;padding:24px 22px}
.card .k{width:40px;height:40px;border-radius:11px;background:linear-gradient(135deg,rgba(90,169,230,.25),rgba(73,214,196,.25));display:flex;align-items:center;justify-content:center;margin-bottom:14px;font-weight:800;color:var(--a2)}
.card h3{font-size:17px;font-weight:700;margin-bottom:6px}
.card .tag{display:inline-block;color:var(--a2);font-weight:700;font-size:12.5px;border:1px solid var(--bd);border-radius:999px;padding:3px 11px;margin-bottom:10px}
.card p{color:var(--mut);font-size:14.5px;line-height:1.75}
.prose p{color:var(--tx);margin-bottom:18px}
.prose{padding-bottom:10px}
footer.site{border-top:1px solid var(--bd);color:var(--mut);font-size:13px;text-align:center;padding:26px 0 44px}
footer.site a{color:var(--mut)}
@media(max-width:760px){.grid,.grid.two{grid-template-columns:1fr}.hero{padding:54px 0 44px}.menu{gap:0}.menu a{padding:7px 9px;font-size:13.5px}}
/* split hero with portrait */
.hero.split{text-align:left;padding:66px 0 54px}
.hero.split h1{font-size:clamp(29px,4.2vw,50px)}
.herogrid{display:grid;grid-template-columns:1.12fr .88fr;gap:44px;align-items:center}
.hero.split .cta,.hero.split .chips{justify-content:flex-start}
.hero.split .lede{margin-left:0;margin-right:0}
.hphoto{display:flex;justify-content:center}
.hphoto img{width:100%;max-width:330px;height:auto;filter:drop-shadow(0 26px 52px rgba(0,0,0,.5))}
.portrait-sm{display:block;margin:4px auto 20px;width:180px;height:auto;filter:drop-shadow(0 18px 36px rgba(0,0,0,.45))}
@media(max-width:820px){.herogrid{grid-template-columns:1fr;text-align:center}.hero.split{text-align:center}
 .hero.split .cta,.hero.split .chips{justify-content:center}.hphoto{order:-1}.hphoto img{max-width:240px}}
/* social icon buttons (contact) */
.socials{display:flex;gap:14px;margin-top:28px;flex-wrap:wrap;justify-content:center}
.socials a{width:54px;height:54px;border-radius:50%;border:1px solid var(--bd);background:var(--surf);display:flex;align-items:center;justify-content:center;transition:transform .14s,border-color .14s,box-shadow .14s}
.socials a:hover{transform:translateY(-3px);border-color:currentColor;box-shadow:0 10px 22px rgba(0,0,0,.25)}
.socials svg{width:25px;height:25px}
.btn.p svg{width:17px;height:17px;vertical-align:-3px;margin-right:9px}
/* light theme, following the system setting */
@media (prefers-color-scheme: light){
 :root{--bg:#F4F7FB;--bg2:#EAF0F7;--surf:#FFFFFF;--tx:#17212E;--mut:#5C6B7D;--bd:#DCE4EE;--a1:#1F74BE;--a2:#0E9C8B}
 body{background:radial-gradient(1200px 600px at 50% -220px,rgba(31,116,190,.10),transparent 70%),var(--bg)}
 header.site{background:rgba(255,255,255,.82)}
 .btn.p{color:#fff}
 .card{background:linear-gradient(180deg,#ffffff,#F1F5FA)}
 .hphoto img,.portrait-sm{filter:drop-shadow(0 20px 42px rgba(20,45,80,.22))}
}
"""

def shell(path, title, desc, body, jsonld=None):
    canon = SITE + "/" if path == "/" else SITE + path
    parts = ['<!doctype html>','<html lang="zh-Hant">','<head>',
      '<meta charset="utf-8">',
      '<meta name="viewport" content="width=device-width, initial-scale=1">',
      f'<title>{esc(title)}</title>',
      f'<meta name="description" content="{esc(desc)}">',
      '<meta name="robots" content="index,follow">',
      f'<link rel="canonical" href="{esc(canon)}">',
      '<meta property="og:type" content="website">',
      f'<meta property="og:title" content="{esc(title)}">',
      f'<meta property="og:description" content="{esc(desc)}">',
      f'<meta property="og:url" content="{esc(canon)}">',
      f'<meta property="og:image" content="{SITE}/og-image.png">',
      '<meta property="og:locale" content="zh_TW">',
      f'<meta property="og:site_name" content="{esc(BRAND)}｜{esc(TAGLINE)}">',
      '<meta name="twitter:card" content="summary_large_image">',
      f'<meta name="twitter:title" content="{esc(title)}">',
      f'<meta name="twitter:description" content="{esc(desc)}">',
      f'<meta name="twitter:image" content="{SITE}/og-image.png">',
      '<link rel="icon" href="/favicon.ico" sizes="any">',
      '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
      FONTS, '<link rel="stylesheet" href="/assets/style.css">']
    for b in (jsonld or []):
        parts.append('<script type="application/ld+json">%s</script>' % JSON.dumps(b, ensure_ascii=False))
    parts.append('</head><body>')
    # top nav (build without backslash in f-string for python<3.12)
    menu = ""
    for h,l in NAV:
        cur = ' aria-current="page"' if h==path else ''
        menu += f'<a href="{esc(h)}"{cur}>{esc(l)}</a>'
    parts.append(f'<header class="site"><div class="nav">'
                 f'<a class="logo" href="/">鄭志弘 <b>Neil</b></a>'
                 f'<nav class="menu" aria-label="主選單">{menu}</nav></div></header>')
    parts.append("<main>" + body + "</main>")
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ""
    parts.append(f'<footer class="site">聯絡：{mail}　·　© {datetime.date.today().year} {esc(BRAND)}（{esc(ALT)}）</footer>')
    parts.append("</body></html>")
    fname = "index.html" if path=="/" else path.strip("/")+".html"
    open(os.path.join(OUT,fname),"w",encoding="utf-8").write("\n".join(parts))

def person_ld():
    d={"@context":"https://schema.org","@type":"Person","name":BRAND,"alternateName":ALT,
       "jobTitle":JOBTITLE,"url":SITE+"/","image":SITE+"/og-image.png","award":AWARDS}
    if SAMEAS: d["sameAs"]=SAMEAS
    return d
def website_ld():
    return {"@context":"https://schema.org","@type":"WebSite","name":f"{BRAND}｜{TAGLINE}","url":SITE+"/","inLanguage":"zh-Hant"}

def build():
    os.makedirs(os.path.join(OUT,"assets"), exist_ok=True)
    open(os.path.join(OUT,"assets","style.css"),"w",encoding="utf-8").write(B_CSS)
    _por = os.path.join(HERE, "avatar.webp")
    if os.path.exists(_por):
        import shutil; shutil.copy(_por, os.path.join(OUT,"assets","portrait.webp"))
    # HOME
    chips = "".join(f'<span class="chip">{esc(a)}</span>' for a in AWARDS) + '<span class="chip">三十年以上行業資歷</span>'
    cal_btn = f'<a class="btn p" href="/contact">預約諮詢</a>'
    home = (
      '<section class="hero split"><div class="wrap herogrid">'
      '<div class="htext">'
      f'<span class="eyebrow">{esc(TAGLINE)}</span>'
      '<h1>以人為本的<span class="g">領導哲學</span><br>深耕保險，<span class="g">引領卓越</span></h1>'
      f'<p class="lede">{esc(HERO_SUB)}</p>'
      f'<div class="cta">{cal_btn}<a class="btn s" href="/about">認識我的歷程</a></div>'
      f'<div class="chips">{chips}</div>'
      '</div>'
      '<div class="hphoto"><img src="/assets/portrait.webp" width="335" height="500" '
      'alt="鄭志弘 形象照" fetchpriority="high" decoding="async"></div>'
      '</div></section>'
      '<section class="sec"><div class="wrap"><h2>核心專業</h2>'
      '<div class="sub">以人為本的管理實務，涵蓋團隊、績效與人才。</div><div class="grid">'
    )
    for i,(t,d) in enumerate(SKILLS[:3],1):
        home += f'<div class="card"><div class="k">0{i}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
    home += ('</div><div class="cta" style="margin-top:30px"><a class="btn s" href="/expertise">看完整專業能力 →</a>'
             '<a class="btn s" href="/leadership">看領導成效 →</a></div></div></section>')
    shell("/", f"{BRAND}｜{TAGLINE}",
          "鄭志弘（Neil Cheng），資深業務協理、專業經理人。投身保險業逾三十載，專注組織發展、績效管理與人才培育，深信卓越團隊來自清晰制度與真誠陪伴。",
          home, jsonld=[website_ld(), person_ld()])

    # ABOUT
    about = ('<section class="phero"><div class="wrap"><span class="eyebrow">關於我</span>'
             '<h1>三十年的<span class="g">管理歷程</span></h1>'
             '<p class="lede">從基層到數百人團隊，始終以人為本。</p></div></section>'
             '<section class="sec"><div class="wrap narrow prose">'
             + "".join(f'<p>{esc(p)}</p>' for p in ABOUT_PARAS) + '</div></section>')
    shell("/about", f"關於我｜{BRAND}",
          "鄭志弘的管理歷程與理念：投身保險業逾三十年，從基層到數百人團隊的高階經理人，常年獲典範主管金獎、IDA 國際龍獎主管獎，重視制度與真誠溝通。",
          about, jsonld=[person_ld()])

    # EXPERTISE
    cards = ""
    for i,(t,d) in enumerate(SKILLS,1):
        cards += f'<div class="card"><div class="k">{i:02d}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
    exp = ('<section class="phero"><div class="wrap"><span class="eyebrow">專業能力</span>'
           '<h1>以人為本的<span class="g">管理實務</span></h1>'
           '<p class="lede">涵蓋團隊、績效、人才與專業知識。</p></div></section>'
           f'<section class="sec"><div class="wrap"><div class="grid">{cards}</div></div></section>')
    shell("/expertise", f"專業能力｜{BRAND}",
          "鄭志弘的專業能力：團隊管理、績效激勵與執行、活動企劃、人才招募、培訓發展、業務推動，以及多項金融與保險專業證照。", exp)

    # LEADERSHIP
    lc = ""
    for t,d,tag in PORTFOLIO:
        lc += f'<div class="card"><span class="tag">{esc(tag)}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
    lead = ('<section class="phero"><div class="wrap"><span class="eyebrow">領導成效</span>'
            '<h1>策略、創新與<span class="g">人才培育</span></h1>'
            '<p class="lede">在不同面向上的實務成果。</p></div></section>'
            f'<section class="sec"><div class="wrap"><div class="grid two">{lc}</div></div></section>')
    shell("/leadership", f"領導成效｜{BRAND}",
          "鄭志弘的領導成效：高資產市場策略、跨界管理模組研發、數位賦能與 AI 導入、系統化實戰培訓（OJT）等實務成果。", lead)

    # CONTACT
    mail_line = f'<p class="lede">Email：<a class="g" href="mailto:{EMAIL}">{EMAIL}</a></p>' if EMAIL else ""
    cbtn = f'<a class="btn p" href="{CAL}" target="_blank" rel="noopener">{ICON_CAL}預約諮詢</a>' if CAL else ""
    contact = ('<section class="phero"><div class="wrap"><span class="eyebrow">與我聯繫</span>'
               '<h1>一起聊聊<span class="g">未來坦途</span></h1>'
               '<p class="lede">如果您正在尋找值得託付的領導者與事業夥伴，或對保險行業有興趣，歡迎與我聯繫。</p>'
               + mail_line + f'<div class="cta">{cbtn}</div>'
               + f'<div class="socials">{social_icons()}</div></div></section>')
    shell("/contact", f"與我聯繫｜{BRAND}",
          "與鄭志弘聯繫：透過 Email 或 Google 日曆預約一對一諮詢時段，聊聊團隊經營、職涯發展與保險規劃。", contact)

    # robots / sitemap / llms
    open(os.path.join(OUT,"robots.txt"),"w",encoding="utf-8").write(
"""User-agent: *
Allow: /
Disallow: /admin

User-agent: GPTBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-Web
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: %s/sitemap.xml
""" % SITE)
    sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in ["/","/about","/expertise","/leadership","/notes","/media","/offers","/contact"]:
        loc=SITE+("/" if u=="/" else u)
        pr="1.0" if u=="/" else ("0.8" if u in ("/about","/notes") else "0.6")
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT,"sitemap.xml"),"w",encoding="utf-8").write("\n".join(sm)+"\n")
    open(os.path.join(OUT,"llms.txt"),"w",encoding="utf-8").write(
f"""# {BRAND}（{ALT}）｜{TAGLINE}

> 個人品牌網站。{BRAND}，投身保險業逾三十載的資深業務協理與專業經理人，專注組織發展、績效管理、人才招募與培訓發展。

## 網站頁面
- [首頁]({SITE}/): 核心定位與理念總覽。
- [關於我]({SITE}/about): 三十年管理歷程、理念與獲獎（典範主管金獎、IDA 國際龍獎主管獎）。
- [專業能力]({SITE}/expertise): 團隊管理、績效激勵、人才招募、培訓發展、業務推動與專業證照。
- [領導成效]({SITE}/leadership): 高資產市場策略、跨界管理模組研發、數位與 AI 導入、系統化實戰培訓（OJT）。
- [知識筆記]({SITE}/notes): 管理與保險相關文章。
- [媒體相關]({SITE}/media): 媒體報導連結。
- [優惠連結]({SITE}/offers): 活動與優惠資訊。
- [與我聯繫]({SITE}/contact): 可透過 Email 或線上預約一對一諮詢。

## 備註
- 內容為個人管理經驗分享，非投資建議或收益保證。
""")
    print("EMAIL:",bool(EMAIL),"CAL:",bool(CAL),"files:",len(os.listdir(OUT)))

if __name__=="__main__":
    build()
