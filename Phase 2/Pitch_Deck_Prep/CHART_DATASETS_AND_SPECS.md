# مشخصات نمودارها و دیتاست‌های پیچ‌دک (`CHART_DATASETS_AND_SPECS.md`)

**اسکریپت مولد:** [`generate_pitch_charts.py`](./generate_pitch_charts.py) (قابل اجرا با `Python314`)  
**منبع داده‌ها:** مدل دینامیکی منجمد [`Phase 2/Simulations/savd_model.py`](../Simulations/savd_model.py) و مدل مالی [`Startup_Sharifi_Ph2/Financials/Financials.xlsx`](../../Startup_Sharifi_Ph2/Financials/Financials.xlsx)  
**تاریخ مبنای عددی:** `۱۴۰۵/۰۹/۱۲` (`2026-12-03`)

---

## ۱. استاندارد فنی-بصری رعایت‌شده در هر ۶ نمودار

| ویژگی استاندارد (`Pamphlet.pdf` §14-2 & `SKILL.md` §10.C) | مقدار پیاده‌سازی‌شده در `generate_pitch_charts.py` |
| :--- | :--- |
| **حداکثر تعداد منحنی/متغیر** | دقیقاً `2` منحنی یا `2` سری در هر نمودار (`<= 2` متغیر الزامی) |
| **تفکیک الگوی خط (۵٪ کوررنگی)** | `#005A9C` (آبی مهندسی **ممتد / پر**) در برابر `#D55E00` (نارنجی ورملیون **خط‌چین / هاشوردار**) |
| **پس‌زمینه** | سفید خالص `#FFFFFF` (در `figure`, `axes`, `savefig`) |
| **تایپوگرافی `Sans-Serif` >= 20 pt** | عنوان `24 pt Bold` \| برچسب محور `21 pt Bold` \| اعداد محور و راهنما و جعبه‌ها `20 pt` (`Calibri / Arial / DejaVu Sans`) |
| **رزولوشن و ابعاد خروجی** | `300 dpi` در قطع `11.5 x 6.5 in` (`3450 x 1950 px`؛ متناسب با اسلاید `16:9`) |

---

## ۲. شناسنامه و نگاشت ۶ نمودار به اسلایدها

| ردیف | تصویر (`charts/`) | دیتاست (`datasets/`) | متغیر ۱ (خط ممتد / پر) | متغیر ۲ (خط‌چین / هاشور) | اعداد کلیدی تاییدشده | محل درج در پیچ‌دک |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| ۱ | `chart_frf_2curve.png` | `chart_frf_2curve.csv` | `Mirasa SAVD Set B` (`133.82 Hz`, `40 °C`) | `Uncontrolled Bar` (`f1 = 140.0 Hz`) | کاهش پیک `|H(f)|` از `6.06` به `1.32 um/N` (`-78.2%`) | **اسلاید ۴ (`راه‌حل`)** |
| ۲ | `chart_chatter_time_2curve.png` | `chart_chatter_time_2curve.csv` | `Mirasa SAVD Set B` (`±4%`, `40 °C`) | `Uncontrolled Chatter` (`750 RPM`, `b = 0.22 mm`) | کاهش `RMS` از `563.72` به `13.09 um` (`-97.7%`) در `0.084 s` | **پشتیبان `B6`** (و مرجع اسلاید ۴) |
| ۳ | `chart_sld_2curve.png` | `chart_sld_2curve.csv` | `Mirasa SAVD Rated (SF = 1.5)` | `Uncontrolled Bar` (`N_lobes = 80`) | عمق ایمن `0.450` در برابر `0.094 mm` (`4.80x` ایمن‌تر) | **پشتیبان `B6`** (و پشتیبان فنی `B1`) |
| ۴ | `chart_market_tam_sam_som.png` | `chart_market_tam_sam_som.csv` | `Direct-B2B` (`1,380.36 MT/bar`) | `Channel List` (`1,700.08 MT/bar`) | `TAM: 110–476 B`, `SAM: 55–238 B`, `SOM: 11–51 B` | **اسلاید ۶ (`شواهد بازار`)** |
| ۵ | `chart_cogs_localization_2bar.png` | `chart_cogs_localization_2bar.csv` | `Local Steel + Machining` (`39.98 MT`) | `Import FOB + 100% Burden` (`884.86` / `445.30 MT`) | افت `COGS` از `924.84` به `485.28 MT` (`-47.5%`) | **اسلاید ۸ (`مدل درآمد`)** و **پشتیبان `B2`** |
| ۶ | `chart_y1_cashflow_2curve.png` | `chart_y1_cashflow_2curve.csv` | `Base Case: 4 Bars/Yr` (`40%` پیش‌پرداخت) | `Conservative: 2 Bars/Yr` (`40%` پیش‌پرداخت) | کف نقد پایه `-1,011.6 MT` (پایان `+412.9 MT`)؛ محافظه‌کارانه `-1,538.4 MT` | **پشتیبان `B3`** (و مرجع اسلاید ۱۰) |

---

## ۳. بررسی چشمی انجام‌شده روی خروجی‌های `charts/*.png`

تمامی ۶ تصویر پس از رندر با ابزار بینایی بازبینی شدند:
1. در بازنگری اولیه، تداخل جزئی قله `140 Hz` با جعبه راهنما در `chart_frf_2curve.png` و نزدیکی جعبه توضیح به راهنما در `chart_sld_2curve.png` مشاهده شد و با جابه‌جایی راهنما و افزایش سقف محور عمودی به‌طور کامل برطرف گردید.
2. بازه زمانی `chart_chatter_time_2curve.png` روی `t_total = 1.4 s` هم‌تراز با `path2_time_domain_chatter.py` تنظیم شد تا مقادیر `563.72 -> 13.09 um (-97.7%)` و زمان نشست `0.084 s` دقیقاً با گزارش `Engineering_Validation_Status.md` یکسان باشد.
3. در بازرسی نهایی هر ۶ تصویر، هیچ‌گونه هم‌پوشانی متنی، شکستگی محور، یا نوشته زیر `20 pt` وجود ندارد و تمایز خط ممتد/خط‌چین (و پر/هاشور) کاملاً شفاف است.

---

## ۴. دستور بازتولید

```powershell
& "C:\Users\Amirali Navidi\AppData\Local\Programs\Python\Python314\python.exe" "d:\Personal Files\Semester 5\Mechanical Vibrations\Startup Project\Phase 2\Pitch_Deck_Prep\generate_pitch_charts.py"
```
