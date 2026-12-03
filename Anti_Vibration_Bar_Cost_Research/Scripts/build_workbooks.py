"""Regenerate both standalone models, evidence tables and Persian reports."""
from cost_calculations import *
from presentation import export, reports, enrich
from openpyxl.utils import get_column_letter as col

cfg=json.loads((DATA/'engineering_assumptions.json').read_text(encoding='utf-8'))
components=read_csv('components.csv')
operations=read_csv('manufacturing_rates.csv')
research=read_csv('development.csv')
tests=read_csv('validation_plan.csv')
p=ref
def a(i,c):
    return p(1,c+str(4+i))
def fx(ir):
    return p(2,'B5') if ir else '1'
def model(market):
    ir=market=='Iran'
    m=Model(market)
    h,r=m.header,m.row
    h(1,'فرض قابل‌ویرایش|کم|مبنا|زیاد|واحد|منشأ و معنای دامنه')
    for ix,(n,u,iv,uv,note) in enumerate(cfg['controls'],5):
        r(1,ix,[n,*(iv if ir else uv),u,note])
    h(2,'نرخ و تعریف|مقدار|واحد|تاریخ و مبنای انتخاب|شاهد')
    e=cfg['market_fx']
    for i,rec in enumerate([
     ['فروش نقدی بازار آزاد',e['toman_per_usd'],'تومان/USD','۱۴۰۵/۰۹/۱۲ ساعت ۰۲:۱۰ تهران','SRC-061'],
     ['معادل ریال','=B5*10','IRR/USD','هر تومان متداول = ۱۰ ریال','SRC-063'],
     ['میانگین آزاد برای مقایسه',e['alternate'],'تومان/USD','۰۱:۵۷ تهران؛ میانگین منابع','SRC-062'],
     ['اختلاف نسبی فروش با میانگین','=B5/B7-1','سهم','شاخص‌ها و ساعت متفاوت','SRC-061,062'],
     ['دلار برای هر یورو',e['usd_per_eur'],'USD/EUR','آخرین انتشار ECB پیش از بامداد ۳ دسامبر، ۲ دسامبر','SRC-076'],
     *[[k,v,k+'/EUR','انتشار ۲۰۲۶/۱۲/۰۲','SRC-076'] for k,v in [(k,e[k]) for k in ('SEK','GBP','JPY','CNY')]],
     *[[k,'=B'+str(i)+'/B9',k+'/USD','نرخ متقاطع ECB','SRC-076'] for i,k in enumerate(('SEK','GBP','JPY','CNY'),10)],
     ['رسمی، ترجیحی، مرکز مبادله',None,'خارج از محاسبه','دسترسی شرکت و تخصیص ارز تأیید نشده است','SRC-062']],5):r(2,i,rec)
    h(4,'کمیت|۶۰ mm|۸۰ mm|۱۰۰ mm|واحد|تعریف مهندسی / محدودیت')
    g=cfg['geometry']
    geo=[
     ('قطر بیرونی',g['d'],'mm'),('نسبت اورهنگ به قطر',g['ld'],'L/D'),('اورهنگ مؤثر','=X5*X6','mm'),('طول گیره','=X5*'+str(g['clampD']),'mm'),('طول کل بدنه','=X7+X8','mm'),
     ('قطر محفظه',g['bore'],'mm'),('طول محفظه',g['chamber'],'mm'),('ضخامت جداره محلی','=(X5-X10)/2','mm'),('قطر نهایی جرم',g['coreD'],'mm'),('طول نهایی جرم',g['coreL'],'mm'),('حجم جرم','=PI()*X13^2*X14/4/1000','cm³'),('چگالی آلیاژ',g['whaDensity'],'kg/m³'),('وزن نهایی جرم','=X15*X16/1000000','kg'),('قطر خام فولاد',g['stockD'],'mm'),('اضافه طول تراش',g['stockExtraL'],'mm'),('پهنای برش',g['kerf'],'mm'),('چگالی فولاد',g['steelDensity'],'kg/m³'),('وزن خرید فولاد','=PI()*X18^2*(X9+X19+X20)*X21/4/1000000000','kg'),('قطر راه انتقال نیرو',g['rodD'],'mm'),('وزن بدنه پس از حفره و گذرگاه','=PI()*(X5^2*X9-X10^2*X11-X23^2*(X9-X11))*X21/4/1000000000','kg'),('وزن براده فولاد','=X22-X24','kg'),('قطر خام جرم','=X13+'+str(g['coreExtraD']),'mm'),('طول خام جرم','=X14+'+str(g['coreExtraL']+g['kerf']),'mm'),('وزن خام WHA','=PI()*X26^2*X27*X16/4/1000000000','kg'),('ضخامت حلقه جلو',g['ringT'],'mm'),('ضخامت حلقه عقب',g['ringT'],'mm'),('قطر بیرونی حلقه','=X10-1','mm'),('قطر درونی حلقه','=X23+1','mm'),('حجم اشغال حلقه‌ها','=PI()*(X31^2-X32^2)*(X29+X30)/4/1000','mL'),('حجم اشغال راهنما و بوش',[4,8,15],'mL'),('فضای خالص روغن','=PI()*X10^2*X11/4/1000-X15-X33-X34','mL'),('درصد پرکردن',g['fill'],'سهم'),('حجم روغن مصرفی','=X35*X36','mL'),('نسبت ممان دوم مقطع حفره‌دار','=1-(X10/X5)^4','I/I₀'),('نسبت سختی مؤثر آزمایشی',[1.5,1.5,1.5],'k₂/k₁'),('نسبت فرکانس قابل آزمون','=SQRT(X39)','f₂/f₁'),('سختی دینامیکی شعاعی فرضی',[2000000,4000000,5500000],'N/m'),('فرکانس جاذب فرضی','=SQRT(X41/X17)/(2*PI())','Hz'),('ضریب میرایی فرضی',[200,400,600],'N·s/m'),('نسبت میرایی','=X43/(2*SQRT(X41*X17))','ζ'),('طول تقریبی سر جداشونده',[45,60,75],'mm'),('تلرانس هدف اولیه قطر حفره',[0.04,0.04,0.05],'mm'),('رابط نگهدارنده',['استوانه‌ای + بوش']*3,'گزینه'),('فاصله آزاد محوری قبل از بوش','=X11-X14-X29-X30','mm')]
    for j,(n,v,u) in enumerate(geo,5):
        vals=[x if not isinstance(x,str) or not x.startswith('=') else x.replace('X',c) for c,x in zip('BCD',v if isinstance(v,list) else [v]*3)]
        r(4,j,[n,*vals,u,'فرض مدلسازی؛ تلرانس و هندسه ساخت تأیید نشده' if j not in (38,39,40,41,42,43,44) else 'غربالگری موضعی یا مثال محاسباتی؛ تأیید تجربی لازم است'])
    h(7,'شناسه|کم USD|مبنا USD|زیاد USD|واحد نرخ|منشأ / روش|یادداشت')
    raw=[
      ('MAT-001','kg',lambda c:a(18,c)+'/'+fx(ir),'SRC-018,021؛ وزن خرید در برگ ۰۴','فولاد پیش‌سخت معادل 4140؛ گواهی و وضعیت تحویل استعلام'),
      ('MAT-002','kg',lambda c:a(17,c)+'/'+p(2,'B17')+'*0.95*'+a(16,c),'SRC-023,077,076؛ مدل هزینه خوراک × ضریب تبدیل','W–Ni–Fe خام سفارشی؛ قیمت خارجی مشروط. مواد پودری وارد BOM نشده‌اند'),
      ('MAT-003','mL',lambda c:a(19,c)+'/250/'+fx(ir),'SRC-044,045؛ نرخ بسته بر ۲۵۰','مالی مصرف در محصول؛ حداقل بسته در سرمایه در گردش'),
      ('MAT-004','kg',lambda c:p(7,c+'5')+'*1.35','سناریوی گرید 4340 با ضریب فرضی ۱٫۳۵','جایگزین؛ خارج از جمع تا تأیید عملیات و گواهی')]
    for j,(ident,u,fn,s,n) in enumerate(raw,5):r(7,j,[ident,*['='+fn(c) for c in 'BCD'],u,s,n])
    h(14,'لایه هزینه|کم|مبنا|زیاد|نحوه اعمال')
    for j,(n,fn,nt) in enumerate([
     ('حمل خارجی',lambda c:a(11,c),'بزرگ‌تر از کف محموله یا درصد قیمت ارزی'),
     ('عوارض پیش‌بینی‌شده',lambda c:a(12,c),'مبنای CIF؛ مبلغ قطعی HS و مبدأ استعلام'),
     ('تدارک و تبدیل',lambda c:a(13,c),'بر مبلغ خرید ارزی؛ منابع داخلی بدون این ضریب'),
     ('لجستیک محلی USD/سفارش',lambda c:a(14,c)+'/'+fx(ir),'ارسال به کارگاه؛ بر هر بچ'),
     ('کف حمل خارجی USD',lambda c:a(32,c),'برای یک سفارش تجمیعی در هر بچ'),
     ('مالیات غیرقابل‌بازیافت خرید داخلی',lambda c:a(28,c),'فرض نرخ مؤثر؛ اعتبار مالیات و محل خرید تعیین شود')],5):r(14,j,[n,*['='+fn(c) for c in 'BCD'],nt])
    h(15,'محرک|کم|مبنا|زیاد|دامنه هزینه')
    for j,(n,num,note) in enumerate([('سربار داخلی',15,'بر هزینه مونتاژ، بازرسی خط و بسته‌بندی'),('هزینه فرصت',25,'سناریوی B؛ سهم نرخ فروش ماشین برای ظرفیت اشغال شده'),('تضمین خدمت',36,'بر فروش فرضی در مدل تجاری'),('کانال فروش',37,'بر قیمت نهایی؛ مدل تجاری')],5):r(15,j,[n,*['='+a(num,c) for c in 'BCD'],note])
    groups={}
    for sheet,kind in [(5,'mechanical'),(6,'electronics')]:
        h(sheet,'شناسه|نام|مشخصه|تعداد|واحد|مبنای نرخ|ورودی بومی|ارز / واحد|کم USD کل|مبنا USD کل|زیاد USD کل|نسخه|تأمین|شاهد یا روش|اطمینان')
        for j,o in enumerate([x for x in components if x['group']==kind],5):
            ident=o['id']; method=o['method'];val=float(o['ir' if ir else 'us']); stage=o['stage']
            foreign=method=='foreign' and ir
            # US-sold electronic parts are locally priced; WHA international is a shadow purchase.
            def amount(c):
                v='G'+str(j);qty='D'+str(j)
                if method=='shop' or (method=='insert' and ir):
                    return f'={qty}*{v}*{a(1,c)}/{fx(ir)}'
                return f'={qty}*{v}*{a(4,c)}/'+('1' if foreign else fx(ir))
            curr='ساعت معادل کارگاه' if method=='shop' or (method=='insert' and ir) else ('USD' if foreign or not ir else 'تومان')
            note={'shop':'اعتبار خرید/ساخت قطعه جانبی، معادل ساعت کارگاه؛ در مسیر بدنه منظور نشده','foreign':'بودجه مهندسی ارزی، تطبیق SKU و مجاز بودن تأمین باز است','insert':'آمریکا نرخ هر عدد با MOQ ده؛ ایران اعتبار موقت تا تعیین اندازه بسته','local':'قیمت صفحه یا قیاس BOM؛ مبلغ صفر فقط نمایشگر یکپارچه در آمریکا','bearing':'مرجع محلی 51102؛ آمریکا اعتبار خرید'}[method]
            r(sheet,j,[ident,o['name'],o['spec'],float(o['qty']),o['unit'],note,val,curr,*[amount(c) for c in 'BCD'],stage,'ارزی مشروط' if foreign else 'ساخت/خرید محلی؛ موجودی استعلام',codes(o['sources']),'C؛ قیمت نهایی استعلام'])
            groups[ident]=(sheet,j,stage,foreign)
            m.mapping.append((ident,sheet,o['sources'],note))
    for sheet,ids in [(8,'MFG'),(9,'ASM')]:
        h(sheet,'شناسه|عملیات|زمان ستاپ h|چرخه h|ضریب نرخ|ابزار مصرفی معادل ساعت|تخصصی ۱/۰|ستاپ کم USD|ستاپ مبنا|ستاپ زیاد|چرخه کم USD|چرخه مبنا|چرخه زیاد|روش')
        ops=[x for x in operations if x['id'].startswith(ids)]
        for j,x in enumerate(ops,5):
            def rate(c):return a(1 if sheet==8 else 3,c)+'/'+fx(ir)
            setup=[f'=C{j}*E{j}*{rate(c)}*{a(5,c)}' for c in 'BCD']
            cycle=[f'=(D{j}*E{j}*{a(5,c)}+F{j})*{rate(c)}' for c in 'BCD']
            r(sheet,j,[x['id'],x['name'],float(x['setup']),float(x['cycle']),float(x['mult']),float(x['wear']),int(x['special']),*setup,*cycle,x['scope']])
            m.mapping.append((x['id'],sheet,'028 029 030 031 033 034' if sheet==8 else '039 040','زمان و ضریب فرایند فرض مهندسی؛ تعرفه مرجع شامل اپراتور'))
    h(10,'شناسه|فاز|فعالیت|ساعت پایه|کم USD|مبنا USD|زیاد USD|روش')
    for j,t in enumerate(research,5):
        f=[f'=D{j}*{a(2,c)}/{fx(ir)}*{a(9,c)}'+('*'+a(31,c) if t['phase']=='2' else '') for c in 'BCD']
        r(10,j,[f'RND-{j-4:03}',int(t['phase']),t['task'],int(t['hours']),*f,'ساعت کارشناسی فرضی × نرخ اقتصادی. پرداخت نقدی جدا.'])
        m.mapping.append((f'RND-{j-4:03}',10,'032 038 040','بودجه ساعت فعالیت؛ نرخ بارگذاری‌شده برگ ۰۱'))
    h(13,'شناسه|فاز|آزمون|تعداد پایه|واحد|کم USD|مبنا USD|زیاد USD|معیار و روش')
    for j,t in enumerate(tests,5):
        def testcost(c):
            unit={'lab':a(24,c)+'*'+a(2,c)+'/'+fx(ir),'shop':a(1,c)+'/'+fx(ir),'hard':('9150000/'+p(2,'B6') if ir else '0.5*'+a(1,c))}[t['basis']]
            return f'=D{j}*{unit}*{a(9,c)}'
        r(13,j,[f'TEST-{j-4:03}',int(t['phase']),t['name'],float(t['quantity']),t['unit'],*[testcost(c) for c in 'BCD'],t['note']])
        m.mapping.append((f'TEST-{j-4:03}',13,'035 058 060 073','تعرفه سختی ایران مستقیم؛ سایر آزمون‌ها ساعت × نرخ قیاسی دسترسی با اپراتور'))
    equipment(m,ir)
    production(m,ir,groups)
    phases(m,ir)
    results(m,ir)
    return m

