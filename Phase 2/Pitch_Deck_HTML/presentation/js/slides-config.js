/**
 * MIRASA (میراسا) — Canonical 20-Slide Manifest (Single Source of Truth)
 * Core Deck: 12 Slides (18:00 total = 180s per team member)
 * Backup Deck: 8 Slides (B1–B8 for Q&A defense)
 *
 * Synced to Baseline 1405/09/12 (299,700 Toman/USD) & 1405/09/17 OpEx Review
 */

window.MIRASA_SLIDES = [
  {
    id: 'SLIDE-01',
    num: '01',
    isBackup: false,
    titleFa: 'میله هوشمند میراسا (Mirasa SAVD)',
    subtitleEn: 'Cover & Institutional Baseline',
    speaker: 'Sina Sharifi (CEO)',
    speakerShort: 'S. Sharifi',
    role: 'CEO',
    timeBudget: 30,
    window: '00:00–00:30',
    status: 'built',
    archetype: '.layout-cover + Live Canvas',
    asset: 'Live 60fps Damping Wave + UT/ENG/Mirasa Logos',
    hideLogos: true,
    hideFooter: false,
    source: '',
    plannedBullets: [],
    notes:
      'Beat 1 (0:00-0:15): Greet Dr. Yousefi-Koma, teaching assistants, and jury. Introduce Mirasa: smart turning/boring bar with Semi-Active Tunable Vibration Damper (SAVD).\n' +
      'Beat 2 (0:15-0:30): State the single frozen baseline: Set B (80x960 mm) and pricing anchor 1405/09/12 (299,700 Toman/USD).'
  },
  {
    id: 'SLIDE-02',
    num: '02',
    isBackup: false,
    titleFa: 'فهرست ارائه و نقش اعضا',
    subtitleEn: 'Dynamic 6-Member Agenda',
    speaker: 'Sina Sharifi (CEO)',
    speakerShort: 'S. Sharifi',
    role: 'CEO',
    timeBudget: 60,
    window: '00:30–01:30',
    status: 'built',
    archetype: '.layout-agenda (Manifest-Driven)',
    asset: 'Dynamic 6-card timeline populated from MIRASA_SLIDES',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Startup_Guidelines_Phases_1-3.md §Phase 2 Pitch Deck & Individual Assessment]',
    plannedBullets: [],
    notes:
      'Beat 1 (0:30-0:55): Frame the 40% technical (CPO Saghi Asadi + CTO Amirali Navidi) and 60% market/commercial/financial narrative.\n' +
      'Beat 2 (0:55-1:22): Introduce CMO Tahmineh Abouei, CBDO Anahita Kakavand, COO Mohammad Besharat, and CEO closing.\n' +
      'Handoff (1:22-1:30): "Let us start directly on the shop floor with why heavy machining fails today — Saghi, please take the floor."'
  },
  {
    id: 'SLIDE-03',
    num: '03',
    isBackup: false,
    titleFa: 'مسئله: چتر در تراشکاری طویل',
    subtitleEn: 'Section 1/9 · Industrial Problem',
    speaker: 'Saghi Asadi (CPO)',
    speakerShort: 'S. Asadi',
    role: 'CPO',
    timeBudget: 180,
    window: '01:30–04:30',
    status: 'placeholder',
    archetype: '.layout-split + Cantilever SVG',
    asset: 'Inline SVG L/D=8 Cantilever Chatter Schematic',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Altintas & Weck 2004; Engineering_Validation_Status.md; Market_Analysis §1]',
    plannedBullets: [
      'چتر در شفت‌های طویل (L/D>=6)',
      'شکست سریع اینسرت، افت صافی سطح',
      'کاهش اجباری عمق برش و بهره‌وری',
      'دمپر پسیو وارداتی: گران و تک‌فرکانسه',
      'پیزوالکتریک فعال: آسیب‌پذیر زیر براده، کولانت',
      'وضعیت فعلی: هنوز آزمایشگاهی نشده است'
    ],
    notes:
      'Step 1 (1:30-2:25): Explain stepped turbine/oil/marine shafts where steady rests cannot stay engaged -> L/D >= 6 overhang triggers regenerative chatter, insert fracture, Ra loss, and spindle wear (10-100B Toman CNCs).\n' +
      'Step 2 (2:25-3:40): Passive dampers (Sandvik Silent Tools) detune when L/D changes and cost >2,098 MT used; monitoring boxes only alarm; piezo active bars fail under chips/coolant.\n' +
      'Step 3 (3:40-4:22): State transparently: TRL 2-3, 0/12 lab tests & 0/50 interviews executed as of 1405/09/12.\n' +
      'Handoff (4:22-4:30): "Amirali will now walk through Mirasa Set B architecture."'
  },
  {
    id: 'SLIDE-04',
    num: '04',
    isBackup: false,
    titleFa: 'راه‌حل: SAVD با راهنمای FFT',
    subtitleEn: 'Section 2/9 · Set B Physics & Tuner',
    speaker: 'Amirali Navidi (CTO)',
    speakerShort: 'A. Navidi',
    role: 'CTO',
    timeBudget: 180,
    window: '04:30–07:30',
    status: 'built',
    archetype: '.layout-split + Live 2-DOF FRF Tuner',
    asset: 'SAVD_Longitudinal_Section.jpg <-> Interactive 2-DOF FRF Canvas (80–240 Hz)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Phase 2/Simulations/savd_model.py Set B; Sims 2007 — Analytical Design Target, Pending TEST-001..012]',
    plannedBullets: [],
    notes:
      'Step 1 (4:30-5:35): Walk through Set B cutaway (AISI 4140 D=80x960 mm, 640 mm L/D=8 overhang, Ø48x190 mm bore keeping 87.04% I, 2.986 kg W-Ni-Fe core mu=0.319, 121.35 mL 10,000 cSt PDMS, FKM rings, 0.75 mm PTFE gap, SF>=1.5).\n' +
      'Step 2 (5:35-6:35): M16x1.5 screw (0-6 mm / 4 turns, k=1.99-5.20 MN/m) tunes 130-210 Hz unidirectionally; rear-flange IP67 sensor + STM32 harmonic comb filter removes 1x-12x noise.\n' +
      'Step 3 (6:35-7:22): Sweep live FRF tuner to 0.29 turns (133.8 Hz Sims optimum): -78.2% FRF peak (6.06 -> 1.32 um/N) & 4.80x SLD depth. Emphasize analytical simulation target pending TEST-001..012.\n' +
      'Handoff (7:22-7:30): "Tahmineh will present our customer and market findings."'
  },
  {
    id: 'SLIDE-05',
    num: '05',
    isBackup: false,
    titleFa: 'مشتری هدف و سه‌گانه خرید',
    subtitleEn: 'Section 3/9 · Customer Triad',
    speaker: 'Tahmineh Abouei (CMO)',
    speakerShort: 'T. Abouei',
    role: 'CMO',
    timeBudget: 90,
    window: '07:30–09:00',
    status: 'placeholder',
    archetype: '.layout-triad',
    asset: '3-Column End-User / Buyer / Decision-Maker Cards',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Market_Analysis_Mirasa_Ph2 §2-1 to §2-3; Startup_Guidelines Ph2]',
    plannedBullets: [
      'استفاده‌کننده: اپراتور و سرپرست کارگاه',
      'خریدار: واحد تدارکات و بازرگانی',
      'تصمیم‌گیر: مدیر تولید یا مالک',
      'اولویت ورود: کارگاه‌های چابک سنگین (تکنام، پرشین)',
      'تمایل پرداخت: کاهش ضایعات و توقف',
      'مانع خرید: نیاز به دمو A/B'
    ],
    notes:
      'Beat 1 (7:30-8:15): Separate User (operator durability/ease), Buyer (Rial invoice, no customs wait), and Decision-Maker (scrap avoidance & ROI).\n' +
      'Beat 2 (8:15-9:00): Beachhead agile private shops (Teknam Pasargad, Persian Machine Tool) before scaling to MAPNA TUGA, SADRA, Arak. #1 barrier: requires live A/B demo (TEST-008).'
  },
  {
    id: 'SLIDE-06',
    num: '06',
    isBackup: false,
    titleFa: 'شواهد و اندازه بازار ایران',
    subtitleEn: 'Section 4/9 · Market Evidence',
    speaker: 'Tahmineh Abouei (CMO)',
    speakerShort: 'T. Abouei',
    role: 'CMO',
    timeBudget: 90,
    window: '09:00–10:30',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/Pitch_Deck_Prep/charts/chart_market_tam_sam_som.png',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!Pricing_BreakEven_Scenarios; Rentech; INT-001..050 = 0/50 Pending]',
    plannedBullets: [
      'TAM سالانه: 110.4-476.0 میلیارد (80-280)',
      'SAM: 55.2-238.0 میلیارد تومان (L/D>=6)',
      'SOM سه‌ساله: 11.0-51.0 میلیارد (8-30)',
      'مبنا: Rentech در نرخ B2B/لیست',
      'مصاحبه میدانی: 0 از 50 تکمیل‌شده'
    ],
    notes:
      'Beat 1 (9:00-9:55): Bottom-up from Rentech (561 firms): TAM 80-140 shops (110.4-476.0B), SAM 40-70 shops (55.2-238.0B), 3-yr SOM 8-30 bars (24 Base / 8 Cons).\n' +
      'Beat 2 (9:55-10:22): Transparently state 0/50 customer interviews completed; INT-001..050 + SetadIran tender mining run in Months 1-3.\n' +
      'Handoff (10:22-10:30): "Anahita will cover competition and revenue."'
  },
  {
    id: 'SLIDE-07',
    num: '07',
    isBackup: false,
    titleFa: 'مقایسه رقبا و مزیت رقابتی',
    subtitleEn: 'Section 5/9 · Competitor Matrix',
    speaker: 'Anahita Kakavand (CBDO)',
    speakerShort: 'A. Kakavand',
    role: 'CBDO',
    timeBudget: 95,
    window: '10:30–12:05',
    status: 'placeholder',
    archetype: '.layout-matrix (Booktabs)',
    asset: '5-Criterion Matrix (Mirasa vs Passive vs Tunable vs PZT)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!Pricing_BreakEven_Scenarios; Market_Analysis Table 1-1; US3447402A/KM4X63 FTO]',
    plannedBullets: [
      'قیمت: 1,380.36 B2B / 1,700.08 List در برابر 2,097.89 Sandvik کارکرده Ø60',
      'کارایی: 130-210 Hz و راهنمای FFT در برابر تک‌فرکانسه/بی‌نمایشگر',
      'خدمات: شارژ PDMS و کالیبراسیون داخلی در برابر فاقد نمایندگی',
      'محدودیت‌ها: هنوز در کارگاه تست نشده (صداقت شواهد)',
      'دسترسی: ساخت ریالی داخل در برابر ضریب واردات تحریمی 2.00x'
    ],
    notes:
      'Beat 1 (10:30-11:15): Explain 2.00x landed import burden: used Ø60 Sandvik costs 2,097.89 MT (23.4% above Mirasa Ø80 List and 52% above Direct-B2B).\n' +
      'Beat 2 (11:15-12:05): Contrast sealed/MAQ<=60mm/PZT coolant fragility vs Mirasa local PDMS service + FFT guide, while stating our honest limitation (not yet shop-tested).'
  },
  {
    id: 'SLIDE-08',
    num: '08',
    isBackup: false,
    titleFa: 'مدل اولیه درآمد و COGS',
    subtitleEn: 'Section 6/9 · Revenue & Localization',
    speaker: 'Anahita Kakavand (CBDO)',
    speakerShort: 'A. Kakavand',
    role: 'CBDO',
    timeBudget: 85,
    window: '12:05–13:30',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/Pitch_Deck_Prep/charts/chart_cogs_localization_2bar.png',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!BOM_COGS & Pricing_BreakEven_Scenarios & Y1_Monthly_CashFlow | 1405/09/12]',
    plannedBullets: [
      'COGS مبنای واردات: 924.84 MT',
      'فروش مستقیم B2B: 1,380.36 MT',
      'قیمت لیست کانال: 1,700.08 MT',
      'زمان رسیدن به درآمد: ماه 10',
      'وصول: 40% پیش‌پرداخت، 60% تحویل',
      'سربه‌سر عملیاتی: 4 میله سالانه'
    ],
    notes:
      'Beat 1 (12:05-12:45): 100% import Batch-10 COGS = 924.84 MT (95.7% tied to WHA + foreign electronics). Direct-B2B 1,380.36 MT, List 1,700.08 MT, first revenue Month 10 with 40%/60% terms, OpEx BEP = 4 bars/yr.\n' +
      'Beat 2 (12:45-13:22): Near-net sintered WHA + potted ADXL1002 drops COGS -47.5% to 485.28 MT (61.8% margin, 2 bars/yr BEP).\n' +
      'Handoff (13:22-13:30): "Mohammad will break down our locked budget and roadmap."'
  },
  {
    id: 'SLIDE-09',
    num: '09',
    isBackup: false,
    titleFa: 'نیاز سرمایه و محل مصرف',
    subtitleEn: 'Section 7/9 · Capital Need (20% COO)',
    speaker: 'Mohammad Besharat (COO)',
    speakerShort: 'M. Besharat',
    role: 'COO',
    timeBudget: 95,
    window: '13:30–15:05',
    status: 'placeholder',
    archetype: '.layout-split (Allocation Bar)',
    asset: 'Dynamic Stacked Allocation Bar (4,210.99 MT = Ph1 909.59 + Ph2 3,301.41)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!9Month_Allocation (20% COO Locked) | USD: $14,050.69 | UT Eqp: 5,676.32 MT]',
    plannedBullets: [
      'بودجه قفل‌شده 20%: 4,210.99 MT',
      'مستقیم 3,509.36 + ذخیره 701.63 MT',
      'مواد و واردات: 3,006.75 MT',
      'ساخت، تیم و تست: 420.35 MT',
      'بازاریابی ۹ماهه: 0.00 MT (41.63 Ph3)',
      'قالب FKM: خارج از بودجه پایه'
    ],
    notes:
      'Beat 1 (13:30-14:25): Locked 9-month seed ask = 4,210.99 MT ($14,050.69) with 20% COO reserve (3,509.36 direct + 701.63 reserve). Row 2 = 3,006.75 MT (1 PoC + 2 ENG + 1 IND); UT lab saves 5,676.32 MT Capex + 98.74 MT in-kind.\n' +
      'Beat 2 (14:25-15:05): Row 6 Marketing = 0.00 MT in 9-mo (41.63 MT in Ph3); custom FKM mold (MECH-006/007) explicitly excluded (0.00 MT) pending samentejarat.com quote.'
  },
  {
    id: 'SLIDE-10',
    num: '10',
    isBackup: false,
    titleFa: 'نقشه راه و گیت‌های کنترلی',
    subtitleEn: 'Section 8/9 · Gated Roadmap',
    speaker: 'Mohammad Besharat (COO)',
    speakerShort: 'M. Besharat',
    role: 'COO',
    timeBudget: 85,
    window: '15:05–16:30',
    status: 'placeholder',
    archetype: '.layout-timeline',
    asset: '4-Phase Horizontal Gate Track (Gate 1 M3 -> Gate 2 M7 -> Ph3)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: RFB-SAVD-1405-02 Table 4-1 & Financials.xlsx!Y1_Monthly_CashFlow (Base Trough -1,011.62 MT)]',
    plannedBullets: [
      'M1-M2: SolidWorks/FEA و استعلام (CTO/COO)',
      'M3: PoC و FRF (909.59 MT)',
      'M4-M5: شمش WHA، هونینگ، 2ENG+1IND',
      'M6-M7: شیکر ۸ساعته و برش A/B',
      'M8-M9: دمو، پایلوت (3,301.41 MT)',
      'Ph3: ۱۰ پایلوت (11,438.28 MT)'
    ],
    notes:
      'Beat 1 (15:05-15:45): Phase 1 (M1-M3, 909.59 MT) buys down physics via SolidWorks/FEA + steel PoC FRF (TEST-001) BEFORE purchasing tungsten.\n' +
      'Beat 2 (15:45-16:22): Phase 2 (M4-M9, 3,301.41 MT) builds 2 ENG + 1 IND, runs 8-hr shaker & A/B cuts (TEST-008) before Phase 3 Pilot-10 (11,438.28 MT).\n' +
      'Handoff (16:22-16:30): "Sina will close with our founding team accountability."'
  },
  {
    id: 'SLIDE-11',
    num: '11',
    isBackup: false,
    titleFa: 'تیم بنیان‌گذار و مسئولیت پاسخ‌گویی',
    subtitleEn: 'Section 9/9 · Founding Team',
    speaker: 'Sina Sharifi (CEO)',
    speakerShort: 'S. Sharifi',
    role: 'CEO',
    timeBudget: 60,
    window: '16:30–17:30',
    status: 'placeholder',
    archetype: '.layout-matrix (Booktabs)',
    asset: '6-Member Accountability Table w/ UT Student IDs',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Mirasa_Guidelines.md §4 & RFB-SAVD-1405-02 & Market_Analysis_Mirasa_Ph2]',
    plannedBullets: [
      'سینا شریفی (810603264 · CEO): راهبری، جذب سرمایه، قرارداد (RFB)',
      'امیرعلی نویدی (810603319 · CTO): طراحی CAD/FEA، شبیه‌سازی و FFT',
      'محمد بشارت (810602279 · COO): تامین، ساخت و مدل Financials.xlsx',
      'ساقی اسدی (810603211 · CPO): سند RFP، ارگونومی و برنامه تست',
      'تهمینه ابویی (810603204 · CMO): بازار TAM/SAM/SOM، برند و پیچ‌دک',
      'آناهیتا کاکاوند (810603291 · CBDO): مشتری هدف، رقبا و قیف B2B'
    ],
    notes:
      'Beat 1 (16:30-17:10): Map 5 official startup functions cleanly across 6 accountable owners with zero overlap.\n' +
      'Beat 2 (17:10-17:30): Close with capital discipline: 909.59 MT Phase 1 de-risks physics before 3,301.41 MT Phase 2.'
  },
  {
    id: 'SLIDE-12',
    num: '12',
    isBackup: false,
    titleFa: 'تشکر و قدردانی',
    subtitleEn: 'Closing & Q&A',
    speaker: 'Sina Sharifi (CEO)',
    speakerShort: 'S. Sharifi',
    role: 'CEO',
    timeBudget: 30,
    window: '17:30–18:00',
    status: 'built',
    archetype: '.layout-closing',
    asset: 'Mirasa Brand Lockup + Footer Smooth Fadeout',
    hideLogos: false,
    hideFooter: true,
    source: '[Source: UT Pamphlet §14-2 | Repeat every Q&A question aloud before answering]',
    plannedBullets: [],
    notes:
      'Beat 1 (17:30-18:00): Thank Dr. Yousefi-Koma, Eng. Mojarradi, Eng. Pourmand, and the jury. Invite Q&A; press B to open Backup Drawer (B1-B8) on demand.'
  },

  /* ======================================================================== */
  /* BACKUP SLIDES (B1–B8) — Q&A DEFENSE                                      */
  /* ======================================================================== */
  {
    id: 'B1',
    num: '13',
    backupLabel: 'B1',
    isBackup: true,
    titleFa: 'پشتیبان B1: مشخصات هندسی و مودال منجمد Set B',
    subtitleEn: 'Backup B1 · Frozen Set B CAD & Modal',
    speaker: 'Amirali Navidi (CTO)',
    speakerShort: 'A. Navidi',
    role: 'CTO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/CAD/SAVD_Transverse_Section_AA.jpg',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Phase 2/CAD/README_CAD_SET_B.md; SOLIDWORKS_FEA_BUILD_SPEC.md]',
    plannedBullets: [
      'بدنه AISI 4140: D=80mm، L=960mm (اورهنگ 640mm / L/D=8)',
      'حفره Ø48x190mm: حفظ 87.04% ممان اینرسی I',
      'هسته W-Ni-Fe: m_d=2.986kg (mu=0.319, m1=4.85kg)',
      'سیال 121.35mL PDMS (10,000 cSt)، لقی 0.75mm PTFE، SF>=1.5'
    ],
    notes: 'Q&A Trigger: "Doesn\'t boring Ø48 weaken the bar?" -> 16mm wall preserves 87.04% of solid I; FEA targets <5% global stiffness drop.'
  },
  {
    id: 'B2',
    num: '14',
    backupLabel: 'B2',
    isBackup: true,
    titleFa: 'پشتیبان B2: ساختار BOM و حساسیت بومی‌سازی',
    subtitleEn: 'Backup B2 · BOM & Import Stress',
    speaker: 'Mohammad Besharat (COO)',
    speakerShort: 'M. Besharat',
    role: 'COO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/Pitch_Deck_Prep/charts/chart_cogs_localization_2bar.png',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!BOM_COGS & Import_Sensitivity]',
    plannedBullets: [
      'مبنای 100% واردات: COGS = 924.84 MT (47.8% تعرفه/حمل/اسپرد)',
      'استرس شدید 125%: COGS = 1,035.45 MT (BEP = 15 میله)',
      'بومی‌سازی Near-Net WHA + ADXL1002: افت -47.5% به 485.28 MT'
    ],
    notes: 'Q&A Trigger: "What if sanctions raise import costs?" -> Already modeled 100% burden; 125% stress hits 1,035 MT, whereas near-net WHA + ADXL1002 drops COGS to 485.28 MT (61.8% margin).'
  },
  {
    id: 'B3',
    num: '15',
    backupLabel: 'B3',
    isBackup: true,
    titleFa: 'پشتیبان B3: سربه‌سر ۳ سطحی و کف نقدینگی سال اول',
    subtitleEn: 'Backup B3 · 3-Level Break-Even & Y1 Cash Flow',
    speaker: 'Mohammad Besharat (COO)',
    speakerShort: 'M. Besharat',
    role: 'COO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/Pitch_Deck_Prep/charts/chart_y1_cashflow_2curve.png',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!Pricing_BreakEven_Scenarios & Y1_Monthly_CashFlow]',
    plannedBullets: [
      'سطح ۱ (پوشش OpEx 1,260 MT): 4 میله/سال (2 میله با بومی‌سازی)',
      'سطح ۲ (بازیافت NRE 4,328.27 MT): ماه 26 (11 میله) یا سال 2 (6 میله بومی)',
      'سطح ۳ (کف نقد Y1 با 40% پیش‌پرداخت): -1,011.62 MT پایه / -1,538.40 MT محافظه‌کارانه'
    ],
    notes: 'Q&A Trigger: "How much working capital is needed in Year 1?" -> OpEx BEP = 4 bars/yr; Y1 Cash Trough with 40% customer PO advance = -1,011.62 MT (Base).'
  },
  {
    id: 'B4',
    num: '16',
    backupLabel: 'B4',
    isBackup: true,
    titleFa: 'پشتیبان B4: وضعیت مالکیت فکری (FTO) و ریسک OFAC',
    subtitleEn: 'Backup B4 · IP Freedom-to-Operate & Dual-Use',
    speaker: 'Anahita Kakavand (CBDO)',
    speakerShort: 'A. Kakavand',
    role: 'CBDO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-triad',
    asset: '3-Card Legal & Customs Matrix (US3447402A / KM4X63 / OFAC 2.00x)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: STARTUP_STATUS_AND_ROADMAP_REPORT.md §4; Market_Analysis §3-4]',
    plannedBullets: [
      'US3447402A منقضی‌شده در 1986 (مالکیت عمومی)',
      'نیاز به بررسی FTO برای KM4X63 و MAQ پیش از فاز ۳؛ تمایز در FFT + LUT',
      'ریسک OFAC تنگستن (>90% W) با تامین غیرآمریکایی و ضریب 2.00x پوشش داده‌شده'
    ],
    notes: 'Q&A Trigger: "Patent infringement or OFAC tungsten block?" -> US3447402A expired 1986; defensible wedge is rear-flange comb-filtered FFT + LUT; non-US sintering modeled at 2.00x.'
  },
  {
    id: 'B5',
    num: '17',
    backupLabel: 'B5',
    isBackup: true,
    titleFa: 'پشتیبان B5: تفکیک صریح داده‌های شبیه‌سازی از آزمون‌های آتی',
    subtitleEn: 'Backup B5 · Radical Evidence Transparency',
    speaker: 'Saghi Asadi (CPO)',
    speakerShort: 'S. Asadi',
    role: 'CPO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-matrix',
    asset: 'Validation Status Table (0/12 TEST, 0/50 INT, Pending RFQs)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: STARTUP_STATUS_AND_ROADMAP_REPORT.md §1; Engineering_Validation_Status.md]',
    plannedBullets: [
      'وضعیت 1405/09/12: هیچ نمونه فیزیکی ساخته نشده است',
      'TEST-001..012: 0 از 12 اجراشده (آغاز با PoC فولادی در UT)',
      'INT-001..050: 0 از 50 تکمیل‌شده (هدف 30-50 مصاحبه)',
      'استعلام‌های کتبی تامین‌کنندگان: در حال اخذ'
    ],
    notes: 'Q&A Trigger: "Have you cut metal or interviewed 50 shops?" -> State honestly 0/12 and 0/50; Phase 1 validates steel PoC FRF before buying tungsten.'
  },
  {
    id: 'B6',
    num: '18',
    backupLabel: 'B6',
    isBackup: true,
    titleFa: 'پشتیبان B6: مبانی ریاضی FRF، بهینه‌سازی Sims 2007 و SLD',
    subtitleEn: 'Backup B6 · Governing Equations, SLD & RK4',
    speaker: 'Amirali Navidi (CTO)',
    speakerShort: 'A. Navidi',
    role: 'CTO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'chart_sld_2curve.png & chart_chatter_time_2curve.png + KaTeX Equations',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Phase 2/Simulations/savd_model.py; Sims 2007]',
    plannedBullets: [
      'H(w) = z22 / (z11*z22 - z12^2) با m1=4.85kg و mu=0.319',
      'بهینه سیمز: f_d,Sims = 133.82 Hz (در برابر دن‌هارتوگ 106.14 Hz)',
      'SLD (N_lobes=80): b_lim از 0.094 به 0.450 mm (4.80x)',
      'RK4 (750 RPM): افت RMS از 563.72 به 13.09 um (-97.7%) در 0.084 s'
    ],
    notes: 'Q&A Trigger: "Show the governing equations and time-domain settling." -> Present Sims 2007 optimum, 80-lobe SLD (4.80x), and RK4 -97.7% RMS decay (Ra=1.03 um).'
  },
  {
    id: 'B7',
    num: '19',
    backupLabel: 'B7',
    isBackup: true,
    titleFa: 'پشتیبان B7: ساختار گیت‌های مالی Ph1+2 در برابر Ph3',
    subtitleEn: 'Backup B7 · Capital Gates & FKM Exclusion',
    speaker: 'Sina Sharifi (CEO)',
    speakerShort: 'S. Sharifi',
    role: 'CEO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-matrix',
    asset: 'Capital Gate Table (909.59 Ph1 + 3,301.41 Ph2 vs 11,438.28 Ph3)',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Financials.xlsx!9Month_Allocation & RFB-SAVD-1405-02]',
    plannedBullets: [
      'فاز 1 (M1-M3): 909.59 MT (PoC + TEST-001 FRF)',
      'فاز 2 (M4-M9): 3,301.41 MT | جمع قفل‌شده 20% COO: 4,210.99 MT',
      'فاز 3 (پایلوت-10): 11,438.28 MT (شامل 41.63 MT بازاریابی OHD-010)',
      'استثنای MECH-006/007: قالب FKM در فاز 1+2 صفر و موکول به فاز 3'
    ],
    notes: 'Q&A Trigger: "Why did budget move from 3,684.83 MT (5%) to 4,210.99 MT (20%)?" -> 5% reserve underestimated FX/sanctions volatility; 20% COO is locked across RFB & Financials.xlsx.'
  },
  {
    id: 'B8',
    num: '20',
    backupLabel: 'B8',
    isBackup: true,
    titleFa: 'پشتیبان B8: فیلتر شانه‌ای FFT و کورس پیش‌بار M16x1.5',
    subtitleEn: 'Backup B8 · Comb-Filtered FFT & Hysteresis Control',
    speaker: 'Amirali Navidi (CTO)',
    speakerShort: 'A. Navidi',
    role: 'CTO',
    timeBudget: 30,
    window: 'Q&A',
    status: 'placeholder',
    archetype: '.layout-split',
    asset: 'Phase 2/Simulations/path1_fft_reduction.png & path3_operator_tuning_curve.png',
    hideLogos: false,
    hideFooter: false,
    source: '[Source: Phase 2/Simulations/path1_frequency_analysis.py & path3_stability_lobes.py]',
    plannedBullets: [
      'کلمپ فلنج عقبی (دور از براده و کولانت؛ IP67)',
      'فیلتر شانه‌ای 1x..12x: حذف پیک 5x=62.5Hz به میزان -61.2 dB',
      'پیچ M16x1.5 (0-6mm / 4 دور): تغییر سختی 1.99-5.20 MN/m',
      'تنظیم یک‌جهته (سفت‌کردن): حذف پسماند +-3.5% Viton'
    ],
    notes: 'Q&A Trigger: "Won\'t gearbox harmonics drown out chatter at the rear flange?" -> Comb filter notches 1x..12x (-61.2 dB) to isolate f_c=146.2 Hz; unidirectional turns (0.29 / 1.62) remove hysteresis.'
  }
];
