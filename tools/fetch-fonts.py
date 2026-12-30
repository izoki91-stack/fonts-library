#!/usr/bin/env python3
"""
fetch-fonts.py — تحميل ملفات الخطوط المفتوحة (OFL) من مستودع google/fonts
وإعادة توطينها في مجلد fonts/ مع تراخيصها.

الاستخدام:
    python3 tools/fetch-fonts.py

المصدر: https://github.com/google/fonts
يعتمد السكربت على أسماء الملفات الرسمية داخل مستودع google/fonts.
"""

import os
import sys
import urllib.parse
import urllib.request

RAW_BASE = "https://raw.githubusercontent.com/google/fonts/main/"

# كل خط: (مجلده في google/fonts، الأصول التي نريد تحميلها)
# "OFL.txt" تُحمَّل تلقائياً مع كل خط إن وُجدت.
FONTS = {
    # ── خطوط عربية ──────────────────────────────────────────────
    "amiri":            ["Amiri-Regular.ttf", "Amiri-Bold.ttf"],
    "cairo":            ["Cairo[slnt,wght].ttf"],
    "tajawal":          ["Tajawal-Regular.ttf", "Tajawal-Medium.ttf", "Tajawal-Bold.ttf"],
    "almarai":          ["Almarai-Regular.ttf", "Almarai-Bold.ttf"],
    "noto-naskh-arabic": ["NotoNaskhArabic[wght].ttf"],
    "noto-kufi-arabic":  ["NotoKufiArabic[wght].ttf"],
    "reem-kufi":        ["ReemKufi[wght].ttf"],
    "scheherazade-new": ["ScheherazadeNew-Regular.ttf", "ScheherazadeNew-Bold.ttf"],
    "harmattan":        ["Harmattan-Regular.ttf", "Harmattan-Bold.ttf"],
    "mada":             ["Mada[wght].ttf"],
    "changa":           ["Changa[wght].ttf"],
    "el-messiri":       ["ElMessiri[wght].ttf"],
    "markazi-text":     ["MarkaziText[wght].ttf"],
    "vazirmatn":        ["Vazirmatn[wght].ttf"],
    "lalezar":          ["Lalezar-Regular.ttf"],
    # ── خطوط لاتينية ────────────────────────────────────────────
    "inter":            ["Inter[opsz,wght].ttf"],
    "montserrat":       ["Montserrat[wght].ttf", "Montserrat-Italic[wght].ttf"],
    "poppins":          ["Poppins-Regular.ttf", "Poppins-Bold.ttf"],
    "open-sans":        ["OpenSans[wdth,wght].ttf"],
}

# مجلد google/fonts لكل خط (قد يختلف عن اسم الخط المعروض)
GOOGLE_DIR = {
    "amiri": "amiri",
    "cairo": "cairo",
    "tajawal": "tajawal",
    "almarai": "almarai",
    "noto-naskh-arabic": "notonaskharabic",
    "noto-kufi-arabic": "notokufiarabic",
    "reem-kufi": "reemkufi",
    "scheherazade-new": "scheherazadenew",
    "harmattan": "harmattan",
    "mada": "mada",
    "changa": "changa",
    "el-messiri": "elmessiri",
    "markazi-text": "markazitext",
    "vazirmatn": "vazirmatn",
    "lalezar": "lalezar",
    "inter": "inter",
    "montserrat": "montserrat",
    "poppins": "poppins",
    "open-sans": "opensans",
}

LICENSE_DIR = "licenses"
FONTS_DIR = "fonts"


def fetch(url: str, dest: str) -> None:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "fetch-fonts.py"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if len(data) < 100:
        raise RuntimeError(f"ملف صغير بشكل مريب: {url} ({len(data)} بايت)")
    with open(dest, "wb") as f:
        f.write(data)
    print(f"  ✓ {dest}  ({len(data) // 1024} ك.ب)")


def main() -> int:
    ok, fail = 0, 0
    for name, files in FONTS.items():
        gdir = GOOGLE_DIR[name]
        print(f"\n[{name}]")
        for fname in files:
            url = RAW_BASE + urllib.parse.quote(f"ofl/{gdir}/{fname}")
            try:
                fetch(url, os.path.join(FONTS_DIR, name, fname))
                ok += 1
            except Exception as e:
                print(f"  ✗ {fname}: {e}")
                fail += 1
        # رخصة الخط
        try:
            url = RAW_BASE + urllib.parse.quote(f"ofl/{gdir}/OFL.txt")
            fetch(url, os.path.join(LICENSE_DIR, f"{name}-OFL.txt"))
        except Exception as e:
            print(f"  ✗ ترخيص {name}: {e}")

    print(f"\nتم: {ok} ملف ناجح، {fail} فاشل")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
