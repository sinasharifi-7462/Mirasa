# <span dir="rtl">۱. مقایسه فناوری و قابلیت‌های منتشرشده رقبا</span>

**<span dir="rtl">۱-۱. مبانی نظری و طبقه‌بندی فناوری‌های کنترل چتر در ماشین‌کاری</span>**

<span dir="rtl">پدیده «چتر» (</span>Chatter<span dir="rtl">) یا ارتعاش خودبرانگیخته بازتولیدی، یکی از مهم‌ترین عوامل محدودکننده بهره‌وری در عملیات تراشکاری و داخل‌تراشی قطعات طویل است \[2, 8\]. این پدیده زمانی رخ می‌دهد که برهم‌کنش میان نیروهای برشی و انعطاف‌پذیری سازه‌ایِ مجموعه «ابزار، ابزارگیر و قطعه کار» از آستانه پایداری سیستم (</span>Stability Limit<span dir="rtl">) فراتر رود؛ در نتیجه، دامنه ارتعاش به سرعت رشد کرده و منجر به شکست زودهنگام اینسرت، افت شدید کیفیت سطح و آسیب به قطعه کار می‌شود \[2, 8\].</span>

<span dir="rtl">در ادبیات مهندسی ارتعاشات و ساخت و تولید، روش‌های مهار چتر به سه دسته اصلی تقسیم می‌شوند \[1, 6, 7\]:</span>

1.  **<span dir="rtl">میراگرهای غیرفعال (</span>Passive Tuned Mass Dampers<span dir="rtl">):</span>** <span dir="rtl">این سامانه‌ها از یک جرم جاذب، فنر و المان میراگر تشکیل شده‌اند که در کارخانه برای یک فرکانس مشخص تنظیم (کالیبره) می‌شوند \[3, 9\]. سادگی ساخت و مقاومت بالا از مزایای آن‌هاست، اما به دلیل ثابت بودن پارامترهای دینامیکی، تنها در یک بازه فرکانسی محدود بهترین عملکرد را دارند \[3, 9\].</span>

2.  **<span dir="rtl">سامانه‌های کنترل فعال (</span>Active Vibration Control<span dir="rtl">):</span>** <span dir="rtl">این سیستم‌ها با استفاده از حسگرها، کنترلر دیجیتال بلادرنگ و عملگرهای پرسرعت (مانند عملگرهای پیزوالکتریک یا الکترومغناطیسی)، نیروی خنثی‌کننده را لحظه‌به‌لحظه به ابزار اعمال می‌کنند \[1, 4\]. اگرچه این روش بازه فرکانسی وسیعی را پوشش می‌دهد، اما به دلیل پیچیدگی مدارات الکترونیکی، هزینه بسیار بالا و آسیب‌پذیری در محیط کارگاه، کاربرد آن عمدتاً به محیط‌های آزمایشگاهی محدود مانده است \[1, 4\].</span>

3.  **<span dir="rtl">میراگرهای تنظیم‌پذیر و نیمه‌فعال (</span>Tunable / Semi-Active Dampers<span dir="rtl">):</span>** <span dir="rtl">این دسته حد واسط میان دو گروه قبل است و امکان تغییر خواص دینامیکی جاذب (مانند سختی فنر یا ضریب میرایی) را متناسب با شرایط واقعی برش فراهم می‌کند \[1, 6\].</span>

<span dir="rtl">محصول پیشنهادی استارت‌آپ «میراسا» یک میله تراشکاری و داخل‌تراشی سنگین (در بازه قطر ۶۰ تا ۱۰۰ میلی‌متر و پیکربندی هدف طراحی به قطر ۸۰ و طول ۹۰۰ میلی‌متر) است. این ابزار از نظر فنی در رده **جاذب‌های دینامیکی تنظیم‌پذیر با راهنمای سنسوری یا میراگرهای جرمی غیرفعال با تنظیم مکانیکی سختی و راهنمای سنسوری (**</span>**Mechanically Tunable Passive Dynamic Vibration Absorber<span dir="rtl">)</span>** <span dir="rtl">قرار می‌گیرد. در این معماری، به جای استفاده از عملگرهای الکترونیکی حساس در ناحیه برش، فرکانس طبیعی جاذب (</span>$`f_{a}`$<span dir="rtl">) به صورت مکانیکی در محیط کارگاه تغییر داده می‌شود.</span>

<span dir="rtl">در فرآیند ماشین‌کاری، فرکانس غالب چتر (</span>$`f_{c}`$<span dir="rtl">) حاصل برهم‌کنش دینامیک سازه (فرکانس طبیعی ابزار یا قطعه کار،</span> $`f_{n}`$<span dir="rtl">) با شرایط برش و اثر بازتولیدی است و الزاماً با</span> $`f_{n}`$ <span dir="rtl">برابر نیست \[2, 8\]. به همین دلیل، الگوریتم پردازش طیف فرکانس (</span>FFT<span dir="rtl">) در ماژول حسگر، صرفاً بزرگ‌ترین قله نمودار را انتخاب نمی‌کند؛ زیرا این قله ممکن است ناشی از عدم تعادل یا ارتعاشات عادی اسپیندل و گیربکس باشد. در عوض، سامانه با پایش بازه فرکانسی مورد انتظار چتر و تفکیک فرکانس‌های دوران ماشین‌ابزار، وقوع ناپایداری واقعی برش (</span>$`f_{c}`$<span dir="rtl">) را تشخیص می‌دهد و راهنمای تنظیم کالیبره‌شده‌ای را برای نزدیک کردن فرکانس طبیعی جاذب (</span>$`f_{a}`$<span dir="rtl">) به فرکانس هدف به اپراتور نمایش می‌دهد (این قابلیت در شرایط کاری واقعی نیازمند تأیید تجربی است).</span>

**<span dir="rtl">۲-۱. جدول مقایسه فنی و عملیاتی «میراسا» با رقبای بازار</span>**

<span dir="rtl">در جدول زیر، مشخصات مهندسی و عملیاتی محصول میراسا با پنج برند مطرح جهانی در حوزه ابزارهای ضدلرزش و همچنین سامانه‌های کنترل فعال آزمایشگاهی مقایسه شده است:</span>

