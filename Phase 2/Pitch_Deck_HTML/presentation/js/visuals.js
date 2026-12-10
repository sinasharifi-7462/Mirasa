/**
 * MIRASA (میراسا) — Dynamic Physics & Visual Coding Engine
 * Zero idle CPU: animation loops start only when their parent slide is active.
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
    const f1 = SET_B.f1Ideal * Math.sqrt(SET_B.clampRatio); // ~140.01 Hz
    const w1 = 2 * Math.PI * f1;
    const k1 = SET_B.m1 * w1 * w1;
    const c1 = 2 * SET_B.zeta1 * SET_B.m1 * w1;
    const mdEff = SET_B.md * SET_B.phiD * SET_B.phiD;
    const mu = mdEff / SET_B.m1;
    const rSims = Math.sqrt((mu + 2 + Math.sqrt(2 * mu + mu * mu)) / (2 * (1 + mu) * (1 + mu)));
    const fdSims = f1 * rSims; // ~133.82 Hz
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

  // Exact complex 1-DOF / 2-DOF tip receptance magnitude |H(f)| in um/N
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

    // denom = z11 * z22 - z12^2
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
     * SLIDE 01: Live 60fps Mirasa Damping Wave (White-Mode Brand Physics)
     * -------------------------------------------------------------------- */
    startCoverWave() {
      const canvas = document.getElementById('cover-wave-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = 0;

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-01') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 740;
        const h = canvas.clientHeight || 480;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const cy = h * 0.5;
        const coreX = w * 0.56;
        const leftPad = 24;
        const rightPad = w - 24;
        const chamberR = 62;

        // Subtle baseline reference axis
        ctx.strokeStyle = '#E6ECEF';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(leftPad, cy);
        ctx.lineTo(rightPad, cy);
        ctx.stroke();

        // Incoming regenerative chatter wave (Vermilion #D55E00 -> decays toward core)
        ctx.save();
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4;
        ctx.lineCap = 'round';
        ctx.beginPath();
        const inEnd = coreX - chamberR - 10;
        for (let x = leftPad; x <= inEnd; x += 2) {
          const u = (x - leftPad) / Math.max(1, inEnd - leftPad);
          const env = (0.35 + 0.65 * Math.sin(Math.PI * Math.min(1, u * 1.1))) * Math.exp(-0.9 * u);
          const y =
            cy +
            env *
              74 *
              (0.75 * Math.sin(0.055 * x - t * 3.8) + 0.25 * Math.sin(0.115 * x - t * 6.2));
          if (x === leftPad) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Outgoing damped stable cut wave (Mirasa Blue #005A9C)
        ctx.save();
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = 4.2;
        ctx.lineCap = 'round';
        ctx.beginPath();
        const outStart = coreX + chamberR + 10;
        for (let x = outStart; x <= rightPad; x += 2) {
          const u = (x - outStart) / Math.max(1, rightPad - outStart);
          const residual = 10 * Math.exp(-3.2 * u) * Math.sin(0.045 * x - t * 3.2);
          const y = cy + residual;
          if (x === outStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Breathing outer PDMS viscous ring + oscillating tungsten absorber core
        const breath = 2.5 * Math.sin(t * 2.4);
        const coreDy = 7 * Math.sin(t * 3.8 + 1.1);

        // Outer steel/chamber ring (#202B32)
        ctx.strokeStyle = '#202B32';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.arc(coreX, cy, chamberR + breath * 0.4, 0, Math.PI * 2);
        ctx.stroke();

        // Subtle PDMS oil halo
        ctx.strokeStyle = 'rgba(70, 139, 185, 0.22)';
        ctx.lineWidth = 10;
        ctx.beginPath();
        ctx.arc(coreX, cy, chamberR - 14, 0, Math.PI * 2);
        ctx.stroke();

        // Tungsten core (#D98A36)
        ctx.fillStyle = '#D98A36';
        ctx.beginPath();
        ctx.arc(coreX, cy + coreDy, 30, 0, Math.PI * 2);
        ctx.fill();

        ctx.restore();
        t += 0.028;
        this.rafIds.push(requestAnimationFrame(draw));
      };

      this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 02: Dynamic Manifest-Driven 6-Member Agenda
     * -------------------------------------------------------------------- */
    mountAgenda() {
      const grid = document.getElementById('dynamic-agenda-grid');
      if (!grid || this.agendaMounted || !Array.isArray(window.MIRASA_SLIDES)) return;

      const blocks = [
        {
          topic: 'مسئله کارگاهی و نارسایی رقبا',
          owner: 'ساقی اسدی · CPO',
          window: '01:30–04:30',
          slideIds: ['SLIDE-03'],
          stepGroup: 0
        },
        {
          topic: 'راه‌حل Set B و راهنمای FFT',
          owner: 'امیرعلی نویدی · CTO',
          window: '04:30–07:30',
          slideIds: ['SLIDE-04'],
          stepGroup: 0
        },
        {
          topic: 'مشتری هدف و اندازه بازار',
          owner: 'تهمینه ابویی · CMO',
          window: '07:30–10:30',
          slideIds: ['SLIDE-05', 'SLIDE-06'],
          stepGroup: 1
        },
        {
          topic: 'رقبا، درآمد و بومی‌سازی',
          owner: 'آناهیتا کاکاوند · CBDO',
          window: '10:30–13:30',
          slideIds: ['SLIDE-07', 'SLIDE-08'],
          stepGroup: 1
        },
        {
          topic: 'سرمایه ۴,۲۱۰.۹۹ MT و نقشه راه',
          owner: 'محمد بشارت · COO',
          window: '13:30–16:30',
          slideIds: ['SLIDE-09', 'SLIDE-10'],
          stepGroup: 2
        },
        {
          topic: 'تیم بنیان‌گذار و جمع‌بندی',
          owner: 'سینا شریفی · CEO',
          window: '00:00 + 16:30',
          slideIds: ['SLIDE-01', 'SLIDE-11', 'SLIDE-12'],
          stepGroup: 2
        }
      ];

      grid.innerHTML = '';
      blocks.forEach((b) => {
        const linked = b.slideIds.map((id) => window.MIRASA_SLIDES.find((s) => s.id === id)).filter(Boolean);
        const allBuilt = linked.every((s) => s.status === 'built');
        const nums = linked.map((s) => s.num).join(', ');

        const card = document.createElement('div');
        card.className = `agenda-card step ${allBuilt ? 'is-built' : ''}`;
        if (b.stepGroup === 0) card.dataset.stepInitial = 'true';

        card.innerHTML = `
          <div class="agenda-left">
            <div class="agenda-topic">${b.topic}</div>
            <div class="agenda-owner">${b.owner}</div>
          </div>
          <div class="agenda-right">
            <span class="agenda-window">${b.window}</span>
            <span class="agenda-slides-tag">Slides ${nums}</span>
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
      const w = canvas.clientWidth || 860;
      const h = canvas.clientHeight || 540;
      if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
        canvas.width = Math.round(w * dpr);
        canvas.height = Math.round(h * dpr);
      }

      const fMin = 80;
      const fMax = 240;
      const yMax = 6.8;
      const pad = { top: 34, right: 26, bottom: 68, left: 82 };
      const plotW = w - pad.left - pad.right;
      const plotH = h - pad.top - pad.bottom;

      const xOf = (f) => pad.left + ((f - fMin) / (fMax - fMin)) * plotW;
      const yOf = (val) => pad.top + plotH - (Math.min(yMax, val) / yMax) * plotH;

      // Sample curves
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

      // Update live numeric readouts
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
      ctx.fillStyle = '#FFFFFF';
      ctx.fillRect(0, 0, w, h);

      // Subtle grid
      ctx.strokeStyle = '#E8EEF2';
      ctx.lineWidth = 1;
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
      ctx.strokeStyle = '#202B32';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(pad.left, pad.top);
      ctx.lineTo(pad.left, pad.top + plotH);
      ctx.lineTo(pad.left + plotW, pad.top + plotH);
      ctx.stroke();

      // Axis Ticks & Labels (>= 20px crisp legible font)
      ctx.fillStyle = '#475863';
      ctx.font = '600 20px Inter, Arial, sans-serif';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      for (let yv = 0; yv <= 6; yv += 2) {
        ctx.fillText(String(yv), pad.left - 12, yOf(yv));
      }

      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      [80, 120, 140, 180, 220].forEach((fv) => {
        ctx.fillText(String(fv), xOf(fv), pad.top + plotH + 10);
      });

      ctx.fillStyle = '#202B32';
      ctx.font = '700 21px Inter, Arial, sans-serif';
      ctx.fillText('Frequency f (Hz)', pad.left + plotW / 2, pad.top + plotH + 40);

      ctx.save();
      ctx.translate(22, pad.top + plotH / 2);
      ctx.rotate(-Math.PI / 2);
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.fillText('|H(f)| (um/N)', 0, 0);
      ctx.restore();

      // Vertical marker at tuned absorber frequency f_d
      ctx.save();
      ctx.strokeStyle = '#94A6B2';
      ctx.setLineDash([4, 5]);
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.moveTo(xOf(fdHz), pad.top);
      ctx.lineTo(xOf(fdHz), pad.top + plotH);
      ctx.stroke();
      ctx.restore();

      // Curve 1: Uncontrolled Bar (Dashed Vermilion #D55E00)
      ctx.save();
      ctx.strokeStyle = '#D55E00';
      ctx.lineWidth = 3.4;
      ctx.setLineDash([10, 7]);
      ctx.beginPath();
      ptsUnc.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      ctx.restore();

      // Curve 2: Mirasa SAVD Set B (Solid Engineering Blue #005A9C)
      ctx.save();
      ctx.strokeStyle = '#005A9C';
      ctx.lineWidth = 4;
      ctx.beginPath();
      ptsSavd.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      ctx.restore();

      // Peak dot on SAVD curve
      ctx.fillStyle = '#005A9C';
      ctx.beginPath();
      ctx.arc(xOf(fPeakSavd), yOf(peakSavd), 6, 0, Math.PI * 2);
      ctx.fill();

      // Minimalist 2-line legend (top-right inside plot)
      const lx = pad.left + plotW - 14;
      ctx.textAlign = 'right';
      ctx.font = '700 20px Inter, Arial, sans-serif';
      ctx.fillStyle = '#D55E00';
      ctx.fillText(`-- Uncontrolled (${peakUnc.toFixed(2)} um/N)`, lx, pad.top + 14);
      ctx.fillStyle = '#005A9C';
      ctx.fillText(`— Mirasa SAVD (${peakSavd.toFixed(2)} um/N)`, lx, pad.top + 42);

      ctx.restore();
    }
  }

  window.MirasaVisuals = new VisualEngine();
})();
