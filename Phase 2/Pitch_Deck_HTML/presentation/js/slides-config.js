/**
 * MIRASA (میراسا) — Canonical 13-Slide Manifest (Single Source of Truth)
 * Core Deck: 13 Slides (18:00 total = 180s per team member)
 * Speaker names are HIDDEN from visible slides 01-12 and footer (HUD only!);
 * all 6 names + roles appear ONLY on Slide 13 (last slide).
 * Every presenter names the next speaker aloud at the end of their slot.
 *
 * Synced to Baseline 1405/09/12 (299,700 Toman/USD) + Mentor Feedback Update
 */

window.MIRASA_SLIDES = [
  {
    id: 'SLIDE-01',
    num: '01',
    titleFa: 'میله هوشمند میراسا',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 25,
    window: '00:00–00:25',
    status: 'built',
    archetype: '.layout-cover + Large Full-Color Mirasa Mark + Slogan',
    asset: 'Live 60fps Horizon Damping Wave + UT/ENG (Right) + 168px Mirasa Mark (Top-Left)',
    hideLogos: true,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: سینا پرانرژی‌تر، با اعتمادبه‌نفس و شروع کوبنده!]\n' +
      'شروع (۰۰:۰۰ تا ۰۰:۲۵): سلام و وقت بخیر خدمت داوران گرامی؛ معرفی سینا شریفی و میراسا، و آماده‌سازی ذهن داوران برای دیدن ویدیوی واقعی شکست بر اثر چتر در اسلاید بعد.'
  },
  {
    id: 'SLIDE-HOOK',
    num: '02',
    titleFa: 'وقتی چتر کنترل نشود...',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 15,
    window: '00:25–00:40',
    status: 'built',
    archetype: '.layout-video-hook (Auto-Play 8s Industrial Chatter Failure Clip)',
    asset: 'chatter_breakage.mp4 (8s) + poster frame for PDF parity',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[ویدیو به‌طور خودکار با ورود به اسلاید پخش می‌شود — حدود ۸ ثانیه!]\n' +
      'اجازه بده داوران ۳ تا ۵ ثانیه اول چتر و شکست ناگهانی رو ببینن و بشنون؛ بعد بگو: «دقیقاً همون اتفاقی که دیدین؛ راه‌حل وارداتی حتی کارکرده‌ش بالای ۲.۱ میلیارد تومانه و خدماتی هم نداره. ما توی میراسا میله ضدلرزش و قابل تنظیم ساختیم.»'
  },
  {
    id: 'SLIDE-02',
    num: '03',
    titleFa: 'مسیر ارائه میراسا',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 35,
    window: '00:40–01:15',
    status: 'built',
    archetype: '.story-arc-grid (4-Act, NO Speaker Names)',
    asset: '4-Act Box-Free Narrative Arc (بدون اسامی روی اسلاید)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — سینا: روایتگری پرانرژی و ارتباط چشمی قوی با داوران!]\n' +
      'بخش ۱ (۰۰:۳۰ تا ۰۱:۰۵): مرور پرانرژی ۴ پرده ارائه (حدود ۸ تا ۹ ثانیه برای هر پرده: مسئله و فناوری ← مشتری، بازار و رقابت ← درآمد، گانت ۹ماهه، بودجه و پیشنهاد سرمایه ← بوم کسب‌وکار و تیم).\n' +
      'تحویل به نفر بعد (۰۱:۰۵ تا ۰۱:۱۵): «برای اینکه دقیقاً لمس کنیم روی دستگاه تراش چه اتفاقی می‌افتد، ساقی اسدی مسئله را برای شما باز می‌کند.»'
  },
  {
    id: 'SLIDE-03',
    num: '04',
    titleFa: 'مسئله: چتر در تراشکاری طویل',
    speaker: 'ساقی اسدی (CPO)',
    speakerShort: 'س. اسدی',
    role: 'CPO',
    timeBudget: 180,
    window: '01:15–04:15',
    status: 'built',
    archetype: '.layout-split + 3-Layer Visual Swap (Canvas -> AI Photo -> Gap Map)',
    asset: 'Live Chatter Canvas -> AI Concept Lathe Photo -> Named Competitor Failure Map',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: ساقی کمتر یکنواخت، عامیانه‌تر و پرانرژی‌تر!]\n' +
      'گام ۱ (۰۱:۱۵–۰۱:۵۵): «صدای جیغ‌مانند دستگاه تراش رو شنیدین؟» میله موازی محور داخل شفت طویل چتر می‌کند.\n' +
      'گام ۲ (۰۱:۵۵–۰۲:۲۵): مقایسه برش پایدار با چتر بازتولیدی و شکست سریع اینسرت.\n' +
      'گام ۳ (۰۲:۲۵–۰۲:۵۰): تصویرسازی مفهومی هوش مصنوعی (شفاف بگو پیش از ساخت نمونه فیزیکی).\n' +
      'گام ۴ (۰۲:۵۰–۰۳:۳۰): سندویک/سکو (کارکرده Ø60 > ۲.۱ میلیارد)؛ پایشگر (فقط هشدار)؛ پیزو (آسیب‌پذیر).\n' +
      'گام ۵ (۰۳:۳۰–۰۳:۴۵): خلأ بازار: میراگر تنظیم‌پذیر، مقاوم و ریالی.\n' +
      'گام ۶ (۰۳:۴۵–۰۴:۰۵): شفافیت: هنوز ۰ از ۱۲ تست و ۰ از ۵۰ مصاحبه.\n' +
      'تحویل (۰۴:۰۵–۰۴:۱۵): «حالا امیرعلی نویدی راه‌حل میراسا را نشان می‌دهد.»'
  },
  {
    id: 'SLIDE-04',
    num: '05',
    titleFa: 'راه‌حل: میراگر هوشمند میراسا',
    speaker: 'امیرعلی نویدی (CTO)',
    speakerShort: 'ا. نویدی',
    role: 'CTO',
    timeBudget: 180,
    window: '04:15–07:15',
    status: 'built',
    archetype: '.layout-split + 3-Layer Visual Swap (Cutaway -> 3D Concept -> FRF Tuner)',
    asset: 'Live Cutaway Canvas -> AI 3D Exploded Concept Render -> Interactive 2-DOF FRF Tuner',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: پرانرژی، مسلط و شفاف!]\n' +
      'گام ۱ تا ۳ (۰۴:۱۵ تا ۰۵:۱۵): معماری Set B (بدنه ۸۰×۹۶۰ م.م، هسته تنگستن ۲.۹۸۶ کیلوگرم، روغن سیلیکون ۱۰,۰۰۰ سانتی‌استوک، بوش تفلونی با لقی ۰.۷۵ م.م و ضریب ایمنی حداقل ۱.۵).\n' +
      'گام ۴ تا ۵ (۰۵:۱۵ تا ۰۶:۱۰): نمایش طرح مفهومی ۳بعدی هوش مصنوعی (تأکید: «پیش از ساخت CAD نهایی»!)؛ توضیح پیچ پیش‌بار M16×1.5 (۱۳۰ تا ۲۱۰ هرتز) و حسگر مقاوم IP67 فلنج عقب + فیلتر شانه‌ای FFT.\n' +
      'گام ۶ (۰۶:۱۰ تا ۰۷:۰۵): بازی زنده با اسلایدر FRF روی نقطه بهینه ۰.۳۵ دور (۱۳۳.۸ هرتز): افت ۷۸.۲٪ پیک و ۴.۸× عمق برش پایدار (پیش‌بینی تحلیلی، در انتظار آزمون فاز ۱).\n' +
      'تحویل به نفر بعد (۰۷:۰۵ تا ۰۷:۱۵): «این فناوری برای چه کسی ساخته شده و چطور می‌فروشیم؟ تهمینه ابویی بخش مشتری و بازار را توضیح می‌دهد.»'
  },
  {
    id: 'SLIDE-05',
    num: '06',
    titleFa: 'مشتری هدف، سه‌گانه خرید و روش فروش',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '07:15–08:45',
    status: 'built',
    archetype: '.s05-layout (Triad -> B2B/B2C 62/38 Flow + 2-Col Action Bar)',
    asset: '3-Col Buying Triad + SVG Flow Connector + Asymmetric B2B/B2C Pills + Action Bar',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — منتور: تهمینه آرام و متین (~۱۲۰ کلمه/دقیقه)، مکث اجرایی!]\n' +
      'گام ۱ تا ۳ (۰۷:۱۵–۰۷:۵۰): اپراتور (تنظیم ساده FFT، دوام در کولانت)، خریدار (قیمت ریالی و تأمین بی‌تحریم)، تصمیم‌گیر (کاهش ضایعات و بازگشت سرمایه).\n' +
      'گام ۴ (۰۷:۵۰–۰۸:۲۲): فروش اصلی B2B قراردادی مستقیم به صنایع سنگین/نیروگاهی/دریایی (دمو A/B، فاکتور رسمی، ۴۰٪ پیش‌پرداخت، سرویس). B2C: میله Ø80 مصرفی عام نیست؛ فقط کیت آب‌بند Viton، یدکی و مشاوره تک‌مالک.\n' +
      'گام ۵ (۰۸:۲۲–۰۸:۳۸): ورود از تکنام و پرشین؛ رفع تردید کارگاهی با دمو مقایسه‌ای در محل.\n' +
      'پل (۰۸:۳۸–۰۸:۴۵): «این کارگاه‌ها کجا متمرکزند و اندازه بازار ایران چقدر است؟»'
  },
  {
    id: 'SLIDE-06',
    num: '07',
    titleFa: 'شواهد بازار و تمرکز جغرافیایی',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '08:45–10:15',
    status: 'built',
    archetype: '.s06-split + 2-Layer Visual Swap (TAM/SAM/SOM Chart -> Iran Beachhead Map)',
    asset: 'Upgraded 30px Bar Chart (Steps 1-3) -> Stylized Iran Beachhead Map w/ Radar & Ph3 Arcs (Steps 4-5)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — تهمینه: آرام، ساختاریافته و با لحن معتبر اجرایی.]\n' +
      'گام ۱ تا ۳ (۰۸:۴۵–۰۹:۲۵): کل بازار ایران ۸۰ تا ۲۸۰ میله سالانه (۱۱۰.۴ تا ۴۷۶ میلیارد)، در دسترس ۴۰ تا ۷۰ کارگاه، سهم سه‌ساله ۸ تا ۳۰ میله.\n' +
      'گام ۴ (۰۹:۲۵–۰۹:۵۵): نقشه تمرکز ورود تهران و البرز (۳۵ تا ۴۰٪ = ۱۴ تا ۲۸ کارگاه در شمس‌آباد، چهاردانگه، شهر قدس و فردیس — مبنا: ۵۶۱ کارگاه رنتک؛ در صمت سهم کل صنعت ~۱۷٪ است اما تراکم دقیق طویل بالاتر برآورد می‌شود). توسعه فاز ۳+: اصفهان، اراک، اهواز.\n' +
      'گام ۵ (۰۹:۵۵–۱۰:۰۷): شفافیت: ۰ از ۵۰ مصاحبه تکمیل شده؛ همه اعداد برآورد اولیه هستند.\n' +
      'تحویل (۱۰:۰۷–۱۰:۱۵): «حالا آناهیتا کاکاوند رقبا، مدل درآمد و خدمات پس از فروش را ارائه می‌کند.»'
  },
  {
    id: 'SLIDE-07',
    num: '08',
    titleFa: 'مقایسه رقبا و مزیت رقابتی',
    speaker: 'آناهیتا کاکاوند (CBDO)',
    speakerShort: 'آ. کاکاوند',
    role: 'CBDO',
    timeBudget: 90,
    window: '10:15–11:45',
    status: 'built',
    archetype: '.matrix-table (Named Global Competitors 5x5)',
    asset: '5x5 Matrix w/ Explicit Brand Names (Sandvik/Seco/ISCAR/Kennametal/MAQ/PZT)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: پرانرژی، تیز و دقیق!]\n' +
      'گام ۱ (۱۰:۱۵ تا ۱۰:۵۰): نام بردن صریح از رقبا! Sandvik (سندویک)، Seco (سکو)، ISCAR (ایسکار)، Kennametal (کنامتال)، MAQ (ماک) و سامانه‌های PZT. با ضریب ۲× واردات، حتی سندویک کارکرده Ø60 در ایران ۲.۱ میلیارد تومان است (۲۳٪ گران‌تر از لیست میراسا).\n' +
      'گام ۲ تا ۴ (۱۰:۵۰ تا ۱۱:۳۰): برتری میراسا در تنظیم ۱۳۰ تا ۲۱۰ هرتز، نمایشگر FFT و سرویس داخلی در برابر ابزارهای پلمب و تحریمی.\n' +
      'گام ۵ (۱۱:۳۰ تا ۱۱:۳۸): صداقت درباره محدودیت: میراسا هنوز در کارگاه تست نشده است.\n' +
      'پل به اسلاید بعد (۱۱:۳۸ تا ۱۱:۴۵): «حالا ببینیم با این مزیت قیمتی و خدماتی، مدل درآمد و ساختار بهای تمام‌شده میراسا چطور کار می‌کند.»'
  },
  {
    id: 'SLIDE-08',
    num: '09',
    titleFa: 'مدل درآمد، بهای تمام‌شده و خدمات پس از فروش',
    speaker: 'آناهیتا کاکاوند (CBDO)',
    speakerShort: 'آ. کاکاوند',
    role: 'CBDO',
    timeBudget: 90,
    window: '11:45–13:15',
    status: 'built',
    archetype: '.layout-split + COGS Localization Bar + After-Sales Box',
    asset: '2-Bar COGS Drop (925 -> 485 MT, -47.5%) + After-Sales SLA Package',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — پرانرژی و شفاف!]\n' +
      'گام ۱ تا ۳ (۱۱:۴۵ تا ۱۲:۲۵): فروش مستقیم B2B (۱.۳۸ میلیارد) و لیست کانال (۱.۷۰ میلیارد)؛ نخستین درآمد ماه ۱۰ با ۴۰٪ پیش‌پرداخت و ۶۰٪ تحویل؛ سربه‌سر عملیاتی ۴ میله (۲ میله بومی).\n' +
      'گام ۴ (۱۲:۲۵ تا ۱۲:۵۰): بسته خدمات پس از فروش (مبتنی بر ذخیره ۳٪ گارانتی WARR_RES): ۱۲ ماه گارانتی مکانیکی، سرویس ۶ماهه، پاسخ ۲۴ / اعزام ۷۲ ساعته تهران و البرز و آموزش رایگان + کیت آب‌بند.\n' +
      'گام ۵ (۱۲:۵۰ تا ۱۳:۰۷): بومی‌سازی تنگستن نزدیک‌خالص و ماژول ADXL1002 بهای تمام‌شده را ۴۷.۵٪ کاهش می‌دهد (۹۲۵ ← ۴۸۵ م.ت) و حاشیه سود خالص پس از ۳٪ گارانتی از ۳۰٪ به ۶۱.۸٪ می‌رسد.\n' +
      'تحویل به نفر بعد (۱۳:۰۷ تا ۱۳:۱۵): «در ادامه محمد بشارت گانت چارت اجرا، جدول هزینه‌ها و پیشنهاد سرمایه‌گذاری را توضیح می‌دهد.»'
  },
  {
    id: 'SLIDE-09',
    num: '10',
    titleFa: 'نقشه راه و گانت چارت ۹ماهه',
    speaker: 'محمد بشارت (COO)',
    speakerShort: 'م. بشارت',
    role: 'COO',
    timeBudget: 55,
    window: '13:15–14:10',
    status: 'built',
    archetype: '.gantt-layout (SWAPPED! Visual RTL Gantt Chart)',
    asset: 'Animated 6-Track RTL Gantt Chart (M1-M9 + Ph3) w/ Gate 1 & Gate 2',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: محمد روی ادای تمیز کلمات کلیدی تمرین کند — روان، پرانرژی، با ریتم یکنواخت و بدون تپق!]\n' +
      'گام ۱ تا ۲ (۱۳:۱۵ تا ۱۳:۳۸): اشاره روی گانت چارت به فاز ۱ (م۱ تا م۳): طراحی CAD/FEA، ساخت PoC و آزمون FRF پیش از خرید تنگستن (۰.۹۹ میلیارد تومان).\n' +
      'گام ۳ تا ۴ (۱۳:۳۸ تا ۱۳:۵۸): فاز ۲ (م۴ تا م۹): تأمین تنگستن، ساخت ۳ نمونه، شیکر ۸ساعته و ۳ دمو کارگاهی به موازات ۱۸۰ میلیون تومان تبلیغات ۹ماهه، تا ورود به پایلوت ۱۰عددی در ماه ۱۰ (۱۱.۵۵ میلیارد تومان).\n' +
      'گام ۵ (۱۳:۵۸ تا ۱۴:۰۵): تأکید بر دروازه ایمنی سرمایه و کف نقدینگی منفی ۱.۰۱ میلیارد با ۴۰٪ پیش‌پرداخت.\n' +
      'پل به اسلاید بعد (۱۴:۰۵ تا ۱۴:۱۰): «حالا ریزِ همین ۴ هزار و ۶۴۰ میلیون تومان را در جدول هزینه‌ها ببینیم.»'
  },
  {
    id: 'SLIDE-10',
    num: '11',
    titleFa: 'جدول هزینه‌ها و بودجه ۹ماهه',
    speaker: 'محمد بشارت (COO)',
    speakerShort: 'م. بشارت',
    role: 'COO',
    timeBudget: 65,
    window: '14:10–15:15',
    status: 'built',
    archetype: '.finance-table-layout (SWAPPED! Hero Bar + 7-Row Cost Table)',
    asset: '7-Row + Total Booktabs Cost Table (Real Lab + 180 MT Ads) + Stacked Bar',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[محمد: «۴.۶۴ میلیارد»، «۲۸۱.۵ میلیون» و «۱۸۰ میلیون» را شمرده بگو!]\n' +
      'گام ۱ (۱۴:۱۰–۱۴:۲۲): نقدی ۹ماهه ۴.۶۴ میلیارد (فاز ۱: ۹۸۵.۳ میلیون · فاز ۲: ۳.۶۵ میلیارد).\n' +
      'گام ۲ (۱۴:۲۲–۱۴:۳۵): ۶۴.۸٪ مواد و واردات ۱۰۰٪ (۳.۰۱ میلیارد، ضریب ۲×) + ابزار، ساخت و تیم.\n' +
      'گام ۳ (۱۴:۳۵–۱۴:۴۶): ۴۹ ساعت آزمون مودال و شیکر (تعرفه آزاد) + کارگاه = ۲۸۱.۵ میلیون.\n' +
      'گام ۴ (۱۴:۴۶–۱۴:۵۶): ۱۸۰ میلیون تبلیغات، نمایشگاه و ۳ دمو کارگاهی.\n' +
      'گام ۵ (۱۴:۵۶–۱۵:۰۵): جمع مستقیم ۳.۸۷ میلیارد + ۲۰٪ ذخیره مهندسی (۷۷۳.۲ میلیون).\n' +
      'گام ۶ (۱۵:۰۵–۱۵:۱۵): جمع کل ۴.۶۴ میلیارد (۱۵,۴۸۳ دلار). پل: «حالا تأمین مالی و پیشنهاد سرمایه را ببینیم.»'
  },
  {
    id: 'SLIDE-11',
    num: '12',
    titleFa: 'ساختار تأمین مالی و پیشنهاد سرمایه‌گذاری',
    speaker: 'محمد بشارت (COO)',
    speakerShort: 'م. بشارت',
    role: 'COO',
    timeBudget: 60,
    window: '15:15–16:15',
    status: 'built',
    archetype: '.investor-layout (Plant X S16-S17 Inspired + Funding Donut)',
    asset: 'Funding Ring Chart + Deal Card (25% Seed Equity) + Unit Economics Strip',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[محمد: آرام، مطمئن و شمرده — دعوت شفاف از سرمایه‌گذار!]\n' +
      'گام ۱ (۱۵:۱۵–۱۵:۳۰): منابع ۹ماهه ۴.۷۴ میلیارد: تیم ۹۸.۷ میلیون (۲.۱٪) + سرمایه‌گذار ۹۸۵.۳ میلیون و ۳.۶۵ میلیارد.\n' +
      'گام ۲ (۱۵:۳۰–۱۵:۴۰): فاز ۳ (۱۱.۵۵ میلیارد): ۴۸٪ پیش‌پرداخت مشتری (۵.۵۲) + ۵۲٪ تسهیلات دانش‌بنیان (۶.۰۳).\n' +
      'گام ۳ (۱۵:۴۰–۱۵:۵۸): پیشنهاد بذر: ۲۵٪ سهام ممتاز (پیش‌ازسرمایه ۱۳.۹۲ میلیارد) · هدف حدود ۲.۳× سال ۳ (مشروط).\n' +
      'گام ۴ (۱۵:۵۸–۱۶:۰۸): اقتصاد واحد: بها ۹۲۵ ← ۴۸۵ میلیون، حاشیه ۳۰٪ ← ۶۱.۸٪، سربه‌سر ۶ میله بومی.\n' +
      'تحویل (۱۶:۰۸–۱۶:۱۵): «در پایان، سینا شریفی بوم مدل کسب‌وکار و تیم بنیان‌گذار را ارائه می‌دهد.»'
  },
  {
    id: 'SLIDE-12',
    num: '13',
    titleFa: 'بوم مدل کسب‌وکار میراسا',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 45,
    window: '16:15–17:00',
    status: 'built',
    archetype: '.bmc-grid (Pure-Persian 9-Block Osterwalder BMC)',
    asset: '9-Block Minimalist White-Mode Business Model Canvas',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[سینا: پرانرژی، یکپارچه‌سازی فناوری، بازار و مالی در یک تصویر!]\n' +
      'گام ۱ (۱۶:۱۵–۱۶:۲۴): مشتری و ارزش: کارگاه‌های تهران‌ـ‌البرز ← افت ۷۸.۲٪ چتر، تنظیم کارگاهی، ۳۴٪ ارزان‌تر.\n' +
      'گام ۲ (۱۶:۲۴–۱۶:۳۱): ورود به بازار: دمو A/B، سرویس ۶ماهه، فروش مستقیم B2B و یدکی شبه‌B2C.\n' +
      'گام ۳ (۱۶:۳۱–۱۶:۴۰): اجرا و تأمین: هونینگ، FRF، تیم ۶نفره، آزمایشگاه تعرفه آزاد و پایلوت تکنام و پرشین.\n' +
      'گام ۴ (۱۶:۴۰–۱۶:۵۰): اقتصاد بوم: ۱.۳۸ تا ۱.۷۰ میلیارد + سرویس در برابر ۴.۶۴ میلیارد توسعه و ۱.۲۶ میلیارد OpEx.\n' +
      'گام ۵ (۱۶:۵۰–۱۷:۰۰): نمای کامل بوم — فاز ۱ فقط ۹۸۵ میلیون، حرکت به معرفی تیم بنیان‌گذار.'
  },
  {
    id: 'SLIDE-13',
    num: '14',
    titleFa: 'با سپاس از توجه شما',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 60,
    window: '17:00–18:00',
    status: 'built',
    archetype: '.layout-closing-team (Living Mirasa Medallion + Founders w/ Emails)',
    asset: 'Centered Closing Hero -> Team Pillars w/ Roles & UT Emails',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[سینا: گرم، پرانرژی و با افتخار در معرفی تیم!]\n' +
      'گام ۱ (۱۷:۰۰–۱۷:۱۰): مکث روی پیام سپاس، شعار و مدالیون میراسا (میرایی چتر ← پایداری).\n' +
      'گام ۲ (۱۷:۱۰–۱۷:۲۲): راهبری و عملیات — سینا شریفی و محمد بشارت.\n' +
      'گام ۳ (۱۷:۲۲–۱۷:۳۴): فنی و محصول — امیرعلی نویدی و ساقی اسدی.\n' +
      'گام ۴ (۱۷:۳۴–۱۷:۴۶): بازار و فروش — تهمینه ابویی و آناهیتا کاکاوند.\n' +
      'گام ۵ (۱۷:۴۶–۱۸:۰۰): سپاس از دکتر یوسفی‌کما، مهندس مجردی، مهندس پورمند و داوران؛ پرسش‌وپاسخ (JURY_QA_CHEATSHEET.md).'
  }
];
