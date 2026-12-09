"""
Generate 6 publication-grade 300-dpi pitch deck charts and CSV datasets
for Mirasa SAVD Phase 2 Pitch Deck Preparation (Phase 2/Pitch_Deck_Prep/).

Strict compliance with UT Pamphlet §14-2 / SKILL.md §10.C:
  - White #FFFFFF background
  - Sans-Serif typography >= 20 pt across ALL text (titles, axes, ticks, legends, annotations)
  - <= 2 variables/curves per chart
  - Solid vs. dashed (or solid vs. hatched) pattern distinction + colorblind-safe Okabe-Ito palette
  - Derived deterministically from Phase 2/Simulations/savd_model.py & Financials.xlsx
"""

import csv
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SIM_DIR = os.path.join(REPO_ROOT, "Phase 2", "Simulations")
if SIM_DIR not in sys.path:
    sys.path.insert(0, SIM_DIR)

from savd_model import (  # noqa: E402
    SET_B,
    compute_frf,
    compute_sld,
    pdms_viton_damping_ratio,
    primary_bar_dynamics,
    sims_optimal_tuning,
    simulate_regenerative_cut,
)

OUT_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(OUT_ROOT, "datasets")
CHART_DIR = os.path.join(OUT_ROOT, "charts")

BLUE = "#005A9C"     # Mirasa SAVD / Primary / Base / Direct-B2B (Solid)
ORANGE = "#D55E00"   # Uncontrolled / List / Conservative / Import (Dashed / Hatched)
DARK = "#1A1A1A"
GRAY_GRID = "#CCCCCC"


def configure_style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Calibri", "Arial", "DejaVu Sans"],
        "font.size": 20,
        "axes.titlesize": 24,
        "axes.titleweight": "bold",
        "axes.labelsize": 21,
        "axes.labelweight": "bold",
        "xtick.labelsize": 20,
        "ytick.labelsize": 20,
        "legend.fontsize": 20,
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "savefig.facecolor": "#FFFFFF",
        "axes.edgecolor": "#333333",
        "axes.linewidth": 1.3,
        "axes.unicode_minus": False,
    })


def save_csv(filename, headers, rows):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    return path


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle=":", linewidth=1.0, alpha=0.65, color=GRAY_GRID)
    ax.tick_params(axis="both", which="major", labelsize=20, width=1.3, length=6, colors=DARK)


def build_chart1_frf():
    f1, _, k1, c1, md_eff, mu = primary_bar_dynamics()
    fd_sims, _, _ = sims_optimal_tuning(f1, mu)
    zeta_nom = pdms_viton_damping_ratio(SET_B.temp_nom_c)

    freqs = np.linspace(60.0, 220.0, 1601)
    h_uncontrolled = np.abs(compute_frf(freqs, SET_B.m1_modal_kg, k1, c1)) * 1e6
    h_savd = np.abs(
        compute_frf(freqs, SET_B.m1_modal_kg, k1, c1, md_eff, fd_sims, zeta_nom)
    ) * 1e6

    save_csv(
        "chart_frf_2curve.csv",
        ["frequency_hz", "uncontrolled_um_per_n", "savd_set_b_um_per_n"],
        zip(np.round(freqs, 2), np.round(h_uncontrolled, 5), np.round(h_savd, 5)),
    )

    peak_unc = float(np.max(h_uncontrolled))
    peak_savd = float(np.max(h_savd))
    red_pct = (1.0 - peak_savd / peak_unc) * 100.0

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.plot(
        freqs, h_uncontrolled, color=ORANGE, linestyle="--", linewidth=3.4,
        label=f"Uncontrolled Bar (Peak: {peak_unc:.2f} um/N)",
    )
    ax.plot(
        freqs, h_savd, color=BLUE, linestyle="-", linewidth=3.8,
        label=f"Mirasa SAVD Set B (Peak: {peak_savd:.2f} um/N)",
    )

    f_peak_unc = float(freqs[np.argmax(h_uncontrolled)])
    ax.annotate(
        f"-{red_pct:.1f}% Peak Compliance\n(6.06 -> 1.32 um/N)",
        xy=(f_peak_unc, peak_savd),
        xytext=(153.0, 3.65),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.5),
        fontsize=20, fontweight="bold", color=BLUE,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#F2F7FC", edgecolor=BLUE, lw=1.6),
    )

    ax.set_title("Set B Frequency Response Function (FRF): Uncontrolled vs. SAVD", pad=16, color=DARK)
    ax.set_xlabel("Frequency [Hz]", labelpad=10, color=DARK)
    ax.set_ylabel("Tip Compliance |H(f)| [um/N]", labelpad=10, color=DARK)
    ax.set_xlim(60.0, 220.0)
    ax.set_ylim(0.0, 8.2)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper right", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_frf_2curve.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out, {"peak_unc": peak_unc, "peak_savd": peak_savd, "red_pct": red_pct}


