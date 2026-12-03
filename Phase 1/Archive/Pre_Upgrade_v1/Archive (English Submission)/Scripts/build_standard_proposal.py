import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

def create_academic_proposal():
    doc = docx.Document()

    COLOR_BLACK = RGBColor(0, 0, 0)
    HEX_BLACK = "000000"
    HEX_BORDER = "333333"
    HEX_HEADER_BG = "F0F0F0"
    HEX_ZEBRA_BG = "FAFAFA"

    # ==========================================
    # SECTION 1: DEDICATED COVER PAGE (صفحه جلد)
    # ==========================================
    sec_cover = doc.sections[0]
    sec_cover.page_width = Inches(8.27)   # A4 Width (21.0 cm)
    sec_cover.page_height = Inches(11.69) # A4 Height (29.7 cm)
    sec_cover.top_margin = Inches(0.85)
    sec_cover.bottom_margin = Inches(0.85)
    sec_cover.left_margin = Inches(0.9)
    sec_cover.right_margin = Inches(0.9)

    # Cover Page has NO header and NO footer / page number (Pamphlet 6-1-2)
    sec_cover.header.is_linked_to_previous = False
    sec_cover.footer.is_linked_to_previous = False

    # XML Helper Functions
    def set_cell_background(cell, fill_hex):
        shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), fill_hex))
        cell._tc.get_or_add_tcPr().append(shd)

    def set_cell_margins(cell, top=45, bottom=45, left=70, right=70):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(r'<w:tcMar {}><w:top w:w="{}" w:type="dxa"/><w:bottom w:w="{}" w:type="dxa"/><w:left w:w="{}" w:type="dxa"/><w:right w:w="{}" w:type="dxa"/></w:tcMar>'.format(nsdecls('w'), top, bottom, left, right))
        tcPr.append(tcMar)

    def set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3"):
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(r'''
            <w:tcBorders {} >
                <w:top w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
                <w:left w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
                <w:bottom w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
                <w:right w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            </w:tcBorders>
        '''.format(nsdecls('w'), top, sz, color, left, sz, color, bottom, sz, color, right, sz, color))
        tcPr.append(borders)

    # --- COVER CONTENT ---
    # 1. Logo
    if os.path.exists("ut_logo.png"):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(0)
        p_logo.paragraph_format.space_after = Pt(10)
        r_logo = p_logo.add_run()
        r_logo.add_picture("ut_logo.png", height=Inches(1.25))

    # 2. Institution Names (Times New Roman Bold Black per Pamphlet 6-1-1)
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(2)
    p_inst.paragraph_format.line_spacing = 1.15
    
    r_u1 = p_inst.add_run("UNIVERSITY OF TEHRAN\n")
    r_u1.font.name = "Times New Roman"
    r_u1.font.size = Pt(14)
    r_u1.font.bold = True
    r_u1.font.color.rgb = COLOR_BLACK

    r_u2 = p_inst.add_run("FACULTY OF ENGINEERING • SCHOOL OF MECHANICAL ENGINEERING\n")
    r_u2.font.name = "Times New Roman"
    r_u2.font.size = Pt(11)
    r_u2.font.bold = True
    r_u2.font.color.rgb = COLOR_BLACK

    r_u3 = p_inst.add_run("CENTER OF ADVANCED SYSTEMS AND TECHNOLOGIES (CAST)")
    r_u3.font.name = "Times New Roman"
    r_u3.font.size = Pt(10)
    r_u3.font.color.rgb = COLOR_BLACK

    # Spacing before title
    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(45)
    p_sp1.paragraph_format.space_after = Pt(0)

    # Document Classification
    p_type = doc.add_paragraph()
    p_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_type.paragraph_format.space_before = Pt(0)
    p_type.paragraph_format.space_after = Pt(8)
    r_type = p_type.add_run("STARTUP SIMULATION PROJECT PROPOSAL — PHASE 1")
    r_type.font.name = "Times New Roman"
    r_type.font.size = Pt(11)
    r_type.font.bold = True
    r_type.font.color.rgb = COLOR_BLACK

    # Project Title (17 pt Bold Times New Roman)
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(10)
    p_title.paragraph_format.line_spacing = 1.2
    r_t = p_title.add_run("SMART AUTOMATIC ACTIVE VIBRATION DAMPER (SAVD) FOR HEAVY-DUTY TURNING OF LARGE INDUSTRIAL WORKPIECES")
    r_t.font.name = "Times New Roman"
    r_t.font.size = Pt(16)
    r_t.font.bold = True
    r_t.font.color.rgb = COLOR_BLACK

    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(45)
    r_sub = p_sub.add_run("Real-Time Predictive Chatter Cancellation via Dynamic Counter-Force Actuation on Non-Fixtured Flexible Rotors")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11.5)
    r_sub.font.color.rgb = COLOR_BLACK

    # Authors Block
    p_auth_head = doc.add_paragraph()
    p_auth_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth_head.paragraph_format.space_before = Pt(0)
    p_auth_head.paragraph_format.space_after = Pt(6)
    r_ah = p_auth_head.add_run("Prepared and Submitted by Project Group:")
    r_ah.font.name = "Times New Roman"
    r_ah.font.size = Pt(11)
    r_ah.font.bold = True
    r_ah.font.color.rgb = COLOR_BLACK

    p_team = doc.add_paragraph()
    p_team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_team.paragraph_format.space_before = Pt(0)
    p_team.paragraph_format.space_after = Pt(40)
    p_team.paragraph_format.line_spacing = 1.25

    team_members = [
        "Amirali Navidi (Team Lead / Project Manager)",
        "Saghi Asadi",
        "Sina Sharifi",
        "Anahita Kakavand",
        "Tahmineh Abouii",
        "Mohammad Besharat"
    ]
    for mi, m in enumerate(team_members):
        rm = p_team.add_run(m + ("\n" if mi < len(team_members)-1 else ""))
        rm.font.name = "Times New Roman"
        rm.font.size = Pt(11)
        rm.font.color.rgb = COLOR_BLACK
        if "Team Lead" in m:
            rm.font.bold = True

    # Course & Supervisor
    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_course.paragraph_format.space_before = Pt(0)
    p_course.paragraph_format.space_after = Pt(2)
    rc1 = p_course.add_run("Course: Mechanical Vibrations (Fall 2026 / Aban 1405)\n")
    rc1.font.name = "Times New Roman"
    rc1.font.size = Pt(11)
    rc1.font.color.rgb = COLOR_BLACK

    rc2 = p_course.add_run("Project Supervisor & Course Instructor: ")
    rc2.font.name = "Times New Roman"
    rc2.font.size = Pt(11)
    rc2.font.color.rgb = COLOR_BLACK
    rc3 = p_course.add_run("Prof. Aghil Yousefi-Koma")
    rc3.font.name = "Times New Roman"
    rc3.font.size = Pt(11)
    rc3.font.bold = True
    rc3.font.color.rgb = COLOR_BLACK

    # Spacing before footer location
    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(35)
    p_sp2.paragraph_format.space_after = Pt(0)

    # Date and Location
    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(0)
    p_bot.paragraph_format.space_after = Pt(0)
    r_loc = p_bot.add_run("School of Mechanical Engineering, University of Tehran\nTehran, Iran")
    r_loc.font.name = "Times New Roman"
    r_loc.font.size = Pt(10.5)
    r_loc.font.color.rgb = COLOR_BLACK

    # ==========================================
    # SECTION 2: PROPOSAL REPORT BODY (EXACTLY 2 PAGES)
    # ==========================================
    sec_body = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_body.page_width = Inches(8.27)
    sec_body.page_height = Inches(11.69)
    sec_body.top_margin = Inches(0.65)
    sec_body.bottom_margin = Inches(0.65)
    sec_body.left_margin = Inches(0.7)
    sec_body.right_margin = Inches(0.7)

    sec_body.header.is_linked_to_previous = False
    sec_body.footer.is_linked_to_previous = False

    # Running Header per Pamphlet 6-1-3
    header2 = sec_body.header
    hp2 = header2.paragraphs[0]
    hp2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp2.paragraph_format.space_after = Pt(2)
    hr1 = hp2.add_run("University of Tehran • School of Mechanical Engineering • Mechanical Vibrations")
    hr1.font.name = "Times New Roman"
    hr1.font.size = Pt(8.5)
    hr1.font.color.rgb = COLOR_BLACK

    hpPr2 = hp2._p.get_or_add_pPr()
    hpBdr2 = parse_xml(r'<w:pBdr {}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="{}"/></w:pBdr>'.format(nsdecls('w'), HEX_BORDER))
    hpPr2.append(hpBdr2)

    # Running Footer per Pamphlet 6-1-2
    footer2 = sec_body.footer
    fp2 = footer2.paragraphs[0]
    fp2.paragraph_format.space_before = Pt(2)
    fr1 = fp2.add_run("Smart Active Vibration Damper (SAVD) — Proposal Phase 1")
    fr1.font.name = "Times New Roman"
    fr1.font.size = Pt(8.5)
    fr1.font.color.rgb = COLOR_BLACK

    fr2 = fp2.add_run("\t\tPage ")
    fr2.font.name = "Times New Roman"
    fr2.font.size = Pt(8.5)
    fr2.font.color.rgb = COLOR_BLACK

    # Insert PAGE and NUMPAGES fields
    fldPage = parse_xml(r'<w:fldSimple {} w:instr="PAGE"/>'.format(nsdecls('w')))
    fp2._p.append(fldPage)

    fr3 = fp2.add_run(" of ")
    fr3.font.name = "Times New Roman"
    fr3.font.size = Pt(8.5)
    fr3.font.color.rgb = COLOR_BLACK

    fldNum = parse_xml(r'<w:fldSimple {} w:instr="NUMPAGES"/>'.format(nsdecls('w')))
    fp2._p.append(fldNum)

    # Helpers for Body Formatting
    def add_h1(text, space_before=5, space_after=2):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = COLOR_BLACK
        return p

    def add_body(text, space_after=2.5, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.10
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            bp = p.add_run(bold_prefix)
            bp.font.name = "Times New Roman"
            bp.font.size = Pt(9.0)
            bp.font.bold = True
            bp.font.color.rgb = COLOR_BLACK
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(9.0)
        run.font.color.rgb = COLOR_BLACK
        return p

    # --- BODY PAGE 1 CONTENT ---
    # Top Project Control Sheet Table (from Proposal Template.docx Table 0, 1, 4)
    table_ctrl = doc.add_table(rows=3, cols=2)
    table_ctrl.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_ctrl.autofit = False

    t_widths = [Inches(3.43), Inches(3.44)]
    
    # Cell (0,0): Project & Client
    c00 = table_ctrl.cell(0, 0)
    c00.width = t_widths[0]
    set_cell_background(c00, HEX_HEADER_BG)
    set_cell_margins(c00, top=30, bottom=30, left=45, right=45)
    set_cell_borders(c00, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    p00 = c00.paragraphs[0]
    p00.paragraph_format.space_after = Pt(0)
    p00.paragraph_format.line_spacing = 1.05
    r00_h = p00.add_run("Project: ")
    r00_h.font.name = "Times New Roman"
    r00_h.font.size = Pt(8.0)
    r00_h.font.bold = True
    r00_v = p00.add_run("Smart Active Vibration Damper (SAVD) for Industrial Lathes\n")
    r00_v.font.name = "Times New Roman"
    r00_v.font.size = Pt(8.0)
    r00_c = p00.add_run("Target Client: ")
    r00_c.font.name = "Times New Roman"
    r00_c.font.size = Pt(8.0)
    r00_c.font.bold = True
    r00_cv = p00.add_run("Heavy Turbomachinery & Marine Sectors (MAPNA Group, SADRA)")
    r00_cv.font.name = "Times New Roman"
    r00_cv.font.size = Pt(8.0)

    # Cell (0,1): Contractor & Principal Investigator
    c01 = table_ctrl.cell(0, 1)
    c01.width = t_widths[1]
    set_cell_background(c01, HEX_HEADER_BG)
    set_cell_margins(c01, top=30, bottom=30, left=45, right=45)
    set_cell_borders(c01, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    p01 = c01.paragraphs[0]
    p01.paragraph_format.space_after = Pt(0)
    p01.paragraph_format.line_spacing = 1.05
    r01_h = p01.add_run("Legal Contractor: ")
    r01_h.font.name = "Times New Roman"
    r01_h.font.size = Pt(8.0)
    r01_h.font.bold = True
    r01_v = p01.add_run("CAST, School of Mechanical Eng., Univ. of Tehran\n")
    r01_v.font.name = "Times New Roman"
    r01_v.font.size = Pt(8.0)
    r01_l = p01.add_run("Team Lead: ")
    r01_l.font.name = "Times New Roman"
    r01_l.font.size = Pt(8.0)
    r01_l.font.bold = True
    r01_lv = p01.add_run("Amirali Navidi (Email: amirali.navidi@ut.ac.ir)")
    r01_lv.font.name = "Times New Roman"
    r01_lv.font.size = Pt(8.0)

    # Cell (1,0): Budget & Duration
    c10 = table_ctrl.cell(1, 0)
    c10.width = t_widths[0]
    set_cell_background(c10, "FFFFFF")
    set_cell_margins(c10, top=25, bottom=25, left=45, right=45)
    set_cell_borders(c10, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
    p10 = c10.paragraphs[0]
    p10.paragraph_format.space_after = Pt(0)
    r10 = p10.add_run("Budget: $46,000 USD (4.60 B IRR)   |   Duration: 6 Months (24 Wks)")
    r10.font.name = "Times New Roman"
    r10.font.size = Pt(8.0)
    r10.font.bold = True

    # Cell (1,1): Project Team Members
    c11 = table_ctrl.cell(1, 1)
    c11.width = t_widths[1]
    set_cell_background(c11, "FFFFFF")
    set_cell_margins(c11, top=25, bottom=25, left=45, right=45)
    set_cell_borders(c11, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
    p11 = c11.paragraphs[0]
    p11.paragraph_format.space_after = Pt(0)
    r11 = p11.add_run("Team: A. Navidi (Lead), S. Asadi, S. Sharifi, A. Kakavand, T. Abouii, M. Besharat")
    r11.font.name = "Times New Roman"
    r11.font.size = Pt(8.0)

    # Row 2: Approvals (Full span)
    c20 = table_ctrl.cell(2, 0)
    c21 = table_ctrl.cell(2, 1)
    c20.merge(c21)
    c20.width = Inches(6.87)
    set_cell_background(c20, HEX_HEADER_BG)
    set_cell_margins(c20, top=25, bottom=25, left=45, right=45)
    set_cell_borders(c20, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
    p20 = c20.paragraphs[0]
    p20.paragraph_format.space_after = Pt(0)
    r20 = p20.add_run("Document Status: Phase 1 Proposal (Rev 1.0)  |  Created: A. Navidi  |  Verified: S. Asadi  |  Approved: Prof. A. Yousefi-Koma")
    r20.font.name = "Times New Roman"
    r20.font.size = Pt(7.8)
    r20.font.bold = True

    # Section 1
    add_h1("1. Problem Definition and Industrial Context", space_before=5, space_after=1.5)
    add_body(
        "Heavy-duty lathe turning is essential for manufacturing massive axisymmetric components, including gas and steam turbine rotors, marine propulsion shafts, and thick-walled petrochemical pressure vessels (lengths exceeding 10 m, diameters over 1.5 m, weights 10–60 tons). Due to their extreme length-to-diameter ratio (L/D > 8) and high compliance, these workpieces possess very low structural stiffness and minimal modal damping.",
        space_after=2,
        bold_prefix="Industrial Context: "
    )
    add_body(
        "In standard turning, intermediate kinematic supports such as steady rests ('linets') are used. However, for massive industrial forgings, conventional steady rests cannot be used due to: (1) Complex stepped geometries, tapers, and pre-machined circumferential turbine blade slots that preclude continuous cylindrical roller contact; (2) Rough, non-uniform as-forged outer skins that rapidly destroy steady rest bearings and induce heavy runout; (3) Severe physical envelope constraints and tool carriage interference; and (4) High localized rotational friction and thermal expansion that induce severe workpiece distortion.",
        space_after=2,
        bold_prefix="Impossibility of Conventional Steady Rests: "
    )
    add_body(
        "Machining without intermediate support triggers violent self-excited regenerative chatter. Dynamic cutting forces modulate chip thickness and excite flexural natural modes, leading to explosive carbide insert fractures with dangerous projectile shrapnel, severe spindle bearing overload, dimensional out-of-tolerance, and permanent scrapping of raw forgings valued between $150,000 and $500,000 each. An autonomous, non-fixtured solution is urgently required.",
        space_after=3,
        bold_prefix="Catastrophic Hazards & Economic Impact: "
    )

    # Section 2
    add_h1("2. Research Background and Active Control Frontier", space_before=4, space_after=1.5)
    add_body(
        "Chatter vibration in metal cutting is governed by regenerative phase lags between subsequent tool passes [1]. While passive tuned mass dampers (TMDs) are deployed in conventional machine tools, they are fundamentally constrained by fixed tuning parameters: they cannot adapt to continuous workpiece natural frequency shifts caused by heavy mass removal, tool traverse, and variable spindle speeds [2]. Active vibration control (AVC) using destructive dynamic interference represents the modern frontier, dynamically injecting counter-forces to cancel oscillations irrespective of workpiece geometry [3].",
        space_after=3
    )

    # Section 3
    add_h1("3. Proposed Solution and Technical Methodology", space_before=4, space_after=1.5)
    add_body(
        "The Smart Automatic Active Vibration Damper (SAVD) enforces destructive dynamic interference at the tool-workpiece interface. Rather than attempting to rigidly brace the massive workpiece, SAVD continuously tracks cutting oscillations, predicts impending chatter harmonics via a real-time state estimator, and actively injects an equal-magnitude, 180° counter-phase dynamic force (F_anti(t) = -F_vib(t)) directly beneath the cutting insert. Net dynamic excitation is cancelled (F_net(t) ≈ F_static), eliminating regenerative waviness.",
        space_after=2,
        bold_prefix="Core Operating Principle: "
    )
    add_body(
        "Dual-channel sensing combines non-contact eddy-current displacement sensors (tracking shaft flexural deflection and eccentricity) with tri-axial tool accelerometers capturing high-frequency chatter harmonics up to 5 kHz. An industrial FPGA/DSP unit executes an adaptive Filtered-X LMS (FxLMS) algorithm with an autoregressive (AR) chatter predictor (< 35 μs latency). Actuation is delivered by a preloaded high-force Piezoelectric Stack Actuator (PZT, 12 kN dynamic force, ±75 μm stroke) embedded in an active tool holder cartridge.",
        space_after=2.5,
        bold_prefix="Subsystem Integration: "
    )

    # Figure 1
    if os.path.exists("active_vibration_cancellation_diagram.png"):
        dp = doc.add_paragraph()
        dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        dp.paragraph_format.space_before = Pt(1)
        dp.paragraph_format.space_after = Pt(1)
        dp.add_run().add_picture("active_vibration_cancellation_diagram.png", width=Inches(6.85))

        fcap = doc.add_paragraph()
        fcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fcap.paragraph_format.space_before = Pt(0)
        fcap.paragraph_format.space_after = Pt(2)
        r_fb = fcap.add_run("Figure 1: ")
        r_fb.font.name = "Times New Roman"
        r_fb.font.size = Pt(8.0)
        r_fb.font.bold = True
        r_fb.font.color.rgb = COLOR_BLACK
        r_ft = fcap.add_run("Closed-loop architecture of the Smart Active Vibration Damper (SAVD) showing destructive counter-vibration generation.")
        r_ft.font.name = "Times New Roman"
        r_ft.font.size = Pt(8.0)
        r_ft.font.color.rgb = COLOR_BLACK

    # --- PAGE BREAK TO BODY PAGE 2 ---
    doc.add_page_break()

    # --- BODY PAGE 2 CONTENT ---
    add_h1("4. Target Industrial Applications and Commercial Viability", space_before=0, space_after=1.5)
    add_body(
        "Gas & steam turbine rotor shafts (MAPNA Group, Siemens Energy) with stepped profiles and blade root slots where mechanical linets cannot operate; (2) Marine Propulsion: Long ship propeller drive shafts (lengths up to 25 m, SADRA, ISOICO) subject to low-frequency flexural-torsional resonance; (3) Petrochemical Plants: Thick-walled deep-well drill collars and high-pressure reactor tubes requiring mirror surface finishes (Ra < 0.8 μm).",
        space_after=3,
        bold_prefix="Strategic Target Sectors: (1) Power Generation: "
    )

    # Section 5: Implementation Schedule (Table 2)
    add_h1("5. Project Implementation and 24-Week Gantt Schedule", space_before=4, space_after=1.5)
    
    tcap_sched = doc.add_paragraph()
    tcap_sched.paragraph_format.space_before = Pt(1)
    tcap_sched.paragraph_format.space_after = Pt(1)
    r_t2b = tcap_sched.add_run("Table 2: ")
    r_t2b.font.name = "Times New Roman"
    r_t2b.font.size = Pt(8.0)
    r_t2b.font.bold = True
    r_t2b.font.color.rgb = COLOR_BLACK
    r_t2t = tcap_sched.add_run("Four-phase development plan, activity breakdown, and deliverable milestone schedule.")
    r_t2t.font.name = "Times New Roman"
    r_t2t.font.size = Pt(8.0)
    r_t2t.font.color.rgb = COLOR_BLACK

    sched_table = doc.add_table(rows=5, cols=4)
    sched_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sched_table.autofit = False

    sc_widths = [Inches(0.9), Inches(3.4), Inches(1.1), Inches(1.47)]
    sc_headers = ["Phase", "Key Engineering Activities & Milestones", "Duration", "Target Deliverable"]

    for ci, h in enumerate(sc_headers):
        c = sched_table.cell(0, ci)
        c.width = sc_widths[ci]
        set_cell_background(c, HEX_HEADER_BG)
        set_cell_margins(c, top=30, bottom=30, left=45, right=45)
        set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.0)
        r.font.bold = True
        r.font.color.rgb = COLOR_BLACK

    sched_data = [
        ("Phase 1", "Workpiece analytical modeling (Euler-Bernoulli/FEA), dynamic cutting force simulation, stability lobe diagram (SLD) derivation.", "Weeks 1–6", "Validated Model & SLD Report"),
        ("Phase 2", "Selection of high-force PZT stack actuators, non-contact eddy current probes, mechanical CAD/FEA design of active tool cartridge.", "Weeks 7–12", "Hardware Prototype Assembly"),
        ("Phase 3", "FPGA/DSP real-time FxLMS adaptive filter coding, laboratory shaker test rig evaluation, latency minimization & phase calibration.", "Weeks 13–18", "Tuned Real-Time Controller"),
        ("Phase 4", "Integration on industrial pilot lathe, turning trials on flexible test workpieces, surface finish (Ra) validation, final documentation.", "Weeks 19–24", "Full System Verification Report")
    ]

    for ri, rdata in enumerate(sched_data):
        r_cells = sched_table.rows[ri+1].cells
        bg_col = HEX_ZEBRA_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(rdata):
            c = r_cells[ci]
            c.width = sc_widths[ci]
            set_cell_background(c, bg_col)
            set_cell_margins(c, top=25, bottom=25, left=40, right=40)
            set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(7.8)
            r.font.color.rgb = COLOR_BLACK
            if ci == 0:
                r.font.bold = True

    # Section 6: Budget Breakdown (Table 3)
    add_h1("6. Project Budget Breakdown and Resource Allocation", space_before=4, space_after=1.5)

    tcap_bud = doc.add_paragraph()
    tcap_bud.paragraph_format.space_before = Pt(1)
    tcap_bud.paragraph_format.space_after = Pt(1)
    r_t3b = tcap_bud.add_run("Table 3: ")
    r_t3b.font.name = "Times New Roman"
    r_t3b.font.size = Pt(8.0)
    r_t3b.font.bold = True
    r_t3b.font.color.rgb = COLOR_BLACK
    r_t3t = tcap_bud.add_run("Project budget breakdown across 6 months (USD & IRR Equivalent).")
    r_t3t.font.name = "Times New Roman"
    r_t3t.font.size = Pt(8.0)
    r_t3t.font.color.rgb = COLOR_BLACK

    bud_table = doc.add_table(rows=6, cols=4)
    bud_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bud_table.autofit = False

    b_widths = [Inches(0.6), Inches(3.67), Inches(1.3), Inches(1.3)]
    b_headers = ["Item", "Expense Category and Description", "Cost (USD)", "Est. IRR (Billion)"]

    for ci, h in enumerate(b_headers):
        c = bud_table.cell(0, ci)
        c.width = b_widths[ci]
        set_cell_background(c, HEX_HEADER_BG)
        set_cell_margins(c, top=30, bottom=30, left=45, right=45)
        set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.0)
        r.font.bold = True
        r.font.color.rgb = COLOR_BLACK

    bud_data = [
        ("1", "Preloaded High-Force PZT Actuator Stack & Fast Bipolar Switching Amplifier", "$14,500", "1.45 B"),
        ("2", "Instrumentation: Non-Contact Eddy Current Probes & Tri-Axial Accelerometers", "$7,200", "0.72 B"),
        ("3", "Embedded FPGA Real-Time Board & Tool Cartridge Precision CNC Fabrication", "$6,500", "0.65 B"),
        ("4", "Lathe Facility Rental, Test Shaft Billets & Consumable Cutting Inserts", "$5,800", "0.58 B"),
        ("5", "Engineering Personnel (6 Engineers, 6 Months) & Overhead / Contingency (10%)", "$12,000", "1.20 B")
    ]

    for ri, rdata in enumerate(bud_data):
        r_cells = bud_table.rows[ri+1].cells
        bg_col = HEX_ZEBRA_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(rdata):
            c = r_cells[ci]
            c.width = b_widths[ci]
            set_cell_background(c, bg_col)
            set_cell_margins(c, top=20, bottom=20, left=40, right=40)
            set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(7.8)
            r.font.color.rgb = COLOR_BLACK
            if ci == 0:
                r.font.bold = True

    # Total row
    r_btot = bud_table.add_row()
    for ci in range(4):
        c = r_btot.cells[ci]
        c.width = b_widths[ci]
        set_cell_background(c, HEX_HEADER_BG)
        set_cell_margins(c, top=25, bottom=25, left=40, right=40)
        set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    r_btot.cells[1].paragraphs[0].text = "TOTAL ESTIMATED PROJECT INVESTMENT"
    r_btot.cells[1].paragraphs[0].runs[0].font.name = "Times New Roman"
    r_btot.cells[1].paragraphs[0].runs[0].font.bold = True
    r_btot.cells[1].paragraphs[0].runs[0].font.size = Pt(8.0)
    r_btot.cells[2].paragraphs[0].text = "$46,000"
    r_btot.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_btot.cells[2].paragraphs[0].runs[0].font.name = "Times New Roman"
    r_btot.cells[2].paragraphs[0].runs[0].font.bold = True
    r_btot.cells[2].paragraphs[0].runs[0].font.size = Pt(8.0)
    r_btot.cells[3].paragraphs[0].text = "4.60 B IRR"
    r_btot.cells[3].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_btot.cells[3].paragraphs[0].runs[0].font.name = "Times New Roman"
    r_btot.cells[3].paragraphs[0].runs[0].font.bold = True
    r_btot.cells[3].paragraphs[0].runs[0].font.size = Pt(8.0)

    # Section 7: Team Organization (Table 4)
    add_h1("7. Team Organization and Task Distribution", space_before=4, space_after=1.5)

    tcap_team = doc.add_paragraph()
    tcap_team.paragraph_format.space_before = Pt(1)
    tcap_team.paragraph_format.space_after = Pt(1)
    r_t4b = tcap_team.add_run("Table 4: ")
    r_t4b.font.name = "Times New Roman"
    r_t4b.font.size = Pt(8.0)
    r_t4b.font.bold = True
    r_t4b.font.color.rgb = COLOR_BLACK
    r_t4t = tcap_team.add_run("Six-member multidisciplinary project task allocation.")
    r_t4t.font.name = "Times New Roman"
    r_t4t.font.size = Pt(8.0)
    r_t4t.font.color.rgb = COLOR_BLACK

    team_table = doc.add_table(rows=7, cols=4)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False

    tm_widths = [Inches(1.2), Inches(1.5), Inches(3.37), Inches(0.8)]
    tm_headers = ["Member Name", "Assigned Project Role", "Primary Technical Responsibilities", "Hours"]

    for ci, h in enumerate(tm_headers):
        c = team_table.cell(0, ci)
        c.width = tm_widths[ci]
        set_cell_background(c, HEX_HEADER_BG)
        set_cell_margins(c, top=30, bottom=30, left=45, right=45)
        set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.0)
        r.font.bold = True
        r.font.color.rgb = COLOR_BLACK

    team_data = [
        ("Amirali Navidi", "Team Lead & Project Manager", "Overall system architecture, subsystem integration, progress tracking, client & instructor liaison.", "40 h/mo"),
        ("Saghi Asadi", "Lead Structural Dynamicist", "Analytical modeling of flexible workpieces, modal parameter extraction, chatter stability lobe diagram derivation.", "40 h/mo"),
        ("Sina Sharifi", "Instrumentation Specialist", "High-speed non-contact eddy current probe selection, optical sensor calibration, analog front-end DAQ conditioning.", "40 h/mo"),
        ("Anahita Kakavand", "Active Control & DSP Engineer", "Real-time FxLMS adaptive filter coding, latency optimization, FPGA digital control synthesis.", "40 h/mo"),
        ("Tahmineh Abouii", "Actuation & Mechanical Designer", "High-force PZT stack integration, active tool cartridge mechanical CAD, preloading spring assembly design.", "40 h/mo"),
        ("Mohammad Besharat", "FEA & Experimental Validation", "Coupled workpiece-lathe ANSYS/Abaqus FEA, shaker rig validation, cutting test data logging & Ra analysis.", "40 h/mo")
    ]

    for ri, rdata in enumerate(team_data):
        r_cells = team_table.rows[ri+1].cells
        bg_col = HEX_ZEBRA_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(rdata):
            c = r_cells[ci]
            c.width = tm_widths[ci]
            set_cell_background(c, bg_col)
            set_cell_margins(c, top=20, bottom=20, left=40, right=40)
            set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 1, 3] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(7.8)
            r.font.color.rgb = COLOR_BLACK
            if ci in [0, 1]:
                r.font.bold = True

    # Section 8: Risk Management
    add_h1("8. Risk Management and Strategic Mitigations", space_before=4, space_after=1.5)
    add_body(
        "PZT internal dielectric dissipation addressed via forced-air cooling channels and thermal voltage scaling; (2) Control Phase Lag: Addressed via FPGA-based AR phase-advance state estimation (< 35 μs latency); (3) Workpiece Eccentricity: Addressed via differential dual-sensor topology and rotational notch filtering.",
        space_after=2.5,
        bold_prefix="Key Risks & Controls: (1) Actuator Thermal Drift: "
    )

    # Section 9: References
    add_h1("9. Selected References", space_before=3, space_after=1.5)
    p_ref = doc.add_paragraph()
    p_ref.paragraph_format.space_before = Pt(0)
    p_ref.paragraph_format.space_after = Pt(3)
    p_ref.paragraph_format.line_spacing = 1.05
    refs = [
        "[1] Altintas, Y. & Weck, M., 'Chatter stability of metal cutting and active suppression,' CIRP Annals, 53(2), pp. 619–642, 2004.",
        "[2] Munoa, J. et al., 'Key components and active control strategies for chatter mitigation in machine tools,' CIRP Annals, 65(2), pp. 785–808, 2016.",
        "[3] Yousefi-Koma, A. & Navidi, A., 'Principles of Active Vibration Damping and Technical Reporting,' School of Mech. Eng., Univ. of Tehran, 2026."
    ]
    for rf in refs:
        r_rf = p_ref.add_run(rf + "\n")
        r_rf.font.name = "Times New Roman"
        r_rf.font.size = Pt(7.2)
        r_rf.font.color.rgb = COLOR_BLACK

    # Formal Verification Box at bottom of Page 2
    sign_table = doc.add_table(rows=1, cols=2)
    sign_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sign_table.autofit = False

    c_s1 = sign_table.cell(0, 0)
    c_s1.width = Inches(3.43)
    set_cell_background(c_s1, HEX_HEADER_BG)
    set_cell_margins(c_s1, top=25, bottom=25, left=45, right=45)
    set_cell_borders(c_s1, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    sp1 = c_s1.paragraphs[0]
    sp1.paragraph_format.space_after = Pt(0)
    r_s1 = sp1.add_run("Submitted by (Team Lead):\n")
    r_s1.font.name = "Times New Roman"
    r_s1.font.size = Pt(7.5)
    r_s1.font.bold = True
    r_s1.font.color.rgb = COLOR_BLACK
    r_s1_name = sp1.add_run("Amirali Navidi  (Signature: ________________)")
    r_s1_name.font.name = "Times New Roman"
    r_s1_name.font.size = Pt(7.5)
    r_s1_name.font.color.rgb = COLOR_BLACK

    c_s2 = sign_table.cell(0, 1)
    c_s2.width = Inches(3.44)
    set_cell_background(c_s2, HEX_HEADER_BG)
    set_cell_margins(c_s2, top=25, bottom=25, left=45, right=45)
    set_cell_borders(c_s2, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    sp2 = c_s2.paragraphs[0]
    sp2.paragraph_format.space_after = Pt(0)
    r_s2 = sp2.add_run("Reviewed & Approved by (Course Instructor):\n")
    r_s2.font.name = "Times New Roman"
    r_s2.font.size = Pt(7.5)
    r_s2.font.bold = True
    r_s2.font.color.rgb = COLOR_BLACK
    r_s2_name = sp2.add_run("Prof. Aghil Yousefi-Koma  (Signature: ________________)")
    r_s2_name.font.name = "Times New Roman"
    r_s2_name.font.size = Pt(7.5)
    r_s2_name.font.color.rgb = COLOR_BLACK

    # Save Document
    out_name = "Smart_Active_Damper_Proposal_Ph1.docx"
    doc.save(out_name)
    print(f"Academic standard proposal saved to {out_name}")

if __name__ == "__main__":
    create_academic_proposal()
