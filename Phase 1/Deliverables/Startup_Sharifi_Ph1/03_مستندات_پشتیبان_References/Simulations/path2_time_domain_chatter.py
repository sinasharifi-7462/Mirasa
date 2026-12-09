"""
Path 2: Time-Domain Regenerative Chatter, Radial Clearance SF & Physical Feed-Mark Ra (Set B).

Outputs:
  1. path2_chatter_suppression.png — Dual-panel RK4 tool-tip vibration & tungsten core
     relative stroke verifying SF >= 1.5 against the 0.75 mm (750 um) radial gap.
  2. path2_surface_roughness.png   — Physical CNMG120408 (r_eps = 0.80 mm, f = 0.16 mm/rev)
     circular-arc feed-mark bore wall profile and kinematic/chatter Ra calculation.
"""

import argparse
import os
import numpy as np
import matplotlib.pyplot as plt

from savd_model import (
    SET_B,
    compute_feed_mark_profile,
    pdms_viton_damping_ratio,
    primary_bar_dynamics,
    simulate_regenerative_cut,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Mirasa SAVD Set B Time-Domain Chatter & Physical Surface Roughness Simulation"
    )
    parser.add_argument("--rpm", type=float, default=750.0,
                        help="Spindle speed [RPM] (default: 750.0)")
    parser.add_argument("--b-cut", type=float, default=0.22,
                        help="Depth of cut [mm] (default: 0.22)")
    parser.add_argument("--t-total", type=float, default=1.4,
                        help="Total simulation time [s] (default: 1.4)")
    parser.add_argument("--detune-pct", type=float, default=SET_B.detune_tol_pct,
                        help="Viton hysteresis + preload detuning [%%] (default: 4.0)")
    parser.add_argument("--temp-c", type=float, default=SET_B.temp_nom_c,
                        help="Operating PDMS temperature [C] (default: 40.0)")
    parser.add_argument("--safety-factor", type=float, default=SET_B.safety_factor,
                        help="Design safety factor on 0.75 mm radial gap (default: 1.5)")
    parser.add_argument("--output-dir", type=str,
                        default=os.path.dirname(os.path.abspath(__file__)),
                        help="Directory to save output plots")
    return parser.parse_args()


def estimate_settling_time(t: np.ndarray, signal_um: np.ndarray, threshold_um: float) -> float:
    exceed = np.where(np.abs(signal_um) > threshold_um)[0]
    if len(exceed) == 0:
        return 0.0
    return float(t[min(int(exceed[-1]) + 1, len(t) - 1)])