def build_chart2_chatter_time():
    t, vib_unc, _ = simulate_regenerative_cut(
        rpm=750.0, b_cut_mm=0.22, t_total=1.4, detune_pct=SET_B.detune_tol_pct,
        temp_c=SET_B.temp_nom_c, with_mirasa=False,
    )
    _, vib_savd, _ = simulate_regenerative_cut(
        rpm=750.0, b_cut_mm=0.22, t_total=1.4, detune_pct=SET_B.detune_tol_pct,
        temp_c=SET_B.temp_nom_c, with_mirasa=True,
    )

    # Downsample cleanly every 14 points (0.7 ms step) for compact CSV
    idx = np.arange(0, len(t), 14)
    save_csv(
        "chart_chatter_time_2curve.csv",
        ["time_s", "uncontrolled_vib_um", "savd_vib_um"],
        zip(np.round(t[idx], 4), np.round(vib_unc[idx], 3), np.round(vib_savd[idx], 3)),
    )

    steady_idx = int(0.55 * len(t))
    rms_unc = float(np.sqrt(np.mean(vib_unc[steady_idx:] ** 2)))
    rms_savd = float(np.sqrt(np.mean(vib_savd[steady_idx:] ** 2)))
    rms_red = (1.0 - rms_savd / rms_unc) * 100.0

    settle_thresh = max(8.0, 2.5 * rms_savd)
    exceed = np.where(np.abs(vib_savd) > settle_thresh)[0]
    t_settle = float(t[min(int(exceed[-1]) + 1, len(t) - 1)]) if len(exceed) > 0 else 0.0

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.plot(
        t, vib_unc, color=ORANGE, linestyle="--", linewidth=2.2, alpha=0.88,
        label=f"Uncontrolled Chatter (RMS: {rms_unc:.1f} um)",
    )
    ax.plot(
        t, vib_savd, color=BLUE, linestyle="-", linewidth=3.0,
        label=f"Mirasa SAVD Set B (RMS: {rms_savd:.2f} um)",
    )

    ax.axvline(t_settle, color=BLUE, linestyle=":", linewidth=2.4)
    ax.annotate(
        f"Settled in {t_settle:.3f} s\n(-{rms_red:.1f}% RMS)",
        xy=(t_settle, 90.0),
        xytext=(0.18, 900.0),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.5),
        fontsize=20, fontweight="bold", color=BLUE,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#F2F7FC", edgecolor=BLUE, lw=1.6),
    )

    ax.set_title("Time-Domain Chatter Suppression (750 RPM, b = 0.22 mm)", pad=16, color=DARK)
    ax.set_xlabel("Cutting Time [s]", labelpad=10, color=DARK)
    ax.set_ylabel("Tool-Tip Vibration [um]", labelpad=10, color=DARK)
    ax.set_xlim(0.0, 1.4)
    ax.set_ylim(-1450.0, 2050.0)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper left", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_chatter_time_2curve.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out, {"rms_unc": rms_unc, "rms_savd": rms_savd, "rms_red": rms_red, "t_settle": t_settle}


