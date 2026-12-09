"""
Path 1: Frequency Response Function (FRF) & FFT Harmonic-Filtered Detection (Set B).

Outputs:
  1. path1_frf_comparison.png — 2-DOF FRF with turret compliance, Viton hysteresis,
     PDMS thermal drift (20-60 C), and SF = 1.5 rated compliance margin.
  2. path1_fft_reduction.png  — True FFT spectrum & spindle-harmonic comb-filtering
     demonstration (replacing the previous bar-chart placeholder).
"""

import argparse
import os
import numpy as np
import matplotlib.pyplot as plt

from savd_model import (
    SET_B,
    analyze_chatter_fft,
    compute_frf,
    pdms_viton_damping_ratio,
    primary_bar_dynamics,
    sims_optimal_tuning,
    simulate_regenerative_cut,
    viton_preload_curves,
)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Mirasa SAVD Set B FRF & FFT Harmonic-Filtering Simulation"
    )
    parser.add_argument("--rpm", type=float, default=750.0,
                        help="Spindle speed for FFT cutting spectrum [RPM] (default: 750.0)")
    parser.add_argument("--b-cut", type=float, default=0.22,
                        help="Depth of cut for FFT cutting simulation [mm] (default: 0.22)")
    parser.add_argument("--f-off", type=float, default=175.0,
                        help="Detuned fixed passive competitor frequency [Hz] (default: 175.0)")
    parser.add_argument("--safety-factor", type=float, default=SET_B.safety_factor,
                        help="Engineering safety factor (default: 1.5)")
    parser.add_argument("--output-dir", type=str,
                        default=os.path.dirname(os.path.abspath(__file__)),
                        help="Directory to save output plots")
    return parser.parse_args()


