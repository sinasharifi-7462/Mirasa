import argparse
import os
import numpy as np
import matplotlib.pyplot as plt


def parse_args():
    """Parse command-line arguments for realistic FRF simulation."""
    parser = argparse.ArgumentParser(
        description="Mirasa SAVD Frequency Response Function (FRF) & Peak Reduction Analysis"
    )
    parser.add_argument("--f1", type=float, default=170.0,
                        help="Primary boring bar natural frequency [Hz] (default: 170.0)")
    parser.add_argument("--m1", type=float, default=21.0,
                        help="Primary equivalent modal mass [kg] (default: 21.0 -> mu ≈ 0.12)")
    parser.add_argument("--zeta1", type=float, default=0.015,
                        help="Primary structural damping ratio (default: 0.015)")
    parser.add_argument("--md", type=float, default=2.5,
                        help="Tungsten absorber mass [kg] (default: 2.5)")
    parser.add_argument("--f-off", type=float, default=105.0,
                        help="Detuned fixed passive competitor frequency [Hz] (default: 105.0)")
    parser.add_argument("--detune-pct", type=float, default=3.0,
                        help="Realistic thermal/preload tuning tolerance [%%] (default: 3.0)")
    parser.add_argument("--safety-factor", type=float, default=1.5,
                        help="Engineering safety factor for rated compliance margin (default: 1.5)")
    parser.add_argument("--freq-min", type=float, default=None,
                        help="Minimum sweep frequency [Hz] (default: auto)")
    parser.add_argument("--freq-max", type=float, default=None,
                        help="Maximum sweep frequency [Hz] (default: auto)")
    parser.add_argument("--num-points", type=int, default=2000,
                        help="Number of frequency sweep points (default: 2000)")
    parser.add_argument("--bar-diameter", type=float, default=80.0,
                        help="Boring bar outer diameter [mm] for plot titles (default: 80.0)")
    parser.add_argument("--ld-ratio", type=float, default=8.0,
                        help="Boring bar overhang L/D ratio for plot titles (default: 8.0)")
    parser.add_argument("--output-dir", type=str,
                        default=os.path.dirname(os.path.abspath(__file__)),
                        help="Directory to save output plots")
    return parser.parse_args()


def den_hartog_tuning(w1, m1, md):
    """Compute Den Hartog optimal TMD parameters for a lightly damped primary system."""
    mu = md / m1
    f_opt_ratio = 1.0 / (1.0 + mu)
    zeta_opt = np.sqrt((3.0 * mu) / (8.0 * (1.0 + mu) ** 3))
    wd_opt = f_opt_ratio * w1
    kd_opt = md * (wd_opt ** 2)
    cd_opt = 2.0 * zeta_opt * md * wd_opt
    return mu, f_opt_ratio, zeta_opt, wd_opt, kd_opt, cd_opt


def compute_frf(omegas, m1, k1, c1, md=0.0, kd=0.0, cd=0.0):
    """Compute vectorized dynamic compliance |X1 / F1| in [um / N] for 1-DOF or 2-DOF TMD system."""
    if md <= 0.0:
        H11 = 1.0 / (-omegas ** 2 * m1 + 1j * omegas * c1 + k1)
    else:
        Z11 = -omegas ** 2 * m1 + 1j * omegas * (c1 + cd) + (k1 + kd)
        Z12 = -1j * omegas * cd - kd
        Z22 = -omegas ** 2 * md + 1j * omegas * cd + kd
        detZ = Z11 * Z22 - Z12 ** 2
        H11 = Z22 / detZ
    return np.abs(H11) * 1e6


