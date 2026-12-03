# -*- coding: utf-8 -*-
"""
Script to build the official University of Tehran Phase 1 RFP Document (.docx)
Strictly compliant with University of Tehran Academic Guidelines (Pamphlet.pdf)
and the official RFP template under Prof. Aghil Yousefi-Koma (School of Mechanical Engineering).

Key specifications from Pamphlet.pdf:
- Section 1-5: Concise, precise, non-wordy title (<15 words, no acronyms in Persian title, no hashv).
- Section 2-1-8: Elimination of hashv (pleonasms, redundant modifiers, slash redundancies).
- Section 6-1-1: Cover page with UT crest, institutional naming, large bold title, team roles, supervisor, date.
- Section 6-1-2: Page numbering starting at 1 on RFP form pages, centered in footer in Persian numerals via dynamic Word XML fields.
                 Minimal running headers without redundant course details or professor names.
- Section 6-1-4: Margins exactly 2.5 cm on all 4 sides. No decorative border frames or boxes.
- Section 6-1-6: First-line indentation of 1.0 cm on all body narrative paragraphs.
- Section 6-2: Primary Persian font B Nazanin, English font Times New Roman, bold titles B Titr / B Nazanin Bold.

Group Lead & CEO: Amirali Navidi
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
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

def set_paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=1, line_spacing=1.18, first_line_indent_cm=0.0):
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
        indPr.set(qn('w:firstLine'), str(int(first_line_indent_cm * 567)))
        pPr.append(indPr)

def add_rtl_run(p, text, font_name="B Nazanin", cs_font="B Nazanin", size_pt=10.0, bold=False, color_rgb=(0,0,0), italic=False):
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

def clear_cell(cell):
    p = cell.paragraphs[0]
    p.text = ""
    for extra_p in cell.paragraphs[1:]:
        p_elem = extra_p._element
        p_elem.getparent().remove(p_elem)
    return p

def configure_academic_header(header, right_text, left_text="دانشگاه تهران · دانشکده مهندسی مکانیک"):
    for p in header.paragraphs:
        p.text = ""
    tbl = header.add_table(rows=1, cols=2, width=Inches(6.3))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    tblBdr = parse_xml(f'<w:tblBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="2" w:color="003366"/><w:top w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>')
    tblPr.append(tblBdr)
    
    c_r = tbl.cell(0, 0)
    c_r.width = Inches(3.6)
    set_cell_margins(c_r, top=0, bottom=20, left=0, right=0)
    p_r = c_r.paragraphs[0]
    set_paragraph_rtl(p_r, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=0)
    add_rtl_run(p_r, right_text, "B Nazanin", "B Nazanin", 8.5, True, (80, 80, 80))
    
    c_l = tbl.cell(0, 1)
    c_l.width = Inches(2.7)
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
    t_t.text = '3' if total_pages_field == "SECTIONPAGES" else '4'
    r_tot.append(t_t)
    fld_tot.append(r_tot)
    p._p.append(fld_tot)

def main():
    doc = docx.Document()
    
    # Section 0: Formal RFP Cover Page (صفحه روی جلد RFP)
    s0 = doc.sections[0]
    s0.page_width = Inches(8.27)
    s0.page_height = Inches(11.69)
    s0.top_margin = Inches(0.984) # exactly 2.5 cm
    s0.bottom_margin = Inches(0.984)
    s0.left_margin = Inches(0.984)
    s0.right_margin = Inches(0.984)
    s0.different_first_page_header_footer = True
    
    logo_path = os.path.abspath("Phase 1/Deliverables/figures/ut_logo.png")
    if not os.path.exists(logo_path):
        logo_path = os.path.abspath("Shared Assets/figures/ut_logo.png")

    # Cover Page Content
    p_logo = doc.add_paragraph()
    set_paragraph_rtl(p_logo, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=6)
    if os.path.exists(logo_path):
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, height=Inches(0.95))

    p_inst = doc.add_paragraph()
    set_paragraph_rtl(p_inst, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=2)
    add_rtl_run(p_inst, "دانشگاه تهران", "B Titr", "B Titr", 16.0, True, (0, 51, 102))

    p_fac = doc.add_paragraph()
    set_paragraph_rtl(p_fac, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=2)
    add_rtl_run(p_fac, "دانشکدگان فنی · دانشکده مهندسی مکانیک", "B Nazanin", "B Nazanin", 13.0, True, (0, 51, 102))

    p_cast = doc.add_paragraph()
    set_paragraph_rtl(p_cast, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=6)
    add_rtl_run(p_cast, "مرکز سیستم‌ها و فناوری‌های پیشرفته (CAST)", "B Nazanin", "B Nazanin", 11.5, True, (60, 60, 60))
    set_paragraph_bottom_border(p_cast, sz="6", val="single", color="003366")

    p_course = doc.add_paragraph()
    set_paragraph_rtl(p_course, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2)
    add_rtl_run(p_course, "درس ارتعاشات مکانیکی · نیم‌سال اول تحصیلی ۱۴۰۶-۱۴۰۵", "B Nazanin", "B Nazanin", 11.5, True, (0, 0, 0))

    p_proj = doc.add_paragraph()
    set_paragraph_rtl(p_proj, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=2)
    add_rtl_run(p_proj, "پروژه شبیه‌سازی طرح کسب‌وکار استارت‌آپی (فاز اول)", "B Nazanin", "B Nazanin", 11.5, True, (0, 0, 0))

    p_sub = doc.add_paragraph()
    set_paragraph_rtl(p_sub, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=12)
    add_rtl_run(p_sub, "درخواست ارائه پیشنهاد (Request For Proposal - RFP)", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))

    # Title compliant with Pamphlet Section 1-5 (under 15 words, non-wordy, no acronyms in Persian title)
    p_title1 = doc.add_paragraph()
    set_paragraph_rtl(p_title1, WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
    add_rtl_run(p_title1, "طراحی و ساخت میراگر فعال هوشمند", "B Nazanin", "B Nazanin", 17.0, True, (0, 51, 102))

    p_title2 = doc.add_paragraph()
    set_paragraph_rtl(p_title2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
    add_rtl_run(p_title2, "برای تراشکاری قطعات منعطف", "B Nazanin", "B Nazanin", 17.0, True, (0, 51, 102))

    p_entitle = doc.add_paragraph()
    set_paragraph_rtl(p_entitle, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=10)
    add_rtl_run(p_entitle, "Request for Proposal: Design and Fabrication of a Smart Active Damper for Turning Flexible Workpieces", "Times New Roman", "Times New Roman", 10.0, False, (100, 100, 100), italic=True)

    p_org = doc.add_paragraph()
    set_paragraph_rtl(p_org, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=2)
    add_rtl_run(p_org, "سازمان کارفرما / متقاضی صنعتی: ", "B Nazanin", "B Nazanin", 10.5, True, (0, 0, 0))
    add_rtl_run(p_org, "شرکت مهندسی و ساخت توربین مپنا (توگا) با همکاری صنایع دریایی صدرا", "B Nazanin", "B Nazanin", 10.5, False, (0, 51, 102))

    p_docid = doc.add_paragraph()
    set_paragraph_rtl(p_docid, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=6)
    add_rtl_run(p_docid, "شماره سند: RFP-VIB-1405-01  |  تاریخ انتشار: ۱۴۰۵/۰۸/۰۱  |  مهلت تحویل: ۱۴۰۵/۰۸/۲۵", "B Nazanin", "B Nazanin", 9.5, True, (50, 50, 50))

    p_co = doc.add_paragraph()
    set_paragraph_rtl(p_co, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=10)
    add_rtl_run(p_co, "نام استارت‌آپ پیشنهاد دهنده: ", "B Nazanin", "B Nazanin", 10.5, True, (0, 0, 0))
    add_rtl_run(p_co, "[نام شرکت / استارت‌آپ: در حال نهایی‌سازی]", "B Nazanin", "B Nazanin", 10.5, True, (183, 28, 28))

    p_team_hdr = doc.add_paragraph()
    set_paragraph_rtl(p_team_hdr, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4)
    add_rtl_run(p_team_hdr, "مشخصات تیم پیشنهاد دهنده (استارت‌آپ):", "B Nazanin", "B Nazanin", 10.5, True, (0, 51, 102))

    team_table = doc.add_table(rows=6, cols=3)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False
    team_members = [
        ("امیرعلی نویدی", "مدیرعامل (CEO)", "navidi.amirali@ut.ac.ir"),
        ("سینا شریفی", "مدیر ارشد فناوری (CTO)", "sharifi.s@ut.ac.ir"),
        ("محمد بشارت", "مدیر ارشد عملیات (COO)", "besharat.m@ut.ac.ir"),
        ("ساقی اسدی", "مدیر ارشد محصول (CPO)", "asadi.s@ut.ac.ir"),
        ("تهمینه ابوعلی", "مدیر ارشد بازاریابی (CMO)", "abouei.t@ut.ac.ir"),
        ("آناهیتا کاکاوند", "مدیر توسعه کسب‌وکار (CBDO)", "kakavand.a@ut.ac.ir"),
    ]
    for r_idx, (m_name, m_role, m_mail) in enumerate(team_members):
        row = team_table.rows[r_idx]
        for c_idx, text_val in enumerate([m_name, m_role, m_mail]):
            cell = row.cells[c_idx]
            cell.width = Inches(2.1)
            p_cell = cell.paragraphs[0]
            set_paragraph_rtl(p_cell, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=1)
            font_nm = "Times New Roman" if "@" in text_val else "B Nazanin"
            add_rtl_run(p_cell, text_val, font_nm, "B Nazanin", 9.0, bold=(c_idx == 0))

    p_prof = doc.add_paragraph()
    set_paragraph_rtl(p_prof, WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=2)
    add_rtl_run(p_prof, "استاد درس: ", "B Nazanin", "B Nazanin", 10.5, True, (0, 0, 0))
    add_rtl_run(p_prof, "جناب آقای دکتر عقیل یوسفی‌کما", "B Nazanin", "B Nazanin", 10.5, True, (0, 51, 102))

    p_ta = doc.add_paragraph()
    set_paragraph_rtl(p_ta, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=8)
    add_rtl_run(p_ta, "دستیاران آموزشی: مهندس مجردی · مهندس پورمند", "B Nazanin", "B Nazanin", 9.5, False, (60, 60, 60))
    set_paragraph_bottom_border(p_ta, sz="4", val="single", color="B0B0B0")

    p_date = doc.add_paragraph()
    set_paragraph_rtl(p_date, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=0)
    add_rtl_run(p_date, "آبان ۱۴۰۵", "B Nazanin", "B Nazanin", 11.0, True, (0, 0, 0))

    # ==================== SECTION 1: RFP FORM BODY ====================
    doc.add_section(WD_SECTION_START.NEW_PAGE)
    s1 = doc.sections[1]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(0.984) # 2.5 cm
    s1.bottom_margin = Inches(0.984)
    s1.left_margin = Inches(0.984)
    s1.right_margin = Inches(0.984)

    # Decouple Section 1 header & footer from Section 0 (Cover page) (Section 6-1-1 & 6-1-2)
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False
    
    # Ensure Section 0 (Cover page) has NO header and NO footer
    for p in s0.header.paragraphs:
        p.text = ""
    for p in s0.footer.paragraphs:
        p.text = ""

    # Configure Minimal Non-Redundant Header & Footer (Section 6-1-2)
    configure_academic_header(s1.header, right_text="درخواست ارائه پیشنهاد: میراگر فعال هوشمند", left_text="دانشگاه تهران · دانشکده مهندسی مکانیک")
    add_dynamic_page_number(s1.footer, total_pages_field="SECTIONPAGES", prefix_text="صفحه ", mid_text=" از ")

    # Build the official RFP table
    table = doc.add_table(rows=11, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Row 0: Header (3 columns)
    c0 = table.cell(0, 0)
    p0 = clear_cell(c0)
    set_paragraph_rtl(p0, WD_ALIGN_PARAGRAPH.CENTER)
    add_rtl_run(p0, "گروه مپنا (شرکت مهندسی و ساخت توربین مپنا - توگا)\nصنایع دریایی ایران (صدرا)", "B Nazanin", "B Nazanin", 9.0, True, (0, 51, 102))
    p0_sub = c0.add_paragraph()
    set_paragraph_rtl(p0_sub, WD_ALIGN_PARAGRAPH.CENTER)
    add_rtl_run(p0_sub, "(کارفرمای صنعتی / سازمان درخواست‌کننده)", "B Nazanin", "B Nazanin", 8.0, False, (100, 100, 100))
    set_cell_shading(c0, "F0F4F8")
    set_cell_margins(c0, 50, 50, 60, 60)

    c1 = table.cell(0, 1)
    p1 = clear_cell(c1)
    set_paragraph_rtl(p1, WD_ALIGN_PARAGRAPH.CENTER)
    add_rtl_run(p1, "فرم درخواست ارائه پیشنهاد (RFP)", "B Nazanin", "B Nazanin", 11.5, True, (0, 32, 96))
    p1_sub = c1.add_paragraph()
    set_paragraph_rtl(p1_sub, WD_ALIGN_PARAGRAPH.CENTER)
    add_rtl_run(p1_sub, "درس ارتعاشات مکانیکی · دانشکده مهندسی مکانیک دانشگاه تهران", "B Nazanin", "B Nazanin", 8.5, False, (60, 60, 60))
    set_cell_shading(c1, "E9EFF5")
    set_cell_margins(c1, 50, 50, 60, 60)

    c2 = table.cell(0, 2)
    p2 = clear_cell(c2)
    set_paragraph_rtl(p2, WD_ALIGN_PARAGRAPH.RIGHT)
    add_rtl_run(p2, "شماره سند: ", "B Nazanin", "B Nazanin", 8.5, True)
    add_rtl_run(p2, "RFP-VIB-1405-01\n", "Times New Roman", "Times New Roman", 8.5, False)
    add_rtl_run(p2, "تاریخ انتشار: ", "B Nazanin", "B Nazanin", 8.5, True)
    add_rtl_run(p2, "۱۴۰۵/۰۸/۰۱\n", "B Nazanin", "B Nazanin", 8.5, False)
    add_rtl_run(p2, "مهلت تحویل: ", "B Nazanin", "B Nazanin", 8.5, True)
    add_rtl_run(p2, "۱۴۰۵/۰۸/۲۵\n", "B Nazanin", "B Nazanin", 8.5, False)
    add_rtl_run(p2, "پیوست: ", "B Nazanin", "B Nazanin", 8.5, True)
    add_rtl_run(p2, "دارد (اسناد فنی)", "B Nazanin", "B Nazanin", 8.0, False)
    set_cell_shading(c2, "F0F4F8")
    set_cell_margins(c2, 50, 50, 60, 60)

    # Helper function to merge row across 3 columns
    def merge_row(row_idx):
        row = table.rows[row_idx]
        a = row.cells[0]
        for c in row.cells[1:]:
            a.merge(c)
        return a

    # Row 1: Title & Classification (Refined: non-redundant title)
    c_title = merge_row(1)
    p = clear_cell(c_title)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۱. عنوان و طبقه‌بندی پروژه\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    add_rtl_run(p, "- عنوان پروژه به فارسی: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "طراحی و ساخت میراگر فعال هوشمند برای تراشکاری قطعات منعطف\n", "B Nazanin", "B Nazanin", 9.5, False)
    add_rtl_run(p, "- عنوان پروژه به انگلیسی: ", "B Nazanin", "B Nazanin", 9.0, True)
    add_rtl_run(p, "Design of a Smart Active Damper for Turning Flexible Workpieces\n", "Times New Roman", "Times New Roman", 9.0, False)
    add_rtl_run(p, "- نام استارت‌آپ / شرکت: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "[نام شرکت / استارت‌آپ: در حال نهایی‌سازی]\n", "B Nazanin", "B Nazanin", 9.5, True, (180, 40, 0))
    add_rtl_run(p, "- ماهیت پروژه: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "کاربردی - توسعه‌ای (طراحی مهندسی، مدل‌سازی تحلیلی/عددی دینامیک ارتعاشات و ساخت تجهیز مکاترونیکی)\n", "B Nazanin", "B Nazanin", 9.5, False)
    add_rtl_run(p, "- مقیاس پروژه: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "شبیه‌سازی دینامیکی، امکان‌سنجی آزمایشگاهی و آماده‌سازی پایلوت نیمه‌صنعتی", "B Nazanin", "B Nazanin", 9.5, False)
    set_cell_margins(c_title, 50, 50, 70, 70)

    # Row 2: Proponent Specifications & Team Roles
    c_prop = merge_row(2)
    p = clear_cell(c_prop)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۲. مشخصات پیشنهاد دهنده\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    add_rtl_run(p, "- نام و نام خانوادگی سرگروه: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "امیرعلی نویدی (مدیرعامل / CEO) | مقطع و رشته: کارشناسی مهندسی مکانیک | دانشگاه: دانشگاه تهران - دانشکده مهندسی مکانیک\n", "B Nazanin", "B Nazanin", 9.5, False)
    add_rtl_run(p, "- راه‌های ارتباطی: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "تلفن همراه و ثابت: 0912-000-0000 | 021-6111-9999 | رایانامه: navidi.amirali@ut.ac.ir\n", "B Nazanin", "B Nazanin", 9.0, False)
    add_rtl_run(p, "- آدرس محل استقرار: ", "B Nazanin", "B Nazanin", 9.5, True)
    add_rtl_run(p, "تهران، پردیس شماره ۲ دانشکدگان فنی دانشگاه تهران، آزمایشگاه سیستم‌ها و فناوری‌های پیشرفته (CAST)\n", "B Nazanin", "B Nazanin", 9.0, False)
    add_rtl_run(p, "- ترکیب اعضای تیم پروژه و تفکیک مسئولیت‌ها:\n", "B Nazanin", "B Nazanin", 9.5, True)
    roles_text = (
        "  ۱) امیرعلی نویدی (مدیرعامل / CEO): هماهنگی کلان، یکپارچه‌سازی سیستم مکاترونیکی و مدیریت برنامه زمانی\n"
        "  ۲) سینا شریفی (مدیر ارشد فناوری / CTO): انتخاب و ادغام سنسورهای پایش بلادرنگ ادی‌کارنت و ابزاردقیق الکترونیکی\n"
        "  ۳) محمد بشارت (مدیر ارشد عملیات / COO): فرآیندهای براده‌برداری، تحلیل عملیات کارگاهی و تعامل صنعتی با مپنا و صدرا\n"
        "  ۴) ساقی اسدی (مدیر ارشد محصول / CPO): دینامیک سازه‌ای، تحلیل مودال ANSYS، استخراج پایداری و مدل ارتعاشی\n"
        "  ۵) تهمینه ابوعلی (مدیر ارشد بازاریابی / CMO): مطالعات اقتصادی، ارزیابی بازار تجهیزات ابزاردقیق دوار و تعاملات صنعتی\n"
        "  ۶) آناهیتا کاکاوند (مدیر توسعه کسب‌وکار / CBDO): تحلیل هزینه-فایده، تأمین منابع مالی، استراتژی تجاری‌سازی و قراردادها\n"
    )
    add_rtl_run(p, roles_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_prop, 50, 50, 70, 70)

    # Row 3: Project Summary (Formatted with 1.0 cm first-line indentation on narrative paragraphs)
    c_prob = merge_row(3)
    p_h3 = clear_cell(c_prob)
    set_paragraph_rtl(p_h3, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p_h3, "۳. خلاصه پروژه (بیان و تشریح مسئله)", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    
    p_p1 = c_prob.add_paragraph()
    set_paragraph_rtl(p_p1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=2, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p_p1, "در ماشین‌کاری قطعات طویل صنعتی با نسبت طول به قطر بالا (L/D > 8)، نظیر شفت روتور توربین‌های بخار و گاز نیروگاهی (شرکت مهندسی و ساخت توربین مپنا - توگا) و شفت‌های انتقال توان پروانه کشتی (صنایع دریایی ایران - صدرا)، پدیده ارتعاشات خودبرانگیخته باززایی (چتر یا Regenerative Chatter) اصلی‌ترین چالش و گلوگاه ساخت است. به علت انعطاف‌پذیری سازه در مقطع میانی شفت، دامنه ارتعاشات در حین تراشکاری به صورت ناپایدار رشد کرده و منجر به موج‌دار شدن شدید سطح، شکست اینسرت‌های کاربایدی و توقف مکرر فرآیند تولید می‌شود. استفاده از لینت‌های مکانیکی سنتی به دلیل تغییرات قطر پله‌ای، هندسه مخروطی و وجود شیارهای طولی و شعاعی ریشه پره‌ها ناممکن است.", "B Nazanin", "B Nazanin", 9.5, False)
    
    p_p2 = c_prob.add_paragraph()
    set_paragraph_rtl(p_p2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=2, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p_p2, "راهکار ارائه‌شده در این پروژه، توسعه سامانه میراگر فعال هوشمند ارتعاشات (SAVD) مبتنی بر یک قلم‌گیر هوشمند (Smart Tool Post) است. در این سامانه، انحرافات الاستیک و ارتعاشات قطعه‌کار توسط حسگرهای غیرتماسی جریان گردابی (Eddy Current) و شتاب‌سنج‌های پیزوالکتریک به صورت بلادرنگ اندازه‌گیری شده و پردازشگر FPGA با تأخیر کمتر از ۱۵ میکروثانیه، نیروی مخالف فاز F_anti(t) = -F_vib(t) را توسط عملگرهای پیزوالکتریک چندلایه اعمال می‌نماید تا پدیده چتر در نطفه میرا گردد.", "B Nazanin", "B Nazanin", 9.5, False)
    set_cell_margins(c_prob, 50, 50, 70, 70)

    # Row 4: Research Necessity & Objectives (with first-line indentation on intro)
    c_obj = merge_row(4)
    p_h4 = clear_cell(c_obj)
    set_paragraph_rtl(p_h4, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p_h4, "۴. ضرورت تحقیق و اهداف کمی و کیفی پروژه", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    
    p_obj_intro = c_obj.add_paragraph()
    set_paragraph_rtl(p_obj_intro, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=2, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p_obj_intro, "ضرورت اجرای این طرح ناشی از گلوگاه بودن فرآیند براده‌برداری نهایی روتورهای فوق‌حساس نیروگاهی در کشور و وابستگی شدید به ماشین‌ابزارهای بسیار سنگین است. اهداف تفکیک‌شده به شرح زیر است:", "B Nazanin", "B Nazanin", 9.5, False)
    
    p_obj_items = c_obj.add_paragraph()
    set_paragraph_rtl(p_obj_items, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2, line_spacing=1.18)
    obj_items_text = (
        "- اهداف کمی و عملکردی:\n"
        "  ۱) کاهش دامنه ارتعاشات چتر ناشی از براده‌برداری به میزان حداقل ۷۵ درصد در شرایط بحرانی ماشین‌کاری شفت‌های L/D > 8.\n"
        "  ۲) افزایش عمق برش بحرانی پایدار (blim) به میزان حداقل ۳۰۰ درصد (۳ برابر شدن آستانه ناپایداری لوب‌های پایداری).\n"
        "  ۳) دستیابی به زبری سطح نهایی مطابق استاندارد شفت‌های دوار توربین (Ra <= 1.6 µm) بدون نیاز به عملیات سنگ‌زنی تکمیلی.\n"
        "  ۴) زمان پاسخ‌دهی و تأخیر کل حلقه بسته کنترلی کمتر از ۱۵ میکروثانیه در فرکانس‌های ارتعاشی تا 1.5 kHz.\n"
        "- اهداف کیفی و راهبردی:\n"
        "  ۱) بومی‌سازی دانش فنی و فناوری طراحی قلم‌گیرهای هوشمند فعال در داخل کشور و بی‌اثر کردن تحریم‌های ماشین‌ابزارهای دقیق.\n"
        "  ۲) حذف ریسک خطای انسانی و آسیب‌های فیزیکی ناشی از تماس لینت‌های مکانیکی با بدنه روتورهای توربینی مپنا توگا.\n"
        "  ۳) قابلیت انطباق نرم‌افزاری با انواع دستگاه‌های تراش صنعتی CNC سنگین موجود بدون دستکاری ساختار مکانیکی ماشین."
    )
    add_rtl_run(p_obj_items, obj_items_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_obj, 50, 50, 70, 70)

    # Row 5: Methodology & Phases
    c_method = merge_row(5)
    p = clear_cell(c_method)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۵. مراحل اجرایی و متدولوژی انجام کار (WBS)\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    method_text = (
        "متدولوژی پروژه در قالب ۵ فاز اجرایی منسجم به شرح جدول زیر طراحی شده است:\n"
        "- فاز ۱: شناخت و مدل‌سازی مودال - آزمون مودال تجربی (EMA)، اندازه‌گیری FRF و شبیه‌سازی الاستودینامیکی در ANSYS (خروجی: گزارش ماتریس سختی و مودهای شفت).\n"
        "- فاز ۲: شبیه‌سازی دینامیک چتر - شبیه‌سازی معادلات تأخیری (DDE)، رسم لوب‌های پایداری و طراحی کنترلر وفقی LMS (خروجی: کدهای سیمولینک و الگوریتم کنترل).\n"
        "- فاز ۳: طراحی قلم‌گیر فعال - طراحی مکانیزم انعطاف‌پذیر (Flexure)، تحلیل تنش و انتخاب عملگر پیزواستک 5 kN (خروجی: نقشه‌های ساخت CAD/CAM قلم‌گیر).\n"
        "- فاز ۴: ادغام سخت‌افزار در حلقه - برنامه‌نویسی بورد FPGA، راه‌اندازی سنسورهای ادی‌کارنت و آزمون پایداری HIL (خروجی: پروتوتایپ آزمایشگاهی کالیبره‌شده).\n"
        "- فاز ۵: تست صنعتی و صحه‌گذاری - تراشکاری تجربی روی دستگاه تراش سنگین، پایش ارتعاشات ISO 10816 و صحه‌گذاری (خروجی: گزارش عملکرد و تأییدیه صنعتی)."
    )
    add_rtl_run(p, method_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_method, 50, 50, 70, 70)

    # Row 6: Background & References (with first-line indentation on paragraphs)
    c_bg = merge_row(6)
    p_h6 = clear_cell(c_bg)
    set_paragraph_rtl(p_h6, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p_h6, "۶. سوابق تحقیقاتی یا اجرایی در ارتباط با موضوع پروژه", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    
    bg_items = [
        ("۱. ادبیات علمی پیشگام: ", "تحقیقات پروفسور یوسف آلتینتاش (Altintas & Weck, 2004) در مدل‌سازی پایداری تراشکاری و مقالات معتبر ژورنال JSV در زمینه کنترل فعال ارتعاشات چتر با عملگرهای پیزوالکتریک (Ref01 و Ref02 در پوشه پیوست)."),
        ("۲. تجارب دانشگاهی تیم: ", "سابقه تیم در آزمایشگاه ارتعاشات و سیستم‌های دینامیکی پیشرفته (CAST) دانشگاه تهران در شبیه‌سازی ارتعاشات سیستم‌های پیوسته، تحلیل مودال تجربی و پیاده‌سازی کنترل‌کننده‌های بلادرنگ بر روی بوردهای FPGA."),
        ("۳. تعامل با بخش صنعت: ", "بازدیدهای میدانی و بررسی گلوگاه‌های تراشکاری روتورها در کارخانجات مپنا توگا و شرکت صدرا.")
    ]
    for b_title, b_desc in bg_items:
        p_b = c_bg.add_paragraph()
        set_paragraph_rtl(p_b, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=1.5, line_spacing=1.18, first_line_indent_cm=1.0)
        add_rtl_run(p_b, b_title, "B Nazanin", "B Nazanin", 9.0, True)
        add_rtl_run(p_b, b_desc, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_bg, 50, 50, 70, 70)

    # Row 7: Timeline (Concise non-redundant title)
    c_time = merge_row(7)
    p = clear_cell(c_time)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۷. زمان اجرا و برنامه زمان‌بندی پروژه\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    time_text = (
        "- ماه ۱ تا ۲: مدل‌سازی الاستودینامیکی شفت روتور، استخراج توابع تبدیل ارتعاشی و تحلیل مودال (پیشرفت تجمعی: ۲۰ درصد)\n"
        "- ماه ۳ تا ۴: شبیه‌سازی پدیده چتر در متلب/سیمولینک، استخراج دیاگرام لوب‌های پایداری و الگوریتم کنترل (پیشرفت تجمعی: ۴۵ درصد)\n"
        "- ماه ۵ تا ۶: طراحی تفصیلی و ساخت مکانیکی قلم‌گیر هوشمند تطبیقی و آماده‌سازی محرک پیزوالکتریک (پیشرفت تجمعی: ۷۰ درصد)\n"
        "- ماه ۷: پیاده‌سازی الگوریتم روی بورد بلادرنگ FPGA، یکپارچه‌سازی سنسورهای ادی‌کارنت و آزمون HIL (پیشرفت تجمعی: ۸۵ درصد)\n"
        "- ماه ۸ تا ۹: انجام آزمون‌های ماشین‌کاری آزمایشی و پایلوت در کارگاه مپنا توگا و صدرا و تدوین مستندات نهایی (پیشرفت تجمعی: ۱۰۰ درصد)"
    )
    add_rtl_run(p, time_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_time, 50, 50, 70, 70)

    # Row 8: Budget Breakdown (Concise non-redundant title)
    c_cost = merge_row(8)
    p = clear_cell(c_cost)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۸. حدود قیمت پیشنهادی و برآورد تفکیکی هزینه\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    cost_text = (
        "برآورد هزینه‌های اجرای کامل پروژه به شرح زیر است:\n"
        "  ۱) هزینه‌های پرسنلی و مهندسی (۶ نفر متخصص طی ۹ ماه): ۴۲۰ میلیون تومان (۳۱/۱ درصد)\n"
        "  ۲) تجهیزات الکترونیکی و ابزاردقیق (سنسورهای ادی‌کارنت، استک‌های پیزو توان‌بالا، بورد FPGA): ۵۸۰ میلیون تومان (۴۳/۰ درصد)\n"
        "  ۳) ساخت مکانیکی دقیق قلم‌گیر هوشمند (ماشین‌کاری Wire-EDM، ساخت مکانیزم فلکژر فولادی): ۱۸۰ میلیون تومان (۱۳/۳ درصد)\n"
        "  ۴) هزینه زمان تست و ماشین‌کاری کارگاهی روی تراش‌های سنگین صنعتی در مپنا توگا و صدرا: ۱۱۰ میلیون تومان (۸/۱ درصد)\n"
        "  ۵) آزمون‌های استاندارد دینامیکی، کالیبراسیون سنسورها، استهلاک ابزار، بیمه و هزینه‌های پیش‌بینی‌نشده: ۶۰ میلیون تومان (۴/۵ درصد)\n"
        "- مجموع کل هزینه برآوردشده جهت اجرای کامل پروژه: ۱,۳۵۰,۰۰۰,۰۰۰ تومان (یک میلیارد و سیصد و پنجاه میلیون تومان)"
    )
    add_rtl_run(p, cost_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_cost, 50, 50, 70, 70)

    # Row 9: Reviewers
    c_ref = merge_row(9)
    p = clear_cell(c_ref)
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p, "۹. مشخصات داوران و کارشناسان پیشنهادی طرح\n", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    ref_text = (
        "۱) جناب آقای دکتر عقیل یوسفی‌کما (استاد تمام دانشکده مهندسی مکانیک دانشگاه تهران) - حوزه ارزیابی: سیستم‌های دینامیکی پیشرفته، ارتعاشات و مکاترونیک\n"
        "۲) عضو محترم هیئت علمی ساخت (دانشیار دانشکده مهندسی مکانیک دانشگاه تهران) - حوزه ارزیابی: دینامیک ماشین‌ابزار، براده‌برداری و فرآیندهای ساخت\n"
        "۳) کارشناس ارشد مهندسی ساخت (مدیر فناوری مپنا توگا) - حوزه ارزیابی: ماشین‌کاری سنگین روتورها، قابلیت اطمینان و آزمون صنعتی"
    )
    add_rtl_run(p, ref_text, "B Nazanin", "B Nazanin", 9.0, False)
    set_cell_margins(c_ref, 50, 50, 70, 70)

    # Row 10: Acceptance Criteria & Commitment (with first-line indent on commitment)
    c_commit = merge_row(10)
    p_h10 = clear_cell(c_commit)
    set_paragraph_rtl(p_h10, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2)
    add_rtl_run(p_h10, "۱۰. معیارهای پذیرش خروجی‌ها و تعهدات رسمی پیشنهاد دهنده", "B Nazanin", "B Nazanin", 11.0, True, (0, 51, 102))
    
    p_crit = c_commit.add_paragraph()
    set_paragraph_rtl(p_crit, WD_ALIGN_PARAGRAPH.RIGHT, space_before=1, space_after=2, line_spacing=1.18)
    crit_text = (
        "الف) معیارهای پذیرش نهایی (Acceptance Criteria):\n"
        "  ۱) تحویل مدل شبیه‌سازی دینامیکی صحه‌گذاری‌شده با تطابق فرکانسی بیش از ۹۰ درصد با آزمون‌های تجربی؛\n"
        "  ۲) اثبات کاهش ارتعاشات چتر به میزان حداقل ۷۵ درصد در تست پایلوت تراشکاری؛\n"
        "  ۳) دستیابی به زبری سطح Ra <= 1.6 µm بر روی قطعه کار نمونه با نسبت L/D > 8؛\n"
        "  ۴) تحویل مستندات فنی کامل شامل نقشه‌های ساخت، سورس‌کدهای کنترلی و کتابچه راهنمای کاربری صنعتی."
    )
    add_rtl_run(p_crit, crit_text, "B Nazanin", "B Nazanin", 9.0, False)

    p_comm = c_commit.add_paragraph()
    set_paragraph_rtl(p_comm, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=2, space_after=2, line_spacing=1.18, first_line_indent_cm=1.0)
    add_rtl_run(p_comm, "ب) تعهدات رسمی پیشنهاد دهنده: اینجانب امیرعلی نویدی به نمایندگی از تیم اجرایی طرح استارت‌آپی سامانه میراگر فعال ارتعاشات، صحت کلیه اطلاعات فنی، مستندات علمی، برنامه زمان‌بندی و برآوردهای مالی فوق را تأیید نموده و آمادگی کامل تیم جهت دفاع حضوری از این پیشنهاد و آغاز فازهای عملیاتی را اعلام می‌دارم.", "B Nazanin", "B Nazanin", 9.0, False)

    p_sig = c_commit.add_paragraph()
    set_paragraph_rtl(p_sig, WD_ALIGN_PARAGRAPH.RIGHT, space_before=2, space_after=1, line_spacing=1.15)
    add_rtl_run(p_sig, "نام و نام خانوادگی نماینده: امیرعلی نویدی (مدیرعامل / CEO)  |  تاریخ: ۱۴۰۵/۰۸/۰۱  |  امضاء الکترونیکی ثبت گردید.", "B Nazanin", "B Nazanin", 9.0, True, (0, 51, 102))
    set_cell_margins(c_commit, 50, 50, 70, 70)

    # Save to Deliverables and package directories
    out_paths = [
        os.path.abspath("Phase 1/Deliverables/Startup_Navidi_Ph1_RFP.docx"),
        os.path.abspath("Phase 1/Deliverables/Startup_Navidi_Ph1/02_درخواست_پروپوزال_RFP/Startup_Navidi_Ph1_RFP.docx")
    ]
    for op in out_paths:
        os.makedirs(os.path.dirname(op), exist_ok=True)
        doc.save(op)
        print(f"Successfully generated: {op}")

if __name__ == "__main__":
    main()
