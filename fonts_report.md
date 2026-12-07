# گزارش استخراج و مستندسازی فونت‌ها (`fonts_report.md`)

**تاریخ تولید:** ۲۰۲۶-۱۲-۰۷  
**منابع:** `Font_Specimen_Persian.pdf` و `Font_Specimen_English.pdf`  

---

## ۱. آمار کلی فایل‌ها

### الف) فونت‌های فارسی (`data/fonts_fa.json`)
* **تعداد دسته‌های اصلی:** ۶ دسته
* **تعداد زیرمجموعه‌ها:** ۹ زیرمجموعه
* **تعداد فونت‌های استخراج‌شده از PDF:** ۱۱۳ خانواده فونت یکتا (پس از حذف مورد تکراری)
* **تعداد فونت‌های اضافه‌شده از تحقیق (Phase 3):** ۲۰ خانواده فونت (فونت `Shabnam` به دلیل وجود قبلی در PDF مجدداً اضافه نشد)
* **مجموع کل فونت‌ها در `fonts_fa.json`:** ۱۳۳ خانواده فونت

| دسته اصلی | زیرمجموعه | تعداد فونت (PDF) | تعداد فونت (تحقیق) | جمع کل |
| :--- | :--- | :---: | :---: | :---: |
| ساده، مدرن و رابط کاربری | مدرن، مینیمال و رابط کاربری استاندارد | ۱۴ | ۱۲ | ۲۶ |
| کتابی، رسمی و متنی | نسخ کتابی، متنی و رسمی | ۲۲ | ۴ | ۲۶ |
| تیتر و سرتیتر | تیترهای ضخیم و سرتیترهای مطبوعاتی | ۱۷ | ۲ | ۱۹ |
| دستنویس و تحریری | دستخط ساده، خودکار و تحریری | ۹ | ۰ | ۹ |
| خوشنویسی سنتی و اصیل | نستعلیق و شکسته نستعلیق | ۷ | ۰ | ۷ |
| خوشنویسی سنتی و اصیل | ثلث و نسخ هنری | ۶ | ۰ | ۶ |
| خوشنویسی سنتی و اصیل | رقعه و سبک عربی-تزئینی | ۶ | ۰ | ۶ |
| خوشنویسی سنتی و اصیل | کوفی و هندسی مدرن | ۹ | ۱ | ۱۰ |
| فانتزی، هنری و تزئینی | توخالی، سایه‌دار و قاب‌دار | ۶ | ۰ | ۶ |
| فانتزی، هنری و تزئینی | فانتزی، هنری و نمایشی | ۱۷ | ۱ | ۱۸ |

### ب) فونت‌های انگلیسی (`data/fonts_en.json`)
* **تعداد دسته‌های اصلی:** ۶ دسته
* **تعداد زیرمجموعه‌ها:** ۱۲ زیرمجموعه (۸ زیرمجموعه در دسته Script & Handwriting و ۴ زیرمجموعه در دسته Decorative؛ سایر دسته‌ها بدون زیرمجموعه هستند)
* **تعداد فونت‌های استخراج‌شده از PDF:** ۲۰۲ خانواده فونت (پس از ادغام وزن‌های خانواده `WindleshamPro`)

| دسته اصلی | تعداد زیرمجموعه | تعداد فونت |
| :--- | :---: | :---: |
| ساده و مدرن (`Sans Serif`) | ۰ | ۵۱ |
| رسمی، کلاسیک و کتابی (`Serif`) | ۰ | ۴۸ |
| تیترهای ضخیم و کوبنده (`Display / Heavy`) | ۰ | ۳۱ |
| دستنویس و خوشنویسی (`Script & Handwriting`) | ۸ | ۴۰ |
| فانتزی و تزئینی (`Decorative`) | ۴ | ۱۶ |
| هم‌عرض، کدنویسی و ماشین‌تحریری (`Monospace`) | ۰ | ۱۶ |

---

## ۲. موارد تکراری و ادغام‌شده

1. **`B Traffic` در `Font_Specimen_Persian.pdf`:**
   * این فونت هم در صفحه ۲ و هم در صفحه ۳ فایل PDF فارسی تکرار شده بود که مطابق دستورالعمل تنها **یک بار** در `fonts_fa.json` ثبت شد.
2. **`Shabnam` در مرحله افزودن فونت‌های جدید (`fonts_fa.json`):**
   * از آنجا که فونت `Shabnam` پیش‌تر در صفحه ۱ PDF فارسی استخراج شده بود، در مرحله Phase 3 مجدداً به فایل اضافه نشد تا از تکرار جلوگیری شود.
3. **خانواده `WindleshamPro` در `Font_Specimen_English.pdf`:**
   * در صفحه ۱۱ PDF انگلیسی، اوزان مختلف این فونت (`WindleshamPro` تا `WindleshamPro 6` به همراه نسخه‌های Italic) در ردیف‌های مجزا درج شده بودند که همگی به صورت **یک آبجکت واحد** با نام `"WindleshamPro"` و آرایه‌ای از سبک‌ها (`styles`) ادغام شدند.

