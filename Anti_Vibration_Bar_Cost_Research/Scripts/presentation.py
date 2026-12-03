"""Source register, procurement drafts, published workbooks and reports."""
from cost_calculations import *
from urllib.parse import urlsplit
from collections import defaultdict,Counter
from openpyxl.utils.cell import coordinate_to_tuple
import xlsxwriter

SECTIONS=['پژوهش فنی','رقبا','قطعات مکانیکی','مواد خام','آلیاژ سنگین تنگستن','الاستومر','روغن سیلیکون','بلبرینگ و تنظیم','الکترونیک','تأمین‌کنندگان ایران','تأمین‌کنندگان بین‌المللی','خدمات ساخت','هزینه توسعه','تجهیزات آزمون','تعرفه آزمایشگاه','دستمزد','واردات و لجستیک','ارز','پتنت','استاندارد']
CATS=[
[1,2,3,5],[6,7,8,9,10,11,12,13,14,15,16,17,68,75,79],[89,90],[18,19,20,21,22],[23,24,25,26,27,74,77,82],[42,48],[41,43,44,45],[46,47],[49,50,51,52,53,54,55,72,81,85,86,87,88],[64,84],[91],[28,29,30,31,33,34,65,66,67,78,83],[32],[56,57,69,70,73],[35,36,37,58],[38,39,40,71],[59],[61,62,63,76],[4],[60,80]]
REJECT={24,25,26,43,47,53,63,66,71,74,78,83,89}
PRICE={16:(22798.38,'USD/ea'),17:(3499.99,'USD/ea'),18:(211000,'تومان/kg'),21:(275.55,'USD/12 in'),24:(55,'USD/kg؛ کف آگهی'),25:(48,'USD/kg؛ کف آگهی'),26:(61,'USD/kg؛ 5–29 kg'),30:(157.07,'USD/h'),31:(171,'USD/h'),32:(114,'USD/h'),33:(775000,'تومان/h؛ کف بازه'),35:(7050000,'IRR/نمونه'),38:(50.05,'USD/h'),39:(28.65,'USD/h'),45:(139,'USD/250 mL'),46:(183000,'تومان/ea'),49:(288800,'تومان/ea'),50:(349800,'تومان/ea'),54:(44.97,'USD؛ قیمت شروع IC'),55:(17.5,'USD/ea'),57:(180,'USD/30 days'),58:(100,'USD/h تاریخی'),61:(299700,'تومان/USD فروش'),62:(297000,'تومان/USD میانگین'),63:(296000,'تومان/USD تاریخی'),76:(1.0856,'USD/EUR'),77:(840,'CNY/kg؛ خوراک'),81:(260,'USD؛ شروع سری'),85:(1736400,'تومان/ea'),86:(1300000,'تومان/ea'),87:(498400,'تومان/ea'),88:(24.95,'USD/ea'),89:(8000000,'تومان؛ بسته نامشخص'),90:(23.06,'USD/ea؛ MOQ 10')}
TITLES={1:'Automatically tuned boring bar system',2:'Parametric design of boring bars with adaptive tuned mass dampers',3:'Damping oil visco-elastic characterisation and modelling framework in high-frequency tuned mass dampers for boring bar applications',11:'KM63TSD40TTB20 / 3768935',22:'MSP Metals 4140/4142, 3.5 × 36 in',36:'خدمات آنالیز و تست مودال ارتعاشات مدرس',37:'آزمایشگاه تست و کالیبراسیون ارتعاشات آریا فرتاک',51:'ماژول ADXL345 دانشجاشاپ',52:'DigiKey Wilcoxon 786A',53:'کاتالوگ 786A؛ تغییر مسیر',70:'Vibration Characteristics Analysis of Boring Bar with Tunable Dynamic Vibration Absorber',91:'Haas ST-30L – Compare Machines'}
def load_sources():
    root=ROOT/'Research'/'Research_Log'
    idx=sum((json.loads((root/name).read_text(encoding='utf-8')) for name in ('index.json','index2.json','index3.json','index4.json')),[])
    notes=sum(((root/name).read_text(encoding='utf-8').strip().splitlines() for name in ('evidence.txt','evidence_extra.txt')),[])
    assert len(idx)==len(notes)
    out=[]
    for n,(v,note) in enumerate(zip(idx,notes),1):
        cat=next((SECTIONS[j] for j,group in enumerate(CATS) if n in group),{92:SECTIONS[14],93:SECTIONS[11],94:SECTIONS[11],95:SECTIONS[4],96:SECTIONS[13],97:SECTIONS[13],98:SECTIONS[13],99:SECTIONS[8],100:SECTIONS[13]}.get(n,''))
        ok=v['opened'] and n not in REJECT
        state='پذیرفته برای شاهد شرح‌داده‌شده' if ok else ('رد برای قیمت/کاربرد' if v['opened'] else 'متن مستقیم در دسترس نبود')
        cc='ایران' if n in [18,19,20,28,29,33,34,35,36,37,40,43,44,46,47,48,49,50,51,61,62,63,64,71,78,83,84,85,86,87,89] else ('آمریکا' if n in [5,11,16,17,21,22,23,30,31,32,38,39,45,52,54,55,56,57,58,59,68,69,72,73,74,75,81,82,88,90,91] else ('چین' if n in [24,25,26,27,67,77] else ('کانادا' if n==66 else 'بین‌المللی / مطابق سند')))
        cc={92:'ایران',93:'ایران',94:'آمریکا',95:'آمریکا',97:'ایران',98:'ایران',99:'ایران',100:'آمریکا'}.get(n,cc)
        price,cur=PRICE.get(n,{92:(1150,'مقیاس پول نامعلوم / h'),93:(12950000000,'IRR/دستگاه'),94:(25990,'USD/دستگاه'),96:(529.95,'USD/چکش'),97:(28400000,'تومان/دستگاه'),99:(158400,'تومان/عدد'),100:(99.95,'USD/دستگاه')}.get(n,(None,'—')))
        if n==98:v['title']='دورودکو؛ منابع تغذیه آزمایشگاهی'
        pub={6:'2024',30:'2024-11-01',35:'۱۴۰۵',38:'May 2025؛ دوره آمار',58:'FY23/24',61:'۱۴۰۵/۰۹/۱۲ ۰۲:۱۰',62:'۱۴۰۵/۰۹/۱۲ ۰۱:۵۷',63:'2026-12-01',76:'2026-12-02',77:'2026-12-01'}.get(n,'در استخراج ثبت نشد')
        out.append(dict(id=v['id'],title=TITLES.get(n,v['title']),organization=urlsplit(v['url']).netloc,url=v['url'],country=cc,section=cat,publication=pub,access='2026-12-03',opened=v['opened'],status=state,accepted=ok,price=price,currency=cur,evidence=note))
    return out

