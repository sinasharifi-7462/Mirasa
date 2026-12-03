# SMART AUTOMATIC ACTIVE VIBRATION DAMPER (SAVD) FOR HEAVY-DUTY TURNING OF LARGE INDUSTRIAL WORKPIECES

**UNIVERSITY OF TEHRAN**  
**FACULTY OF ENGINEERING**  
**SCHOOL OF MECHANICAL ENGINEERING**  

**Document Type:** Startup Simulation Project Proposal — Phase 1  
**Course:** Mechanical Vibrations (Fall 2026)  
**Project Supervisor & Course Instructor:** Prof. Aghil Yousefi-Koma  

**Prepared and Submitted by Project Group:**
* Amirali Navidi
* Saghi Asadi
* Sina Sharifi
* Mohammad Besharat
* Anahita Kakavand
* Tahmineh Abouii

---

## Project Overview & Administrative Metadata

| Field | Details |
| :--- | :--- |
| **Project Title** | Smart Active Vibration Damper (SAVD) for Industrial Lathes |
| **Legal Contractor** | CAST, School of Mechanical Eng., Univ. of Tehran |
| **Target Client** | Heavy Turbomachinery & Marine Sectors (MAPNA Group, SADRA) |
| **Team Lead** | Amirali Navidi (`amirali.navidi@ut.ac.ir`) |
| **Budget** | $46,000 USD (12.42 B IRR) |
| **Duration** | 6 Months (24 Weeks) |
| **Project Team** | A. Navidi (Lead), S. Asadi, S. Sharifi, A. Kakavand, T. Abouii, M. Besharat |

---

## 1. Problem Definition and Industrial Context

* **Industrial Context:** Heavy-duty lathe turning is essential for manufacturing massive axisymmetric components, including gas and steam turbine rotors, marine propulsion shafts, and thick-walled petrochemical pressure vessels (lengths exceeding $10\text{ m}$, diameters over $1.5\text{ m}$, weights $10\text{--}60\text{ tons}$). Due to their extreme length-to-diameter ratio ($L/D > 8$) and high compliance, these workpieces possess very low structural stiffness and minimal modal damping.
* **Impossibility of Conventional Steady Rests:** In standard turning, intermediate kinematic supports such as steady rests (linets) are used. However, for massive industrial forgings, conventional steady rests cannot be used due to:
  1. Complex stepped geometries, tapers, and pre-machined circumferential turbine blade slots that preclude continuous cylindrical roller contact;
  2. Rough, non-uniform as-forged outer skins that rapidly destroy steady rest bearings and induce heavy runout;
  3. Severe physical envelope constraints and tool carriage interference; and
  4. High localized rotational friction and thermal expansion that induce severe workpiece distortion.
* **Catastrophic Hazards & Economic Impact:** Machining without intermediate support triggers violent self-excited regenerative chatter. Dynamic cutting forces modulate chip thickness and excite flexural natural modes, leading to explosive carbide insert fractures with dangerous projectile shrapnel, severe spindle bearing overload, dimensional out-of-tolerance, and permanent scrapping of raw forgings valued between $150,000 and $500,000 each. An autonomous, non-fixtured solution is urgently required.

---

## 2. Research Background and Active Control Frontier

Chatter vibration in metal cutting is governed by regenerative phase lags between subsequent tool passes [1]. While passive tuned mass dampers (TMDs) are deployed in conventional machine tools, they are fundamentally constrained by fixed tuning parameters: they cannot adapt to continuous workpiece natural frequency shifts caused by heavy mass removal, tool traverse, and variable spindle speeds [2]. Active vibration control (AVC) using destructive dynamic interference represents the modern frontier, dynamically injecting counter-forces to cancel oscillations irrespective of workpiece geometry.

---

## 3. Proposed Solution and Technical Methodology

### Core Operating Principle
The Smart Automatic Active Vibration Damper (SAVD) enforces destructive dynamic interference at the tool-workpiece interface. Rather than attempting to rigidly brace the massive workpiece, SAVD continuously tracks cutting oscillations, predicts impending chatter harmonics via a real-time state estimator, and actively injects an equal-magnitude, $180^{\circ}$ counter-phase dynamic force directly beneath the cutting insert. Net dynamic excitation is cancelled, eliminating regenerative waviness.

### Subsystem Integration
* **Sensing:** Dual-channel sensing combines non-contact eddy-current displacement sensors (tracking shaft flexural deflection and eccentricity) with tri-axial tool accelerometers capturing high-frequency chatter harmonics up to $5\text{ kHz}$.
* **Control & Processing:** An industrial FPGA/DSP unit executes an adaptive Filtered-X LMS (FxLMS) algorithm with an autoregressive (AR) chatter predictor ($< 35\text{ }\mu\text{s}$ latency).
* **Actuation:** Actuation is delivered by a preloaded high-force Piezoelectric Stack Actuator (PZT, $12\text{ kN}$ dynamic force, $\pm 75\text{ }\mu\text{m}$ stroke) embedded in an active tool holder cartridge.

### Closed-Loop System Architecture (Figure 1 Breakdown)

1. **Heavy Workpiece & Cutting Interface:**
   * Large Industrial Rotor (No Steady Rest)
   * Dynamic Cutting Forces: $F_c(t)$
   * Regenerative Waviness Generation
   * *Outputs Vibration $x(t)$ to Sensing*
2. **High-Bandwidth Sensing:**
   * Non-Contact Eddy-Current Probes
   * Tri-Axial Tool Accelerometers
   * *Outputs Digitized State to Controller*
3. **Intelligent Real-Time DSP / FPGA Controller:**
   * Adaptive FxLMS Algorithm
   * AR Chatter Frequency Predictor
   * Anti-Phase Signal Synthesis
   * *Outputs Anti-Phase Drive $u(t)$ to Actuation Cartridge*
