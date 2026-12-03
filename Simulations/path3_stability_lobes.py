import argparse
import os
import numpy as np
import matplotlib.pyplot as plt


def parse_args():
    """Parse command-line arguments for realistic Stability Lobe & Tuning Curve analysis."""
    parser = argparse.ArgumentParser(
        description="Mirasa SAVD Stability Lobe Diagram (SLD) & Operator Preload Tuning Curve"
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
    parser.add_argument("--Kf", type=float, default=2000e6,
                        help="Specific cutting force coefficient [N/m^2] (default: 2000e6)")
    parser.add_argument("--detune-pct", type=float, default=3.0,
                        help="Realistic thermal/preload tuning tolerance [%%] (default: 3.0)")
    parser.add_argument("--safety-factor", type=float, default=1.5,
                        help="Engineering safety factor applied to b_lim (default: 1.5)")
    parser.add_argument("--rpm-min", type=float, default=300.0,
                        help="Minimum spindle speed [RPM] (default: 300.0)")
    parser.add_argument("--rpm-max", type=float, default=1200.0,
                        help="Maximum spindle speed [RPM] (default: 1200.0)")
    parser.add_argument("--f-min", type=float, default=130.0,
                        help="Minimum tunable absorber frequency [Hz] (default: 130.0)")
    parser.add_argument("--f-max", type=float, default=210.0,
                        help="Maximum tunable absorber frequency [Hz] (default: 210.0)")
    parser.add_argument("--screw-pitch", type=float, default=1.5,
                        help="Preload screw pitch [mm/turn] (default: 1.5 for M16x1.5)")
    parser.add_argument("--max-turns", type=float, default=4.0,
                        help="Maximum preload screw rotation [turns] (default: 4.0 -> 6 mm stroke)")
    parser.add_argument("--stiffness-exp", type=float, default=1.35,
                        help="Nonlinear Viton compression stiffening exponent (default: 1.35)")
    parser.add_argument("--lobes", type=int, default=15,
                        help="Number of regenerative lobes to evaluate (default: 15)")
    parser.add_argument("--output-dir", type=str,
                        default=os.path.dirname(os.path.abspath(__file__)),
                        help="Directory to save output plots")
    return parser.parse_args()


def den_hartog_tuning(w1, m1, md, detune_pct=0.0):
    """Compute Den Hartog optimal TMD parameters with optional detuning offset."""
    mu = md / m1
    f_opt_ratio = 1.0 / (1.0 + mu)
    zeta_opt = np.sqrt((3.0 * mu) / (8.0 * (1.0 + mu) ** 3))
    wd_opt = f_opt_ratio * w1 * (1.0 + detune_pct / 100.0)
    kd_opt = md * (wd_opt ** 2)
    cd_opt = 2.0 * zeta_opt * md * wd_opt
    return mu, zeta_opt, kd_opt, cd_opt


def compute_sld(freqs, m1, k1, c1, Kf, md=0.0, kd=0.0, cd=0.0,
                rpm_min=300.0, rpm_max=1200.0, n_rpm=1000, lobes=15):
    """
    Compute Stability Lobe Diagram (Spindle RPM vs Critical Depth of Cut b_lim in mm).
    Uses the real part of the oriented FRF: b_lim = -1 / (2 * Kf * Re[H(w)]).
    """
    omegas = 2.0 * np.pi * freqs
    if md <= 0.0:
        H = 1.0 / (-omegas ** 2 * m1 + 1j * omegas * c1 + k1)
    else:
        Z11 = -omegas ** 2 * m1 + 1j * omegas * (c1 + cd) + (k1 + kd)
        Z12 = -1j * omegas * cd - kd
        Z22 = -omegas ** 2 * md + 1j * omegas * cd + kd
        H = Z22 / (Z11 * Z22 - Z12 ** 2)

    Re_H = np.real(H)
    Im_H = np.imag(H)

    neg_idx = np.where(Re_H < -1e-12)[0]
    if len(neg_idx) == 0:
        raise ValueError("No negative real part found in FRF over the swept frequency range.")

    w_c = omegas[neg_idx]
    Re_c = Re_H[neg_idx]
    Im_c = Im_H[neg_idx]

    b_lim_mm = (-1.0 / (2.0 * Kf * Re_c)) * 1000.0
    psi = np.arctan2(Im_c, Re_c)
    epsilon = np.pi - 2.0 * psi

    rpm_grid = np.linspace(rpm_min, rpm_max, n_rpm)
    b_envelope = np.full_like(rpm_grid, np.inf)

    for k_lobe in range(lobes):
        T = (epsilon + 2.0 * np.pi * k_lobe) / w_c
        rpm_lobe = 60.0 / T

        sort_idx = np.argsort(rpm_lobe)
        b_interp = np.interp(rpm_grid, rpm_lobe[sort_idx], b_lim_mm[sort_idx],
                             left=np.inf, right=np.inf)
        b_envelope = np.minimum(b_envelope, b_interp)

    return rpm_grid, b_envelope


def plot_stability_lobes(rpm, b_undamped, b_competitor, b_mirasa_worst,
                         b_mirasa_safe, safety_factor, detune_pct, output_dir):
    """Generate and save the Stability Lobe Diagram (SLD) with rated safety limit."""
    min_b_undamped = np.min(b_undamped)
    min_b_competitor = np.min(b_competitor)
    min_b_mirasa_worst = np.min(b_mirasa_worst)
    min_b_mirasa_safe = np.min(b_mirasa_safe)
    safe_gain = min_b_mirasa_safe / min_b_undamped

    rpm_min, rpm_max = rpm[0], rpm[-1]
    rpm_mid = 0.5 * (rpm_min + rpm_max)
    finite_mirasa = b_mirasa_worst[np.isfinite(b_mirasa_worst)]
    y_max = min(np.max(finite_mirasa), min_b_mirasa_worst * 2.5) * 1.25

    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=300)

    ax.fill_between(rpm, 0, b_mirasa_safe, color='#2E7D32', alpha=0.12,
                    label=f'Mirasa Safe Operating Zone (SF = {safety_factor:g}x, ≥ {min_b_mirasa_safe:.2f} mm)')
    ax.plot(rpm, b_undamped, color='#D9534F', linestyle='--', linewidth=2.1,
            label=f'Standard Boring Bar (Limit: {min_b_undamped:.2f} mm)')
    ax.plot(rpm, b_competitor, color='#F0AD4E', linestyle='-.', linewidth=2.1,
            label=f'Fixed Passive Damper - Detuned (Limit: {min_b_competitor:.2f} mm)')
    ax.plot(rpm, b_mirasa_worst, color='#005A9C', linestyle=':', linewidth=2.2,
            label=f'Mirasa Worst-Case Boundary (±{detune_pct:g}% Detune, {min_b_mirasa_worst:.2f} mm)')
    ax.plot(rpm, b_mirasa_safe, color='#2E7D32', linestyle='-', linewidth=3.0,
            label=f'Mirasa Rated Design Limit (SF = {safety_factor:g}x: {min_b_mirasa_safe:.2f} mm)')

    ax.annotate(f'{safe_gain:.1f}x Deeper Safe Cuts\n(With {safety_factor:g}x Safety Factor)',
                xy=(rpm_mid, min_b_mirasa_safe),
                xytext=(rpm_mid + 0.08 * (rpm_max - rpm_min), min(min_b_mirasa_worst * 1.35, y_max * 0.68)),
                arrowprops=dict(arrowstyle='->', color='#2E7D32', lw=2),
                fontsize=10.5, fontweight='bold', color='#1B5E20',
                bbox=dict(boxstyle='round,pad=0.4', facecolor='#E8F5E9', edgecolor='#2E7D32'))

    ax.text(rpm_min + 0.16 * (rpm_max - rpm_min), y_max * 0.82,
            'UNSTABLE CHATTER ZONE\n(Tool Breakage & Ruined Surface)',
            fontsize=10.5, fontweight='bold', color='#B52B27', ha='center')

    ax.set_title('Stability Lobe Diagram (SLD): Allowable Depth of Cut with Safety Factor',
                 fontsize=13.5, fontweight='bold', pad=15, color='#1A1A1A')
    ax.set_xlabel('Spindle Speed [RPM]', fontsize=12, fontweight='bold', color='#333333')
    ax.set_ylabel('Critical Limiting Depth of Cut, b_lim [mm]', fontsize=12, fontweight='bold', color='#333333')
    ax.set_xlim(rpm_min, rpm_max)
    ax.set_ylim(0, y_max)
    ax.grid(True, linestyle=':', alpha=0.6, color='#BBBBBB')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(frameon=True, facecolor='white', edgecolor='#E0E0E0', fontsize=9.2, loc='upper right')

    plt.tight_layout()
    sld_path = os.path.join(output_dir, 'path3_stability_lobes.png')
    plt.savefig(sld_path, dpi=300)
    plt.close()
    return sld_path


