/**
 * MIRASA (میراسا) — Dynamic Physics & Visual Coding Engine
 * 65" Screen @ 7m Legibility (>= 28-30px Canvas Ticks/Labels, Thick Strokes)
 * Zero idle CPU: animation loops start only when parent slide is active.
 */

(function () {
  'use strict';

  const SET_B = {
    m1: 4.85,
    f1Ideal: 154.9,
    clampRatio: 0.817,
    zeta1: 0.022,
    md: 2.986,
    phiD: 0.72,
    fMin: 130.0,
    fMax: 210.0,
    maxTurns: 4.0,
    stiffnessExp: 1.35,
    zetaViton: 0.08,
    zetaPdms25: 0.19,
    activationK: 1900.0,
    tempNomC: 40.0
  };

  function getSetBDynamics() {
    const f1 = SET_B.f1Ideal * Math.sqrt(SET_B.clampRatio);
    const w1 = 2 * Math.PI * f1;
    const k1 = SET_B.m1 * w1 * w1;
    const c1 = 2 * SET_B.zeta1 * SET_B.m1 * w1;
    const mdEff = SET_B.md * SET_B.phiD * SET_B.phiD;
    const mu = mdEff / SET_B.m1;
    const rSims = Math.sqrt((mu + 2 + Math.sqrt(2 * mu + mu * mu)) / (2 * (1 + mu) * (1 + mu)));
    const fdSims = f1 * rSims;
    const tK = SET_B.tempNomC + 273.15;
    const tRef = 25.0 + 273.15;
    const zetaNom = SET_B.zetaViton + SET_B.zetaPdms25 * Math.exp(SET_B.activationK * (1 / tK - 1 / tRef));
    return { f1, w1, k1, c1, mdEff, mu, fdSims, zetaNom };
  }

  function turnsToFreqHz(turns) {
    const u = Math.max(0, Math.min(1, turns / SET_B.maxTurns));
    const kMin = SET_B.md * Math.pow(2 * Math.PI * SET_B.fMin, 2);
    const kMax = SET_B.md * Math.pow(2 * Math.PI * SET_B.fMax, 2);
    const kd = kMin + (kMax - kMin) * Math.pow(u, SET_B.stiffnessExp);
    return Math.sqrt(kd / SET_B.md) / (2 * Math.PI);
  }

  function freqHzToTurns(fdHz) {
    const kMin = SET_B.md * Math.pow(2 * Math.PI * SET_B.fMin, 2);
    const kMax = SET_B.md * Math.pow(2 * Math.PI * SET_B.fMax, 2);
    const kd = SET_B.md * Math.pow(2 * Math.PI * fdHz, 2);
    const ratio = Math.max(0, Math.min(1, (kd - kMin) / (kMax - kMin)));
    return SET_B.maxTurns * Math.pow(ratio, 1 / SET_B.stiffnessExp);
  }

  function evalFrfMagUmPerN(freqHz, dyn, fdHz, zetaD, damped) {
    const w = 2 * Math.PI * freqHz;
    if (!damped) {
      const re = dyn.k1 - w * w * SET_B.m1;
      const im = w * dyn.c1;
      return 1e6 / Math.hypot(re, im);
    }
    const wd = 2 * Math.PI * fdHz;
    const kdEff = dyn.mdEff * wd * wd;
    const cdEff = 2 * zetaD * dyn.mdEff * wd;

    const z11r = -w * w * SET_B.m1 + (dyn.k1 + kdEff);
    const z11i = w * (dyn.c1 + cdEff);
    const z12r = -kdEff;
    const z12i = -w * cdEff;
    const z22r = -w * w * dyn.mdEff + kdEff;
    const z22i = w * cdEff;

    const p1r = z11r * z22r - z11i * z22i;
    const p1i = z11r * z22i + z11i * z22r;
    const p2r = z12r * z12r - z12i * z12i;
    const p2i = 2 * z12r * z12i;

    const dr = p1r - p2r;
    const di = p1i - p2i;
    return 1e6 * (Math.hypot(z22r, z22i) / Math.hypot(dr, di));
  }

  class VisualEngine {
    constructor() {
      this.rafIds = [];
      this.activeSlideId = null;
      this.agendaMounted = false;
      this.frfBound = false;
      this.currentTurns = freqHzToTurns(getSetBDynamics().fdSims);
      this.tweenRaf = null;
    }

    stopAnimations() {
      this.rafIds.forEach((id) => cancelAnimationFrame(id));
      this.rafIds = [];
      if (this.tweenRaf) {
        cancelAnimationFrame(this.tweenRaf);
        this.tweenRaf = null;
      }
    }

    activate(slideId) {
      this.stopAnimations();
      this.activeSlideId = slideId;

      if (slideId === 'SLIDE-01') {
        this.startCoverWave();
      } else if (slideId === 'SLIDE-02') {
        this.mountAgenda();
      } else if (slideId === 'SLIDE-04') {
        this.mountFrfTuner();
      }
    }

    /* --------------------------------------------------------------------
     * SLIDE 01: Clean Full-Width Horizon Damping Wave (RTL Right-to-Left)
     * -------------------------------------------------------------------- */
    startCoverWave() {
      const canvas = document.getElementById('cover-wave-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = 0;

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-01') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 1752;
        const h = canvas.clientHeight || 220;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const cy = h * 0.5;
        const coreX = w * 0.5;
        const padX = 48;
        const ringR = 58;

        // Subtle centerline axis
        ctx.strokeStyle = '#E6ECF0';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(padX, cy);
        ctx.lineTo(w - padX, cy);
        ctx.stroke();

        // Right incoming regenerative chatter wave (Vermilion #D55E00, right-to-left)
        const inStart = coreX + ringR + 16;
        const inEnd = w - padX;
        ctx.save();
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4.6;
        ctx.lineCap = 'round';
        ctx.beginPath();
        for (let x = inStart; x <= inEnd; x += 2) {
          const u = (x - inStart) / Math.max(1, inEnd - inStart);
          const edgeTaper = Math.sin(Math.PI * 0.5 * Math.min(1, (1 - u) * 3.5));
          const approachBoost = 0.55 + 0.45 * (1 - u);
          const env = edgeTaper * approachBoost;
          const y =
            cy +
            env *
              66 *
              (0.72 * Math.sin(0.036 * x + t * 4.2) + 0.28 * Math.sin(0.082 * x + t * 6.8));
          if (x === inStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Left outgoing damped stable cut wave (Mirasa Blue #005A9C, right-to-left)
        const outStart = padX;
        const outEnd = coreX - ringR - 16;
        ctx.save();
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = 5.0;
        ctx.lineCap = 'round';
        ctx.beginPath();
        for (let x = outStart; x <= outEnd; x += 2) {
          const d = (outEnd - x) / Math.max(1, outEnd - outStart);
          const residual = 12 * Math.exp(-4.2 * d) * Math.sin(0.032 * x + t * 3.6);
          const y = cy + residual;
          if (x === outStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Anti-phase 2-DOF core kinematics
        const shellDy = 3 * Math.sin(t * 3.8);
        const coreDy = 10 * Math.sin(t * 3.8 + Math.PI);

        // Outer steel bar ring (#1C262D)
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 6.5;
        ctx.beginPath();
        ctx.arc(coreX, cy + shellDy, ringR, 0, Math.PI * 2);
        ctx.stroke();

        // PDMS fluid gap halo
        ctx.strokeStyle = 'rgba(70, 139, 185, 0.24)';
        ctx.lineWidth = 10;
        ctx.beginPath();
        ctx.arc(coreX, cy + shellDy * 0.5, 44, 0, Math.PI * 2);
        ctx.stroke();

        // Tungsten absorber core (#D98A36) oscillating 180 deg out of phase
        ctx.fillStyle = '#D98A36';
        ctx.beginPath();
        ctx.arc(coreX, cy + coreDy, 26, 0, Math.PI * 2);
        ctx.fill();

        ctx.restore();
        t += 0.028;
        this.rafIds.push(requestAnimationFrame(draw));
      };

      this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 02: Dynamic Manifest-Driven 6-Member Agenda (Full Names + Parts)
     * -------------------------------------------------------------------- */
    toFaDigits(val) {
      const fa = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
      return String(val || '').replace(/[0-9]/g, (d) => fa[Number(d)]);
    }

    mountAgenda() {
      const grid = document.getElementById('dynamic-agenda-grid');
      if (!grid || this.agendaMounted || !Array.isArray(window.MIRASA_SLIDES)) return;

      const blocks = [
        {
          name: 'سینا شریفی',
          role: 'مدیرعامل (سرگروه)',
          part: 'آغاز، معرفی تیم و جمع‌بندی',
          window: '۰۰:۰۰ + ۱۶:۳۰',
          slideIds: ['SLIDE-01', 'SLIDE-02', 'SLIDE-11', 'SLIDE-12'],
          stepGroup: 0
        },
        {
          name: 'ساقی اسدی',
          role: 'مدیر محصول',
          part: 'مسئله چتر و نارسایی رقبا',
          window: '۰۱:۳۰–۰۴:۳۰',
          slideIds: ['SLIDE-03'],
          stepGroup: 0
        },
        {
          name: 'امیرعلی نویدی',
          role: 'مدیر فنی',
          part: 'معماری میراگر و راهنمای <span dir="ltr" class="en-term">FFT</span>',
          window: '۰۴:۳۰–۰۷:۳۰',
          slideIds: ['SLIDE-04'],
          stepGroup: 1
        },
        {
          name: 'تهمینه ابویی',
          role: 'مدیر بازاریابی',
          part: 'مشتری هدف و اندازه بازار',
          window: '۰۷:۳۰–۱۰:۳۰',
          slideIds: ['SLIDE-05', 'SLIDE-06'],
          stepGroup: 1
        },
        {
          name: 'آناهیتا کاکاوند',
          role: 'توسعه کسب‌وکار',
          part: 'مقایسه رقبا، درآمد و بهای تمام‌شده',
          window: '۱۰:۳۰–۱۳:۳۰',
          slideIds: ['SLIDE-07', 'SLIDE-08'],
          stepGroup: 2
        },
        {
          name: 'محمد بشارت',
          role: 'مدیر عملیات',
          part: 'بودجه <span dir="ltr" class="ltr-num">۴,۲۱۰.۹۹</span> م.ت و نقشه راه',
          window: '۱۳:۳۰–۱۶:۳۰',
          slideIds: ['SLIDE-09', 'SLIDE-10'],
          stepGroup: 2
        }
      ];

      grid.innerHTML = '';
      blocks.forEach((b) => {
        const linked = b.slideIds.map((id) => window.MIRASA_SLIDES.find((s) => s.id === id)).filter(Boolean);
        const allBuilt = linked.every((s) => s.status === 'built');
        const faNums = linked.map((s) => this.toFaDigits(s.num));
        const slideTag =
          faNums.length === 1
            ? `اسلاید ${faNums[0]}`
            : faNums.length === 2
              ? `اسلاید ${faNums[0]} و ${faNums[1]}`
              : `اسلاید ${faNums.join('، ')}`;

        const card = document.createElement('div');
        card.className = `agenda-card step ${allBuilt ? 'is-built' : ''}`;
        if (b.stepGroup === 0) card.dataset.stepInitial = 'true';

        card.innerHTML = `
          <div class="agenda-left">
            <div class="agenda-presenter">
              <span>${b.name}</span>
              <span class="agenda-role">${b.role}</span>
            </div>
            <div class="agenda-part">${b.part}</div>
          </div>
          <div class="agenda-right">
            <span class="agenda-window">${b.window}</span>
            <span class="agenda-slides-tag">${slideTag}</span>
          </div>
        `;
        grid.appendChild(card);
      });

      this.agendaMounted = true;
    }

    /* --------------------------------------------------------------------
     * SLIDE 04: Interactive 2-DOF SAVD FRF & M16x1.5 Preload Tuner
     * -------------------------------------------------------------------- */
    mountFrfTuner() {
      const canvas = document.getElementById('frf-tuner-canvas');
      const slider = document.getElementById('preload-slider');
      const optBtn = document.getElementById('btn-sims-opt');
      const controlsBox = document.getElementById('frf-sim-controls');
      if (!canvas) return;

      const dyn = getSetBDynamics();

      const updateAndDraw = () => {
        const turns = this.currentTurns;
        const fdHz = turnsToFreqHz(turns);
        this.drawFrfPlot(canvas, dyn, turns, fdHz);
      };

      if (!this.frfBound && slider && optBtn) {
        if (controlsBox) {
          controlsBox.addEventListener('click', (e) => e.stopPropagation());
          controlsBox.addEventListener('pointerdown', (e) => e.stopPropagation());
        }

        slider.value = this.currentTurns.toFixed(2);
        slider.addEventListener('input', (e) => {
          e.stopPropagation();
          if (this.tweenRaf) {
            cancelAnimationFrame(this.tweenRaf);
            this.tweenRaf = null;
          }
          this.currentTurns = parseFloat(slider.value);
          updateAndDraw();
        });

        optBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          const targetTurns = freqHzToTurns(dyn.fdSims);
          const startTurns = this.currentTurns;
          const t0 = performance.now();
          const dur = 480;

          const animateTween = (now) => {
            const p = Math.min(1, (now - t0) / dur);
            const ease = 1 - Math.pow(1 - p, 3);
            this.currentTurns = startTurns + (targetTurns - startTurns) * ease;
            slider.value = this.currentTurns.toFixed(2);
            updateAndDraw();
            if (p < 1) {
              this.tweenRaf = requestAnimationFrame(animateTween);
            } else {
              this.tweenRaf = null;
            }
          };
          this.tweenRaf = requestAnimationFrame(animateTween);
        });

        this.frfBound = true;
      }

      updateAndDraw();
    }

    drawFrfPlot(canvas, dyn, turns, fdHz) {
      const ctx = canvas.getContext('2d');
      const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      const w = canvas.clientWidth || 880;
      const h = canvas.clientHeight || 550;
      if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
        canvas.width = Math.round(w * dpr);
        canvas.height = Math.round(h * dpr);
      }

      const fMin = 80;
      const fMax = 240;
      const yMax = 6.8;
      const pad = { top: 38, right: 26, bottom: 82, left: 102 };
      const plotW = w - pad.left - pad.right;
      const plotH = h - pad.top - pad.bottom;

      const xOf = (f) => pad.left + ((f - fMin) / (fMax - fMin)) * plotW;
      const yOf = (val) => pad.top + plotH - (Math.min(yMax, val) / yMax) * plotH;

      let peakUnc = 0;
      let peakSavd = 0;
      let fPeakSavd = fdHz;
      const ptsUnc = [];
      const ptsSavd = [];

      for (let f = fMin; f <= fMax; f += 0.5) {
        const hu = evalFrfMagUmPerN(f, dyn, fdHz, dyn.zetaNom, false);
        const hs = evalFrfMagUmPerN(f, dyn, fdHz, dyn.zetaNom, true);
        if (hu > peakUnc) peakUnc = hu;
        if (hs > peakSavd) {
          peakSavd = hs;
          fPeakSavd = f;
        }
        ptsUnc.push([xOf(f), yOf(hu)]);
        ptsSavd.push([xOf(f), yOf(hs)]);
      }

      const redPct = (1 - peakSavd / peakUnc) * 100;

      const lblTurns = document.getElementById('val-turns');
      const lblFreq = document.getElementById('val-fd');
      const lblPeak = document.getElementById('val-peak');
      const lblRed = document.getElementById('val-red');
      if (lblTurns) lblTurns.textContent = `${turns.toFixed(2)} turns`;
      if (lblFreq) lblFreq.textContent = `${fdHz.toFixed(1)} Hz`;
      if (lblPeak) lblPeak.textContent = `${peakSavd.toFixed(2)} um/N`;
      if (lblRed) {
        lblRed.textContent = `-${redPct.toFixed(1)}%`;
        lblRed.className = redPct >= 72 ? 'mono c-green' : 'mono c-amber';
      }

      ctx.save();
      ctx.scale(dpr, dpr);
      ctx.direction = 'ltr';
      ctx.fillStyle = '#FFFFFF';
      ctx.fillRect(0, 0, w, h);

      // Clean grid
      ctx.strokeStyle = '#E6ECF0';
      ctx.lineWidth = 1.2;
      for (let yv = 1; yv <= 6; yv += 1) {
        const yy = yOf(yv);
        ctx.beginPath();
        ctx.moveTo(pad.left, yy);
        ctx.lineTo(pad.left + plotW, yy);
        ctx.stroke();
      }
      [100, 140, 180, 220].forEach((fv) => {
        const xx = xOf(fv);
        ctx.beginPath();
        ctx.moveTo(xx, pad.top);
        ctx.lineTo(xx, pad.top + plotH);
        ctx.stroke();
      });

      // Axes
      ctx.strokeStyle = '#1C262D';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.moveTo(pad.left, pad.top);
      ctx.lineTo(pad.left, pad.top + plotH);
      ctx.lineTo(pad.left + plotW, pad.top + plotH);
      ctx.stroke();

      // Axis Ticks (>= 28px crisp font for 65"@7m readability)
      ctx.fillStyle = '#43545F';
      ctx.font = '600 28px Inter, Arial, sans-serif';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      for (let yv = 0; yv <= 6; yv += 2) {
        ctx.fillText(String(yv), pad.left - 14, yOf(yv));
      }

      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      [80, 120, 160, 200, 240].forEach((fv) => {
        ctx.fillText(String(fv), xOf(fv), pad.top + plotH + 10);
      });

      ctx.fillStyle = '#1C262D';
      ctx.font = '700 30px Inter, Arial, sans-serif';
      ctx.fillText('Frequency f (Hz)', pad.left + plotW / 2, pad.top + plotH + 46);

      ctx.save();
      ctx.translate(18, pad.top + plotH / 2);
      ctx.rotate(-Math.PI / 2);
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.fillText('|H(f)| (um/N)', 0, 0);
      ctx.restore();

      // Vertical marker at tuned absorber frequency f_d
      ctx.save();
      ctx.strokeStyle = '#899BA6';
      ctx.setLineDash([5, 6]);
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(xOf(fdHz), pad.top);
      ctx.lineTo(xOf(fdHz), pad.top + plotH);
      ctx.stroke();
      ctx.restore();

      // Curve 1: Uncontrolled Bar (Dashed Vermilion #D55E00)
      ctx.save();
      ctx.strokeStyle = '#D55E00';
      ctx.lineWidth = 4.5;
      ctx.setLineDash([12, 8]);
      ctx.beginPath();
      ptsUnc.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      ctx.restore();

      // Curve 2: Mirasa SAVD Set B (Solid Engineering Blue #005A9C)
      ctx.save();
      ctx.strokeStyle = '#005A9C';
      ctx.lineWidth = 5.2;
      ctx.beginPath();
      ptsSavd.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      ctx.restore();

      // Peak dot on SAVD curve
      ctx.fillStyle = '#005A9C';
      ctx.beginPath();
      ctx.arc(xOf(fPeakSavd), yOf(peakSavd), 7.5, 0, Math.PI * 2);
      ctx.fill();

      // 2-Line Legend (>= 28px)
      const lx = pad.left + plotW - 14;
      ctx.textAlign = 'right';
      ctx.font = '700 28px Inter, Arial, sans-serif';
      ctx.fillStyle = '#D55E00';
      ctx.fillText(`-- Uncontrolled (${peakUnc.toFixed(2)} um/N)`, lx, pad.top + 14);
      ctx.fillStyle = '#005A9C';
      ctx.fillText(`— Mirasa SAVD (${peakSavd.toFixed(2)} um/N)`, lx, pad.top + 48);

      ctx.restore();
    }
  }

  window.MirasaVisuals = new VisualEngine();
})();
