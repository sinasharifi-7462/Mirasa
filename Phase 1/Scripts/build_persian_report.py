# -*- coding: utf-8 -*-
"""
Build Phase 1 Topic Introduction Report (.docx) for Mirasa SAVD (Set B - 960.0 mm)
Compliant with University of Tehran Academic Writing Guidelines (Pamphlet.pdf) and SPEC.md:
- Pure black (#000000) ink across all text, headings, captions, and rules
- Fonts strictly B Nazanin (Persian) + Times New Roman (Latin/numbers/units) — zero Calibri/Arial
- A4, 2.50 cm margins on all 4 sides, 1.25 cm header/footer distance
- Canonical UT cover (all 6 student IDs, no Basmalah) + Next-Page section break
- Centered 'بسمه تعالی' at top of body page 1, strictly 2 body pages (3 pages total)
- Persian footer numerals (صفحه ۱ از ۲) via <w:pgNumType w:fmt="decimal" w:start="1"/> + fa-IR + B Nazanin + RTL
- Zero U+066B / U+066C, explicit LTR runs with LRM isolation, Booktabs fixed-grid tables
"""

import os
import re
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
    rf = OxmlElement("w:rFonts")
    force_rfonts_element(rf)
    rPr.insert(0, rf)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), "000000")
    rPr.append(c)


def set_cell_margins(cell, top=22, bottom=22, left=45, right=45):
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

    for row in table.rows:
        for c_i, w_cm in enumerate(col_widths_cm):
            cell = row.cells[c_i]
            tcPr = cell._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcW")):
                tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(w_cm.twips))
            tcW.set(qn("w:type"), "dxa")
            tcPr.insert(0, tcW)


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
    space_after=1.5,
    line_spacing=1.08,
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
    spPr.set(qn("w:before"), str(int(round(space_before * 20))))
    spPr.set(qn("w:after"), str(int(round(space_after * 20))))
    spPr.set(qn("w:line"), str(int(round(line_spacing * 240))))
    spPr.set(qn("w:lineRule"), "auto")
    pPr.append(spPr)

    for old in pPr.findall(qn("w:ind")):
        pPr.remove(old)
    if first_line_indent_cm > 0:
        indPr = OxmlElement("w:ind")
        indPr.set(qn("w:firstLine"), str(int(round(first_line_indent_cm * 567))))
        pPr.append(indPr)


def add_rtl_run(p, text, size_pt=9.5, bold=False, italic=False):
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


def add_ltr_run(p, text, size_pt=9.5, bold=False, italic=False, cs_font="Times New Roman"):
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


def add_jalali_date(p, date_str, size_pt=9.5, bold=False):
    parts = date_str.split("/")
    safe = "\u200E" + "\u200E/\u200E".join(parts) + "\u200E"
    return add_ltr_run(p, safe, size_pt=size_pt, bold=bold, cs_font="B Nazanin")


def add_mixed(p, segments, size_pt=9.5, bold_all=False):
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


def update_theme_fonts(docx_path):
    import zipfile, shutil, tempfile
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


def add_academic_heading(doc, segs):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT, space_before=3.0, space_after=0.8, line_spacing=1.05, keep_with_next=True)
    if isinstance(segs, str):
        add_rtl_run(p, segs, size_pt=10.5, bold=True)
    else:
        add_mixed(p, segs, size_pt=10.5, bold_all=True)
    return p


def set_booktabs_borders(table, has_inner_rows=False):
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


def set_row_cant_split(row, is_header=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    if is_header:
        trPr.append(OxmlElement("w:tblHeader"))
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcBorders")):
                tcPr.remove(old)
            tcBdr = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                '</w:tcBorders>'
            )
            tcPr.append(tcBdr)


def clear_header_footer(hf):
    for tbl in list(hf.tables):
        tbl._element.getparent().remove(tbl._element)
    paras = list(hf.paragraphs)
    for p in paras[1:]:
        p._element.getparent().remove(p._element)
    if paras:
        paras[0].text = ""