def equipment(m,ir):
    m.header(12,'شناسه|تجهیز و روش|تعداد|واحد ارزش|کم USD|مبنا USD|زیاد USD|کاربرد / طبقه')
    # Base programme buys only fixtures, programmer and leak kit. Metrology is bundled with lab service.
    items=[
    ('فیکسچر گیره و مرجع آزمون',1,'shop',4.5,'CAPEX1؛ ساخت مستقل برای نمونه و آزمون'),
    ('پروگرامر و منبع رومیزی و کابل',1,'shop',1.2,'CAPEX1؛ تحویل محصول محسوب نمی‌شود'),
    ('کیت نشتی، فشار و دماسنج',1,'shop',2.4,'CAPEX2؛ قابل استفاده مجدد'),
    ('فیکسچر تکرارپذیر مونتاژ و آزمون خط',1,'shop',7.5,'CAPEX3؛ تولید پایلوت'),
    ('چکش 086C03 اجاره ۳۰روزه',1,'rent',180,'گزینه اجاره خارجی؛ همراه با تعرفه آزمایشگاه جمع نشود'),
    ('چکش ابزاردار خرید',1,'usd',1300,'فرض خرید معادل حدود ۷٫۲ ماه اجاره؛ RFQ؛ برای ایران سنجه خارجی'),
    ('حسگر مرجع کالیبره و کابل',2,'usd',360,'گزینه خرید؛ شروع سری 786A برابر ۲۶۰ دلار'),
    ('DAQ هم‌زمان و میزبان و نرم‌افزار',1,'usd',1100,'گزینه خرید؛ مثال فنی MCC172، قیمت مفروض'),
    ('اسیلوسکوپ و ابزار میز الکترونیک',1,'usd',550,'گزینه خرید؛ اعتبار ۰٫۵ بسته DAQ'),
    ('گیج ابعادی، زبری‌سنج و سختی‌سنج',1,'usd',4200,'گزینه خرید؛ اعتبار حدود ۴ بسته DAQ، استعلام هر دستگاه'),
    ('دمانگار، حمام و فیکسچر آزمون الاستومر',1,'usd',1600,'غربالگری اولیه؛ محفظه کامل محیطی RFQ'),
    ('شیکر، آمپلی‌فایر، CMM و اتاق محیطی',None,'missing',0,'RFQ؛ خرید همه تجهیزات جمع کامل ندارد؛ آزمایشگاه در مبنا'),
    ('ماشین تراش بلند، نصب و آماده‌سازی',1,'missing',0,'سناریوی C؛ برآورد کامل ظرفیت و فضای نصب استعلام، شامل فازهای مبنا نیست')]
    for j,(n,q,mode,v,nt) in enumerate(items,5):
        vals=[]
        for c in 'BCD':
            if mode=='missing' or (mode=='rent' and ir): vals.append(None);continue
            base=(f'{v}*{a(1,c)}/{fx(ir)}' if mode=='shop' else f'{v}*{a(4,c)}')
            vals.append(f'=C{j}*{base}')
        m.row(12,j,[f'EQP-{j-4:03}',n,q,'ساعت معادل کارگاه' if mode=='shop' else 'USD / مرجع خارجی',*vals,nt])
        m.mapping.append((f'EQP-{j-4:03}',12,'056 057 073 081 091','تجهیز پایه معادل ساعت کارگاه؛ اجاره چکش آمریکا تعرفه؛ خریدها قیاسی یا RFQ'))
