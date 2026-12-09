# فاز اول: تعیین موضوع، معماری سیستم و درخواست ارائه پیشنهاد پروژه (RFP)
### Mechanical Vibrations Startup Simulation Project — Phase 1

**وضعیت فاز:** به‌روزرسانی سند `RFP` بر پایه معماری منجمدشده **میراسا (`Mirasa SAVD — Set B, 960 mm`)** (`RFP-SAVD-1405-01-R2`) همراه با نگهداری سوابق تاریخی تحویل ۲ آذر ۱۴۰۵ (`PZT 1,350 MT`) در بایگانی.  
**استاد درس:** جناب آقای دکتر عقیل یوسفی‌کما | **دستیاران آموزشی:** مهندس مجردی، مهندس پورمند  
**نام شرکت / استارت‌آپ:** **میراسا (`Mirasa`)**  
**عنوان رسمی طرح (نسخه بازنگری‌شده `RFP-SAVD-1405-01-R2`):** طراحی و ساخت میله بورینگ و تراشکاری ساکن با جاذب ارتعاش مکانیکی-الاستومری قابل تنظیم و راهنمای سنسوری `FFT`  
*(Design of a Smart Tunable Vibration-Damped Boring/Turning Bar — Mirasa SAVD)*  
**مستندات مرجع رسمی:** [`../00_Guidelines & References/Startup_Ph1_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph1_Guidelines.pdf) | [`RFP (Request For Proposal).docx`](../00_Guidelines%20%26%20References/RFP%20%28Request%20For%20Proposal%29.docx) | [`RFP-Form-Guide.md`](../00_Guidelines%20%26%20References/RFP-Form-Guide.md)  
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

## ۲. وضعیت موجود فایل‌ها در `Phase 1/` (تفکیک نسخه فعال و سوابق تاریخی)

### الف) نسخه فعال بازنگری‌شده (`RFP-SAVD-1405-01-R2`)
- [`Deliverables/Startup_Navidi_Ph1_RFP.pdf`](Deliverables/Startup_Navidi_Ph1_RFP.pdf) (۴ صفحه، خروجی `XeLaTeX` از [`Startup_Navidi_Ph1_RFP.tex`](Deliverables/Startup_Navidi_Ph1_RFP.tex)): فرم ۱۰بندی بر پایه معماری `SAVD — Set B (960 mm)` و مدل `100%` واردات.
- [`Deliverables/Startup_Navidi_Ph1_RFP.docx`](Deliverables/Startup_Navidi_Ph1_RFP.docx): **هشدار عدم هم‌ترازی** — این فایل اکنون کپی دقیق نسخه ۶صفحه‌ای `Startup_Sharifi_Ph2/References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.docx` است و با فایل ۴صفحه‌ای `.tex`/`.pdf` مطابقت ندارد.
- [`Deliverables/Startup_Navidi_Ph1_RFP.md`](Deliverables/Startup_Navidi_Ph1_RFP.md): خلاصه مدیریتی نسخه `R2` (تاریخ بازبینی درج‌شده: `۱۷ آذر ۱۴۰۵` در مقابل `۱۴۰۵/۰۹/۱۲` در `.tex`/`.pdf`).

### ب) سوابق تاریخی ۲ آذر ۱۴۰۵ (طرح منسوخ `PZT 1,350 MT` — صرفاً آرشیوی)
- [`Deliverables/Startup_Navidi_Ph1_Report.pdf`](Deliverables/Startup_Navidi_Ph1_Report.pdf) / `.docx` / `.tex` / `.md`: گزارش دوصفحه‌ای طرح اولیه فعال پیزوالکتریک (`1,350 MT`، عنوان نام شرکت در حال نهایی‌سازی، درج اشتباه نام `تهمینه ابوعلی` و ارجاعات مصنوعی پیشین).
- [`Deliverables/Startup_Navidi_Ph1.rar`](Deliverables/Startup_Navidi_Ph1.rar) (`4,206,492` بایت): آرشیو کامل ۲ آذر شامل هر سه پوشه `01_گزارش_موضوع_Report`، `02_درخواست_پروپوزال_RFP` و `03_مستندات_پشتیبان_References` (مبتنی بر طرح منسوخ `PZT` و فایل‌های خلاصه `Ref01..Ref04`).
- `Deliverables/Startup_Navidi_Ph1/02_درخواست_پروپوزال_RFP/`: پوشه استخراج‌شده ناقص از تحویل ۲ آذر (فاقد پوشه‌های `01_Report` و `03_References` بوده و شامل `RFP` منسوخ `PZT` است).
- [`References/README_References_Catalog.md`](References/README_References_Catalog.md): کاتالوگ مراجع `PZT` پیشین (`Ref01..Ref04` به `Archive/Legacy_Synthetic_Refs/` منتقل شده‌اند و اکنون فایل پشتیبان جدید `SAVD` در `Phase 1/References/` قرار ندارد).

---

## ۳. مغایرت‌های باز فاز اول با دستورالعمل رسمی (`Startup_Ph1_Guidelines.pdf`) و اقدام‌های تکمیلی

مطابق [`Startup_Ph1_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph1_Guidelines.pdf) و [`RFP (Request For Proposal).docx`](../00_Guidelines%20%26%20References/RFP%20%28Request%20For%20Proposal%29.docx)، بسته کامل فاز اول باید شامل **گزارش دوصفحه‌ای موضوع**، **فرم RFP مطابق تمپلیت رسمی** و **پوشه مجزای مستندات پشتیبان** در قالب `Startup_<TeamLead>_Ph1.rar` باشد (و پیش از ارسال، بازشدن فایل‌ها، کامل‌بودن مستندات، مشخصات اعضا و درست‌بودن نام بسته کنترل شود):

