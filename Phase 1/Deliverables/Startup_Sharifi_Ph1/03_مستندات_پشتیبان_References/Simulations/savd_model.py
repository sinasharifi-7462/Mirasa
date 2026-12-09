"""
Shared physical model for Mirasa SAVD — Dimension Set B (960 mm Baseline).

Covers:
  - Frozen Set B geometry (D=80 mm, L=960 mm, L_oh=640 mm, L/D=8, Shank=320 mm,
    bore Ø48 mm / 16 mm wall, W-Ni-Fe Ø40x132 mm @ 18.0 g/cm^3 -> m_d=2.986 kg,
    121.35 mL 10,000 cSt PDMS, 0.75 mm radial gap via stepped bore/centering sleeve)
  - Euler-Bernoulli cantilever beam with realistic turret/clamping compliance
  - Structural damping (zeta1), Viton hysteresis/preload stroke (130-210 Hz),
    and temperature-dependent PDMS viscous damping
  - Sims (2007) chatter-optimal absorber tuning & Den Hartog comparison
  - 2-DOF FRF, N_lobes >= 50 SLD, RK4 regenerative chatter, FFT comb filter,
    and physical CNMG120408 feed-mark surface profile.
"""

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class SetBConfig:
    """Authoritative Set B geometric, material, and operating parameters."""
    bar_diameter_mm: float = 80.0
    total_length_mm: float = 960.0
    overhang_mm: float = 640.0
    shank_mm: float = 320.0
    ld_ratio: float = 8.0
    bore_diameter_mm: float = 48.0
    wall_thickness_mm: float = 16.0
    chamber_length_mm: float = 190.0
    pushrod_bore_mm: float = 12.0
    core_diameter_mm: float = 40.0
    core_length_mm: float = 132.0
    wha_density_kg_m3: float = 18000.0
    md_kg: float = 2.986
    pdms_volume_ml: float = 121.35
    pdms_visc_25c_cst: float = 10000.0
    radial_gap_mm: float = 0.75

    # Structural modal properties (Set B segmented overhang + turret compliance)
    m1_modal_kg: float = 4.85          # Effective tip modal mass [kg]
    phi_absorber: float = 0.72         # Cantilever mode shape at absorber centroid
    f1_ideal_hz: float = 154.9         # Ideal rigid-clamped Set B frequency [Hz]
    clamp_stiffness_ratio: float = 0.817  # Series turret compliance -> f1 ~ 140.0 Hz
    zeta1: float = 0.022               # Primary structural + turret joint damping

    # Preload screw & Viton/FKM elastomer tuning stroke
    f_min_hz: float = 130.0
    f_max_hz: float = 210.0
    screw_pitch_mm: float = 1.5        # M16 x 1.5
    max_turns: float = 4.0             # 6.0 mm total axial stroke
    stiffness_exp: float = 1.35        # Progressive hyperelastic stiffening exponent
    hysteresis_freq_pct: float = 3.5   # Loading vs unloading frequency half-band [%]
    detune_tol_pct: float = 4.0        # Combined hysteresis + shop calibration band [%]

    # Temperature-dependent PDMS + Viton damping
    temp_min_c: float = 20.0
    temp_nom_c: float = 40.0
    temp_max_c: float = 60.0
    zeta_viton_hyst: float = 0.080     # Elastomer hysteretic damping contribution
    zeta_pdms_25c: float = 0.190       # Squeeze-film viscous damping at 25 C (10,000 cSt)
    pdms_activation_k: float = 1900.0  # Arrhenius Ea/R for 10,000 cSt PDMS [K]

    # Machining, cutting insert (CNMG120408), and design safety factor
    Kf_pa: float = 1800e6              # Specific cutting force coeff (alloy steel) [N/m^2]
    insert_nose_radius_mm: float = 0.80  # CNMG120408 r_epsilon = 0.8 mm
    feed_mm_rev: float = 0.16          # Nominal feed per revolution [mm/rev]
    safety_factor: float = 1.5         # Mandatory SF >= 1.5 on SLD & radial wall gap