4. **Piezoelectric Actuation Cartridge:**
   * High-Force PZT Stack ($12\text{ kN}$)
   * Fast Bipolar Switching Amplifier
   * *Applies Counter-Force $F_{\text{anti}}(t) = -F_{\text{vib}}(t)$ ($180^{\circ}$ Out-of-Phase) back to the Workpiece & Cutting Interface*
5. **Resulting State — Dynamic Equilibrium:**
   * $F_{\text{net}}(t) \approx F_{\text{static}} \mid \text{Chatter Eliminated}$

---

## 4. Target Industrial Applications and Commercial Viability

### Strategic Target Sectors
1. **Power Generation:** Gas & steam turbine rotor shafts (MAPNA Group, Siemens Energy) with stepped profiles and blade root slots where mechanical linets cannot operate.
2. **Marine Propulsion:** Long ship propeller drive shafts (lengths up to $25\text{ m}$, SADRA, ISOICO) subject to low-frequency flexural-torsional resonance.
3. **Petrochemical Plants:** Thick-walled deep-well drill collars and high-pressure reactor tubes requiring mirror surface finishes ($Ra < 0.8\text{ }\mu\text{m}$).

---

## 5. Project Implementation and 24-Week Gantt Schedule

**Table 2:** Four-phase development plan, activity breakdown, and deliverable milestone schedule.

| Phase | Key Engineering Activities & Milestones | Duration | Target Deliverable |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Workpiece analytical modeling (Euler-Bernoulli/FEA), dynamic cutting force simulation, stability lobe diagram (SLD) derivation. | Weeks 1–6 | Validated Model & SLD Report |
| **Phase 2** | Selection of high-force PZT stack actuators, non-contact eddy current probes, mechanical CAD/FEA design of active tool cartridge. | Weeks 7–12 | Hardware Prototype Assembly |
| **Phase 3** | FPGA/DSP real-time FxLMS adaptive filter coding, laboratory shaker test rig evaluation, latency minimization & phase calibration. | Weeks 13–18 | Tuned Real-Time Controller |
| **Phase 4** | Integration on industrial pilot lathe, turning trials on flexible test workpieces, surface finish ($Ra$) validation, final documentation. | Weeks 19–24 | Full System Verification Report |

---

## 6. Project Budget Breakdown and Resource Allocation

**Table 3:** Project budget breakdown across 6 months (USD & IRR Equivalent).

| Item | Expense Category and Description | Cost (USD) | Est. IRR (Billion) |
| :--- | :--- | :--- | :--- |
| **1** | Preloaded High-Force PZT Actuator Stack & Fast Bipolar Switching Amplifier | $14,500 | 3.915 B |
| **2** | Instrumentation: Non-Contact Eddy Current Probes & Tri-Axial Accelerometers | $7,200 | 1.944 B |
| **3** | Embedded FPGA Real-Time Board & Tool Cartridge Precision CNC Fabrication | $6,500 | 1.755 B |
| **4** | Lathe Facility Rental, Test Shaft Billets & Consumable Cutting Inserts | $5,800 | 1.566 B |
| **5** | Engineering Personnel (6 Engineers, 6 Months) & Overhead / Contingency (10%) | $12,000 | 3.24 B |
| — | **TOTAL ESTIMATED PROJECT INVESTMENT** | **$46,000** | **12.42 B IRR** |

---

## 7. Team Organization and Task Distribution

**Table 4:** Six-member multidisciplinary project task allocation.

| Member Name | Assigned Project Role | Primary Technical Responsibilities | Hours |
| :--- | :--- | :--- | :--- |
| **Amirali Navidi** | Team Lead & Project Manager | Overall system architecture, subsystem integration, progress tracking, client & instructor liaison. | $40\text{ h/mo}$ |
| **Saghi Asadi** | Lead Structural Dynamicist | Analytical modeling of flexible workpieces, modal parameter extraction, chatter stability lobe diagram derivation. | $40\text{ h/mo}$ |
| **Sina Sharifi** | Instrumentation Specialist | High-speed non-contact eddy current probe selection, optical sensor calibration, analog front-end DAQ conditioning. | $40\text{ h/mo}$ |
| **Anahita Kakavand** | Active Control & DSP Engineer | Real-time FxLMS adaptive filter coding, latency optimization, FPGA digital control synthesis. | $40\text{ h/mo}$ |
| **Tahmineh Abouii** | Actuation & Mechanical Designer | High-force PZT stack integration, active tool cartridge mechanical CAD, preloading spring assembly design. | $40\text{ h/mo}$ |
| **Mohammad Besharat** | FEA & Experimental Validation | Coupled workpiece-lathe ANSYS/Abaqus FEA, shaker rig validation, cutting test data logging & $Ra$ analysis. | $40\text{ h/mo}$ |

---

## 8. Risk Management and Strategic Mitigations

* **Actuator Thermal Drift:** PZT internal dielectric dissipation addressed via forced-air cooling channels and thermal voltage scaling.
* **Control Phase Lag:** Addressed via FPGA-based AR phase-advance state estimation ($< 35\text{ }\mu\text{s}$ latency).
* **Workpiece Eccentricity:** Addressed via differential dual-sensor topology and rotational notch filtering.

---

## 9. Selected References

1. Altintas, Y. & Weck, M., "Chatter stability of metal cutting and active suppression," *CIRP Annals*, 53(2), pp. 619–642, 2004.
2. Munoa, J. et al., "Key components and active control strategies for chatter mitigation in machine tools," *CIRP Annals*, 65(2), pp. 785–808, 2016.