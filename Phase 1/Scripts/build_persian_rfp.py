# -*- coding: utf-8 -*-
"""
Build unified Phase 1 RFP Document (.docx) for Mirasa SAVD (RFP-SAVD-1405-01-R2)
100% synchronized with Startup_Navidi_Ph1_RFP.tex and SPEC.md:
- Pure black (#000000) ink across all text, headings, captions, and rules
- Fonts strictly B Nazanin (Persian) + Times New Roman (Latin/numbers/units)
- A4, 2.50 cm margins on all 4 sides, 1.25 cm header/footer distance
- Canonical UT cover (all 6 student IDs, no Basmalah) + Next-Page section break
- Centered 'بسمه تعالی' at top of body page 1
- Persian footer numerals (صفحه ۱ از N) via <w:pgNumType w:fmt="decimal" w:start="1"/> + fa-IR + B Nazanin + RTL
- Unified 9 sections + §10 Exclusions/Acceptance/Commitment, Tables 1..5
- Locked 20% COO (4,210.99 MT), Row 6 = 0.00 MT (41.63 MT in Ph3), FKM mold excluded, 1.20 MT MOQ
- Zero U+066B / U+066C, explicit LTR runs for numbers/units/dates, Booktabs tables with tblHeader
"""

import os
import re
import shutil
import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

BLACK = RGBColor(0, 0, 0)


def sanitize_text(text: str) -> str:
    return text.replace("\u066b", ".").replace("\u066c", ",").replace("\u2013", "-")


def force_rfonts_element(rFonts):
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        key = qn(f"w:{attr}")
        if key in rFonts.attrib:
            del rFonts.attrib[key]
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "Times New Roman")
    rFonts.set(qn("w:cs"), "B Nazanin")


def configure_document_defaults(doc):
    styles_el = doc.styles.element
    for rFonts in styles_el.iter(qn("w:rFonts")):
        force_rfonts_element(rFonts)
    for col in styles_el.iter(qn("w:color")):
        col.set(qn("w:val"), "000000")
        for attr in ("themeColor", "themeTint", "themeShade"):
            k = qn(f"w:{attr}")
            if k in col.attrib:
                del col.attrib[k]

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = BLACK
    rPr = normal.element.get_or_add_rPr()
    for tag in ("w:rFonts", "w:color"):
        for el in rPr.findall(qn(tag)):
            rPr.remove(el)
    rFonts = OxmlElement("w:rFonts")
    force_rfonts_element(rFonts)
    rPr.insert(0, rFonts)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), "000000")
    rPr.append(col)


def set_cell_margins(cell, top=28, bottom=28, left=55, right=55):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("w:top", top), ("w:bottom", bottom), ("w:left", left), ("w:right", right)]:
        node = OxmlElement(m)
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)


def set_paragraph_bottom_border(p, sz="6", val="single", color="000000"):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="{val}" w:sz="{sz}" w:space="4" w:color="{color}"/></w:pBdr>'
    )
    pPr.append(pBdr)


def set_paragraph_top_border(p, sz="6", val="single", color="000000"):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:top w:val="{val}" w:sz="{sz}" w:space="4" w:color="{color}"/></w:pBdr>'
    )
    pPr.append(pBdr)


def set_paragraph_rtl(
    p,
    align=WD_ALIGN_PARAGRAPH.RIGHT,
    space_before=0.0,
    space_after=2.0,
    line_spacing=1.15,
    first_line_indent_cm=0.0,
    keep_with_next=False,
):
    p.alignment = align
    p.paragraph_format.keep_with_next = keep_with_next
    pPr = p._p.get_or_add_pPr()
    for old in pPr.findall(qn("w:bidi")):
        pPr.remove(old)
    pBidi = OxmlElement("w:bidi")
    pBidi.set(qn("w:val"), "1")
    pPr.append(pBidi)

    for old in pPr.findall(qn("w:spacing")):
        pPr.remove(old)
    spPr = OxmlElement("w:spacing")
    spPr.set(qn("w:before"), str(int(space_before * 20)))
    spPr.set(qn("w:after"), str(int(space_after * 20)))
    spPr.set(qn("w:line"), str(int(line_spacing * 240)))
    spPr.set(qn("w:lineRule"), "auto")
    pPr.append(spPr)

    for old in pPr.findall(qn("w:ind")):
        pPr.remove(old)
    if first_line_indent_cm > 0:
        indPr = OxmlElement("w:ind")
        indPr.set(qn("w:firstLine"), str(int(round(first_line_indent_cm * 567))))
        pPr.append(indPr)


def set_fixed_table_widths(table, col_widths_cm):
    total_dxa = sum(w.twips for w in col_widths_cm)
    tblPr = table._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:bidiVisual"):
        for old in tblPr.findall(qn(tag)):
            tblPr.remove(old)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)
    tblPr.append(OxmlElement("w:bidiVisual"))

    old_grid = table._tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        table._tbl.remove(old_grid)
    new_grid = OxmlElement("w:tblGrid")
    for w_cm in col_widths_cm:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w_cm.twips))
        new_grid.append(gc)
    tblPr.addnext(new_grid)

    for tr in table._tbl.findall(qn("w:tr")):
        col_idx = 0
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.get_or_add_tcPr()
            gs_el = tcPr.find(qn("w:gridSpan"))
            span = int(gs_el.get(qn("w:val"))) if gs_el is not None else 1
            w_dxa = sum(w.twips for w in col_widths_cm[col_idx : col_idx + span])
            for old in tcPr.findall(qn("w:tcW")):
                tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(w_dxa))
            tcW.set(qn("w:type"), "dxa")
            tcPr.insert(0, tcW)
            col_idx += span


def add_rtl_run(p, text, size_pt=10.0, bold=False, italic=False):
    text = sanitize_text(text)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size_pt)
    run.font.color.rgb = BLACK
    run.font.name = "B Nazanin"
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    force_rfonts_element(rFonts)
    rPr.insert(0, rFonts)
    rtl = OxmlElement("w:rtl")
    rtl.set(qn("w:val"), "1")
    rPr.append(rtl)
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), "fa-IR")
    lang.set(qn("w:bidi"), "fa-IR")
    rPr.append(lang)
    return run


def add_ltr_run(p, text, size_pt=10.0, bold=False, italic=False, cs_font="Times New Roman"):
    text = sanitize_text(text)
    if any(ch in text for ch in "=<>+-/"):
        text = "\u200E" + text + "\u200E"
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size_pt)
    run.font.color.rgb = BLACK
    run.font.name = "Times New Roman"
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "Times New Roman")
    rFonts.set(qn("w:cs"), cs_font)
    rPr.insert(0, rFonts)
    rtl = OxmlElement("w:rtl")
    rtl.set(qn("w:val"), "0")
    rPr.append(rtl)
    return run


def add_jalali_date(p, date_str, size_pt=10.0, bold=False):
    parts = date_str.split("/")
    safe = "\u200E" + "\u200E/\u200E".join(parts) + "\u200E"
    return add_ltr_run(p, safe, size_pt=size_pt, bold=bold, cs_font="B Nazanin")


def add_mixed(p, segments, size_pt=10.0, bold_all=False):
    for seg in segments:
        kind = seg[0]
        txt = seg[1]
        b = bold_all or (seg[2] if len(seg) > 2 else False)
        it = seg[3] if len(seg) > 3 else False
        if kind == "fa":
            add_rtl_run(p, txt, size_pt=size_pt, bold=b, italic=it)
        elif kind == "en":
            add_ltr_run(p, txt, size_pt=size_pt, bold=b, italic=it)
        elif kind == "date":
            add_jalali_date(p, txt, size_pt=size_pt, bold=b)


def add_rfp_heading(doc, num_fa, title_segs):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=6.0, space_after=2.0, line_spacing=1.15, keep_with_next=True)
    add_rtl_run(p, f"{num_fa}. ", size_pt=11.0, bold=True)
    add_mixed(p, title_segs, size_pt=11.0, bold_all=True)
    return p


def set_booktabs_borders(table, has_inner_rows=True):
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    inner_h = '<w:insideH w:val="single" w:sz="2" w:space="0" w:color="D9D9D9"/>' if has_inner_rows else '<w:insideH w:val="none"/>'
    tblBdr = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '<w:left w:val="none"/><w:right w:val="none"/>'
        f'{inner_h}<w:insideV w:val="none"/>'
        '</w:tblBorders>'
    )
    tblPr.append(tblBdr)
    for old in tblPr.findall(qn("w:bidiVisual")):
        tblPr.remove(old)
    tblPr.append(OxmlElement("w:bidiVisual"))


def set_row_cant_split(row, is_header=False, top_rule=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    if is_header:
        trPr.append(OxmlElement("w:tblHeader"))
    if is_header or top_rule:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcBorders")):
                tcPr.remove(old)
            b_str = '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>' if is_header else ''
            t_str = '<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>' if top_rule else ''
            tcBdr = parse_xml(f'<w:tcBorders {nsdecls("w")}>{t_str}{b_str}</w:tcBorders>')
            tcPr.append(tcBdr)


def clear_header_footer(hf):
    for tbl in list(hf.tables):
        tbl._element.getparent().remove(tbl._element)
    paras = list(hf.paragraphs)
    for p in paras[1:]:
        p._element.getparent().remove(p._element)
    if paras:
        paras[0].text = ""


def update_theme_fonts(docx_path):
    import zipfile, shutil
    tmp_zip = docx_path + ".tmp"
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/theme/theme1.xml":
                txt = data.decode("utf-8")
                txt = txt.replace("Calibri Light", "Times New Roman").replace("Calibri", "Times New Roman").replace("Cambria", "Times New Roman")
                data = txt.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp_zip, docx_path)