SRCS=load_sources()
def source_url(n):return SRCS[n-1]['url']
COMP=[
('Sandvik Coromant','Sandviken، سوئد','Trondheim، نروژ؛ SKU منشأ NO','Silent Tools 570-3C 60 808-40','Ø60؛ طول کل 808 mm؛ طول مفید حدود 568 mm طبق 5764525','خانواده تا 14D؛ وابسته به ساختمان بار','جرم میراگر داخلی؛ پایش در Silent Tools Plus؛ جزئیات تنظیم هر SKU جداگانه','SRC-006,007,008,075,079'),
('Seco Tools','سوئد؛ Fagersta در اطلاعیه','سایت ساخت این SKU نامعلوم','Steadyline، GL50 / BA','Ø60/80 و Ø100 با 10D','6D/8D/10D در خانواده؛ مدل دقیق انتخاب شود','جرم میراگر نزدیک ناحیه برش؛ راهکار آماده نصب؛ جنس داخلی تأیید نشده','SRC-009,010'),
('Kennametal','آمریکا؛ محل دقیق دفتر در این بررسی تأیید نشد','نامعلوم','KM4X63 Tunable Bars','کاتالوگ سری KM4X63؛ SKU دقیق استعلام','تابع مدل','رده قابل تنظیم تجاری؛ شاهد علیه ادعای انحصار تنظیم؛ جنس جرم نامعلوم','SRC-011,068'),
('ISCAR','اسرائیل؛ مقر دقیق استعلام','نامعلوم','WHISPERLINE','نمونه Ø60؛ طول باقی‌مانده پس از کوتاه‌کردن با طول کل متفاوت است','7D / 10D','راهنمای نصب و کوتاه‌کردن؛ ترکیب جرم و پیش‌بار مستقل تأیید نشده','SRC-012'),
('BIG DAISHOWA','ژاپن؛ مقر دقیق استعلام','نامعلوم','EWN/EWD Smart Damper','سر بورینگ دورانی، ابعاد طبق انتخاب کاتالوگ','استعلام','میراگر یکپارچه نزدیک لبه؛ شرایط کاربرد با بار ثابت تراش تفاوت دارد','SRC-013'),
('Mitsubishi Materials','ژاپن؛ مقر دقیق استعلام','نامعلوم','Dimple Bar','بدنه سبک؛ گزینه کاربیدی','فولاد 3–5D؛ کاربید 3–8D در خانواده','کاهش جرم سر و شفت صلب؛ وجود جرم داخلی برای این رده ثابت نشده','SRC-014'),
('Walter','آلمان؛ مقر دقیق استعلام','نامعلوم','Accure·tec A3000/A3001','راهنمای نصب و بستن، مدل دقیق استعلام','تابع مدل','میراگر آماده نصب؛ کنترل یا حسگر برای SKU بررسی‌شده تأیید نشده','SRC-015')]
RFQ=[
('WHA و برش خام','MAT-002','جرم نهایی Ø40×132 mm و خام Ø42×140 به‌عنوان مرجع مالی؛ 95W–3.5Ni–1.5Fe، چگالی هدف 18 g/cm³.','قیمت بر کیلو، سیلندر خام و سیلندر نهایی را جدا کنید. هزینه گواهی، برش، MOQ و تحویل را مشخص کنید.','Quote certified bar stock, cut blank and finished cylinder separately. State composition, density, traceability, loss allowance, MOQ and lead time.',23,'mts@tungsten.com؛ برای بازار آمریکا','بحرانی','برش و عیار تأیید نشده؛ عرضه داخلی ایران نامعلوم'),
('بدنه و سوراخ بلند','MFG-003/004','بدنه ۸۰×۹۶۰؛ محفظه جلویی Ø48×190 و گذرگاه پشتی Ø12؛ نقشه پله و هم‌محوری بعد از بازبینی.','ظرفیت طول و قطر، تلرانس انحراف، کف حفره، حداقل شارژ و عملیات ثانویه را قیمت دهید.','Quote the long body and stepped cavity with separate setup, pilot bore, finish bore and inspection. Specify reachable straightness and minimum lot charge.',28,'فرم عمومی کارگاه؛ دامنه قطر در دو صفحه اختلاف دارد','بحرانی','مستقیمی و ماشین مناسب نامعلوم'),
('سنگ داخل و خارج، تنش‌زدایی و عملیات حرارتی','MFG-005/007/010','فولاد 4140 یا 42CrMo4 با گواهی؛ گزینه پیش‌سخت یا عملیات پس از خشن‌تراشی.','هزینه دو مسیر مجزا، حداقل بچ، تاب پس از عملیات و گزارش سختی را اعلام کنید.','Quote prehardened and rough-machine/heat-treat/grind routes as alternatives. Include distortion allowance, finish inspection and minimum furnace charge.',34,'فرم عمومی پارس صنعت؛ تخصص سنگ و کوره باید تأیید شود','زیاد','نرخ تخصصی مستقل از نرخ تراش'),
('فنرهای FKM و آب‌بند','MECH-006/007/016','حلقه مرجع OD47، ID13 و ضخامت ۱۰ mm؛ روغن PDMS و نمونه کولانت برای تست.','کامپاند، سختی Shore A، منحنی سختی دینامیکی و اتلاف در برابر دما و پیش‌بار، قالب و هزینه نمونه را تفکیک کنید.','Quote the two suspension rings and static seals separately. State compound, hardness, dynamic modulus data, compression set, tooling and sample prices.',48,'صفحه ثامن تجارت؛ توان قالب اختصاصی استعلام','زیاد','قیمت فنر سفارشی منتشر نشده'),
('روغن و آب‌بندی','MAT-003','PDMS اولیه 10,000 cSt در 25°C و یک گرید مقایسه‌ای؛ بسته ۲۵۰ mL و یک لیتر.','قیمت و بچ، نمودار دما، ضریب انبساط، حجم واقعی بسته و COA را اعلام کنید.','Quote both pack sizes with viscosity tolerance, temperature curve, expansion coefficient, batch certificate and available sample.',44,'صفحه فروش روانکار ماهان','متوسط','قیمت داخلی گرید/بسته باز است'),
('شتاب‌سنج، کابل و مرجع','ELEC-005/006','MEMS نمونه مهندسی و IEPE صنعتی؛ نوع نصب، شتاب کامل، نویز و پهنای‌باند تحت نصب باید مشخص شوند.','قیمت حسگر، کابل، منبع جریان و کالیبراسیون را جدا کنید. محدوده تخت پاسخ و حفاظت در روغن را اعلام کنید.','Quote sensor, shielded cable, excitation and traceable calibration individually. Include flat response band, noise, range, coolant compatibility and cable retention.',81,'sales@instrumart.com؛ صرفاً مرجع بازار آمریکا','زیاد','قیمت شروع سری جای SKU نهایی را نمی‌گیرد'),
('ساخت و مونتاژ PCB','ELEC-007 تا ELEC-019','برد پردازش، AFE، ADC، نمایشگر، اتصال صنعتی؛ ۱، ۵، ۵۰ و ۵۰۰ عدد.','BOM و تهیه قطعه، PCB، شابلون، مونتاژ، تست و پروگرام را جدا کنید؛ مالکیت فیکسچر و MOQ چیست؟','Separate component sourcing, bare board, stencil, placement, programming and functional test. State tooling ownership and alternate component policy.',67,'سازنده PCBA مرجع؛ تولیدکننده داخلی منتخب هنوز تعیین نشده','زیاد','Gerber، BOM و تست‌فیکسچر نهایی نشده'),
('تست مودال و برش شاهد','TEST-001/007/008','ابزار ثابت بسته در گیره؛ FRF نوک و عقب در دو جهت، شاهد صلب، سه اورهنگ و ثبت دما.','نرخ ساعتی اپراتور، ابزار، ماشین و تحلیل را جدا کنید. تحویل سیگنال خام، کالیبراسیون نیرو و زمان ماشین برش را تأیید کنید.','Quote instrumented impact testing and machining trials separately. Include raw force/response records, FRFs, calibration records, operator hours and spindle time.',36,'سرنخ ارتعاشات مدرس؛ تماس و تعرفه تأیید نشده','بحرانی','تعرفه مودال ایران و دسترسی شیراز باز است'),
('فولاد خام و کسر پرت','MAT-001','میلگرد ۱.۷۲۲۵ قطرهای ۷۰، ۹۰ و ۱۱۰؛ برش‌های مرجع ۶۱۸، ۹۷۸ و ۱۴۱۸ mm.','قیمت برش، شاخه کامل، گواهی ذوب، قیمت خالص کیلو و هزینه ارسال تا شیراز را بنویسید.','Quote certified cut lengths and full bars. Separate cutting and delivery charges and specify ownership of the remnant.',18,'فرم پیش‌فاکتور بنیان فولاد داریا','زیاد','قیمت قطر ۹۰ پرچم بررسی دارد'),
('تجهیزات و خدمات آزمایشگاه','EQP-005 تا EQP-013','چکش نیرو، دو کانال IEPE، شتاب‌سنج کالیبره، فیکسچر، CMM، محفظه دما و شیکر.','خرید، اجاره ۳۰روزه و دسترسی دانشگاهی را جداگانه قیمت دهید. شرایط بیمه و مسئولیت خرابی چیست؟','Quote purchase, monthly rental and supervised laboratory access separately. Include calibration, accessories, deposit, insurance and return freight.',57,'The Modal Shop؛ مسیر ایران تأیید نشده','زیاد','خرید تجهیز کامل در جمع پایه نیست'),
('کرایه، ترخیص و مالیات','LOG-001','کشور مبدأ، کد کالا، ارزش و وزن محموله و مقصد تحویل باید در پیش‌فاکتور مشخص باشد.','فقط در صورت مجاز بودن معامله، کرایه و بیمه و حقوق ورودی و مالیات قابل بازیافت و کارمزد را تفکیک کنید.','For a legally eligible transaction only, itemize insured freight, duties, recoverable taxes, broker fees, validity and the named delivery place.',59,'کارگزار محلی هنوز انتخاب نشده؛ لینک فقط مرجع مقررات','بحرانی','مجاز بودن، HS، عوارض و حداقل هزینه قطعی نامعلوم')]
TECH=[
('تصمیم تیم','بار ثابت تراش با جرم W–Ni–Fe، تعلیق الاستومری، روغن، تنظیم دستی و حسگر راهنما؛ نصب عقب و بازار شفت‌های بزرگ پیشنهاد تیم است.'),
('فرض هزینه‌یابی','هندسه ۶۰/۸۰/۱۰۰، گیره 4D، شکل محفظه، راه انتقال پیش‌بار و مراحل توسعه انتخاب این پژوهش‌اند. بازکردن حفره از سمت سر جداشونده برای برآورد ساخت فرض شده است.'),
('نتیجه فنی','کنترل در زمان کار با محرک یا حلقه بازخورد در طرح تعریف نشده است. طبقه‌بندی مناسب «جاذب غیرفعال قابل تنظیم با راهنمای حسگر» است. تنظیم مکانیکی سابقه پتنت و نمونه تجاری دارد. SRC-004,068'),
('اثر فرایند برش','در چتر بازتولیدی، رد سطح دور پیشین ضخامت براده دور بعدی را تغییر می‌دهد. FRF در جهت نیرو، سرعت اسپیندل و ضرایب برش در مرز پایداری اثر دارند. قله FFT به‌تنهایی تنظیم بهینه را تعیین نمی‌کند. SRC-005'),
('معیار تنظیم','FRF نوک ابزار گیره‌شده و قسمت حقیقی پذیرندگی را در کنار عمق برش پایدار روی نمودار SLD بسنجید. معیار پذیرش پیشنهادی: تکرار بهبود عمق پایدار و زبری نسبت به شاهد در شرایط یکسان. SRC-001,002,005'),
('دامنه قابل آزمون','فرکانس با ریشه سختی دینامیکی تغییر می‌کند. افزایش ۲۰٪ فرکانس به ۴۴٪ افزایش k نیاز دارد. تغییر پیش‌بار می‌تواند هر دو بخش ذخیره و اتلاف را عوض کند. درصد تنظیم واقعی این قطعه هنوز اندازه‌گیری نشده است.'),
('آزمون الاستومر','در یک ماتریس پیشنهادی سه پیش‌بار، سه دما و دو دامنه تحریک، حلقه بارگذاری و برگشت ثبت شود. تغییر شکل ماندگار و پیری با تکرار بعد از ماندن در روغن و کولانت کنترل شود. کالیبراسیون ابتدا روی کوپن، سپس مجموعه. SRC-042'),
('روغن و اتساع','گرانروی اسمی بر حسب cSt در دمای مرجع است. افزایش دما، شکاف، حباب و پاسخ فرکانسی می‌توانند میرایی را تغییر دهند. فضای انبساط و روش پرکردن باید با اندازه‌گیری فشار، نشتی و عملکرد گرم تعیین شود. ۸۸٪ صرفاً ورودی حجمی است. SRC-003,041,045'),
('اندازه‌گیری','گیره می‌تواند نزدیک گره مود باشد. یک حسگر مرجع سبک نزدیک نوک و چکش ابزاردار برای FRF لازم است. اشباع و کف نویز را کنترل و همدوسی و تکرار ضربه را ثبت کنید. فرکانس نمونه‌برداری بالاتر از دو برابر باند مفید به‌همراه فیلتر ضدعلیاس انتخاب شود.'),
('زنجیره الکترونیک','POC با ADXL345 دیجیتال فقط برای مودهای درون باند و محیط خشک است. ADXL1002 آنالوگ به ADC و فیلتر نیاز دارد. IEPE صنعتی به تغذیه جریان ثابت، نصب صلب و کابل نیاز دارد. ADC هم‌زمان مرجع برای آزمون نیرو/پاسخ مستقل است. SRC-054,055,072,073,081'),
('مود قطعه','میراگر داخل بار ممکن است روی مود غالب شفت اثر اندکی بگذارد. FRF ابزار و قطعه و شکل مود حین تغییر محل برش را جدا ثبت کنید. نمونه اول با مود غالب ابزار، سپس کاربرد شفت ضعیف ارزیابی شود.'),
('استحکام','برای حفره با نسبت قطر ۰٫۶، ممان دوم حدود ۸۷٪ مقطع توپر می‌ماند. افت ۱۳٪ موضعی است. تمرکز تنش رزوه، شیار، محل حفره و بستن گیره در این شاخص نیامده؛ تأیید خستگی و FEA لازم است.'),
('استاندارد و دامنه','ISO 16063-21 برای مقایسه کالیبراسیون، IEC 60529 برای درجه محفظه. کنترل جنس با گواهی ذوب و WHA با گواهی ترکیب، اندازه‌ها با نقشه مصوب و آزمون مرجع کنترل شود. هزینه گواهی اجباری وابسته به بازار و قرارداد است. SRC-060,080'),
('تدارک مرحله‌ای','ابتدا فولاد برش‌خورده، یک جرم گواهی‌دار، دو سری حلقه و دسترسی به FRF تهیه شود. خرید حسگر صنعتی و فیکسچر سری پس از پاسخ مثبت آزمون پیش‌بار. خرید شیکر و خط اختصاصی پس از پایلوت و تعهد مشتری.'),
('ارزش پیشنهادی قابل آزمایش','نقطه تمایز قابل بررسی، راهنمای قابل اعتماد برای اپراتور و خدمات محلی است. اجرای پایلوت مشتری باید کاهش ضایعات، زمان تنظیم، عمر اینسرت و خسارت توقف را در برابر شاهد ثبت کند. تقاضا و آمادگی پرداخت هنوز اندازه‌گیری نشده‌اند.')]

