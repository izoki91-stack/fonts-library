<div dir="rtl">

# مكتبة الخطوط المفتوحة

<div dir="ltr" align="center">

**Open Fonts Library**

</div>

مجموعة منتقاة من **الخطوط العربية واللاتينية المفتوحة المصدر**، مرخّصة برخصة
[SIL Open Font License 1.1](https://openfontlicense.org/)، جاهزة للاستخدام في الويب
والتطبيقات دون قيود تجارية.

تحتوي المكتبة على **19 خطاً** و**27 ملف TTF** بوزن إجمالي نحو **9 ميغابايت**،
مع ملف CSS جاهز وصفحة معاينة تفاعلية تعرض كل خط بنموذج حيّ.

## لقطة شاشة

![معاينة صفحة الخطوط](screenshot.png)

## روابط حيّة

- المستودع: <https://github.com/izoki91-stack/fonts-library>
- المعاينة المباشرة (GitHub Pages): <https://izoki91-stack.github.io/fonts-library/demo/>

---

## المحتويات

```
fonts-library/
├── fonts/                 # ملفات الخطوط (TTF)
│   ├── amiri/
│   ├── cairo/
│   ├── tajawal/
│   ├── almarai/
│   ├── noto-naskh-arabic/
│   ├── noto-kufi-arabic/
│   ├── reem-kufi/
│   ├── scheherazade-new/
│   ├── harmattan/
│   ├── mada/
│   ├── changa/
│   ├── el-messiri/
│   ├── markazi-text/
│   ├── vazirmatn/
│   ├── lalezar/
│   ├── inter/
│   ├── montserrat/
│   ├── poppins/
│   └── open-sans/
├── css/
│   └── fonts.css          # قواعد @font-face + أصناف مساعدة .font-*
├── demo/
│   └── index.html         # صفحة معاينة تفاعلية لكل الخطوط
├── licenses/              # رخصة OFL الخاصة بكل خط
├── tools/
│   ├── fetch-fonts.py     # إعادة تحميل الخطوط من google/fonts
│   └── build-demo.py      # إعادة توليد صفحة العرض
├── fonts.json             # البيانات الوصفية لكل الخطوط
├── screenshot.png         # لقطة صفحة المعاينة
├── LICENSE                # ترخيص الكود (MIT)
└── README.md
```

## الخطوط المتوفرة

| الخط | الاسم اللاتيني | الفئة | الأوزان |
|------|----------------|-------|---------|
| أميري | Amiri | عربي — نسخ | 400، 700 |
| القاهرة | Cairo | عربي — حديث | متغير 200–1000 |
| تجوّل | Tajawal | عربي — حديث | 400، 500، 700 |
| المراعي | Almarai | عربي — حديث | 400، 700 |
| نوتو نسخ | Noto Naskh Arabic | عربي — نسخ | متغير 400–700 |
| نوتو كوفي | Noto Kufi Arabic | عربي — كوفي | متغير 100–900 |
| ريم كوفي | Reem Kufi | عربي — كوفي زخرفي | متغير 400–700 |
| شهرزاد | Scheherazade New | عربي — نسخ كلاسيكي | 400، 700 |
| هرمتان | Harmattan | عربي — إفريقي/عربي | 400، 700 |
| مada | Mada | عربي — حديث | متغير 200–900 |
| تشانغا | Changa | عربي — كوفي مكثف | متغير 200–800 |
| المسيري | El Messiri | عربي — حديث | متغير 400–700 |
| مركزي | Markazi Text | عربي — نسخ للنصوص الطويلة | متغير 400–700 |
| وزیرمتن | Vazirmatn | عربي/فارسي — حديث | متغير 100–900 |
| لاله‌زار | Lalezar | عربي — عنوان/زخرفي | 400 |
| إنتر | Inter | لاتيني — حديث | متغير 100–900 |
| مونتسرات | Montserrat | لاتيني — هندسي | متغير 100–900 (+مائل) |
| بوببنز | Poppins | لاتيني — هندسي | 400، 700 |
| أوبن سانس | Open Sans | لاتيني — حديث | متغير 300–800 |

## البدء السريع

### ١. ربط المكتبة في مشروعك

انسخ مجلد `fonts/` وملف `css/fonts.css` إلى مشروعك، ثم:

```html
<link rel="stylesheet" href="css/fonts.css">
```

### ٢. استخدام خط في CSS

```css
/* باسم العائلة */
h1 {
  font-family: "Amiri", serif;
  font-weight: 700;
}

/* أو بالصنف المساعد الجاهز */
<p class="font-cairo">نص بخط القاهرة</p>
```

### ٣. الخطوط المتغيرة (Variable Fonts)

الخطوط التي تظهر في الجدول بعبارة «متغير» تدعم كل الأوزان ضمن النطاق المحدد
بملف واحد، مثلاً خط القاهرة:

```css
.title {
  font-family: "Cairo", sans-serif;
  font-weight: 850;   /* أي قيمة بين 200 و1000 */
}
```

### ٤. معاينة الخطوط

افتح `demo/index.html` في المتصفح مباشرة، أو عبر خادم محلي:

```bash
python3 -m http.server 8000
# ثم افتح http://localhost:8000/demo/
```

## إعادة تحميل الخطوط

الخطوط محمّلة من المستودع الرسمي [google/fonts](https://github.com/google/fonts).
لإعادة التحميل أو التحديث لاحقاً:

```bash
python3 tools/fetch-fonts.py    # يعيد تنزيل الخطوط والتراخيص
python3 tools/build-demo.py    # يعيد توليد صفحة العرض
```

لإضافة خط جديد: أضف مدخله في `tools/fetch-fonts.py` (باسم مجلده وملفاته)، ثم
حدّث `fonts.json` و `css/fonts.css`.

## الرفع إلى GitHub

### الخيار الأول: سطر الأوامر (موصى به)

```bash
cd fonts-library
git init
git add .
git commit -m "Initial commit: 19 خطاً عربياً ولاتينياً برخصة OFL"
git branch -M main
git remote add origin https://github.com/<اسم-المستخدم>/fonts-library.git
git push -u origin main
```

### الخيار الثاني: الرفع عبر واجهة الويب

1. افتح [github.com/new](https://github.com/new) وأنشئ مستودعاً باسم `fonts-library`.
2. اختر **Add file ← Upload files**.
3. اسحب مجلدات `fonts/` و `css/` و `demo/` وملفات `licenses/` و `tools/` و `fonts.json` و `LICENSE` و `README.md`.
4. اضغط **Commit changes**.

> الحجم الإجمالي نحو 9 ميغابايت، وهو ضمن حدود الرفع عبر الويب.

### نشر صفحة المعاينة على GitHub Pages

1. في المستودع: **Settings ← Pages**.
2. اختر **Source: Deploy from a branch** والفرع `main` والمجلد `/ (root)`.
3. احفظ، ثم افتح الرابط:
   `https://<اسم-المستخدم>.github.io/fonts-library/demo/`

### استخدام الخطوط من CDN عبر jsDelivr

يمكن الإشارة إلى الملفات مباشرة بعد النشر دون استنساخ المستودع:

```css
@font-face {
  font-family: "Cairo";
  src: url("https://cdn.jsdelivr.net/gh/<اسم-المستخدم>/fonts-library@main/fonts/cairo/Cairo[slnt,wght].ttf")
       format("truetype");
}
```

## الترخيص

<div dir="ltr">

- **الخطوط:** كل خط مرخّص برخصة [SIL Open Font License 1.1](https://openfontlicense.org/)،
  وتجد نسخة الترخيص الخاصة بكل خط في مجلد `licenses/`.
- **الكود** (ملفات CSS وHTML والأدوات في `tools/`): مرخّص برخصة [MIT](LICENSE).

</div>

صُنعت هذه المكتبة لتجمع خطوطاً مفتوحة جاهزة للمشاريع العربية على الويب.

</div>