def build_chart3_sld():
    f1, _, k1, c1, md_eff, mu = primary_bar_dynamics()
    fd_sims, _, _ = sims_optimal_tuning(f1, mu)
    freqs_sweep = np.linspace(40.0, 260.0, 6000)

    rpm, b_unc = compute_sld(
        freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
        rpm_min=300.0, rpm_max=1200.0, n_rpm=901, lobes=80,
    )

    sld_cases = []
    for df in (-SET_B.detune_tol_pct / 100.0, 0.0, SET_B.detune_tol_pct / 100.0):
        for temp in (SET_B.temp_min_c, SET_B.temp_nom_c, SET_B.temp_max_c):
            _, b_case = compute_sld(
                freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
                md_eff, fd_sims * (1.0 + df), pdms_viton_damping_ratio(temp),
                rpm_min=300.0, rpm_max=1200.0, n_rpm=901, lobes=80,
            )
            sld_cases.append(b_case)
    b_worst = np.min(np.vstack(sld_cases), axis=0)
    b_savd_safe = b_worst / SET_B.safety_factor

    save_csv(
        "chart_sld_2curve.csv",
        ["rpm", "uncontrolled_blim_mm", "savd_rated_sf15_mm"],
        zip(np.round(rpm, 1), np.round(b_unc, 4), np.round(b_savd_safe, 4)),
    )

    min_unc = float(np.min(b_unc))
    min_safe = float(np.min(b_savd_safe))
    gain = min_safe / min_unc

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.plot(
        rpm, b_unc, color=ORANGE, linestyle="--", linewidth=3.4,
        label=f"Uncontrolled Bar (Min: {min_unc:.3f} mm)",
    )
    ax.plot(
        rpm, b_savd_safe, color=BLUE, linestyle="-", linewidth=3.8,
        label=f"Mirasa SAVD Rated, SF = 1.5 (Min: {min_safe:.3f} mm)",
    )

    ax.annotate(
        f"{gain:.2f}x Deeper Safe Cut\n(0.450 vs. 0.094 mm min)",
        xy=(720.0, float(np.interp(720.0, rpm, b_savd_safe))),
        xytext=(420.0, 0.92),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.5),
        fontsize=20, fontweight="bold", color=BLUE,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#F2F7FC", edgecolor=BLUE, lw=1.6),
    )

    ax.set_title("Stability Lobe Diagram (300-1,200 RPM, N_lobes = 80)", pad=16, color=DARK)
    ax.set_xlabel("Spindle Speed [RPM]", labelpad=10, color=DARK)
    ax.set_ylabel("Limiting Depth of Cut b_lim [mm]", labelpad=10, color=DARK)
    ax.set_xlim(300.0, 1200.0)
    ax.set_ylim(0.0, 1.65)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper left", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_sld_2curve.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out, {"min_unc": min_unc, "min_safe": min_safe, "gain": gain}