---

## ۳. نکات مبهم و ساختاری در فایل‌های PDF

* **نبود زیرمجموعه در برخی دسته‌های PDF انگلیسی:** دسته‌های `Sans Serif`، `Serif`، `Display / Heavy` و `Monospace` در PDF انگلیسی فاقد سرفصل زیرمجموعه هستند؛ بنابراین در ساختار JSON مقدار `"subs": []` و در آبجکت فونت‌های آن‌ها `"sub": null` ثبت شده است.
* **فونت‌های سری `B`، `IR` و `Mj` در PDF فارسی:** بخش قابل توجهی از فونت‌های قدیمی فارسی در PDF مربوط به مجموعه‌های `B` (برنارایانه)، مشتقات `IR` و سری `Mj` (مجموعه مریم/شریف) هستند که فاقد وب‌سایت رسمی توزیع یا لایسنس استاندارد بین‌المللی‌اند.
* **نام‌های خاص در PDF فارسی:** فونت‌هایی مانند `A-bad kh@t2`، `leyla`، `karbalaei` و `Persian-kereshmeh` بدون ذکر نام طراح یا ناشر رسمی در نمونه چاپی آمده‌اند.

---

## ۴. فهرست فونت‌های نیازمند بازبینی (`needs_review: true`)

### الف) در فایل فارسی (`fonts_fa.json` — ۸۹ فونت)
* **سری B (فاقد لایسنس بازتوزیع مشخص):** `B Yekan`, `B Traffic`, `B Koodak`, `B Homa`, `B Nazanin`, `B Lotus`, `B Mitra`, `B Zar`, `B Yagut`, `B Badr`, `B Compset`, `B Ferdosi`, `B Shiraz`, `B Mashhad`, `B Karim`, `B Baran`, `B Sara`, `B Salamat`, `B Davat`, `B Nikoo`, `B Sahar`, `B Mah`, `B thulth`, `B Arabic Style`, `B Fantezy`, `B Sepideh`, `B Niki Outline`, `B Majid Shadow`, `B Tawfig Outline`, `B Kaj`, `B Rose`, `B Zaman`, `B Elm`, `B Bardiya`, `B Aseman`, `B Hamid`, `B Esfehan`, `B Elham`, `B Farnaz`, `B Arshia`, `B Tabassom`, `B Shadi`, `B Kamran`, `B Nasim`, `B Helal`, `B Narenj`, `B Setareh`, `B Kidnap`, `B Sina`.
* **سری IR و A و MRT (مشتقات فاقد منبع رسمی واحد):** `IRAban`, `IRNaskh`, `IRNarges`, `IRPooya`, `IRKhorasan`, `IRMomtaz`, `IRAmir`, `IREntezar`, `IRDast Nevis`, `A Thuluth`, `IR Sols`, `IRMaryam`, `IRZeytoon`, `MRT_Faraz`.
* **سری Mj (مجموعه مریم — نیازمند بررسی حقوقی):** `Mj_Saadi`, `Mj_Typographer`, `Mj_Casablanca`, `Mj_Tehran`, `Mj_Matin`, `Mj_Newspaper`, `Mj_Sahafa`, `Mj_Egypt`, `Mj_Lebanon`, `Mj_Ghalam-1`, `Mj_Ghalam-2`, `Mj_Sayeh-1`, `Mj_Sayeh-2`, `Mj_Sayeh-3`, `Mj_Zohal`, `Mj_Samra`, `Mj_Tunisia`, `Mj_Promoter`, `Mj_Liner Print-out`, `Mj_Moshfegh`, `Mj_Cordoba`, `Mj_Granada`, `Mj_Afaaq`, `Mj_Jordan`, `Mj_Sudan`, `Mj_Qatar`, `Mj_Jamshid`, `Mj_Bomba`, `Mj_Mandana`, `Mj_Freehand`, `Mj_Beirut`, `Mj_Vanilla`, `Mj_Bita`, `Mj_Dalal`, `Mj_Digital Arabia`, `Mj_Parand`, `Mj_Takhteh`.
* **سایر فونت‌های فارسی نیازمند بررسی ناشر/لایسنس:** `Diba`, `Ordibehesht`, `Karbalaei`, `A-bad kh@t2`, `leyla`, `Shekasteh_Beta`, `Dima Shekasteh Free`, `Persian-kereshmeh`, `Mola`, `WinSoft Thuluth Pro`, `Cinema`, `DimaBaloo`, `DimaBina`, `Poonak`, `Virgoul`.

### ب) در فایل انگلیسی (`fonts_en.json` — ۳ فونت)
* `Convection` (فونت اختصاصی رابط کاربری مایکروسافت/ایکس‌باکس بدون لینک خرید عمومی)
* `SAN ANDREAS` (فاقد ناشر یا مخزن رسمی مشخص)
* `Wandohope` (فاقد ناشر یا مخزن رسمی مشخص)
