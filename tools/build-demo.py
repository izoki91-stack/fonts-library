#!/usr/bin/env python3
"""
build-demo.py — توليد صفحة العرض demo/index.html من fonts.json و css/fonts.css

الاستخدام:
    python3 tools/build-demo.py

الصفحة الناتجة مكتفية ذاتياً (تتضمن @font-face والأنماط مضمّنة) لذا تعمل
حتى عند فتحها مباشرة من نظام الملفات دون خادم.
"""

import json
import os
import html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def weight_label(font):
    if font["variable"]:
        lo, hi = font["weights"][0], font["weights"][-1]
        return f"متغير {lo}–{hi}"
    return "أوزان: " + "، ".join(str(w) for w in font["weights"])


def card(font):
    fam = html.escape(font["family"])
    cls = html.escape(font["class"])
    cat = "عربي" if font["category"] == "arabic" else "لاتيني"
    styles = "، ".join(font["styles"])
    var_badge = '<span class="badge var">متغيّر</span>' if font["variable"] else ""

    return f"""      <article class="card">
        <div class="card-top">
          <h3 class="fname">{html.escape(font["name"])}</h3>
          <code class="fclass" title="انسخ اسم الصنف">{cls}</code>
        </div>
        <p class="fam">{fam}</p>
        <p class="sample" dir="rtl" style="font-family:'{fam}'">وَقُل رَّبِّ زِدْنِي عِلْمًا</p>
        <p class="sample-sub" dir="rtl" style="font-family:'{fam}'">الخَطُّ العَرَبِيُّ فَنٌّ تَطَوَّرَ عَبْرَ القُرُون — ٠١٢٣٤٥٦٧٨٩</p>
        <p class="latin" style="font-family:'{fam}'">The quick brown fox jumps over the lazy dog — 0123456789</p>
        <div class="meta">
          <span class="tag">{cat}</span>
          <span class="tag">{html.escape(font["type"])}</span>
          <span class="tag">{weight_label(font)}</span>
          <span class="tag">الأنماط: {styles}</span>
          {var_badge}
          <button class="copy" data-copy="{cls}">نسخ الصنف</button>
        </div>
      </article>"""


def build():
    data = load_json(os.path.join(ROOT, "fonts.json"))
    with open(os.path.join(ROOT, "css", "fonts.css"), encoding="utf-8") as f:
        fonts_css = f.read()

    fonts = data["fonts"]
    arabic = [f for f in fonts if f["category"] == "arabic"]
    latin = [f for f in fonts if f["category"] == "latin"]
    n_files = sum(len(f["files"]) for f in fonts)

    arabic_html = "\n".join(card(f) for f in arabic)
    latin_html = "\n".join(card(f) for f in latin)

    doc = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(data["name"])} — معاينة الخطوط</title>
<style>
/* ==== @font-face مستنسخة من css/fonts.css (لتعمل الصفحة بلا خادم) ==== */
{fonts_css}