SET_B = SetBConfig()


def primary_bar_dynamics(cfg: SetBConfig = SET_B):
    """Compute realistic primary bar modal parameters including turret compliance."""
    f1 = cfg.f1_ideal_hz * np.sqrt(cfg.clamp_stiffness_ratio)
    w1 = 2.0 * np.pi * f1
    k1 = cfg.m1_modal_kg * (w1 ** 2)
    c1 = 2.0 * cfg.zeta1 * cfg.m1_modal_kg * w1
    md_eff = cfg.md_kg * (cfg.phi_absorber ** 2)
    mu = md_eff / cfg.m1_modal_kg
    return f1, w1, k1, c1, md_eff, mu


def pdms_viton_damping_ratio(temp_c: float, cfg: SetBConfig = SET_B) -> float:
    """
    Compute temperature-dependent absorber damping ratio combining
    Arrhenius PDMS viscosity scaling (10,000 cSt ref at 25 C) and Viton hysteresis.
    """
    t_kelvin = temp_c + 273.15
    t_ref_k = 25.0 + 273.15
    visc_ratio = np.exp(cfg.pdms_activation_k * (1.0 / t_kelvin - 1.0 / t_ref_k))
    return cfg.zeta_viton_hyst + cfg.zeta_pdms_25c * visc_ratio


def sims_optimal_tuning(f1: float, mu: float):
    """
    Compute Sims (2007) analytical chatter-optimal frequency and Den Hartog reference.
    Sims maximizes b_lim by minimizing -Re[G(w)] rather than |H(w)|.
    """
    r_sims = np.sqrt((mu + 2.0 + np.sqrt(2.0 * mu + mu ** 2)) / (2.0 * (1.0 + mu) ** 2))
    fd_sims = f1 * r_sims
    fd_den_hartog = f1 / (1.0 + mu)
    zeta_dh = np.sqrt((3.0 * mu) / (8.0 * (1.0 + mu) ** 3))
    return fd_sims, fd_den_hartog, zeta_dh


def viton_preload_curves(turns: np.ndarray, cfg: SetBConfig = SET_B):
    """
    Compute Viton/FKM stiffness and natural frequency across M16x1.5 preload stroke,
    explicitly modeling loading (tightening) vs unloading (loosening) hysteresis.
    """
    u = np.clip(turns / cfg.max_turns, 0.0, 1.0)
    k_min = cfg.md_kg * ((2.0 * np.pi * cfg.f_min_hz) ** 2)
    k_max = cfg.md_kg * ((2.0 * np.pi * cfg.f_max_hz) ** 2)

    kd_nom = k_min + (k_max - k_min) * (u ** cfg.stiffness_exp)
    f_nom = np.sqrt(kd_nom / cfg.md_kg) / (2.0 * np.pi)

    # Viscoelastic hysteresis envelope (vanishes smoothly at stroke endpoints u=0, u=1)
    hyst_shape = np.sin(np.pi * u) ** 0.7
    hyst_frac = (cfg.hysteresis_freq_pct / 100.0) * hyst_shape
    f_tighten = f_nom * (1.0 + 0.5 * hyst_frac)
    f_loosen = f_nom * (1.0 - 0.9 * hyst_frac)
    return f_nom, f_tighten, f_loosen, kd_nom


def compute_frf(freqs_hz: np.ndarray, m1: float, k1: float, c1: float,
                md_eff: float = 0.0, fd_hz: float = 0.0, zeta_d: float = 0.0):
    """Compute complex tip receptance H(w) = X1 / F1 [m/N] for 1-DOF or 2-DOF SAVD."""
    omegas = 2.0 * np.pi * freqs_hz
    if md_eff <= 0.0:
        return 1.0 / (-omegas ** 2 * m1 + 1j * omegas * c1 + k1)

    wd = 2.0 * np.pi * fd_hz
    kd_eff = md_eff * (wd ** 2)
    cd_eff = 2.0 * zeta_d * md_eff * wd
    z11 = -omegas ** 2 * m1 + 1j * omegas * (c1 + cd_eff) + (k1 + kd_eff)
    z12 = -1j * omegas * cd_eff - kd_eff
    z22 = -omegas ** 2 * md_eff + 1j * omegas * cd_eff + kd_eff
    return z22 / (z11 * z22 - z12 ** 2)


