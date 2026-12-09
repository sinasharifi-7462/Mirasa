# پژوهش هزینه میله تراش قابل تنظیم (`Phase 2/Cost_Research/`)

> **اطلاعیه مرجعیت مالی (`۱۴۰۵/۰۹/۱۲`):** کارپوشه‌های قدیمی موجود در `Phase 2/Cost_Research/Deliverables/` (`Anti_Vibration_Boring_Bar_Cost_Research_Iran.xlsx`، `Anti_Vibration_Boring_Bar_Cost_Research_US.xlsx` و `بودجه ساده سه فازه بشارت.xlsx`) به عنوان **آرشیو و مبنای پژوهشی اولیه** نگهداری می‌شوند و **به‌طور کامل توسط [`Startup_Sharifi_Ph2/Financials/Financials.xlsx`](../../Startup_Sharifi_Ph2/Financials/Financials.xlsx) جایگزین شده‌اند (Superseded)**.

## تفاوت‌های کلیدی مرجع رسمی فعلی (`Financials.xlsx`) با کارپوشه‌های آرشیوی
1. **مدل واقعی ۱۰۰٪ واردات تحریمی ایران:** نرخ سربار واقعی واردات از `29%` اسمی به **`100%`** (`15%` حمل + `40%` گمرک CIF + `24%` اسپرد ارز/حواله + `15%` کارگزار) اصلاح شده و نرخ دلار مبنای `۱۴۰۵/۰۹/۱۲` برابر `299,700 Toman/USD` است (`COGS = 924.84 MT` در بچ `10` عددی).
2. **هندسه منجمد Set B (`960.0 mm`):** طول کل `960.0 mm` (`L/D = 8`)، هسته `W-Ni-Fe` با جرم `2.986 kg`، حجم روغن `121.35 mL` `PDMS 10,000 cSt` و لقی `0.75 mm` (`PTFE`).
3. **تصمیمات قفل‌شده بودجه (`R1`):**
   * **مبنای اصلی درخواست سرمایه ۹ماهه (`20% COO`):** **`4,210.99 MT`** (`909.59 MT` فاز ۱ + `3,301.41 MT` فاز ۲؛ بودجه اقتصادی `4,328.27 MT`؛ فاز ۳ پایلوت `10` عددی `11,438.28 MT`؛ `MOQ Buffer` `1.20 MT`). ذخیره `5% RFB` (`3,684.83 MT`) صرفاً به عنوان معیار مقایسه ثانویه درج شده است.
   * **ردیف ۶ بازاریابی:** قفل‌شده روی **`0.00 MT`** در بودجه نقدی ۹ماهه (`41.63 MT` در فاز ۳ `OHD-010`).
   * **قالب اختصاصی رینگ `FKM` (`MECH-006/007`):** **`0.00 MT — خارج از بودجه پایه فاز ۱+۲ (منوط به پیش‌فاکتور)`**.
   * **هزینه ثابت عملیاتی (`OpEx`، بازبینی `۱۴۰۵/۰۹/۱۷`):** سال اول `1,260.00 MT` (`105 MT/ماه`) و سال دوم `1,638.00 MT` (`+30%`).

---

## راهنمای ساختار تاریخی پوشه `Cost_Research/` (جهت ردیابی شواهد)

برای بازبینی شواهد اولیه قیمت و منابع، داده‌های خام در `Data/` (`components.csv`، `manufacturing_rates.csv`، `development.csv`، `validation_plan.csv`، `supplier_prices.csv`، `sources.csv`، `source_mapping.csv`، `exchange_rates.csv`) و `Deliverables/Complete_Research_Sources.md` نگهداری می‌شوند. اسکریپت‌های زیر صرفاً برای بازتولید فایل‌های تاریخی کارپوشه‌های اولیه بودند:

```text
python Scripts/build_workbooks.py
python Scripts/validate_workbooks.py
```

مرجع رسمی و واحد محاسبات مالی پروژه برای ارزیابی و ارائه نهایی، **منحصراً `Startup_Sharifi_Ph2/Financials/Financials.xlsx`** است.
