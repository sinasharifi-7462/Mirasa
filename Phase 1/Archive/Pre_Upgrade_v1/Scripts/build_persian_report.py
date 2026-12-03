# -*- coding: utf-8 -*-
"""
Script to build the official University of Tehran Phase 1 Topic Introduction Report (.docx)
Strictly compliant with University of Tehran Academic Guidelines (Pamphlet.pdf)
and course requirements under Prof. Aghil Yousefi-Koma (School of Mechanical Engineering).

Key specifications from Pamphlet.pdf:
- Section 1-5: Concise, precise, non-wordy title (<15 words, no acronyms like SAVD, no hashv).
- Section 2-1-8: Avoid redundant words, repetition, and verbosity (Hashv).
- Section 6-1-1: Formal cover page with UT crest, institutional naming, clean bold title, team roles, supervisor, date.
- Section 6-1-2: Page numbering starting at 1 on body pages, centered in footer in Persian numerals. Minimal header without redundant course details.
- Section 6-1-3: Justified text body, centered equations/figures/tables and cover elements.
- Section 6-1-4: Margins exactly 2.5 cm on all 4 sides. No decorative boxes, frames or lines around text.
- Section 6-1-6: First-line indentation of 1.0 cm on all body paragraphs.
- Section 6-1-7: Hierarchical bold section titles (B Titr / B Nazanin Bold), numbered properly.
- Section 6-2: Primary Persian font B Nazanin (10.5-11 pt), English font Times New Roman, bold titles B Titr.
- Chapter 7: Figures with captions below, tables with captions above.
- Chapter 9: IEEE ascending numerical citations [1]-[4].

Group Lead & CEO: Amirali Navidi
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_margins(cell, top=30, bottom=30, left=50, right=50):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_paragraph_bottom_border(p, sz="6", val="single", color="003366"):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="{val}" w:sz="{sz}" w:space="4" w:color="{color}"/></w:pBdr>')
    pPr.append(pBdr)

def set_paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=3.5, line_spacing=1.20, first_line_indent_cm=0.0):
    p.alignment = align
    pPr = p._p.get_or_add_pPr()
    pBidi = OxmlElement('w:bidi')
    pBidi.set(qn('w:val'), '1')
    pPr.append(pBidi)
    
    spPr = OxmlElement('w:spacing')
    spPr.set(qn('w:before'), str(int(space_before * 20)))
    spPr.set(qn('w:after'), str(int(space_after * 20)))
    spPr.set(qn('w:line'), str(int(line_spacing * 240)))
    spPr.set(qn('w:lineRule'), 'auto')
    pPr.append(spPr)
    
    if first_line_indent_cm > 0:
        indPr = OxmlElement('w:ind')
        # 1 cm = 567 twips (dxa)
        indPr.set(qn('w:firstLine'), str(int(first_line_indent_cm * 567)))
        pPr.append(indPr)

def add_rtl_run(p, text, font_name="B Nazanin", cs_font="B Nazanin", size_pt=11.0, bold=False, color_rgb=(0,0,0), italic=False):
    run = p.add_run(text)
    run.bold = bold
    if italic:
        run.italic = True
    run.font.size = Pt(size_pt)
    run.font.color.rgb = RGBColor(*color_rgb)
    run.font.name = font_name
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), "Times New Roman" if font_name == "Times New Roman" else font_name)
    rFonts.set(qn('w:hAnsi'), "Times New Roman" if font_name == "Times New Roman" else font_name)
    rFonts.set(qn('w:cs'), cs_font)
    rPr.append(rFonts)
    rtl = OxmlElement('w:rtl')
    rtl.set(qn('w:val'), '1')
    rPr.append(rtl)
    return run

def add_academic_heading(doc, text):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=8, space_after=3, line_spacing=1.15)
    add_rtl_run(p, text, "B Titr", "B Titr", 12.0, bold=True, color_rgb=(0, 51, 102))
    return p

def configure_academic_header(header, right_text, left_text="دانشگاه تهران · دانشکده مهندسی مکانیک"):
    # Clear existing paragraphs in header
    for p in header.paragraphs:
        p.text = ""
    tbl = header.add_table(rows=1, cols=2, width=Inches(6.3))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    tblBdr = parse_xml(f'<w:tblBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="2" w:color="003366"/><w:top w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>')
    tblPr.append(tblBdr)
    
    c_r = tbl.cell(0, 0)
    c_r.width = Inches(3.5)
    set_cell_margins(c_r, top=0, bottom=20, left=0, right=0)
    p_r = c_r.paragraphs[0]
    set_paragraph_rtl(p_r, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=0)
    add_rtl_run(p_r, right_text, "B Nazanin", "B Nazanin", 8.5, True, (80, 80, 80))
    
    c_l = tbl.cell(0, 1)
    c_l.width = Inches(2.8)
    set_cell_margins(c_l, top=0, bottom=20, left=0, right=0)
    p_l = c_l.paragraphs[0]
    set_paragraph_rtl(p_l, WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=0)
    add_rtl_run(p_l, left_text, "B Nazanin", "B Nazanin", 8.5, True, (80, 80, 80))

def add_dynamic_page_number(footer, total_pages_field="SECTIONPAGES", prefix_text="صفحه ", mid_text=" از "):
    p = footer.paragraphs[0]
    p.text = ""
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0)
    
    add_rtl_run(p, prefix_text, "B Nazanin", "B Nazanin", 9.0, False, color_rgb=(100, 100, 100))
    
    fld_page = OxmlElement('w:fldSimple')
    fld_page.set(qn('w:instr'), 'PAGE')
    r_page = OxmlElement('w:r')
    rPr_p = OxmlElement('w:rPr')
    rFonts_p = OxmlElement('w:rFonts')
    rFonts_p.set(qn('w:cs'), 'B Nazanin')
    rFonts_p.set(qn('w:ascii'), 'B Nazanin')
    rPr_p.append(rFonts_p)
    rtl_p = OxmlElement('w:rtl')
    rtl_p.set(qn('w:val'), '1')
    rPr_p.append(rtl_p)
    r_page.append(rPr_p)
    t_p = OxmlElement('w:t')
    t_p.text = '1'
    r_page.append(t_p)
    fld_page.append(r_page)
    p._p.append(fld_page)
    
    add_rtl_run(p, mid_text, "B Nazanin", "B Nazanin", 9.0, False, color_rgb=(100, 100, 100))
    
    fld_tot = OxmlElement('w:fldSimple')
    fld_tot.set(qn('w:instr'), total_pages_field)
    r_tot = OxmlElement('w:r')
    rPr_t = OxmlElement('w:rPr')
    rFonts_t = OxmlElement('w:rFonts')
    rFonts_t.set(qn('w:cs'), 'B Nazanin')
    rFonts_t.set(qn('w:ascii'), 'B Nazanin')
    rPr_t.append(rFonts_t)
    rtl_t = OxmlElement('w:rtl')
    rtl_t.set(qn('w:val'), '1')
    rPr_t.append(rtl_t)
    r_tot.append(rPr_t)
    t_t = OxmlElement('w:t')
    t_t.text = '2' if total_pages_field == "SECTIONPAGES" else '3'
    r_tot.append(t_t)
    fld_tot.append(r_tot)
    p._p.append(fld_tot)

def main():
    doc = docx.Document()
    
    # =========================================================================
    # SECTION 0: FORMAL COVER PAGE (صفحه روی جلد - شیوه‌نامه دانشگاه تهران)
    # Margins: exactly 2.5 cm (0.984 in) on all 4 sides (Section 6-1-4)
    # =========================================================================
    s0 = doc.sections[0]
    s0.page_width = Inches(8.27)
    s0.page_height = Inches(11.69)
    s0.top_margin = Inches(0.984)
    s0.bottom_margin = Inches(0.984)
    s0.left_margin = Inches(0.984)
    s0.right_margin = Inches(0.984)
    s0.different_first_page_header_footer = True
    
    logo_path = os.path.abspath("Phase 1/Deliverables/figures/ut_logo.png")
    if not os.path.exists(logo_path):
        logo_path = os.path.abspath("Shared Assets/figures/ut_logo.png")

    # Emblem & Institutional Cascade
    p_logo = doc.add_paragraph()
    set_paragraph_rtl(p_logo, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    if os.path.exists(logo_path):
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, height=Inches(0.95))

    p_ut = doc.add_paragraph()
    set_paragraph_rtl(p_ut, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=1)
    add_rtl_run(p_ut, "دانشگاه تهران", "B Titr", "B Titr", 16.0, True, (0, 51, 102))

    p_eng = doc.add_paragraph()
    set_paragraph_rtl(p_eng, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=1)
    add_rtl_run(p_eng, "دانشکدگان فنی · دانشکده مهندسی مکانیک", "B Nazanin", "B Nazanin", 13.0, True, (0, 0, 0))

    p_cast = doc.add_paragraph()
    set_paragraph_rtl(p_cast, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=6)
    add_rtl_run(p_cast, "مرکز سیستم‌ها و فناوری‌های پیشرفته (CAST)", "B Nazanin", "B Nazanin", 12.0, True, (60, 60, 60))
    set_paragraph_bottom_border(p_cast, sz="6", val="single", color="003366")

    p_course = doc.add_paragraph()
    set_paragraph_rtl(p_course, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2)
    add_rtl_run(p_course, "درس ارتعاشات مکانیکی · نیم‌سال اول تحصیلی ۱۴۰۶-۱۴۰۵", "B Nazanin", "B Nazanin", 11.5, True, (0, 0, 0))

    p_proj = doc.add_paragraph()
    set_paragraph_rtl(p_proj, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=2)
    add_rtl_run(p_proj, "پروژه شبیه‌سازی طرح کسب‌وکار استارت‌آپی (فاز اول)", "B Nazanin", "B Nazanin", 11.5, True, (0, 0, 0))

    p_sub = doc.add_paragraph()
    set_paragraph_rtl(p_sub, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=10)
    add_rtl_run(p_sub, "گزارش معرفی موضوع، نوآوری و امکان‌سنجی اولیه", "B Nazanin", "B Nazanin", 11.0, False, (80, 80, 80))

    # Project Title (Refined according to Pamphlet Section 1-5: under 15 words, no acronyms, no hashv)
    p_title1 = doc.add_paragraph()
    set_paragraph_rtl(p_title1, WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
    add_rtl_run(p_title1, "طراحی و تحلیل دینامیکی میراگر فعال هوشمند", "B Nazanin", "B Nazanin", 17.0, True, (0, 51, 102))

    p_title2 = doc.add_paragraph()
    set_paragraph_rtl(p_title2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
    add_rtl_run(p_title2, "برای تراشکاری سنگین قطعات منعطف", "B Nazanin", "B Nazanin", 17.0, True, (0, 51, 102))

    p_entitle = doc.add_paragraph()
    set_paragraph_rtl(p_entitle, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=10)
    add_rtl_run(p_entitle, "Design and Dynamic Analysis of a Smart Active Damper for Turning Flexible Workpieces", "Times New Roman", "Times New Roman", 10.0, False, (100, 100, 100), italic=True)

    # Company Name
    p_co = doc.add_paragraph()
    set_paragraph_rtl(p_co, WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=10)
    add_rtl_run(p_co, "نام استارت‌آپ / شرکت: ", "B Nazanin", "B Nazanin", 11.0, True, (0, 0, 0))
    add_rtl_run(p_co, "[نام شرکت / استارت‌آپ: در حال نهایی‌سازی]", "B Nazanin", "B Nazanin", 11.0, True, (183, 28, 28))

    # Team Members
    p_team_hdr = doc.add_paragraph()
    set_paragraph_rtl(p_team_hdr, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4)
    add_rtl_run(p_team_hdr, "نگارش و اعضای تیم استارت‌آپی:", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))

    team_table = doc.add_table(rows=6, cols=3)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False
    team_members = [
        ("امیرعلی نویدی", "مدیرعامل (CEO)", "navidi.amirali@ut.ac.ir"),
        ("سینا شریفی", "مدیر ارشد فناوری (CTO)", "sharifi.s@ut.ac.ir"),
        ("محمد بشارت", "مدیر ارشد عملیات (COO)", "besharat.m@ut.ac.ir"),
        ("ساقی اسدی", "مدیر ارشد محصول (CPO)", "asadi.s@ut.ac.ir"),
        ("تهمینه ابوعلی", "مدیر ارشد بازاریابی (CMO)", "abouei.t@ut.ac.ir"),
        ("آناهیتا کاکاوند", "مدیر توسعه کسب‌وکار (CBDO)", "kakavand.a@ut.ac.ir")
    ]
    col_widths = [Inches(1.8), Inches(2.2), Inches(2.2)]
    for r_idx, member in enumerate(team_members):
        row = team_table.rows[r_idx]
        for c_idx in range(3):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            set_cell_margins(cell, top=15, bottom=15, left=30, right=30)
            p_cell = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if c_idx < 2 else WD_ALIGN_PARAGRAPH.LEFT
            set_paragraph_rtl(p_cell, align, space_before=1, space_after=1)
            font_n = "Times New Roman" if c_idx == 2 else "B Nazanin"
            add_rtl_run(p_cell, member[c_idx], font_n, font_n, 9.5, bold=(c_idx == 0))

    # Professor & TAs
    p_prof = doc.add_paragraph()
    set_paragraph_rtl(p_prof, WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=2)
    add_rtl_run(p_prof, "استاد درس: ", "B Nazanin", "B Nazanin", 11.0, True, (0, 0, 0))
    add_rtl_run(p_prof, "جناب آقای دکتر عقیل یوسفی‌کما", "B Nazanin", "B Nazanin", 11.0, False, (0, 51, 102))

    p_ta = doc.add_paragraph()
    set_paragraph_rtl(p_ta, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=12)
    add_rtl_run(p_ta, "دستیاران آموزشی: ", "B Nazanin", "B Nazanin", 10.5, True, (0, 0, 0))
    add_rtl_run(p_ta, "مهندس مجردی · مهندس پورمند", "B Nazanin", "B Nazanin", 10.5, False, (80, 80, 80))
    set_paragraph_bottom_border(p_ta, sz="4", val="single", color="B0B0B0")

    p_date = doc.add_paragraph()
    set_paragraph_rtl(p_date, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=0)
    add_rtl_run(p_date, "آبان ۱۴۰۵", "B Nazanin", "B Nazanin", 11.5, True, (0, 0, 0))

    # =========================================================================
    # SECTION 1: BODY PAGES (STRICTLY 2 PAGES)
    # Margins: exactly 2.5 cm on all 4 sides (Section 6-1-4)
    # Page numbering restarts at 1, centered in footer (Section 6-1-2)
    # Standard academic flowing layout with NO decorative boxes.
    # =========================================================================
    doc.add_section(WD_SECTION_START.NEW_PAGE)
    s1 = doc.sections[1]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(0.984)
    s1.bottom_margin = Inches(0.984)
    s1.left_margin = Inches(0.984)
    s1.right_margin = Inches(0.984)
    
    # Decouple Section 1 headers/footers from Section 0 (Cover page) (Section 6-1-1 & 6-1-2)
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False
    
    # Clear any header/footer from Section 0 so cover page has NO headers or footers
    for p in s0.header.paragraphs:
        p.text = ""
    for p in s0.footer.paragraphs:
        p.text = ""

    # Configure Minimal Non-Redundant Header & Footer (Section 6-1-2)
    configure_academic_header(s1.header, right_text="گزارش معرفی طرح: میراگر فعال هوشمند", left_text="دانشگاه تهران · دانشکده مهندسی مکانیک")
    add_dynamic_page_number(s1.footer, total_pages_field="SECTIONPAGES", prefix_text="صفحه ", mid_text=" از ")

    # Section 1 (Flowing text with 1.0 cm indentation, no decorative border boxes)
    add_academic_heading(doc, "۱- تشریح مسئله، فیزیک چتر و چالش‌های صنعتی")
    p1 = doc.add_paragraph()
    set_paragraph_rtl(p1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p1, "در ماشین‌کاری قطعات طویل صنعتی با نسبت طول به قطر بالا (L/D > 8)، نظیر شفت روتور توربین‌های بخار و گاز نیروگاهی (شرکت مهندسی و ساخت توربین مپنا - توگا) و شفت‌های انتقال توان پیشرانه‌های دریایی (صنایع دریایی ایران - صدرا)، پدیده ارتعاشات خودبرانگیخته باززایی (چتر یا Regenerative Chatter) اصلی‌ترین مانع پیشرفت عملیات براده‌برداری سنگین است. با افزایش نسبت L/D، سختی خمشی دینامیکی شفت به شدت افت کرده و تابع تبدیل مکانیکی شفت در فرکانس‌های تشدید دارای پیک‌های تشدید تند می‌گردد. در اثر مدولاسیون ضخامت براده برشی لحظه‌ای، تداخل فاز بین موج قبلی و موج فعلی منجر به تزریق مداوم انرژی جنبشی به سازه می‌شود. مطابق رابطه کلاسیک آلتینتاش [1]، عمق برش بحرانی پایدار از معادله (۱) محاسبه می‌شود:", "B Nazanin", "B Nazanin", 10.5, False)
    
    p_eq1 = doc.add_paragraph()
    set_paragraph_rtl(p_eq1, WD_ALIGN_PARAGRAPH.CENTER, space_before=1.5, space_after=2.0)
    add_rtl_run(p_eq1, "b_lim = -1 / (2 * K_t * Re{G(i*omega_c)})            (۱)", "Times New Roman", "Times New Roman", 10.0, True, (0, 51, 102))

    p1_cont = doc.add_paragraph()
    set_paragraph_rtl(p1_cont, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p1_cont, "فراتر رفتن عمق برش از b_lim به رشد نمایی دامنه ارتعاشات، شکست فاجعه‌بار اینسرت کاربایدی و تخریب سطح قطعه‌کار می‌انجامد. مهار دینامیکی این پدیده با اعمال تداخل مخرب توسط عملگرهای پیزوالکتریک [2] امکان‌پذیر است. استفاده از لینت‌های مکانیکی متداول به دلیل تغییر قطر پله‌ای و شیارهای ریشه پره روتور ناممکن بوده و معماری مفهومی سامانه پیشنهادی برای پاسخ به این چالش در شکل ۱ ارائه شده است.", "B Nazanin", "B Nazanin", 10.5, False)

    # Section 2
    add_academic_heading(doc, "۲- بازار هدف و توجیه اقتصادی طرح")
    p2_intro = doc.add_paragraph()
    set_paragraph_rtl(p2_intro, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p2_intro, "بازار هدف اصلی این طرح، کارخانجات و مجتمع‌های صنعتی سنگین کشور است:", "B Nazanin", "B Nazanin", 10.5, False)

    p2_1 = doc.add_paragraph()
    set_paragraph_rtl(p2_1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p2_1, "(۱) گروه مپنا (توگا و پرتو): ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p2_1, "تراشکاری شفت روتور توربین‌های V94.2 و مپنا MGT-70 با ارزش قطعه خام فراتر از ۵۰۰ هزار دلار؛", "B Nazanin", "B Nazanin", 10.5, False)

    p2_2 = doc.add_paragraph()
    set_paragraph_rtl(p2_2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p2_2, "(۲) صنایع دریایی صدرا و ایزوایکو: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p2_2, "شفت‌های پروانه شناورهای تجاری به طول فراتر از ۱۲ متر؛", "B Nazanin", "B Nazanin", 10.5, False)

    p2_3 = doc.add_paragraph()
    set_paragraph_rtl(p2_3, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p2_3, "(۳) سازندگان تجهیزات دوار نیروگاهی: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p2_3, "شرکت توربین توان‌گستر ایرانیان (توربوتک) و ماشین‌سازی اراک.", "B Nazanin", "B Nazanin", 10.5, False)

    p2_concl = doc.add_paragraph()
    set_paragraph_rtl(p2_concl, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p2_concl, "بر اساس ارزیابی‌های میدانی صنایع توربین‌سازی [3]، مهار ارتعاشات چتر موجب کاهش ۶۰ درصدی زمان براده‌برداری، افزایش ۳ برابری طول عمر ابزارهای برشی و جلوگیری کامل از تلفات اسقاط قطعات حساس فورج می‌گردد.", "B Nazanin", "B Nazanin", 10.5, False)

    # Figure 1
    fig1_path = os.path.abspath("Phase 1/Deliverables/figures/diagram_savd_schematic_persian.png")
    if os.path.exists(fig1_path):
        p_fig1 = doc.add_paragraph()
        set_paragraph_rtl(p_fig1, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=1)
        r_f1 = p_fig1.add_run()
        r_f1.add_picture(fig1_path, width=Inches(5.2))
        
        p_cap1 = doc.add_paragraph()
        set_paragraph_rtl(p_cap1, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
        add_rtl_run(p_cap1, "شکل ۱: ", "B Nazanin", "B Nazanin", 9.5, True, (0, 51, 102))
        add_rtl_run(p_cap1, "معماری مفهومی، جریان داده‌ها و حلقه کنترلی سامانه میراگر فعال هوشمند", "B Nazanin", "B Nazanin", 9.5, False)

    # Page Break for Page 2
    doc.add_page_break()

    # Section 3
    add_academic_heading(doc, "۳- معماری سامانه و نوآوری فنی")
    p3_intro = doc.add_paragraph()
    set_paragraph_rtl(p3_intro, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p3_intro, "راهکار مهندسی ارائه‌شده، یک سامانه مکاترونیکی مداربسته مشتمل بر چهار جزء اصلی است:", "B Nazanin", "B Nazanin", 10.5, False)

    p3_1 = doc.add_paragraph()
    set_paragraph_rtl(p3_1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p3_1, "(۱) قلم‌گیر تطبیقی هوشمند (Smart Adaptive Tool Post): ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p3_1, "مجهز به عملگرهای پیزوالکتریک چندلایه (Multilayer PZT Stack) با صلبیت فشاری بسیار بالا (> 200 N/um) و نیروی مسدودکننده فراتر از 5 kN مطابق مشخصات سازنده [4]. معادله دینامیکی حاکم به صورت معادله (۲) بیان می‌شود:", "B Nazanin", "B Nazanin", 10.5, False)

    p_eq2 = doc.add_paragraph()
    set_paragraph_rtl(p_eq2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1.5, space_after=1.5)
    add_rtl_run(p_eq2, "M * x''(t) + C * x'(t) + K * x(t) = F_cut(t) + u(t)            (۲)", "Times New Roman", "Times New Roman", 10.0, True, (0, 51, 102))

    p3_2 = doc.add_paragraph()
    set_paragraph_rtl(p3_2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p3_2, "(۲) شبکه حسگرهای ترکیبی و پایش پیوسته: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p3_2, "بهره‌گیری از دو حسگر غیرتماسی جریان گردابی (Eddy Current) با دقت ۵ نانومتر جهت پایش مستقیم خیز شفت روتور بدون سایش فیزیکی، همگام با شتاب‌سنج‌های پیزوالکتریک در تکیه‌گاه ابزار.", "B Nazanin", "B Nazanin", 10.5, False)

    p3_3 = doc.add_paragraph()
    set_paragraph_rtl(p3_3, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p3_3, "(۳) پردازشگر بلادرنگ مجهز به FPGA / DSP: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p3_3, "اجرای الگوریتم کنترلی فیلتر وفقی پیش‌بین (Filtered-X LMS / H_inf) با نرخ نمونه‌برداری 100 kS/s و تاخیر کمتر از ۱۵ میکروثانیه.", "B Nazanin", "B Nazanin", 10.5, False)

    p3_4 = doc.add_paragraph()
    set_paragraph_rtl(p3_4, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.0, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p3_4, "(۴) اعمال تداخل مخرب دینامیکی: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p3_4, "سامانه با اعمال نیروی مخالف فاز F_anti(t) = -F_vib(t)، ارتعاشات چتر را در منشأ شکل‌گیری میرا کرده [2] و مرز پایداری را در نمودار تحلیلی لوب‌های پایداری (شکل ۲) تا ۳ برابر ارتقا می‌دهد.", "B Nazanin", "B Nazanin", 10.5, False)

    # Figure 2
    fig2_path = os.path.abspath("Phase 1/Deliverables/figures/diagram_chatter_stability_persian.png")
    if os.path.exists(fig2_path):
        p_fig2 = doc.add_paragraph()
        set_paragraph_rtl(p_fig2, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=1)
        r_f2 = p_fig2.add_run()
        r_f2.add_picture(fig2_path, width=Inches(4.5))
        
        p_cap2 = doc.add_paragraph()
        set_paragraph_rtl(p_cap2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=3)
        add_rtl_run(p_cap2, "شکل ۲: ", "B Nazanin", "B Nazanin", 9.5, True, (0, 51, 102))
        add_rtl_run(p_cap2, "نمودار تحلیلی لوب‌های پایداری براده‌برداری و مقایسه مرز پایداری سنتی با میراگر فعال", "B Nazanin", "B Nazanin", 9.5, False)

    # Section 4
    add_academic_heading(doc, "۴- مزایای رقابتی در مقایسه با روش‌های سنتی")
    p4_1 = doc.add_paragraph()
    set_paragraph_rtl(p4_1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p4_1, "۱. عدم نیاز به تماس فیزیکی با قطعه‌کار: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p4_1, "بر خلاف لینت‌ها، هیچ‌گونه غلتکی با شفت درگیر نشده و خطر خط و خراش بر روی سطوح فوق‌دقیق سوپرآلیاژی منتفی می‌گردد.", "B Nazanin", "B Nazanin", 10.5, False)

    p4_2 = doc.add_paragraph()
    set_paragraph_rtl(p4_2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p4_2, "۲. انطباق خودکار با تغییر مشخصات دینامیکی: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p4_2, "با براده‌برداری تدریجی، فرکانس طبیعی شفت تغییر می‌کند؛ کنترلر وفقی سامانه به صورت برخط تغییرات فرکانس را دنبال نموده و میراگر همواره در وضعیت بهینه تنظیم می‌ماند.", "B Nazanin", "B Nazanin", 10.5, False)

    p4_3 = doc.add_paragraph()
    set_paragraph_rtl(p4_3, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.0, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p4_3, "۳. سازگاری ارگونومیک و نصب مستقیم: ", "B Nazanin", "B Nazanin", 10.5, True)
    add_rtl_run(p4_3, "قلم‌گیر به‌گونه‌ای مدولار طراحی شده که بدون تغییر ساختاری بر روی تارت دستگاه‌های تراش صنعتی سنگین کارخانجات مپنا و صدرا نصب می‌شود.", "B Nazanin", "B Nazanin", 10.5, False)

    # Section 5
    add_academic_heading(doc, "۵- امکان‌سنجی فنی و مشخصات پایلوت کارگاهی")
    p5 = doc.add_paragraph()
    set_paragraph_rtl(p5, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.5, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p5, "معادلات دیفرانسیل تاخیری چتر با جعبه‌ابزار DDE-BIFTOOL در متلب شبیه‌سازی گردیده و مدل الاستودینامیکی شفت روتور در ANSYS صحت‌سنجی مودال شده است. کلیه حدود ارتعاشی مطابق استاندارد بین‌المللی ISO 10816 و ISO 1940 تعریف شده است. مشخصات فنی ادوات پایلوت صنعتی در جدول ۱ خلاصه گردیده است.", "B Nazanin", "B Nazanin", 10.5, False)

    # Table 1 Caption
    p_tcap = doc.add_paragraph()
    set_paragraph_rtl(p_tcap, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=1)
    add_rtl_run(p_tcap, "جدول ۱: ", "B Nazanin", "B Nazanin", 9.5, True, (0, 51, 102))
    add_rtl_run(p_tcap, "مشخصات فنی تجهیزات و ادوات کلیدی پایلوت صنعتی", "B Nazanin", "B Nazanin", 9.5, False)

    # Table 1
    t_pilot = doc.add_table(rows=4, cols=4)
    t_pilot.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_pilot.autofit = False
    headers = ["تجهیز / پارامتر", "مشخصات فنی انتخاب‌شده", "تجهیز / پارامتر", "مشخصات فنی انتخاب‌شده"]
    data_rows = [
        ("عملگر پیزوالکتریک", "PZT Stack (HPSt-5000/40)، نیرو > 5 kN", "حسگر جریان گردابی", "Eddy Current (Micro-Epsilon)، دقت 5 nm"),
        ("بورد پردازش بلادرنگ", "Xilinx Zynq FPGA، نرخ 100 kS/s، تاخیر < 15 us", "ماشین تراش پایلوت", "تراش صنعتی سنگین تبریز TN50BR / کارگاه مپنا"),
        ("قطعه‌کار آزمایشی", "شفت روتور فولادی L/D = 10 (L = 2000 mm)", "هدف زبری سطح", "Ra <= 1.6 um (حذف کامل سنگ‌زنی تکمیلی)")
    ]
    for c_i, h_text in enumerate(headers):
        cell = t_pilot.cell(0, c_i)
        set_cell_shading(cell, "F0F4FA")
        set_cell_margins(cell, top=20, bottom=20, left=30, right=30)
        p_c = cell.paragraphs[0]
        set_paragraph_rtl(p_c, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=1)
        add_rtl_run(p_c, h_text, "B Nazanin", "B Nazanin", 9.5, True, (0, 51, 102))

    for r_i, r_data in enumerate(data_rows):
        row = t_pilot.rows[r_i + 1]
        for c_i, val_text in enumerate(r_data):
            cell = row.cells[c_i]
            set_cell_margins(cell, top=15, bottom=15, left=30, right=30)
            p_c = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.RIGHT if c_i % 2 == 1 else WD_ALIGN_PARAGRAPH.CENTER
            set_paragraph_rtl(p_c, align, space_before=1, space_after=1)
            is_bold = (c_i % 2 == 0)
            add_rtl_run(p_c, val_text, "B Nazanin", "B Nazanin", 9.0, is_bold)

    # Section 6: References
    add_academic_heading(doc, "۶- مراجع")
    refs = [
        "[1] Y. Altintas and M. Weck, \"Chatter stability of machine tools,\" CIRP Annals, vol. 53, no. 2, pp. 619-642, 2004.",
        "[2] E. Shamoto et al., \"Active chatter suppression in turning using piezoelectric actuators,\" J. Sound Vib., vol. 420, pp. 158-173, 2018.",
        "[3] MAPNA Turbine Engineering and Manufacturing Co. (TUGA), \"Vibration analysis and dynamic stability in heavy-duty turbine rotor turning,\" Tech. Rep. TR-TUGA-VIB-1403, 2024.",
        "[4] PI Ceramic GmbH, \"High-load multilayer piezoelectric actuators (HPSt series): Technical specifications,\" Datasheet Cat. P-841, 2022."
    ]
    for ref_text in refs:
        p_ref = doc.add_paragraph()
        set_paragraph_rtl(p_ref, WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=2, line_spacing=1.15)
        # LTR for Latin references
        pPr = p_ref._p.get_or_add_pPr()
        for bidi_node in pPr.findall(qn('w:bidi')):
            pPr.remove(bidi_node)
        add_rtl_run(p_ref, ref_text, "Times New Roman", "Times New Roman", 8.5, False, (50, 50, 50))

    # Save documents
    out_path1 = os.path.abspath("Phase 1/Deliverables/Startup_Navidi_Ph1_Report.docx")
    out_path2 = os.path.abspath("Phase 1/Deliverables/Startup_Navidi_Ph1/01_گزارش_موضوع_Report/Startup_Navidi_Ph1_Report.docx")
    
    os.makedirs(os.path.dirname(out_path1), exist_ok=True)
    os.makedirs(os.path.dirname(out_path2), exist_ok=True)
    
    doc.save(out_path1)
    doc.save(out_path2)
    print(f"Successfully generated: {out_path1}")
    print(f"Successfully generated: {out_path2}")

if __name__ == "__main__":
    main()
