# 🔤 Font Specimen — نمایه فونت‌های فارسی و انگلیسی

یک وب‌اپلیکیشن تک‌فایلی و آفلاین برای جست‌وجو، مقایسه و دسته‌بندی بیش از **۴۵۰ فونت فارسی (۱۶۴) و انگلیسی (۲۹۰)** است. در تب اول (**نمایه فونت‌ها**) می‌توانید فونت‌ها را بر اساس دسته‌بندی و نوع مجوز مرور کنید و در تب دوم (**متن من**) عبارت دلخواه خود را با وزن‌ها و اندازه‌های مختلف آزمایش نمایید. همچنین امکان ساخت تا ۱۰ دسته در **⭐ گلچین من** (با خروجی/ورودی JSON) و قابلیت **➕ افزودن فونت** توسط کاربر به همراه خروجی استاندارد برای پیشنهاد فونت‌های جدید در اپ تعبیه شده است.

- 🌐 **نسخه آنلاین (GitHub Pages):** [https://chilaboard.github.io/Font-Specimen/](https://chilaboard.github.io/Font-Specimen/)
- 📖 **دفترچه راهنمای کاربر:** [docs/Font_Specimen_user_manual_app.pdf](docs/Font_Specimen_user_manual_app.pdf)
- 🖨️ **نسخه‌های چاپی (PDF):** پوشه [`print/`](docs/Font_Specimen_user_manual_app.pdf)

---

## 📸 تصاویر محیط برنامه

| نمای دسکتاپ (تم تیره — نمایه فونت‌ها) | آزمایشگاه تایپوگرافی (تم روشن — متن من) | نمای موبایل |
| :---: | :---: | :---: |
| ![نمای دسکتاپ تم تیره](docs/img/dark-tab1.png) | ![نمای روشن تب متن من](docs/img/light-tab2.png) | ![نمای موبایل](docs/img/mobile-view.png) |

---

## ⚙️ نحوه عملکرد و وضعیت مجوزها

- **ترتیب بارگذاری پیش‌نمایش فونت:**
  1. **فونت وب / مخزن:** بارگذاری زنده از Google Fonts یا فایل‌های موجود در پوشه `fonts/`.
  2. **فونت نصب‌شده روی سیستم:** تشخیص خودکار فونت‌های سیستم کاربر (شامل نام‌های معادل و پیشوند/پسوندهای رایج فارسی).
  3. **تصویر نمونه / نمایه برداری (SVG):** در صورتی که فونت تجاری باشد یا روی سیستم نصب نباشد، از نمایه‌های برداری `data/font_svgs.json` یا تصاویر `data/previews/` استفاده می‌شود.
- **برچسب‌های مجوز (License):** فونت‌ها با برچسب‌های **آزاد (`free`)**، **تجاری (`commercial`)**، **شخصی (`personal`)** و **نامشخص (`unknown`)** مشخص شده‌اند. با وجود بررسی لینک‌ها و مجوزها (گزارش کامل در [`data/fonts_links_report.md`](data/fonts_links_report.md))، ممکن است اطلاعات یا لینک برخی فونت‌های قدیمی همچنان ناقص باشد و نیاز به بازبینی داشته باشد.

---

## 🤝 مشارکت و پیشنهاد فونت جدید

برای پیشنهاد فونت جدید یا تکمیل اطلاعات فونت‌های جاافتاده:
1. در وب‌اپلیکیشن روی دکمه **➕ افزودن فونت** کلیک کرده و مشخصات فونت (نام، لینک صفحه رسمی خرید/دانلود، مجوز، زبان و دسته‌بندی) را وارد کنید.
2. دکمه **⬇ خروجی فونت‌های من** را بزنید تا فایل `user_fonts_YYYY-MM-DD.json` دانلود شود.
3. فایل JSON خروجی را از طریق ثبت یک **Issue** یا ارسال **Pull Request** در همین مخزن به اشتراک بگذارید.

---

## 🛠️ راهنمای توسعه‌دهندگان

- **`data/fonts_fa.json` و `data/fonts_en.json`:** شامل `categories` (دسته‌ها و زیردسته‌ها) و آرایه `fonts` با فیلدهای `id`، `name`، `category`، `sub`، `equivalents`، `styles` (`label`, `css_family`, `weight`, `italic`)، `license`، `license_note`، `web`، `download_url`، `buy_url` و `needs_review`.
- **`config_fonts.json` و `template_fonts.html`:** تنظیمات عنوان، نمونه‌متن‌ها و قالب تک‌فایلی HTML/CSS/JS اپلیکیشن.

```bash
# ۱. اعتبارسنجی ساختار و داده‌های JSON
python tools/validate_fonts.py

# ۲. تولید یا به‌روزرسانی نمایه‌های برداری فونت‌ها (data/font_svgs.json)
python tools/make_font_svgs.py

# ۳. ساخت باندل نهایی و خروجی HTML (dist/index.html و index.html)
python build_fonts.py
```

---

## 📄 مالکیت معنوی و مجوز

- **توسعه‌دهنده:** جواد بورقانی / چیلابرد ([@chilaboard](https://t.me/chilaboard)) — کد پروژه تحت مجوز **[MIT](LICENSE)** منتشر شده است.
- **نکته حقوقی:** نام فونت‌ها و علائم تجاری متعلق به طراحان و استودیوهای سازنده آن‌هاست. این مخزن فایل فونت‌های تجاری را بازنشر نمی‌کند و صرفاً لینک صفحه رسمی فروشنده یا مخزن اصلی هر فونت را ارائه می‌دهد.

---

## English Summary

**Font Specimen** is a self-contained, single-file web application for browsing, comparing, and bookmarking **450+ Persian and English fonts**. It features a categorized specimen index, a live "My Text" preview tab, multi-list collections (`⭐ گلچین من`) with JSON import/export, and a client-side **Add Font** tool that exports standard JSON entries for community contributions. Preview rendering falls back cleanly from web/repo fonts to local system fonts and pre-rendered SVG outlines (`data/font_svgs.json`). All font trademarks belong to their respective owners; commercial fonts are linked to official vendors and never redistributed.