<table>
<colgroup>
<col style="width: 12%" />
<col style="width: 16%" />
<col style="width: 15%" />
<col style="width: 12%" />
<col style="width: 15%" />
<col style="width: 12%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><p><strong><span dir="rtl">محصول / فناوری</span></strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">نحوه عملکرد</span></strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">قابلیت تنظیم در کارگاه</span></strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">نسبت طول به قطر</span> (L/D)</strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">سنسور و راهنمای تنظیم</span></strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">دوام در محیط کارگاهی</span></strong></p></th>
<th style="text-align: left;"><p><strong><span dir="rtl">هزینه و دسترسی در ایران</span></strong></p></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong><span dir="rtl">میراسا (محصول پیشنهادی)</span></strong></p></td>
<td style="text-align: left;"><p><span dir="rtl">هسته سنگین تنگستن</span> (W-Ni-Fe) <span dir="rtl">شناور در روغن سیلیکون</span> (PDMS) <span dir="rtl">و رینگ‌های لاستیکی</span> Viton<span dir="rtl">؛ تغییر سفتی فنر با پیچ تنظیم انتهایی</span></p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>دارد (تنظیم دستی سریع)</strong> هدف طراحی در بازه</span> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>130</mn><mtext mathvariant="normal">–</mtext><mn>210</mn><mtext mathvariant="normal"> Hz</mtext></mrow><annotation encoding="application/x-tex">130\text{–}210\text{~Hz}</annotation></semantics></math> <span dir="rtl">(متناسب با</span> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>L</mi><mi>/</mi><mi>D</mi><mo>≈</mo><mn>6</mn><mtext mathvariant="normal">–</mtext><mn>8</mn></mrow><annotation encoding="application/x-tex">L/D \approx 6\text{–}8</annotation></semantics></math> <span dir="rtl">در قطرهای ۶۰ تا ۱۰۰ میلی‌متر؛ نیازمند بازنگری برای</span> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>L</mi><mi>/</mi><mi>D</mi><mo>&gt;</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">L/D &gt; 8</annotation></semantics></math> <span dir="rtl">در قطر ۸۰ میلی‌متر)</span></p></td>
<td style="text-align: left;"><p><span dir="rtl">هدف طراحی</span>: <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mspace width="0.222em"></mspace><mi>L</mi><mi>/</mi><mi>D</mi><mo>≈</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">\ L/D \approx 8</annotation></semantics></math> <span dir="rtl">و بالاتر (قطر ۶۰ تا ۱۰۰ میلی‌متر)</span></p></td>
<td style="text-align: left;"><p><strong><span dir="rtl">دارد</span>:</strong> <span dir="rtl">شتاب‌سنج مقاوم + نمایشگر تحلیل فرکانس</span> (FFT) <span dir="rtl">نمایش راهنمای تنظیم کالیبره‌شده برای نزدیک‌کردن فرکانس طبیعی جاذب به فرکانس هدف (نیازمند تأیید تجربی)</span></p></td>
<td style="text-align: left;"><p><span dir="rtl">بالا (بدنه مکانیکی آب‌بندی‌شده و نبود قطعات الکترونیکی حساس در ناحیه برش)</span></p></td>
<td style="text-align: left;"><p><span dir="rtl">حدود ۱۱۰ میلیون تومان برآورد اولیه قیمت‌گذاری ریالی (نیازمند محاسبه نهایی پس از ساخت نمونه)</span></p>
<p><span dir="rtl">قیمت‌گذاری ریالی رقابتی (هدف‌گذاری ۳۰ تا ۴۰ درصد پایین‌تر از معادل وارداتی پس از بهینه‌سازی تولید تیراژ) + خدمات کالیبراسیون داخلی</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>Sandvik Coromant – Silent Tools™</strong> [10]</p></td>
<td style="text-align: left;"><p><span dir="rtl">جاذب غیرفعال</span> (Passive) <span dir="rtl">که در کارخانه برای یک فرکانس خاص تنظیم شده است (وزنه سنگین معلق در سیال و الاستومر)</span> [10]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد (فرکانس ثابت)</strong>؛ مدل پیشرفته‌تر</span> <em>Plus</em> <span dir="rtl">فقط حسگر پایش دارد اما فرکانس میراگر همچنان ثابت است</span> [10]</p></td>
<td style="text-align: left;"><p><strong><span dir="rtl">تا</span></strong> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>10</mn><annotation encoding="application/x-tex">10</annotation></semantics></math> <span dir="rtl">(بدنه فولادی) و <strong>تا </strong></span><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>14</mn><annotation encoding="application/x-tex">14</annotation></semantics></math> <span dir="rtl">(بدنه تقویت‌شده کاربایدی)</span> [10]</p></td>
<td style="text-align: left;"><p><span dir="rtl">در مدل استاندارد <strong>ندارد</strong>؛ در مدل</span> <em>Plus</em> <span dir="rtl">پایش دیجیتال</span> (CoroPlus®) <span dir="rtl">با هزینه بسیار بالا ارائه می‌شود</span> [10]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا (استاندارد مرجع صنعتی)</span> [10]</p></td>
<td style="text-align: left;"><p><span dir="rtl">حدود ۱۵۰ تا ۲۰۰ میلیون تومان و بالاتر در سایزهای سنگین (محدودیت واردات و نوسان نرخ ارز)</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>Seco Tools – Steadyline®</strong> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl">جاذب غیرفعال دینامیکی (وزنه سنگین سوار بر رینگ‌های الاستومری درون محفظه روغن نزدیک سر ابزار)</span> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد (تنظیم ثابت کارخانه‌ای)</strong>؛ عملکرد محدود به یک بازه فرکانسی از پیش تعیین‌شده</span> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl">معمولاً <strong>تا </strong></span><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>10</mn><annotation encoding="application/x-tex">10</annotation></semantics></math> <span dir="rtl">در عملیات تراشکاری و داخل‌تراشی</span> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد</strong></span> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا (کاملاً آب‌بندی‌شده و بدون نیاز به نگهداری پیچیده)</span> [11]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا (قیمت ارزی، واردات غیررسمی و نبود خدمات کالیبراسیون در ایران)</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>ISCAR – Whisperline</strong> [12]</p></td>
<td style="text-align: left;"><p><span dir="rtl">جاذب داخلی غیرفعال (وزنه سنگین + الاستومر و سیال میراگر) با قابلیت تعویض سرهای برشی</span> [12]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد (فرکانس ثابت)</strong></span> [12]</p></td>
<td style="text-align: left;"><p><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>7</mn><annotation encoding="application/x-tex">7</annotation></semantics></math> <strong><span dir="rtl">تا</span></strong> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>10</mn><annotation encoding="application/x-tex">10</annotation></semantics></math> <span dir="rtl">(فولادی) و <strong>تا </strong></span><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>14</mn><annotation encoding="application/x-tex">14</annotation></semantics></math> <span dir="rtl">(کاربایدی)</span> [12]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد</strong></span> [12]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا</span> [12]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا (قیمت ارزی و نبود گارانتی رسمی یا خدمات بازسازی در ایران)</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>BIG DAISHOWA – Smart Damper</strong> [13]</p></td>
<td style="text-align: left;"><p><span dir="rtl">جاذب غیرفعال اصطکاکی-الاستومری که در نزدیک‌ترین فاصله به لبه برش قرار می‌گیرد</span> [13]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد (تنظیم ثابت)</strong></span> [13]</p></td>
<td style="text-align: left;"><p><span dir="rtl">در میله‌های داخل‌تراشی معمولاً <strong>تا </strong></span><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>7</mn><annotation encoding="application/x-tex">7</annotation></semantics></math> (<span dir="rtl">و در ابزارگیرهای مدولار و فرزکاری</span> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>5</mn><annotation encoding="application/x-tex">5</annotation></semantics></math> <strong><span dir="rtl">تا</span></strong> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>10</mn><annotation encoding="application/x-tex">10</annotation></semantics></math>[13]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد</strong></span> [13]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا</span> [13]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا (مرجع قیمتی حدود ۱۶۹٬۸۰۰ ین برای مدل‌های پایه و کوچک‌تر سرهای مدولار و بسیار گران‌تر در سایز سنگین)</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>MAQ AB – STMD</strong> [14]</p></td>
<td style="text-align: left;"><p><span dir="rtl">جاذب غیرفعال خودتنظیم بدون روغن؛ استفاده از جرم تنگستن متکی بر دیسک‌های پلیمری ویسکوالاستیک که سختی آن‌ها با تغییر فرکانس ارتعاش تغییر می‌کند</span> [14]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>خودتنظیم غیرفعال</strong> (بدون نیاز به پیچ دستی و بدون دخالت اپراتور)</span> [14]</p></td>
<td style="text-align: left;"><p><strong><span dir="rtl">تا</span></strong> <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>12</mn><annotation encoding="application/x-tex">12</annotation></semantics></math> <span dir="rtl">(و در برخی مدل‌ها <strong>تا </strong></span><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix" mathvariant="bold">(</mo><mn>15</mn></mrow><annotation encoding="application/x-tex">\mathbf{(}15</annotation></semantics></math><span dir="rtl">؛ تمرکز استاندارد کاتالوگ تراشکاری روی قطر ۶ تا ۶۰ میلی‌متر</span></p>
<p>[14]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ندارد</strong> (فاقد نمایشگر تشخیص فرکانس چتر)</span> [14]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بالا (کاملاً مکانیکی-پلیمری و بدون قطعات الکترونیکی)</span> [14]</p></td>
<td style="text-align: left;"><p><span dir="rtl">حدود ۱٬۱۴۸ تا ۱٬۲۸۴ دلار برای مدل‌های پایه در بازار جهانی (بسیار گران در سایز سنگین و هنگام واردات)</span></p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong><span dir="rtl">سامانه‌های فعال آزمایشگاهی</span> (PZT)</strong> [1, 4]</p></td>
<td style="text-align: left;"><p><span dir="rtl">کنترل فعال حلقه بسته با عملگر پیزوالکتریک</span> (PZT) <span dir="rtl">که با ولتاژ برق لرزش را در لحظه خنثی می‌کند</span> [1, 4]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>تنظیم لحظه‌ای و خودکار</strong> در بازه فرکانسی گسترده</span> [1, 4]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار بالا در شرایط کنترل‌شده آزمایشگاهی</span> [4]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>دارد</strong> (کنترلر دیجیتال تمام‌خودکار و تقویت‌کننده ولتاژ بالا)</span> [1, 4]</p></td>
<td style="text-align: left;"><p><span dir="rtl"><strong>ضعیف</strong> (حساسیت شدید عملگرهای پیزو به ضربه، دما، براده و مایع خنک‌کننده)</span> [1]</p></td>
<td style="text-align: left;"><p><span dir="rtl">بسیار گران و فاقد توجیه اقتصادی برای کارگاه‌های ماشین‌کاری سنگین</span></p></td>
</tr>
</tbody>
</table>

**<span dir="rtl">۳-۱. تحلیل فنی نقاط تمایز میراسا و محدودیت‌های رقبا</span>**

<span dir="rtl">بررسی دقیق معماری محصولات تجاری و پژوهشی نشان می‌دهد که جایگاه‌یابی مهندسی «میراسا» بر پنج محور کلیدی استوار است:</span>

**<span dir="rtl">۱. غلبه بر پدیده «عدم هم‌تنظیمی فرکانسی» (</span>Detuning<span dir="rtl">) در ابزارهای غیرفعال کلاسیک</span>**

<span dir="rtl">بر اساس نظریه بهینه‌سازی جاذب‌های دینامیکی، یک میراگر غیرفعال زمانی بیشترین کارایی را دارد که فرکانس طبیعی آن</span> ($`f_{a}`$) <span dir="rtl">به درستی با دینامیک مود ارتعاشی غالب سازه</span> ($`f_{n}`$) <span dir="rtl">تنظیم شود؛ در این حالت، در نظریه کلاسیک دن‌هارتوگ دو قله دامنه پاسخ فرکانسی</span> ($`|H(\omega)|`$) <span dir="rtl">هم‌ارتفاع می‌شوند \[9\] و در روش بهینه‌سازی چتر سیمز، دو درّه بخش حقیقی منفی تابع پاسخ فرکانسی</span> ($`\text{Re}\left\lbrack G(\omega) \right\rbrack`$) <span dir="rtl">متعادل می‌گردند تا عمق برش پایدار بیشینه شود</span> \[3\]<span dir="rtl">.از سوی دیگر، فرکانس غالب چتر (</span>$`f_{c}`$<span dir="rtl">) که در حین براده‌برداری بروز می‌کند، تابعی از دینامیک سازه (</span>$`f_{n}`$<span dir="rtl">) و پارامترهای فرآیند برش (اثر بازتولیدی) است و معمولاً اندکی بالاتر از</span> $`f_{n}`$ <span dir="rtl">رخ می‌دهد \[2, 8\].</span>

<span dir="rtl">در کارگاه‌های ماشین‌کاری سنگین و پیمانکاری، پارامترهایی نظیر طول آزاد بیرون‌زدگی ابزار (</span>Overhang<span dir="rtl">)، صلبیت گیرداری تارت و شرایط قطعه کار پیوسته تغییر می‌کنند \[5\]. تغییر این عوامل باعث جابه‌جایی فرکانس طبیعی سیستم (</span>$`f_{n}`$<span dir="rtl">) و در نتیجه تغییر فرکانس چتر (</span>$`f_{c}`$<span dir="rtl">) می‌شود؛ در چنین شرایطی، میراگرهای تنظیم‌شده کارخانه‌ای مانند</span> **Silent Tools<span dir="rtl">™</span>** <span dir="rtl">\[10\]،</span> **Steadyline<span dir="rtl">®</span>** <span dir="rtl">\[11\]،</span> **Whisperline** <span dir="rtl">\[12\] و</span> **Smart Damper** <span dir="rtl">\[13\] در صورت خروج شرایط دینامیکی از محدوده طراحی اولیه، ممکن است دچار «عدم هم‌تنظیمی فرکانسی» (</span>Detuning<span dir="rtl">) شوند و بخشی از راندمان میراسازی خود را از دست بدهند \[3, 9\]. مزیت فنی میراسا آن است که ماژول تحلیل سیگنال با حذف هارمونیک‌های اسپیندل و گیربکس در بازه فرکانسی هدف، وقوع ناپایداری چتر (</span>$`f_{c}`$<span dir="rtl">) را شناسایی کرده و به اپراتور اجازه می‌دهد با چرخاندن پیچ پیش‌بارگذاری، فرکانس طبیعی جاذب (</span>$`f_{a}`$<span dir="rtl">) را در بازه هدف طراحی (</span>$`130\text{–}210\text{~Hz}`$<span dir="rtl">) مجدداً با شرایط جدید هماهنگ سازد.</span>

**<span dir="rtl">۲. تفاوت ساختاری و تشخیصی با فناوری</span> STMD <span dir="rtl">شرکت</span> MAQ AB**

<span dir="rtl">شرکت سوئدی</span> **MAQ AB** <span dir="rtl">با معرفی فناوری جاذب جرم خودتنظیم (</span>*Self-Tuning Mass Damper*<span dir="rtl">) رویکرد متفاوتی را در پیش گرفته است \[14\]. این محصول فاقد پیچ تنظیم یا قطعات الکترونیکی است و از یک پلیمر ویسکوالاستیک ویژه استفاده می‌کند که سختی آن به صورت ذاتی با تغییر فرکانس ارتعاش تغییر کرده و بازه فرکانسی وسیع‌تری را به شکل غیرفعال پوشش می‌دهد \[14\]. با وجود این نوآوری، محصول مذکور در مقایسه با معماری میراسا دارای دو محدودیت عملیاتی در بازار ایران است:</span>

- <span dir="rtl">**نبود سامانه پایش و عیب‌یابی:** ابزارهای</span> STMD <span dir="rtl">به صورت «جعبه سیاه» (بدون حسگر) عمل می‌کنند و هیچ اطلاعاتی درباره فرکانس غالب چتر یا وضعیت پایداری فرآیند به اپراتور نمی‌دهند \[14\]. در مقابل، ماژول</span> FFT <span dir="rtl">در میراسا علاوه بر راهنمایی دقیق تنظیم پیچ، امکان پایش وضعیت سلامت برش را نیز فراهم می‌آورد.</span>

- <span dir="rtl">**محدودیت در سایزهای سنگین و دسترسی اقتصادی:** تمرکز تجاری</span> STMD <span dir="rtl">عمدتاً بر قطرهای کوچک تا متوسط است و تأمین مدل‌های سنگین (قطر ۶۰ تا ۱۰۰ میلی‌متر) در ایران با هزینه‌های سنگین ارزی و محدودیت‌های وارداتی همراه است. میراسا با تمرکز اختصاصی بر رنج سنگین، محصولی با هدف‌گذاری کارایی هم‌سطح و قیمتی حدود ۳۰ تا ۴۰ درصد کمتر از نمونه وارداتی عرضه می‌کند.</span>

**<span dir="rtl">۳. برتری پایداری محیطی و اقتصادی بر سامانه‌های کنترل فعال (</span>PZT<span dir="rtl">)</span>**

<span dir="rtl">پژوهش‌های دانشگاهی متعددی کارایی عملگرهای پیزوالکتریک (</span>PZT<span dir="rtl">) و الکترومغناطیسی را در سرکوب فعال ارتعاشات چتر اثبات کرده‌اند \[1, 4\]. با این وجود، انتقال این فناوری از آزمایشگاه به کارگاه‌های تراشکاری سنگین با موانع جدی روبه‌رو است؛ عملگرهای پیزوالکتریک نیازمند تقویت‌کننده‌های ولتاژ بالا، مدارهای کنترل دقیق و محافظت کامل در برابر شوک‌های مکانیکی هنگام ورود و خروج تیغه برش، دمای بالا، براده‌های داغ فلزی و جریان پرفشار مایع خنک‌کننده (</span>Coolant<span dir="rtl">) هستند \[1\].</span>

<span dir="rtl">در طراحی میراسا، با حذف کامل عملگرهای فعال از ناحیه برش و جایگزینی آن‌ها با یک سیستم مکانیکی-الاستومری آب‌بندی‌شده، پیش‌بینی می‌شود پایداری ابزار در شرایط کارگاهی به طور چشمگیری بهبود یابد. همچنین نصب شتاب‌سنج روی فلنج انتهایی میله (دور از منطقه براده‌برداری) باعث می‌شود هزینه ساخت به شدت کاهش یافته و ریسک خرابی تجهیزات الکترونیکی به حداقل برسد.</span>

**<span dir="rtl">۴. ترکیب میرایی دوگانه و بهینه‌سازی نسبت جرم جاذب</span>**

<span dir="rtl">در طراحی میراسا از هسته چگال آلیاژ تنگستن (</span>$`\text{W-Ni-Fe}`$ <span dir="rtl">با چگالی حدود</span> $`18\text{~g/cm}^{3}`$<span dir="rtl">) استفاده شده است تا بیشترین جرم جاذب ممکن (حدود ۲٫۵ کیلوگرم) در کوچک‌ترین فضای داخلی تأمین شود \[5, 8\]. افزایش نسبت جرم جاذب به جرم مؤثر ابزار (</span>$`\mu = m_{a}/m_{\text{eq}}`$<span dir="rtl">) به طور مستقیم پهنای ناحیه پایدار را گسترش داده و حساسیت سیستم به تغییرات جزئی فرکانس را کاهش می‌دهد \[3, 9\]. افزون بر این، ترکیب میرایی ویسکوزِ روغن سیلیکون (</span>PDMS<span dir="rtl">) با میرایی هیسترزیسِ رینگ‌های الاستومری (</span>Viton<span dir="rtl">)، استهلاک انرژی یکنواخت و پایداری را در کل بازه فرکانسی هدف ایجاد می‌کند.</span>

**<span dir="rtl">۵. تعمیرپذیری، کالیبراسیون مجدد و پشتیبانی چرخه عمر در داخل کشور</span>**

<span dir="rtl">ابزارهای دمپردار وارداتی دارای محفظه‌های کاملاً پلمب‌شده در کارخانه سازنده هستند؛ در نتیجه، اگر پس از چند سال کار سنگین، الاستومرهای داخلی دچار فرسودگی یا افت خواص شوند، عملاً امکان تعمیر یا بازتنظیم آن‌ها در ایران وجود ندارد و کارگاه ناچار به جایگزینی کل ابزار با هزینه ارزی بسیار بالا است \[10, 11\]. در مقابل، معماری ماژولار انتهای میله در میراسا به گونه‌ای طراحی شده که تعویض رینگ‌های</span> Viton<span dir="rtl">، شارژ مجدد روغن سیلیکون و کالیبراسیون فرکانسی ابزار به سادگی و با هزینه ناچیز در داخل کشور قابل انجام است.</span>

# <span dir="rtl">۲. فرض‌های فنی و برنامه اعتبارسنجی</span>

<span dir="rtl">بر اساس اصول مهندسی محصول، تا پیش از ساخت نمونه اولیه (</span>Prototype<span dir="rtl">) و اجرای آزمون‌های آزمایشگاهی و کارگاهی، شاخص‌هایی مانند کاهش ۷۵ درصدی دامنه ارتعاش یا افزایش ۳ برابری عمق برش پایدار صرفاً **اهداف طراحی** هستند و نباید به عنوان عملکرد تضمین‌شده ارائه شوند. در ادامه، هشت فرض فنی کلیدی در معماری فعلی میراسا که **هنوز به صورت عملی آزمایش نشده‌اند** بررسی می‌شوند:</span>

1.  **<span class="mark"><span dir="rtl">تغییر کافی سختی رینگ‌های الاستومری (</span>Viton<span dir="rtl">) در کورس ۶ میلی‌متر:</span></span>** <span dir="rtl">بر پایه رابطه بنیادی فرکانس طبیعی یک جاذب دینامیکی (</span>$`f_{a} = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m}}`$<span dir="rtl">) \[9\]، فرکانس طبیعی با ریشه دوم سختی مؤثر فنر نسبت مستقیم دارد. بنابراین، برای آنکه فرکانس طبیعی هسته ۲٫۵ کیلوگرمی تنگستن در کل بازه هدف از</span> $`130\text{~Hz}`$ <span dir="rtl">تا</span> $`210\text{~Hz}`$ <span dir="rtl">(نسبت فرکانسی</span> $`1.615`$<span dir="rtl">) قابل تنظیم باشد، سختی جانبی مؤثر مجموعه رینگ‌های الاستومری باید حداقل **۲٫۶۱ برابر** افزایش یابد:</span>

> 
> ``` math
> \frac{k_{\max}}{k_{\min}} = \left( \frac{210}{130} \right)^{2} \approx 2.61
> ```
>
> <span dir="rtl">**ریسک مهندسی:** در طراحی فعلی فرض شده است که اعمال پیش‌بار محوری توسط پیچ</span> $`M16 \times 1.5`$ <span dir="rtl">در طول کورس</span> $`6\text{~mm}`$ <span dir="rtl">می‌تواند سختی جانبی مؤثر</span> ($`k_{\text{eff}}`$ <span dir="rtl">در راستای حرکت جرم جاذب) را از حدود</span> $`1.67\text{~MN/m}`$ <span dir="rtl">به</span> $`4.35\text{~MN/m}`$ <span dir="rtl">افزایش دهد. تغییر سختی الاستومرها تحت پیش‌بار، علاوه بر انبساط عرضی (اثر پواسون)، عمدتاً ناشی از رفتار هایپرالاستیک غیرخطی</span> (Strain-Stiffening) <span dir="rtl">و تغییر ضریب شکل و سطح تماس با دیواره محفظه است. از آنجا که رینگ‌های</span> Viton <span dir="rtl">به طور معمول برای آب‌بندی به کار می‌روند نه فنر تنظیم‌پذیر، اعمال کورس</span> $`6\text{~mm}`$ <span dir="rtl">روی دو رینگ می‌تواند معادل کرنش محوری بالای ۲۵ تا ۳۵ درصد باشد که ریسک واشدگی ماندگار</span> (Compression Set)<span dir="rtl">، قفل‌شدگی مکانیکی</span> (Bottoming Out) <span dir="rtl">یا چسبیدن الاستومر به دیواره داخلی را ایجاد می‌کند</span>.
>
> <span dir="rtl">**روش اعتبارسنجی:** انجام آزمون فشار استاتیکی-دینامیکی برای استخراج منحنی «نیرو–جابه‌جایی» رینگ‌های</span> Viton <span dir="rtl">و اجرای تست ضربه چکش مودال (</span>FRF<span dir="rtl">) در گام‌های ۰٫۵ میلی‌متری پیچ تنظیم به منظور ترسیم منحنی واقعی «درجه پیچ – فرکانس طبیعی».</span>

2.  <span dir="rtl">**<span class="mark">حفظ صلبیت خمشی بدنه پس از ایجاد حفره داخلی:</span>** در پیکربندی هدف طراحی، جرم جاذب معادل ۲٫۵ کیلوگرم از آلیاژ سنگین تنگستن (</span>W-Ni-Fe <span dir="rtl">با چگالی حدود ۱۸ گرم بر سانتی‌متر مکعب \[15\]) در نظر گرفته شده است. بر اساس رابطه چگالی (</span>$`V = m/\rho`$<span dir="rtl">)، حجم خالص خودِ قطعه تنگستن حدود ۱۳۹ سانتی‌متر مکعب خواهد بود. با افزودن فضای مورد نیاز برای روغن سیلیکون (</span>PDMS<span dir="rtl">)، رینگ‌های الاستومری</span> Viton<span dir="rtl">، لقی حرکتی هسته و اجزای مکانیزم پیش‌بارگذاری در انتهای میله، حجم کل حفره ماشین‌کاری‌شده درون بدنه ۸۰ میلی‌متری به حدود ۱۸۰ تا ۲۵۰ سانتی‌متر مکعب (بسته به لقی طراحی و ابعاد مکانیزم انتهایی) می‌رسد؛ از این رو، استقرار هسته ۲٫۵ کیلوگرمی در بدنه ۸۰ میلی‌متری به‌عنوان **پیکربندی هدف طراحی** تعریف می‌شود.</span>

<span dir="rtl">**ریسک مهندسی:** در میله‌های تراشکاری توخالی، ایجاد حفره داخلی باعث کاهش ممان اینرسی سطح مقطع (</span>$`I = \frac{\pi}{64}\left( D_{o}^{4} - D_{i}^{4} \right)`$<span dir="rtl">) و افت صلبیت خمشی استاتیکی (</span>$`EI`$<span dir="rtl">) بدنه می‌شود \[5, 8\]. در نسبت‌های طول به قطر بالا (</span>$`L/D \geq 8`$<span dir="rtl">)، کاهش بیش از حد ضخامت دیواره باقیمانده یا تمرکز تنش و لقی در محل رزوه‌های درپوش انتهایی می‌تواند باعث افزایش خیز استاتیکی پایه و افت آستانه پایداری برش پیش از فعال شدن میراگر گردد \[5, 8\].</span>

<span dir="rtl">**تبصره فنی درباره هم‌خوانی بازه فرکانسی با ابعاد مرجع:** محاسبات تحلیلی تیر طره‌ای برای بدنه فولادی با قطر خارجی ۸۰ میلی‌متر و حفره داخلی ۴۸ تا ۵۲ میلی‌متر نشان می‌دهد که در نسبت</span> $`L/D = 7`$<span dir="rtl">(طول آزاد ۵۶۰ میلی‌متر)، فرکانس طبیعی اول با جرم داخلی حدود ۱۶۳ تا ۱۶۴ هرتز است؛ اما در</span> $`L/D = 8`$<span dir="rtl">(طول آزاد ۶۴۰ میلی‌متر) با فرض گیرداری ایده‌آل به حدود ۱۲۹ هرتز (و با لحاظ انعطاف‌پذیری واقعی تارت به حدود ۱۰۰ تا ۱۲۰ هرتز) و در</span> $`L/D = 10`$<span dir="rtl">(طول آزاد ۸۰۰ میلی‌متر) به زیر ۹۰ هرتز کاهش می‌یابد. بنابراین، بازه فرکانسی هدف ۱۳۰ تا ۲۱۰ هرتز برای محدوده</span> $`L/D \approx 6\text{–}8`$<span dir="rtl">در قطرهای ۶۰ تا ۱۰۰ میلی‌متر منطقی است، اما برای پوشش نسبت‌های</span> $`L/D = 9`$<span dir="rtl">یا</span> $`10`$<span dir="rtl">در سایز ۸۰ میلی‌متر، باز کردن حد پایین فرکانس طراحی به زیر ۱۳۰ هرتز ضروری خواهد بود.</span>

<span dir="rtl">**روش اعتبارسنجی:** تحلیل تنش و تغییر شکل به روش اجزای محدود (</span>FEA<span dir="rtl">) برای بهینه‌سازی ابعاد حفره و ضخامت دیواره ایمن، تعیین دقیق محدوده فرکانسی متناظر با هر نسبت</span> $`L/D`$<span dir="rtl">، و اندازه‌گیری آزمایشگاهی خیز استاتیکی و تابع پاسخ فرکانسی (</span>FRF<span dir="rtl">) بدنه توخالی در مقایسه با میله توپر مرجع.</span>

3.  <span dir="rtl">**اثربخشی میراگر در شرایطی که قطعه کار منشأ ارتعاش است:** مطابق نظریه پایداری ماشین‌کاری، بازدهی یک جاذب دینامیکی به نسبت جرم جاذب به جرم مؤثر عضوی که دچار ارتعاش می‌شود (</span>$`\mu = m_{a}/m_{\text{eq}}`$<span dir="rtl">) وابسته است \[2, 3, 8\].</span>

    <span dir="rtl">**ریسک مهندسی:** معماری فعلی بر این فرض بنا شده است که میله تراشکاری انعطاف‌پذیرترین جزء سیستم است. در عملیات **داخل‌تراشی عمیق (**</span>**Boring<span dir="rtl">)</span>** <span dir="rtl">با بیرون‌زدگی زیاد (برای مثال طول آزاد ۶۴۰ تا ۸۰۰ میلی‌متر برای بدنه به قطر ۸۰ میلی‌متر و حفره داخلی ۴۸ تا ۵۲ میلی‌متر)، جرم فیزیکی کل بخش بیرون‌زده حدود ۱۴٫۶ تا ۲۰٫۲ کیلوگرم است؛ بنابراین هسته ۲٫۵ کیلوگرمی معادل ۱۲ تا ۱۷ درصد جرم فیزیکی کل بخش بیرون‌زده میله خواهد بود.</span>

    <span dir="rtl">از آنجا که جرم مؤثر مودال معادل در نوک یک تیر طره‌ای برای مود خمشی اول برابر با</span> $`m_{\text{eq}} \approx 0.2427\, m_{\text{overhang}}`$ <span dir="rtl">(حدود ۳٫۵ تا ۴٫۹ کیلوگرم) است، این مقدار متناظر با نسبت جرم مودال بسیار قابل توجهی (</span>$`\mu = m_{a}/m_{\text{eq}} \approx 0.5\text{–}0.7`$ <span dir="rtl">در نوک ابزار، یا حدود</span> $`0.25\text{–}0.5`$ <span dir="rtl">در صورت قرارگیری جاذب کمی عقب‌تر از نوک) است. همچنین در نسبت‌های جرم بزرگ، طبق رابطه دن‌هارتوگ (</span>$`f_{\text{opt}}/f_{n} = \frac{1}{1 + \mu}`$<span dir="rtl">)، فرکانس بهینه جاذب می‌تواند به‌طور محسوسی پایین‌تر از فرکانس طبیعی ابزار (</span>$`f_{n}`$<span dir="rtl">) تنظیم شود \[9\].</span>

    <span dir="rtl">با این حال، در عملیات **روتراشی (**</span>**Turning<span dir="rtl">)</span>** <span dir="rtl">شفت‌های بسیار طویل و سنگین (نظیر روتور توربین‌های نیروگاهی یا شفت پروانه کشتی)، ابزار با بیرون‌زدگی کم و صلب بسته می‌شود و **خودِ قطعه کار** دچار خمش می‌گردد؛ در این سناریو، جرم جاذب داخل ابزار در مقایسه با جرم معادل شفت بسیار ناچیز بوده و ممکن است به تنهایی برای مهار لرزش کل سیستم کافی نباشد \[2, 8\].</span>

    <span dir="rtl">**روش اعتبارسنجی:** مدل‌سازی دینامیکی کوپل‌شده «ابزار–قطعه کار» برای تعیین مرزهای کاربرد محصول و اجرای پایلوت کارگاهی به صورت مجزا در دو سناریوی داخل‌تراشی (ابزار منعطف) و روتراشی شفت‌های طویل (قطعه کار منعطف).</span>

4.  **<span class="mark"><span dir="rtl">بهینه بودن ویسکوزیته روغن سیلیکون (</span>PDMS<span dir="rtl">) و جلوگیری از بیش‌میرایی:</span></span>** <span dir="rtl">در نظریه جاذب‌های دینامیکی بهینه، ضریب میرایی جاذب باید دقیقاً در یک محدوده مشخص (</span>$`\zeta_{\text{opt}}`$<span dir="rtl">) تنظیم شود \[3, 9\]. اگر میرایی بسیار کم باشد، دو قله تشدید تیز در طرفین فرکانس اصلی باقی می‌مانند؛ در مقابل، اگر مجموع میرایی ویسکوز سیال و میرایی هیسترزیس الاستومر از حد بهینه فراتر رود، پدیده **«بیش‌میرایی» (**</span>**Over-damping<span dir="rtl">)</span>** <span dir="rtl">رخ می‌دهد \[3, 9\].</span>

> <span dir="rtl">**ریسک مهندسی:** در صورت وقوع بیش‌میرایی، نیروی مقاوم سیال مانع از حرکت نسبی هسته تنگستن می‌شود؛ در نتیجه هسته عملاً به بدنه قفل شده و تنها به صورت یک «جرم مرده» عمل می‌کند که بدون جذب انرژی لرزشی، فرکانس طبیعی ابزار را پایین می‌آورد. افزون بر این، در مشخصات فنی اولیه (فایل آناهیتا)، ویسکوزیته روغن</span> PDMS <span dir="rtl">معادل «۱۰٬۰۰۰ استوکس» ثبت شده است که از نظر فیزیکی معادل</span> $`10^{6}\text{~cSt}`$ <span dir="rtl">(خمیر سیلیکونی بسیار سفت) است و به احتمال زیاد واحد **سانتی‌استوکس (**</span>$`10,000\text{~cSt}`$<span dir="rtl">**)** مد نظر بوده است.</span>
>
> <span dir="rtl">**روش اعتبارسنجی:** اجرای آزمون‌های پاسخ فرکانسی (</span>FRF<span dir="rtl">) با سه گرید ویسکوزیته مختلف روغن سیلیکون (برای نمونه</span> $`1,000`$<span dir="rtl">،</span> $`5,000`$ <span dir="rtl">و</span> $`10,000\text{~cSt}`$<span dir="rtl">) و بهینه‌سازی لقی شعاعی میان هسته و دیواره محفظه (</span>Squeeze-Film Damping<span dir="rtl">) تا دستیابی به دو قله تشدید متقارن و کم‌دامنه.</span>

5.  <span dir="rtl">**پایداری حرارتی، عدم خزش الاستومر و آب‌بندی در کارکرد طولانی‌مدت:** در فرآیند کارکرد میراگر، انرژی مکانیکی ارتعاشات مستهلک‌شده درون محفظه به گرما تبدیل می‌شود و هم‌زمان حرارت ناشی از منطقه برش نیز از طریق بدنه فولادی به سمت هسته منتقل می‌گردد.</span>

> <span dir="rtl">**ریسک مهندسی:** افزایش دمای محفظه در شیفت‌های کاری طولانی می‌تواند هم‌زمان مدول برشی رینگ‌های</span> Viton <span dir="rtl">را کاهش دهد و ویسکوزیته روغن سیلیکون (</span>PDMS<span dir="rtl">) را پایین بیاورد. این تغییرات حرارتی باعث «رانش فرکانسی» (</span>Thermal Frequency Drift<span dir="rtl">) شده و جاذب را از فرکانس تنظیم‌شده خارج می‌کند. علاوه بر این، قرار گرفتن رینگ‌های الاستومری تحت پیش‌بار محوری دائمی و بارهای دینامیکی مکرر در بلندمدت می‌تواند منجر به تغییر شکل ماندگار (خزش و واهلش تنش)، افت خواص مکانیکی الاستومر، تخریب روغن یا نشتی از آب‌بندهای محفظه در اثر ارتعاش و شوک‌های برش گردد.</span>
>
> <span dir="rtl">**روش اعتبارسنجی:** از آنجا که یک آزمون کوتاه‌مدت به‌تنهایی برای اثبات دوام صنعتی و عمر خستگی کافی نیست، برنامه اعتبارسنجی این بخش در چند مرحله تعریف می‌شود: (۱) اجرای آزمون استقامت پیوسته ۸ ساعته روی دستگاه لرزاننده الکترودینامیکی (</span>Shaker<span dir="rtl">) برای ارزیابی اولیه همراه با پایش لحظه‌ای دمای بدنه و ثبت تغییرات فرکانس طبیعی؛ (۲) اعمال چرخه‌های متعدد گرم و سرد شدن (</span>Thermal Cycling<span dir="rtl">)؛ (۳) اجرای چرخه‌های مکرر بستن و باز کردن پیچ تنظیم و تغییر پیش‌بار؛ (۴) انجام آزمون نشتی محفظه پس از اعمال ارتعاش و ضربه (شوک مکانیکی)؛ و (۵) اندازه‌گیری مجدد سختی و خواص الاستومر پس از کارکرد طولانی‌مدت.</span>

6.  <span dir="rtl">**تکرارپذیری تنظیم پیچ و مقاومت در برابر شل شدن:** در طراحی رابط کاربری محصول فرض شده است که هر درجه روی پیچ پیش‌بارگذاری</span> $`M16 \times 1.5`$ <span dir="rtl">به صورت دقیق، خطی و یکتا متناظر با یک فرکانس طبیعی مشخص است.</span>

> <span dir="rtl">**ریسک مهندسی:** مواد ویسکوالاستیک مانند</span> Viton <span dir="rtl">دارای خاصیت ذاتی **«پسماند» (**</span>**Hysteresis<span dir="rtl">)</span>** <span dir="rtl">هستند؛ بدین معنا که منحنی سفتی در مسیر فشرده‌سازی (سفت کردن پیچ) با منحنی بازگشت (شل کردن پیچ) منطبق نیست. در نتیجه، اگر اپراتور پیچ را از یک عدد بالاتر به سمت پایین شل کند، ممکن است فرکانس متفاوتی نسبت به حالت سفت کردن به دست آید. علاوه بر این، ارتعاشات شدید و ضربه‌ای حین ماشین‌کاری سنگین می‌تواند موجب باز شدن تدریجی پیچ تنظیم و به هم خوردن کالیبراسیون ابزار شود.</span>
>
> <span dir="rtl">**روش اعتبارسنجی:** اندازه‌گیری حلقه پسماند فرکانسی در چرخه‌های مکرر بستن و باز کردن پیچ، تدوین دستورالعمل استاندارد تنظیم (همیشه تنظیم نهایی در جهت سفت کردن) و آزمون مکانیزم قفل‌کننده (</span>Locking Mechanism<span dir="rtl">) تحت ارتعاشات شدید.</span>

7.  <span dir="rtl">**<span class="mark">کیفیت سیگنال شتاب‌سنج در محل فلنج انتهایی:</span>** به منظور محافظت از تجهیزات الکترونیکی در برابر ضربه، براده‌های داغ و جریان پرفشار مایع خنک‌کننده، شتاب‌سنج روی **فلنج انتهایی میله** (نزدیک محل گیرداری در تارت) نصب می‌شود.</span>

> <span dir="rtl">**ریسک مهندسی:** در ارتعاشات خمشی یک تیر طره‌ای (</span>Cantilever<span dir="rtl">)، بیشترین جابه‌جایی و شتاب در نوک آزاد ابزار رخ می‌دهد و در مود خمشی اول یک تیر طره‌ای ایده‌آل، جابه‌جایی نزدیک تکیه‌گاه کم است؛ اما در ابزار واقعی، پاسخ شتاب‌سنج انتهایی به صلبیت تارت و شرایط گیرداری وابسته است و باید با سنسور مرجع مقایسه شود \[8\]. هنوز در محیط واقعی کارگاه آزمایش نشده است که آیا سیگنال دریافتی در فلنج انتهایی از نسبت سیگنال به نویز (</span>SNR<span dir="rtl">) کافی برای تفکیک دقیق قله فرکانس چتر خودبرانگیخته (</span>$`f_{c}`$<span dir="rtl">) از هارمونیک‌های دوران اسپیندل، ارتعاشات گیربکس و نویز ماشین‌آلات مجاور برخوردار است یا خیر.</span>
>
> <span dir="rtl">**روش اعتبارسنجی:** ثبت هم‌زمان سیگنال شتاب‌سنج انتهایی با یک شتاب‌سنج مرجع نصب‌شده در نزدیکی سر ابزار (در تست آزمایشگاهی) و ارزیابی دقت الگوریتم پردازش سیگنال و فیلترهای دیجیتال</span> FFT <span dir="rtl">در تفکیک فرکانس چتر.</span>

8.  **<span dir="rtl">ناهمسانگردی سختی گیرداری و بروز مودهای دوگانه متعامد (</span>Cross-Coupling<span dir="rtl">)</span>**

> <span dir="rtl">در ماشین‌های تراش صنعتی، سختی سازه‌ای تارت و ابزارگیر در راستای نیروی برشی اصلی (مماسی /</span> $`Y`$<span dir="rtl">) و راستای شعاعی (</span>$`X`$<span dir="rtl">) اغلب یکسان نیست \[2, 8\].</span>
>
> <span dir="rtl">**ریسک مهندسی:** تفاوت سختی در دو راستای عمود بر هم باعث می‌شود به جای یک فرکانس طبیعی منفرد، دو مود ارتعاشی با فرکانس‌های نزدیک به هم شکل بگیرد \[2, 8\]. از آنجا که جاذب طراحی‌شده در میراسا دارای یک فرکانس تنظیم‌شونده است، این ریسک وجود دارد که با مهار ارتعاش در یک راستا، انرژی لرزشی به مود متعامد منتقل شده و پدیده چتر در راستای عمود بر آن تشدید شود \[2, 8\].</span>
>
> <span dir="rtl">**روش اعتبارسنجی:** اجرای آزمون پاسخ فرکانسی (</span>FRF<span dir="rtl">) به صورت مجزا در دو راستای عمود بر هم (</span>$`X`$ <span dir="rtl">و</span> $`Y`$<span dir="rtl">) پس از نصب میله روی تارت یک ماشین تراش سنگین واقعی و بررسی پایداری هم‌زمان هر دو مود.</span>
>
> **<span dir="rtl">ماتریس خلاصه ریسک‌های فنی و برنامه اعتبارسنجی</span>**

| **<span dir="rtl">ردیف</span>** | **<span dir="rtl">فرض فنی آزمون‌نشده</span>** | **<span dir="rtl">سطح ریسک</span>** | **<span dir="rtl">روش آزمون و اعتبارسنجی (آزمایشگاهی و کارگاهی)</span>** |
|:---|:---|:---|:---|
| **<span dir="rtl">۱</span>** | <span dir="rtl">افزایش ۲٫۶ برابری سختی رینگ‌های لاستیکی</span> (Viton) <span dir="rtl">در کورس ۶ میلی‌متر</span> | **<span dir="rtl">بحرانی</span>** | <span dir="rtl">آزمایش فشار برای سنجش تغییر سختی لاستیک و تست ضربه</span> (FRF) <span dir="rtl">در گام‌های ۰٫۵ میلی‌متری پیچ</span> |
| **<span dir="rtl">۲</span>** | <span dir="rtl">حفظ استحکام و صلبیت خمشی بدنه ۸۰ میلی‌متری پس از ایجاد حفره داخلی</span> | **<span dir="rtl">بالا</span>** | <span dir="rtl">شبیه‌سازی نرم‌افزاری</span> (FEA) <span dir="rtl">و اندازه‌گیری میزان خمش بدنه توخالی در مقایسه با بدنه توپر</span> |
| **<span dir="rtl">۳</span>** | <span dir="rtl">کارایی هسته ۲٫۵ کیلوگرمی زمانی که خودِ قطعه کار منشأ لرزش است</span> | **<span dir="rtl">بالا</span>** | <span dir="rtl">شبیه‌سازی رفتار مشترک «ابزار و قطعه کار» و اجرای تست کارگاهی در هر دو حالت داخل‌تراشی و روتراشی</span> |
| **<span dir="rtl">۴</span>** | <span dir="rtl">انتخاب غلظت بهینه روغن سیلیکون</span> (PDMS) <span dir="rtl">برای جلوگیری از قفل شدن هسته</span> | **<span dir="rtl">بحرانی</span>** | <span dir="rtl">اجرای تست پاسخ فرکانسی</span> (FRF) <span dir="rtl">با سه غلظت مختلف روغن (۱٬۰۰۰، ۵٬۰۰۰ و ۱۰٬۰۰۰ سانتی‌استوکس) برای یافتن میرایی بهینه</span> |
| **<span dir="rtl">۵</span>** | <span dir="rtl">پایداری حرارتی، تغییر شکل ندادن لاستیک (خزش) و آب‌بندی در کار طولانی</span> | **<span dir="rtl">متوسط به بالا</span>** | <span dir="rtl">آزمون پیوسته ۸ ساعته روی شیکر</span> (Shaker) <span dir="rtl">برای پایش دما و رانش فرکانسی، همراه با چرخه‌های گرم و سرد شدن</span> (Thermal Cycling)<span dir="rtl">، چرخه‌های مکرر تغییر پیش‌بار، آزمون نشتی پس از ارتعاش و شوک، و بررسی تغییر خواص الاستومر در کارکرد طولانی‌مدت</span> |
| **<span dir="rtl">۶</span>** | <span dir="rtl">دقت و تکرارپذیری درجه پیچ و باز نشدن آن زیر لرزش شدید</span> | **<span dir="rtl">متوسط</span>** | <span dir="rtl">اندازه‌گیری فرکانس در چرخه‌های مکرر بستن و باز کردن پیچ و تست عملکرد قفل مکانیکی زیر ارتعاش</span> |
| **<span dir="rtl">۷</span>** | <span dir="rtl">وضوح کافی سیگنال شتاب‌سنج در محل نصب (فلنج انتهایی میله)</span> | **<span dir="rtl">بالا</span>** | <span dir="rtl">مقایسه هم‌زمان اطلاعات سنسور انتهایی با یک سنسور مرجع در نوک ابزار و بررسی دقت الگوریتم</span> FFT |
| **<span dir="rtl">۸</span>** | <span dir="rtl">عدم انتقال لرزش به جهت عمود (افقی و عمودی) هنگام گیرداری نامتقارن</span> | **<span dir="rtl">متوسط</span>** | <span dir="rtl">انجام تست پاسخ فرکانسی (</span>FRF<span dir="rtl">) در دو جهت عمود بر هم (</span>$`X`$ <span dir="rtl">و</span> $`Y`$<span dir="rtl">) روی ابزارگیر ماشین تراش سنگین</span> |

**<span dir="rtl">۳. فهرست مراجع</span>**

1.  Munoa, J., Beudaert, X., Dombovari, Z., Altintas, Y., Budak, E., Brecher, C., & Stepan, G. (2016). "Chatter suppression techniques in metal cutting." *CIRP Annals - Manufacturing Technology*, 65(2), 785–808.

Available at: <https://doi.org/10.1016/j.cirp.2016.06.004>

2.  Altintas, Y., & Weck, M. (2004). "Chatter stability of metal cutting and grinding." *CIRP Annals - Manufacturing Technology*, 53(2), 619–642.

Available at: <https://doi.org/10.1016/S0007-8506(07)60032-8>

3.  Sims, N. D. (2007). "Vibration absorbers for chatter suppression: A new analytical tuning methodology." *Journal of Sound and Vibration*, 301(3–5), 592–607.

Available at: <https://doi.org/10.1016/j.jsv.2006.10.020>

4.  Tewani, S. G., Rouch, K. E., & Walcott, B. L. (1995). "A study of cutting process stability of a boring bar with active dynamic absorber." *International Journal of Machine Tools and Manufacture*, 35(1), 91–108.

Available at: <https://doi.org/10.1016/0890-6955(95)80009-3>

5.  Rivin, E. I., & Kang, H. (1992). "Enhancement of dynamic stability of cantilever tooling structures." *International Journal of Machine Tools and Manufacture*, 32(4), 539–561.

Available at: <https://doi.org/10.1016/0890-6955(92)90044-H>

6.  Urbikain, G., Olvera, D., López de Lacalle, L. N., Beranoagirre, A., & Elías-Zuñiga, A. (2019). "Prediction methods and experimental techniques for chatter avoidance in turning systems: A review." *Applied Sciences*, 9(21), 4718. *(Open Access PDF)*

Available at: <https://doi.org/10.3390/app9214718>

7.  Quintana, G., & Ciurana, J. (2011). "Chatter in machining processes: A review." *International Journal of Machine Tools and Manufacture*, 51(5), 363–376.

Available at: <https://doi.org/10.1016/j.ijmachtools.2011.01.001>

8.  Altintas, Y. (2012). *Manufacturing Automation: Metal Cutting Mechanics, Machine Tool Vibrations, and CNC Design* (2nd ed.). Cambridge University Press.

ISBN: 978-1107001480

9.  Den Hartog, J. P. (1956). *Mechanical Vibrations* (4th ed.). McGraw-Hill (Dover Publications Reprint, 1985).

ISBN: 978-0486647852

10. Sandvik Coromant. *Silent Tools™ & Silent Tools™ Plus Application Guide and Technical Documentation*.

Available at: <https://www.sandvik.coromant.com>

11. Seco Tools. *Steadyline® Vibration Damping Turning and Boring Bars – Product Catalog & Technical Specifications*.

Available at: <https://www.secotools.com>

12. ISCAR Metalworking. *Whisperline Anti-Vibration Boring Bars and Modular Heads – Technical Guide*.

Available at: <https://www.iscar.com>

13. BIG DAISHOWA. *Smart Damper Anti-Vibration Boring Systems – Technical Catalog*.

Available at: <https://www.bigdaishowa.com>

14. MAQ AB. *Self-Tuning Mass Damper (STMD™) Technology – Technical Overview and FAQ*.

Available at: <https://maqab.com>

15. ASTM International. *ASTM B777: Standard Specification for Tungsten Base, High-Density Metal*. West Conshohocken, PA: ASTM International.