def compute_sld(freqs_sweep: np.ndarray, m1: float, k1: float, c1: float, Kf: float,
                md_eff: float = 0.0, fd_hz: float = 0.0, zeta_d: float = 0.0,
                rpm_min: float = 300.0, rpm_max: float = 1200.0,
                n_rpm: int = 1200, lobes: int = 80):
    """
    Compute Stability Lobe Diagram b_lim(RPM) [mm] with N_lobes >= 50 so 300-1,200 RPM
    has complete coverage with zero blank gaps.
    """
    if lobes < 50:
        raise ValueError("lobes must be >= 50 to avoid blank gaps in 300-1,200 RPM.")

    H = compute_frf(freqs_sweep, m1, k1, c1, md_eff, fd_hz, zeta_d)
    Re_H = np.real(H)
    Im_H = np.imag(H)

    neg_idx = np.where(Re_H < -1e-12)[0]
    if len(neg_idx) == 0:
        raise ValueError("No negative real part found in FRF over swept frequency range.")

    w_c = 2.0 * np.pi * freqs_sweep[neg_idx]
    Re_c = Re_H[neg_idx]
    Im_c = Im_H[neg_idx]

    b_lim_mm = (-1.0 / (2.0 * Kf * Re_c)) * 1000.0
    psi = np.arctan2(Im_c, Re_c)
    epsilon = np.pi - 2.0 * psi

    rpm_grid = np.linspace(rpm_min, rpm_max, n_rpm)
    b_envelope = np.full_like(rpm_grid, np.inf)

    for k_lobe in range(lobes):
        T_rev = (epsilon + 2.0 * np.pi * k_lobe) / w_c
        rpm_lobe = 60.0 / T_rev
        sort_idx = np.argsort(rpm_lobe)
        b_interp = np.interp(
            rpm_grid, rpm_lobe[sort_idx], b_lim_mm[sort_idx],
            left=np.inf, right=np.inf
        )
        b_envelope = np.minimum(b_envelope, b_interp)

    return rpm_grid, b_envelope


