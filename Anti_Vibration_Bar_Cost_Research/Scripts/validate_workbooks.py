"""Check the exported OOXML, stored formula results, traceability and finance reconciliations."""
import csv
import json
import re
import math
import zipfile
from pathlib import Path
from collections import Counter
from openpyxl import load_workbook
from openpyxl.formula.tokenizer import Tokenizer
from cost_calculations import ROOT,OUT,NAMES
from presentation import SRCS

def close(x,y):
    assert math.isclose(x,y,rel_tol=2e-9,abs_tol=1e-7),(x,y)
def main():
    report=[];all_values=[]
    for market in ['Iran','International']:
        f=OUT/f'Anti_Vibration_Bar_{market}_Cost_Analysis.xlsx'
        with zipfile.ZipFile(f) as z:
            assert z.testzip() is None
            assert not any(n.startswith('xl/externalLinks/') for n in z.namelist())
            charts=[n for n in z.namelist() if re.fullmatch(r'xl/charts/chart\d+\.xml',n)]
            assert len(charts)>=12
        b=load_workbook(f);v=load_workbook(f,data_only=True)
        assert b.sheetnames==NAMES
        def get(si,addr):return v.worksheets[si][addr].value
        formulas=0;anchors=0
        for tab in b:
            assert tab.sheet_view.rightToLeft and tab.freeze_panes=='B5'
            assert tab.max_row>4
            for row in tab.iter_rows():
                for cell in row:
                    if cell.data_type=='e':raise ValueError((tab.title,cell.coordinate,cell.value))
                    if cell.data_type!='f':continue
                    formulas+=1
                    cached=v[tab.title][cell.coordinate].value
                    assert isinstance(cached,(float,int)) and math.isfinite(cached),(tab.title,cell.coordinate,cached)
                    for tok in Tokenizer(cell.value).items:
                        if tok.subtype!='RANGE':continue
                        a=tok.value.split('!')
                        name=a[0].strip("'") if len(a)>1 else tab.title
                        assert name in NAMES,(tab.title,name)
                        assert b[name][a[-1]].value is not None,(tab.title,cell.coordinate,tok.value)
                        anchors+=1
        close(get(2,'B5')*10,get(2,'B6'))
        close(get(2,'B13')/get(2,'B9'),get(2,'B17'))
        for c in 'BCD':
            D=get(4,c+'5');L=get(4,c+'7');full=get(4,c+'9')
            close(full,L+get(4,c+'8'))
            close(get(4,c+'22'),math.pi*get(4,c+'18')**2*(full+get(4,c+'19')+get(4,c+'20'))*get(4,c+'21')/4e9)
            close(get(4,c+'17'),math.pi*(get(4,c+'13')/1000)**2/4*(get(4,c+'14')/1000)*get(4,c+'16'))
            assert 0<get(4,c+'37')<get(4,c+'35') and get(4,c+'22')>get(4,c+'24')>0
            assert 0<get(4,c+'38')<1 and get(4,c+'48')>0
            close(get(0,c+'7'),get(16,c+'13')+get(17,c+'13'))
            close(get(0,c+'8'),get(16,c+'14')+get(17,c+'14'))
            for s in (16,17,18):
                direct=sum(get(s,c+str(n)) for n in range(5,10))
                close(get(s,c+'13'),direct*(1+get(1,c+'12')))
                close(get(s,c+'14'),get(s,c+'13')-get(s,c+'16')*(1+get(1,c+'12'))+get(s,c+'15'))
            close(get(20,c+'6'),sum(get(20,c+str(n)) for n in range(8,14)))
            close(sum(get(20,c+str(n)) for n in range(28,32)),1)
        qtyset=set()
        for row in range(5,77):
            q=get(19,'B'+str(row));dim=get(19,'A'+str(row));qtyset.add((dim,q))
            cost=sum(get(19,c+str(row)) for c in 'EFGHIJKLMNOP')
            close(cost,get(19,'Q'+str(row)))
            close(q*cost,get(19,'R'+str(row)))
            close(get(19,'U'+str(row)),q*cost+get(19,'T'+str(row)))
            close(get(19,'S'+str(row)),get(19,'R'+str(row+72))-q*cost)
            assert get(19,'T'+str(row))>=0 and get(19,'S'+str(row))>0
            if (row-5)%3==0:
                assert get(19,'Q'+str(row))<=get(19,'Q'+str(row+1))<=get(19,'Q'+str(row+2))
        assert qtyset=={(d,q) for d in (60,80,100) for q in (1,3,5,10,50,100,500,1000)}
        for row in range(5,19):
            assert get(0,'B'+str(row))<=get(0,'C'+str(row))<=get(0,'D'+str(row))
        identifiers=[get(27,'A'+str(j)) for j in range(5,v.worksheets[27].max_row+1)]
        assert len(identifiers)==len(set(identifiers))
        ids={s['id'] for s in SRCS}
        assert len(ids)==len({s['url'] for s in SRCS})
        for j in range(5,v.worksheets[27].max_row+1):
            assert set(re.findall(r'SRC-\d+',get(27,'C'+str(j))))<=ids
        for si in [5,6,7,8,9,10,13]:
            for j in range(5,v.worksheets[si].max_row+1):
                ident=get(si,'A'+str(j))
                if ident is not None:assert ident in identifiers
        summary=(OUT/'Executive_Summary_FA.md').read_text(encoding='utf-8')
        for j in range(5,19):
            for c in 'BCD':assert format(get(0,c+str(j)),',.0f') in summary
        report.append((market,formulas,anchors,len(charts),len(identifiers)))
        all_values.append([[get(24,c+str(i)) for c in 'BCDE'] for i in range(5,27)])
        b.close();v.close()
    for aa,bb in zip(*all_values):
        for a,b in zip(aa,bb):close(a,b)
    lines=['# گزارش کنترل فایل‌های Excel','', 'آزمون‌های زیر روی فایل‌های خروجی ذخیره‌شده اجرا شدند. خطای ثبت‌شده در این مجموعه آزمون‌ها: صفر.','',
           '| بازار | فرمول با مقدار ذخیره‌شده | ارجاع عددی بررسی‌شده | نمودار | قلم نگاشت‌شده |','|---|---:|---:|---:|---:|']
    for group in report:lines.append('| '+' | '.join(map(str,group))+' |')
    lines+=['','- ساختار ZIP، بارگذاری با openpyxl، ۳۱ برگ هم‌نام، راست‌به‌چپ، سطر ثابت و نبود لینک کارپوشه خارجی کنترل شد.',
    '- تمام فرمول‌های عددی توکن‌بندی و تمام ارجاعات آن‌ها با سلول موجود متناظر شدند. مقدار ذخیره‌شده هر فرمول عددی و متناهی بود.',
    '- حجم و جرم شفت و هسته، نسبت ریال به تومان و تبدیل متقاطع یوان با حساب مستقل کنترل شد.',
    '- هر ۲۴ ترکیب قطر و تعداد در سه سناریو، جمع هزینه بچ، سرمایه نقدی، هزینه واحد بعد، ترتیب دامنه و تفکیک هزینه واحد کنترل شد.',
    '- جمع‌های فاز، ذخیره و ارزش کار پرداخت‌نشده، درصدهای ترکیب هزینه، تطابق دو فایل و اعداد گزارش فارسی کنترل شد.',
    '- یکتایی شناسه‌ها و نشانی‌ها، نگاشت اقلام و ثبت مراجع پذیرفته یا ردشده بررسی شد. قدمت یا وجود URL تأیید قیمت نهایی نیست.',
    '', '## موارد باز','', 'نرخ‌های تحویل، هزینه موردی سوراخکاری، پرداخت مالیات، تیراژ قرارداد، سختی دینامیکی FKM، پاسخ ابزار و ظرفیت واقعی کارگاه با این آزمون‌ها تأیید نمی‌شوند. جمع‌های بچ مبتنی بر ضایعات انتظاری‌اند. برگ مقایسه، طرف مقابل را در زمان ساخت فایل ثبت می‌کند.']
    native=ROOT/'Research'/'Research_Log'/'excel_check.json'
    if native.exists():
        result=json.loads(native.read_text(encoding='utf-8-sig'))
        lines+=['','## بازحساب در Microsoft Excel','']
        import hashlib
        for t in result:
            path=OUT/f"Anti_Vibration_Bar_{t['market']}_Cost_Analysis.xlsx"
            if hashlib.sha256(path.read_bytes()).hexdigest()!=t.get('sha256'):
                lines.append(f"- {t['market']}: فایل از زمان ثبت آزمون Excel تغییر کرده و آزمون مستقل جدید لازم است.")
                continue
            lines.append(f"- {t['market']}: {t['version']}؛ نتیجه {t['formulas']} فرمول پس از بازحساب کامل با Excel و با دقت نسبی ۱ در میلیارد با مقادیر ذخیره‌شده مقایسه و تأیید شد. بودجه مشترک دو فاز {t['budget']:,.2f} دلار است. تغییر آزمایشی نرخ مهندس نتیجه را تغییر داد و مقدار اولیه بازیابی شد.")
    else:lines+=['','مقادیر فرمول با ارزیاب حسابی Python ذخیره شده‌اند. بازحساب مستقل در Microsoft Excel در این گزارش ثبت نشده است.']
    (OUT/'Validation_Report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    for x in report:print(x)
if __name__=='__main__':main()