def enrich(m,other):
    m.header(3,'شرکت|مقر / خاستگاه|محل ساخت|خانواده و مدل|ابعاد نمونه|اورهنگ|سازوکار و شواهد|منبع')
    for j,x in enumerate(COMP,5):m.row(3,j,x)
    m.header(22,'ریسک|احتمال کیفی|اثر|فاز|مواجهه مالی|اقدام کاهنده|محل هزینه')
    for j,x in enumerate(read_csv('risk.csv'),5):m.row(22,j,[*x.values(),'هزینه آزمون/بازطراحی در برگ‌های ۱۰ و ۱۳؛ زیان باقیمانده استعلام'])
    m.header(24,'شاخص؛ USD مبنا|ایران|آمریکا|تفاوت آمریکا منهای ایران|سهم تفاوت از آمریکا|تعریف')
    def compare(j,label,s,cell,note):
        v=['='+ref(s,cell),other.value(s,cell)]
        if m.market!='Iran':v.reverse()
        m.row(24,j,[label,*v,f'=C{j}-B{j}',f'=D{j}/C{j}',note])
    for j in range(5,19):compare(j,m.cells[0]['A'+str(j)],0,'C'+str(j),'بازار همین فایل پویا؛ بازار دیگر تصویر هم‌زمان نسخه انتشار')
    for n,q in enumerate([1,3,5,10,50,100,500,1000],19):
        compare(n,'۸۰ mm، تیراژ '+str(q),19,'Q'+str(m.idx[1,q,1,'IND']),'هزینه یک واحد؛ بدون استهلاک توسعه')
    m.header(25,'منبع|تأمین‌کننده|بازار|عدد استخراجی|واحد / ارز|استفاده و محدودیت|پیوند')
    for j,s in enumerate([s for s in SRCS if s['price'] is not None],5):
        m.row(25,j,[s['id'],s['organization'],s['country'],s['price'],s['currency'],s['evidence'],s['url']])
    for ids,num,src,method in [('MAT-001',7,'018 019 020 021','وزن خام × نرخ؛ اندازه و برش و گواهی استعلام'),('MAT-002',7,'023 024 025 026 076 077','قیمت اعلامی فله رد شد؛ خوراک × سهم W × ضریب تبدیل؛ گواهی و برش استعلام'),('MAT-003',7,'041 044 045','حجم مصرف × نرخ گرید؛ خرید بسته در گردش نقدی'),('MAT-004',7,'018 021','جایگزین، ضریب مفروض بدون جمع همزمان'),('LOG-001',14,'059','هزینه‌های فرعی فرضی بر ارزش خرید/CIF؛ مسیر قانونی و عوارض تأیید نشده'),('FX-001',2,'061 062 063 076','فروش آزاد و نرخ متقاطع، ریال تقسیم بر ۱۰'),('CMP-001',23,'016 017 075','نو/لیست/کارکرده جدا؛ مقایسه بازار')]:m.mapping.append((ids,num,src,method))
    m.header(27,'شناسه قلم|برگ|شناسه شواهد|کاربرد و روش|وضعیت')
    srcmap=defaultdict(list)
    for j,(ident,num,ss,method) in enumerate(m.mapping,5):
        m.row(27,j,[ident,NAMES[num],codes(ss),method,'ساعت‌ها و ضرایب، برآورد طراحی‌اند'])
        for n in ss.split():srcmap[int(n)].append(ident)
    m.header(26,'شناسه|ناشر / میزبان|عنوان صفحه|نشانی مستقیم|کشور یا بازار|نوع پژوهش|تاریخ انتشار/داده|روز بررسی|وضعیت شاهد|عدد مشاهده|واحد|داده یا دلیل رد|شناسه هزینه‌های مرتبط')
    for n,s in enumerate(SRCS,1):
        m.row(26,4+n,[s['id'],s['organization'],s['title'],s['url'],s['country'],s['section'],s['publication'],s['access'],s['status'],s['price'],s['currency'],s['evidence'],', '.join(srcmap[n]) or 'مرجع زمینه، مقایسه یا رد'])
    m.header(28,'موضوع استعلام|شناسه هزینه|مشخصه اولیه|پرسش کلیدی|صفحه عمومی|تماس / محدودیت|اولویت|علت بازبودن|برآورد موقت')
    for j,(n,ident,sp,fa,en,src,contact,pri,reason) in enumerate(RFQ,5):m.row(28,j,[n,ident,sp,fa,source_url(src),contact,pri,reason,'دامنه در ردیف شناسه مرتبط؛ موارد فاقد مبنا جدا از جمع'])
    m.header(29,'موضوع|روش، فرض و مبنای تصمیم')
    method=[
    ('کار با مدل','ستون‌های کم، مبنا و زیاد مستقل‌اند. ورودی‌های آبی را در نسخه‌ای از فایل تغییر دهید. نرخ ارز و پارامترها در برگ‌های ۰۱ و ۰۲، هندسه در ۰۴، نرخ و مقدار قطعات در ۰۵ و ۰۶ و زمان در ۰۸ و ۰۹ قرار دارد.'),
    ('اعتبار ارقام','عدد منبع یعنی داده‌ای که از صفحه خوانده شده است. ارقام C قیاس یا هندسه × نرخ بازارند. اقلام D نیازمند RFQ هستند. در این نسخه هیچ بسته کامل ساخت درجه A ندارد.'),
    ('هندسه','V=πD²L/4. چگالی kg/m³، ابعاد mm؛ برای جرم، حجم mm³ بر ۱۰^۹ تقسیم می‌شود. حجم خالص روغن پس از کسر جرم، حلقه و راهنماها محاسبه شده است.'),
    ('جاذب','f=(1/2π)√(k/m)، ζ=c/(2√km). k و c صرفاً مثال پارامتری‌اند. تغییر ۲۰٪ فرکانس به ۴۴٪ افزایش k در جرم ثابت نیاز دارد.'),
    ('بچ و نرخ‌ها','شروع معادل = تیراژ سالم/(۱−ضایعات). الکترونیک پس از پذیرش بدنه نصب می‌شود. ستاپ در هر نوبت از نو محاسبه و بر تیراژ تقسیم می‌شود. زمان اپراتور ماشین در نرخ پیمانکار است.'),
    ('سفارش و موجودی','فولاد برش‌خورده و تنگستن خام سفارشی فرض شده است. خرید کامل بسته روغن و MOQ هدف در وجه تأمین منعکس شده؛ مازاد موجودی در هزینه اقتصادی مصرف وارد نمی‌شود. مدل کسری ضایعات انتظاری است.'),
    ('هزینه حاشیه‌ای','تفاوت کل هزینه بچ Q+1 و Q؛ ردیف‌های افزوده یک واحد در نیمه دوم برگ ۱۹ قابل فیلتر هستند. تغییر مرز ستاپ می‌تواند جهش ایجاد کند.'),
    ('پوشش هزینه','مبنا کارگاه پیمانکار و دسترسی اجاره‌ای/آزمایشگاهی است. نرخ‌های فرضی قطعات خرد با ساعت معادل کارگاه یا بودجه اولیه خرید نشان داده شده‌اند. جمع نتیجه مشروط به قیمت و دسترسی است.'),
    ('سرمایه و مالیات','سرمایه خط کامل، ملک و دستگاه بزرگ جدا از توسعه پایه است. مالیات غیرقابل بازیافت مؤثر و عوارض فقط سناریو است. سود مشمول مالیات، VAT قابل استرداد، بهره تأمین مالی و خسارت مشتری در جمع نیست.'),
    ('آزمون و سرمایه‌گذاری','سه مسیر متقابل: خدمت بیرونی با تجهیزات (مبنا)؛ خرید ابزار مرجع با اپراتور و کالیبراسیون جدا؛ دسترسی دانشگاهی با تعرفه/زمان فرصت. توافق‌نامه دسترسی دانشگاهی هنوز موجود نیست.'),
    ('هزینه کارگاه موجود','اعداد A و B در برگ ۲۰ مربوط به ساخت بدنه و خرید قطعات است. سهم نقدی داخلی شامل انرژی، اپراتور و نگهداری فرض شده؛ سهم اقتصادی اضافه برای استهلاک و اشغال ظرفیت است.'),
    ('ارزهای ورودی','قیمت ایران به تومان مگر ذکر صریح ریال. خریدهای ارزی با تغییر دلار ثابت می‌مانند. اندازه و محل تحویل اقلام وارداتی باید پیش از خرید تأیید شود.'),
    ('فرض مواد جایگزین','فولاد 4340 و هسته فولادی فقط برای حساسیت؛ W–Ni–Cu می‌تواند چگالی مشابه با خواص مغناطیسی و ماشینکاری متفاوت داشته باشد. انتخاب جایگزین به FRF، چگالی، دوام و بودجه جدید نیاز دارد.'),
    ('تأمین برق','تغذیه کم‌ولتاژ کابلی و بار ثابت فرض شده است. باتری، BMS، شارژر، USB و آزمون شارژ برای گزینه مستقل لازم‌اند و در پایه جمع نشده‌اند.'),
    ('پوشش بازار','قیمت تحویل از هیچ فروشنده تأیید نشده است. سه قیمت مستقیم همسان برای همه ردیف‌ها میسر نبود. ناموجود یا فقط استعلام در رجیستر ثبت شده است.'),
    ('بازار معیار','مقر Sandvik Coromant در سوئد و محل شناخته‌شده تولید Silent Tools در نروژ است. آمریکا به‌خاطر داده‌های BLS و تعرفه صنعتی ایلینوی و CMU برای ساخت فرضی انتخاب شد.')]
    for j,x in enumerate(method+TECH,5):m.row(29,j,x)
    m.header(30,'موضوع|یافته و تصمیم')
    for j,x in enumerate(TECH,5):m.row(30,j,x)
    return srcmap