def production(m,ir,groups):
    m.header(19,'قطر mm|تیراژ سالم|سناریو|شروع معادل|فولاد USD/u|جرم WHA|روغن|سایر مکانیک|الکترونیک محلی|الکترونیک ارزی|هزینه واردات|ستاپ و ابزار|ماشینکاری|مونتاژ|کنترل و کالیبراسیون|سربار، مالیات و حمل داخل|هزینه کامل USD/u|کل بچ USD|حاشیه‌ای واحد بعد|وجه مازاد سفارش مواد|وجه تأمین بچ USD|نسخه|تعداد ستاپ|ضریب اندازه زمان|نوع ردیف')
    idx={}
    plans=[]
    for shadow in (False,True):
        for d in range(3):
            for q in cfg['volumes']:
                for k,c in enumerate('BCD'):
                    plans.append((d,q,k,c,'IND',('افزودن یک واحد' if shadow else 'تولید'),shadow))
    for stage in ['POC','ENG','PILOT']:
        for k,c in enumerate('BCD'):
            plans.append((1,1,k,c,stage,'بودجه توسعه',False))
    for j,(d,q,k,c,stage,kind,shadow) in enumerate(plans,5):
        g='BCD'[d]
        def geo(n):return p(4,g+str(n))
        def grp(names):
            lines=[p(s,'IJK'[k]+str(z)) for ident,(s,z,st,fo) in groups.items() if names(ident,s,st,fo)]
            return '+'.join(lines) or '0'
        active={'IND':['IND','BOTH'],'PILOT':['IND','BOTH'],'ENG':['ENG','BOTH'],'POC':['POC']}[stage]
        def isum(s,cc,u,v):return series(s,cc,u,v)
        setupcol='HIJ'[k];cyclecol='KLM'[k]
        qval=('='+a(23,c)) if stage=='PILOT' else ('='+p(19,'B'+str(j-72))+'+1' if shadow else q)
        # Scale the geometry-sensitive manufacturing time against the frozen design-point stock mass.
        originalmass=math.pi*90**2*(960+18)*7850/4e9
        setup=sum_expr=isum(8,setupcol,5,16)
        cycle=isum(8,cyclecol,5,16)
        asmsetup=isum(9,setupcol,5,8);asmcycle=isum(9,cyclecol,5,8)
        qaset=isum(9,setupcol,9,10);qacyc=isum(9,cyclecol,9,10)
        share='0.7' if stage=='POC' else '1'
        import_base=f'(F{j}+J{j})'
        costs=[
           f'={geo(22)}*{p(7,c+"5")}*D{j}/B{j}',
           f'={geo(28)}*{p(7,c+"6")}*D{j}/B{j}',
           f'={geo(37)}*{p(7,c+"7")}*D{j}/B{j}',
           f'=({grp(lambda i,s,st,fo:s==5)})*D{j}/B{j}',
           '='+grp(lambda i,s,st,fo:s==6 and st in active and not fo),
           '='+grp(lambda i,s,st,fo:s==6 and st in active and fo),
           f'=MAX({p(14,c+"9")}/B{j},{import_base}*{p(14,c+"5")})*(1+{p(14,c+"6")})+{import_base}*({p(14,c+"6")}+{p(14,c+"7")})',
           f'=(({setup})+{a(35,c)}*{a(1,c)}/{fx(ir)})*W{j}/B{j}',
           f'=({cycle})*X{j}*D{j}/B{j}',
           f'=(({asmsetup})*W{j}/B{j}+({asmcycle})*(1+{a(7,c)}))*{share}',
           f'=({qaset})*W{j}/B{j}+({qacyc})*(1+{a(7,c)})',
           f'=(N{j}+O{j})*{p(15,c+"5")}+{p(14,c+"8")}/B{j}+(E{j}+G{j}+H{j}+I{j})*{p(14,c+"10")}',
        ]
        # Lot purchases are cash commitments; unused material is inventory, not an extra unit cost.
        excess=[f'MAX(0,{a(26,c)}-{geo(28)}*D{j})*{p(7,c+"6")}*(1+{p(14,c+"5")})*(1+{p(14,c+"6")})',
                f'(ROUNDUP({geo(37)}*D{j}/250,0)*250-{geo(37)}*D{j})*{p(7,c+"7")}',
                f'MAX(0,{a(33,c)}-D{j})*{geo(22)}*{p(7,c+"5")}']
        if not ir:excess.append(f'(ROUNDUP(D{j}/10,0)*10-D{j})*{p(5,"IJK"[k]+"7")}')
        m.row(19,j,['='+geo(5),qval,['کم','مبنا','زیاد'][k],f'=B{j}/(1-{a(6,c)})',*costs,'='+'+'.join(l+str(j) for l in 'EFGHIJKLMNOP'),f'=Q{j}*B{j}',f'=R{j+72}-R{j}' if j<77 else None,'='+'+'.join(excess),f'=R{j}+T{j}',stage,f'=ROUNDUP(B{j}/{a(27,c)},0)',f'=({geo(22)}/{originalmass})^{a(34,c)}',kind])
        if not shadow:idx[(d,q,k,stage)]=j
    m.idx=idx
    h=m.header;r=m.row
    h(11,'ساخت نمونه ۸۰ mm|کم USD|مبنا USD|زیاد USD|دامنه')
    for j,st in enumerate(['POC','ENG','IND','PILOT'],5):
        r(11,j,[{'POC':'اثبات مفهوم / اولین نمونه کاری','ENG':'نمونه مهندسی اصلاح‌شده','IND':'نمونه حفاظت‌شده صنعتی','PILOT':'کل بچ پایلوت فاز ۳'}[st],*['='+p(19,('R' if st=='PILOT' else 'Q')+str(idx[(1,1,k,st)])) for k in range(3)],'فقط ساخت؛ طراحی و آزمایش توسعه در بودجه فاز'])
    h(20,'قطر یا روش|کم USD/u|مبنا USD/u|زیاد USD/u|تعریف')
    for d in range(3):
        r(20,5+d,['='+p(4,'BCD'[d]+'5'),*['='+p(19,'Q'+str(idx[d,10,k,'IND'])) for k in range(3)],'ساخت ۱۰ عدد؛ الکترونیک اختصاصی، قبل از بازیافت NRE'])
    for j,label,logic in [(8,'مکانیک و مواد','EFGH'),(9,'الکترونیک','IJ'),(10,'ماشینکاری و ستاپ','LM'),(11,'مونتاژ','N'),(12,'آزمون هر واحد','O'),(13,'واردات، سربار، حمل و مالیات','KP')]:
        r(20,j,[label,*['='+'+'.join(p(19,x+str(idx[1,10,k,'IND'])) for x in logic) for k in range(3)],'اجزای ۸۰ mm در بچ ده‌تایی'])
    r(20,14,['ماژول مشترک؛ میانگین هر بار',*['='+p(20,c+'6')+'-('+grp_expr(groups,k,ir)+')*(1-1/'+a(29,c)+')' for k,c in enumerate('BCD')],'فقط قطعات جداشدنی مشترک؛ صرفه‌جویی محافظه‌کارانه، مونتاژ و حمل ثابت'])
    for j,st in [(15,'A'),(16,'B'),(17,'C')]:
        vals=[]
        for k,c in enumerate('BCD'):
            ix=idx[1,10,k,'IND']
            # Internal-capable routing excludes deep bores, grinding, coatings and WHA turning.
            ss='HIJ'[k];cc='KLM'[k]
            base='+'.join(f'({p(8,ss+str(t))}*{p(19,"W"+str(ix))}/{p(19,"B"+str(ix))}+{p(8,cc+str(t))}*{p(19,"X"+str(ix))}*{p(19,"D"+str(ix))}/{p(19,"B"+str(ix))})' for t in (5,6,10,13,15,16))
            portion='1' if st=='A' else ('(0.52+'+a(25,c)+')' if st=='B' else '0.52')
            vals.append('='+p(19,'Q'+str(ix))+'-('+base+')*(1-'+portion+')')
        r(20,j,[{'A':'A برون‌سپاری ساخت','B':'B کارگاه موجود؛ اقتصادی','C':'B کارگاه موجود؛ نقدی افزایشی'}[st],*vals,'در بخش داخلی ۵۲٪ نرخ مرجع برای اپراتور، انرژی، نگهداری و ابزار؛ فرصت/استهلاک در B جدا. ظرفیت ماشین و نرخ واقعی تأیید شود.'])
    r(20,18,['C خط اختصاصی؛ هزینه قبل از هزینه ثابت',*['='+p(20,c+'17') for c in 'BCD'],'به این رقم اجاره و بازیافت سرمایه ماشین، نصب و تأمین مالی افزوده شود؛ سناریوی کامل RFQ'])
    r(20,19,['NRE تخصیصی در هدف فروش',*['=('+p(16,c+'13')+'+'+p(17,c+'13')+')/'+a(30,c) for c in 'BCD'],'تخصیص کل توسعه و ابزار تا پایان فاز ۲؛ در هزینه تولید یا بودجه دوباره جمع نشده'])