def plot_frf_comparison(freqs, H_undamped, H_competitor, H_mirasa_nom,
                        H_mirasa_low, H_mirasa_high, f1, detune_pct,
                        bar_diameter, ld_ratio, output_dir):
    """Generate and save the FRF comparison plot with realistic tuning tolerance band."""
    peak_undamped = np.max(H_undamped)
    peak_competitor = np.max(H_competitor)
    peak_mirasa_worst = max(np.max(H_mirasa_nom), np.max(H_mirasa_low), np.max(H_mirasa_high))
    reduction_pct = (1.0 - peak_mirasa_worst / peak_undamped) * 100.0

    freq_min, freq_max = freqs[0], freqs[-1]
    mirasa_at_f1 = np.interp(f1, freqs, H_mirasa_nom)

    if f1 + 0.30 * (freq_max - freq_min) <= freq_max:
        text_x = f1 + 0.12 * (freq_max - freq_min)
    else:
        text_x = f1 - 0.35 * (freq_max - freq_min)

    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=300)

    ax.plot(freqs, H_undamped, color='#D9534F', linestyle='--', linewidth=2.2,
            label=f'Standard Boring Bar (Peak: {peak_undamped:.2f} µm/N)')
    ax.plot(freqs, H_competitor, color='#F0AD4E', linestyle='-.', linewidth=2.2,
            label=f'Fixed Passive Damper - Detuned (Peak: {peak_competitor:.2f} µm/N)')

    H_band_min = np.minimum(H_mirasa_nom, np.minimum(H_mirasa_low, H_mirasa_high))
    H_band_max = np.maximum(H_mirasa_nom, np.maximum(H_mirasa_low, H_mirasa_high))
    ax.fill_between(freqs, H_band_min, H_band_max, color='#005A9C', alpha=0.18,
                    label=f'Mirasa ±{detune_pct:g}% Thermal/Preload Tolerance')
    ax.plot(freqs, H_mirasa_nom, color='#005A9C', linestyle='-', linewidth=2.8,
            label=f'Mirasa Tunable Damper (Worst-Case Peak: {peak_mirasa_worst:.2f} µm/N)')

    ax.annotate(f'-{reduction_pct:.0f}% Peak Vibration\n(Incl. ±{detune_pct:g}% Tolerance)',
                xy=(f1, mirasa_at_f1), xytext=(text_x, peak_undamped * 0.62),
                arrowprops=dict(arrowstyle='->', color='#005A9C', lw=2),
                fontsize=10.5, fontweight='bold', color='#005A9C',
                bbox=dict(boxstyle='round,pad=0.4', facecolor='#EBF3FA', edgecolor='#005A9C'))

    ax.set_title(f'Frequency Response Function (FRF): {bar_diameter:.0f} mm Boring Bar (L/D = {ld_ratio:g})',
                 fontsize=14, fontweight='bold', pad=15, color='#1A1A1A')
    ax.set_xlabel('Excitation Frequency [Hz]', fontsize=12, fontweight='bold', color='#333333')
    ax.set_ylabel('Dynamic Compliance [µm / N]', fontsize=12, fontweight='bold', color='#333333')
    ax.set_xlim(freq_min, freq_max)
    ax.set_ylim(0, peak_undamped * 1.15)
    ax.grid(True, linestyle=':', alpha=0.6, color='#BBBBBB')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(frameon=True, facecolor='white', edgecolor='#E0E0E0', fontsize=9.8, loc='upper left')

    plt.tight_layout()
    frf_path = os.path.join(output_dir, 'path1_frf_comparison.png')
    plt.savefig(frf_path, dpi=300)
    plt.close()
    return frf_path


def plot_peak_bar_chart(peak_undamped, peak_competitor, peak_mirasa_worst,
                        safety_factor, output_dir):
    """Generate and save peak compliance bar summary with rated safety margin."""
    fig, ax = plt.subplots(figsize=(7.8, 5), dpi=300)

    peak_mirasa_rated = peak_mirasa_worst * safety_factor
    categories = [
        'Standard Bar\n(No Damper)',
        'Fixed Passive\n(Detuned Setup)',
        'Mirasa Tool\n(Worst-Case)',
        f'Mirasa Rated\n(SF = {safety_factor:g}x)'
    ]
    peaks = [peak_undamped, peak_competitor, peak_mirasa_worst, peak_mirasa_rated]
    colors = ['#D9534F', '#F0AD4E', '#005A9C', '#2E7D32']

    bars = ax.bar(categories, peaks, color=colors, width=0.52, edgecolor='none')
    label_offset = 0.025 * peak_undamped

    for bar, val in zip(bars, peaks):
        ax.text(bar.get_x() + bar.get_width() / 2, val + label_offset, f'{val:.2f} µm/N',
                ha='center', va='bottom', fontsize=10.5, fontweight='bold', color='#222222')

    ax.set_title('Maximum Tool-Tip Deflection Under Cutting Load (With Safety Margin)',
                 fontsize=12.5, fontweight='bold', pad=15, color='#1A1A1A')
    ax.set_ylabel('Peak Dynamic Compliance [µm / N]', fontsize=11, fontweight='bold', color='#333333')
    ax.set_ylim(0, max(peaks) * 1.22)
    ax.grid(axis='y', linestyle=':', alpha=0.6, color='#BBBBBB')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    bar_path = os.path.join(output_dir, 'path1_fft_reduction.png')
    plt.savefig(bar_path, dpi=300)
    plt.close()
    return bar_path