def simulate_regenerative_cut(rpm: float = 750.0, b_cut_mm: float = 0.22,
                              t_total: float = 1.0, dt: float = 5e-5,
                              detune_pct: float = 4.0, temp_c: float = 40.0,
                              noise_pct: float = 5.0, runout_um: float = 2.0,
                              v1_init: float = 0.12, seed: int = 42,
                              with_mirasa: bool = True, cfg: SetBConfig = SET_B):
    """
    RK4 2-DOF (or 1-DOF) regenerative boring cut simulation for Set B.
    Includes chip-thickness regenerative noise, spindle/gearbox harmonics,
    spindle runout, and 0.75 mm radial wall contact guard.
    """
    f1, w1, k1, c1, _, mu = primary_bar_dynamics(cfg)
    fd_sims, _, _ = sims_optimal_tuning(f1, mu)
    fd_actual = fd_sims * (1.0 + detune_pct / 100.0)
    zeta_d = pdms_viton_damping_ratio(temp_c, cfg)

    wd = 2.0 * np.pi * fd_actual
    kd = cfg.md_kg * (wd ** 2)
    cd = 2.0 * zeta_d * cfg.md_kg * wd

    b_cut_m = b_cut_mm * 1e-3
    h0_m = cfg.feed_mm_rev * 1e-3
    runout_m = runout_um * 1e-6
    radial_gap_m = cfg.radial_gap_mm * 1e-3
    tau = 60.0 / rpm

    n_steps = int(round(t_total / dt)) + 1
    delay_steps = int(round(tau / dt))
    t = np.linspace(0.0, t_total, n_steps)

    rng = np.random.default_rng(seed)
    f_nom = cfg.Kf_pa * b_cut_m * h0_m
    raw_noise = rng.normal(0.0, (noise_pct / 100.0) * f_nom, size=n_steps)
    chip_noise = np.convolve(raw_noise, np.ones(15) / 15.0, mode="same")

    omega_s = 2.0 * np.pi * (rpm / 60.0)
    # Realistic lathe spindle & gearbox forced harmonics (1x unbalance, 2x, 5x gear-mesh)
    f_spindle = (
        18.0 * np.sin(omega_s * t)
        + 26.0 * np.sin(2.0 * omega_s * t)
        + 44.0 * np.sin(5.0 * omega_s * t)
    )

    x1 = np.zeros(n_steps)
    v1 = np.zeros(n_steps)
    xd = np.zeros(n_steps)
    vd = np.zeros(n_steps)
    v1[0] = v1_init
    k_wall = 50.0 * k1
    phi_d = cfg.phi_absorber

    def derivatives(cx1, cv1, cxd, cvd, x1_del, idx, tc):
        h_inst = h0_m + runout_m * np.sin(omega_s * tc) - cx1 + x1_del
        if h_inst > 0.0:
            f_cut = max(cfg.Kf_pa * b_cut_m * h_inst + chip_noise[idx] + f_spindle[idx], 0.0)
        else:
            f_cut = max(f_spindle[idx], 0.0)

        if with_mirasa:
            rel_x = cxd - phi_d * cx1
            rel_v = cvd - phi_d * cv1
            f_abs = kd * rel_x + cd * rel_v
            if abs(rel_x) > radial_gap_m:
                f_abs += np.sign(rel_x) * k_wall * (abs(rel_x) - radial_gap_m)
            a1 = (f_cut - c1 * cv1 - k1 * cx1 + phi_d * f_abs) / cfg.m1_modal_kg
            ad = (-f_abs) / cfg.md_kg
        else:
            a1 = (f_cut - c1 * cv1 - k1 * cx1) / cfg.m1_modal_kg
            ad = 0.0
        return cv1, a1, cvd, ad

    for i in range(n_steps - 1):
        ti = i * dt
        xdl = x1[i - delay_steps] if i >= delay_steps else 0.0
        xdl_n = x1[i + 1 - delay_steps] if (i + 1) >= delay_steps else 0.0
        xdl_m = 0.5 * (xdl + xdl_n)

        k1_vec = derivatives(x1[i], v1[i], xd[i], vd[i], xdl, i, ti)
        k2_vec = derivatives(
            x1[i] + 0.5 * dt * k1_vec[0], v1[i] + 0.5 * dt * k1_vec[1],
            xd[i] + 0.5 * dt * k1_vec[2], vd[i] + 0.5 * dt * k1_vec[3],
            xdl_m, i, ti + 0.5 * dt
        )
        k3_vec = derivatives(
            x1[i] + 0.5 * dt * k2_vec[0], v1[i] + 0.5 * dt * k2_vec[1],
            xd[i] + 0.5 * dt * k2_vec[2], vd[i] + 0.5 * dt * k2_vec[3],
            xdl_m, i, ti + 0.5 * dt
        )
        k4_vec = derivatives(
            x1[i] + dt * k3_vec[0], v1[i] + dt * k3_vec[1],
            xd[i] + dt * k3_vec[2], vd[i] + dt * k3_vec[3],
            xdl_n, i + 1, ti + dt
        )

        x1[i + 1] = x1[i] + (dt / 6.0) * (k1_vec[0] + 2.0 * k2_vec[0] + 2.0 * k3_vec[0] + k4_vec[0])
        v1[i + 1] = v1[i] + (dt / 6.0) * (k1_vec[1] + 2.0 * k2_vec[1] + 2.0 * k3_vec[1] + k4_vec[1])
        xd[i + 1] = xd[i] + (dt / 6.0) * (k1_vec[2] + 2.0 * k2_vec[2] + 2.0 * k3_vec[2] + k4_vec[2])
        vd[i + 1] = vd[i] + (dt / 6.0) * (k1_vec[3] + 2.0 * k2_vec[3] + 2.0 * k3_vec[3] + k4_vec[3])

    x_eq_um = (f_nom / k1) * 1e6
    vib_um = x1 * 1e6 - x_eq_um
    rel_stroke_um = (xd - phi_d * x1) * 1e6 if with_mirasa else np.zeros(n_steps)
    return t, vib_um, rel_stroke_um