def grp_expr(groups,k,ir):
    return '+'.join(p(6,'IJK'[k]+str(j)) for ident,(s,j,st,foreign) in groups.items() if s==6 and st in ('BOTH','IND') and ident not in ('ELEC-006','ELEC-018'))

def phases(m,ir):
    overhead=[
    (1,'دسترسی CAD، مخزن نسخه‌ها و مستندات',3,'shop'),(1,'مرور تخصصی انتخاب مواد و خرید',5,'eng'),
    (2,'مجوز تحلیل و رایانش یا دسترسی دانشگاهی',16,'shop'),(2,'مشاوره متالورژی و پتنت و بازبینی مستقل',18,'eng'),
    (2,'حمل نمونه به آزمایشگاه و بیمه نمونه',3,'shop'),(2,'دسترسی امانی به بار تجاری و آماده‌سازی',4,'shop'),
    (3,'ثبت مالکیت فکری و مشاوره قرارداد',36,'eng'),(3,'مرور استاندارد و ارزیابی ایمنی برق و ابزار',38,'eng'),
    (3,'چاپ دفترچه، آموزش و نصب آزمایشی',12,'shop'),(3,'بازاریابی صنعتی و سفر دموی فروش',30,'shop'),
    (3,'بیمه مسئولیت، فضای پایلوت و امور اداری',35,'shop'),(3,'ذخیره قطعات یدکی شروع خدمات',12,'shop')]
    for j,(ph,n,v,basis) in enumerate(overhead,12):
        m.row(15,j,[f'OHD-{j-11:03}  '+n,*[f'={v}*{a(1 if basis=="shop" else 2,c)}/{fx(ir)}*{a(4,c)}' for c in 'BCD'],f'فاز {ph}؛ اعتبار بودجه معادل {v} ساعت؛ پیش‌فاکتور یا الزام ثبت تأیید نشده'])
        m.mapping.append((f'OHD-{j-11:03}',15,'030 033 038 040','ذخیره اداری/خدمات؛ ساعت معادل در شرح، بدون ادعای نرخ تأییدشده'))
    for ph in (1,2,3):
        s=15+ph
        m.header(s,'جزء بودجه|کم USD|مبنا USD|زیاد USD|مرز هزینه')
        rr=[j for j,t in enumerate(research,5) if int(t['phase'])==ph]
        tt=[j for j,t in enumerate(tests,5) if int(t['phase'])==ph]
        for j,(n,nt) in enumerate([
          ('مهندسی و مدیریت توسعه','ارزش کل زمان تیم حتی در صورت کار بدون دستمزد'),
          ('ساخت نمونه‌ها / پایلوت','فاز ۲ شامل نمونه‌های مهندسی و صنعتی با ستاپ جداگانه است'),
          ('آزمون و اعتبارسنجی توسعه','نرخ دسترسی شامل تجهیزات مرجع؛ خرید مرجع دوباره جمع نشده'),
          ('سرمایه‌گذاری تجهیز و فیکسچر','پرداخت کامل ابزار لازم فاز؛ خط مستقل خارج از این بودجه'),
          ('هزینه‌های جانبی و خدمات بیرونی','موارد فعال در برگ ۱۵؛ خرید کامل ابزار شاهد تجاری مستثنا'),
          ('سرجمع مستقیم پیش از ذخیره','شامل ارزش اقتصادی کار تیم'),
          ('مبنای ذخیره','همان جمع مستقیم؛ فقط یک بار در ردیف نهایی'),
          ('ذخیره مالی','۱۰/۲۰/۳۰ درصد روی جمع مستقیم؛ برآورد ریسک باقی‌مانده'),
          ('کل بودجه اقتصادی فاز','ساخت و اعتبارسنجی، کار تیم و ذخیره'),
          ('نیاز نقدی با ذخیره','مزایای کار پرداخت‌نشده تیم کسر می‌شود؛ مازاد حداقل سفارش نیز تأمین می‌شود'),
          ('وجه مازاد مواد و حداقل بسته','موجودی قابل مصرف بعدی؛ برای نمونه‌های مستقل فرض خرید جداگانه'),
          ('ارزش کار پرداخت‌نشده','اعتبار اقتصادی؛ ضریب پرداخت در برگ ۰۱')],5):
            vals=[]
            for k,c in enumerate('BCD'):
                ex='EFG'[k];test='FGH'[k]
                builds=[(m.idx[1,1,k,'POC'],a(20,c))] if ph==1 else ([(m.idx[1,1,k,'ENG'],a(21,c)),(m.idx[1,1,k,'IND'],a(22,c))] if ph==2 else [(m.idx[1,1,k,'PILOT'],'1')])
                fo={5:series(10,ex,rr[0],rr[-1]),6:'+'.join(p(19,'R'+str(ix))+'*'+count for ix,count in builds),
                    7:series(13,test,tt[0],tt[-1]),8:(p(12,ex+'5')+'+'+p(12,ex+'6') if ph==1 else p(12,ex+str(5+ph))),
                    9:'+'.join(p(15,c+str(z)) for z,t in enumerate(overhead,12) if t[0]==ph),
                    10:'+'.join(c+str(t) for t in range(5,10)),11:c+'10',12:c+'11*'+a(8,c),13:c+'10+'+c+'12',
                    14:c+'13-'+c+'16*(1+'+a(8,c)+')+'+c+'15',15:'+'.join(p(19,'T'+str(ix))+'*'+count for ix,count in builds),
                    16:c+'5*(1-'+a(10,c)+')'}[j]
                vals.append('='+fo)
            m.row(s,j,[n,*vals,nt])