def main():
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    w1 = 2.0 * np.pi * args.f1
    k1 = args.m1 * (w1 ** 2)
    c1 = 2.0 * args.zeta1 * args.m1 * w1

    mu, f_opt_ratio, zeta_opt, wd_opt, kd_opt, cd_opt = den_hartog_tuning(w1, args.m1, args.md)

    # Realistic thermal/preload detuning bounds (±detune_pct)
    detune = args.detune_pct / 100.0
    wd_low = wd_opt * (1.0 - detune)
    wd_high = wd_opt * (1.0 + detune)
    kd_low, kd_high = args.md * (wd_low ** 2), args.md * (wd_high ** 2)
    cd_low = 2.0 * (zeta_opt * 0.90) * args.md * wd_low
    cd_high = 2.0 * (zeta_opt * 1.10) * args.md * wd_high

    # Off-Tuned Fixed Passive Competitor
    wd_off = 2.0 * np.pi * args.f_off
    kd_off = args.md * (wd_off ** 2)
    cd_off = 2.0 * zeta_opt * args.md * wd_off

    min_f = min(args.f1, args.f_off)
    max_f = max(args.f1, args.f_off)
    freq_min = args.freq_min if args.freq_min is not None else max(10.0, min(80.0, 0.70 * min_f))
    freq_max = args.freq_max if args.freq_max is not None else max(260.0, 1.45 * max_f)
    freqs = np.linspace(freq_min, freq_max, args.num_points)
    omegas = 2.0 * np.pi * freqs

    H_undamped = compute_frf(omegas, args.m1, k1, c1)
    H_competitor = compute_frf(omegas, args.m1, k1, c1, args.md, kd_off, cd_off)
    H_mirasa_nom = compute_frf(omegas, args.m1, k1, c1, args.md, kd_opt, cd_opt)
    H_mirasa_low = compute_frf(omegas, args.m1, k1, c1, args.md, kd_low, cd_low)
    H_mirasa_high = compute_frf(omegas, args.m1, k1, c1, args.md, kd_high, cd_high)

    peak_undamped = np.max(H_undamped)
    peak_competitor = np.max(H_competitor)
    peak_mirasa_nom = np.max(H_mirasa_nom)
    peak_mirasa_worst = max(peak_mirasa_nom, np.max(H_mirasa_low), np.max(H_mirasa_high))
    peak_mirasa_rated = peak_mirasa_worst * args.safety_factor
    reduction_pct = (1.0 - peak_mirasa_worst / peak_undamped) * 100.0

    print(f"Mass Ratio (mu = md/m1):                 {mu:.3f} | Optimal zeta_opt: {zeta_opt:.3f}")
    print(f"Peak Compliance (Undamped Bar):          {peak_undamped:.3f} um/N")
    print(f"Peak Compliance (Fixed Competitor):      {peak_competitor:.3f} um/N")
    print(f"Peak Compliance (Mirasa Nominal):        {peak_mirasa_nom:.3f} um/N")
    print(f"Peak Compliance (Mirasa ±{args.detune_pct:g}% Worst):    {peak_mirasa_worst:.3f} um/N")
    print(f"Peak Compliance (Mirasa Rated SF={args.safety_factor:g}x): {peak_mirasa_rated:.3f} um/N")
    print(f"Worst-Case Resonant Peak Suppression:    {reduction_pct:.1f}%")

    plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
    plt.rcParams['axes.edgecolor'] = '#CCCCCC'
    plt.rcParams['axes.linewidth'] = 0.8

    frf_path = plot_frf_comparison(
        freqs, H_undamped, H_competitor, H_mirasa_nom,
        H_mirasa_low, H_mirasa_high, args.f1, args.detune_pct,
        args.bar_diameter, args.ld_ratio, args.output_dir
    )
    bar_path = plot_peak_bar_chart(
        peak_undamped, peak_competitor, peak_mirasa_worst,
        args.safety_factor, args.output_dir
    )

    print(f"Saved charts successfully to:\n  1. {frf_path}\n  2. {bar_path}")


if __name__ == "__main__":
    main()
