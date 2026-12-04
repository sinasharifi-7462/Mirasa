"""
Path 3: Stability Lobe Diagram (SLD, N_lobes >= 50) & Viton Hysteresis Tuning Curve (Set B).

Outputs:
  1. path3_stability_lobes.png       — Full 300-1,200 RPM SLD with zero blank gaps
     (lobes = 80), thermal/hysteresis worst-case envelope, and explicit SF = 1.5 limit.
  2. path3_operator_tuning_curve.png — M16x1.5 preload stroke (130-210 Hz, 0-6 mm)
     showing Viton tightening/loosening hysteresis loop and dual operating points.
"""

import argparse
import os
import numpy as np
import matplotlib.pyplot as plt

from savd_model import (
    SET_B,
    compute_sld,
    pdms_viton_damping_ratio,
    primary_bar_dynamics,
    sims_optimal_tuning,
    viton_preload_curves,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Mirasa SAVD Set B Stability Lobes (N_lobes>=50) & Viton Hysteresis Tuning Curve"
    )
    parser.add_argument("--rpm-min", type=float, default=300.0,
                        help="Minimum spindle speed [RPM] (default: 300.0)")
    parser.add_argument("--rpm-max", type=float, default=1200.0,
                        help="Maximum spindle speed [RPM] (default: 1200.0)")
    parser.add_argument("--lobes", type=int, default=80,
                        help="Number of regenerative lobes (>= 50, default: 80)")
    parser.add_argument("--f-off", type=float, default=175.0,
                        help="Detuned fixed passive competitor frequency [Hz] (default: 175.0)")
    parser.add_argument("--safety-factor", type=float, default=SET_B.safety_factor,
                        help="Engineering safety factor applied to worst-case b_lim (default: 1.5)")
    parser.add_argument("--output-dir", type=str,
                        default=os.path.dirname(os.path.abspath(__file__)),
                        help="Directory to save output plots")
    return parser.parse_args()