def plot_frf_comparison(freqs, H_undamped, H_fixed, H_mirasa_nom,
                        H_mirasa_low, H_mirasa_high, H_rated,
                        f1, fd_sims, output_dir):
    """Save 2-DOF FRF comparison including thermal/hysteresis envelope and SF margin."""
    peak_undamped = float(np.max(H_undamped))
    peak_fixed = float(np.max(H_fixed))
    peak_mirasa_worst = float(np.max(H_mirasa_high))
    peak_mirasa_nom = float(np.max(H_mirasa_nom))
    reduction_pct = (1.0 - peak_mirasa_worst / peak_undamped) * 100.0

    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=300)

    ax.plot(freqs, H_undamped, color="#D9534F", linestyle="--", linewidth=2.2,
            label=f"Standard Bar (No Damper, Turret-Compliant {f1:.0f} Hz | Peak: {peak_undamped:.2f} µm/N)")
    ax.plot(freqs, H_fixed, color="#F0AD4E", linestyle="-.", linewidth=2.2,
            label=f"Fixed Passive Competitor (Detuned @ 175 Hz | Peak: {peak_fixed:.2f} µm/N)")
    ax.fill_between(freqs, H_mirasa_low, H_mirasa_high, color="#005A9C", alpha=0.18,
                    label=f"Mirasa Envelope (±{SET_B.detune_tol_pct:g}% Viton Hysteresis & 20–60°C PDMS)")
    ax.plot(freqs, H_mirasa_nom, color="#005A9C", linestyle="-", linewidth=2.8,
            label=f"Mirasa Set B Sims-Tuned ({fd_sims:.1f} Hz @ 40°C | Nom: {peak_mirasa_nom:.2f}, Worst: {peak_mirasa_worst:.2f} µm/N)")
    ax.plot(freqs, H_rated, color="#2E7D32", linestyle=":", linewidth=2.0,
            label=f"Mirasa Rated Design Limit (SF = {SET_B.safety_factor:g}x Worst-Case: {np.max(H_rated):.2f} µm/N)")

    mirasa_at_f1 = float(np.interp(f1, freqs, H_mirasa_nom))
    ax.annotate(
        f"-{reduction_pct:.1f}% Worst-Case Peak\n(m_d = {SET_B.md_kg:.3f} kg, L/D = {SET_B.ld_ratio:g})",
        xy=(f1, mirasa_at_f1),
        xytext=(f1 + 26.0, peak_undamped * 0.62),
        arrowprops=dict(arrowstyle="->", color="#005A9C", lw=2.0),
        fontsize=10.5, fontweight="bold", color="#005A9C",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#EBF3FA", edgecolor="#005A9C"),
    )

    ax.set_title(
        f"Frequency Response Function (Set B): D={SET_B.bar_diameter_mm:.0f} mm, "
        f"L={SET_B.total_length_mm:.0f} mm (L/D={SET_B.ld_ratio:g}, Bore Ø{SET_B.bore_diameter_mm:.0f} mm)",
        fontsize=13, fontweight="bold", pad=14, color="#1A1A1A",
    )
    ax.set_xlabel("Excitation Frequency [Hz]", fontsize=12, fontweight="bold", color="#333333")
    ax.set_ylabel("Dynamic Tip Compliance |H(f)| [µm / N]", fontsize=12, fontweight="bold", color="#333333")
    ax.set_xlim(freqs[0], freqs[-1])
    ax.set_ylim(0, peak_undamped * 1.15)
    ax.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=8.8, loc="upper left")

    plt.tight_layout()
    out_path = os.path.join(output_dir, "path1_frf_comparison.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path


def plot_fft_harmonic_filtering(rpm, b_cut_mm, f1, fd_sims, output_dir):
    """
    Generate true FFT spectrum & spindle-harmonic comb-filtering diagnostic plot.
    Panel A: Uncontrolled chatter spectrum vs Mirasa SAVD suppressed spectrum.
    Panel B: Incipient chatter & Mirasa smart-sensor harmonic comb-filter logic.
    """
    dt = 5e-5
    t_full, vib_std, _ = simulate_regenerative_cut(
        rpm=rpm, b_cut_mm=b_cut_mm, t_total=0.80, dt=dt, with_mirasa=False
    )
    _, vib_mir, _ = simulate_regenerative_cut(
        rpm=rpm, b_cut_mm=b_cut_mm, t_total=0.80, dt=dt,
        detune_pct=SET_B.detune_tol_pct, temp_c=SET_B.temp_nom_c, with_mirasa=True
    )

    steady_start = int(0.25 * len(t_full))
    freqs, mag_std, fc_std, amp_std, naive_f_std, _, harm_freqs = analyze_chatter_fft(
        vib_std[steady_start:], dt, rpm
    )
    _, mag_mir, fc_mir, amp_mir, naive_f_mir, naive_amp_mir, _ = analyze_chatter_fft(
        vib_mir[steady_start:], dt, rpm
    )

    # Incipient onset slice (just above b_lim_std=0.094 mm) where 5x gearbox peak (62.5 Hz)
    # exceeds incipient chatter (~145 Hz) so naive argmax locks on the wrong line
    _, vib_onset, _ = simulate_regenerative_cut(
        rpm=rpm, b_cut_mm=0.108, t_total=0.22, dt=dt, v1_init=0.015, with_mirasa=False
    )
    onset_slice = slice(int(0.02 / dt), int(0.16 / dt))
    freqs_on, mag_on, fc_on, amp_on, naive_f_on, naive_amp_on, _ = analyze_chatter_fft(
        vib_onset[onset_slice], dt, rpm
    )

    # Compute exact M16x1.5 preload screw turn instruction for detected fc
    turns_grid = np.linspace(0.0, SET_B.max_turns, 400)
    f_curve, _, _, _ = viton_preload_curves(turns_grid)
    recommended_turns = float(np.interp(fd_sims, f_curve, turns_grid))

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 7.2), dpi=300, sharex=True)

    # Shade chatter band (100-220 Hz) and spindle comb notches on both panels
    for ax in (ax1, ax2):
        ax.axvspan(100.0, 220.0, color="#E8F5E9", alpha=0.45,
                   label="Chatter Search Band (100–220 Hz)" if ax is ax1 else None)
        for idx_h, fh in enumerate(harm_freqs):
            if fh <= 235.0:
                ax.axvspan(fh - 2.0, fh + 2.0, color="#F0AD4E", alpha=0.22,
                           label="Spindle Comb Notch (±2 Hz)" if (ax is ax1 and idx_h == 0) else None)

    # Panel 1: Steady-state FFT comparison (log scale)
    mask = (freqs >= 5.0) & (freqs <= 235.0)
    mag_std_plot = np.maximum(mag_std[mask], 1e-3)
    mag_mir_plot = np.maximum(mag_mir[mask], 1e-3)
    ax1.semilogy(freqs[mask], mag_std_plot, color="#D9534F", linewidth=1.8,
                 label=f"Standard Bar (Chatter fc={fc_std:.1f} Hz @ {amp_std:.1f} µm)")
    ax1.semilogy(freqs[mask], mag_mir_plot, color="#005A9C", linewidth=2.0,
                 label=f"Mirasa Tuned (Band Peak: {amp_mir:.2f} µm, -{(1 - amp_mir / amp_std) * 100:.1f}%)")
    ax1.scatter([fc_std], [amp_std], color="#B52B27", s=65, zorder=5)
    ax1.annotate(
        f"Chatter fc = {fc_std:.1f} Hz (> f1={f1:.0f} Hz)\nSuppressed to {amp_mir:.2f} µm (-{20 * np.log10(amp_std / max(amp_mir, 1e-6)):.1f} dB)",
        xy=(fc_std, amp_std), xytext=(164.0, 22.0),
        arrowprops=dict(arrowstyle="->", color="#B52B27", lw=1.8),
        fontsize=9.2, fontweight="bold", color="#B52B27",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#FDEDEC", edgecolor="#D9534F"),
    )
    ax1.set_title(
        f"True FFT Spectrum & Spindle-Harmonic Comb Filtering ({rpm:g} RPM = {rpm / 60:.1f} Hz, b = {b_cut_mm:g} mm)",
        fontsize=12.5, fontweight="bold", pad=12, color="#1A1A1A",
    )
    ax1.set_ylabel("FFT Magnitude [µm] (Log)", fontsize=11, fontweight="bold", color="#333333")
    ax1.set_ylim(0.05, max(amp_std * 18.0, 4000.0))
    ax1.grid(True, which="both", linestyle=":", alpha=0.55, color="#BBBBBB")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=8.3, loc="upper left", ncol=2)

    # Panel 2: Incipient chatter onset — naive argmax false-locks on 5x gearbox line vs Mirasa comb filter
    mask_on = (freqs_on >= 5.0) & (freqs_on <= 235.0)
    y_top_on = max(float(np.max(mag_on[mask_on])), 12.0) * 1.55
    ax2.plot(freqs_on[mask_on], mag_on[mask_on], color="#333333", linewidth=1.7,
             label="Incipient Chatter Onset Spectrum (b = 0.108 mm, t = 0.02–0.16 s)")
    ax2.scatter([naive_f_on], [naive_amp_on], color="#E67E22", marker="X", s=95, zorder=6,
                label=f"Naive argmax Traps on {naive_f_on:.1f} Hz Gearbox Harmonic ({naive_amp_on:.1f} µm)")
    ax2.scatter([fc_on], [amp_on], color="#2E7D32", s=80, zorder=6,
                label=f"Filtered Chatter Peak: {fc_on:.1f} Hz -> Guide: {recommended_turns:.2f} Turns ({fd_sims:.1f} Hz)")

    ax2.annotate(
        f"Naive argmax False Lock\n({naive_f_on:.1f} Hz = 5× Gearbox)",
        xy=(naive_f_on, naive_amp_on), xytext=(10.0, y_top_on * 0.62),
        arrowprops=dict(arrowstyle="->", color="#D35400", lw=1.6),
        fontsize=9.0, fontweight="bold", color="#D35400",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#FEF5E7", edgecolor="#E67E22"),
    )
    ax2.annotate(
        f"Comb Filter Isolates fc = {fc_on:.1f} Hz\nLCD Guide: M16×1.5 -> {recommended_turns:.2f} Turns",
        xy=(fc_on, amp_on), xytext=(fc_on + 15.0, y_top_on * 0.40),
        arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.8),
        fontsize=9.0, fontweight="bold", color="#1B5E20",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#E8F5E9", edgecolor="#2E7D32"),
    )
    ax2.set_xlabel("Frequency [Hz]", fontsize=11.5, fontweight="bold", color="#333333")
    ax2.set_ylabel("Onset FFT Amp [µm]", fontsize=11, fontweight="bold", color="#333333")
    ax2.set_xlim(5.0, 235.0)
    ax2.set_ylim(0, y_top_on)
    ax2.grid(True, linestyle=":", alpha=0.6, color="#BBBBBB")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=True, facecolor="white", edgecolor="#E0E0E0", fontsize=8.3, loc="upper right")

    plt.tight_layout()
    out_path = os.path.join(output_dir, "path1_fft_reduction.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    return out_path, fc_std, amp_std, amp_mir


def main():
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    f1, _, k1, c1, md_eff, mu = primary_bar_dynamics()
    fd_sims, fd_dh, _ = sims_optimal_tuning(f1, mu)

    freqs = np.linspace(50.0, 240.0, 3000)
    H_undamped = np.abs(compute_frf(freqs, SET_B.m1_modal_kg, k1, c1)) * 1e6
    H_fixed = np.abs(
        compute_frf(freqs, SET_B.m1_modal_kg, k1, c1, md_eff, args.f_off,
                    pdms_viton_damping_ratio(SET_B.temp_nom_c))
    ) * 1e6

    H_nom = np.abs(
        compute_frf(freqs, SET_B.m1_modal_kg, k1, c1, md_eff, fd_sims,
                    pdms_viton_damping_ratio(SET_B.temp_nom_c))
    ) * 1e6

    # Envelope over ±4% Viton hysteresis/preload tolerance & 20-60 C PDMS thermal shift
    h_stack = []
    for df in (-SET_B.detune_tol_pct / 100.0, 0.0, SET_B.detune_tol_pct / 100.0):
        for temp in (SET_B.temp_min_c, SET_B.temp_nom_c, SET_B.temp_max_c):
            h_case = np.abs(
                compute_frf(freqs, SET_B.m1_modal_kg, k1, c1, md_eff,
                            fd_sims * (1.0 + df), pdms_viton_damping_ratio(temp))
            ) * 1e6
            h_stack.append(h_case)
    h_arr = np.vstack(h_stack)
    H_low = np.min(h_arr, axis=0)
    H_high = np.max(h_arr, axis=0)
    H_rated = H_high * args.safety_factor

    plt.rcParams["font.sans-serif"] = "DejaVu Sans"
    plt.rcParams["axes.edgecolor"] = "#CCCCCC"
    plt.rcParams["axes.linewidth"] = 0.8

    frf_path = plot_frf_comparison(
        freqs, H_undamped, H_fixed, H_nom, H_low, H_high, H_rated,
        f1, fd_sims, args.output_dir
    )
    fft_path, fc_std, amp_std, amp_mir = plot_fft_harmonic_filtering(
        args.rpm, args.b_cut, f1, fd_sims, args.output_dir
    )

    print(f"Set B Modal: m1={SET_B.m1_modal_kg:.2f} kg, md={SET_B.md_kg:.3f} kg (md_eff={md_eff:.3f} kg, mu={mu:.3f})")
    print(f"Turret-Compliant f1={f1:.1f} Hz (ideal {SET_B.f1_ideal_hz:.1f} Hz), Sims fd={fd_sims:.2f} Hz (DH {fd_dh:.2f} Hz)")
    print(f"FRF Peaks [um/N]: Std={np.max(H_undamped):.2f} | Fixed={np.max(H_fixed):.2f} | Mirasa Nom={np.max(H_nom):.2f} | Worst={np.max(H_high):.2f} | Rated(SF={args.safety_factor:g})={np.max(H_rated):.2f}")
    print(f"FFT Chatter Peak ({fc_std:.1f} Hz): Std={amp_std:.2f} um -> Mirasa={amp_mir:.2f} um (-{(1 - amp_mir / amp_std) * 100:.1f}%)")
    print(f"Saved:\n  1. {frf_path}\n  2. {fft_path}")


if __name__ == "__main__":
    main()