def plot_operator_tuning_curve(f1, md, mu, f_min, f_max, screw_pitch,
                               max_turns, stiffness_exp, detune_pct, output_dir):
    """Generate and save the nonlinear Viton preload screw calibration curve."""
    turns = np.linspace(0.0, max_turns, 250)
    u = turns / max_turns
    max_stroke = max_turns * screw_pitch

    # Nonlinear progressive elastomer compression stiffening: k_d(u) = k_min + (k_max - k_min) * u^p
    k_min = md * ((2.0 * np.pi * f_min) ** 2)
    k_max = md * ((2.0 * np.pi * f_max) ** 2)
    kd_curve = k_min + (k_max - k_min) * (u ** stiffness_exp)
    kd_mn = kd_curve / 1e6
    f_curve = np.sqrt(kd_curve / md) / (2.0 * np.pi)

    tol = detune_pct / 100.0
    f_low = f_curve * (1.0 - tol)
    f_high = f_curve * (1.0 + tol)

    fig, ax1 = plt.subplots(figsize=(9.5, 5.2), dpi=300)

    color_freq = '#005A9C'
    ax1.fill_between(turns, f_low, f_high, color=color_freq, alpha=0.14,
                     label=f'±{detune_pct:g}% Calibration/Thermal Band')
    ax1.plot(turns, f_curve, color=color_freq, linewidth=3.0, label='Tuned Absorber Frequency [Hz]')
    ax1.set_xlabel(f'Rear Preload Screw Rotation [Turns]  (M16 × {screw_pitch:g}, Max {max_stroke:g} mm Stroke)',
                   fontsize=11.5, fontweight='bold', color='#333333')
    ax1.set_ylabel('Absorber Natural Frequency [Hz]', fontsize=11.5, fontweight='bold', color=color_freq)
    ax1.tick_params(axis='y', labelcolor=color_freq)
    ax1.set_xlim(0.0, max_turns)
    ax1.set_ylim(f_min - 10.0, f_max + 10.0)
    ax1.grid(True, linestyle=':', alpha=0.6, color='#BBBBBB')

    f_opt_target = f1 / (1.0 + mu)
    if f_min <= f_opt_target <= f_max:
        turn_opt = np.interp(f_opt_target, f_curve, turns)
        ax1.scatter([turn_opt], [f_opt_target], color='#D9534F', s=90, zorder=5)
        text_x = turn_opt + 0.14 * max_turns if turn_opt <= 0.5 * max_turns else turn_opt - 0.48 * max_turns
        text_y = f_opt_target - 0.15 * (f_max - f_min) if f_opt_target > f_min + 0.28 * (f_max - f_min) else f_opt_target + 0.14 * (f_max - f_min)
        ax1.annotate(f'Optimal Setting for {f1:g} Hz Bar:\nTurn Screw to {turn_opt:.2f} Turns ({f_opt_target:.1f} Hz)',
                     xy=(turn_opt, f_opt_target), xytext=(text_x, text_y),
                     arrowprops=dict(arrowstyle='->', color='#D9534F', lw=2),
                     fontsize=10.5, fontweight='bold', color='#B52B27',
                     bbox=dict(boxstyle='round,pad=0.35', facecolor='#FDEDEC', edgecolor='#D9534F'))

    ax2 = ax1.twinx()
    color_stiff = '#2E7D32'
    ax2.plot(turns, kd_mn, color=color_stiff, linestyle='--', linewidth=2.2, label='Viton Spring Stiffness k_d [MN/m]')
    ax2.set_ylabel('Viton Elastomer Stiffness, k_d [MN/m]', fontsize=11.5, fontweight='bold', color=color_stiff)
    ax2.tick_params(axis='y', labelcolor=color_stiff)
    ax2.set_ylim(kd_mn[0] * 0.85, kd_mn[-1] * 1.12)

    ax1.spines['top'].set_visible(False)
    ax2.spines['top'].set_visible(False)

    plt.title(f'Smart Sensor Guide: Nonlinear Preload Screw Calibration ({f_min:g}–{f_max:g} Hz)',
              fontsize=13.5, fontweight='bold', pad=15, color='#1A1A1A')

    plt.tight_layout()
    curve_path = os.path.join(output_dir, 'path3_operator_tuning_curve.png')
    plt.savefig(curve_path, dpi=300)
    plt.close()
    return curve_path