def configure_academic_header(header, right_segs, left_text="دانشگاه تهران · دانشکده مهندسی مکانیک"):
    clear_header_footer(header)
    tbl = header.add_table(rows=1, cols=2, width=Cm(16.0))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_fixed_table_widths(tbl, [Cm(10.2), Cm(5.8)])
    tblBdr = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:bottom w:val="single" w:sz="4" w:space="2" w:color="000000"/>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:right w:val="none"/>'
        '<w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>'
    )
    tbl._tbl.tblPr.append(tblBdr)

    c_r = tbl.cell(0, 0)
    set_cell_margins(c_r, top=0, bottom=16, left=0, right=0)
    p_r = c_r.paragraphs[0]
    set_paragraph_rtl(p_r, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=0, line_spacing=1.0)
    add_mixed(p_r, right_segs, size_pt=8.5, bold_all=True)

    c_l = tbl.cell(0, 1)
    set_cell_margins(c_l, top=0, bottom=16, left=0, right=0)
    p_l = c_l.paragraphs[0]
    set_paragraph_rtl(p_l, WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=0, line_spacing=1.0)
    for old in p_l._p.get_or_add_pPr().findall(qn("w:bidi")):
        p_l._p.get_or_add_pPr().remove(old)
    add_rtl_run(p_l, left_text, size_pt=8.5, bold=True)

    for p in list(header.paragraphs):
        pPr = p._p.get_or_add_pPr()
        for old in pPr.findall(qn("w:spacing")):
            pPr.remove(old)
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:before"), "0")
        sp.set(qn("w:after"), "0")
        sp.set(qn("w:line"), "2")
        sp.set(qn("w:lineRule"), "exact")
        pPr.append(sp)
        rPr = pPr.find(qn("w:rPr")) or OxmlElement("w:rPr")
        if rPr.getparent() is None:
            pPr.append(rPr)
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), "2")
        rPr.append(sz)
        rPr.append(OxmlElement("w:vanish"))


def add_field_run(p, instr, placeholder="1"):
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), f" {instr} \\* MERGEFORMAT ")
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "B Nazanin")
    rFonts.set(qn("w:hAnsi"), "B Nazanin")
    rFonts.set(qn("w:cs"), "B Nazanin")
    rPr.append(rFonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "18")
    szCs = OxmlElement("w:szCs")
    szCs.set(qn("w:val"), "18")
    rPr.append(sz)
    rPr.append(szCs)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), "000000")
    rPr.append(col)
    rtl = OxmlElement("w:rtl")
    rtl.set(qn("w:val"), "1")
    rPr.append(rtl)
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), "fa-IR")
    lang.set(qn("w:bidi"), "fa-IR")
    rPr.append(lang)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = placeholder
    r.append(t)
    fld.append(r)
    p._p.append(fld)


def add_dynamic_page_number(footer):
    clear_header_footer(footer)
    p = footer.paragraphs[0]
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0)
    pPr = p._p.get_or_add_pPr()
    p_rPr = OxmlElement("w:rPr")
    p_rf = OxmlElement("w:rFonts")
    p_rf.set(qn("w:ascii"), "B Nazanin")
    p_rf.set(qn("w:hAnsi"), "B Nazanin")
    p_rf.set(qn("w:cs"), "B Nazanin")
    p_rPr.append(p_rf)
    p_rtl = OxmlElement("w:rtl")
    p_rtl.set(qn("w:val"), "1")
    p_rPr.append(p_rtl)
    p_lang = OxmlElement("w:lang")
    p_lang.set(qn("w:val"), "fa-IR")
    p_lang.set(qn("w:bidi"), "fa-IR")
    p_rPr.append(p_lang)
    pPr.append(p_rPr)
    add_rtl_run(p, "صفحه ", size_pt=9.0)
    add_field_run(p, "PAGE", "1")
    add_rtl_run(p, " از ", size_pt=9.0)
    add_field_run(p, "SECTIONPAGES", "4")


def set_section_a4_margins(section, hindi_restart=False):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.50)
    section.bottom_margin = Cm(2.50)
    section.left_margin = Cm(2.50)
    section.right_margin = Cm(2.50)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)
    if hindi_restart:
        sectPr = section._sectPr
        for old in sectPr.findall(qn("w:pgNumType")):
            sectPr.remove(old)
        pgNum = OxmlElement("w:pgNumType")
        pgNum.set(qn("w:fmt"), "decimal")
        pgNum.set(qn("w:start"), "1")
        sectPr.append(pgNum)


def build_table(doc, headers_segs, rows_segs, col_widths_cm, align_cols=None, font_pt=8.5, caption_segs=None, top_rule_rows=None, shade_rows=None):
    if caption_segs:
        pc = doc.add_paragraph()
        set_paragraph_rtl(pc, WD_ALIGN_PARAGRAPH.CENTER, space_before=4.0, space_after=1.5, keep_with_next=True)
        add_mixed(pc, caption_segs, size_pt=9.0)

    n_rows = 1 + len(rows_segs)
    n_cols = len(headers_segs)
    tbl = doc.add_table(rows=n_rows, cols=n_cols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_booktabs_borders(tbl, has_inner_rows=True)

    # Header Row
    set_row_cant_split(tbl.rows[0], is_header=True)
    for c_i, h_segs in enumerate(headers_segs):
        cell = tbl.cell(0, c_i)
        set_cell_shading(cell, "F2F2F2")
        set_cell_margins(cell, top=22, bottom=22, left=40, right=40)
        p = cell.paragraphs[0]
        set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=0.5, keep_with_next=True)
        add_mixed(p, h_segs, size_pt=font_pt, bold_all=True)

    top_rule_rows = top_rule_rows or set()
    shade_rows = shade_rows or set()

    for r_i, row_data in enumerate(rows_segs):
        row = tbl.rows[r_i + 1]
        set_row_cant_split(row, is_header=False, top_rule=(r_i in top_rule_rows))
        for c_i, cell_segs in enumerate(row_data):
            cell = row.cells[c_i]
            if r_i in shade_rows:
                set_cell_shading(cell, "F2F2F2")
            set_cell_margins(cell, top=18, bottom=18, left=40, right=40)
            p = cell.paragraphs[0]
            al = align_cols[c_i] if align_cols else WD_ALIGN_PARAGRAPH.RIGHT
            set_paragraph_rtl(p, al, space_before=0.5, space_after=0.5)
            add_mixed(p, cell_segs, size_pt=font_pt)

    set_fixed_table_widths(tbl, col_widths_cm)
    return tbl


OOXML_ORDERS = {
    qn("w:pPr"): [
        "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl",
        "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens",
        "kinsoku", "wordWrap", "overflowPunct", "topLinePunct", "autoSpaceDE",
        "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing", "ind",
        "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
        "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr",
        "sectPr", "pPrChange",
    ],
    qn("w:tblPr"): [
        "tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
        "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders",
        "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription",
        "tblPrChange",
    ],
    qn("w:tcPr"): [
        "cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd",
        "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark",
        "headers", "tcPrChange",
    ],
    qn("w:rPr"): [
        "rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike",
        "dstrike", "outline", "shadow", "emboss", "imprint", "noProof", "snapToGrid",
        "vanish", "webHidden", "color", "spacing", "w", "kern", "position", "sz",
        "szCs", "highlight", "u", "effect", "bdr", "shd", "fitText", "vertAlign",
        "rtl", "cs", "em", "lang", "eastAsianLayout", "specVanish", "oMath", "rPrChange",
    ],
    qn("w:sectPr"): [
        "headerReference", "footerReference", "footnotePr", "endnotePr", "type",
        "pgSz", "pgMar", "paperSrc", "pgBorders", "lnNumType", "pgNumType", "cols",
        "formProt", "vAlign", "noEndnote", "titlePg", "textDirection", "bidi",
        "rtlGutter", "docGrid", "printerSettings", "sectPrChange",
    ],
}


def sort_children_by_schema(el, order_list):
    rank = {qn(f"w:{name}"): idx for idx, name in enumerate(order_list)}
    children = list(el)
    children.sort(key=lambda c: rank.get(c.tag, 999))
    for c in children:
        el.remove(c)
    for c in children:
        el.append(c)


def normalize_ooxml_order(doc):
    parts = [doc.element.body]
    for sec in doc.sections:
        parts.extend([sec.header._element, sec.footer._element, sec.first_page_header._element, sec.first_page_footer._element])
    for root in parts:
        for tag, order in OOXML_ORDERS.items():
            for el in root.iter(tag):
                sort_children_by_schema(el, order)


