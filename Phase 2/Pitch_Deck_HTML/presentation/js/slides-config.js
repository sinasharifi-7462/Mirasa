/**
 * MIRASA (میراسا) — Canonical 12-Slide Manifest (Single Source of Truth)
 * Core Deck: 12 Slides (18:00 total = 180s per team member)
 * Probable Jury Q&A data is kept in ../JURY_QA_CHEATSHEET.md (no backup slides in deck).
 *
 * Synced to Baseline 1405/09/12 (299,700 Toman/USD) & 1405/09/17 OpEx Review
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
    archetype: '.layout-cover (Option C Centered) + Horizon Wave',
    asset: 'Clean 60fps Horizon Damping Wave + UT/ENG + Mirasa Mark',
    hideLogos: true,
    hideFooter: false,
    plannedBullets: [],
    notes:
      'Beat 1 (0:00-0:15): Greet Dr. Yousefi-Koma, TAs, and jury. Introduce Mirasa: smart turning/boring bar with Semi-Active Tunable Vibration Damper (SAVD).\n' +
      'Beat 2 (0:15-0:30): State single frozen baseline: Set B (80x960 mm) and pricing anchor 1405/09/12 (299,700 Toman/USD).'
  },
  {
    id: 'SLIDE-02',
    num: '02',
    titleFa: 'مسیر ارائه میراسا',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 60,
    window: '00:30–01:30',
    status: 'built',
    archetype: '.story-arc-grid (4-Act Visual Story Arc)',
    asset: '4-Act Box-Free Horizontal Narrative Arc (مسئله -> بازار -> سرمایه -> جمع‌بندی)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      '۰۱ مسئله و فناوری: چتر تراشکاری طویل و میراگر هوشمند میراسا (ساقی اسدی · امیرعلی نویدی)',
      '۰۲ بازار و رقابت: سه‌گانه خرید، اندازه بازار ایران و مقایسه رقبا (تهمینه ابویی · آناهیتا کاکاوند)',
      '۰۳ درآمد و سرمایه: بهای تمام‌شده، بودجه ۹ماهه و گیت‌های اجرا (آناهیتا کاکاوند · محمد بشارت)',
      '۰۴ جمع‌بندی و تیم: ارزش سرمایه‌گذاری، مالکیت تیم و پرسش‌وپاسخ (سینا شریفی)'
    ],
    notes:
      'Beat 1 (0:30-0:55): Frame 40% technical (س. اسدی + ا. نویدی) and 60% commercial/financial narrative.\n' +
      'Beat 2 (0:55-1:22): Introduce ت. ابویی (CMO), آ. کاکاوند (CBDO), م. بشارت (COO), and س. شریفی (CEO) closing.\n' +
      'Handoff (1:22-1:30): Hand over to Saghi Asadi (س. اسدی) for Slide 03.'
  },
  {
    id: 'SLIDE-03',
    num: '03',
    titleFa: 'مسئله: چتر در تراشکاری طویل',
    speaker: 'ساقی اسدی (CPO)',
    speakerShort: 'س. اسدی',
    role: 'CPO',
    timeBudget: 180,
    window: '01:30–04:30',
    status: 'built',
    archetype: '.layout-split + 2-Layer Visual Swap',
    asset: 'Live 60fps Cantilever Chatter Canvas -> Hairline Competitor Failure Map',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'چتر در شفت‌های طویل (طول به قطر ≥ ۶)',
      'شکست سریع اینسرت و افت صافی سطح',
      'کاهش اجباری عمق برش و بهره‌وری',
      'نارسایی راه‌حل‌های فعلی در کارگاه',
      'وضعیت فعلی: هنوز آزمایشگاهی نشده است'
    ],
    notes:
      'Step 1 (1:30-2:25): Stepped shafts prevent steady rest use -> L/D >= 6 overhang triggers regenerative chatter, insert fracture, Ra drop, and 10-100B Toman CNC spindle wear.\n' +
      'Step 2 (2:25-3:40): Passive dampers (Sandvik) detune on L/D change & cost >2,098 MT used; monitoring boxes only alarm; PZT bars fail under hot chips/coolant.\n' +
      'Step 3 (3:40-4:22): Transparency: TRL 2-3, 0/12 lab tests & 0/50 interviews completed.\n' +
      'Handoff (4:22-4:30): Hand over to Amirali Navidi (ا. نویدی) for Slide 04.'
  },
  {
    id: 'SLIDE-04',
    num: '04',
    titleFa: 'راه‌حل: میراگر هوشمند میراسا',
    speaker: 'امیرعلی نویدی (CTO)',
    speakerShort: 'ا. نویدی',
    role: 'CTO',
    timeBudget: 180,
    window: '04:30–07:30',
    status: 'built',
    archetype: '.layout-split + Choreographed Cutaway & FRF Canvas',
    asset: '100% Persian Component Cutaway Canvas -> Live 2-DOF FRF Tuner (۸۰–۲۴۰ هرتز)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [],
    notes:
      'Step 1 (4:30-5:35): Set B cutaway (AISI 4140 D=80x960 mm, 640 mm L/D=8 overhang, Ø48x190 mm bore keeping 87.04% I, 2.986 kg W-Ni-Fe core mu=0.319, 121.35 mL 10,000 cSt PDMS, FKM rings, 0.75 mm PTFE gap, SF>=1.5).\n' +
      'Step 2 (5:35-6:35): M16x1.5 screw (0-6 mm / 4 turns) tunes 130-210 Hz unidirectionally; rear-flange IP67 sensor + STM32 harmonic comb filter removes 1x-12x noise.\n' +
      'Step 3 (6:35-7:22): Live FRF tuner at 0.35 turns (133.8 Hz Sims optimum): -78.2% FRF peak (6.06 -> 1.32 um/N) & 4.80x SLD depth. Analytical target pending TEST-001..012.\n' +
      'Handoff (7:22-7:30): Hand over to Tahmineh Abouei (ت. ابویی) for Slide 05.'
  },
  {
    id: 'SLIDE-05',
    num: '05',
    titleFa: 'مشتری هدف و سه‌گانه خرید',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '07:30–09:00',
    status: 'built',
    archetype: '.layout-triad (Option A Box-Free 3-Col + Strip)',
    asset: 'Box-Free 3-Column Buying Triad + 3-Item Go-to-Market Strip (Step 0 -> 6)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'استفاده‌کننده: اپراتور و سرپرست کارگاه',
      'خریدار: واحد تدارکات و بازرگانی',
      'تصمیم‌گیر: مدیر تولید یا مالک کارگاه',
      'اولویت ورود: کارگاه‌های چابک سنگین',
      'انگیزه پرداخت: کاهش ضایعات و توقف',
      'مانع اصلی: نیاز به دمو مقایسه‌ای'
    ],
    notes:
      'Beat 1 (7:30-8:15): Separate User (operator ease/IP67), Buyer (Rial invoice, local service), and Decision-Maker (scrap avoidance & ROI).\n' +
      'Beat 2 (8:15-9:00): Beachhead agile shops (Teknam Pasargad, Persian Machine Tool), scaling to MAPNA TUGA, SADRA, Arak. Barrier: requires live A/B demo.'
  },
  {
    id: 'SLIDE-06',
    num: '06',
    titleFa: 'شواهد و اندازه بازار ایران',
    speaker: 'تهمینه ابویی (CMO)',
    speakerShort: 'ت. ابویی',
    role: 'CMO',
    timeBudget: 90,
    window: '09:00–10:30',
    status: 'built',
    archetype: '.layout-split + Step-Animated Grouped Bar Canvas',
    asset: '100% Persian Grouped Bar Canvas (بازار کل / بازار در دسترس / سهم سه‌ساله)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'بازار کل: ۸۰ تا ۲۸۰ میله سالانه',
      'بازار در دسترس: ۴۰ تا ۷۰ کارگاه طویل',
      'سهم سه‌ساله: ۸ تا ۳۰ میله تجمعی',
      'مبنای پایین‌به‌بالا: ۵۶۱ کارگاه رنتک',
      'مصاحبه میدانی: ۰ از ۵۰ تکمیل‌شده'
    ],
    notes:
      'Beat 1 (9:00-9:55): Bottom-up from Rentech (561 firms): TAM 110.4-476.0B, SAM 55.2-238.0B, 3-yr SOM 11.0-51.0B (8-30 bars; 24 Base / 8 Cons).\n' +
      'Beat 2 (9:55-10:22): Transparently state 0/50 interviews completed; INT-001..050 runs in Months 1-3.\n' +
      'Handoff (10:22-10:30): Hand over to Anahita Kakavand (آ. کاکاوند) for Slide 07.'
  },
  {
    id: 'SLIDE-07',
    num: '07',
    titleFa: 'مقایسه رقبا و مزیت رقابتی',
    speaker: 'آناهیتا کاکاوند (CBDO)',
    speakerShort: 'آ. کاکاوند',
    role: 'CBDO',
    timeBudget: 95,
    window: '10:30–12:05',
    status: 'built',
    archetype: '.matrix-table (Option A Pure-Persian Booktabs 5x5)',
    asset: '5-Row x 5-Col Pure-Persian Booktabs Matrix (Step 0 -> Step 5)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'قیمت: ۱.۳۸ تا ۱.۷ میلیارد تومان در برابر ۲.۱+ میلیارد کارکرده',
      'کارایی: تنظیم ۱۳۰ تا ۲۱۰ هرتز در برابر تک‌فرکانسه',
      'خدمات: شارژ و تنظیم داخلی',
      'دسترسی: تامین ریالی داخل در برابر ضریب ۲×',
      'محدودیت: تست کارگاهی نشده'
    ],
    notes:
      'Beat 1 (10:30-11:15): 2.00x import multiplier: used Ø60 Sandvik lands at 2,097.89 MT (23.4% above Mirasa Ø80 List and 52% above Direct-B2B).\n' +
      'Beat 2 (11:15-12:05): Contrast sealed/MAQ<=60mm/PZT fragility vs Mirasa local PDMS service + FFT guide, stating honestly not yet shop-tested.'
  },
  {
    id: 'SLIDE-08',
    num: '08',
    titleFa: 'مدل اولیه درآمد و بهای تمام‌شده',
    speaker: 'آناهیتا کاکاوند (CBDO)',
    speakerShort: 'آ. کاکاوند',
    role: 'CBDO',
    timeBudget: 85,
    window: '12:05–13:30',
    status: 'built',
    archetype: '.layout-split + Step-Animated COGS Localization Canvas',
    asset: '100% Pure-Persian 2-Bar Stacked COGS Canvas (۹۲۵ -> ۴۸۵ میلیون تومان، ۴۷.۵٪-)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'فروش مستقیم: ۱.۳۸ میلیارد تومان',
      'نرخ لیست کانال: ۱.۷ میلیارد تومان',
      'نخستین درآمد: ماه ۱۰ (فاز سوم)',
      'وصول: ۴۰٪ پیش‌پرداخت، ۶۰٪ تحویل',
      'سربه‌سر عملیاتی: ۴ میله (۲ میله بومی)'
    ],
    notes:
      'Beat 1 (12:05-12:45): 100% import COGS = 924.84 MT. Direct-B2B 1,380.36 MT, List 1,700.08 MT, first revenue Month 10 (40/60 terms), OpEx BEP = 4 bars/yr.\n' +
      'Beat 2 (12:45-13:22): Near-net WHA + potted ADXL1002 drops COGS -47.5% to 485.28 MT (61.8% margin, 2 bars/yr BEP).\n' +
      'Handoff (13:22-13:30): Hand over to Mohammad Besharat (م. بشارت) for Slide 09.'
  },
  {
    id: 'SLIDE-09',
    num: '09',
    titleFa: 'نیاز سرمایه و محل مصرف',
    speaker: 'محمد بشارت (COO)',
    speakerShort: 'م. بشارت',
    role: 'COO',
    timeBudget: 95,
    window: '13:30–15:05',
    status: 'built',
    archetype: '.layout-split + Animated Allocation Bar & Phase Tranches',
    asset: '100% Pure-Persian Allocation Bar (۴.۲۱ میلیارد تومان = ۹۱۰ میلیون فاز ۱ + ۳.۳۰ میلیارد فاز ۲)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'هزینه مستقیم نقدی: ۳.۵۱ میلیارد تومان',
      'اهرم آزمایشگاه دانشگاه: ۵.۶۸ میلیارد تومان',
      'مشارکت غیرنقدی تیم: ۹۹ میلیون تومان',
      'بازاریابی ۹ماهه: صفر (۴۲ میلیون در فاز ۳)',
      'قالب آب‌بند لاستیکی: خارج از بودجه پایه'
    ],
    notes:
      'Beat 1 (13:30-14:25): Locked 9-month ask = 4,210.99 MT ($14,050.69) with 20% COO reserve (3,509.36 direct + 701.63 reserve); UT lab saves 5,676.32 MT Capex + 98.74 MT in-kind.\n' +
      'Beat 2 (14:25-15:05): Row 6 Marketing = 0.00 MT in 9-mo (41.63 MT in Ph3); custom FKM mold explicitly excluded (0.00 MT).'
  },
  {
    id: 'SLIDE-10',
    num: '10',
    titleFa: 'نقشه راه و گیت‌های کنترلی',
    speaker: 'محمد بشارت (COO)',
    speakerShort: 'م. بشارت',
    role: 'COO',
    timeBudget: 85,
    window: '15:05–16:30',
    status: 'built',
    archetype: '.roadmap-layout (Option A Pure-Persian 4-Stage Timeline + Guardrails)',
    asset: '100% Pure-Persian 4-Stage RTL Gate Timeline (۹۱۰ میلیون -> ۳.۳۰ میلیارد -> ۱۱.۴۴ میلیارد)',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'ماه ۱ تا ۳ (گیت ۱): اثبات مفهوم و آزمون پیش از خرید تنگستن (۹۱۰ میلیون تومان)',
      'ماه ۴ تا ۵: ساخت ۲ نمونه مهندسی + ۱ نمونه صنعتی',
      'ماه ۶ تا ۹ (گیت ۲): دوام و دمو کارگاهی (۳.۳۰ میلیارد تومان)',
      'ماه ۱۰ به بعد (فاز ۳): پایلوت ۱۰ دستگاه (۱۱.۴۴ میلیارد تومان)',
      'کنترل ریسک: کف جریان نقد منفی ۱.۰۱ میلیارد تومان با ۴۰٪ پیش‌پرداخت'
    ],
    notes:
      'Beat 1 (15:05-15:45): Phase 1 (M1-M3, 909.59 MT) runs SolidWorks/FEA + steel PoC FRF (TEST-001) BEFORE tungsten spend.\n' +
      'Beat 2 (15:45-16:22): Phase 2 (M4-M9, 3,301.41 MT) builds 2 ENG + 1 IND, runs 8-hr shaker & A/B cuts before Ph3 Pilot-10 (11,438.28 MT).\n' +
      'Handoff (16:22-16:30): Hand over to Sina Sharifi (س. شریفی) for Slide 11.'
  },
  {
    id: 'SLIDE-11',
    num: '11',
    titleFa: 'جمع‌بندی و مالکیت تیم بنیان‌گذار',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 60,
    window: '16:30–17:30',
    status: 'built',
    archetype: '.exec-team-layout (3 KPIs + 3-Pillar Ownership)',
    asset: 'Top 3 Executive Metrics + 3-Pillar 6-Member Team Ownership w/ UT Student IDs',
    hideLogos: false,
    hideFooter: false,
    plannedBullets: [
      'سینا شریفی (۸۱۰۶۰۳۲۶۴ · مدیرعامل): راهبری، جذب سرمایه و درخواست بودجه',
      'امیرعلی نویدی (۸۱۰۶۰۳۳۱۹ · مدیر فنی): طراحی مکانیکی، شبیه‌سازی و تحلیل بسامدی',
      'محمد بشارت (۸۱۰۶۰۲۲۷۹ · مدیر عملیات): تامین، ساخت و مدل مالی پروژه',
      'ساقی اسدی (۸۱۰۶۰۳۲۱۱ · مدیر محصول): سند نیازسنجی، ارگونومی و برنامه آزمون',
      'تهمینه ابویی (۸۱۰۶۰۳۲۰۴ · مدیر بازاریابی): اندازه بازار، هویت برند و طراحی ارائه',
      'آناهیتا کاکاوند (۸۱۰۶۰۳۲۹۱ · توسعه کسب‌وکار): مشتری هدف، تحلیل رقبا و قیف فروش'
    ],
    notes:
      'Beat 1 (16:30-17:10): Map 5 official startup functions across 6 accountable owners.\n' +
      'Beat 2 (17:10-17:30): Highlight capital gating: 909.59 MT Phase 1 validates physics before 3,301.41 MT Phase 2.'
  },
  {
    id: 'SLIDE-12',
    num: '12',
    titleFa: 'با سپاس از استاد و داوران محترم',
    speaker: 'سینا شریفی (CEO)',
    speakerShort: 'س. شریفی',
    role: 'CEO',
    timeBudget: 30,
    window: '17:30–18:00',
    status: 'built',
    archetype: '.layout-closing (Option C Ultra-Minimal Editorial)',
    asset: 'Option C Ultra-Minimal Editorial Closing (Mirasa Mark + Pure Persian + UT/ENG Strip)',
    hideLogos: false,
    hideFooter: true,
    plannedBullets: [],
    notes:
      'Beat 1 (17:30-18:00): Thank Dr. Yousefi-Koma, Eng. Mojarradi, Eng. Pourmand, and jury. Keep JURY_QA_CHEATSHEET.md open for Q1-Q8 defense.'
  }
];