LABELS=['داشبورد تصمیم سرمایه‌گذاری','فرض‌های مهندسی و مالی','نرخ‌های تبدیل ارز','فناوری و دامنه رقبا','هندسه و جرم سه پیکربندی','صورت مواد مکانیکی','صورت مواد الکترونیکی','نرخ مواد اولیه','مسیر ساخت و زمان ماشین','مونتاژ و کنترل خروجی','ساعت و هزینه توسعه','نسخه‌های نمونه اولیه','تجهیز و دسترسی به آزمون','برنامه آزمون و اعتبارسنجی','لایه‌های هزینه تأمین','سربار و هزینه‌های جانبی','فاز ۱  |  اثبات مفهوم','فاز ۲  |  نمونه و اعتبارسنجی','فاز ۳  |  پایلوت و بازار','اقتصاد بچ و تولید','هزینه واحد و روش ساخت','حساسیت هزینه و هندسه','ریسک و اقدام کاهنده','قیمت رقبا و سناریوی فروش','مقایسه ایران و آمریکا','مقایسه شواهد قیمت','دفتر منابع پژوهش','ردیابی بهای هر قلم','اقلام باز برای استعلام','روش محاسبه و مرز هزینه','یافته‌های فنی و توصیه خرید']
def export(m):
    destination=OUT/('Anti_Vibration_Bar_'+('Iran' if m.market=='Iran' else 'International')+'_Cost_Analysis.xlsx')
    wb=xlsxwriter.Workbook(destination,{'strings_to_urls':False})
    wb.set_properties({'title':'برآورد هزینه میله تراش قابل تنظیم','author':'پژوهش هزینه ساخت','comments':'Planning scenarios, 2026-12-03'})
    css={'font_name':'Tahoma','font_size':10,'valign':'vcenter','reading_order':2}
    formats={}
    def fmt(kind='text',num=None):
        key=(kind,num)
        if key not in formats:
            d=dict(css);d.update({'font_color':'#183746','text_wrap':kind in ('text','note','link')})
            if kind=='input':d.update(font_color='#155CA2',bg_color='#EAF4FD')
            if kind=='formula':d.update(font_color='#13554D',bg_color='#F4FAF8')
            if kind=='market':d.update(font_color='#794200',bg_color='#FFF2CB')
            if kind=='head':d.update(bold=True,font_color='white',bg_color='#116A68',text_wrap=True)
            if kind=='title':d.update(font_size=17,bold=True,font_color='white',bg_color='#123A4B',align='right')
            if kind=='sub':d.update(font_size=10,font_color='#E4F4EE',bg_color='#245A69',align='right')
            if kind=='link':d.update(font_color='#155CA2',underline=True)
            if num:d['num_format']=num
            formats[key]=wb.add_format(d)
        return formats[key]
    money='"$"#,##0.00;[Red]("$"#,##0.00);"$"0.00'
    percent='0.0%'
    wslist=[]
    for si,name in enumerate(NAMES):
        sh=wb.add_worksheet(name);wslist.append(sh);sh.right_to_left();sh.hide_gridlines(2);sh.freeze_panes(4,1)
        sh.set_zoom(85 if si not in (0,29,30) else 95)
        count=len(m.head[si]);last=max(coordinate_to_tuple(cell)[0] for cell in m.cells[si])
        mrk='ایران' if m.market=='Iran' else 'ایالات متحده آمریکا'
        sh.merge_range(0,0,0,max(1,count-1),LABELS[si]+'     |     '+mrk,fmt('title'))
        subtitle='پژوهش ۱۲ آذر ۱۴۰۵  •  USD  |  آبی: ورودی   •   سبز: فرمول   •   کهربایی: داده منبع   |  اقلام باز در برگ ۲۸'
        if si==0:subtitle='برآورد مشروط به استعلام   |   ۱۲ آذر ۱۴۰۵   |   ارقام به دلار آمریکا   |   فازهای ۱ و ۲ با کارگاه پیمانکار و آزمایشگاه بیرونی'
        sh.merge_range(1,0,1,max(1,count-1),subtitle,fmt('sub'));sh.set_row(0,38);sh.set_row(1,29);sh.set_row(2,6);sh.set_row(3,40)
        widths=[]
        for k,label in enumerate(m.head[si],1):
            vals=[v for addr,v in m.cells[si].items() if coordinate_to_tuple(addr)[1]==k and coordinate_to_tuple(addr)[0]>=5 and isinstance(v,str) and not v.startswith(('=','http'))]
            mx=max([len(l) for l in vals]+[len(label)])
            w=max(15,min(68,mx*1.06+5))
            if si in (29,30) and k==2:w=110
            if si==0:w=[36,18,18,18,65][k-1]
            if si==26 and k==4:w=20
            widths.append(w);sh.set_column(k-1,k-1,w)
        heights=defaultdict(lambda:22)
        for cell,v in m.cells[si].items():
            row,colidx=coordinate_to_tuple(cell);colidx-=1
            if row==4:
                sh.write(cell,v,fmt('head'));continue
            formula=isinstance(v,str) and v.startswith('=')
            n=m.value(si,cell) if formula else v
            if isinstance(n,(int,float)):
                num='#,##0.###'
                if si in (0,11,16,17,18,20) and colidx in (1,2,3):num=money
                if si in (5,6) and 8<=colidx<=10 or si in (8,9) and 7<=colidx<=12 or si==7 and 1<=colidx<=3 or si==10 and 4<=colidx<=6 or si==12 and 4<=colidx<=6 or si==13 and 5<=colidx<=7 or si==19 and 4<=colidx<=20 or si==24 and 1<=colidx<=3:num=money
                if si==24 and colidx==4 or si==4 and row in (36,38,44) or si==2 and row==8 or si==1 and row-4 in (6,7,8,10,11,12,13,15,25,28,36,37) or si==21 and row in range(17,22) and colidx==1 or si==23 and row>=10 and colidx==1:num=percent
                if si==23 and colidx==2:num=money if row<16 else '#,##0'
                if si==0 and 1<=colidx<=3:num='"$"#,##0'
                if si==19 and colidx in (27,28,29):num=money
                if si==20 and 28<=row<=31 and 1<=colidx<=3:num=percent
                style='formula' if formula else ('market' if si in (2,23,25,26) else 'input')
                if formula:sh.write_formula(cell,m.excel(si,v),fmt(style,num),n)
                else:sh.write_number(cell,n,fmt(style,num))
            elif isinstance(v,str) and v.startswith('https://'):
                sh.write_url(cell,v,fmt('link'),string=urlsplit(v).netloc)
            else:
                sh.write(cell,v,fmt('text'))
                if v:heights[row]=max(heights[row],min(126,15*(1+math.ceil(len(str(v))/max(12,widths[colidx]*.8)))))
        for row,ht in heights.items():sh.set_row(row-1,max(ht,25))
        if si==0:
            for row in range(5,19):sh.set_row(row-1,27)
            sh.print_area('A1:E104')
        if si in (3,5,6,7,8,9,10,12,13,19,22,25,26,27,28):
            sh.add_table(3,0,last-1,count-1,{'name':f'Data{si:02}','style':'Table Style Light 9','banded_rows':False,'columns':[{'header':v,'header_format':fmt('head')} for v in m.head[si]]})
        if si==1:
            for row in [6,7,8,10,11,12,13,15,25,28,36,37]:
                sh.data_validation(f'B{row+4}:D{row+4}',{'validate':'decimal','criteria':'between','minimum':0,'maximum':0.99,'error_message':'سهم باید بین صفر و یک باشد.'})
        if si==2:sh.data_validation('B5',{'validate':'decimal','criteria':'>','value':0})
        if si==26:sh.conditional_format('I5:I'+str(last),{'type':'text','criteria':'not containing','value':'پذیرفته','format':wb.add_format({'bg_color':'#FFF0C3','font_color':'#7D4900'})})
        sh.set_landscape();sh.set_paper(3 if count>8 else 9);sh.fit_to_pages(1,0);sh.repeat_rows(3);sh.set_margins(.3,.3,.45,.45)
        sh.set_footer('&Lنسخه پژوهش ۲۰۲۶/۱۲/۰۳&C&P / &N&R'+mrk)
        sh.set_tab_color('#126861' if si<3 or 16<=si<=21 else '#567A91')
    def chart(s,typ,title,src,rows,cols,pos,cat=0,scale=.95):
        sh=wslist[s];ch=wb.add_chart({'type':typ})
        for ix,(cl,ser) in enumerate(cols):
            ch.add_series({'name':ser,'categories':[NAMES[src],rows[0]-1,cat,rows[1]-1,cat],'values':[NAMES[src],rows[0]-1,cl,rows[1]-1,cl],'fill':{'color':['#117F78','#E1AA55','#456B96'][ix%3]},'line':{'color':['#117F78','#E1AA55','#456B96'][ix%3]}})
        ch.set_title({'name':title,'name_font':{'name':'Tahoma','size':12}})
        ch.set_legend({'position':'bottom'} if len(cols)>1 else {'none':True});ch.set_chartarea({'border':{'color':'#D9E3E6'}})
        ch.set_size({'width':575,'height':290});ch.set_x_axis({'num_font':{'name':'Tahoma','size':8}});ch.set_y_axis({'num_font':{'name':'Tahoma','size':8},'major_gridlines':{'visible':True,'line':{'color':'#DAE4E6'}}})
        sh.insert_chart(pos,ch,{'x_scale':scale,'y_scale':scale})
    chart(0,'column','بودجه دو فاز توسعه | دلار',0,(5,6),[(1,'کم'),(2,'مبنا'),(3,'زیاد')],'A21')
    chart(0,'bar','هزینه ساخت نمونه‌ها | دلار',0,(10,12),[(2,'مبنا')],'A38')
    chart(0,'bar','اجزای هزینه ۸۰ میلی‌متر | دلار',20,(8,13),[(2,'مبنا')],'A55')
    chart(0,'line','تغییر هزینه هر واحد با تیراژ | دلار',24,(19,26),[(1,'ایران'),(2,'آمریکا')],'A72')
    chart(0,'column','هزینه واحد سه قطر در بچ ده‌تایی | دلار',24,(13,15),[(1,'ایران'),(2,'آمریکا')],'A89')
    chart(21,'line','بودجه توسعه و تغییر نرخ ارز | دلار',21,(17,21),[(4,'بودجه')],'I5',cat=1)
    chart(23,'column','قیمت‌های مشاهده‌شده رقبا | دلار',23,(5,7),[(2,'USD')],'G5')
    chart(8,'bar','هزینه چرخه عملیات ۸۰ میلی‌متر | دلار',8,(5,16),[(11,'مبنا')],'P5',cat=1)
    chart(16,'column','توسعه، ساخت، آزمون و سرمایه‌گذاری فاز ۱',16,(5,9),[(2,'مبنا')],'G5')
    chart(17,'column','توسعه، ساخت، آزمون و سرمایه‌گذاری فاز ۲',17,(5,9),[(2,'مبنا')],'G5')
    chart(20,'column','مواد اولیه ۸۰ میلی‌متری | دلار',20,(32,34),[(2,'مبنا')],'G5')
    chart(20,'bar','سهم هزینه‌های اصلی | بچ ده‌تایی',20,(28,31),[(2,'سهم')],'G24')
    wb.close()
    return destination

