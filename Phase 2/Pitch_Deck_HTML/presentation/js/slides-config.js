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
    timeBudget: 30,
    window: '00:00–00:30',
    status: 'built',
    archetype: '.layout-cover + Large Full-Color Mirasa Mark + Slogan',
    asset: 'Live 60fps Horizon Damping Wave + UT/ENG (Right) + 168px Mirasa Mark (Top-Left)',
    hideLogos: true,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: سینا پرانرژی‌تر، با اعتمادبه‌نفس و شروع کوبنده!]\n' +
      'بخش ۱ (۰۰:۰۰ تا ۰۰:۱۶): سلام گرم و پرانرژی به دکتر یوسفی‌کما، دستیاران و داوران محترم! معرفی میراسا با شعار: «تراشکاری پایدار، دقیق و بدون چتر» (۱ ثانیه مکث مطمئن پس از شعار).\n' +
      'بخش ۲ (۰۰:۱۶ تا ۰۰:۳۰): اعلام لنگر مالی/مهندسی (مبنای ۱۴۰۵/۰۹/۱۲، دلار ۲۹۹٬۷۰۰ تومان) و رفتن سریع به مسیر ارائه.'
  },
  {
    id: 'SLIDE-02',
    num: '02',
    titleFa: 'مسیر ارائه میراسا',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 45,
    window: '00:30–01:15',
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
    num: '03',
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
      'گام ۱ تا ۲ (۰۱:۱۵ تا ۰۲:۱۵): با لحن ساده و کارگاهی توضیح بده که وقتی شفت پله‌دار است نمی‌شود لینت زد و میله با طول آزاد زیاد شروع به «لرزش و صدای جیغ‌مانند چتر» می‌کند.\n' +
      'گام ۳ (۰۲:۱۵ تا ۰۲:۴۵): اشاره به تصویرسازی مفهومی هوش مصنوعی از ماشین‌کاری طویل (شفاف بگو عکس مفهومی است نه تست واقعی).\n' +
      'گام ۴ تا ۷ (۰۲:۴۵ تا ۰۳:۴۵): سندویک و سکو تک‌فرکانسه‌اند و کارکرده Ø60 بیش از ۲.۱ میلیارد آب می‌خورد؛ پایشگر فقط هشدار می‌دهد؛ پیزو زیر براده و کولانت خراب می‌شود.\n' +
      'گام ۸ (۰۳:۴۵ تا ۰۴:۰۵): شفافیت صادقانه: هنوز تست آزمایشگاهی (۰ از ۱۲) و مصاحبه میدانی (۰ از ۵۰) انجام نشده است.\n' +
      'تحویل به نفر بعد (۰۴:۰۵ تا ۰۴:۱۵): «حالا امیرعلی نویدی نشان می‌دهد راه‌حل مکانیکی‌ـ‌الاستومری میراسا چطور این مشکل را جمع می‌کند.»'
  },
  {
    id: 'SLIDE-04',
    num: '04',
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
    num: '05',
    titleFa: 'مشتری هدف، سه‌گانه خرید و روش فروش',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '07:15–08:45',
    status: 'built',
    archetype: '.layout-triad + B2B/B2C Sales Model Strip',
    asset: '3-Col Buying Triad + Explicit B2B vs B2C Framing + Entry Strip',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — نظر منتور: تهمینه آرام‌تر و متین‌تر — کمتر هیجانی، با ریتم مطمئن و اجرایی!]\n' +
      'گام ۱ تا ۳ (۰۷:۱۵ تا ۰۷:۵۵): تفکیک آرام و دقیق استفاده‌کننده (اپراتور)، خریدار (تدارکات) و تصمیم‌گیر (مدیر تولید/مالک).\n' +
      'گام ۴ تا ۵ (۰۷:۵۵ تا ۰۸:۲۵): شفاف‌سازی روش فروش B2B (فروش مستقیم قراردادی به کارگاه‌های سنگین و صنایع نیروگاهی) در برابر B2C (Ø80 مصرفی عام نیست؛ کانال آنلاین فقط برای قطعات یدکی، کیت آب‌بند و کارگاه‌های تک‌مالک).\n' +
      'گام ۶ تا ۷ (۰۸:۲۵ تا ۰۸:۴۵): ورود اول از طریق کارگاه‌های چابک (تکنام و پرشین)؛ مانع اصلی: نیاز به دمو مقایسه‌ای در محل.'
  },
  {
    id: 'SLIDE-06',
    num: '06',
    titleFa: 'شواهد بازار و تمرکز جغرافیایی',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '08:45–10:15',
    status: 'built',
    archetype: '.layout-split + Grouped Bar Canvas + Beachhead Strip',
    asset: 'Iran TAM/SAM/SOM Chart + Tehran/Alborz Beachhead Focus',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — تهمینه: آرام، ساختاریافته و با لحن معتبر اجرایی.]\n' +
      'گام ۱ تا ۳ (۰۸:۴۵ تا ۰۹:۲۵): کل بازار ایران ۸۰ تا ۲۸۰ میله سالانه (۱۱۰.۴ تا ۴۷۶ میلیارد)، بازار در دسترس ۴۰ تا ۷۰ کارگاه، سهم سه‌ساله ۸ تا ۳۰ میله.\n' +
      'گام ۴ (۰۹:۲۵ تا ۰۹:۵۵): محدودسازی هوشمند بازار ورود به کریدور تهران و البرز (۳۵ تا ۴۰٪ کارگاه‌های هدف، معادل ۱۴ تا ۲۸ کارگاه در شمس‌آباد، چهاردانگه، شهر قدس و فردیس — برآورد اولیه بر پایه ۵۶۱ کارگاه رنتک؛ در آمار صمت سهم کل صنعت کشور ~۱۷٪ است اما تراکم ماشین‌کاری دقیق طویل در این کریدور بالاتر برآورد می‌شود). توسعه بعدی: اصفهان، اراک، اهواز.\n' +
      'گام ۵ (۰۹:۵۵ تا ۱۰:۰۷): شفافیت: ۰ از ۵۰ مصاحبه میدانی انجام شده و همه اعداد برآورد اولیه هستند.\n' +
      'تحویل به نفر بعد (۱۰:۰۷ تا ۱۰:۱۵): «حالا آناهیتا کاکاوند رقبا، مدل درآمد و خدمات پس از فروش را ارائه می‌کند.»'
  },
  {
    id: 'SLIDE-07',
    num: '07',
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
      'گام ۵ (۱۱:۳۰ تا ۱۱:۴۵): صداقت درباره محدودیت: میراسا هنوز در کارگاه تست نشده است.'
  },
  {
    id: 'SLIDE-08',
    num: '08',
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
      'گام ۱ تا ۴ (۱۱:۴۵ تا ۱۲:۲۵): فروش مستقیم B2B به قیمت ۱.۳۸ میلیارد و لیست کانال ۱.۷۰ میلیارد؛ نخستین درآمد ماه ۱۰ با شرایط ۴۰٪ پیش‌پرداخت و ۶۰٪ تحویل.\n' +
      'گام ۵ (۱۲:۲۵ تا ۱۲:۵۰): معرفی بسته خدمات پس از فروش: ۱۲ ماه گارانتی مکانیکی، سرویس دوره‌ای ۶ماهه (تعویض رینگ و شارژ روغن و بازکالیبراسیون)، پاسخ ۲۴ ساعته / اعزام ۷۲ ساعته تهران‌ـ‌البرز و آموزش رایگان اپراتور.\n' +
      'گام ۶ (۱۲:۵۰ تا ۱۳:۰۷): بومی‌سازی تنگستن نزدیک‌خالص و ماژول ADXL1002 بهای تمام‌شده را ۴۷.۵٪ پایین می‌آورد (حاشیه سود ۳۰٪ ← ۶۱.۸٪).\n' +
      'تحویل به نفر بعد (۱۳:۰۷ تا ۱۳:۱۵): «در ادامه محمد بشارت گانت چارت اجرا، جدول هزینه‌ها و پیشنهاد سرمایه‌گذاری را توضیح می‌دهد.»'
  },
  {
    id: 'SLIDE-09',
    num: '09',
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
      'گام ۳ تا ۴ (۱۳:۳۸ تا ۱۳:۵۸): فاز ۲ (م۴ تا م۹): تامین تنگستن، ساخت ۳ نمونه، شیکر ۸ساعته و ۳ دمو کارگاهی به موازات تبلیغات ۹ماهه، تا ورود به پایلوت ۱۰عددی در ماه ۱۰.\n' +
      'گام ۵ (۱۳:۵۸ تا ۱۴:۱۰): تأکید بر دروازه ایمنی سرمایه و کف نقدینگی منفی ۱.۰۱ میلیارد با ۴۰٪ پیش‌پرداخت.'
  },
  {
    id: 'SLIDE-10',
    num: '10',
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
      '[لحن — محمد: روی اعداد مکث کن و «چهار هزار و ششصد و چهل»، «دویست و هشتاد و یک» و «صد و هشتاد» را شمرده و واضح بگو!]\n' +
      'گام ۱ (۱۴:۱۰ تا ۱۴:۳۵): اعلام شفاف بودجه جدید: ۴,۶۴۰.۴ میلیون تومان (شامل ۲۰٪ ذخیره احتیاطی). دو اصلاح کلیدی نسبت به نسخه قبلی!\n' +
      'گام ۲ (۱۴:۳۵ تا ۱۵:۱۵): مرور سریع ردیف‌ها: (۱) ۶۴.۸٪ مواد ویژه و واردات ۱۰۰٪؛ (۲) حذف کامل فرض آزمایشگاه رایگان دانشگاه و قیمت‌گذاری ردیف ۵ با تعرفه آزاد صنعتی (۴۹ ساعت × ۴.۵ م.ت + کارگاه = ۲۸۱.۵ م.ت)؛ (۳) اضافه شدن ۱۸۰ م.ت بودجه تبلیغات و دمو ۹ماهه در ردیف ۶!'
  },
  {
    id: 'SLIDE-11',
    num: '11',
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
      '[لحن — محمد: جمع‌بندی مطمئن و دعوت شفاف از سرمایه‌گذار!]\n' +
      'گام ۱ تا ۲ (۱۵:۱۵ تا ۱۵:۳۸): ساختار سرمایه ۹ماهه: ۲.۱٪ آورده غیرنقدی تیم (۹۸.۷ م.ت) + ۹۷.۹٪ سرمایه دو مرحله‌ای سرمایه‌گذار (۹۹۱.۴ + ۳,۶۴۹.۰ م.ت). فاز ۳ با پیش‌پرداخت مشتری و تسهیلات دانش‌بنیان.\n' +
      'گام ۳ تا ۴ (۱۵:۳۸ تا ۱۶:۰۷): پیشنهاد مشخص به سرمایه‌گذار: ۲۵٪ سهام ممتاز بذر در برابر ۴.۶۴ میلیارد (ارزش‌گذاری پیش‌ازسرمایه ۱۳.۹۲ میلیارد) با بازدهی هدف حدود ۲.۳× در سناریوی پایه سال ۳ (مشروط به بومی‌سازی و آزمون میدانی).\n' +
      'تحویل به نفر بعد (۱۶:۰۷ تا ۱۶:۱۵): «در پایان، سینا شریفی بوم مدل کسب‌وکار و معرفی تیم بنیان‌گذار را ارائه می‌دهد.»'
  },
  {
    id: 'SLIDE-12',
    num: '12',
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
      '[لحن — سینا: جمع‌بندی پرانرژی که فناوری، بازار و مالی را در یک تصویر واحد به هم وصل می‌کند!]\n' +
      'بخش ۱ (۱۶:۱۵ تا ۱۶:۴۵): مرور سریع بلوک‌های کلیدی بوم: بخش مشتری تهران‌ـ‌البرز، ارزش پیشنهادی تنظیم‌پذیر و ریالی، فروش مستقیم B2B، درآمد فروش + سرویس دوره‌ای و شرکای کلیدی پایلوت (تکنام و پرشین).\n' +
      'بخش ۲ (۱۶:۴۵ تا ۱۷:۰۰): جمع‌بندی منطق کاهش ریسک (فاز ۱ فقط ۰.۹۹ میلیارد پیش از خرید تنگستن) و حرکت به اسلاید پایانی.'
  },
  {
    id: 'SLIDE-13',
    num: '13',
    titleFa: 'با سپاس از توجه شما',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 60,
    window: '17:00–18:00',
    status: 'built',
    archetype: '.layout-closing-team (Merged Closing + ONLY Place for Team Names)',
    asset: 'Thank You + Slogan + Horizon SVG + 6 Founding Members w/ Roles & IDs',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      '[لحن — سینا: گرم، پرانرژی و با افتخار در معرفی تیم!]\n' +
      'بخش ۱ (۱۷:۰۰ تا ۱۷:۴۰): معرفی تمام ۶ عضو تیم بنیان‌گذار با سمت و مسئولیت دقیق (سینا شریفی مدیرعامل، محمد بشارت عملیات و مالی، امیرعلی نویدی مدیر فنی، ساقی اسدی مدیر محصول، تهمینه ابویی بازاریابی، آناهیتا کاکاوند توسعه کسب‌وکار).\n' +
      'بخش ۲ (۱۷:۴۰ تا ۱۸:۰۰): سپاس از دکتر یوسفی‌کما، مهندس مجردی، مهندس پورمند و داوران محترم؛ دعوت پرانرژی به پرسش‌وپاسخ (فایل JURY_QA_CHEATSHEET.md باز بماند).'
  }
];