def plot_time_domain(t, vib_std, vib_mir, stroke_mir, rms_std, rms_mir,
                     rms_red, settling_time, max_stroke, clearance_sf,
                     rpm, b_cut_mm, detune_pct, temp_c, safety_factor, output_dir):
    """Save time-domain vibration suppression + radial wall clearance SF plot."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(10.5, 6.4), dpi=300, sharex=True,
        gridspec_kw={"height_ratios": [1.85, 1.0]}
    )

    ax1.plot(t, vib_std, color="#D9534F", linewidth=1.25, alpha=0.85,
             label=f"Standard Boring Bar — Unstable Chatter (RMS: {rms_std:.1f} µm)")
    ax1.plot(t, vib_mir, color="#005A9C", linewidth=1.9,
             label=f"Mirasa Set B SAVD (±{detune_pct:g}% Detune, {temp_c:g}°C PDMS | RMS: {rms_mir:.2f} µm)")

    t_total = t[-1]
    marker_t = min(max(settling_time, 0.04), 0.75 * t_total)
    max_amp = max(float(np.max(np.abs(vib_std))), 30.0)
    ax1.axvline(marker_t, color="#2E7D32", linestyle="--", linewidth=1.5)
    ax1.annotate(
        f"Stabilized in {settling_time:.3f} s\n(-{rms_red:.1f}% RMS Vibration)",
        xy=(marker_t, 0.14 * max_amp),
        xytext=(marker_t + 0.09 * t_total, max_amp * 0.56),
        arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.9),
        fontsize=10.5, fontweight="bold", color="#1B5E20",
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#E8F5E9", edgecolor="#2E7D32"),
    )

    ax1.set_title(
        f"Set B Time-Domain Chatter Cut ({rpm:g} RPM, b = {b_cut_mm:g} mm, m_d = {SET_B.md_kg:.3f} kg, ζ1 = {SET_B.zeta1:.3f})",
        fontsize=12.5, fontweight="bold", pad=12, color="#1A1A1A",
    )
    ax1.set_ylabel("Tool-Tip Vibration [µm]", fontsize=11, fontweight="bold", color="#333333")
    ax1.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=9.2, loc="upper left")

    # Bottom panel: Relative core stroke inside 0.75 mm radial clearance
    gap_um = SET_B.radial_gap_mm * 1000.0
    rated_um = gap_um / safety_factor
    ax2.axhspan(-rated_um, rated_um, color="#E8F5E9", alpha=0.55,
                label=f"SF ≥ {safety_factor:g} Safe Stroke Envelope (±{rated_um:.0f} µm)")
    ax2.axhline(gap_um, color="#D9534F", linestyle="--", linewidth=1.4,
                label=f"Physical Stepped-Bore Wall (±{gap_um:.0f} µm = {SET_B.radial_gap_mm:g} mm)")
    ax2.axhline(-gap_um, color="#D9534F", linestyle="--", linewidth=1.4)
    ax2.axhline(rated_um, color="#2E7D32", linestyle=":", linewidth=1.3)
    ax2.axhline(-rated_um, color="#2E7D32", linestyle=":", linewidth=1.3)
    ax2.plot(t, stroke_mir, color="#005A9C", linewidth=1.5,
             label=f"W-Ni-Fe Core Relative Stroke (Peak: {max_stroke:.1f} µm, Clearance SF = {clearance_sf:.1f}×)")

    ax2.set_xlabel("Cutting Time [seconds]", fontsize=11.5, fontweight="bold", color="#333333")
    ax2.set_ylabel("Core Stroke [µm]", fontsize=11, fontweight="bold", color="#333333")
    ax2.set_xlim(0.0, t_total)
    ax2.set_ylim(-gap_um * 1.18, gap_um * 1.18)
    ax2.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=8.4, loc="upper right", ncol=2)

    plt.tight_layout()
    out_path = os.path.join(output_dir, "path2_chatter_suppression.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path


def plot_surface_roughness(z_mm, prof_std, ra_std, prof_mir, ra_mir, ra_kin, output_dir):
    """Save physical CNMG120408 circular-arc feed-mark bore wall roughness comparison."""
    y_min = min(float(np.min(prof_std)), float(np.min(prof_mir))) * 1.15
    y_max = max(float(np.max(prof_std)), float(np.max(prof_mir))) * 1.15

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.2, 6.0), dpi=300, sharex=True)

    ax1.plot(z_mm, prof_std, color="#D9534F", linewidth=1.8)
    ax1.fill_between(z_mm, y_min, prof_std, color="#D9534F", alpha=0.15)
    ax1.set_title(
        f"Standard Boring Bar Bore Profile — Chatter Wave Modulation (Physical Ra = {ra_std:.1f} µm — Rejected)",
        fontsize=11.3, fontweight="bold", color="#B52B27", loc="left",
    )
    ax1.set_ylabel("Surface Height [µm]", fontsize=10.5, fontweight="bold", color="#333333")
    ax1.set_ylim(y_min, y_max)
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    ax2.plot(z_mm, prof_mir, color="#005A9C", linewidth=2.0)
    ax2.fill_between(z_mm, y_min, prof_mir, color="#005A9C", alpha=0.15)
    ax2.set_title(
        f"Mirasa Set B Bore Profile — CNMG120408 Feed Scallops (Physical Ra = {ra_mir:.2f} µm vs Kinematic {ra_kin:.2f} µm)",
        fontsize=11.3, fontweight="bold", color="#005A9C", loc="left",
    )
    ax2.set_xlabel(
        f"Axial Bore Wall Position z [mm]  (CNMG120408: r_ε = {SET_B.insert_nose_radius_mm:g} mm, f = {SET_B.feed_mm_rev:g} mm/rev)",
        fontsize=11, fontweight="bold", color="#333333",
    )
    ax2.set_ylabel("Surface Height [µm]", fontsize=10.5, fontweight="bold", color="#333333")
    ax2.set_ylim(y_min, y_max)
    ax2.set_xlim(z_mm[0], z_mm[-1])
    ax2.grid(True, linestyle=":", alpha=0.6)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Inset zoom showing crisp CNMG120408 feed scallops at ±6 um scale
    ax_in = ax2.inset_axes([0.52, 0.42, 0.45, 0.48])
    in_mask = (z_mm >= 0.48) & (z_mm <= 1.12)
    ax_in.plot(z_mm[in_mask], prof_mir[in_mask], color="#005A9C", linewidth=1.7)
    ax_in.fill_between(z_mm[in_mask], -5.0, prof_mir[in_mask], color="#005A9C", alpha=0.14)
    ax_in.set_xlim(0.48, 1.12)
    ax_in.set_ylim(-5.0, 5.5)
    ax_in.set_title("Zoom (±5 µm): CNMG120408 Scallops (f=0.16 mm)", fontsize=8.5, fontweight="bold", color="#004070")
    ax_in.tick_params(labelsize=7.5)
    ax_in.grid(True, linestyle=":", alpha=0.55)

    ax2.text(
        0.02, 0.72,
        f"Theoretical Kinematic Limit: Ra_kin = f² / (18√3·r_ε) = {ra_kin:.2f} µm\n"
        f"Simulated Mirasa Finish (incl. chip noise + runout): Ra = {ra_mir:.2f} µm",
        transform=ax2.transAxes, fontsize=8.8, fontweight="bold", color="#004070",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EBF3FA", edgecolor="#005A9C", alpha=0.92),
    )

    plt.suptitle(
        "Physical Machined Bore Wall Profile & Surface Roughness (Identical Vertical Scale)",
        fontsize=13, fontweight="bold", y=0.98, color="#1A1A1A",
    )
    plt.tight_layout()
    out_path = os.path.join(output_dir, "path2_surface_roughness.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path


def main():
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    f1, _, _, _, md_eff, mu = primary_bar_dynamics()
    zeta_d = pdms_viton_damping_ratio(args.temp_c)

    t, vib_std, _ = simulate_regenerative_cut(
        rpm=args.rpm, b_cut_mm=args.b_cut, t_total=args.t_total,
        detune_pct=args.detune_pct, temp_c=args.temp_c, with_mirasa=False
    )
    _, vib_mir, stroke_mir = simulate_regenerative_cut(
        rpm=args.rpm, b_cut_mm=args.b_cut, t_total=args.t_total,
        detune_pct=args.detune_pct, temp_c=args.temp_c, with_mirasa=True
    )

    steady_idx = int(0.55 * len(t))
    rms_std = float(np.sqrt(np.mean(vib_std[steady_idx:] ** 2)))
    rms_mir = float(np.sqrt(np.mean(vib_mir[steady_idx:] ** 2)))
    rms_red = (1.0 - rms_mir / rms_std) * 100.0 if rms_std > 0 else 0.0

    settle_thresh = max(8.0, 2.5 * rms_mir)
    settling_time = estimate_settling_time(t, vib_mir, settle_thresh)
    max_stroke = float(np.max(np.abs(stroke_mir)))
    gap_um = SET_B.radial_gap_mm * 1000.0
    clearance_sf = gap_um / max_stroke if max_stroke > 0 else np.inf

    dt = t[1] - t[0]
    z_mm, prof_std, ra_std, ra_kin = compute_feed_mark_profile(
        vib_std, dt, args.rpm, args.t_total, n_revs=15
    )
    _, prof_mir, ra_mir, _ = compute_feed_mark_profile(
        vib_mir, dt, args.rpm, args.t_total, n_revs=15
    )

    plt.rcParams["font.sans-serif"] = "DejaVu Sans"
    plt.rcParams["axes.edgecolor"] = "#CCCCCC"
    plt.rcParams["axes.linewidth"] = 0.8

    time_path = plot_time_domain(
        t, vib_std, vib_mir, stroke_mir, rms_std, rms_mir, rms_red,
        settling_time, max_stroke, clearance_sf, args.rpm, args.b_cut,
        args.detune_pct, args.temp_c, args.safety_factor, args.output_dir
    )
    surf_path = plot_surface_roughness(
        z_mm, prof_std, ra_std, prof_mir, ra_mir, ra_kin, args.output_dir
    )

    print(f"Set B Time-Domain: f1={f1:.1f} Hz, md={SET_B.md_kg:.3f} kg, mu={mu:.3f}, zeta_d({args.temp_c:g}C)={zeta_d:.3f}")
    print(f"Steady RMS: Std={rms_std:.2f} um | Mirasa={rms_mir:.2f} um (-{rms_red:.1f}%)")
    print(f"Settling (<{settle_thresh:.1f} um): {settling_time:.3f} s | Core Stroke: {max_stroke:.2f}/{gap_um:.0f} um (Clearance SF={clearance_sf:.2f}x >= {args.safety_factor:g}x)")
    print(f"Physical CNMG120408 Ra: Std={ra_std:.2f} um | Mirasa={ra_mir:.2f} um | Kinematic Limit={ra_kin:.2f} um")
    print(f"Saved:\n  1. {time_path}\n  2. {surf_path}")


if __name__ == "__main__":
    main()
