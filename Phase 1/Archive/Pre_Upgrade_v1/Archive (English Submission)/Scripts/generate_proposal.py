import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os
import subprocess
import fitz

def create_proposal_docx(output_filename="Smart_Active_Damper_Proposal_Ph1.docx"):
    doc = docx.Document()

    # Define Color Palette (University of Tehran Engineering Blue Theme)
    HEX_PRIMARY = "0F3E6D"      # Deep Navy Blue
    HEX_SECONDARY = "1D4ED8"    # Royal Slate Blue
    HEX_ACCENT = "0284C7"       # Cyan/Teal
    HEX_DARK = "1E293B"         # Charcoal Body
    HEX_MUTED = "475569"        # Slate Muted
    HEX_LIGHT_BG = "F8FAFC"     # Light background
    HEX_CARD_BG = "F1F5F9"      # Slightly darker light
    HEX_BORDER = "CBD5E1"       # Border gray
    HEX_GREEN = "15803D"        # Success green
    HEX_AMBER = "B45309"        # Warning amber

    COLOR_PRIMARY = RGBColor(15, 62, 109)
    COLOR_SECONDARY = RGBColor(29, 78, 216)
    COLOR_DARK = RGBColor(30, 41, 59)
    COLOR_MUTED = RGBColor(71, 85, 105)

    # 1. Page Setup (A4, Compact Engineering Margins for strict 2-page fit)
    section = doc.sections[0]
    section.page_width = Inches(8.27)   # 21.0 cm
    section.page_height = Inches(11.69) # 29.7 cm
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)
    section.header_distance = Inches(0.3)
    section.footer_distance = Inches(0.3)

    # 2. Configure Header and Footer
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(2)
    hrun1 = hp.add_run("University of Tehran • Faculty of Engineering • Mechanical Vibrations (Startup Project Phase 1)")
    hrun1.font.name = "Calibri"
    hrun1.font.size = Pt(7.5)
    hrun1.font.color.rgb = COLOR_MUTED

    # Add bottom border to header paragraph
    hpPr = hp._p.get_or_add_pPr()
    hpBdr = parse_xml(r'<w:pBdr {}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="{}"/></w:pBdr>'.format(nsdecls('w'), HEX_BORDER))
    hpPr.append(hpBdr)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.paragraph_format.space_before = Pt(2)
    frun1 = fp.add_run("Smart Active Vibration Cancellation System (SAVD) for Heavy Lathe Turning  |  Team Lead: Amirali Navidi")
    frun1.font.name = "Calibri"
    frun1.font.size = Pt(7.5)
    frun1.font.color.rgb = COLOR_MUTED

    # XML Helper functions
    def set_cell_background(cell, fill_hex):
        shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), fill_hex))
        cell._tc.get_or_add_tcPr().append(shd)

    def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(r'<w:tcMar {}><w:top w:w="{}" w:type="dxa"/><w:bottom w:w="{}" w:type="dxa"/><w:left w:w="{}" w:type="dxa"/><w:right w:w="{}" w:type="dxa"/></w:tcMar>'.format(nsdecls('w'), top, bottom, left, right))
        tcPr.append(tcMar)

    def set_cell_borders(cell, top="none", bottom="none", left="none", right="none", 
                         color=HEX_BORDER, sz="4"):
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

    # Helper: Add Heading 1
    def add_h1(text, space_before=5, space_after=2):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(10.5)
        run.font.bold = True
        run.font.color.rgb = COLOR_PRIMARY
        return p

    # Helper: Add Heading 2
    def add_h2(text, space_before=3, space_after=1.5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(9.0)
        run.font.bold = True
        run.font.color.rgb = COLOR_SECONDARY
        return p

    # Helper: Add Body Text
    def add_body(text, space_after=2.5, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.10
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            bp = p.add_run(bold_prefix)
            bp.font.name = "Calibri"
            bp.font.size = Pt(8.5)
            bp.font.bold = True
            bp.font.color.rgb = COLOR_DARK
        run = p.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(8.5)
        run.font.color.rgb = COLOR_DARK
        return p

    # ==========================================
    # PAGE 1: TITLE BANNER & METADATA TABLE
    # ==========================================
    title_table = doc.add_table(rows=2, cols=1)
    title_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    title_table.autofit = False

    # Row 0: Title Banner
    cell_top = title_table.cell(0, 0)
    cell_top.width = Inches(6.97)
    set_cell_background(cell_top, HEX_PRIMARY)
    set_cell_margins(cell_top, top=80, bottom=60, left=140, right=140)
    set_cell_borders(cell_top, top="single", bottom="none", left="single", right="single", color=HEX_PRIMARY, sz="6")
    
    tp1 = cell_top.paragraphs[0]
    tp1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp1.paragraph_format.space_before = Pt(0)
    tp1.paragraph_format.space_after = Pt(1)
    tr1 = tp1.add_run("SMART ACTIVE VIBRATION CANCELLATION SYSTEM (SAVD)")
    tr1.font.name = "Arial"
    tr1.font.size = Pt(12)
    tr1.font.bold = True
    tr1.font.color.rgb = RGBColor(255, 255, 255)

    tp2 = cell_top.add_paragraph()
    tp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp2.paragraph_format.space_before = Pt(0)
    tp2.paragraph_format.space_after = Pt(0)
    tr2 = tp2.add_run("Intelligent Chatter Suppression for Turning Massive Industrial Rotors via Real-Time Counter-Vibration Actuation")
    tr2.font.name = "Calibri"
    tr2.font.size = Pt(8.5)
    tr2.font.color.rgb = RGBColor(224, 242, 254)

    # Row 1: Metadata Grid
    cell_meta = title_table.cell(1, 0)
    cell_meta.width = Inches(6.97)
    set_cell_background(cell_meta, HEX_LIGHT_BG)
    set_cell_margins(cell_meta, top=50, bottom=50, left=100, right=100)
    set_cell_borders(cell_meta, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="4")

    mp = cell_meta.paragraphs[0]
    mp.paragraph_format.space_before = Pt(0)
    mp.paragraph_format.space_after = Pt(0)
    mp.paragraph_format.line_spacing = 1.05

    def add_meta_item(p, label, val):
        r1 = p.add_run(label + ": ")
        r1.font.name = "Calibri"
        r1.font.size = Pt(7.8)
        r1.font.bold = True
        r1.font.color.rgb = COLOR_PRIMARY
        r2 = p.add_run(val + "   |   ")
        r2.font.name = "Calibri"
        r2.font.size = Pt(7.8)
        r2.font.color.rgb = COLOR_DARK

    add_meta_item(mp, "Course", "Mechanical Vibrations (Startup Sim. Ph1)")
    add_meta_item(mp, "Instructor", "Prof. Aghil Yousefi-Koma")
    add_meta_item(mp, "Lead", "Amirali Navidi")
    add_meta_item(mp, "Date", "Fall 2026")

    mp2 = cell_meta.add_paragraph()
    mp2.paragraph_format.space_before = Pt(1.5)
    mp2.paragraph_format.space_after = Pt(0)
    mp2.paragraph_format.line_spacing = 1.05
    r_team = mp2.add_run("Project Team: ")
    r_team.font.name = "Calibri"
    r_team.font.size = Pt(7.8)
    r_team.font.bold = True
    r_team.font.color.rgb = COLOR_PRIMARY
    r_members = mp2.add_run("Amirali Navidi (Lead) • Saghi Asadi • Sina Sharifi • Anahita Kakavand • Tahmineh Abouii • Mohammad Besharat")
    r_members.font.name = "Calibri"
    r_members.font.size = Pt(7.8)
    r_members.font.color.rgb = COLOR_DARK

    # Space after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(2)

    # ==========================================
    # SECTION 1: PROBLEM DEFINITION & NEED
    # ==========================================
    add_h1("1. Problem Statement & Critical Industrial Need")
    add_body(
        "Heavy-duty lathe turning is essential for manufacturing massive axisymmetric components, including gas/steam turbine rotors, marine propulsion shafts, and thick-walled petrochemical pressure vessels (lengths exceeding 10 m, diameters over 1.5 m, weights 10–60 tons). Due to their high length-to-diameter ratio (L/D > 8) and extreme flexibility, these workpieces possess very low structural stiffness and low modal damping.",
        space_after=2,
        bold_prefix="Industrial Challenge: "
    )
    add_body(
        "In standard turning, intermediate kinematic supports such as steady rests ('linets') are used. However, for massive industrial forgings, conventional steady rests cannot be used due to: (1) Complex stepped geometries, tapers, and pre-machined rotor blade grooves that preclude continuous cylindrical roller contact; (2) Rough, non-uniform as-forged outer skins that rapidly destroy steady rest rollers; (3) Severe physical envelope constraints and interference with heavy CNC tool carriages; and (4) High thermal expansion and friction that induce severe workpiece distortion.",
        space_after=2,
        bold_prefix="Why Steady Rests Fail: "
    )
    add_body(
        "Machining without intermediate support triggers violent self-excited regenerative chatter and structural resonance. Uncontrolled vibration amplitudes (exceeding 250 μm) lead to catastrophic consequences: explosive fracture of carbide cutting inserts with dangerous projectile shrapnel endangering machine operators; severe damage to lathe spindle bearings and ballscrews; dimensional out-of-tolerance; and scrapping of raw forgings valued at over $150,000 to $500,000 each. A non-fixtured, autonomous solution is urgently required.",
        space_after=3,
        bold_prefix="Catastrophic Risks: "
    )

    # ==========================================
    # SECTION 2: PROPOSED INNOVATION
    # ==========================================
    add_h1("2. Proposed Innovation: Smart Active Vibration Damper (SAVD)")
    add_body(
        "The proposed solution is an autonomous Smart Active Vibration Damper (SAVD) that replaces passive steady rests with dynamic active vibration cancellation. Rather than attempting to rigidly brace the massive workpiece, the system continuously monitors dynamic cutting oscillations, predicts impending chatter frequencies using a real-time state estimator, and synthesizes an equal-magnitude, 180° counter-phase destructive vibration force (F_anti(t) = -F_vib(t)) directly into the tool-workpiece interface. By enforcing destructive dynamic interference at the cutting tip, relative dynamic displacement is suppressed to sub-micron levels, breaking the regenerative chatter feedback loop.",
        space_after=3,
        bold_prefix="Operating Principle: "
    )

    # ==========================================
    # SECTION 3: TECHNICAL ARCHITECTURE & METHODOLOGY
    # ==========================================
    add_h1("3. Technical Architecture & Methodology")
    add_body(
        "The SAVD system consists of three seamlessly integrated subsystems operating in a deterministic ultra-low-latency closed loop (< 50 μs loop latency):",
        space_after=1.5
    )
    add_body(
        "Dual-channel sensing combines high-precision non-contact eddy-current displacement sensors (measuring low-frequency flexural shaft bending and rotational runout) with tri-axial high-bandwidth piezoelectric accelerometers mounted directly beneath the tool insert (detecting high-frequency chatter harmonics up to 5 kHz).",
        space_after=1.5,
        bold_prefix="1. Sensing Subsystem: "
    )
    add_body(
        "An embedded industrial FPGA/DSP unit executes an adaptive Filtered-X Least Mean Squares (FxLMS) algorithm coupled with an autoregressive (AR) chatter predictor. The controller continuously estimates time-varying secondary-path transfer functions and generates phase-lead anti-vibration drive signals before chatter amplitudes amplify exponentially.",
        space_after=1.5,
        bold_prefix="2. Intelligent Predictive Controller: "
    )
    add_body(
        "A preloaded high-force Piezoelectric Stack Actuator (PZT) is integrated into an active tool holder cartridge. Driven by a dedicated fast bipolar power amplifier, the actuator provides dynamic counter-forces up to 12 kN with a stroke of ±75 μm, neutralizing cutting force fluctuations at frequencies from 20 Hz to 2.5 kHz.",
        space_after=2.5,
        bold_prefix="3. High-Force Piezoelectric Actuator: "
    )

    # Insert Architecture Diagram
    if os.path.exists("active_vibration_cancellation_diagram.png"):
        dp = doc.add_paragraph()
        dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        dp.paragraph_format.space_before = Pt(1)
        dp.paragraph_format.space_after = Pt(1)
        d_run = dp.add_run()
        d_run.add_picture("active_vibration_cancellation_diagram.png", width=Inches(6.85))

        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(2)
        c_run = cp.add_run("Figure 1: ")
        c_run.font.name = "Calibri"
        c_run.font.size = Pt(7.5)
        c_run.font.bold = True
        c_run.font.color.rgb = COLOR_PRIMARY
        c_text = cp.add_run("Closed-loop architecture of the Smart Active Vibration Damper (SAVD) showing destructive counter-vibration.")
        c_text.font.name = "Calibri"
        c_text.font.size = Pt(7.5)
        c_text.font.italic = True
        c_text.font.color.rgb = COLOR_MUTED

    # ==========================================
    # PAGE BREAK TO PAGE 2
    # ==========================================
    doc.add_page_break()

    # ==========================================
    # PAGE 2: SECTIONS 4, 5, 6, 7, 8, 9
    # ==========================================
    add_h1("4. Target Industrial Applications & Market Feasibility")
    add_body(
        "The SAVD system directly addresses three multi-billion-dollar industrial sectors with critical machining bottlenecks:",
        space_after=1.5
    )
    add_body(
        "Gas & steam turbine rotor shafts (e.g., MAPNA Group, Siemens Energy). Rotor forgings are highly stepped and susceptible to chatter during journal and seal turning, where traditional steady rests cannot fit.",
        space_after=1.5,
        bold_prefix="• Power Generation: "
    )
    add_body(
        "Heavy container ship and naval propulsion shafts (lengths 15–25 m). Long overhangs and massive rotary inertia create violent low-frequency torsional-bending coupling that SAVD suppresses dynamically.",
        space_after=1.5,
        bold_prefix="• Marine Propulsion: "
    )
    add_body(
        "Deep-well drill collars, subsea riser casings, and heavy hydro-cracking pressure vessels requiring ultra-precise internal boring and outer turning without surface chatter marks.",
        space_after=3,
        bold_prefix="• Oil, Gas & Petrochemical: "
    )

    # ==========================================
    # SECTION 5: IMPLEMENTATION ROADMAP (TABLE 1)
    # ==========================================
    add_h1("5. Implementation Roadmap & Milestones (24-Week Schedule)")
    
    # Table Caption above table per Pamphlet.pdf
    tcap1 = doc.add_paragraph()
    tcap1.paragraph_format.space_before = Pt(1)
    tcap1.paragraph_format.space_after = Pt(1)
    t1_cbold = tcap1.add_run("Table 1: ")
    t1_cbold.font.name = "Calibri"
    t1_cbold.font.size = Pt(7.5)
    t1_cbold.font.bold = True
    t1_cbold.font.color.rgb = COLOR_PRIMARY
    t1_ctext = tcap1.add_run("Four-phase development plan and deliverable milestone schedule.")
    t1_ctext.font.name = "Calibri"
    t1_ctext.font.size = Pt(7.5)
    t1_ctext.font.color.rgb = COLOR_MUTED

    road_table = doc.add_table(rows=5, cols=4)
    road_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    road_table.autofit = False

    col_widths = [Inches(1.0), Inches(3.4), Inches(1.1), Inches(1.47)]
    headers = ["Phase", "Key Engineering Activities & Milestones", "Duration", "Target Deliverable"]
    
    # Format Header Row
    for ci, htext in enumerate(headers):
        cell = road_table.cell(0, ci)
        cell.width = col_widths[ci]
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
        set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_PRIMARY, sz="4")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htext)
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    road_data = [
        ("Phase 1", "Workpiece dynamic modeling (Euler-Bernoulli/FEA), regenerative cutting force simulation, stability lobe diagram (SLD) derivation.", "Weeks 1–6", "Validated Model & Simulation Report"),
        ("Phase 2", "Selection & characterization of PZT stack actuators, non-contact eddy sensors, active tool cartridge mechanical CAD/FEA design.", "Weeks 7–12", "Hardware Prototype Assembly & CAD"),
        ("Phase 3", "FPGA/DSP real-time algorithm coding (FxLMS), offline bench testing on shaker rig, latency minimization & phase calibration.", "Weeks 13–18", "Tuned Real-Time Controller & Firmware"),
        ("Phase 4", "Integration on industrial pilot lathe, cutting trials on flexible test billets, surface roughness (Ra) verification, final demo.", "Weeks 19–24", "Full System Verification & Final Report")
    ]

    for ri, row_data in enumerate(road_data):
        row_cells = road_table.rows[ri+1].cells
        bg_col = HEX_LIGHT_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(row_data):
            cell = row_cells[ci]
            cell.width = col_widths[ci]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=30, bottom=30, left=50, right=50)
            set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(7.2)
            r.font.color.rgb = COLOR_DARK
            if ci == 0:
                r.font.bold = True

    # ==========================================
    # SECTION 6: BUDGET & SECTION 7: TEAM ROLES (SIDE BY SIDE OR COMPACT)
    # ==========================================
    add_h1("6. Budget Estimation & Resource Allocation", space_before=4, space_after=1.5)
    
    tcap2 = doc.add_paragraph()
    tcap2.paragraph_format.space_before = Pt(1)
    tcap2.paragraph_format.space_after = Pt(1)
    t2_cbold = tcap2.add_run("Table 2: ")
    t2_cbold.font.name = "Calibri"
    t2_cbold.font.size = Pt(7.5)
    t2_cbold.font.bold = True
    t2_cbold.font.color.rgb = COLOR_PRIMARY
    t2_ctext = tcap2.add_run("Preliminary project budget breakdown across 6 months (USD & IRR Equivalent).")
    t2_ctext.font.name = "Calibri"
    t2_ctext.font.size = Pt(7.5)
    t2_ctext.font.color.rgb = COLOR_MUTED

    bud_table = doc.add_table(rows=6, cols=4)
    bud_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bud_table.autofit = False

    b_widths = [Inches(0.6), Inches(3.67), Inches(1.3), Inches(1.4)]
    b_headers = ["Item", "Cost Description / Expenditure Category", "Cost (USD)", "Est. IRR (Billion)"]

    for ci, htext in enumerate(b_headers):
        cell = bud_table.cell(0, ci)
        cell.width = b_widths[ci]
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
        set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_PRIMARY, sz="4")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htext)
        r.font.name = "Arial"
        r.font.size = Pt(7.3)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    bud_data = [
        ("1", "Preloaded PZT Actuators (High-Force Stack) + Dedicated Fast Switching Piezo Amplifier", "$14,500", "1.45 B"),
        ("2", "Instrumentation: Non-Contact Eddy Current Probes, Tri-Axial Accelerometers & DAQ Board", "$7,200", "0.72 B"),
        ("3", "Embedded FPGA Real-Time Processing Unit + Tool Holder Cartridge Precision CNC Machining", "$6,500", "0.65 B"),
        ("4", "Lathe Machine Time Rental, Test Billets & Consumable Inserts for Validation", "$5,800", "0.58 B"),
        ("5", "Engineering Personnel Stipends (6 Team Members, 24 Weeks) & Overhead / Contingency (10%)", "$12,000", "1.20 B")
    ]

    for ri, row_data in enumerate(bud_data):
        row_cells = bud_table.rows[ri+1].cells
        bg_col = HEX_LIGHT_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(row_data):
            cell = row_cells[ci]
            cell.width = b_widths[ci]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=25, bottom=25, left=45, right=45)
            set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(7.2)
            r.font.color.rgb = COLOR_DARK
            if ci == 0:
                r.font.bold = True

    # Total Row
    r_tot = bud_table.add_row()
    for ci in range(4):
        c = r_tot.cells[ci]
        c.width = b_widths[ci]
        set_cell_background(c, HEX_CARD_BG)
        set_cell_margins(c, top=30, bottom=30, left=45, right=45)
        set_cell_borders(c, top="single", bottom="single", left="single", right="single", color=HEX_PRIMARY, sz="3")
    r_tot.cells[1].paragraphs[0].text = "TOTAL ESTIMATED PROJECT INVESTMENT"
    r_tot.cells[1].paragraphs[0].runs[0].font.bold = True
    r_tot.cells[1].paragraphs[0].runs[0].font.size = Pt(7.3)
    r_tot.cells[1].paragraphs[0].runs[0].font.color.rgb = COLOR_PRIMARY
    r_tot.cells[2].paragraphs[0].text = "$46,000"
    r_tot.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tot.cells[2].paragraphs[0].runs[0].font.bold = True
    r_tot.cells[2].paragraphs[0].runs[0].font.size = Pt(7.3)
    r_tot.cells[2].paragraphs[0].runs[0].font.color.rgb = COLOR_PRIMARY
    r_tot.cells[3].paragraphs[0].text = "4.60 B IRR"
    r_tot.cells[3].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tot.cells[3].paragraphs[0].runs[0].font.bold = True
    r_tot.cells[3].paragraphs[0].runs[0].font.size = Pt(7.3)
    r_tot.cells[3].paragraphs[0].runs[0].font.color.rgb = COLOR_PRIMARY

    # ==========================================
    # SECTION 7: TEAM ORGANIZATION (TABLE 3)
    # ==========================================
    add_h1("7. Team Organization & Specialized Responsibilities", space_before=4, space_after=1.5)

    tcap3 = doc.add_paragraph()
    tcap3.paragraph_format.space_before = Pt(1)
    tcap3.paragraph_format.space_after = Pt(1)
    t3_cbold = tcap3.add_run("Table 3: ")
    t3_cbold.font.name = "Calibri"
    t3_cbold.font.size = Pt(7.5)
    t3_cbold.font.bold = True
    t3_cbold.font.color.rgb = COLOR_PRIMARY
    t3_ctext = tcap3.add_run("Six-member multidisciplinary project task allocation.")
    t3_ctext.font.name = "Calibri"
    t3_ctext.font.size = Pt(7.5)
    t3_ctext.font.color.rgb = COLOR_MUTED

    team_table = doc.add_table(rows=7, cols=4)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    team_table.autofit = False

    t_widths = [Inches(1.3), Inches(1.6), Inches(3.27), Inches(0.8)]
    t_headers = ["Member Name", "Assigned Project Role", "Primary Technical Responsibilities & Deliverables", "Commitment"]

    for ci, htext in enumerate(t_headers):
        cell = team_table.cell(0, ci)
        cell.width = t_widths[ci]
        set_cell_background(cell, HEX_PRIMARY)
        set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
        set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_PRIMARY, sz="4")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htext)
        r.font.name = "Arial"
        r.font.size = Pt(7.3)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    team_data = [
        ("Amirali Navidi", "Team Lead & Project Manager", "System-level architecture, subsystem integration, progress milestone tracking, client & instructor liaison.", "40 h/mo"),
        ("Saghi Asadi", "Lead Structural Dynamicist", "Analytical modeling of flexible workpieces, modal parameter extraction, chatter stability lobe diagram derivation.", "40 h/mo"),
        ("Sina Sharifi", "Instrumentation & Sensing", "High-speed non-contact eddy current probe selection, optical sensor calibration, analog front-end DAQ conditioning.", "40 h/mo"),
        ("Anahita Kakavand", "Active Control & DSP Engineer", "Real-time FxLMS adaptive filter coding, latency optimization, FPGA digital control synthesis.", "40 h/mo"),
        ("Tahmineh Abouii", "Actuation & Mechanical Design", "High-force PZT stack integration, active tool cartridge mechanical CAD, preloading spring assembly design.", "40 h/mo"),
        ("Mohammad Besharat", "FEA & Experimental Validation", "Coupled workpiece-lathe ANSYS/Abaqus FEA, shaker rig validation, cutting test data logging & Ra analysis.", "40 h/mo")
    ]

    for ri, row_data in enumerate(team_data):
        row_cells = team_table.rows[ri+1].cells
        bg_col = HEX_LIGHT_BG if ri % 2 == 1 else "FFFFFF"
        for ci, val in enumerate(row_data):
            cell = row_cells[ci]
            cell.width = t_widths[ci]
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=25, bottom=25, left=45, right=45)
            set_cell_borders(cell, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="2")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in [0, 1, 3] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(7.2)
            r.font.color.rgb = COLOR_DARK
            if ci in [0, 1]:
                r.font.bold = True

    # ==========================================
    # SECTION 8: RISK MANAGEMENT & REFERENCES
    # ==========================================
    add_h1("8. Risk Management & Strategic Mitigations", space_before=4, space_after=1.5)
    add_body(
        "Continuous high-amplitude actuation induces self-heating in PZT stacks. Mitigation: Forced air-cooling channels integrated into the tool cartridge and temperature-dependent voltage compensation.",
        space_after=1.5,
        bold_prefix="• Actuator Thermal Drift: "
    )
    add_body(
        "Digital processing delay can degrade phase margin at high chatter frequencies (> 1 kHz). Mitigation: Dedicated FPGA pipeline achieving loop execution under 30 μs with an autoregressive phase-advance algorithm.",
        space_after=2.5,
        bold_prefix="• Phase Lag in High-Frequency Band: "
    )

    # References
    add_h1("9. Selected References", space_before=3, space_after=1.5)
    ref_p = doc.add_paragraph()
    ref_p.paragraph_format.space_before = Pt(0)
    ref_p.paragraph_format.space_after = Pt(3)
    ref_p.paragraph_format.line_spacing = 1.05
    refs = [
        "[1] Altintas, Y. & Weck, M., 'Chatter stability of metal cutting and active suppression,' CIRP Annals, 53(2), pp. 619–642, 2004.",
        "[2] Munoa, J. et al., 'Key components and active control strategies for chatter mitigation in machine tools,' CIRP Annals, 65(2), pp. 785–808, 2016.",
        "[3] Yousefi-Koma, A. & Navidi, A., 'Principles of Active Vibration Damping and Technical Reporting,' School of Mechanical Eng., Univ. of Tehran, 2026."
    ]
    for rf in refs:
        r_run = ref_p.add_run(rf + "\n")
        r_run.font.name = "Calibri"
        r_run.font.size = Pt(6.8)
        r_run.font.color.rgb = COLOR_MUTED

    # Verification Box (Sign-Off)
    sign_table = doc.add_table(rows=1, cols=2)
    sign_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sign_table.autofit = False
    
    c_s1 = sign_table.cell(0, 0)
    c_s1.width = Inches(3.48)
    set_cell_background(c_s1, HEX_LIGHT_BG)
    set_cell_margins(c_s1, top=35, bottom=35, left=60, right=60)
    set_cell_borders(c_s1, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    sp1 = c_s1.paragraphs[0]
    sp1.paragraph_format.space_before = Pt(0)
    sp1.paragraph_format.space_after = Pt(0)
    r_s1 = sp1.add_run("Submitted by (Team Lead):\n")
    r_s1.font.name = "Calibri"
    r_s1.font.size = Pt(7.2)
    r_s1.font.bold = True
    r_s1.font.color.rgb = COLOR_PRIMARY
    r_s1_name = sp1.add_run("Amirali Navidi  (Student ID / Signature: ________________)")
    r_s1_name.font.name = "Calibri"
    r_s1_name.font.size = Pt(7.0)
    r_s1_name.font.color.rgb = COLOR_DARK

    c_s2 = sign_table.cell(0, 1)
    c_s2.width = Inches(3.48)
    set_cell_background(c_s2, HEX_LIGHT_BG)
    set_cell_margins(c_s2, top=35, bottom=35, left=60, right=60)
    set_cell_borders(c_s2, top="single", bottom="single", left="single", right="single", color=HEX_BORDER, sz="3")
    sp2 = c_s2.paragraphs[0]
    sp2.paragraph_format.space_before = Pt(0)
    sp2.paragraph_format.space_after = Pt(0)
    r_s2 = sp2.add_run("Reviewed & Approved by (Course Instructor):\n")
    r_s2.font.name = "Calibri"
    r_s2.font.size = Pt(7.2)
    r_s2.font.bold = True
    r_s2.font.color.rgb = COLOR_PRIMARY
    r_s2_name = sp2.add_run("Prof. Aghil Yousefi-Koma  (Date & Signature: ________________)")
    r_s2_name.font.name = "Calibri"
    r_s2_name.font.size = Pt(7.0)
    r_s2_name.font.color.rgb = COLOR_DARK

    # Save document
    doc.save(output_filename)
    print(f"Document successfully saved to {output_filename}")

if __name__ == "__main__":
    create_proposal_docx()