def build_chart4_market():
    # Exact values from Financials.xlsx -> Pricing_BreakEven_Scenarios!B27:I29
    p_b2b = 1380.36207901933 / 1000.0    # B Toman per bar (1.38036 B)
    p_list = 1700.078295851013 / 1000.0  # B Toman per bar (1.70008 B)

    tiers = [
        ("TAM (Annual)", 80, 280),
        ("SAM (Annual)", 40, 140),
        ("SOM (3-Yr)", 8, 30),
    ]
    rows = []
    b2b_mid, b2b_min, b2b_max = [], [], []
    lst_mid, lst_min, lst_max = [], [], []
    for label, u_min, u_max in tiers:
        v_b2b_min, v_b2b_max = u_min * p_b2b, u_max * p_b2b
        v_lst_min, v_lst_max = u_min * p_list, u_max * p_list
        v_b2b_mid = 0.5 * (v_b2b_min + v_b2b_max)
        v_lst_mid = 0.5 * (v_lst_min + v_lst_max)
        b2b_min.append(v_b2b_min)
        b2b_max.append(v_b2b_max)
        b2b_mid.append(v_b2b_mid)
        lst_min.append(v_lst_min)
        lst_max.append(v_lst_max)
        lst_mid.append(v_lst_mid)
        rows.append([
            label, u_min, u_max,
            round(v_b2b_min, 2), round(v_b2b_mid, 2), round(v_b2b_max, 2),
            round(v_lst_min, 2), round(v_lst_mid, 2), round(v_lst_max, 2),
        ])

    save_csv(
        "chart_market_tam_sam_som.csv",
        [
            "tier", "bars_min", "bars_max",
            "b2b_min_B_toman", "b2b_mid_B_toman", "b2b_max_B_toman",
            "list_min_B_toman", "list_mid_B_toman", "list_max_B_toman",
        ],
        rows,
    )

    x = np.arange(len(tiers))
    width = 0.36
    b2b_err = [np.array(b2b_mid) - np.array(b2b_min), np.array(b2b_max) - np.array(b2b_mid)]
    lst_err = [np.array(lst_mid) - np.array(lst_min), np.array(lst_max) - np.array(lst_mid)]

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.bar(
        x - width / 2, b2b_mid, width,
        color=BLUE, edgecolor=DARK, linewidth=1.4,
        yerr=b2b_err, capsize=8, error_kw=dict(elinewidth=2.2, ecolor=DARK),
        label="Direct-B2B (1,380.36 MT/bar)",
    )
    ax.bar(
        x + width / 2, lst_mid, width,
        color="#FFFFFF", edgecolor=ORANGE, linewidth=2.6, hatch="///",
        yerr=lst_err, capsize=8, error_kw=dict(elinewidth=2.2, ecolor=ORANGE),
        label="Channel List (1,700.08 MT/bar)",
    )

    # Clear range labels above error bars
    for i in range(len(tiers)):
        ax.text(
            x[i] - width / 2, b2b_max[i] + 14.0,
            f"{b2b_min[i]:.0f}-{b2b_max[i]:.0f} B",
            ha="center", va="bottom", fontsize=20, fontweight="bold", color=BLUE,
        )
        ax.text(
            x[i] + width / 2, lst_max[i] + 14.0,
            f"{lst_min[i]:.0f}-{lst_max[i]:.0f} B",
            ha="center", va="bottom", fontsize=20, fontweight="bold", color=ORANGE,
        )

    ax.set_title("Iran Market Sizing (TAM / SAM / SOM): Direct-B2B vs. List", pad=16, color=DARK)
    ax.set_xticks(x)
    ax.set_xticklabels([t[0] for t in tiers], fontsize=20, fontweight="bold")
    ax.set_ylabel("Market Value [Billion Toman]", labelpad=10, color=DARK)
    ax.set_ylim(0.0, 560.0)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper right", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_market_tam_sam_som.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def build_chart5_cogs():
    # Exact values from Financials.xlsx -> Import_Sensitivity!E6,F6,H6 and E12,F12,H12
    scenarios = ["100% Import\nBaseline", "Localized\n(WHA + ADXL1002)"]
    local_mt = np.array([39.9790, 39.9790])
    import_mt = np.array([884.8636, 445.2961])
    total_mt = local_mt + import_mt  # 924.84 MT vs 485.28 MT

    save_csv(
        "chart_cogs_localization_2bar.csv",
        ["scenario", "local_mfg_mt", "imported_plus_burden_mt", "total_cogs_mt"],
        [
            ["100% Import Baseline", round(local_mt[0], 2), round(import_mt[0], 2), round(total_mt[0], 2)],
            ["Localized (Near-Net WHA + ADXL1002)", round(local_mt[1], 2), round(import_mt[1], 2), round(total_mt[1], 2)],
        ],
    )

    x = np.arange(len(scenarios))
    width = 0.44

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.bar(
        x, local_mt, width,
        color=BLUE, edgecolor=DARK, linewidth=1.5,
        label="Local Steel + Machining (40.0 MT)",
    )
    ax.bar(
        x, import_mt, width, bottom=local_mt,
        color="#FFFFFF", edgecolor=ORANGE, linewidth=2.8, hatch="///",
        label="Import-Exposed FOB + 100% Burden",
    )

    ax.text(
        x[0], total_mt[0] + 28.0,
        f"Total: {total_mt[0]:.2f} MT\n(95.7% Import-Exposed)",
        ha="center", va="bottom", fontsize=20, fontweight="bold", color=ORANGE,
    )
    ax.text(
        x[1], total_mt[1] + 28.0,
        f"Total: {total_mt[1]:.2f} MT\n(-47.5% Cost Reduction)",
        ha="center", va="bottom", fontsize=20, fontweight="bold", color=BLUE,
    )

    ax.set_title("Set B Unit COGS (Batch-10): 100% Import vs. Localized", pad=16, color=DARK)
    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=20, fontweight="bold")
    ax.set_ylabel("Unit COGS [Million Toman]", labelpad=10, color=DARK)
    ax.set_ylim(0.0, 1180.0)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper right", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_cogs_localization_2bar.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def build_chart6_y1_cashflow():
    # Exact monthly ending cash balances from Financials.xlsx -> Y1_Monthly_CashFlow!B19:M19 and B32:M32
    months = np.arange(1, 13)
    base_cf = np.array([
        -1011.6225, -597.6179, 103.2193, -908.4033, -494.3986, 206.4385,
        -805.1840, -391.1793, 309.6578, -701.9648, -287.9601, 412.8770,
    ])
    cons_cf = np.array([
        -105.0000, -210.0000, -315.0000, -1326.6225, -912.6179, -211.7807,
        -316.7807, -421.7807, -526.7807, -1538.4033, -1124.3986, -423.5615,
    ])

    save_csv(
        "chart_y1_cashflow_2curve.csv",
        ["month_y1", "base_4bar_cum_cash_mt", "conservative_2bar_cum_cash_mt"],
        zip(months, np.round(base_cf, 2), np.round(cons_cf, 2)),
    )

    fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)
    ax.axhline(0.0, color="#666666", linestyle="-", linewidth=1.5)
    ax.plot(
        months, base_cf, color=BLUE, linestyle="-", linewidth=3.6, marker="o", markersize=8,
        label="Base Case: 4 Bars/Yr (Trough: -1,011.6 MT)",
    )
    ax.plot(
        months, cons_cf, color=ORANGE, linestyle="--", linewidth=3.4, marker="s", markersize=8,
        label="Conservative: 2 Bars/Yr (Trough: -1,538.4 MT)",
    )

    ax.annotate(
        "Base Y1 End:\n+412.9 MT",
        xy=(12, base_cf[-1]),
        xytext=(8.6, 560.0),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.4),
        fontsize=20, fontweight="bold", color=BLUE,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#F2F7FC", edgecolor=BLUE, lw=1.5),
    )
    ax.annotate(
        "Max Trough:\n-1,538.4 MT",
        xy=(10, cons_cf[9]),
        xytext=(5.2, -1620.0),
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2.4),
        fontsize=20, fontweight="bold", color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFF5EE", edgecolor=ORANGE, lw=1.5),
    )

    ax.set_title("Year 1 Monthly Cumulative Cash Balance (40% PO Advance)", pad=16, color=DARK)
    ax.set_xlabel("Commercialization Month (Year 1)", labelpad=10, color=DARK)
    ax.set_ylabel("Cumulative Cash Balance [MT]", labelpad=10, color=DARK)
    ax.set_xticks(months)
    ax.set_xlim(0.7, 12.4)
    ax.set_ylim(-1850.0, 980.0)
    style_axes(ax)
    ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#BBBBBB", loc="upper left", fontsize=20)

    plt.tight_layout()
    out = os.path.join(CHART_DIR, "chart_y1_cashflow_2curve.png")
    plt.savefig(out, dpi=300)
    plt.close()
    return out


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(CHART_DIR, exist_ok=True)
    configure_style()

    p1, m1 = build_chart1_frf()
    p2, m2 = build_chart2_chatter_time()
    p3, m3 = build_chart3_sld()
    p4 = build_chart4_market()
    p5 = build_chart5_cogs()
    p6 = build_chart6_y1_cashflow()

    print("Generated 6 pitch deck charts and CSV datasets:")
    for p in (p1, p2, p3, p4, p5, p6):
        print(f"  - {p}")
    print("Metrics:", {"FRF": m1, "Time": m2, "SLD": m3})


if __name__ == "__main__":
    main()