def configure_academic_header(header, right_text, left_text="دانشگاه تهران · دانشکده مهندسی مکانیک"):
    clear_header_footer(header)
    tbl = header.add_table(rows=1, cols=2, width=Cm(16.0))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_fixed_table_widths(tbl, [Cm(10.0), Cm(6.0)])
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
    add_rtl_run(p_r, right_text, size_pt=8.5, bold=True)

    c_l = tbl.cell(0, 1)
    set_cell_margins(c_l, top=0, bottom=16, left=0, right=0)
    p_l = c_l.paragraphs[0]
    set_paragraph_rtl(p_l, WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=0, line_spacing=1.0)
    for old in p_l._p.get_or_add_pPr().findall(qn("w:bidi")):
        p_l._p.get_or_add_pPr().remove(old)
    add_rtl_run(p_l, left_text, size_pt=8.5, bold=True)

    # Collapse trailing empty paragraph in header so no blank gap appears
    for p in list(header.paragraphs):
        sp = p._p.get_or_add_pPr().get_or_add_spacing() if hasattr(p._p.get_or_add_pPr(), "get_or_add_spacing") else OxmlElement("w:spacing")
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
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0, line_spacing=1.0)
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
    add_field_run(p, "SECTIONPAGES", "2")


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
    set_paragraph_rtl(p_cast, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=8)
    add_mixed(p_cast, [("fa", "مرکز سیستم‌ها و فناوری‌های پیشرفته (", True), ("en", "CAST", True), ("fa", ")", True)], size_pt=11.0)
    set_paragraph_bottom_border(p_cast, sz="6", val="single", color="000000")

    p_course = doc.add_paragraph()
    set_paragraph_rtl(p_course, WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=2)
    add_rtl_run(p_course, "درس ارتعاشات مکانیکی · نیم‌سال اول تحصیلی ۱۴۰۶-۱۴۰۵", size_pt=11.0, bold=True)

    p_doc = doc.add_paragraph()
    set_paragraph_rtl(p_doc, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=10)
    add_mixed(
        p_doc,
        [("fa", "پروژه شبیه‌سازی طرح کسب‌وکار استارت‌آپی (فاز اول · بازنگری معماری ", True), ("en", "Set B", True), ("fa", ") · گزارش معرفی موضوع", True)],
        size_pt=10.5,
    )

    p_t1 = doc.add_paragraph()
    set_paragraph_rtl(p_t1, WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
    add_rtl_run(p_t1, "طراحی و تحلیل دینامیکی میله تراشکاری هوشمند با میراگر نیمه‌فعال تنظیم‌پذیر", size_pt=15.5, bold=True)

    p_t2 = doc.add_paragraph()
    set_paragraph_rtl(p_t2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=4)
    add_mixed(
        p_t2,
        [("fa", "برای مهار ارتعاشات چتر در ماشین‌کاری قطعات طویل صنعتی (", True), ("en", "L/D >= 6", True), ("fa", ")", True)],
        size_pt=12.5,
    )

    p_ent = doc.add_paragraph()
    set_paragraph_rtl(p_ent, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=10)
    add_ltr_run(
        p_ent,
        "Design and Dynamic Analysis of a Smart Tunable Vibration-Damped Boring/Turning Bar (Mirasa SAVD)",
        size_pt=10.0,
        italic=True,
    )

    p_co = doc.add_paragraph()
    set_paragraph_rtl(p_co, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=8)
    add_mixed(p_co, [("fa", "نام استارت‌آپ / شرکت: استارت‌آپ میراسا (", True), ("en", "Mirasa", True), ("fa", ")", True)], size_pt=11.0)

    p_th = doc.add_paragraph()
    set_paragraph_rtl(p_th, WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=4)
    add_rtl_run(p_th, "اعضای تیم بنیان‌گذار و سرگروه:", size_pt=10.5, bold=True)

    team_tbl = doc.add_table(rows=6, cols=4)
    team_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_tbl.autofit = False
    c_widths = [Cm(3.4), Cm(4.8), Cm(2.4), Cm(4.6)]
    set_fixed_table_widths(team_tbl, c_widths)
    team_tbl._tbl.tblPr.append(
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
    for r_i, (nm, role, sid, mail) in enumerate(members):
        row = team_tbl.rows[r_i]
        set_row_cant_split(row)
        vals = [nm, role, sid, mail]
        for c_i, v in enumerate(vals):
            cell = row.cells[c_i]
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
    set_paragraph_rtl(p_prof, WD_ALIGN_PARAGRAPH.CENTER, space_before=14, space_after=2)
    add_mixed(p_prof, [("fa", "استاد درس: ", True), ("fa", "جناب آقای دکتر عقیل یوسفی‌کما", False)], size_pt=10.5)

    p_ta = doc.add_paragraph()
    set_paragraph_rtl(p_ta, WD_ALIGN_PARAGRAPH.CENTER, space_before=1, space_after=36)
    add_mixed(p_ta, [("fa", "دستیاران آموزشی: ", True), ("fa", "مهندس مجردی · مهندس پورمند", False)], size_pt=10.0)

    p_date = doc.add_paragraph()
    set_paragraph_rtl(p_date, WD_ALIGN_PARAGRAPH.CENTER, space_before=18, space_after=0)
    set_paragraph_top_border(p_date, sz="6", val="single", color="000000")
    add_mixed(
        p_date,
        [
            ("fa", "تاریخ تحویل اولیه فاز ۱: ", True),
            ("date", "۱۴۰۵/۰۸/۰۱", True),
            ("en", "  |  ", True),
            ("fa", "تاریخ بازنگری معماری ", True),
            ("en", "Set B", True),
            ("fa", ": ", True),
            ("date", "۱۴۰۵/۰۹/۱۲", True),
        ],
        size_pt=10.5,
    )

    # =========================================================================
    # SECTION 1: BODY PAGES (STRICTLY 2 BODY PAGES = 3 TOTAL PAGES)
    # =========================================================================
    doc.add_section(WD_SECTION_START.NEW_PAGE)
    s1 = doc.sections[1]
    set_section_a4_margins(s1, hindi_restart=True)
    s1.different_first_page_header_footer = False
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False

    configure_academic_header(s1.header, right_text="گزارش معرفی موضوع (فاز اول): سامانه میله میراگر قابل تنظیم میراسا")
    add_dynamic_page_number(s1.footer)

    # Centered Basmalah at top of body page 1
    p_basm = doc.add_paragraph()
    set_paragraph_rtl(p_basm, WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=1.5, line_spacing=1.02, keep_with_next=True)
    add_rtl_run(p_basm, "بسمه تعالی", size_pt=10.5, bold=True)

    # Section 1
    add_academic_heading(doc, "۱- تشریح مسئله، فیزیک چتر و چالش‌های صنعتی")
    p1 = doc.add_paragraph()
    set_paragraph_rtl(p1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p1,
        [
            ("fa", "در عملیات تراشکاری و داخل‌تراشی سنگین قطعات و ابزارهای طویل با نسبت طول آزاد به قطر بالا ("),
            ("en", "L/D >= 6"),
            ("fa", " و پیکربندی مرجع "),
            ("en", "L/D = 8"),
            ("fa", ")، نظیر ماشین‌کاری شفت روتور توربین‌های بخار و گاز نیروگاهی، محورهای دریایی و بدنه شیرآلات فشارقوی، پدیده ارتعاشات خودبرانگیخته باززایی یا چتر ("),
            ("en", "Regenerative Chatter"),
            ("fa", ") گلوگاه اصلی تولید به شمار می‌رود. با افزایش نسبت "),
            ("en", "L/D"),
            ("fa", "، صلابت خمشی دینامیکی مجموعه ابزار و شفت به‌شدت افت کرده و پاسخ فرکانسی سیستم در مود خمشی اول ("),
            ("en", "f1"),
            ("fa", ") دارای پیک تشدید تندی می‌شود. در اثر مدولاسیون ضخامت براده لحظه‌ای "),
            ("en", "h(t) = s0 - [y(t) - y(t - T)]"),
            ("fa", "، اختلاف فاز میان سطح موج‌دار دوره قبل و عبور فعلی لبه برش انرژی پیوسته‌ای را به سازه تزریق می‌کند. مطابق تئوری کلاسیک دینامیک ماشین‌کاری، عمق برش بحرانی پایدار از رابطه (۱) به دست می‌آید:"),
        ],
        size_pt=9.0,
    )

    p_eq1 = doc.add_paragraph()
    set_paragraph_rtl(p_eq1, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=0.5, line_spacing=1.02)
    add_ltr_run(p_eq1, "b_lim = -1 / (2 * K_t * Re{G(i*omega_c)}),          (1)", size_pt=9.0, bold=True)

    p1b = doc.add_paragraph()
    set_paragraph_rtl(p1b, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.2, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p1b,
        [
            ("fa", "که در آن "),
            ("en", "K_t"),
            ("fa", " ضریب نیروی برشی مماسی و "),
            ("en", "Re{G(i*omega_c)}"),
            ("fa", " بخش حقیقی تابع تبدیل موضعی نوک ابزار است. فراتر رفتن از "),
            ("en", "b_lim"),
            ("fa", " به رشد نمایی دامنه لرزش، شکست اینسرت کاربایدی ("),
            ("en", "CNMG120408"),
            ("fa", ") و افت زبری سطح ("),
            ("en", "Ra"),
            ("fa", ") می‌انجامد. استفاده از لینت مکانیکی به دلیل دسترسی‌نداشتن در سوراخ‌تراشی عمیق یا تغییر قطر پله‌ای ناممکن است و راهکارهای فعال متکی بر حسگر نزدیک نوک برش نیز در محیط آغشته به براده داغ و کولانت دوام کارگاهی ندارند."),
        ],
        size_pt=9.0,
    )

    # Section 2
    add_academic_heading(doc, "۲- بازار هدف، کاربردها و توجیه اقتصادی طرح")
    p2 = doc.add_paragraph()
    set_paragraph_rtl(p2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.2, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p2,
        [
            ("fa", "بازار هدف سامانه میراسا ("),
            ("en", "Mirasa SAVD"),
            ("fa", ") در سه بخش صنعتی اصلی در کشور تعریف شده است: "),
            ("fa", "(۱) نیروگاهی و توربین‌سازی ", True),
            ("fa", "شامل گروه مپنا (توگا و پرتو) و شرکت‌های تعمیر تجهیزات دوار؛ "),
            ("fa", "(۲) صنایع دریایی، نفت و گاز ", True),
            ("fa", "شامل مجتمع‌های صدرا، ایزوایکو و سازندگان بدنه شیرآلات و سیلندرهای هیدرولیک سنگین؛ و "),
            ("fa", "(۳) پیمانکاران چابک ماشین‌کاری ", True),
            ("en", "CNC", True),
            ("fa", " در شهرک‌های صنعتی تهران، اصفهان، تبریز و اراک. کاهش ارتعاشات چتر امکان افزایش عمق برش پایدار، کاهش زمان ماشین‌کاری و حذف تلفات اسقاط قطعات گران‌قیمت فورج را فراهم می‌سازد. با توجه به بهای بسیار بالای میله‌های میراگر وارداتی ("),
            ("en", "Sandvik Silent Tools"),
            ("fa", ") و دشواری تأمین ارزی، توسعه نسخه بومی قابل تنظیم توجیه اقتصادی بالایی دارد."),
        ],
        size_pt=9.0,
    )

    # Figure 1
    fig1_path = os.path.abspath("Phase 1/Deliverables/figures/SAVD_Longitudinal_Section.jpg")
    if os.path.exists(fig1_path):
        pf1 = doc.add_paragraph()
        set_paragraph_rtl(pf1, WD_ALIGN_PARAGRAPH.CENTER, space_before=1.0, space_after=0.5, keep_with_next=True)
        pf1.add_run().add_picture(fig1_path, width=Cm(9.5))
        pc1 = doc.add_paragraph()
        set_paragraph_rtl(pc1, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=1.5)
        add_mixed(
            pc1,
            [
                ("fa", "شکل ۱- ", True),
                ("fa", "نمای برش طولی میله میراگر قابل تنظیم میراسا در پیکربندی مرجع منجمدشده "),
                ("en", "Set B"),
            ],
            size_pt=8.0,
        )

    # Section 3
    add_academic_heading(doc, [("fa", "۳- معماری سامانه میراسا ("), ("en", "SAVD"), ("fa", ") و نوآوری فنی")])
    p3_0 = doc.add_paragraph()
    set_paragraph_rtl(p3_0, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p3_0,
        [
            ("fa", "برای عبور از محدودیت فرکانس ثابت در میراگرهای پسیو تجاری و حذف آسیب‌پذیری عملگرهای الکترونیکی در ناحیه برش، معماری "),
            ("fa", "میراگر نیمه‌فعال قابل تنظیم با راهنمای سنسوری (", True),
            ("en", "SAVD", True),
            ("fa", ")", True),
            ("fa", " بر پایه ابعاد منجمدشده "),
            ("en", "Set B"),
            ("fa", " (شکل ۱) طراحی شده است:"),
        ],
        size_pt=9.0,
    )

    p3_1 = doc.add_paragraph()
    set_paragraph_rtl(p3_1, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p3_1,
        [
            ("fa", "(۱) بدنه سازه‌ای و جرم جاذب چگال: ", True),
            ("fa", "بدنه میله از فولاد آلیاژی "),
            ("en", "AISI 4140"),
            ("fa", " به قطر خارجی "),
            ("en", "D = 80.0 mm"),
            ("fa", " و طول کل "),
            ("en", "960.0 mm"),
            ("fa", " ("),
            ("en", "640.0 mm"),
            ("fa", " اورهنگ با "),
            ("en", "L/D = 8"),
            ("fa", " و "),
            ("en", "320.0 mm"),
            ("fa", " شفت گیربند "),
            ("en", "4D"),
            ("fa", ") همراه با حفره هونینگ‌شده "),
            ("en", "Ø48.0 x 190.0 mm"),
            ("fa", " (ضخامت دیواره "),
            ("en", "16.0 mm"),
            ("fa", "، حفظ "),
            ("en", "87.04%"),
            ("fa", " ممان اینرسی مقطع توپر) ساخته می‌شود. درون حفره، یک هسته سنگین آلیاژ تنگستن ("),
            ("en", "W-Ni-Fe"),
            ("fa", " با چگالی "),
            ("en", "18.0 g/cm3"),
            ("fa", ") به ابعاد "),
            ("en", "Ø40.0 x 132.0 mm"),
            ("fa", " و جرم خالص "),
            ("en", "m_d = 2.986 kg"),
            ("fa", " قرار می‌گیرد."),
        ],
        size_pt=9.0,
    )

    p3_2 = doc.add_paragraph()
    set_paragraph_rtl(p3_2, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p3_2,
        [
            ("fa", "(۲) محفظه میرایی ویسکوز-الاستومری و لقی کنترل‌شده: ", True),
            ("fa", "هسته تنگستنی میان دو رینگ الاستومری "),
            ("en", "Viton/FKM (OD 47 / ID 13 / t = 10 mm)"),
            ("fa", " مهار شده و درون "),
            ("en", "121.35 mL"),
            ("fa", " روغن سیلیکون "),
            ("en", "PDMS"),
            ("fa", " با گرانروی "),
            ("en", "10,000 cSt"),
            ("fa", " ("),
            ("en", "88%"),
            ("fa", " پرشدگی فضای خالص "),
            ("en", "137.90 mL"),
            ("fa", ") شناور است. لقی شعاعی فعال "),
            ("en", "0.75 mm"),
            ("fa", " از طریق پله حفره و بوش راهنمای "),
            ("en", "PTFE (Ø41.5 mm)"),
            ("fa", " برای تأمین ضریب اطمینان "),
            ("en", "SF >= 1.5"),
            ("fa", " تثبیت می‌شود."),
        ],
        size_pt=9.0,
    )

    p3_3 = doc.add_paragraph()
    set_paragraph_rtl(p3_3, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p3_3,
        [
            ("fa", "(۳) مکانیزم پیش‌بارگذاری مکانیکی و راهنمای هوشمند "),
            ("en", "FFT", True),
            ("fa", ": ", True),
            ("fa", "پیچ پیش‌بارگذاری انتهایی "),
            ("en", "M16 x 1.5"),
            ("fa", " (کورس "),
            ("en", "0-6.0 mm"),
            ("fa", " معادل "),
            ("en", "4"),
            ("fa", " دور) همراه با بلبرینگ کف‌گرد "),
            ("en", "51102"),
            ("fa", " و میله انتقال فشار "),
            ("en", "Ø12.0 mm"),
            ("fa", " سختی الاستومر را در بازه فرکانسی "),
            ("en", "130-210 Hz"),
            ("fa", " تنظیم می‌کند. هم‌زمان، ماژول شتاب‌سنج صنعتی ("),
            ("en", "IEPE 786A / ADXL1002 IP67"),
            ("fa", ") و پردازشگر "),
            ("en", "STM32"),
            ("fa", " با فیلتر شانه‌ای حذف هارمونیک‌های اسپیندل، روی فلنج عقبی (دور از براده و کولانت) نصب شده و مقدار چرخش بهینه پیچ را به اپراتور نمایش می‌دهد."),
        ],
        size_pt=9.0,
    )

    # Figure 2
    fig2_path = os.path.abspath("Phase 1/Deliverables/figures/path3_stability_lobes.png")
    if os.path.exists(fig2_path):
        pf2 = doc.add_paragraph()
        set_paragraph_rtl(pf2, WD_ALIGN_PARAGRAPH.CENTER, space_before=1.0, space_after=0.5, keep_with_next=True)
        pf2.add_run().add_picture(fig2_path, width=Cm(6.8))
        pc2 = doc.add_paragraph()
        set_paragraph_rtl(pc2, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=1.2)
        add_mixed(
            pc2,
            [
                ("fa", "شکل ۲- ", True),
                ("fa", "نمودار تحلیلی لوب‌های پایداری "),
                ("en", "Set B"),
                ("fa", " با اعمال ضریب اطمینان "),
                ("en", "SF = 1.5"),
                ("fa", " در بازه سرعت دورانی "),
                ("en", "300-1,200 RPM"),
            ],
            size_pt=8.0,
        )

    # Section 4
    add_academic_heading(doc, "۴- مزایای رقابتی در مقایسه با راهکارهای موجود")
    p4 = doc.add_paragraph()
    set_paragraph_rtl(p4, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p4,
        [
            ("fa", "۱. تنظیم‌پذیری فرکانس در بازه وسیع: ", True),
            ("fa", "بر خلاف ابزارهای پسیو تجاری فرکانس‌ثابت، اپراتور می‌تواند میراگر میراسا را با تغییرات انعطاف تارت یا تغییر اورهنگ ("),
            ("en", "L/D >= 6"),
            ("fa", ") مجدداً روی فرکانس بهینه چتر سیمز ("),
            ("en", "f_d,Sims = 133.82 Hz"),
            ("fa", " در "),
            ("en", "L/D = 8"),
            ("fa", ") تنظیم کند. "),
            ("fa", "۲. دوام کارگاهی و ایمنی حسگر: ", True),
            ("fa", "حذف مدارهای ولتاژ بالا در ناحیه برش و انتقال ماژول سنسوری به فلنج عقب موجب حفاظت کامل در برابر کولانت و براده داغ می‌شود. "),
            ("fa", "۳. بومی‌سازی و صرفه اقتصادی: ", True),
            ("fa", "ماشین‌کاری بدنه و مونتاژ در داخل کشور وابستگی ارزی به ابزارهای گران‌قیمت وارداتی را به‌طور معناداری کاهش می‌دهد."),
        ],
        size_pt=9.0,
    )

    # Section 5
    add_academic_heading(doc, [("fa", "۵- امکان‌سنجی فنی، مشخصات منجمد "), ("en", "Set B"), ("fa", " و برنامه اعتبارسنجی")])
    p5 = doc.add_paragraph()
    set_paragraph_rtl(p5, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p5,
        [
            ("fa", "تحلیل‌های عددی دینامیکی در پایتون/متلب با لحاظ جرم مودال تیر ("),
            ("en", "m_1 = 4.85 kg"),
            ("fa", ")، انعطاف تارت ("),
            ("en", "f_1 = 140.0 Hz"),
            ("fa", ")، نسبت جرمی مؤثر "),
            ("en", "mu = 0.319"),
            ("fa", "، پسماند "),
            ("en", "Viton (±3.5%)"),
            ("fa", " و تغییرات دمایی "),
            ("en", "PDMS (20-60 °C)"),
            ("fa", " انجام شده است (شکل ۲). کلیه نتایج جدول ۱ صرفاً مبنای طراحی تحلیلی بوده و صحه‌گذاری آزمایشگاهی آن‌ها (آزمون چکش مودال "),
            ("en", "FRF"),
            ("fa", " در آزمایشگاه "),
            ("en", "CAST"),
            ("fa", " و برش مقایسه‌ای "),
            ("en", "A/B"),
            ("fa", ") در فازهای اول و دوم اجرا خواهد شد."),
        ],
        size_pt=9.0,
    )

    p_tcap = doc.add_paragraph()
    set_paragraph_rtl(p_tcap, WD_ALIGN_PARAGRAPH.CENTER, space_before=1.0, space_after=0.8, keep_with_next=True)
    add_mixed(
        p_tcap,
        [
            ("fa", "جدول ۱: ", True),
            ("fa", "مشخصات مهندسی منجمدشده "),
            ("en", "Set B"),
            ("fa", " و اهداف طراحی سامانه میراسا ("),
            ("en", "SAVD"),
            ("fa", ")"),
        ],
        size_pt=8.5,
    )

    tbl = doc.add_table(rows=4, cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    t_widths = [Cm(2.9), Cm(5.1), Cm(2.9), Cm(5.1)]
    set_fixed_table_widths(tbl, t_widths)
    set_booktabs_borders(tbl, has_inner_rows=True)

    headers = [
        [("fa", "پارامتر / زیرسیستم")],
        [("fa", "مشخصه منجمدشده "), ("en", "Set B")],
        [("fa", "پارامتر / زیرسیستم")],
        [("fa", "مشخصه و هدف طراحی")],
    ]
    set_row_cant_split(tbl.rows[0], is_header=True)
    for c_i, h_segs in enumerate(headers):
        cell = tbl.cell(0, c_i)
        set_cell_shading(cell, "F2F2F2")
        set_cell_margins(cell, top=14, bottom=14, left=30, right=30)
        pc = cell.paragraphs[0]
        set_paragraph_rtl(pc, WD_ALIGN_PARAGRAPH.CENTER, space_before=0.5, space_after=0.5, keep_with_next=True)
        add_mixed(pc, h_segs, size_pt=8.0, bold_all=True)

    rows_data = [
        (
            [("fa", "بدنه فولادی (", True), ("en", "4140", True), ("fa", ")", True)],
            [("en", "D = 80.0 mm"), ("fa", "، "), ("en", "L = 960.0 mm (640+320)")],
            [("fa", "بازه فرکانس تنظیم‌پذیر", True)],
            [("en", "130-210 Hz (f1 = 140.0 Hz, mu = 0.319)")],
        ),
        (
            [("fa", "حفره و هسته تنگستن", True)],
            [("en", "Ø48 x 190 mm"), ("fa", "؛ هسته "), ("en", "W-Ni-Fe 2.986 kg")],
            [("fa", "پیش‌بار و حسگر", True)],
            [("fa", "پیچ "), ("en", "M16 x 1.5"), ("fa", "؛ "), ("en", "IEPE/ADXL1002 + STM32")],
        ),
        (
            [("fa", "سیال و لقی شعاعی", True)],
            [("en", "PDMS 10,000 cSt (121.35 mL)"), ("fa", "؛ لقی "), ("en", "0.75 mm")],
            [("fa", "ضریب اطمینان و زبری", True)],
            [("en", "SF >= 1.5"), ("fa", "؛ هدف برش "), ("en", "A/B: Ra <= 1.6 µm")],
        ),
    ]
    for r_i, r_segs in enumerate(rows_data):
        row = tbl.rows[r_i + 1]
        set_row_cant_split(row)
        for c_i, segs in enumerate(r_segs):
            cell = row.cells[c_i]
            set_cell_margins(cell, top=12, bottom=12, left=30, right=30)
            pc = cell.paragraphs[0]
            set_paragraph_rtl(pc, WD_ALIGN_PARAGRAPH.CENTER if c_i % 2 == 0 else WD_ALIGN_PARAGRAPH.RIGHT, space_before=0.5, space_after=0.5)
            add_mixed(pc, segs, size_pt=7.8)

    # Section 6
    add_academic_heading(doc, "۶- جمع‌بندی و نتیجه‌گیری")
    p6 = doc.add_paragraph()
    set_paragraph_rtl(p6, WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=1.0, line_spacing=1.06, first_line_indent_cm=1.0)
    add_mixed(
        p6,
        [
            ("fa", "طراحی میله تراشکاری هوشمند "),
            ("en", "Mirasa SAVD"),
            ("fa", " بر مبنای پیکربندی "),
            ("en", "Set B"),
            ("fa", "، ترکیبی عملی و مقاوم از میراگر جرمی ویسکوز-الاستومری با قابلیت تنظیم دستی و راهنمای سنسوری "),
            ("en", "FFT"),
            ("fa", " را برای سرکوب چتر در قطعات طویل ("),
            ("en", "L/D >= 6"),
            ("fa", ") ارائه می‌دهد. اجرای گام‌به‌گام ساخت بومی بدنه، کالیبراسیون آزمایشگاهی و آزمون برش کارگاهی، زمینه را برای جایگزینی اقتصادی ابزارهای وارداتی در صنایع سنگین کشور فراهم می‌کند."),
        ],
        size_pt=9.0,
    )

    # Section 7: References
    add_academic_heading(doc, "۷- فهرست مراجع")
    refs = [
        "[1] Y. Altintas and M. Weck, \"Chatter stability of metal cutting and grinding,\" CIRP Annals, vol. 53, no. 2, pp. 619-642, 2004.",
        "[2] N. D. Sims, \"Vibration absorbers for chatter suppression: A new analytical tuning methodology,\" J. Sound Vib., vol. 301, no. 3-5, pp. 592-607, 2007.",
        "[3] J. P. Den Hartog, Mechanical Vibrations, 4th ed. New York, NY, USA: McGraw-Hill, 1956.",
        "[4] ASTM International, \"ASTM B777: Standard Specification for Tungsten Base, High-Density Metal,\" West Conshohocken, PA, USA.",
    ]
    for ref_txt in refs:
        pr = doc.add_paragraph()
        pr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pPr = pr._p.get_or_add_pPr()
        for old in pPr.findall(qn("w:bidi")):
            pPr.remove(old)
        spPr = OxmlElement("w:spacing")
        spPr.set(qn("w:before"), "0")
        spPr.set(qn("w:after"), "12")
        spPr.set(qn("w:line"), "235")
        spPr.set(qn("w:lineRule"), "auto")
        pPr.append(spPr)
        add_ltr_run(pr, ref_txt, size_pt=7.8)

    normalize_ooxml_order(doc)
    out_path = os.path.abspath("Phase 1/Deliverables/Startup_Sharifi_Ph1_Report.docx")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    doc.save(out_path)
    update_theme_fonts(out_path)
    print(f"Successfully generated: {out_path}")


if __name__ == "__main__":
    main()