def plot_stability_lobes(rpm, b_undamped, b_competitor, b_mirasa_nom,
                         b_mirasa_worst, b_mirasa_safe, safety_factor, output_dir):
    """Save complete 300-1,200 RPM Stability Lobe Diagram with zero blank gaps."""
    min_b_std = float(np.min(b_undamped))
    min_b_comp = float(np.min(b_competitor))
    min_b_nom = float(np.min(b_mirasa_nom))
    min_b_worst = float(np.min(b_mirasa_worst))
    min_b_safe = float(np.min(b_mirasa_safe))
    safe_gain = min_b_safe / min_b_std

    rpm_min, rpm_max = float(rpm[0]), float(rpm[-1])
    rpm_mid = 0.5 * (rpm_min + rpm_max)
    y_max = max(float(np.percentile(b_mirasa_nom, 96)), min_b_worst * 2.5) * 1.30

    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=300)

    ax.fill_between(rpm, 0.0, b_mirasa_safe, color="#2E7D32", alpha=0.13,
                    label=f"Mirasa Guaranteed Safe Zone (SF = {safety_factor:g}x, ≥ {min_b_safe:.2f} mm)")
    ax.plot(rpm, b_undamped, color="#D9534F", linestyle="--", linewidth=2.0,
            label=f"Standard Boring Bar (Guaranteed Limit: {min_b_std:.2f} mm)")
    ax.plot(rpm, b_competitor, color="#F0AD4E", linestyle="-.", linewidth=2.1,
            label=f"Fixed Passive Competitor @ 175 Hz (Limit: {min_b_comp:.2f} mm)")
    ax.plot(rpm, b_mirasa_nom, color="#5BC0DE", linestyle="--", linewidth=1.6, alpha=0.85,
            label=f"Mirasa Nominal Sims-Tuned @ 40°C (Limit: {min_b_nom:.2f} mm)")
    ax.plot(rpm, b_mirasa_worst, color="#005A9C", linestyle=":", linewidth=2.2,
            label=f"Mirasa Worst-Case Envelope (±{SET_B.detune_tol_pct:g}% Hysteresis, 20–60°C PDMS: {min_b_worst:.2f} mm)")
    ax.plot(rpm, b_mirasa_safe, color="#2E7D32", linestyle="-", linewidth=3.0,
            label=f"Mirasa Rated Design Limit (SF = {safety_factor:g}x: {min_b_safe:.2f} mm)")

    ax.annotate(
        f"{safe_gain:.1f}× Deeper Guaranteed Safe Cuts\n(Across Full 300–1,200 RPM @ SF = {safety_factor:g}×)",
        xy=(rpm_mid - 65.0, float(np.interp(rpm_mid - 65.0, rpm, b_mirasa_safe))),
        xytext=(rpm_min + 45.0, y_max * 0.56),
        arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=2.0),
        fontsize=10.0, fontweight="bold", color="#1B5E20",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#E8F5E9", edgecolor="#2E7D32"),
    )
    ax.text(
        rpm_min + 0.22 * (rpm_max - rpm_min), y_max * 0.87,
        "UNSTABLE CHATTER ZONE\n(Insert Breakage & Scrap Risk)",
        fontsize=10.2, fontweight="bold", color="#B52B27", ha="center",
    )

    ax.set_title(
        f"Stability Lobe Diagram (Set B, N_lobes={80}): Full 300–1,200 RPM Coverage & SF = {safety_factor:g}×",
        fontsize=13, fontweight="bold", pad=14, color="#1A1A1A",
    )
    ax.set_xlabel("Spindle Speed [RPM]", fontsize=12, fontweight="bold", color="#333333")
    ax.set_ylabel("Critical Limiting Depth of Cut, b_lim [mm]", fontsize=12, fontweight="bold", color="#333333")
    ax.set_xlim(rpm_min, rpm_max)
    ax.set_ylim(0.0, y_max)
    ax.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=8.4, loc="upper right")

    plt.tight_layout()
    out_path = os.path.join(output_dir, "path3_stability_lobes.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path


def plot_operator_tuning_curve(f1_ld8, fd_sims_ld8, mu, output_dir):
    """Save nonlinear Viton preload calibration curve with tightening/loosening hysteresis."""
    turns = np.linspace(0.0, SET_B.max_turns, 400)
    f_nom, f_tighten, f_loosen, kd_nom = viton_preload_curves(turns)
    kd_mn = kd_nom / 1e6
    max_stroke = SET_B.max_turns * SET_B.screw_pitch_mm

    fig, ax1 = plt.subplots(figsize=(10.0, 5.6), dpi=300)

    ax1.fill_between(turns, f_loosen, f_tighten, color="#005A9C", alpha=0.16,
                     label="Viton/FKM Viscoelastic Hysteresis Loop (Tighten vs Loosen)")
    ax1.plot(turns, f_tighten, color="#005A9C", linewidth=2.8,
             label="Tightening Curve (Unidirectional SOP, Set B m_d = 2.986 kg)")
    ax1.plot(turns, f_loosen, color="#005A9C", linestyle=":", linewidth=1.8,
             label="Unloading (Loosening) Hysteresis Branch")

    # Mark Set B L/D=8 (turret-compliant f1=140 Hz -> fd_sims=133.8 Hz) and L/D=7 reference (f1=168 Hz -> fd=160.6 Hz)
    turn_ld8 = float(np.interp(fd_sims_ld8, f_tighten, turns))
    f1_ld7 = 168.0
    fd_sims_ld7, _, _ = sims_optimal_tuning(f1_ld7, mu)
    turn_ld7 = float(np.interp(fd_sims_ld7, f_tighten, turns))

    ax1.scatter([turn_ld8], [fd_sims_ld8], color="#D9534F", s=95, zorder=6)
    ax1.annotate(
        f"L/D = 8 (Turret-Compliant {f1_ld8:.0f} Hz):\n"
        f"Sims Target {fd_sims_ld8:.1f} Hz @ {turn_ld8:.2f} Turns",
        xy=(turn_ld8, fd_sims_ld8),
        xytext=(turn_ld8 + 0.15, fd_sims_ld8 + 20.0),
        arrowprops=dict(arrowstyle="->", color="#D9534F", lw=1.9),
        fontsize=9.3, fontweight="bold", color="#B52B27",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FDEDEC", edgecolor="#D9534F"),
    )

    ax1.scatter([turn_ld7], [fd_sims_ld7], color="#1F618D", s=95, zorder=6)
    ax1.annotate(
        f"L/D = 7 / Rigid Setup ({f1_ld7:.0f} Hz):\n"
        f"Sims Target {fd_sims_ld7:.1f} Hz @ {turn_ld7:.2f} Turns",
        xy=(turn_ld7, fd_sims_ld7),
        xytext=(turn_ld7 - 1.35, fd_sims_ld7 + 22.0),
        arrowprops=dict(arrowstyle="->", color="#1F618D", lw=1.9),
        fontsize=9.3, fontweight="bold", color="#154360",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EBF5FB", edgecolor="#1F618D"),
    )

    ax1.set_xlabel(
        f"Rear Preload Screw Rotation [Turns]  (M16 × {SET_B.screw_pitch_mm:g}, 0–{max_stroke:g} mm Stroke)",
        fontsize=11.5, fontweight="bold", color="#333333",
    )
    ax1.set_ylabel("Absorber Natural Frequency [Hz]", fontsize=11.5, fontweight="bold", color="#005A9C")
    ax1.tick_params(axis="y", labelcolor="#005A9C")
    ax1.set_xlim(0.0, SET_B.max_turns)
    ax1.set_ylim(SET_B.f_min_hz - 10.0, SET_B.f_max_hz + 12.0)
    ax1.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")

    ax2 = ax1.twinx()
    ax2.plot(turns, kd_mn, color="#2E7D32", linestyle="--", linewidth=2.2,
             label=f"Viton Stiffness k_d ({kd_mn[0]:.2f}–{kd_mn[-1]:.2f} MN/m, 2.61× Ratio)")
    ax2.set_ylabel("Viton Lateral Stiffness, k_d [MN/m]", fontsize=11.5, fontweight="bold", color="#2E7D32")
    ax2.tick_params(axis="y", labelcolor="#2E7D32")
    ax2.set_ylim(kd_mn[0] * 0.80, kd_mn[-1] * 1.15)

    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, frameon=True, facecolor="white",
               edgecolor="#E0E0E0", fontsize=8.4, loc="upper left")

    plt.title(
        f"Smart Sensor Guide: Set B Viton Preload & Hysteresis Calibration ({SET_B.f_min_hz:g}–{SET_B.f_max_hz:g} Hz)",
        fontsize=13, fontweight="bold", pad=14, color="#1A1A1A",
    )
    plt.tight_layout()
    out_path = os.path.join(output_dir, "path3_operator_tuning_curve.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path


def main():
    args = parse_args()
    if args.lobes < 50:
        raise ValueError("--lobes must be >= 50 to ensure gapless SLD across 300-1,200 RPM.")
    os.makedirs(args.output_dir, exist_ok=True)

    f1, _, k1, c1, md_eff, mu = primary_bar_dynamics()
    fd_sims, _, _ = sims_optimal_tuning(f1, mu)
    freqs_sweep = np.linspace(40.0, 260.0, 6000)

    rpm, b_undamped = compute_sld(
        freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_competitor = compute_sld(
        freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
        md_eff, args.f_off, pdms_viton_damping_ratio(SET_B.temp_nom_c),
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_mirasa_nom = compute_sld(
        freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
        md_eff, fd_sims, pdms_viton_damping_ratio(SET_B.temp_nom_c),
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )

    sld_cases = []
    for df in (-SET_B.detune_tol_pct / 100.0, 0.0, SET_B.detune_tol_pct / 100.0):
        for temp in (SET_B.temp_min_c, SET_B.temp_nom_c, SET_B.temp_max_c):
            _, b_case = compute_sld(
                freqs_sweep, SET_B.m1_modal_kg, k1, c1, SET_B.Kf_pa,
                md_eff, fd_sims * (1.0 + df), pdms_viton_damping_ratio(temp),
                rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
            )
            sld_cases.append(b_case)
    b_mirasa_worst = np.min(np.vstack(sld_cases), axis=0)
    b_mirasa_safe = b_mirasa_worst / args.safety_factor

    if np.any(~np.isfinite(b_undamped)) or np.any(~np.isfinite(b_mirasa_worst)):
        raise RuntimeError("Blank gap detected in SLD envelope; increase --lobes.")

    plt.rcParams["font.sans-serif"] = "DejaVu Sans"
    plt.rcParams["axes.edgecolor"] = "#CCCCCC"
    plt.rcParams["axes.linewidth"] = 0.8

    sld_path = plot_stability_lobes(
        rpm, b_undamped, b_competitor, b_mirasa_nom,
        b_mirasa_worst, b_mirasa_safe, args.safety_factor, args.output_dir
    )
    curve_path = plot_operator_tuning_curve(f1, fd_sims, mu, args.output_dir)

    print(f"SLD Verified Gapless (300-1200 RPM, N_lobes={args.lobes}):")
    print(f"  Min b_lim Undamped:           {np.min(b_undamped):.3f} mm")
    print(f"  Min b_lim Fixed Competitor:   {np.min(b_competitor):.3f} mm")
    print(f"  Min b_lim Mirasa Nominal:     {np.min(b_mirasa_nom):.3f} mm")
    print(f"  Min b_lim Mirasa Worst-Case:  {np.min(b_mirasa_worst):.3f} mm")
    print(f"  Min b_lim Mirasa Safe (1.5x): {np.min(b_mirasa_safe):.3f} mm ({np.min(b_mirasa_safe) / np.min(b_undamped):.2f}x vs Std)")
    print(f"Saved:\n  1. {sld_path}\n  2. {curve_path}")


if __name__ == "__main__":
    main()