/* ==== أنماط صفحة العرض ==== */
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  font-family: "Cairo", "Tajawal", system-ui, sans-serif;
  background: #f7f5f1;
  color: #23211d;
  line-height: 1.7;
}}
header {{
  background: #1f2937;
  color: #f8fafc;
  padding: 56px 24px 48px;
  text-align: center;
}}
header h1 {{ font-family: "Amiri", serif; font-size: 2.6rem; margin: 0 0 10px; font-weight: 700; }}
header p {{ margin: 0 auto; max-width: 640px; opacity: .85; font-size: 1.05rem; }}
.stats {{
  display: inline-flex; gap: 18px; margin-top: 22px; flex-wrap: wrap; justify-content: center;
}}
.stats span {{
  background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.22);
  padding: 6px 16px; border-radius: 999px; font-size: .9rem;
}}
main {{ max-width: 1200px; margin: 0 auto; padding: 40px 20px 70px; }}
.group-title {{
  font-family: "Amiri", serif; font-size: 1.7rem; margin: 34px 0 6px;
  border-right: 4px solid #b45309; padding-right: 14px;
}}
.group-sub {{ margin: 0 0 22px; opacity: .65; font-size: .95rem; }}
.grid {{
  display: grid; gap: 20px;
  grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
}}
.card {{
  background: #fff; border: 1px solid #e7e2d9; border-radius: 14px;
  padding: 20px 22px; display: flex; flex-direction: column; gap: 4px;
  transition: box-shadow .2s, transform .2s;
}}
.card:hover {{ box-shadow: 0 8px 26px rgba(31,41,55,.12); transform: translateY(-3px); }}
.card-top {{ display: flex; align-items: baseline; justify-content: space-between; gap: 10px; }}
.fname {{ margin: 0; font-size: 1.35rem; font-weight: 700; }}
.fam {{ margin: 0; opacity: .55; font-size: .82rem; direction: ltr; text-align: right; }}
.sample {{ font-size: 1.9rem; margin: 14px 0 2px; line-height: 2; }}
.sample-sub {{ font-size: 1.05rem; margin: 0; opacity: .75; }}
.latin {{ font-size: .95rem; margin: 8px 0 0; opacity: .6; direction: ltr; text-align: left; }}
.meta {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 14px; align-items: center; }}
.tag {{
  background: #f1ede4; color: #57534e; font-size: .72rem;
  padding: 3px 9px; border-radius: 6px;
}}
.badge {{ font-size: .72rem; padding: 3px 9px; border-radius: 6px; background: #dcfce7; color: #166534; }}
.badge.var {{ background: #dbeafe; color: #1e40af; }}
.copy {{
  margin-right: auto; cursor: pointer; border: 1px solid #d6d0c4; background: #fff;
  font-family: inherit; font-size: .78rem; padding: 5px 12px; border-radius: 7px; color: #44403c;
}}
.copy:hover {{ background: #f5f2ea; }}
.copy.done {{ background: #166534; color: #fff; border-color: #166534; }}
footer {{
  text-align: center; padding: 30px 20px 44px; opacity: .6; font-size: .88rem;
}}
footer a {{ color: #92400e; }}
</style>
</head>
<body>
<header>
  <h1>{html.escape(data["name"])}</h1>
  <p>{html.escape(data["description"])}</p>
  <div class="stats">
    <span>{len(fonts)} خطاً</span>
    <span>{n_files} ملف TTF</span>
    <span>رخصة OFL 1.1</span>
    <span>جاهزة للويب</span>
  </div>
</header>
<main>
  <h2 class="group-title">الخطوط العربية</h2>
  <p class="group-sub">مرتّبة من النسخ الكلاسيكي إلى الخطوط الحديثة والزخرفية.</p>
  <div class="grid">
{arabic_html}
  </div>

  <h2 class="group-title">الخطوط اللاتينية</h2>
  <p class="group-sub">خطوط لاتينية مقترنة للاستخدام مع النصوص العربية في المشاريع ثنائية اللغة.</p>
  <div class="grid">
{latin_html}
  </div>
</main>
<footer>
  الخطوط من <a href="{data["source"]}">google/fonts</a> ومرخّصة برخصة
  <a href="https://openfontlicense.org/">SIL Open Font License 1.1</a>.
</footer>
<script>
  document.querySelectorAll('.copy').forEach(function (btn) {{
    btn.addEventListener('click', function () {{
      var text = btn.getAttribute('data-copy');
      function ok() {{
        btn.textContent = 'تم النسخ ✓'; btn.classList.add('done');
        setTimeout(function () {{ btn.textContent = 'نسخ الصنف'; btn.classList.remove('done'); }}, 1500);
      }}
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(text).then(ok, ok);
      }} else {{ ok(); }}
    }});
  }});
</script>
</body>
</html>
"""

    out = os.path.join(ROOT, "demo", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"✓ تم توليد {out}  ({len(doc) // 1024} ك.ب)")


if __name__ == "__main__":
    build()