def reports(ir,us,srcmap):
    def save(p,content):
        p.parent.mkdir(exist_ok=True,parents=True)
        p.write_text(content.strip()+'\n',encoding='utf-8')
    def amt(x):return format(x,',.0f')
    def tup(m,s,row):return [m.value(s,c+str(row)) for c in 'BCD']
    write_csv('sources.csv',SRCS)
    write_csv('source_mapping.csv',[dict(item=i,sheet=NAMES[s],sources=codes(ss),method=n) for i,s,ss,n in ir.mapping])
    write_csv('supplier_prices.csv',[dict(source=s['id'],supplier=s['organization'],unit_price=s['price'],currency_unit=s['currency'],date=s['access'],decision=s['status'],scope=s['evidence']) for s in SRCS if s['price'] is not None])
    write_csv('exchange_rates.csv',[dict(currency=k,local_per_usd=ir.value(2,b),source=src,date=dt) for k,b,src,dt in [('تومان','B5','SRC-061','2026-12-03 02:10 Tehran'),('IRR','B6','SRC-061,063','2026-12-03'),('SEK','B14','SRC-076','2026-12-02'),('GBP','B15','SRC-076','2026-12-02'),('JPY','B16','SRC-076','2026-12-02'),('CNY','B17','SRC-076','2026-12-02')]]+[dict(currency='EUR',local_per_usd=1/ir.value(2,'B9'),source='SRC-076',date='2026-12-02')])
    accepted=sum(s['accepted'] for s in SRCS);opened=sum(s['opened'] for s in SRCS);total=len(SRCS)
    txt=['# دفتر شواهد و منابع پژوهش میله تراش قابل تنظیم','',f'روز بررسی ۱۲ آذر ۱۴۰۵ (۳ دسامبر ۲۰۲۶). از {total} نشانی یکتا که برای بررسی مستقیم انتخاب شدند، {opened} صفحه قابل خواندن بود. {accepted} منبع برای گزاره محدود ثبت‌شده پذیرفته شد. {opened-accepted} صفحه برای استنباط مورد نظر رد شد و {total-opened} صفحه مستقیم خوانا نبود. صفحه محصول یا آگهی به‌تنهایی اعتبار قیمت نهایی یا امکان فروش به ایران را ثابت نمی‌کند. نتایج موتور جست‌وجو که فقط برای یافتن صفحه دیده شدند، در این شمارش نیستند.','',
       'هر بند، شاهد، تاریخ دسترسی و کاربرد آن را مشخص می‌کند. شناخت هندسه، نرخ و قیمت سه نوع شاهد متفاوت است. برای اقلام ساعتی، منبع فقط مبنای نرخ است و زمان کار فرض مهندسی است. مبلغ خام آلیاژ پیش‌فاکتور ندارد. داده‌های پولیِ پذیرفته و ردشده نیز در CSV ذخیره شده‌اند.']
    for i,section in enumerate(SECTIONS,1):
        txt+=['',f'## {i}. {section}','']
        for s in (x for x in SRCS if x['section']==section):
            num=int(s['id'][-3:]);ids=', '.join(srcmap[num]) or 'زمینه فنی، فهرست مقایسه یا علت رد'
            txt.extend([f"**{s['id']} · {s['organization']}** — {s['title']}",'',s['evidence']+' '+s['status']+'. '+f"دوره داده: {s['publication']}. اقلام مرتبط: {ids}. [صفحه منبع]({s['url']})",''])
    save(OUT/'Complete_Research_Sources.md','\n'.join(txt))
    rows=['# جمع‌بندی تصمیم‌گیری | میله تراش قابل تنظیم','', '۱۲ آذر ۱۴۰۵ · سناریوی مرجع ۸۰ میلی‌متر · واحد مالی دلار آمریکا','',
    f'در سناریوی مبنا، رسیدن از اثبات مفهوم به پایان اعتبارسنجی به **{amt(ir.value(0,"C7"))} دلار در ایران** و **{amt(us.value(0,"C7"))} دلار در آمریکا** هزینه اقتصادی نیاز دارد. برآورد پرداخت نقدی به‌ترتیب {amt(ir.value(0,"C8"))} و {amt(us.value(0,"C8"))} دلار است. این دو فاز یک نمونه اثبات مفهوم، دو نمونه مهندسی و یک نمونه با حفاظت صنعتی را در بر می‌گیرند. زمان تیم، ستاپ تکراری، تست بیرونی و ذخیره ۲۰٪ در بودجه اقتصادی قرار دارند.','',
    '| شاخص | ایران کم | ایران مبنا | ایران زیاد | آمریکا کم | آمریکا مبنا | آمریکا زیاد |','|---|---:|---:|---:|---:|---:|---:|']
    for j in range(5,19):rows+=['| '+ir.cells[0]['A'+str(j)]+' | '+' | '.join(amt(x) for x in tup(ir,0,j)+tup(us,0,j))+' |']
    rows+=['','کم و زیاد، ترکیب فرض‌ها درباره ساعات، ضایعات، نرخ مواد، تعداد نمونه و ذخیره هستند. سناریوی کم، بودجه تضمین‌شده برای شروع کسب‌وکار نیست. ساخت نمونه فقط هزینه تولید همان بار و الکترونیک است. ردیف‌های نمونه، تجهیزات و آزمون در جمع فازها وجود دارند. هزینه واحد تولید شامل برگشت هزینه توسعه نیست.','',
    '## هزینه واحد ۸۰ میلی‌متری با ماژول صنعتی اختصاصی','','| تعداد سالم | ایران USD/u | آمریکا USD/u | کل بچ ایران | کل بچ آمریکا |','|---:|---:|---:|---:|---:|']
    for q in (1,3,5,10,50,100,500,1000):
        j=ir.idx[1,q,1,'IND']
        rows.append('| '+' | '.join([str(q)]+[amt(m.value(19,c+str(j))) for c,m in [('Q',ir),('Q',us),('R',ir),('R',us)]])+' |')
    rows+=['','کاهش هزینه واحد با تیراژ از سرشکن شدن ستاپ و کرایه ناشی می‌شود. افزایش از مرز ظرفیت هر ستاپ، هزینه تکرار تنظیم را فعال می‌کند. هیچ تخفیف عمده برای خام تنگستن در مبنا منظور نشده است.','',
    '## چرا آمریکا و چه نرخ ارزی؟','',
    'دفتر مرکزی Sandvik Coromant در Sandviken سوئد است. خود شرکت توسعه و تولید Silent Tools را در Trondheim نروژ اعلام می‌کند و توزیع‌کننده نیز برای SKU مرجع منشأ NO درج کرده است. آمریکا معیار هزینه‌یابی مستقل است زیرا داده دستمزد BLS و نرخ صنعتی کارگاه در دسترس‌اند. [سند محل تولید]('+source_url(7)+') · [تعرفه مشتری صنعتی]('+source_url(30)+')','',
    'در ساعت ۰۲:۱۰ تهران در ۱۲ آذر، نرخ فروش دلار آزاد ۲۹۹٬۷۰۰ تومان بود؛ معادل ۲٬۹۹۷٬۰۰۰ ریال. نرخ‌آرا در ۰۱:۵۷ میانگین نقدی ۲۹۷٬۰۰۰ تومان را نشان داد؛ حدود ۰٫۹٪ پایین‌تر. برای خرید ارز، نرخ فروش مبناست. ECB در بامداد تهران آخرین داده ۲ دسامبر را منتشر کرده بود. [الان چند]('+source_url(61)+') · [نرخ‌آرا]('+source_url(62)+') · [ECB]('+source_url(76)+')','',
    '## کدام هزینه‌ها نتیجه را تغییر می‌دهند؟','']
    for m,mkt in [(ir,'ایران'),(us,'آمریکا')]:
        metrics=sorted([(m.value(20,'C'+str(j)),m.cells[20]['A'+str(j)]) for j in range(8,14)],reverse=True)
        rows.append(f'- در {mkt} از هزینه واحد در بچ ده‌تایی، '+ ' و '.join(f'{n} {amt(v)} دلار' for v,n in metrics[:2])+f' است. تهیه ماژول مشترک برای ۵ بار، میانگین مدل را به {amt(m.value(20,"C14"))} دلار می‌رساند. با فرض کارگاه موجود، هزینه اقتصادی هر واحد {amt(m.value(20,"C16"))} دلار است.')
    rows+=['',f'جرم مرجع Ø40×132 mm حدود {ir.value(4,"C17"):.2f} کیلوگرم و خام سفارش حدود {ir.value(4,"C28"):.2f} کیلوگرم است. قیمت پایه خام {ir.value(7,"C6"):.0f} دلار/کیلو از هزینه خوراک و ضریب مفروض تبدیل، گواهی و فروش کم‌تیراژ حاصل شده است. آگهی ۴۸ تا ۶۵ دلار/کیلو با داده خوراک روز ناسازگار بود و کنار گذاشته شد. تهیه قانونی و زمان تحویل واقعی به ایران هنوز باز است. [داده خوراک]('+source_url(77)+') · [مشخصه MT-18F]('+source_url(23)+')','',
    '## تصمیم فنی و برنامه خرید','']
    for title,body in [TECH[x] for x in (0,1,2,4,5,8,10,11,13,14)]:rows.extend(['**'+title+'** — '+body,''])
    rows+=['## حدود اتکا و موارد باز','',f'{total} نشانی مستقیم بررسی شد. {accepted} منبع برای ادعای مشخص پذیرفته شد. پوشش مشخصات خانواده‌های تجاری و نرخ مرجع ارز بهتر از پوشش قیمت تحویلی است. ثبت سه قیمت همسان برای تمام اقلام ممکن نشد. نرخ گان‌دریل، تعرفه مودال در شیراز، قیمت خام سفارشی و ابعاد دقیق رابط نگهدارنده بیشترین نیاز به استعلام را دارند.','',
    'نرخ جدول CAST برای Hammer Modal Test عدد ۱۱۵۰ در ساعت است اما واحد پول و مقیاس در صفحه مشخص نیست؛ تبدیل آن به دلار معتبر نیست. پیش از صدور سفارش، برای یک جرم، یک بدنه و یک روز آزمون در شرایط تعریف‌شده پیش‌فاکتور بگیرید. دسترسی امانی به بار تجاری و توان نگهداری بار طویل را نیز مکتوب کنید. [جدول خدمات CAST]('+source_url(92)+')','',
    'بودجه مجوز واردات، خسارت احتمالی به قطعه مشتری، خرید ابزار شاهد در صورت فراهم نشدن امانت، خرید همه دستگاه‌های مرجع و هزینه مالی سرمایه در گردش سقف مطمئن ندارد. جدول خط اختصاصی تنها سلول تراش منتخب و خدمات تخصصی بیرونی را پوشش می‌دهد. امکان فنی سرکوب مود غالب قطعه باید در پایلوت جداگانه نشان داده شود.']
    save(OUT/'Executive_Summary_FA.md','\n'.join(rows))
    requests=['# پیش‌نویس استعلام‌های خرید و خدمت','', 'این متن‌ها برای بازبینی تیم تهیه شده‌اند. مقادیر هندسی مقدماتی‌اند. درخواست مربوط به بازار مقصد و نماینده مجاز همان بازار انتخاب شود.','','## متن مشترک فارسی','','با سلام، تیم ما در حال هزینه‌یابی یک میله تراش صنعتی ثابت با جاذب ارتعاش قابل تنظیم است. لطفاً برای مشخصه زیر قیمت بودجه‌ای تاریخ‌دار ارائه فرمایید. هدف فعلی ارزیابی اولیه است. قیمت نمونه و تیراژهای ۳، ۵، ۱۰، ۵۰، ۱۰۰، ۵۰۰ و ۱۰۰۰ را با ذکر واحد ریال یا تومان، مالیات، MOQ، هزینه ستاپ، بسته‌بندی، حمل تا شیراز، زمان تحویل، شرایط پرداخت، خدمات پس از فروش و اعتبار پیشنهاد تفکیک کنید. لطفاً هر تفاوت با مشخصه درخواستی را بنویسید.','','## English cover note','','We are costing a stationary industrial boring bar with a manually adjustable vibration absorber. Please provide a dated budgetary quotation for the requested scope in the intended manufacturing market. Quote one prototype and batches of 3, 5, 10, 50, 100, 500 and 1,000. Separate setup, unit price, tooling, inspection, freight, insurance and taxes. State currency, delivery point, MOQ, lead time, payment terms, validity, documentation and deviations. Please confirm destination eligibility before quoting freight.']
    specs_en=[
      'Reference blank Ø42 × 140 mm, finished mass Ø40 × 132 mm. Target 95W–3.5Ni–1.5Fe by weight, nominal density 18 g/cm³. Dimensions are provisional.',
      'Reference 80 mm OD × 960 mm body. Cost a 48 mm diameter front cavity 190 mm long and a 12 mm rear axial passage. A drawing review is required before production.',
      'Reference 4140 or certified equivalent 42CrMo4. Quote the prehardened route and post-roughing heat treatment as mutually exclusive options.',
      'Nominal ring OD 47 mm, ID 13 mm and axial thickness 10 mm. The ring is a radial dynamic spring under adjustable axial preload. Service fluid is PDMS with potential machining coolant exposure.',
      'Candidate PDMS grade 10,000 cSt at 25°C. Include a second grade for comparison, in 250 mL and one-litre packs.',
      'Price a single-axis ADXL1002-class engineering sensor and a 100 mV/g industrial IEPE alternative; list the usable tolerance band, temperature rating and compatible mounting and cable for each.',
      'A removable processor/display with analog filtering, ADC, 24 VDC protected input, shielded cable and industrial enclosure. Provide separate engineering and industrial builds; quote subject to Gerber/BOM review.',
      'Test a stationary clamped 80 mm boring bar. Measure force and two radial responses for the tip and rear measurement positions at three overhangs. Quote a solid-bar reference and matched cutting trial.',
      'Round 42CrMo4 or 4140 stock in nominal 70, 90 and 110 mm diameters. Reference purchase lengths are 618, 978 and 1,418 mm, respectively.',
      'An instrumented hammer, simultaneous two-channel IEPE acquisition, calibrated reference accelerometer and fixtures. Quote roughness, CMM, environmental chamber and shaker services as separate options.',
      'The quotation must identify material origin, customs classification, shipment mass and value, eligible buyer and final delivery point. No trade route or export authorization is assumed.']
    for (n,ident,sp,fa,en,src,contact,pri,reason),en_spec in zip(RFQ,specs_en):
        requests+=['','## '+n+' · '+ident,'',sp+' '+fa,'',en_spec+' '+en,'',contact+'. ['+SRCS[src-1]['organization']+']('+source_url(src)+')']
    requests+=['','**گزینه آزمایشگاه ایران** — هنگام مکاتبه با CAST، واحد پول ستون Cost، مقیاس، سال تعرفه، اجرت اپراتور، هزینه اولیه، ظرفیت گیره و تحویل فایل خام را صریح بخواهید. [خدمات CAST]('+source_url(92)+')']
    save(OUT/'Supplier_RFQ_Requests.md','\n'.join(requests))
    folders={'Market_Research':[16,17,33,40],'Technical_Research':[1,2,3,4,5,41,42,54,60,68,80],'Supplier_Data':[18,21,23,24,25,26,35,45,46,49,50,81,85,86,87,88,90],'Exchange_Rates':[61,62,63,76],'Competitor_Data':[6,7,8,9,10,11,12,13,14,15,16,17,68,75,79],'Manufacturing_Data':[28,29,30,31,32,33,34,65,66,93,94],'Testing_Data':[35,36,37,56,57,58,69,72,73,92,96]}
    for folder,nums in folders.items():
        save(ROOT/'Research'/folder/'findings.md','\n\n'.join([f'# {folder}']+[SRCS[n-1]['id']+' — '+SRCS[n-1]['evidence']+' [منبع]('+source_url(n)+')' for n in nums]))
    save(ROOT/'Research'/'Research_Log'/'progress.md','''# گزارش اجرای پژوهش

۱. شرح اصلی فارسی و مرزهای مدل به‌عنوان مبنا ثبت شد. گروه‌های جست‌وجو و نشانی‌های شناسایی‌شده در discovery.json قرار دارند.

۲. پژوهش فنی، پتنت، خانواده‌های تجاری و محل تولید بررسی شد. برای صفحات مسدود، وضعیت دسترسی مستقل از نمایه ثبت شد.

۳. صفحات عرضه‌کننده و تعرفه‌ها باز و با واحد، کشور، درجه تطبیق و محدودیت ثبت شدند. قیمت نتایج جست‌وجو در نبود تأیید صفحه به مدل وارد نشد.

۴. هندسه، BOM، عملیات، هزینه توسعه و حجم تولید در داده‌های ساخت‌یافته ثبت شد. مبنای خرید خام سفارشی یک مدل خوراک و تبدیل است.

۵. کاربرگ‌های مستقل، مقایسه هم‌زمان و گزارش فارسی تولید شدند. نتایج آزمون‌ها در Validation_Report.md ثبت می‌شود.''')
    save(ROOT/'README.md','''# پژوهش هزینه میله تراش قابل تنظیم

دو کارپوشه در Deliverables قرار دارند. از داشبورد شروع کنید. قیمت‌های اولیه و واحد در برگ ۲۵ و ۲۶، انتساب به اقلام در برگ ۲۷، مفروضات در برگ ۰۱ و ۰۴ و استعلام‌های باز در برگ ۲۸ هستند. سناریوها بودجه مشروط‌اند.

برای تغییر نرخ‌های عمومی، هندسه و تعدادها، Data/engineering_assumptions.json را ویرایش کنید. ورودی قطعات و عملیات در Data/components.csv و Data/manufacturing_rates.csv، کار مهندسی و آزمون در Data/development.csv و Data/validation_plan.csv هستند. دفتر شواهد اولیه و یادداشت‌های پذیرش در Research/Research_Log نگهداری می‌شوند. فایل‌های supplier_prices.csv، sources.csv، source_mapping.csv و exchange_rates.csv خروجی دفتر پژوهش برای بازبینی‌اند. پس از جایگزینی یک شاهد، مبلغ ورودی متناظر مدل را نیز اصلاح کنید.

در Python 3 با کتابخانه‌های XlsxWriter و openpyxl، از پوشه پروژه اجرا کنید:

```text
python Scripts/build_workbooks.py
python Scripts/validate_workbooks.py
```

هر فایل Excel مستقل است. ویرایش یک مدل در Excel ارقام بازار مقابل را که با عنوان تصویر نسخه انتشار مشخص شده‌اند عوض نمی‌کند. برای مقایسه به‌روز هر دو بازار، ساخت را دوباره اجرا کنید. مقادیر فرمول‌ها هنگام ساخت ذخیره می‌شوند و Excel آن‌ها را با تغییر ورودی بازحساب می‌کند. نتیجه آزمون بازحساب و محدودیت‌ها را در گزارش کنترل ببینید.''')