def results(m,ir):
    m.header(0,'شاخص تصمیم|کم USD|مبنا USD|زیاد USD|مبنای مقایسه')
    rows=[('فاز ۱؛ اثبات مفهوم',16,13,'ارزش اقتصادی و ذخیره'),('فاز ۲؛ اعتبارسنجی',17,13,'پس از عبور از آزمون پاسخ نوک'),('جمع توسعه؛ فاز ۱ و ۲',None,0,'فاز ۳ جداست'),('نیاز نقدی تا پایان فاز ۲',None,1,'با سهم پرداخت نقدی کار تیم و موجودی مازاد'),('فاز ۳؛ پایلوت و تجاری‌سازی',18,13,'کارگاه و آزمایشگاه پیمانکار'),('ساخت اولین نمونه کاری',11,5,'۸۰ mm، حسگر POC'),('ساخت نمونه مهندسی',11,6,'۸۰ mm، MEMS آنالوگ'),('ساخت نمونه صنعتی',11,7,'۸۰ mm، کانال IEPE'),('قطر ۶۰، هر واحد',20,5,'بچ ۱۰ عددی، ماژول اختصاصی'),('قطر ۸۰، هر واحد',20,6,'بچ ۱۰ عددی، ماژول اختصاصی'),('قطر ۱۰۰، هر واحد',20,7,'بچ ۱۰ عددی، ماژول اختصاصی'),('تجهیز لازم تا پایان فاز ۲',None,2,'فیکسچر و ابزار؛ مرجع و چکش در خدمت آزمایشگاهی'),('آزمون توسعه فاز ۱ و ۲',None,3,'در جمع بودجه منظور شده'),('تحقیق و توسعه مستقیم',None,4,'ارزش زمان تیم قبل از ذخیره')]
    for j,(n,s,t,note) in enumerate(rows,5):
        val=[]
        for c in 'BCD':
            if s is None:
                tnum=[13,14,8,7,5][t]
                v=p(16,c+str(tnum))+'+'+p(17,c+str(tnum))
            else:v=p(s,c+str(t))
            val.append('='+v)
        m.row(0,j,[n,*val,note])
    m.header(21,'متغیر مستقل|تغییر کم|تغییر زیاد|مبنای USD|نتیجه کم USD|نتیجه زیاد USD|دامنه و فرض ثابت')
    refunit=p(20,'C6');ix=m.idx[1,10,1,'IND']
    def ex(letters):return '('+'+'.join(p(19,l+str(ix)) for l in letters)+')'
    sensitivity=[
      ('قیمت خام تنگستن',-.30,.50,ex('F')+'*(1+'+p(14,'C5')+')*(1+'+p(14,'C6')+')','بر هزینه واحد؛ تقریب خطی در حمل درصدی'),
      ('طول خام جرم WHA',-.15,.20,ex('F'),'بر هزینه واحد؛ هندسه محفظه و فرکانس دوباره بررسی شود'),
      ('قیمت فولاد',-.20,.30,ex('E')+'*(1+'+p(14,'C10')+')','بر هزینه واحد؛ قیمت برش همان گرید'),
      ('چرخه ماشینکاری',-.20,.30,ex('M'),'بر هزینه واحد، ستاپ ثابت'),
      ('نرخ پیمانکار مسیر بدنه',-.20,.30,ex('LM'),'بر هزینه واحد؛ فقط عملیات و ستاپ بدنه'),
      ('قیمت الکترونیک',-.25,.35,ex('IJ'),'بر هزینه واحد، بدون مالیات و هزینه حمل افزایشی'),
      ('هزینه تحویل ارزی',-.30,.50,ex('K'),'بر هزینه واحد؛ مشروط به امکان تأمین'),
      ('نرخ مهندسان تیم',-.20,.30,'('+p(16,'C5')+'+'+p(17,'C5')+')*(1+'+a(8,'C')+')','بر بودجه دو فاز؛ سایر عوامل از جمله تعرفه آزمون ثابت'),
      ('دفعات بازطراحی و ساعت فاز ۲',-.25,.50,p(17,'C5')+'*(1+'+a(8,'C')+')','بر بودجه دو فاز؛ تعداد نمونه ثابت'),
      ('تعداد نمونه مهندسی اضافه',-1,1,p(11,'C6')+'*(1+'+a(8,'C')+')','تغییر مطلق یک نمونه؛ بر بودجه دو فاز'),
      ('تعداد نوبت‌های آزمایش',-.25,.50,p(0,'C17')+'*(1+'+a(8,'C')+')','بر بودجه دو فاز؛ نمونه‌ها ثابت'),
      ('ذخیره فاز؛ واحد درصد',-.1,.1,'('+p(16,'C10')+'+'+p(17,'C10')+')','از ۲۰٪ به ۱۰٪ یا ۳۰٪')]
    for j,(n,lo,hi,exp,note) in enumerate(sensitivity,5):
        m.row(21,j,[n,lo,hi,'='+(refunit if j<=11 else p(0,'C7')),f'=D{j}+B{j}*({exp})',f'=D{j}+C{j}*({exp})',note])
    # Exact translation of fixed local prices; imported exposure is kept in dollars.
    fxexp='+'.join('('+ '+'.join(p(19,x+str(m.idx[1,1,1,st])) for x in 'FJK')+')*'+a(n,'C') for st,n in [('POC',20),('ENG',21),('IND',22)])
    for j,delta in enumerate((-.2,-.1,0,.1,.2),17):
        base=p(0,'C7');fixed='('+fxexp+')*(1+'+a(8,'C')+')'
        new=f'={fixed}+({base}-{fixed})/(1+B{j})' if ir else '='+base
        m.row(21,j,['نرخ دلار در برابر تومان',delta,None,'='+base,new,None,'ترجمه ثابت قیمت‌های تومانی؛ انتقال تورمی و شوک دوباره‌قیمت‌گذاری خارج از سناریو'])
    for j,n in enumerate([0.02,0.06,0.12],22):
        m.row(21,j,['ضایعات پیش از نصب',n,None,'='+refunit,f'=D{j}+({ex("EFGHM")})*((1-{a(6,"C")})/(1-B{j})-1)',None,'تقریب هزینه مستقیم قطعه و زمان ماشین؛ تغییر MOQ و حمل لحاظ نشده'])
    for j,ld in enumerate([6,8,10],25):
        m.row(21,j,['اورهنگ ۸۰ mm',ld,None,'='+p(4,'C7'),f'=B{j}*{p(4,"C5")}',f'=({p(4,"C7")}/E{j})^2','D,E میلی‌متر و F نسبت فرکانس تیر یکنواخت نسبت به مرجع ثابت؛ فرکانس مونتاژ واقعی نیازمند FRF'])
    for j,(lab,w) in enumerate([('فولاد 4340 جایگزین',1),('جرم فولادی هم‌اندازه',2)],28):
        v='='+refunit+'+'+ex('E')+'*('+p(7,'C8')+'/'+p(7,'C5')+'-1)' if w==1 else '='+p(4,'C17')+'*'+p(4,'C21')+'/'+p(4,'C16')
        m.row(21,j,[lab,None,None,'='+(refunit if w==1 else p(4,'C17')),v,None,'USD/u تقریبی؛ نیازمند تأیید عملیات حرارتی' if w==1 else 'kg با حجم ثابت؛ فرکانس و نسبت جرم عوض می‌شود و جانشین تأییدشده نیست'])
    m.header(23,'وضعیت / قلم|شاخص عددی|دلار|کاربرد / مبنا|تفسیر')
    m.row(23,5,['Sandvik نو، توزیع‌کننده',25,22798.38,'570-3C 25 430 CR؛ SRC-016','قطر ۲۵ و تقویت کاربیدی؛ هزینه ساخت به دست نمی‌آید'])
    m.row(23,6,['قیمت لیست همان SKU',25,22936,'SRC-016','قیمت لیست جدا از قیمت عرضه'])
    m.row(23,7,['Sandvik کارکرده با سر',60,3499.99,'570-3C 60 808-40؛ SRC-017','قیمت درخواست فروشنده؛ فروش قطعی تأیید نشده'])
    m.row(23,8,['درب کارخانه رقیب / قرارداد ۸۰ mm',80,None,'استعلام توزیع‌کننده','اختلاف وضعیت، قطر، سر و کشور مانع مقایسه یک‌به‌یک است'])
    for j,gm in enumerate([.2,.3,.4,.5],10):
        unit=p(20,'C6')
        m.row(23,j,['قیمت پیشنهادی سناریویی؛ حاشیه هدف',gm,f'={unit}/((1-B{j})*(1-{p(15,"C8")})-{p(15,"C7")})','حاشیه روی فروش خالص بعد از کانال؛ ضمانت بر قیمت نهایی','تقاضا نامعلوم؛ تخفیف کانال و ذخیره ضمانت از درآمد کسر می‌شوند'])
        m.row(23,j+6,['نقطه بازیافت توسعه / واحد',gm,f'=ROUNDUP({p(0,"C7")}/(C{j}*(1-{p(15,"C8")}-{p(15,"C7")})-{unit}),0)','تعداد فروش برای بازیافت فاز ۱ و ۲','قبل از هزینه ثابت سالانه و مالیات سود؛ قرارداد فروش نیست'])