1. **تدوین گزارش دوصفحه‌ای به‌روزشده `SAVD`:** `Startup_Navidi_Ph1_Report.*` همچنان متعلق به طرح منسوخ `PZT` است و باید بر پایه `Mirasa SAVD (Set B, 960 mm)` بازنویسی شود (عنوان، مسئله اصلی، کاربرد/مشتری، نوآوری، راهکار اولیه، امکان اجرا و مشخصات اعضا و سرگروه).
2. **هم‌ترازی `Startup_Navidi_Ph1_RFP.{docx,pdf,tex,md}` و رفع فیلدهای باز:**
   - یکسان‌سازی کامل `.docx` (و نسخه `Startup_Sharifi_Ph2/References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.{docx,pdf}`) با `.tex`/`.pdf` بر پایه فیلدهای ۹گانه تمپلیت رسمی [`RFP (Request For Proposal).docx`](../00_Guidelines%20%26%20References/RFP%20%28Request%20For%20Proposal%29.docx) — در حال حاضر نسخه Word شش‌صفحه‌ای فاقد مشخصات کامل پیشنهاددهنده (مقطع/دانشگاه/شغل/تلفن/نشانی)، ماهیت/مقیاس پروژه، بخش ۶ سوابق و بخش ۹ داوران پیشنهادی بوده، جدول بودجه آن در صفحات ۵–۶ بدون تکرار سرستون شکسته می‌شود، `جدول ۳-۱` فاقد تفکیک مسئول اصلی/حدود همکاری است، و ارقام با جداکننده‌های `U+066B`/`U+066C` در PDF به‌صورت `۰` رندر می‌شوند (`۱٫۰۲۰` به‌جای `۱٫۲۰ MT` در ذخیره `MOQ` نیز نیازمند اصلاح است).
   - درج عبارت «بسمه تعالی» در نخستین صفحه پس از جلد و حذف رنگ آبی (`#003366`) در عناوین و خطوط `Startup_Navidi_Ph1_RFP.tex`/`.pdf` مطابق اصل متن تمام‌سیاه شیوه‌نامه دانشگاه تهران (`UT_ENGINEERING_PAMPHLET_GUIDELINES.md`).
   - تکمیل شماره تماس رسمی سرگروه (`[شماره تماس: نیازمند درج شماره رسمی]`) و جایگزینی نام داوران واقعی به‌جای عناوین کلی (`عضو محترم هیئت علمی ساخت`، `نماینده فنی صنعت هدف`).
   - افزودن ستون **مسئول اصلی و حدود همکاری** به `جدول ۲` (`WBS` در بخش ۵ فایل `.tex` فاقد ستون مسئول است) و ستون `حوزه پاسخ‌گویی` به `جدول ۱` اعضا، به‌علاوه ارجاع به `Den Hartog` و `Sims (2007)` در بخش ۶.
   - قفل کردن یک مبنای قطعی بین ذخیره `۵٪ RFB` (`3,684.83 MT`) و `۲۰٪ COO` (`4,210.99 MT`)، تعیین تکلیف ردیف ۶ بازاریابی (`0.00`) و یکسان‌سازی تاریخ مبنای `.md` (`۱۷ آذر`) با `.tex`/`.pdf` (`۱۴۰۵/۰۹/۱۲`) و محدوده `L/D >= 6`.
3. **تکمیل `Phase 1/References/` و بازسازی آرشیو با نام سرگروه فعلی (`Startup_Sharifi_Ph1.rar`):** درج مستندات واقعی پشتیبان `SAVD` (به‌جای کاتالوگ منسوخ `PZT`) و انتقال این بسته کامل به `Startup_Sharifi_Ph2/References/` و `Phase1/` در آرشیو نهایی فاز سوم.
