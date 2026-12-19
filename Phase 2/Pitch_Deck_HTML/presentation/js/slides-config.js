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
      '[Tone — Mentor Feedback: Sina MORE ENERGETIC & confident, punchy opening!]\n' +
      'Beat 1 (0:00-0:16): سلام گرم و پرانرژی به دکتر یوسفی‌کما، دستیاران و داوران محترم! معرفی میراسا با شعار: «تراشکاری پایدار، دقیق و بدون چتر».\n' +
      'Beat 2 (0:16-0:30): اعلام لنگر مالی/مهندسی (مبنای ۱۴۰۵/۰۹/۱۲، دلار ۲۹۹٬۷۰۰ تومان) و رفتن سریع به مسیر ارائه.'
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
      '[Tone — Sina: Energetic storytelling, strong eye contact!]\n' +
      'Beat 1 (0:30-0:55): توضیح ۴ پرده ارائه (مسئله و فناوری ← بازار و رقابت ← درآمد، گانت چارت، جدول هزینه و سرمایه‌گذار ← بوم کسب‌وکار و تیم).\n' +
      'Handoff (0:55-1:15): «برای اینکه دقیقاً لمس کنیم روی دستگاه تراش چه اتفاقی می‌افتد، ساقی اسدی مسئله را برای شما باز می‌کند.»'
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
      '[Tone — Mentor Feedback: Saghi LESS monotone, MORE conversational & enthusiastic («عامیانه‌تر و پرانرژی‌تر»)!]\n' +
      'Step 1-2 (1:15-2:15): با لحن ساده و کارگاهی توضیح بده که وقتی شفت پله‌دار است نمی‌شود لینت زد و میله با طول آزاد زیاد شروع به «لرزش و صدای جیغ‌مانند چتر» می‌کند.\n' +
      'Step 3 (2:15-2:45): اشاره به تصویرسازی مفهومی هوش مصنوعی از ماشین‌کاری طویل (شفاف بگو عکس مفهومی است نه تست واقعی).\n' +
      'Step 4-7 (2:45-3:45): سندویک و سکو تک‌فرکانسه‌اند و کارکرده Ø60 بیش از ۲.۱ میلیارد آب می‌خورد؛ پایشگر فقط هشدار می‌دهد؛ پیزو زیر براده و کولانت خراب می‌شود.\n' +
      'Step 8 (3:45-4:05): شفافیت صادقانه: هنوز تست آزمایشگاهی (۰/۱۲) و مصاحبه میدانی (۰/۵۰) انجام نشده است.\n' +
      'Handoff (4:05-4:15): «حالا امیرعلی نویدی نشان می‌دهد راه‌حل مکانیکی‌ـ‌الاستومری میراسا چطور این مشکل را جمع می‌کند.»'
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
      '[Tone — Mentor Feedback: Enthusiastic & crisp!]\n' +
      'Step 1-3 (4:15-5:15): معماری Set B (بدنه ۸۰×۹۶۰ م.م، هسته تنگستن ۲.۹۸۶ کیلوگرم، روغن سیلیکون ۱۰,۰۰۰ سانتی‌استوک، بوش تفلونی با لقی ۰.۷۵ م.م و ضریب ایمنی ≥۱.۵).\n' +
      'Step 4-5 (5:15-6:10): نمایش طرح مفهومی ۳بعدی هوش مصنوعی (تأکید: «پیش از ساخت CAD نهایی»!)؛ توضیح پیچ پیش‌بار M16×1.5 (۱۳۰–۲۱۰ هرتز) و حسگر مقاوم IP67 فلنج عقب + فیلتر شانه‌ای FFT.\n' +
      'Step 6 (6:10-7:05): بازی زنده با اسلایدر FRF روی نقطه بهینه ۰.۳۵ دور (۱۳۳.۸ هرتز): افت ۷۸.۲٪ پیک و ۴.۸× عمق برش پایدار (پیش‌بینی تحلیلی، در انتظار آزمون فاز ۱).\n' +
      'Handoff (7:05-7:15): «این فناوری برای چه کسی ساخته شده و چطور می‌فروشیم؟ تهمینه ابویی بخش مشتری و بازار را توضیح می‌دهد.»'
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
      '[Tone — Mentor Feedback: Tahmineh CALMER & more grounded — LESS overly excited! Measured, confident pitch!]\n' +
      'Step 1-3 (7:15-7:55): تفکیک آرام و دقیق استفاده‌کننده (اپراتور)، خریدار (تدارکات) و تصمیم‌گیر (مدیر تولید/مالک).\n' +
      'Step 4-5 (7:55-8:25): شفاف‌سازی روش فروش B2B (فروش مستقیم قراردادی به کارگاه‌های سنگین و صنایع نیروگاهی) در برابر B2C (Ø80 مصرفی عام نیست؛ کانال آنلاین فقط برای قطعات یدکی، کیت آب‌بند و کارگاه‌های تک‌مالک).\n' +
      'Step 6-7 (8:25-8:45): ورود اول از طریق کارگاه‌های چابک (تکنام و پرشین)؛ مانع اصلی: نیاز به دمو مقایسه‌ای در محل.'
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
      '[Tone — Tahmineh: Calm, structured, credible executive cadence.]\n' +
      'Step 1-3 (8:45-9:25): کل بازار ایران ۸۰ تا ۲۸۰ میله سالانه (۱۱۰.۴–۴۷۶ میلیارد)، بازار در دسترس ۴۰–۷۰ کارگاه، سهم سه‌ساله ۸–۳۰ میله.\n' +
      'Step 4 (9:25-9:55): محدودسازی هوشمند بازار ورود به کریدور تهران و البرز (~۳۵–۴۰٪ کارگاه‌های هدف، معادل ۱۵–۲۸ کارگاه در شمس‌آباد، چهاردانگه، شهر قدس و فردیس — برآورد اولیه بر پایه ۵۶۱ کارگاه رنتک و تمرکز ~۱۷٪ صنعت کشور در آمار صمت). توسعه بعدی: اصفهان، اراک، اهواز.\n' +
      'Step 5 (9:55-10:07): شفافیت: ۰ از ۵۰ مصاحبه میدانی انجام شده و همه اعداد برآورد اولیه هستند.\n' +
      'Handoff (10:07-10:15): «حالا آناهیتا کاکاوند رقبا، مدل درآمد و خدمات پس از فروش را ارائه می‌کند.»'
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
      '[Tone — Mentor Feedback: Energetic & sharp!]\n' +
      'Step 1 (10:15-10:50): نام بردن صریح از رقبا! Sandvik (سندویک)، Seco (سکو)، ISCAR (ایسکار)، Kennametal (کنامتال)، MAQ (ماک) و سامانه‌های PZT. با ضریب ۲× واردات، حتی سندویک کارکرده Ø60 در ایران ۲.۱ میلیارد تومان است (۲۳٪ گران‌تر از لیست میراسا).\n' +
      'Step 2-4 (10:50-11:30): برتری میراسا در تنظیم ۱۳۰–۲۱۰ هرتز، نمایشگر FFT و سرویس داخلی در برابر ابزارهای پلمب و تحریمی.\n' +
      'Step 5 (11:30-11:45): صداقت درباره محدودیت: میراسا هنوز در کارگاه تست نشده است.'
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
      '[Tone — Enthusiastic & crisp!]\n' +
      'Step 1-4 (11:45-12:25): فروش مستقیم B2B به قیمت ۱.۳۸ میلیارد و لیست کانال ۱.۷۰ میلیارد؛ نخستین درآمد ماه ۱۰ با شرایط ۴۰٪ پیش‌پرداخت و ۶۰٪ تحویل.\n' +
      'Step 5 (12:25-12:50): معرفی بسته خدمات پس از فروش: ۱۲ ماه گارانتی مکانیکی، سرویس دوره‌ای ۶ماهه (تعویض رینگ و شارژ روغن و بازکالیبراسیون)، پاسخ ۲۴ ساعته / اعزام ۷۲ ساعته تهران‌ـ‌البرز و آموزش رایگان اپراتور.\n' +
      'Step 6 (12:50-13:07): بومی‌سازی تنگستن نزدیک‌خالص و ماژول ADXL1002 بهای تمام‌شده را ۴۷.۵٪ پایین می‌آورد (حاشیه سود ۳۰٪ ← ۶۱.۸٪).\n' +
      'Handoff (13:07-13:15): «در ادامه محمد بشارت گانت چارت اجرا، جدول هزینه‌ها و پیشنهاد سرمایه‌گذاری را توضیح می‌دهد.»'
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
      '[Tone — Mentor Feedback: Mohammad REHEARSE key words cleanly — crisp, energetic, steady pacing, no filler words!]\n' +
      'Step 1-2 (13:15-13:38): اشاره روی گانت چارت به فاز ۱ (م۱ تا م۳): طراحی CAD/FEA، ساخت PoC و آزمون FRF پیش از خرید تنگستن (۰.۹۹ میلیارد تومان).\n' +
      'Step 3-4 (13:38-13:58): فاز ۲ (م۴ تا م۹): تامین تنگستن، ساخت ۳ نمونه، شیکر ۸ساعته و ۳ دمو کارگاهی به موازات تبلیغات ۹ماهه، تا ورود به پایلوت ۱۰عددی در ماه ۱۰.\n' +
      'Step 5 (13:58-14:10): تأکید بر دروازه ایمنی سرمایه و کف نقدینگی منفی ۱.۰۱ میلیارد با ۴۰٪ پیش‌پرداخت.'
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
      '[Tone — Mohammad: Slow down on numbers, articulate «چهار هزار و ششصد و چهل», «دویست و هشتاد و یک», «صد و هشتاد» cleanly!]\n' +
      'Step 1 (14:10-14:35): اعلام شفاف بودجه جدید: ۴,۶۴۰.۴ میلیون تومان (شامل ۲۰٪ ذخیره احتیاطی). دو اصلاح کلیدی نسبت به نسخه قبلی!\n' +
      'Step 2 (14:35-15:15): مرور سریع ردیف‌ها: (۱) ۶۴.۸٪ مواد ویژه و واردات ۱۰۰٪؛ (۲) حذف کامل فرض آزمایشگاه رایگان دانشگاه و قیمت‌گذاری ردیف ۵ با تعرفه آزاد صنعتی (۴۹ ساعت × ۴.۵ م.ت + کارگاه = ۲۸۱.۵ م.ت)؛ (۳) اضافه شدن ۱۸۰ م.ت بودجه تبلیغات و دمو ۹ماهه در ردیف ۶!'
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
      '[Tone — Mohammad: Confident closing words, clear investor call-to-action!]\n' +
      'Step 1-2 (15:15-15:38): ساختار سرمایه ۹ماهه: ۲.۱٪ آورده غیرنقدی تیم (۹۸.۷ م.ت) + ۹۷.۹٪ سرمایه دو مرحله‌ای سرمایه‌گذار (۹۹۱.۴ + ۳,۶۴۹.۰ م.ت). فاز ۳ با پیش‌پرداخت مشتری و تسهیلات دانش‌بنیان.\n' +
      'Step 3-4 (15:38-16:07): پیشنهاد مشخص به سرمایه‌گذار: ۲۵٪ سهام ممتاز بذر در برابر ۴.۶۴ میلیارد (ارزش‌گذاری پیش‌ازسرمایه ۱۳.۹۲ میلیارد) با بازدهی هدف حدود ۲.۳× در سناریوی پایه سال ۳ (مشروط به بومی‌سازی و آزمون میدانی).\n' +
      'Handoff (16:07-16:15): «در پایان، سینا شریفی بوم مدل کسب‌وکار و معرفی تیم بنیان‌گذار را ارائه می‌دهد.»'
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
      '[Tone — Sina: Energetic synthesis tying technology + market + finance into one picture!]\n' +
      'Beat 1 (16:15-16:45): مرور سریع بلوک‌های کلیدی بوم: بخش مشتری تهران‌ـ‌البرز، ارزش پیشنهادی تنظیم‌پذیر و ریالی، فروش مستقیم B2B، درآمد فروش + سرویس دوره‌ای و شرکای کلیدی پایلوت (تکنام و پرشین).\n' +
      'Beat 2 (16:45-17:00): جمع‌بندی منطق کاهش ریسک (فاز ۱ فقط ۰.۹۹ میلیارد پیش از خرید تنگستن) و حرکت به اسلاید پایانی.'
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
      '[Tone — Sina: Warm, energetic, proud team introduction!]\n' +
      'Beat 1 (17:00-17:40): معرفی تمام ۶ عضو تیم بنیان‌گذار با سمت و مسئولیت دقیق (سینا شریفی مدیرعامل، محمد بشارت عملیات و مالی، امیرعلی نویدی مدیر فنی، ساقی اسدی مدیر محصول، تهمینه ابویی بازاریابی، آناهیتا کاکاوند توسعه کسب‌وکار).\n' +
      'Beat 2 (17:40-18:00): سپاس از دکتر یوسفی‌کما، مهندس مجردی، مهندس پورمند و داوران محترم؛ دعوت پرانرژی به پرسش‌وپاسخ (فایل JURY_QA_CHEATSHEET.md باز بماند).'
  }
];