def extensions(m):
    ir=m.market=='Iran'
    m.row(1,52,['منبع تغذیه و دیباگر برای تیم',*([28558400]*3 if ir else [124.95]*3),'تومان یا USD','SRC-097,099 در ایران؛ SRC-100 به‌علاوه ۲۵ دلار اعتبار رابط و کابل در آمریکا'])
    for k,c in enumerate('BCD'):
        m.put(12,'EFG'[k]+'6','='+ref(1,c+'52')+'*'+a(4,c)+'/'+fx(ir))
    m.put(12,'H6','CAPEX1؛ منبع ۳۰V/5A، دیباگر و کابل؛ مبلغ منبع در برگ ۰۱')
    m.mapping=[(ident,sh,('097 099 100' if ident=='EQP-002' else ss),
                ('قیمت منبع تغذیه و رابط؛ کابل در مبلغ برنامه‌ریزی آمریکا' if ident=='EQP-002' else note))
               for ident,sh,ss,note in m.mapping]
    def info(s,j,n,values,note):
        m.row(s,j,[n,*values,note])
    # Inputs below the main controls are specific to a dedicated machining cell.
    for j,(name,v,unit,meaning) in enumerate([
        ('مرجع بهای تراش بلند دستی',[1295000000]*3 if ir else [25990]*3,'تومان / USD','SRC-093,094؛ تجهیز پایه دستی؛ طول دقیق و شرایط تحویل استعلام'),
        ('ضریب بسته تجهیز و نصب',[1.8,2.8,4.0],'ضریب','فرض برای ابزارگیر، نصب، جابجایی، میز و خدمات؛ فرز و کارهای تخصصی در C برون‌سپاری می‌شود'),
        ('عمر اقتصادی تجهیز',[10,8,6],'سال','فرض مدیریتی؛ بدون ارزش پایانی و هزینه تأمین مالی'),
        ('تولید سالم سالانه در خط',[500,250,100],'عدد/سال','ظرفیت مفروض، تقاضای تضمین‌شده نیست'),
        ('هزینه ثابت ماهانه فضا و بیمه',[28000000,55000000,110000000] if ir else [1200,2600,5000],'تومان یا USD/ماه','اعتبار اجاره و بیمه؛ قرارداد و شهر نهایی RFQ'),
        ('تعرفه دسترسی دانشگاهی نسبت به آزمایشگاه بیرونی',[0.3,0.55,0.9],'ضریب','فقط سناریو؛ ظرفیت و قرارداد دانشگاه تأیید نشده'),
        ('زمان سالانه مؤثر ماشین',[1650,1500,1200],'ساعت/سال','کنترل ظرفیت؛ زمان تراش متناسب مسیر داخل سلول')
        ],45):m.row(1,j,[name,*v,unit,meaning])
    for j,n in enumerate(['سرمایه بسته سلول اختصاصی؛ تراش و نصب','هزینه ثابت سالانه فضا و بیمه','استهلاک سالانه سلول','سهم ثابت و استهلاک در هر واحد','C سلول اختصاصی با عملیات تخصصی بیرونی'],21):
        vals=[]
        for c in 'BCD':
            base=ref(1,c+'45')+'/'+fx(ir)
            form={21:base+'*'+ref(1,c+'46'),22:ref(1,c+'49')+'*12/'+fx(ir),23:c+'21/'+ref(1,c+'47'),24:'('+c+'22+'+c+'23)/'+ref(1,c+'48'),25:c+'17+'+c+'24'}[j]
            vals.append('='+form)
        info(20,j,n,vals,'سناریوی مقایسه؛ مبنای تقاضا، اجاره و تجهیزات تکمیلی مستند به قرارداد نیست')
    m.put(20,'A17','B کارگاه موجود؛ نقدی افزایشی')
    m.put(20,'A18','C هزینه متغیر قبل از استهلاک و فضا')
    m.put(20,'E18','هزینه کامل مدل سلول منتخب در ردیف ۲۵؛ خرید همه ماشین‌های تخصصی جداگانه RFQ')
    for i,n in enumerate(['مواد و قطعات','ماشین و ستاپ','مونتاژ و کنترل','تحویل و سربار'],28):
        cols=['EFGHIJ','LM','NO','KP'][i-28]
        info(20,i,n,['=('+'+'.join(ref(19,x+str(m.idx[1,10,k,'IND'])) for x in cols)+')/'+c+'6' for k,c in enumerate('BCD')],'سهم از بهای ساخت ۸۰ mm در بچ ده‌تایی')
    for i,n in enumerate(['فولاد برش‌خورده','خام آلیاژ سنگین','روغن مصرفی'],32):
        info(20,i,n,['='+ref(19,'EFG'[i-32]+str(m.idx[1,10,k,'IND'])) for k in range(3)],'USD/u در ۸۰ mm و بچ ۱۰؛ مواد پیش از حمل')
    for j,(lab,v,src) in enumerate([('چکش IEPE خرید جایگزین',529.95,'SRC-096؛ LC-01KE با کابل'),('حسگر مرجع جایگزین',199.95,'SRC-096؛ CL-YD-186 بدون کالیبراسیون مستقل')],19):
        m.row(12,j,[f'EQP-{j-5:03}',lab,1,'USD کالای خارجی',*['='+str(v)+'*'+a(4,c) for c in 'BCD'],src+'؛ قیمت تحویل ایران نامشخص'])
    m.put(12,'B10','خرید چکش 086C03؛ قیاس بودجه‌ای')
    for j,n in enumerate(['خدمت آزمایشگاهی فاز ۱+۲ (بخش ساعت‌های lab)','دسترسی دانشگاهی برای همان ساعات','خرید مجموعه اصلی و ملحقات + ارزش اپراتور','خرید تجهیز پیشرفته تکمیلی'],22):
        vals=[]
        for k,c in enumerate('BCD'):
            colm='EFG'[k];ct='FGH'[k]
            entries=[(z,float(t['quantity'])) for z,t in enumerate(tests,5) if t['basis']=='lab' and int(t['phase'])<=2]
            if j==22: form='+'.join(ref(13,ct+str(z)) for z,q in entries)
            elif j==23:form=colm+'22*'+ref(1,c+'50')
            elif j==24:form=ref(12,colm+'19')+'+'+ref(12,colm+'20')+'*2+'+series(12,colm,12,15)+'+'+str(sum(q for _,q in entries))+'*'+a(3,c)+'/'+fx(ir)
            else:form=None
            vals.append('='+form if form else None)
        m.row(12,j,[f'ALT-{j-21:03}',n,None,'USD',*vals,'سناریوها جایگزین یکدیگرند. خرید پایه معادل پوشش کامل CMM، شیکر و آزمون محیطی نیست.'])
    m.mapping.extend([('CELL-001',20,'093 094 091','تراش دستی و سرمایه نصب فرضی؛ فرز CNC و عملیات تخصصی بیرونی'),('EQP-014',12,'096','خرید چکش جایگزین؛ قیمت تحویل و گواهی نیازمند استعلام'),('EQP-015',12,'096','حسگر مقایسه‌ای، کالیبراسیون جدا'),('LAB-001',12,'092 057 058','تعرفه مودال CAST بدون واحد پولی؛ فقط سرنخ فنی. بودجه آزمایش از ساعت دسترسی می‌آید')])
    # Sensitivity of bar length shows the change in stock and machining costs at constant section.
    ix=m.idx[1,10,1,'IND']
    for j,dr in enumerate([-.15,.15],31):
        m.row(21,j,['تغییر طول کل؛ قطر و گیره ثابت',dr,None,'='+ref(20,'C6'),f'=D{j}+{ref(19,"E"+str(ix))}*B{j}+{ref(19,"M"+str(ix))}*((1+B{j})^{a(34,"C")}-1)',None,'تقریب USD/u با افزایش طول خام و زمان ماشین؛ هندسه و تلرانس باید بازبینی شود'])
    # A matched set of three geometry-specific prices for every quantity remains live in sheet 19.
    extra=['فولاد خام kg/بچ','WHA خام kg/بچ','ماده و قطعه USD/u','NRE دو فاز / تیراژ فعلی','بهای واحد با بازیافت در همین بچ','قیمت اختصاصی یا اشتراکی','تقاضای روغن mL/بچ']
    m.head[19].extend(extra)
    for ix,label in enumerate(extra,26):m.put(19,col(ix)+'4',label)
    for j in range(5,158):
        case='BCD'[(j-5)%3];dim='BCD'[(j-5)%72//24] if j<149 else 'C'
        m.put(19,'Z'+str(j),'='+ref(4,dim+'22')+'*D'+str(j))
        m.put(19,'AA'+str(j),'='+ref(4,dim+'28')+'*D'+str(j))
        m.put(19,'AB'+str(j),'='+'+'.join(k+str(j) for k in 'EFGHIJ'))
        m.put(19,'AC'+str(j),'='+ref(0,case+'7')+'/B'+str(j))
        m.put(19,'AD'+str(j),f'=Q{j}+AC{j}')
        m.put(19,'AE'+str(j),'ماژول اختصاصی؛ گزینه اشتراکی در برگ ۲۰')
        m.put(19,'AF'+str(j),'='+ref(4,dim+'37')+'*D'+str(j))
    for j,txt in enumerate(['ماده خام جرم مرجع هر قطعه','هزینه تراش و ستاپ جرم، ساخت تکی','جرم نهایی ماشینکاری‌شده، پیش از حمل'],10):
        for k,c in enumerate('BCD'):
            val={10:ref(4,'C28')+'*'+ref(7,c+'6'),11:ref(8,'HIJ'[k]+'12')+'+'+ref(8,'KLM'[k]+'12'),12:c+'10+'+c+'11'}[j]
            m.put(7,c+str(j),'='+val)
        m.put(7,'A'+str(j),'CORE-00'+str(j-9));m.put(7,'E'+str(j),'USD/قطعه')
        m.put(7,'F'+str(j),txt);m.put(7,'G'+str(j),'محاسبه تشریحی ۸۰ mm؛ به هزینه کلی دوباره اضافه نشود')
        m.mapping.append(('CORE-00'+str(j-9),7,'023 077 030 033','تشریح سهم خام و تراش جرم مرجع؛ یک قطعه پیش از ضایعات و حمل'))
    # Editable commercial conditions are recorded separately from measured quantities.
    for s in (5,6):
        procurement=['محل قیمت‌گذاری / گزینه تأمین','حداقل سفارش','زمان تأمین','مالیات و حمل','وضعیت قیمت']
        m.head[s].extend(procurement)
        for k,label in enumerate(procurement,16):m.put(s,col(k)+'4',label)
        for j in range(5,25 if s==5 else 24):
            id_=m.cells[s]['A'+str(j)]
            details={'MECH-003':(('TAM+؛ مقدار بسته استعلام' if ir else 'Grainger، Walter'),('تأیید با فروشنده' if ir else '۱۰ عدد')),
                     'MECH-013':('BearingsCo / بیرینگ صنعت' if ir else 'خرید داخلی آمریکا؛ SKU استعلام','۱ عدد فرض'),
                     'ELEC-001':('آترین / آفتاب رایانه' if ir else 'Adafruit 1231','۱ عدد'),
                     'ELEC-002':('پی‌الکترونیک / آترین' if ir else 'Adafruit 5483','۱ عدد'),
                     'ELEC-003':('آترین؛ هنگام مشاهده ناموجود' if ir else 'جزء برد 5483','۱ عدد' if ir else 'در برد'),
                     'ELEC-005':('Analog Devices؛ IC یا برد حامل جدا','تأیید با فروشنده'),
                     'ELEC-006':('عرضه داخلی ایران تأیید نشده' if ir else 'Instrumart، خانواده 786A','۱ عدد فرض')}
            vendor,moq=details.get(id_,('سازنده منتخب تعیین نشده؛ طبق نقشه استعلام','۱ دست فرض، استعلام'))
            for letter,value in zip(['P','Q','R','S','T'],[vendor,moq,'تعهد کتبی دریافت نشده','حدود شمول قیمت فروشنده نامعلوم؛ ذخایر در برگ ۱۴','قیمت یا اعتبار مهندسی طبق ستون روش؛ پیش‌فاکتور باز']):
                m.put(s,letter+str(j),value)
    m.value.cache_clear()

def main():
    iran=model('Iran');us=model('International')
    for m in (iran,us):extensions(m)
    srcmap=enrich(iran,us);enrich(us,iran)
    for m in (iran,us):export(m)
    reports(iran,us,srcmap)
if __name__=='__main__':
    main()




