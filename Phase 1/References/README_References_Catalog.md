# شناسنامه و کاتالوگ اسناد و مراجع پشتیبان طرح استارت‌آپی میراسا (`Mirasa SAVD`)
## درس ارتعاشات مکانیکی — فاز اول (بازنگری معماری منجمدشده Set B)

* **دانشگاه:** دانشگاه تهران · دانشکدگان فنی · دانشکده مهندسی مکانیک · مرکز سیستم‌ها و فناوری‌های پیشرفته (`CAST`)
* **استاد درس:** جناب آقای دکتر عقیل یوسفی‌کما
* **دستیاران آموزشی:** مهندس مجردی، مهندس پورمند
* **تیم بنیان‌گذار:** سینا شریفی (سرگروه / `CEO`، `810603264`)، امیرعلی نویدی (`CTO`، `810603319`)، محمد بشارت (`COO`، `810602279`)، ساقی اسدی (`CPO`، `810603211`)، تهمینه ابویی (`CMO`، `810603204`)، آناهیتا کاکاوند (`CBDO`، `810603291`)
* **تاریخ مبنای به‌روزرسانی:** `۱۴۰۵/۰۹/۱۲` (هم‌تراز با `RFP-SAVD-1405-01-R2` و `Startup_Sharifi_Ph1_Report`)

> **یادداشت شفافیت و انطباق تاریخی:** پیش‌نویس اولیه فاز اول مبتنی بر عملگر فعال پیزوالکتریک (`PZT`) در `Phase 1/Archive/` به‌عنوان سوابق تاریخی نگهداری می‌شود. کلیه مراجع زیر برای معماری تثبیت‌شده **میله بورینگ و تراشکاری ساکن با جاذب تنگستنی-الاستومری قابل تنظیم و راهنمای سنسوری `FFT` (`Mirasa SAVD — Set B, L = 960.0 mm`)** بازنگری و یکپارچه شده‌اند.

---

### ۱. مراجع علمی و استانداردهای بنیادی (`Scientific & Engineering Standards`)

1. **Altintas, Y. & Weck, M. (2004):** *"Chatter Stability of Metal Cutting and Grinding,"* *CIRP Annals*, vol. 53, no. 2, pp. 619–642.
   * **کاربرد در SAVD:** مبنای ریاضی مدولاسیون باززایی ضخامت براده $h(t) = s_0 - [y(t) - y(t - T)]$، محاسبه عمق برش بحرانی پایدار $b_{\lim} = \frac{-1}{2 K_t \, \mathrm{Re}\{G(i\omega_c)\}}$ و استخراج نمودار لوب‌های پایداری (`SLD`).
2. **Sims, N. D. (2007):** *"Vibration Absorbers for Chatter Suppression: A New Analytical Tuning Methodology,"* *Journal of Sound and Vibration*, vol. 301, no. 3–5, pp. 592–607.
   * **کاربرد در SAVD:** فرمول‌بندی بهینه‌سازی جاذب ارتعاش برای بیشینه‌سازی عمق برش پایدار (کمینه‌سازی بخش حقیقی منفی تابع تبدیل $-\mathrm{Re}\{G(\omega)\}$) در نسبت جرمی مؤثر $\mu = 0.319$ و تعیین فرکانس تنظیم هدف $f_{d,\mathrm{Sims}} = 133.82\,\mathrm{Hz}$ در $L/D = 8$.
3. **Den Hartog, J. P. (1956):** *Mechanical Vibrations*, 4th ed., McGraw-Hill (Dover Reprint).
   * **کاربرد در SAVD:** تحلیل کلاسیک جاذب ارتعاشی میراشده (`TMD`) و مرجع مقایسه نسبت میرایی بهینه و جابه‌جایی نقاط ثابت تشدید.