def main():
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    w1 = 2.0 * np.pi * args.f1
    k1 = args.m1 * (w1 ** 2)
    c1 = 2.0 * args.zeta1 * args.m1 * w1

    mu, zeta_opt, kd_opt, cd_opt = den_hartog_tuning(w1, args.m1, args.md, detune_pct=0.0)
    _, _, kd_low, cd_low = den_hartog_tuning(w1, args.m1, args.md, detune_pct=-args.detune_pct)
    _, _, kd_high, cd_high = den_hartog_tuning(w1, args.m1, args.md, detune_pct=args.detune_pct)

    wd_off = 2.0 * np.pi * args.f_off
    kd_off = args.md * (wd_off ** 2)
    cd_off = 2.0 * zeta_opt * args.md * wd_off

    sweep_min = max(10.0, min(110.0, 0.70 * min(args.f1, args.f_off)))
    sweep_max = max(250.0, 1.45 * max(args.f1, args.f_off))
    freqs_sweep = np.linspace(sweep_min, sweep_max, 4000)

    rpm, b_undamped = compute_sld(
        freqs_sweep, args.m1, k1, c1, args.Kf,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_competitor = compute_sld(
        freqs_sweep, args.m1, k1, c1, args.Kf, args.md, kd_off, cd_off,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_mirasa_nom = compute_sld(
        freqs_sweep, args.m1, k1, c1, args.Kf, args.md, kd_opt, cd_opt,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_mirasa_low = compute_sld(
        freqs_sweep, args.m1, k1, c1, args.Kf, args.md, kd_low, cd_low,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )
    _, b_mirasa_high = compute_sld(
        freqs_sweep, args.m1, k1, c1, args.Kf, args.md, kd_high, cd_high,
        rpm_min=args.rpm_min, rpm_max=args.rpm_max, lobes=args.lobes
    )

    # Worst-case boundary across ±detune_pct, then derated by safety_factor
    b_mirasa_worst = np.minimum(b_mirasa_nom, np.minimum(b_mirasa_low, b_mirasa_high))
    b_mirasa_safe = b_mirasa_worst / args.safety_factor

    min_b_undamped = np.min(b_undamped)
    min_b_competitor = np.min(b_competitor)
    min_b_mirasa_worst = np.min(b_mirasa_worst)
    min_b_mirasa_safe = np.min(b_mirasa_safe)
    safe_gain = min_b_mirasa_safe / min_b_undamped

    print(f"Mass Ratio (mu = md/m1):                        {mu:.3f} | Optimal zeta_opt: {zeta_opt:.3f}")
    print(f"Min Guaranteed DoC (Undamped):                  {min_b_undamped:.2f} mm")
    print(f"Min Guaranteed DoC (Fixed Competitor):          {min_b_competitor:.2f} mm")
    print(f"Min Guaranteed DoC (Mirasa ±{args.detune_pct:g}% Worst-Case):   {min_b_mirasa_worst:.2f} mm")
    print(f"Min Rated Safe DoC (Mirasa, SF={args.safety_factor:g}x):          {min_b_mirasa_safe:.2f} mm")
    print(f"Conservative Safe MRR Gain vs Standard Bar:     {safe_gain:.1f}x")

    plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
    plt.rcParams['axes.edgecolor'] = '#CCCCCC'
    plt.rcParams['axes.linewidth'] = 0.8

    sld_path = plot_stability_lobes(
        rpm, b_undamped, b_competitor, b_mirasa_worst,
        b_mirasa_safe, args.safety_factor, args.detune_pct, args.output_dir
    )
    curve_path = plot_operator_tuning_curve(
        args.f1, args.md, mu, args.f_min, args.f_max,
        args.screw_pitch, args.max_turns, args.stiffness_exp, args.detune_pct, args.output_dir
    )

    print(f"Saved charts successfully to:\n  1. {sld_path}\n  2. {curve_path}")


if __name__ == "__main__":
    main()
