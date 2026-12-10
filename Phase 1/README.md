# فاز اول: تعیین موضوع، معماری سیستم و درخواست ارائه پیشنهاد پروژه (RFP)
### Mechanical Vibrations Startup Simulation Project — Phase 1

**وضعیت فاز:** هم‌ترازی و به‌روزرسانی کامل گزارش دوصفحه‌ای موضوع (`Startup_Sharifi_Ph1_Report.*`)، سند ۹+۱بندی `RFP` (`RFP-SAVD-1405-01-R2`)، کاتالوگ مستندات پشتیبان `SAVD` و بسته تحویلی محلی `../Deliverables_RAR/Startup_Sharifi_Ph1.rar` (خارج از گیت طبق [`../DIRECTORY_PROTOCOL.md`](../DIRECTORY_PROTOCOL.md)) بر پایه معماری منجمدشده **میراسا (`Mirasa SAVD — Set B, 960.0 mm`)** و تاریخ مبنای یکپارچه **`۱۴۰۵/۰۹/۱۲`** (مهلت اولیه فاز اول: `۱۴۰۵/۰۸/۰۱`؛ مهلت فاز دوم: `۱۴۰۵/۰۹/۱۹`؛ بازبینی عملیاتی `OpEx`: `۱۴۰۵/۰۹/۱۷`). سوابق تاریخی تحویل `۱۴۰۵/۰۹/۰۲` (`PZT 1,350 MT`) صرفاً در بایگانی نگهداری می‌شوند.  
**استاد درس:** جناب آقای دکتر عقیل یوسفی‌کما | **دستیاران آموزشی:** مهندس مجردی، مهندس پورمند  
**نام شرکت / استارت‌آپ:** **میراسا (`Mirasa`)**  
**عنوان رسمی طرح (نسخه بازنگری‌شده `RFP-SAVD-1405-01-R2`):** طراحی و ساخت میله بورینگ و تراشکاری ساکن با جاذب ارتعاش مکانیکی-الاستومری قابل تنظیم و راهنمای سنسوری `FFT`  
*(Design of a Smart Tunable Vibration-Damped Boring/Turning Bar — Mirasa SAVD)*  
**مستندات مرجع رسمی و وضعیت پروژه:** [`../00_Guidelines & References/Startup_Ph1_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph1_Guidelines.pdf) | [`RFP (Request For Proposal).docx`](../00_Guidelines%20%26%20References/RFP%20%28Request%20For%20Proposal%29.docx) | [`RFP-Form-Guide.md`](../00_Guidelines%20%26%20References/RFP-Form-Guide.md) | [`../STARTUP_STATUS_AND_ROADMAP_REPORT.md`](../STARTUP_STATUS_AND_ROADMAP_REPORT.md) | [`../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`](../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md)  
**نسخه‌های آرشیوشده پیشین:** `Phase 1/Archive/Pre_Upgrade_v1/` و `Phase 1/Archive/Legacy_Synthetic_Refs/`

---

## ۱. ساختار سازمانی و سمت‌های رسمی تیم (هم‌تراز با `Mirasa_Guidelines.md`)

| نام و نام خانوادگی | شماره دانشجویی | سمت سازمانی (Role) | حوزه پاسخ‌گویی و وظایف کلیدی | راه ارتباطی دانشگاهی |
| :--- | :---: | :--- | :--- | :--- |
| **سینا شریفی** (سرگروه) | `810603264` | **مدیرعامل (CEO)** | راهبری کلان، چشم‌انداز کسب‌وکار، جذب سرمایه، سند نهایی `RFB` و مذاکرات صنعت | `sharifi.s@ut.ac.ir` |
| **امیرعلی نویدی** | `810603319` | **مدیر ارشد فناوری (CTO)** | طراحی `CAD` (`Set B`)، شبیه‌سازی `ADAMS/MATLAB`، الگوریتم `FFT` و عملکرد فنی میرایی | `navidi.amirali@ut.ac.ir` |
| **محمد بشارت** | `810602279` | **مدیر ارشد عملیات و مالی (COO)** | ساخت مکانیکی، زنجیره تأمین، مدل مالی (`Financials.xlsx`) و تست‌های کارگاهی | `besharat.m@ut.ac.ir` |
| **ساقی اسدی** | `810603211` | **مدیر ارشد محصول (CPO)** | به‌روزرسانی `RFP`، ارگونومی تنظیم اپراتور، بنچمارک فنی رقبا و فرض‌های فنی باز | `asadi.s@ut.ac.ir` |
| **تهمینه ابویی** | `810603204` | **مدیر ارشد بازاریابی (CMO)** | بخش‌بندی و اندازه بازار، هویت بصری و لوگوی میراسا، بروشور و طراحی پیچ‌دک | `abouei.t@ut.ac.ir` |
| **آناهیتا کاکاوند** | `810603291` | **مدیر توسعه کسب‌وکار (CBDO)** | مشتریان اولویت‌دار (مپنا، صدرا و...)، تحلیل رقبا، قیمت‌گذاری و فروش `B2B` | `kakavand.a@ut.ac.ir` |

---

## ۲. وضعیت موجود فایل‌ها در `Phase 1/` (نسخه‌های فعال `SAVD Set B` و سوابق تاریخی)

### الف) نسخه‌های فعال بازنگری‌شده (`SAVD — Set B, 960.0 mm` | مبنای `۱۴۰۵/۰۹/۱۲`)
- [`Deliverables/Startup_Sharifi_Ph1_Report.pdf`](Deliverables/Startup_Sharifi_Ph1_Report.pdf) / `.tex` / `.docx` / `.md`: گزارش دوصفحه‌ای به‌روزشده معرفی موضوع بر پایه معماری `Mirasa SAVD Set B (960.0 mm)` (شامل جلد استاندارد دانشگاه تهران با ۶ شماره دانشجویی، «بسمه تعالی» در صفحه بعد از جلد، متن تمام‌سیاه `B Nazanin + Times New Roman`، بدون ارجاعات منسوخ `PZT`/`FPGA` و اصلاح `تهمینه ابویی`).
- [`Deliverables/Startup_Sharifi_Ph1_RFP.pdf`](Deliverables/Startup_Sharifi_Ph1_RFP.pdf) / `.tex` / `.docx` / `.md` (هم‌تراز با [`../Phase 2/References/Startup_Sharifi_Ph1_RFP_Mirasa_SAVD.pdf`](../Phase%202/References/Startup_Sharifi_Ph1_RFP_Mirasa_SAVD.pdf)): فرم ۹+۱بندی کامل مطابق تمپلیت رسمی دانشگاه تهران، شامل `حوزه پاسخ‌گویی` (`جدول ۱`)، `مسئول اصلی و حدود همکاری` (`جدول ۲` WBS)، ارجاعات `Den Hartog (1956)`، `Sims (2007)` و `Altintas & Weck (2004)` (§6)، مبنای قفل‌شده **`20% COO` (`4,210.99 MT` = `909.59 MT` فاز ۱ + `3,301.41 MT` فاز ۲؛ `4,328.27 MT` NRE اقتصادی؛ `11,438.28 MT` فاز ۳)**، ردیف ۶ بازاریابی **`0.00 MT`** در ۹ماهه (`41.63 MT` در فاز ۳ `OHD-010`)، خروج صریح **قالب سفارشی `FKM`** از بودجه پایه (`0.00 MT`)، ذخیره `1.20 MT` `MOQ`، دامنه کاربرد `L/D >= 6`، حذف کامل خطاهای `U+066B`/`U+066C` و `(ادامه)` در جداول شکسته.
- [`References/README_References_Catalog.md`](References/README_References_Catalog.md) و [`References/REFERENCES_INVENTORY_AND_ACCESS_STATUS.md`](References/REFERENCES_INVENTORY_AND_ACCESS_STATUS.md): کاتالوگ مستندات پشتیبان `SAVD Set B` با ارجاع به مرجع واحد (`SSOT`) در [`../Phase 2/CAD/`](../Phase%202/CAD/)، [`../Phase 2/Simulations/`](../Phase%202/Simulations/) و [`../Phase 2/References/`](../Phase%202/References/) (بدون تکرار فایل‌های باینری در `Phase 1/References/`).
- `../Deliverables_RAR/Startup_Sharifi_Ph1.rar` *(محلی / مستثنی از گیت)*: بسته تحویلی کامل فاز اول با نام سرگروه فعلی (`01_گزارش_موضوع_Report`، `02_درخواست_پروپوزال_RFP` و `03_مستندات_پشتیبان_References`؛ جزئیات در [`../Deliverables_RAR/README.md`](../Deliverables_RAR/README.md)).

### ب) سوابق تاریخی `۱۴۰۵/۰۹/۰۲` (طرح منسوخ `PZT 1,350 MT` — صرفاً آرشیوی)
- `../Deliverables_RAR/Archive/Startup_Navidi_Ph1_PZT_1405-09-02.rar` (`4,206,492` بایت — محلی / مستثنی از گیت): آرشیو دست‌نخورده تحویل اولیه `۱۴۰۵/۰۹/۰۲` مبتنی بر طرح منسوخ `PZT` و فایل‌های خلاصه `Ref01..Ref04` (نگهداری‌شده صرفاً به‌عنوان سابقه تاریخی ترم؛ پیش‌نویس‌های خام پیشین در [`Archive/Legacy_PZT_RFP_Staging/`](Archive/Legacy_PZT_RFP_Staging/)).

---

## ۳. تصمیمات قفل‌شده و موارد باز باقی‌مانده (بدون داده ساختگی)

* **تصمیمات قفل‌شده (`R1`):** ذخیره **`20% COO` (`4,210.99 MT`)** (معیار ۵٪ برابر `3,684.83 MT` صرفاً به‌عنوان پانویس مرجع)، ردیف ۶ بازاریابی `0.00 MT` در ۹ماهه (`41.63 MT` `OHD-010` در فاز ۳)، استثنای صریح قالب `FKM` از بودجه پایه (`0.00 MT`)، واحد پول `MT`، تاریخ مبنای قیمت‌گذاری `۱۴۰۵/۰۹/۱۲` (`YYYY/MM/DD`)، و بازبینی `OpEx` مورخ `۱۴۰۵/۰۹/۱۷`.
* **موارد باز نیازمند تکمیل میدانی/اداری پیش از ارسال رسمی نهایی (رجوع به [`../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`](../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md)):**
  1. درج شماره تماس رسمی تأییدشده سرگروه به جای `[شماره تماس رسمی سرگروه: نیازمند درج پیش از ارسال نهایی]` در §2 `RFP`.
  2. تأیید نام عضو هیئت علمی ساخت و تولید و تکمیل سمت/سازمان/اطلاعات تماس `مهندس عارف نظری` در §9 داوران `RFP`.
  3. دریافت فایل‌های PDF کامل مقاله‌های دارای کپی‌رایت (`Den Hartog 1956`, `Sims 2007`, `Altintas & Weck 2004`) از پایگاه علمی دانشگاه تهران.
