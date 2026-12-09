# فاز اول: تعیین موضوع، معماری سیستم و درخواست ارائه پیشنهاد پروژه (RFP)
### Mechanical Vibrations Startup Simulation Project — Phase 1 (Upgraded Academic Profile)

**وضعیت فاز:** بازطراحی و پیاده‌سازی کامل بر پایه بسته رسمی و ارتقایافته `academic-documents` و منطبق بر شیوه‌نامه نگارش متون فنی و مهندسی دانشگاه تهران (`Pamphlet.pdf` - نگارش دوم، بهمن ۱۴۰۳، دکتر مقداد صفاری‌پور)  
**استاد درس:** جناب آقای دکتر عقیل یوسفی‌کما | **دستیاران آموزشی:** مهندس مجردی، مهندس پورمند  
**نام شرکت / استارت‌آپ:** `[نام شرکت / استارت‌آپ: در حال نهایی‌سازی]`  
**عنوان رسمی طرح (منطبق با ضوابط انتخاب عنوان در شیوه‌نامه دانشگاه تهران):** طراحی و تحلیل دینامیکی میراگر فعال هوشمند برای تراشکاری سنگین قطعات منعطف  
*(Design and Dynamic Analysis of a Smart Active Damper for Turning Flexible Workpieces)*  
**نسخه آرشیوشده پیش از ارتقا:** `Phase 1/Archive/Pre_Upgrade_v1/`

---

## ۱. ساختار سازمانی و سمت‌های اعضای تیم استارت‌آپی

| نام و نام خانوادگی | سمت سازمانی (Role) | حوزه تخصصی و شرح وظایف در پروژه | راه ارتباطی دانشگاهی |
| :--- | :--- | :--- | :--- |
| **سینا شریفی** | **مدیرعامل (CEO)** | مدیریت راهبردی، یکپارچه‌سازی سیستم مکاترونیکی، سرپرستی تیم و تدوین مستندات | `sharifi.s@ut.ac.ir` |
| **امیرعلی نویدی** | **مدیر ارشد فناوری (CTO)** | انتخاب و ادغام سنسورهای پایش بلادرنگ ادی‌کارنت، ابزاردقیق و تله‌متری داده‌ها | `navidi.amirali@ut.ac.ir` |
| **محمد بشارت** | **مدیر ارشد عملیات (COO)** | فرآیندهای براده‌برداری، برنامه‌ریزی WBS، تحلیل کارگاهی و تعامل با مپنا توگا و صدرا | `besharat.m@ut.ac.ir` |
| **ساقی اسدی** | **مدیر ارشد محصول (CPO)** | دینامیک سازه‌ای، استخراج توابع تبدیل مودال (FRF)، شبیه‌سازی در ANSYS و متلب | `asadi.s@ut.ac.ir` |
| **تهمینه ابوعلی** | **مدیر ارشد بازاریابی (CMO)** | مطالعات اقتصادی B2B، ارزیابی بازار تجهیزات دوار نیروگاهی (مپنا) و دریایی (صدرا) | `abouei.t@ut.ac.ir` |
| **آناهیتا کاکاوند** | **مدیر توسعه کسب‌وکار (CBDO)** | تحلیل مالی هزینه-فایده (ROI)، مدل‌های درآمدی، بودجه‌ریزی و امور قراردادها | `kakavand.a@ut.ac.ir` |

---

## ۲. جدول مقایسه تفصیلی قبل و بعد از ارتقا (Before vs. After Comparison)

به منظور ارزیابی فنی و بصری بهبودهای حاصل از پیاده‌سازی مهارت ارتقایافته `academic-documents`، مشخصات نسخه آرشیوشده اولیه (`Phase 1/Archive/Pre_Upgrade_v1/`) با نسخه بازطراحی‌شده جدید مقایسه شده است:

| محور ارزیابی فنی / آکادمیک | نسخه اولیه (Pre-Upgrade v1 Archive) | نسخه نهایی ارتقایافته (Upgraded Skill Profile) | استاندارد مرجع / بند شیوه‌نامه |
| :--- | :--- | :--- | :--- |
| **معماری ماژولار استایل** | کدهای تکراری و هاردکدشده در مقدمه هر فایل TeX به صورت مجزا و منفرد | بارگذاری متمرکز بسته‌های مهندسی دانشگاه تهران: `\usepackage{utacademic}` و `\usepackage{utcovers}` | اصل Single Source of Truth و استانداردهای توسعه نرم‌افزار مهندسی |
| **صفحه جلد (Cover Page)** | کدنویسی دستی بلوک `center` با فاصله‌های خطی دستی و پراکنده | استفاده از ماکروی یکپارچه و رسمی آکادمیک `\makeutcover` با متغیرهای ساختاریافته | بند ۶-۱-۱ و ۶-۱-۳ شیوه‌نامه دانشگاه تهران |
| **پرهیز از نام خداوند روی جلد** | کنترل دستی با ریسک خطای انسانی | اعمال خودکار قاعده ممنوعیت نام خدا روی جلد خارجی و رعایت تقدم صفحه مستقل | بند ۶-۱-۱ و قاعده ۱۴ ماتریس شیوه‌نامه |
| **سرعنوان‌های بخش‌ها** | تعریف دستی ماکروی `\utsec` با فاصله‌های عمودی ناهماهنگ در فایل‌های مختلف | ماکروهای استانداردسازی‌شده `\utsec` و `\rfpsec` با رنگ مصوب `utblue` (#003366) | بند ۶-۱-۷ شیوه‌نامه دانشگاه تهران |
| **رفتار جداول و شناورها در RFP** | استفاده از محیط‌های شناور `table` که موجب پرش جدول و رانده شدن امضا به صفحه ۵ می‌شد | چیدمان مهندسی فرم اداری با شبکه‌های فرورفته `tabularx` و ثبات کامل در ۳ صفحه متن | استاندارد Administrative Form Profile |
| **بودجه‌بندی صفحات (Page Budget)** | ایجاد صفحه پنجم تک‌سطری و یتیم در RFP به دلیل جابجایی کادرهای شناور | بودجه‌بندی دقیق: گزارش فنی در ۳ صفحه (جلد + ۲ صفحه متن)؛ RFP در ۴ صفحه (جلد + ۳ صفحه متن) | بند ۶-۱-۲ و اصل توازن بصری متون رسمی |
| **خطوط و ساختار جداول** | استفاده پراکنده از خطوط شبکه‌ای یا فواصل غیراستاندارد | خطوط سه‌گانه Booktabs (`\toprule`, `\midrule`, `\bottomrule`) و ممنوعیت خطوط عمودی | بند ۷-۳-۷ و قاعده ۱۸ ماتریس شیوه‌نامه |
| **نشان‌گذاری ریاضی و جعبه پاسخ** | فواصل نمایش ریاضی پیش‌فرض TeX بدون کادر پاسخ نهایی | تنظیم دقیق فواصل نمایش ریاضی (`\abovedisplayskip{4pt}`) و کادر رسمی پاسخ نهایی `\ansbox` | فصل ۱۴ و قاعده ۲۷ ماتریس شیوه‌نامه |
| **نشانه‌گذاری دستوری معادلات** | غفلت از نشانه‌گذاری نقطه‌گذاری در انتهای برخی روابط ریاضی | علامت‌گذاری دستوری دقیق در خط کرسی فرمول (ویرگول در ادامه جمله، نقطه در انتهای جمله) | بند ۱۴-۱-۳ و قاعده ۲۲ ماتریس شیوه‌نامه |
| **یکاهای فیزیکی در فرمول‌ها** | خطر درج یکاها با `\text{...}` که موجب خطای گلیف مفقود در قلم فارسی می‌گردید | استفاده از قلم ایستاده لاتین `\mathrm{...}` یا `\lr{...}` طبق ضوابط XePersian | بند ۱۴-۵ و قاعده ۲۶ ماتریس شیوه‌نامه |
| **هشدارها و قلم‌های جایگزین** | بروز اخطارهای تعویض قلم (`LaTeX Font Warning: Some font shapes substituted`) | **صفر اخطار و صفر خطای فونت** با تایید موتور اعتبارسنجی خودکار ۲-مرحله‌ای | ضوابط 0-Warning Verification Suite |
| **خودبسندگی آرشیو تحویل (RAR)** | فایل‌های TeX درون پوشه بدون بسته‌های استایل اختصاصی ذخیره شده بودند | درج بسته‌های `utacademic.sty` و `utcovers.sty` در کنار کدهای TeX درون بسته فشرده | استانداردهای بسته‌بندی مستقل (Self-contained) |

---

## ۳. اقلام تحویلی رسمی فاز اول (Deliverables Catalog)

کلیه اقلام زیر در مسیر `Phase 1/Deliverables/` ایجاد و صحت‌سنجی شده و نسخه آرشیو جامع آن در `Startup_Navidi_Ph1.rar` فشرده‌سازی شده است:

### ۱. گزارش فنی معرفی طرح و امکان‌سنجی (Deliverable 1):
- **فایل PDF نهایی:** `Startup_Navidi_Ph1_Report.pdf` (۳ صفحه دقیق: ۱ صفحه جلد رسمی + ۲ صفحه گزارش فنی تحلیلی)
- **سورس کد TeX:** `Startup_Navidi_Ph1_Report.tex` (مبتنی بر استایل رسمی `utacademic` و `utcovers`)
- **فایل Word همگام:** `Startup_Navidi_Ph1_Report.docx` (با رعایت تورفتگی ۱٫۰ سانتی‌متر و خطوط Booktabs)
- **نمودارهای فنی پیوست:**
  - `diagram_savd_schematic_persian.png`: معماری حلقه بسته مکاترونیکی، جریان داده‌ها و نیروی پادارتعاش
  - `diagram_chatter_stability_persian.png`: نمودار تحلیلی لوب‌های پایداری (SLD) با خطوط پایداری قبل و بعد از میراگر

### ۲. فرم رسمی ۱۰ بندی درخواست ارائه پیشنهاد (Deliverable 2 - RFP):
- **فایل PDF نهایی:** `Startup_Navidi_Ph1_RFP.pdf` (۴ صفحه دقیق: ۱ صفحه جلد رسمی + ۳ صفحه فرم استاندارد اداری)
- **سورس کد TeX:** `Startup_Navidi_Ph1_RFP.tex` (شناسنامه پروژه، مشخصات تیم ۶ نفره، ماتریس WBS، بودجه ۱٫۳۵ میلیارد تومانی، داوران و تعهدات رسمی)
- **فایل Word همگام:** `Startup_Navidi_Ph1_RFP.docx`

### ۳. پوشه مستندات علمی و صنعتی پشتیبان (Deliverable 3 - References):
- `Ref01_Altintas_Machining_Chatter_Dynamics.pdf`: مقاله کینوت آلتینتاش و وک در تحلیل دینامیک چتر (CIRP Annals 2004)
- `Ref02_Active_Chatter_Suppression_Piezoelectric.pdf`: کنترل فعال ارتعاشات چتر با عملگرهای پیزوالکتریک
- `Ref03_Piezo_Actuator_High_Force_Datasheet.pdf`: دیتاشیت استک‌های پیزوسرامیک توان‌بالا (۵ کیلونیوتن)
- `Ref04_Industrial_Turbomachinery_Turning_CaseStudy.pdf`: موردکاوی تراشکاری روتورها در مپنا توگا و صدرا
- `README_References_Catalog.md`: شناسنامه و تحلیل تفصیلی مقالات و انطباق با پروژه

### ۴. پکیج فشرده استاندارد تحویل (Deliverable 4 - RAR):
- **فایل فشرده:** `Startup_Navidi_Ph1.rar` با ساختار سلسله‌مراتبی:
  ```
  Startup_Navidi_Ph1.rar
  └── Startup_Navidi_Ph1/
      ├── 01_گزارش_موضوع_Report/
      │   ├── Startup_Navidi_Ph1_Report.pdf
      │   ├── Startup_Navidi_Ph1_Report.docx
      │   ├── Startup_Navidi_Ph1_Report.tex
      │   ├── utacademic.sty
      │   ├── utcovers.sty
      │   └── figures/
      ├── 02_درخواست_پروپوزال_RFP/
      │   ├── Startup_Navidi_Ph1_RFP.pdf
      │   ├── Startup_Navidi_Ph1_RFP.docx
      │   ├── Startup_Navidi_Ph1_RFP.tex
      │   ├── utacademic.sty
      │   ├── utcovers.sty
      │   └── figures/
      └── 03_مستندات_پشتیبان_References/
          ├── README_References_Catalog.md
          └── Ref01 .. Ref04 PDFs
  ```

---

## ۴. مقادیر هش و اثرانگشت فایل‌های تحویلی (Cryptographic Checksums)

جهت تضمین یکپارچگی داده‌ها و امکان صحه‌گذاری مستقل، مقادیر هش SHA-256 خروجی‌های تحویلی ثبت گردید:

| نام فایل تحویلی | حجم فایل | کد اعتبارسنجی SHA-256 |
| :--- | :--- | :--- |
| `Startup_Navidi_Ph1_Report.pdf` | ۱,۰۶۴,۵۶۰ بایت | `FA27A0C56D3FDE0AEF7C4297D93B4D9C80C17DE1476F5310AB92F75E655F322F` |
| `Startup_Navidi_Ph1_Report.tex` | ۱۴,۲۵۰ بایت | `48BB0F3DAAF75E185C229BC2CA5AFE7174FA3D0102C032187D1A5DCCD121E03C` |
| `Startup_Navidi_Ph1_Report.docx` | ۹۱۶,۹۵۵ بایت | `9A6043942D97E8DEE459BA8765CBD26D9278CD9E1E9D4658E29962194C821CE0` |
| `Startup_Navidi_Ph1_RFP.pdf` | ۲۰۹,۳۴۰ بایت | `E91E1AA8F446FE396314AD49D4E26E896BD83522A15955106D0D454739AE3B3D` |
| `Startup_Navidi_Ph1_RFP.tex` | ۲۱,۵۲۷ بایت | `CF41116EA6E837B5A5326EFB83319084992771EC3C7E7DD03CAD7217863B2DEF` |
| `Startup_Navidi_Ph1_RFP.docx` | ۸۸,۳۲۲ بایت | `6995E2410E36336401664485CD8E82C01C3E657746506D47085228D8333E76F5` |
| `Startup_Navidi_Ph1.rar` | ۴,۲۰۶,۴۹۲ بایت | `0F82205E354AF088220ED71619F4B1C3D7C232629F7F99E502E87A9E3D5871F0` |

---

## ۵. گزارش تایید اعتبارسنجی خودکار (Automated Verification Record)

کلیه فایل‌های لاتک فاز اول با استفاده از اسکریپت رسمی تست مهارت `academic-documents` مورد ارزیابی دو-مرحله‌ای (2-Pass XeLaTeX) قرار گرفتند:

```
==================================================
 Compiling: Startup_Navidi_Ph1_Report.tex
 Directory: Phase 1/Deliverables
==================================================
-> Running XeLaTeX (Pass 1/2)...
-> Running XeLaTeX (Pass 2/2)...
-> Generated PDF: Startup_Navidi_Ph1_Report.pdf (3 pages)
-> [PASS] Document compiled cleanly with 0 fatal errors.
-> [PASS] 0 missing glyphs detected.
-> [PASS] 0 font substitution warnings.
-> [PASS] Page count: 3 pages.
[PASS] Document verification successful: Startup_Navidi_Ph1_Report.tex

==================================================
 Compiling: Startup_Navidi_Ph1_RFP.tex
 Directory: Phase 1/Deliverables
==================================================
-> Running XeLaTeX (Pass 1/2)...
-> Running XeLaTeX (Pass 2/2)...
-> Generated PDF: Startup_Navidi_Ph1_RFP.pdf (4 pages)
-> [PASS] Document compiled cleanly with 0 fatal errors.
-> [PASS] 0 missing glyphs detected.
-> [PASS] 0 font substitution warnings.
-> [PASS] Page count: 4 pages.
[PASS] Document verification successful: Startup_Navidi_Ph1_RFP.tex

RESULT: ALL VERIFICATIONS PASSED (Exit code: 0)
```


---

## Revision Sync (`RFP-SAVD-1405-01-R2` — 1405/09/17 / 2026-12-08)

* **Historical Archive vs. Current Baseline:** The original November 23 package (`Startup_Navidi_Ph1_Report.*`, `Deliverables/Startup_Navidi_Ph1/`, and `Startup_Navidi_Ph1.rar`) reflects the superseded Phase 1 **active PZT (`1,350 MT`)** concept and is retained solely as historical course submission evidence.
* **Synchronized Active RFP (`RFP-SAVD-1405-01-R2`):** [`Deliverables/Startup_Navidi_Ph1_RFP.tex`](Deliverables/Startup_Navidi_Ph1_RFP.tex), [`Deliverables/Startup_Navidi_Ph1_RFP.pdf`](Deliverables/Startup_Navidi_Ph1_RFP.pdf) (4 pages), [`Deliverables/Startup_Navidi_Ph1_RFP.docx`](Deliverables/Startup_Navidi_Ph1_RFP.docx), and [`Deliverables/Startup_Navidi_Ph1_RFP.md`](Deliverables/Startup_Navidi_Ph1_RFP.md) have been updated toward `Startup_Sharifi_Ph2` (`SAVD — Set B, 960 mm`, `100%` import Batch-10 COGS `924.84 MT`, 9-month capital range `3,684.83 MT` [`5% RFB`] / `4,210.99 MT` [`20% COO`], `11,438.28 MT` Phase 3 horizon, `1,260 / 1,638 MT` Y1/Y2 fixed OpEx, and `1,011.62 MT` Base Y1 monthly cash-flow trough). Note: per [`Startup_Ph1_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph1_Guidelines.pdf), a complete Phase 1 package requires **both** a 2-page topic introduction report AND the RFP per official template (`RFP (Request For Proposal).docx`), plus a separate supporting references folder, packaged as `Startup_<TeamLead>_Ph1.rar` (`Startup_Sharifi_Ph1.rar` under current Team Lead Sina Sharifi).
* **Open Phase 1 Closure Actions (Guideline Compliance):**
  1. **Produce an updated 2-page SAVD Topic Report** (covering title, core problem, application/potential customer, proposed innovation, initial solution, project feasibility, and member/team-lead details) because `Startup_Navidi_Ph1_Report.*` still reflects the superseded active PZT concept.
  2. **Re-synchronize `Startup_Navidi_Ph1_RFP.docx` with `Startup_Navidi_Ph1_RFP.tex`/`.pdf`** (currently `.docx` is a 6-page Phase 2 summary copy matching `Startup_Sharifi_Ph2/References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.docx`, whereas `.pdf` is the 4-page XeLaTeX RFP form), replace `[شماره تماس: نیازمند درج شماره رسمی]` and generic referee placeholders (`عضو محترم هیئت علمی ساخت`, `نماینده فنی صنعت هدف`), and lock primary owners on shared WBS rows.
  3. **Populate `Phase 1/References/`** with actual SAVD supporting PDFs (currently only `README_References_Catalog.md` for legacy PZT exists), resolve the contingency alignment (`5% RFB` vs `20% COO`), and rebuild the `.rar` archive (fixing `Deliverables/Startup_Navidi_Ph1/`, which currently lacks the report/references folders and still holds the Nov 23 PZT RFP) under `Startup_Sharifi_Ph1.rar`.