4. **Altintas, Y. (2012):** *Manufacturing Automation: Metal Cutting Mechanics, Machine Tool Vibrations, and CNC Design*, 2nd ed., Cambridge University Press.
   * **کاربرد در SAVD:** مدل‌سازی دینامیک برش در ماشین‌تراش‌های `CNC`، نیروهای برشی مماسی/شعاعی و تحلیل زبری سینماتیکی اینسرت `CNMG120408` ($r_\varepsilon = 0.80\,\mathrm{mm}$).
5. **Munoa, J., Beudaert, X., Dombovari, Z., Altintas, Y., Budak, E., Brecher, C., & Stepan, G. (2016):** *"Chatter suppression techniques in metal cutting,"* *CIRP Annals*, vol. 65, no. 2, pp. 785–808.
   * **کاربرد در SAVD:** مقایسه جامع روش‌های پسیو، نیمه‌فعال تنظیم‌پذیر و فعال در محیط کارگاه صنعتی و توجیه فنی حذف عملگرهای حساس در ناحیه کولانت.
6. **ASTM B777:** *Standard Specification for Tungsten Base, High-Density Metal* (کلاس `95W-3.5Ni-1.5Fe`، چگالی $18.0\,\mathrm{g/cm^3}$).
   * **کاربرد در SAVD:** مشخصات استاندارد متالورژیکی هسته جاذب تنگستنی ($\varnothing 40.0 \times 132.0\,\mathrm{mm}$، جرم خالص $2.986\,\mathrm{kg}$).
7. **پتنت‌های مرجع میله‌های میراگر تجاری (US3447402A و ابزارهای معادل):** تحلیل ساختار مکانیکی جاذب شناور در سیال ویسکوز و رینگ‌های الاستومری.

---

### ۲. بنچمارک رقبای صنعتی (`Commercial Benchmarks`)

* **Sandvik Coromant — Silent Tools™** (میله‌های میراشده فرکانس ثابت برای $L/D \ge 6$)
* **Kennametal — Tuned / Anti-Vibration Boring Bars**
* **Seco Tools — Steadyline®** (میله‌های بورینگ با جاذب هیدرولیک-الاستومری)
* **ISCAR — Whisperline** (سیستم ماژولار ضدارتعاش با سر برشی قابل تعویض)
* **BIG DAISHOWA — Smart Damper** (نگهدارنده میراشده دقیق)
* **MAQ AB — STMD (Self-Tuning Mass Damper)** (جاذب خودتنظیم الاستومری)

---

### ۳. مدارک فنی و شبیه‌سازی پشتیبان پروژه (`Engineering & Financial Artifacts`)

* مدارک CAD مفهومی `Set B` در [`../../Phase 2/CAD/`](../../Phase%202/CAD/) (`SAVD_Longitudinal_Section.jpg` و `SAVD_Transverse_Section_AA.jpg`)، اسکریپت‌های شبیه‌سازی عددی در [`../../Phase 2/Simulations/`](../../Phase%202/Simulations/) (`savd_model.py`، `path1..3`) و مستندات اعتبارسنجی مهندسی، ماتریس استعلام تأمین‌کنندگان و فهرست کامل منابع پژوهش (`Engineering_Validation_Status.md`، `Supplier_RFQ_Requests.md`، `فهرست منابع پژوهش.pdf`) در پوشه مرجع فاز دوم ([`../../Phase 2/References/`](../../Phase%202/References/)) نگهداری شده و مطابق [`../../DIRECTORY_PROTOCOL.md`](../../DIRECTORY_PROTOCOL.md) هنگام تولید بسته محلی `Deliverables_RAR/Startup_Sharifi_Ph1.rar` در پوشه `03_مستندات_پشتیبان_References` یکپارچه می‌شوند.
* شناسنامه دقیق استنادها، DOI/URL و وضعیت حق نشر فایل‌ها در [`REFERENCES_INVENTORY_AND_ACCESS_STATUS.md`](REFERENCES_INVENTORY_AND_ACCESS_STATUS.md) ثبت شده است.