def analyze_chatter_fft(signal_um: np.ndarray, dt: float, rpm: float,
                        search_band=(100.0, 220.0), max_harmonic: int = 12,
                        notch_half_width_hz: float = 2.0):
    """
    Compute Hann-windowed FFT spectrum and apply spindle-harmonic comb filtering
    to isolate regenerative chatter fc from spindle/gearbox harmonics.
    """
    sig = signal_um - np.mean(signal_um)
    n = len(sig)
    n_fft = 4 * n
    win = np.hanning(n)
    freqs = np.fft.rfftfreq(n_fft, d=dt)
    mag = np.abs(np.fft.rfft(sig * win, n=n_fft)) * (2.0 / np.sum(win))

    f_spindle = rpm / 60.0
    harmonic_freqs = np.array([k * f_spindle for k in range(1, max_harmonic + 1)])

    comb_mask = np.ones_like(freqs, dtype=bool)
    for fh in harmonic_freqs:
        comb_mask &= np.abs(freqs - fh) > notch_half_width_hz

    band_mask = (freqs >= search_band[0]) & (freqs <= search_band[1]) & comb_mask
    if np.any(band_mask):
        idx_band = np.where(band_mask)[0]
        chatter_idx = idx_band[np.argmax(mag[idx_band])]
        fc_hz = freqs[chatter_idx]
        fc_amp_um = mag[chatter_idx]
    else:
        fc_hz, fc_amp_um = 0.0, 0.0

    # Naive global argmax (> 5 Hz) to illustrate false-lock risk on gearbox lines
    valid = freqs >= 5.0
    naive_idx = np.where(valid)[0][np.argmax(mag[valid])]
    return freqs, mag, fc_hz, fc_amp_um, freqs[naive_idx], mag[naive_idx], harmonic_freqs


def compute_feed_mark_profile(vib_um: np.ndarray, dt: float, rpm: float,
                              t_total: float, n_revs: int = 10,
                              cfg: SetBConfig = SET_B):
    """
    Compute physical turned bore surface profile from circular-arc insert geometry
    (CNMG120408: r_eps = 0.80 mm, f = 0.16 mm/rev) modulated by radial tool vibration.
    """
    r_eps_um = cfg.insert_nose_radius_mm * 1000.0
    f_um = cfg.feed_mm_rev * 1000.0
    tau = 60.0 / rpm
    n_samples = len(vib_um)

    # Scan across central n_revs - 2 feed pitches to exclude boundary edge truncation
    z_mm = np.linspace(cfg.feed_mm_rev, (n_revs - 2) * cfg.feed_mm_rev, 2400)
    z_um = z_mm * 1000.0
    profile_um = np.full_like(z_um, np.inf)

    for k in range(n_revs):
        t_pass = t_total - (n_revs - 1 - k) * tau
        idx = min(max(int(round(t_pass / dt)), 0), n_samples - 1)
        dz = z_um - k * f_um
        within_nose = np.abs(dz) <= r_eps_um
        arc = np.full_like(z_um, np.inf)
        arc[within_nose] = (
            r_eps_um - np.sqrt(r_eps_um ** 2 - dz[within_nose] ** 2)
        ) - vib_um[idx]
        profile_um = np.minimum(profile_um, arc)

    centered_um = profile_um - np.mean(profile_um)
    ra_um = float(np.mean(np.abs(centered_um)))
    ra_kinematic_um = (f_um ** 2) / (18.0 * np.sqrt(3.0) * r_eps_um)
    return z_mm, centered_um, ra_um, ra_kinematic_um