def main():
    doc = docx.Document()
    configure_document_defaults(doc)

    # =========================================================================
    # SECTION 0: CANONICAL UT COVER PAGE (No Basmalah, Pure Black, 6 IDs)
    # =========================================================================
    s0 = doc.sections[0]
    set_section_a4_margins(s0, hindi_restart=False)
    s0.different_first_page_header_footer = True
    clear_header_footer(s0.header)
    clear_header_footer(s0.footer)
    clear_header_footer(s0.first_page_header)
    clear_header_footer(s0.first_page_footer)

    logo_path = os.path.abspath("Phase 1/Deliverables/figures/UT-ENG-logo.png")
    if not os.path.exists(logo_path):
        logo_path = os.path.abspath("Phase 1/Deliverables/figures/ut_logo.png")

    p_logo = doc.add_paragraph()
    set_paragraph_rtl(p_logo, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4)
    if os.path.exists(logo_path):
        p_logo.add_run().add_picture(logo_path, height=Cm(2.1))

    p_ut = doc.add_paragraph()
    set_paragraph_rtl(p_ut, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=1)
    add_rtl_run(p_ut, "دانشگاه تهران", size_pt=16.0, bold=True)

    p_eng = doc.add_paragraph()
    set_paragraph_rtl(p_eng, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=1)
    add_rtl_run(p_eng, "دانشکدگان فنی · دانشکده مهندسی مکانیک", size_pt=13.0, bold=True)

    p_cast = doc.add_paragraph()
    set_paragraph_rtl(p_cast, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=6)
    add_mixed(p_cast, [("fa", "مرکز سیستم‌ها و فناوری‌های پیشرفته (", True), ("en", "CAST", True), ("fa", ")", True)], size_pt=11.0)
    set_paragraph_bottom_border(p_cast, sz="6", val="single", color="000000")

    p_course = doc.add_paragraph()
    set_paragraph_rtl(p_course, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2)
    add_rtl_run(p_course, "درس ارتعاشات مکانیکی · نیم‌سال اول تحصیلی ۱۴۰۶-۱۴۰۵", size_pt=11.0, bold=True)

    p_doc = doc.add_paragraph()
    set_paragraph_rtl(p_doc, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
    add_mixed(
        p_doc,
        [("fa", "پروژه شبیه‌سازی طرح کسب‌وکار استارت‌آپی (فاز اول · بازنگری معماری ", True), ("en", "Set B", True), ("fa", ") · درخواست ارائه پیشنهاد (", True), ("en", "RFP", True), ("fa", ")", True)],
        size_pt=10.5,
    )

    p_id = doc.add_paragraph()
    set_paragraph_rtl(p_id, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=6)
    add_mixed(p_id, [("fa", "شناسه سند: ", True), ("en", "RFP-SAVD-1405-01-R2", True)], size_pt=10.0)

    p_t1 = doc.add_paragraph()
    set_paragraph_rtl(p_t1, WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
    add_rtl_run(p_t1, "طراحی و ساخت میله بورینگ و تراشکاری هوشمند با میرایی قابل تنظیم", size_pt=15.5, bold=True)

    p_t2 = doc.add_paragraph()
    set_paragraph_rtl(p_t2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
    add_mixed(
        p_t2,
        [("fa", "مبتنی بر جاذب تنگستنی-الاستومری، سیال ویسکوز و راهنمای سنسوری ", True), ("en", "FFT", True), ("fa", " برای ماشین‌کاری سنگین (", True), ("en", "L/D >= 6", True), ("fa", ")", True)],
        size_pt=11.5,
    )

    p_ent = doc.add_paragraph()
    set_paragraph_rtl(p_ent, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=8)
    add_ltr_run(p_ent, "Request for Proposal: Smart Tunable Vibration-Damped Boring/Turning Bar (Mirasa SAVD)", size_pt=10.0, italic=True)

    p_co = doc.add_paragraph()
    set_paragraph_rtl(p_co, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=6)
    add_mixed(p_co, [("fa", "نام استارت‌آپ / شرکت: استارت‌آپ میراسا (", True), ("en", "Mirasa", True), ("fa", ")", True)], size_pt=11.0)

    p_th = doc.add_paragraph()
    set_paragraph_rtl(p_th, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4)
    add_rtl_run(p_th, "اعضای تیم بنیان‌گذار و سرگروه:", size_pt=10.5, bold=True)

    team_tbl = doc.add_table(rows=6, cols=4)
    team_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_tbl.autofit = False
    c_widths = [Cm(3.4), Cm(4.8), Cm(2.4), Cm(4.6)]
    set_fixed_table_widths(team_tbl, c_widths)
    tblPr = team_tbl._tbl.tblPr
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}><w:top w:val="none"/><w:bottom w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>'
        )
    )
    members = [
        ("سینا شریفی", "سرگروه / مدیرعامل (CEO)", "810603264", "sharifi.s@ut.ac.ir"),
        ("امیرعلی نویدی", "مدیر ارشد فناوری (CTO)", "810603319", "navidi.amirali@ut.ac.ir"),
        ("محمد بشارت", "مدیر ارشد عملیات و مالی (COO)", "810602279", "besharat.m@ut.ac.ir"),
        ("ساقی اسدی", "مدیر ارشد محصول (CPO)", "810603211", "asadi.s@ut.ac.ir"),
        ("تهمینه ابویی", "مدیر ارشد بازاریابی (CMO)", "810603204", "abouei.t@ut.ac.ir"),
        ("آناهیتا کاکاوند", "مدیر توسعه کسب‌وکار (CBDO)", "810603291", "kakavand.a@ut.ac.ir"),
    ]
    c_widths = [Cm(3.4), Cm(4.8), Cm(2.4), Cm(4.6)]
    for r_i, (nm, role, sid, mail) in enumerate(members):
        row = team_tbl.rows[r_i]
        set_row_cant_split(row)
        vals = [nm, role, sid, mail]
        for c_i, v in enumerate(vals):
            cell = row.cells[c_i]
            cell.width = c_widths[c_i]
            set_cell_margins(cell, top=14, bottom=14, left=30, right=30)
            pc = cell.paragraphs[0]
            set_paragraph_rtl(pc, WD_ALIGN_PARAGRAPH.CENTER if c_i < 3 else WD_ALIGN_PARAGRAPH.LEFT, space_before=1, space_after=1)
            if c_i in (2, 3):
                add_ltr_run(pc, v, size_pt=9.5, bold=(c_i == 2))
            elif c_i == 1:
                m = re.match(r"^(.*)\(([^)]+)\)$", v)
                if m:
                    add_mixed(pc, [("fa", m.group(1) + "("), ("en", m.group(2)), ("fa", ")")], size_pt=9.5)
                else:
                    add_rtl_run(pc, v, size_pt=9.5)
            else:
                add_rtl_run(pc, v, size_pt=9.5, bold=True)

    p_prof = doc.add_paragraph()
    set_paragraph_rtl(p_prof, WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=2)
    add_mixed(p_prof, [("fa", "استاد درس: ", True), ("fa", "جناب آقای دکتر عقیل یوسفی‌کما", False)], size_pt=10.5)

    p_ta = doc.add_paragraph()
    set_paragraph_rtl(p_ta, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=30)
    add_mixed(p_ta, [("fa", "دستیاران آموزشی: ", True), ("fa", "مهندس مجردی · مهندس پورمند", False)], size_pt=10.0)

    p_date = doc.add_paragraph()
    set_paragraph_rtl(p_date, WD_ALIGN_PARAGRAPH.CENTER, space_before=16, space_after=0)
    set_paragraph_top_border(p_date, sz="6", val="single", color="000000")
    add_mixed(
        p_date,
        [
            ("fa", "تاریخ مبنای قیمت‌گذاری: ", True),
            ("date", "۱۴۰۵/۰۹/۱۲", True),
            ("en", "  |  ", True),
            ("fa", "مهلت تحویل اولیه فاز ۱: ", True),
            ("date", "۱۴۰۵/۰۸/۰۱", True),
        ],
        size_pt=10.5,
    )

    # =========================================================================
    # SECTION 1: RFP BODY (9 OFFICIAL SECTIONS + §10 SUPPLEMENTARY)
    # =========================================================================
    doc.add_section(WD_SECTION_START.NEW_PAGE)
    s1 = doc.sections[1]
    set_section_a4_margins(s1, hindi_restart=True)
    s1.different_first_page_header_footer = False
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False

    configure_academic_header(
        s1.header,
        right_segs=[("fa", "درخواست ارائه پیشنهاد ("), ("en", "RFP-SAVD-1405-01-R2"), ("fa", "): سامانه میراسا")],
    )
    add_dynamic_page_number(s1.footer)

    # Centered Basmalah at top of body page 1
    p_basm = doc.add_paragraph()
    set_paragraph_rtl(p_basm, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=3, line_spacing=1.05, keep_with_next=True)
    add_rtl_run(p_basm, "بسمه تعالی", size_pt=10.5, bold=True)

    # Unnumbered Document Control Metadata Grid
    ctrl_tbl = doc.add_table(rows=4, cols=4)
    ctrl_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    ctrl_tbl.autofit = False
    c0_w = [Cm(2.8), Cm(5.2), Cm(3.0), Cm(5.0)]
    set_booktabs_borders(ctrl_tbl, has_inner_rows=True)
    # Row 0 merged cells 1..3
    set_row_cant_split(ctrl_tbl.rows[0], is_header=True)
    c_lbl0 = ctrl_tbl.cell(0, 0)
    set_cell_shading(c_lbl0, "F2F2F2")
    set_cell_margins(c_lbl0, 18, 18, 35, 35)
    p_c0 = c_lbl0.paragraphs[0]
    set_paragraph_rtl(p_c0, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
    add_rtl_run(p_c0, "عنوان پروژه:", size_pt=8.5, bold=True)

    c_val0 = ctrl_tbl.cell(0, 1).merge(ctrl_tbl.cell(0, 3))
    set_cell_shading(c_val0, "F2F2F2")
    set_cell_margins(c_val0, 18, 18, 35, 35)
    p_v0 = c_val0.paragraphs[0]
    set_paragraph_rtl(p_v0, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
    add_mixed(p_v0, [("fa", "طراحی، تحلیل دینامیکی و ساخت میله بورینگ و تراشکاری هوشمند با میرایی قابل تنظیم (", True), ("en", "Mirasa SAVD", True), ("fa", ")", True)], size_pt=8.5)

    ctrl_rows = [
        (
            [("fa", "شناسه سند:", True)],
            [("en", "RFP-SAVD-1405-01-R2")],
            [("fa", "تاریخ مبنای قیمت‌گذاری:", True)],
            [("date", "۱۴۰۵/۰۹/۱۲"), ("fa", " (بازبینی عملیاتی "), ("date", "۱۴۰۵/۰۹/۱۷"), ("fa", ")")],
        ),
        (
            [("fa", "ذی‌نفعان هدف:", True)],
            [("fa", "صنایع نیروگاهی، دریایی، نفت و گاز و پیمانکاران "), ("en", "CNC")],
            [("fa", "واحد پولی و تسعیر:", True)],
            [("fa", "میلیون تومان ("), ("en", "MT"), ("fa", ") "), ("en", "|"), ("fa", " دلار: "), ("en", "299,700"), ("fa", " تومان")],
        ),
        (
            [("fa", "نهاد مجری:", True)],
            [("fa", "دانشگاه تهران · دانشکده مهندسی مکانیک ("), ("en", "CAST"), ("fa", ")")],
            [("fa", "مدت و مبنای ذخیره:", True)],
            [("fa", "۹ ماه شمسی (فاز ۱+۲) "), ("en", "|"), ("fa", " ذخیره قفل‌شده "), ("en", "20% COO")],
        ),
    ]
    for r_i, r_data in enumerate(ctrl_rows):
        row = ctrl_tbl.rows[r_i + 1]
        set_row_cant_split(row)
        for c_i, segs in enumerate(r_data):
            cell = row.cells[c_i]
            set_cell_margins(cell, 16, 16, 35, 35)
            p = cell.paragraphs[0]
            set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
            add_mixed(p, segs, size_pt=8.5)
    set_fixed_table_widths(ctrl_tbl, c0_w)

    # §1 Title & Classification
    add_rfp_heading(doc, "۱", [("fa", "عنوان و طبقه‌بندی پروژه")])
    t_sec1 = doc.add_table(rows=5, cols=2)
    t_sec1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_sec1.autofit = False
    set_fixed_table_widths(t_sec1, [Cm(3.5), Cm(12.5)])
    set_booktabs_borders(t_sec1, has_inner_rows=True)
    sec1_rows = [
        ([("fa", "عنوان پروژه به فارسی:", True)], [("fa", "طراحی و ساخت میله بورینگ و تراشکاری ساکن با جاذب ارتعاش مکانیکی-الاستومری قابل تنظیم و راهنمای سنسوری "), ("en", "FFT")]),
        ([("fa", "عنوان پروژه به انگلیسی:", True)], [("en", "Design of a Smart Tunable Vibration-Damped Boring/Turning Bar (Mirasa SAVD)", True)]),
        ([("fa", "نام استارت‌آپ / شرکت:", True)], [("fa", "میراسا (", True), ("en", "Mirasa", True), ("fa", ")", True)]),
        ([("fa", "ماهیت پروژه:", True)], [("fa", "کاربردی-توسعه‌ای ", True), ("fa", "(طراحی مکانیک ارتعاشات، تحلیل دینامیکی، پایش "), ("en", "FFT"), ("fa", " و اعتبارسنجی آزمایشگاهی/کارگاهی)")]),
        ([("fa", "مقیاس پروژه:", True)], [("fa", "مدل‌سازی، ساخت نمونه ", True), ("en", "PoC", True), ("fa", "، نمونه‌های مهندسی-صنعتی و آزمون برش مقایسه‌ای ", True), ("en", "A/B", True)]),
    ]
    for r_i, (k_segs, v_segs) in enumerate(sec1_rows):
        row = t_sec1.rows[r_i]
        set_row_cant_split(row)
        for c_i, segs in enumerate([k_segs, v_segs]):
            cell = row.cells[c_i]
            cell.width = Cm(3.5 if c_i == 0 else 12.5)
            set_cell_margins(cell, 16, 16, 35, 35)
            p = cell.paragraphs[0]
            set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
            add_mixed(p, segs, size_pt=8.5)

    # §2 Proponent & Team (Table 1)
    add_rfp_heading(doc, "۲", [("fa", "مشخصات پیشنهاد دهنده و اعضای تیم")])
    t_prop = doc.add_table(rows=4, cols=4)
    t_prop.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_prop.autofit = False
    p_w = [Cm(3.4), Cm(4.8), Cm(2.8), Cm(5.0)]
    set_booktabs_borders(t_prop, has_inner_rows=True)
    prop_rows = [
        ([("fa", "نام و نام خانوادگی سرگروه:", True)], [("fa", "سینا شریفی (مدیرعامل / "), ("en", "CEO"), ("fa", ")")], [("fa", "مقطع و رشته:", True)], [("fa", "مهندسی مکانیک")]),
        ([("fa", "دانشگاه محل تحصیل:", True)], [("fa", "دانشگاه تهران · دانشکده مهندسی مکانیک")], [("fa", "سمت در استارت‌آپ:", True)], [("fa", "سرپرست و مدیرعامل تیم استارت‌آپی میراسا")]),
        ([("fa", "تلفن تماس رسمی:", True)], [("fa", "[شماره تماس رسمی سرگروه: نیازمند درج پیش از ارسال نهایی]")], [("fa", "رایانامه سرگروه:", True)], [("en", "sharifi.s@ut.ac.ir")]),
    ]
    for r_i, r_data in enumerate(prop_rows):
        row = t_prop.rows[r_i]
        set_row_cant_split(row)
        for c_i, segs in enumerate(r_data):
            cell = row.cells[c_i]
            set_cell_margins(cell, 16, 16, 35, 35)
            p = cell.paragraphs[0]
            set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
            add_mixed(p, segs, size_pt=8.5)
    # Row 3 address merged
    set_row_cant_split(t_prop.rows[3])
    c_addr_k = t_prop.cell(3, 0)
    set_cell_margins(c_addr_k, 16, 16, 35, 35)
    pa0 = c_addr_k.paragraphs[0]
    set_paragraph_rtl(pa0, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
    add_rtl_run(pa0, "آدرس محل استقرار:", size_pt=8.5, bold=True)
    c_addr_v = t_prop.cell(3, 1).merge(t_prop.cell(3, 3))
    set_cell_margins(c_addr_v, 16, 16, 35, 35)
    pa1 = c_addr_v.paragraphs[0]
    set_paragraph_rtl(pa1, WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
    add_mixed(pa1, [("fa", "تهران، پردیس ۲ دانشکدگان فنی دانشگاه تهران، دانشکده مهندسی مکانیک، مرکز سیستم‌ها و فناوری‌های پیشرفته ("), ("en", "CAST"), ("fa", ")")], size_pt=8.5)
    set_fixed_table_widths(t_prop, p_w)

    # Table 1: Team Roles with حوزه پاسخ‌گویی
    t1_headers = [
        [("fa", "نام و نام خانوادگی")],
        [("fa", "شماره دانشجویی")],
        [("fa", "سمت")],
        [("fa", "حوزه پاسخ‌گویی")],
        [("fa", "شرح وظایف کلیدی و خروجی")],
        [("fa", "رایانامه")],
    ]
    t1_rows = [
        [[("fa", "سینا شریفی", True)], [("en", "810603264")], [("en", "CEO")], [("fa", "چشم‌انداز، جذب سرمایه و تصمیم‌گیری نهایی")], [("fa", "راهبری کلان، مذاکره صنعتی و تحویل سند نهایی "), ("en", "RFB")], [("en", "sharifi.s@ut.ac.ir")]],
        [[("fa", "امیرعلی نویدی", True)], [("en", "810603319")], [("en", "CTO")], [("fa", "عملکرد فنی، دقت تنظیم و کیفیت میرایی")], [("fa", "طراحی "), ("en", "SolidWorks/CAD"), ("fa", "، شبیه‌سازی "), ("en", "ADAMS/MATLAB"), ("fa", " و الگوریتم "), ("en", "FFT")], [("en", "navidi.amirali@ut.ac.ir")]],
        [[("fa", "محمد بشارت", True)], [("en", "810602279")], [("en", "COO")], [("fa", "زنجیره تأمین، برنامه‌ریزی مالی و تست میدانی")], [("fa", "ساخت مکانیکی، تأمین، تدوین "), ("en", "Financials.xlsx"), ("fa", " و آزمون کارگاهی")], [("en", "besharat.m@ut.ac.ir")]],
        [[("fa", "ساقی اسدی", True)], [("en", "810603211")], [("en", "CPO")], [("fa", "تطابق محصول با نیاز کارگاه و مشخصات فنی")], [("fa", "به‌روزرسانی "), ("en", "RFP"), ("fa", "، ارزیابی ارگونومی تنظیم، بنچمارک رقبا")], [("en", "asadi.s@ut.ac.ir")]],
        [[("fa", "تهمینه ابویی", True)], [("en", "810603204")], [("en", "CMO")], [("fa", "هویت برند، ارتباطات بازاریابی و داده‌های بازار")], [("fa", "بخش‌بندی و اندازه بازار، لوگو، بروشور و طراحی پیچ‌دک")], [("en", "abouei.t@ut.ac.ir")]],
        [[("fa", "آناهیتا کاکاوند", True)], [("en", "810603291")], [("en", "CBDO")], [("fa", "توسعه بازار، قیمت‌گذاری و فروش "), ("en", "B2B")], [("fa", "شناسایی مشتریان هدف، تحلیل رقبا و قیف فروش پایلوت")], [("en", "kakavand.a@ut.ac.ir")]],
    ]
    # Keep Table 1 unsplit at top of next page
    doc.add_page_break()
    build_table(
        doc,
        t1_headers,
        t1_rows,
        [Cm(2.2), Cm(1.9), Cm(1.2), Cm(3.2), Cm(4.7), Cm(2.8)],
        align_cols=[WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.LEFT],
        font_pt=8.0,
        caption_segs=[("fa", "جدول ۱: ", True), ("fa", "اعضای تیم استارتاپی میراسا، کدهای دانشجویی، حوزه پاسخ‌گویی و خروجی‌ها")],
    )

    # §3 Summary & SAVD Set B Architecture
    add_rfp_heading(doc, "۳", [("fa", "خلاصه پروژه و تشریح معماری نهایی "), ("en", "Mirasa SAVD")])
    p3 = doc.add_paragraph()
    set_paragraph_rtl(p3, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2.0, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p3,
        [
            ("fa", "در عملیات تراشکاری و داخل‌تراشی سنگین با نسبت طول آزاد به قطر بالا ("),
            ("en", "L/D >= 6"),
            ("fa", " و پیکربندی مرجع "),
            ("en", "L/D = 8"),
            ("fa", ") بر روی شفت روتورهای نیروگاهی، محورهای دریایی و بدنه شیرآلات فشارقوی، پدیده "),
            ("fa", "ارتعاشات خودبرانگیخته چتر (", True),
            ("en", "Regenerative Chatter", True),
            ("fa", ")", True),
            ("fa", " سبب شکست ناگهانی اینسرت کاربایدی ("),
            ("en", "CNMG120408"),
            ("fa", ")، افت شدید کیفیت سطح ("),
            ("en", "Ra"),
            ("fa", ") و محدودیت جدی عمق برش می‌شود. پیش‌نویس اولیه فاز اول مبتنی بر عملگر فعال پیزوالکتریک و حسگر نزدیک نوک برش به دلیل آسیب‌پذیری در محیط براده داغ و کولانت کنار گذاشته شد و معماری منجمدشده "),
            ("fa", "میراسا (", True),
            ("en", "SAVD - Set B", True),
            ("fa", ")", True),
            ("fa", " به شرح زیر تثبیت گردید (شکل ۱):"),
        ],
        size_pt=9.5,
    )

    arch_items = [
        [
            ("fa", "۱. بدنه و ابعاد مرجع (", True), ("en", "Set B", True), ("fa", " منجمدشده): ", True),
            ("fa", "بدنه فولاد آلیاژی "), ("en", "AISI 4140"), ("fa", " با قطر خارجی "), ("en", "D = 80.0 mm"),
            ("fa", "، طول کل "), ("en", "L_total = 960.0 mm"), ("fa", "، طول آزاد (اورهنگ) "), ("en", "640.0 mm (L/D = 8)"),
            ("fa", " و شفت گیربند "), ("en", "320.0 mm (4D)"), ("fa", "؛ دارای حفره هونینگ‌شده "), ("en", "Ø48.0 x 190.0 mm"),
            ("fa", " (دیواره "), ("en", "16.0 mm"), ("fa", "، حفظ "), ("en", "87.04%"), ("fa", " ممان اینرسی مقطع توپر، "),
            ("en", "Ra <= 0.8 µm"), ("fa", ") و گذرگاه پشتی "), ("en", "Ø12.0 mm (MECH-014)"), ("fa", "."),
        ],
        [
            ("fa", "۲. جاذب سنگین و میراگر ویسکوز-الاستومری: ", True),
            ("fa", "هسته آلیاژ تنگستن ("), ("en", "W-Ni-Fe, ASTM B777"), ("fa", "، چگالی "), ("en", "18.0 g/cm3"),
            ("fa", ") به ابعاد "), ("en", "Ø40.0 x 132.0 mm"), ("fa", " و جرم خالص "), ("en", "m_d = 2.986 kg"),
            ("fa", " (نسبت جرمی مؤثر "), ("en", "mu = 0.319"), ("fa", " با جرم مودال "), ("en", "m_1 = 4.85 kg"),
            ("fa", ")، مهارشده بین رینگ‌های "), ("en", "Viton/FKM (OD 47 / ID 13 / t = 10 mm)"), ("fa", " و شناور در "),
            ("en", "121.35 mL"), ("fa", " روغن سیلیکون "), ("en", "PDMS (10,000 cSt"), ("fa", "؛ "), ("en", "88%"),
            ("fa", " پرشدگی فضای خالص "), ("en", "137.90 mL)"), ("fa", " با لقی شعاعی "), ("en", "0.75 mm"),
            ("fa", " از طریق پله حفره و بوش راهنمای "), ("en", "PTFE (Ø41.5 mm, MECH-008)"), ("fa", " و ضریب اطمینان "),
            ("en", "SF >= 1.5"), ("fa", "."),
        ],
        [
            ("fa", "۳. مکانیزم تنظیم دستی و راهنمای "), ("en", "FFT", True), ("fa", ": ", True),
            ("fa", "پیچ پیش‌بارگذاری "), ("en", "M16 x 1.5"), ("fa", " (کورس "), ("en", "0-6.0 mm / 4"),
            ("fa", " دور) با بلبرینگ کف‌گرد "), ("en", "51102"), ("fa", " جهت تنظیم بسامد طبیعی در بازه "), ("en", "130-210 Hz"),
            ("fa", " (بسامد پایه با انعطاف تارت "), ("en", "f_1 = 140.0 Hz"), ("fa", " و هدف بهینه سیمز "),
            ("en", "f_d,Sims = 133.82 Hz"), ("fa", ")، همراه با شتاب‌سنج صنعتی "), ("en", "IEPE 786A / ADXL1002 IP67"),
            ("fa", " و پردازشگر "), ("en", "STM32 FFT"), ("fa", " با فیلتر شانه‌ای حذف هارمونیک‌های اسپیندل روی فلنج عقب."),
        ],
    ]
    for item in arch_items:
        pi = doc.add_paragraph()
        set_paragraph_rtl(pi, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.14, first_line_indent_cm=1.0)
        add_mixed(pi, item, size_pt=9.5)

    fig_cad = os.path.abspath("Phase 1/Deliverables/figures/SAVD_Longitudinal_Section.jpg")
    if os.path.exists(fig_cad):
        pf = doc.add_paragraph()
        set_paragraph_rtl(pf, WD_ALIGN_PARAGRAPH.CENTER, space_before=2.0, space_after=1.0, keep_with_next=True)
        pf.add_run().add_picture(fig_cad, width=Cm(12.2))
        pc = doc.add_paragraph()
        set_paragraph_rtl(pc, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=3.0)
        add_mixed(pc, [("fa", "شکل ۱: ", True), ("fa", "نمای برش طولی میله میراگر قابل تنظیم میراسا بر پایه پیکربندی منجمدشده "), ("en", "Set B")], size_pt=8.5)

    # §4 Necessity & Design Targets
    add_rfp_heading(doc, "۴", [("fa", "ضرورت تحقیق، اهداف طراحی و معیارهای نیازمند اعتبارسنجی فنی")])
    p4 = doc.add_paragraph()
    set_paragraph_rtl(p4, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p4,
        [
            ("fa", "با رعایت کامل اصل تفکیک داده‌های شبیه‌سازی‌شده از نتایج آزمایشگاهی، معیارهای زیر به‌عنوان "),
            ("fa", "اهداف طراحی نیازمند اعتبارسنجی تجربی", True),
            ("fa", " در آزمون‌های مودال و برش فاز اول و دوم تعریف شده‌اند:"),
        ],
        size_pt=9.5,
    )
    sec4_items = [
        [("fa", "۱. پهنای باند فرکانسی و کالیبراسیون: ", True), ("fa", "تطابق بسامد طبیعی مود خمشی اول با بازه طراحی "), ("en", "130-210 Hz"), ("fa", " و احراز رابطه تکرارپذیر میان چرخش پیچ "), ("en", "M16 x 1.5"), ("fa", " و بسامد جاذب ("), ("en", "f_d = g(theta)"), ("fa", ") در آزمون ضربه‌ای چکش مودال ("), ("en", "FRF"), ("fa", ").")],
        [("fa", "۲. پایداری حرارتی-میرایی و ضریب اطمینان: ", True), ("fa", "سنجش ضریب میرایی معادل ("), ("en", "zeta_d"), ("fa", ") روغن "), ("en", "PDMS (10,000 cSt)"), ("fa", " و رینگ‌های "), ("en", "FKM"), ("fa", " در بازه دمایی "), ("en", "20-60 °C"), ("fa", " از طریق آزمون "), ("en", "Free-Decay"), ("fa", "، شیکر پیوسته ۸ ساعته و کنترل لقی ایمن با "), ("en", "SF >= 1.5"), ("fa", " (کورس ایمن حداکثر "), ("en", "0.50 mm"), ("fa", ").")],
        [("fa", "۳. عملکرد برش و کیفیت سطح: ", True), ("fa", "پوشش کامل بازه سرعت دورانی "), ("en", "300-1,200 RPM"), ("fa", " در نمودار لوب‌های پایداری "), ("en", "(N_lobes = 80)"), ("fa", " و راستی‌آزمایی هدف زبری سطح "), ("en", "Ra <= 1.6 µm"), ("fa", " و کاهش دامنه "), ("en", "RMS"), ("fa", " در آزمون برش مقایسه‌ای "), ("en", "A/B"), ("fa", " با اینسرت "), ("en", "CNMG120408 (r_eps = 0.80 mm)"), ("fa", ".")],
        [("fa", "۴. بومی‌سازی ساخت: ", True), ("fa", "تکمیل مدل بومی "), ("en", "SolidWorks (GD&T)"), ("fa", "، تحلیل تنش "), ("en", "FEA"), ("fa", " و بومی‌سازی ماشین‌کاری بدنه "), ("en", "AISI 4140"), ("fa", "، مونتاژ و کالیبراسیون در داخل کشور.")],
    ]
    for item in sec4_items:
        pi = doc.add_paragraph()
        set_paragraph_rtl(pi, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.14, first_line_indent_cm=1.0)
        add_mixed(pi, item, size_pt=9.5)

    # §5 WBS (Table 2) — start on clean page so Table 2 never splits
    doc.add_page_break()
    add_rfp_heading(doc, "۵", [("fa", "مراحل اجرایی ۹ ماهه و ساختار شکست کار ("), ("en", "WBS"), ("fa", ")")])
    p5 = doc.add_paragraph()
    set_paragraph_rtl(p5, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(p5, [("fa", "نقشه راه اجرایی پروژه در افق "), ("fa", "۹ ماهه توسعه تا فروش اولیه", True), ("fa", " (فازهای ۱ و ۲) با تعیین صریح "), ("fa", "مسئول اصلی", True), ("fa", " و "), ("fa", "حدود همکاری", True), ("fa", " اعضا در جدول ۲ تدوین شده است:")], size_pt=9.5)

    t2_headers = [
        [("fa", "بازه زمانی")],
        [("fa", "عنوان بسته کاری")],
        [("fa", "شرح فعالیت‌های مهندسی و مدیریتی")],
        [("fa", "خروجی قابل تحویل")],
        [("fa", "مسئول اصلی و حدود همکاری")],
    ]
    t2_rows = [
        [[("fa", "ماه‌های ۱ تا ۲", True)], [("en", "WP-1", True), ("fa", ": طراحی و فریز ", True), ("en", "CAD/FEA", True)], [("fa", "مدل بومی "), ("en", "SolidWorks (GD&T)"), ("fa", "، تحلیل "), ("en", "FEA"), ("fa", " شیار/رزوه و کمانش "), ("en", "MECH-014"), ("fa", "، شبیه‌سازی "), ("en", "ADAMS/MATLAB"), ("fa", " و فریز "), ("en", "BOM")], [("fa", "فایل "), ("en", "CAD/FEA"), ("fa", "، لیست خرید و پیش‌فاکتورها")], [("fa", "مسئول اصلی: ", True), ("en", "CTO", True), ("fa", " (همکاری "), ("en", "COO"), ("fa", " در "), ("en", "BOM"), ("fa", " و "), ("en", "CPO"), ("fa", " در فرض‌ها)")]],
        [[("fa", "ماه ۳", True)], [("en", "WP-2", True), ("fa", ": ساخت و تست ", True), ("en", "PoC", True), ("fa", " (فاز ۱)", True)], [("fa", "ساخت ۱ نمونه اولیه و اجرای آزمون ضربه‌ای "), ("en", "FRF"), ("fa", " در آزمایشگاه "), ("en", "CAST"), ("fa", " برای سنجش اثر پیش‌بار پیچ")], [("fa", "گزارش آزمایشگاهی منحنی "), ("en", "f_d = g(theta)")], [("fa", "مسئول اصلی: ", True), ("en", "COO", True), ("fa", " (همکاری "), ("en", "CTO"), ("fa", " در کالیبراسیون "), ("en", "FRF"), ("fa", ")")]],
        [[("fa", "ماه‌های ۴ تا ۵", True)], [("en", "WP-3", True), ("fa", ": تأمین ویژه و ساخت (فاز ۲)", True)], [("fa", "تأمین "), ("en", "W-Ni-Fe"), ("fa", "، فولاد "), ("en", "4140"), ("fa", "، تفنگ‌مته‌کاری "), ("en", "Ø12"), ("fa", "، هونینگ "), ("en", "Ø48"), ("fa", "، رینگ‌های ماشین‌کاری‌شده "), ("en", "FKM"), ("fa", " و برد "), ("en", "IEPE/STM32")], [("fa", "۲ نمونه مهندسی + ۱ نمونه صنعتی بدون قالب سری")], [("fa", "مسئول اصلی: ", True), ("en", "COO", True), ("fa", " (همکاری "), ("en", "CTO"), ("fa", " در مونتاژ و تست سنسور)")]],
        [[("fa", "ماه‌های ۶ تا ۷", True)], [("en", "WP-4", True), ("fa", ": آزمون مودال و برش ", True), ("en", "A/B", True)], [("fa", "آزمون دمایی "), ("en", "PDMS"), ("fa", " در بازه "), ("en", "20-60 °C"), ("fa", "، شیکر ۸ ساعته و نشتی، نقشه "), ("en", "FRF"), ("fa", " در ۳ اورهنگ و برش "), ("en", "A/B")], [("fa", "گزارش برش مقایسه‌ای، "), ("en", "Ra"), ("fa", " و فریز تجاری")], [("fa", "مسئول اصلی: ", True), ("en", "CTO", True), ("fa", " (همکاری "), ("en", "COO"), ("fa", " در کارگاه و "), ("en", "CPO"), ("fa", " در پذیرش)")]],
        [[("fa", "ماه‌های ۸ تا ۹", True)], [("en", "WP-5", True), ("fa", ": کشف بازار و دمو", True)], [("fa", "تکمیل ۳۰ تا ۵۰ مصاحبه "), ("en", "(INT-001..050)"), ("fa", "، ممیزی رایگان و ۲ تا ۳ دموی "), ("en", "A/B"), ("fa", " با نفر-ساعت ردیف ۴ و نمونه‌های فاز ۲")], [("fa", "تفاهم‌نامه پایلوت و آمادگی فاز ۳")], [("fa", "مسئول اصلی: ", True), ("en", "CBDO", True), ("fa", " (همکاری "), ("en", "CMO, CEO, COO"), ("fa", ")")]],
    ]
    build_table(
        doc,
        t2_headers,
        t2_rows,
        [Cm(1.8), Cm(2.5), Cm(5.0), Cm(3.1), Cm(3.6)],
        align_cols=[WD_ALIGN_PARAGRAPH.RIGHT] * 5,
        font_pt=8.0,
        caption_segs=[("fa", "جدول ۲: ", True), ("fa", "ساختار شکست کار، مایل‌استون‌های ۹ ماهه و ماتریس مسئولیت‌های "), ("en", "Mirasa SAVD")],
    )

    # §6 Research Background & Validation Plan
    add_rfp_heading(doc, "۶", [("fa", "سوابق علمی، مبانی پژوهشی و برنامه اعتبارسنجی")])
    p6_1 = doc.add_paragraph()
    set_paragraph_rtl(p6_1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p6_1,
        [
            ("fa", "۱. مبانی علمی و مراجع کلاسیک و نوین: ", True),
            ("fa", "طراحی و تحلیل دینامیکی میراسا بر سه ستون علمی معتبر استوار است: "),
            ("fa", "(الف) دن هارتوگ (", True), ("en", "Den Hartog, 1956", True), ("fa", ")", True),
            ("fa", " در تحلیل کلاسیک جاذب ارتعاشی میراشده و نقاط ثابت تشدید؛ "),
            ("fa", "(ب) سیمز (", True), ("en", "Sims, 2007", True), ("fa", ")", True),
            ("fa", " در روش‌شناسی تحلیلی تنظیم بهینه جاذب برای بیشینه‌سازی عمق برش پایدار در چتر ماشین‌کاری ("),
            ("en", "min -Re{G(omega)}"), ("fa", " که فرکانس هدف "), ("en", "f_d,Sims = 133.82 Hz"),
            ("fa", " را در "), ("en", "L/D = 8"), ("fa", " نتیجه می‌دهد)؛ و "),
            ("fa", "(ج) آلتینتاش و وک (", True), ("en", "Altintas & Weck, 2004", True), ("fa", ")", True),
            ("fa", " در مدل‌سازی باززایی ضخامت براده و رسم نمودار لوب‌های پایداری. افزون بر این، تحلیل بنچمارک فنی ابزارهای "),
            ("en", "Sandvik Silent Tools, Kennametal, Seco Steadyline, ISCAR Whisperline, BIG DAISHOWA"),
            ("fa", " و "), ("en", "MAQ STMD"), ("fa", " مبنای مقایسه قرار گرفته است."),
        ],
        size_pt=9.5,
    )
    p6_2 = doc.add_paragraph()
    set_paragraph_rtl(p6_2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p6_2,
        [
            ("fa", "۲. زیرساخت و توان تیم در مرکز "), ("en", "CAST", True), ("fa", " دانشگاه تهران: ", True),
            ("fa", "دسترسی به آزمایشگاه ارتعاشات جهت اجرای آزمون‌های "), ("en", "TEST-001..012"),
            ("fa", " شامل چکش مودال، شتاب‌سنج کالیبره، کارت "), ("en", "DAQ"),
            ("fa", "، شیکر الکترودینامیکی و زبری‌سنج تماسی به‌عنوان پشتوانه اجرایی طرح به کار گرفته می‌شود. تا تاریخ مبنای این سند، شبیه‌سازی‌های عددی "),
            ("en", "Set B"), ("fa", " بازاجرا شده اما هیچ آزمون فیزیکی هنوز اجرا نگردیده است."),
        ],
        size_pt=9.5,
    )

    # §7 Timeline (Table 3) — keep unsplit
    doc.add_page_break()
    add_rfp_heading(doc, "۷", [("fa", "برنامه زمان‌بندی تجمعی پیشرفت پروژه")])
    p7 = doc.add_paragraph()
    set_paragraph_rtl(p7, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p7,
        [("fa", "جدول ۳ توزیع زمانی گیت‌های کنترلی ۹ ماهه تا پایان فاز دوم را بر مبنای بودجه قفل‌شده "), ("en", "20% COO"), ("fa", " نمایش می‌دهد (سری پایلوت ۱۰ عددی در فاز سوم اجرا می‌شود):")],
        size_pt=9.5,
    )
    t3_headers = [[("fa", "بازه زمانی")], [("fa", "مایل‌استون و شرط عبور از گیت کنترلی")], [("fa", "اعتبار نقدی قفل‌شده "), ("en", "(20% COO)")]]
    t3_rows = [
        [[("fa", "ماه‌های ۱ تا ۳", True)], [("fa", "تحویل مدل فریز‌شده "), ("en", "CAD/FEA"), ("fa", "، ساخت ۱ میله "), ("en", "PoC"), ("fa", " و ثبت "), ("en", "FRF"), ("fa", " پایه در "), ("en", "130-210 Hz")], [("fa", "پایان فاز ۱: "), ("en", "909.59 MT")]],
        [[("fa", "ماه‌های ۴ تا ۶", True)], [("fa", "تحویل شمش "), ("en", "W-Ni-Fe"), ("fa", "، بدنه هونینگ‌شده، رینگ‌های "), ("en", "FKM"), ("fa", "، سیال "), ("en", "PDMS"), ("fa", " و برد "), ("en", "IEPE/STM32")], [("fa", "میانه فاز ۲ (بخشی از فاز ۲)")]],
        [[("fa", "ماه‌های ۶ تا ۷", True)], [("fa", "پایان آزمون حرارتی-ویسکوز روغن، دوام آب‌بند و برش مقایسه‌ای "), ("en", "A/B"), ("fa", " روی قطعه واقعی")], [("fa", "گیت فنی فاز ۲: "), ("en", "3,301.41 MT")]],
        [[("fa", "ماه‌های ۸ تا ۹", True)], [("fa", "تکمیل ۳۰ تا ۵۰ مصاحبه صنعتی، دموی "), ("en", "A/B"), ("fa", " و انعقاد تفاهم‌نامه سری پایلوت ۱۰ عددی")], [("fa", "جمع ۹ ماهه: "), ("en", "4,210.99 MT")]],
    ]
    build_table(
        doc,
        t3_headers,
        t3_rows,
        [Cm(2.4), Cm(9.8), Cm(3.8)],
        align_cols=[WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.CENTER],
        font_pt=8.0,
        caption_segs=[("fa", "جدول ۳: ", True), ("fa", "زمان‌بندی ۹ ماهه فاز اول و دوم پروژه میراسا (مبنای قفل‌شده "), ("en", "20% COO"), ("fa", ")")],
    )

    # §8 Budget Breakdown (Table 4) — keep Table 4 unsplit on clean page
    doc.add_page_break()
    add_rfp_heading(doc, "۸", [("fa", "برآورد تفکیکی بودجه بر مبنای مدل مالی "), ("en", "COO"), ("fa", " (واحد: میلیون تومان)")])
    p8 = doc.add_paragraph()
    set_paragraph_rtl(p8, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p8,
        [
            ("fa", "برآورد هزینه‌ها منحصراً منطبق بر فایل "), ("en", "Financials.xlsx"),
            ("fa", " (تدوین‌شده در تاریخ مبنای "), ("date", "۱۴۰۵/۰۹/۱۲"),
            ("fa", " با نرخ تسعیر "), ("en", "299,700"),
            ("fa", " تومان/دلار و مدل واقعی ۱۰۰ درصد تعرفه، ارز موازی "), ("en", "24%"),
            ("fa", "، گمرک "), ("en", "40%"), ("fa", "، حمل "), ("en", "15%"), ("fa", " و کارگزاری "), ("en", "15%"),
            ("fa", ") با قفل‌شدن روی "), ("fa", "سرمایه درخواستی تک‌رقمی ", True), ("en", "4,210.99 MT ($14,050.69", True),
            ("fa", " با ذخیره مهندسی ", True), ("en", "20% COO)", True),
            ("fa", " در جدول ۴ ارائه شده است. بهای تمام‌شده هر میله در بچ ۱۰ عددی (واردات ۱۰۰ درصد) برابر "),
            ("en", "924.84 MT ($3,085.89)"), ("fa", " و در سناریوی هدف بومی‌سازی برابر "), ("en", "485.28 MT"),
            ("fa", "، قیمت لیست "), ("en", "1,700.08 MT"), ("fa", " و قیمت مستقیم "), ("en", "B2B"),
            ("fa", " برابر "), ("en", "1,380.36 MT"),
            ("fa", " است. هزینه ثابت عملیاتی پس از ورود به بازار (بازبینی عملیاتی "), ("date", "۱۴۰۵/۰۹/۱۷"),
            ("fa", " بر پایه نرخ‌های "), ("date", "۱۴۰۵/۰۹/۱۲"), (") در سال اول " if False else "fa", ") در سال اول "),
            ("en", "1,260.00 MT"), ("fa", " و در سال دوم "), ("en", "1,638.00 MT"), ("fa", " برآورد شده است."),
        ],
        size_pt=9.5,
    )

    t4_headers = [
        [("fa", "ردیف")],
        [("fa", "شرح سرفصل هزینه (برگ "), ("en", "9Month_Allocation"), ("fa", " فایل "), ("en", "Financials.xlsx"), ("fa", ")")],
        [("fa", "نقدی ۹ماهه ("), ("en", "MT"), ("fa", ")")],
        [("fa", "سهم از کل")],
    ]
    t4_rows = [
        [[("fa", "۱")], [("fa", "تحقیق، توسعه و طراحی مهندسی ("), ("en", "EQP-001..003 + OHD-001..006"), ("fa", "؛ ساعت تیم در ردیف ۴)")], [("en", "82.26")], [("en", "2.0%")]],
        [[("fa", "۲")], [("fa", "مواد ویژه، الاستومرها، حسگرها و واردات ۱۰۰ درصد ("), ("en", "4140, W-Ni-Fe"), ("fa", "، رینگ‌های "), ("en", "FKM, PDMS"), ("fa", ")")], [("en", "3,006.75")], [("en", "71.4%")]],
        [[("fa", "۳")], [("fa", "ساخت مکانیکی و ماشین‌کاری دقیق (تفنگ‌مته‌کاری "), ("en", "Ø12"), ("fa", " و هونینگ "), ("en", "Ø48"), ("fa", ")")], [("en", "133.12")], [("en", "3.2%")]],
        [[("fa", "۴")], [("fa", "نیروی انسانی و تیم اجرایی (۶۵ درصد نقدی "), ("en", "806"), ("fa", " ساعت فنی؛ ۳۵ درصد آورده غیرنقدی = "), ("en", "98.74 MT"), ("fa", ")")], [("en", "183.36")], [("en", "4.4%")]],
        [[("fa", "۵")], [("fa", "تست‌های آزمایشگاهی و کارگاهی پایلوت ("), ("en", "TEST-001..012: FRF, PDMS"), ("fa", "، شیکر و برش "), ("en", "A/B"), ("fa", ")")], [("en", "103.87")], [("en", "2.5%")]],
        [[("fa", "۶")], [("fa", "بازاریابی، فروش و تجاری‌سازی ۹ ماهه (اجرای کشف مشتری از محل آورده ردیف ۴ و نمونه‌های ۲ و ۵؛ "), ("en", "41.63 MT"), ("fa", " در فاز ۳)")], [("en", "0.00")], [("en", "0.0%")]],
        [[("en", "-")], [("fa", "جمع مستقیم نقدی هزینه‌های ۱ تا ۶ (پیش از ذخیره):", True)], [("en", "3,509.36")], [("en", "83.3%")]],
        [[("fa", "۷")], [("fa", "ذخیره احتیاطی مهندسی و ریسک واردات ("), ("en", "20% COO"), ("fa", " بر مبنای ریسک ارزی "), ("en", "81.6%"), ("fa", " سبد مستقیم)")], [("en", "701.63")], [("en", "16.7%")]],
        [[("fa", "جمع", True)], [("fa", "جمع کل سرمایه درخواستی قفل‌شده ۹ ماهه (", True), ("en", "909.59 MT", True), ("fa", " فاز ۱ + ", True), ("en", "3,301.41 MT", True), ("fa", " فاز ۲):", True)], [("en", "4,210.99", True)], [("en", "100.0%", True)]],
    ]
    build_table(
        doc,
        t4_headers,
        t4_rows,
        [Cm(1.1), Cm(10.3), Cm(2.5), Cm(2.1)],
        align_cols=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER],
        font_pt=8.0,
        caption_segs=[("fa", "جدول ۴: ", True), ("fa", "بودجه تفکیکی فازهای ۱ و ۲ توسعه ۹ ماهه میراسا (میلیون تومان "), ("en", "|"), ("fa", " مبنای "), ("date", "۱۴۰۵/۰۹/۱۲"), ("fa", "، قفل‌شده روی "), ("en", "20% COO"), ("fa", ")")],
        top_rule_rows={6, 8},
        shade_rows={8},
    )

    p8_note = doc.add_paragraph()
    set_paragraph_rtl(p8_note, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=2.0, space_after=2.0, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p8_note,
        [
            ("fa", "توضیح اقتصادی و فاز سوم: ", True),
            ("fa", "با افزودن آورده غیرنقدی نفر-ساعت تیم ("), ("en", "98.74 MT"),
            ("fa", ") و بافر حداقل مقدار سفارش "), ("en", "(MOQ Buffer = 1.20 MT)"),
            ("fa", " همراه ذخیره "), ("en", "20%"), ("fa", " بر پایه اقتصادی، هزینه تحقیق و توسعه اقتصادی ("),
            ("en", "Economic NRE"), ("fa", ") برابر "), ("en", "4,328.27 MT", True),
            ("fa", " است. بودجه مستقل فاز سوم جهت ساخت سری پایلوت ۱۰ عددی، تجاری‌سازی و ردیف "),
            ("en", "OHD-010 (41.63 MT"), ("fa", " بازاریابی) برابر "), ("en", "11,438.28 MT", True),
            ("fa", " نقدی است که جمع سه‌فازه را به "), ("en", "15,649.27 MT", True),
            ("fa", " نقدی ("), ("en", "15,817.19 MT"),
            ("fa", " اقتصادی) می‌رساند. (معیار اداری ۵ درصد معادل "), ("en", "3,684.83 MT"),
            ("fa", " شامل "), ("en", "175.47 MT"),
            ("fa", " ذخیره در ارزیابی اولیه بررسی و به دلیل پوشش‌ندادن ریسک ارزی واردات جایگزین و روی "),
            ("en", "20% COO (4,210.99 MT)"), ("fa", " قفل گردید.) کلیه قیمت‌های اقلام اصلی نیازمند اخذ پیش‌فاکتور کتبی پیش از خرید هستند."),
        ],
        size_pt=9.0,
    )

    # §9 Referees (Table 5) — start clean page so §9 + Table 5 + §10 + sig_tbl stay together
    doc.add_page_break()
    add_rfp_heading(doc, "۹", [("fa", "مشخصات داوران و کارشناسان پیشنهادی طرح")])
    t5_headers = [[("fa", "ردیف")], [("fa", "نام و نام خانوادگی")], [("fa", "مرتبه علمی / سمت سازمانی")], [("fa", "حوزه تخصصی ارزیابی")]]
    t5_rows = [
        [[("fa", "۱")], [("fa", "جناب آقای دکتر عقیل یوسفی‌کما", True)], [("fa", "استاد تمام دانشکده مهندسی مکانیک دانشگاه تهران")], [("fa", "سیستم‌های دینامیکی پیشرفته، ارتعاشات مکانیکی و کنترل")]],
        [[("fa", "۲")], [("fa", "[نام عضو هیئت علمی ساخت و تولید: نیازمند تأیید و درج پیش از ارسال]", True)], [("fa", "عضو هیئت علمی دانشکده مهندسی مکانیک دانشگاه تهران")], [("fa", "فرآیندهای ساخت، ماشین‌کاری عمیق و متالورژی")]],
        [[("fa", "۳")], [("fa", "مهندس عارف نظری", True)], [("fa", "[داور صنعتی مدعو: نام‌برده‌شده در صورتجلسه اول؛ سمت سازمانی، واحد صنعتی و اطلاعات تماس نیازمند تأیید پیش از ارسال]")], [("fa", "آزمون کارگاهی چتر، صافی سطح و دوام ابزار")]],
    ]
    build_table(
        doc,
        t5_headers,
        t5_rows,
        [Cm(1.0), Cm(4.6), Cm(5.4), Cm(5.0)],
        align_cols=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT, WD_ALIGN_PARAGRAPH.RIGHT],
        font_pt=8.0,
        caption_segs=[("fa", "جدول ۵: ", True), ("fa", "فهرست داوران و کارشناسان پیشنهادی جهت ارزیابی طرح")],
    )

    # §10 Supplementary: Exclusions, Acceptance Criteria, Commitment
    add_rfp_heading(doc, "۱۰", [("fa", "محدوده کار، موارد خارج از تعهد ("), ("en", "Exclusions"), ("fa", ")، معیار پذیرش و تعهدات رسمی")])
    p10_a = doc.add_paragraph()
    set_paragraph_rtl(p10_a, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p10_a,
        [
            ("fa", "الف) موارد خارج از محدوده بودجه پایه ۹ ماهه (", True), ("en", "Exclusions", True), ("fa", "): ", True),
            ("fa", "(۱) قالب ساخت تولیدی الاستومر (", True), ("en", "MECH-006/007; Custom FKM Mold Tooling", True), ("fa", "): ", True),
            ("fa", "در بودجه پایه فاز ۱+۲ برابر "), ("en", "0.00 MT"), ("fa", " بوده و نمونه‌های اولیه از رینگ‌های ماشین‌کاری‌شده/استاندارد استفاده می‌کنند؛ هزینه قالب سری منوط به اخذ پیش‌فاکتور کتبی پیش از فاز ۳ است؛ "),
            ("fa", "(۲) تولید سری پایلوت ۱۰ عددی فاز ۳ (", True), ("en", "11,438.28 MT", True), ("fa", "): ", True),
            ("fa", "مشروط به تحقق گیت‌های پذیرش فاز ۲ است."),
        ],
        size_pt=9.5,
    )
    p10_b = doc.add_paragraph()
    set_paragraph_rtl(p10_b, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.5, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p10_b,
        [
            ("fa", "ب) معیارهای پذیرش نهایی (", True), ("en", "Acceptance Criteria", True), ("fa", "): ", True),
            ("fa", "(۱) تحویل مدل فریز‌شده "), ("en", "SolidWorks"), ("fa", " و تحلیل "), ("en", "FEA/ADAMS"), ("fa", " هم‌تراز با "), ("en", "BOM"),
            ("fa", "؛ (۲) ثبت پاسخ فرکانسی مودال ("), ("en", "FRF"), ("fa", ") و منحنی کالیبراسیون "), ("en", "f_d = g(theta)"), ("fa", " در "), ("en", "CAST"),
            ("fa", "؛ (۳) ثبت گزارش آزمون برش مقایسه‌ای "), ("en", "A/B"), ("fa", " روی قطعه واقعی با سنجش دامنه ارتعاش، زبری "), ("en", "Ra"),
            ("fa", " و سلامت آب‌بندی؛ (۴) تحویل راهنمای اپراتور و نتایج مصاحبه‌های بازار."),
        ],
        size_pt=9.5,
    )
    p10_c = doc.add_paragraph()
    set_paragraph_rtl(p10_c, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=4.0, line_spacing=1.15, first_line_indent_cm=1.0)
    add_mixed(
        p10_c,
        [
            ("fa", "ج) تعهدات رسمی پیشنهاد دهنده: ", True),
            ("fa", "اینجانب سینا شریفی به نمایندگی از تیم اجرایی استارت‌آپ "), ("fa", "میراسا (", True), ("en", "Mirasa", True), ("fa", ")", True),
            ("fa", "، صحت کلیه اطلاعات فنی، تفکیک شفاف داده‌های شبیه‌سازی از آزمون‌های آتی، برنامه ۹ ماهه و برآورد مالی قفل‌شده فوق را تأیید می‌نمایم."),
        ],
        size_pt=9.5,
    )

    sig_tbl = doc.add_table(rows=2, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_tbl.autofit = False
    set_fixed_table_widths(sig_tbl, [Cm(8.0), Cm(8.0)])
    set_booktabs_borders(sig_tbl, has_inner_rows=False)
    sig_data = [
        ([("fa", "نام و نام خانوادگی نماینده: ", True), ("fa", "سینا شریفی ("), ("en", "810603264"), ("fa", ")")], [("fa", "تاریخ مبنا و تأیید: ", True), ("date", "۱۴۰۵/۰۹/۱۲")]),
        ([("fa", "سمت سازمانی: ", True), ("fa", "سرگروه و مدیرعامل ("), ("en", "CEO"), ("fa", ")")], [("fa", "(نسخه یکپارچه‌شده "), ("en", "RFP-SAVD-1405-01-R2"), ("fa", ")")]),
    ]
    for r_i, (s_r, s_l) in enumerate(sig_data):
        row = sig_tbl.rows[r_i]
        set_row_cant_split(row)
        for c_i, segs in enumerate([s_r, s_l]):
            cell = row.cells[c_i]
            cell.width = Cm(8.0)
            set_cell_margins(cell, 16, 16, 35, 35)
            p = cell.paragraphs[0]
            set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT if c_i == 0 else WD_ALIGN_PARAGRAPH.LEFT, space_before=0.5, space_after=0.5)
            add_mixed(p, segs, size_pt=8.5)

    normalize_ooxml_order(doc)
    out1 = os.path.abspath("Phase 1/Deliverables/Startup_Navidi_Ph1_RFP.docx")
    out2 = os.path.abspath("Startup_Sharifi_Ph2/References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.docx")
    os.makedirs(os.path.dirname(out1), exist_ok=True)
    os.makedirs(os.path.dirname(out2), exist_ok=True)
    doc.save(out1)
    update_theme_fonts(out1)
    shutil.copy2(out1, out2)
    print(f"Successfully generated: {out1}")
    print(f"Copied identical file to: {out2}")


if __name__ == "__main__":
    main()
