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
      this.problemStep = 0;
      this.problemLowerAlpha = 0;
    }

    onStep(slideId, stepNum, instant = false) {
      if (slideId === 'SLIDE-03') {
        this.problemStep = stepNum;
        if (instant) {
          this.problemLowerAlpha = stepNum >= 2 ? 1 : 0;
        }
      }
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
      } else if (slideId === 'SLIDE-03') {
        this.startProblemChatter();
      } else if (slideId === 'SLIDE-04') {
        this.mountFrfTuner();
      }
    }

    /* --------------------------------------------------------------------
     * SLIDE 01: Clean Smooth Horizon Sine Wave (Left -> Core -> Right, mirasa-mark match)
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

        // Left incoming pure smooth sine wave (Vermilion #D55E00, left-to-right)
        const leftStart = padX;
        const leftEnd = coreX - ringR - 16;
        ctx.save();
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4.6;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let x = leftStart; x <= leftEnd; x += 1) {
          const u = (x - leftStart) / Math.max(1, leftEnd - leftStart);
          const edgeTaper = 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, u * 3.0));
          const y = cy + edgeTaper * 58 * Math.sin(0.028 * x - t * 2.8);
          if (x === leftStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Right outgoing damped stable cut line (Mirasa Blue #005A9C, left-to-right)
        const outStart = coreX + ringR + 16;
        const outEnd = w - padX;
        ctx.save();
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = 5.0;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let x = outStart; x <= outEnd; x += 1) {
          const d = (x - outStart) / Math.max(1, outEnd - outStart);
          const residual = 10 * Math.exp(-4.5 * d) * Math.sin(0.028 * x - t * 2.8);
          const y = cy + residual;
          if (x === outStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Anti-phase 2-DOF core kinematics synchronized with sine phase
        const shellDy = 2.5 * Math.sin(t * 2.8);
        const coreDy = 8.5 * Math.sin(t * 2.8 + Math.PI);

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
     * SLIDE 02: Minimal 6-Row Presenter Roster (Name · Role · Topic)
     * -------------------------------------------------------------------- */
    toFaDigits(val) {
      const fa = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
      return String(val || '').replace(/[0-9]/g, (d) => fa[Number(d)]);
    }

    mountAgenda() {
      const list = document.getElementById('dynamic-agenda-grid');
      if (!list || this.agendaMounted) return;

      const rows = [
        {
          num: '۰۱',
          name: 'سینا شریفی',
          role: 'مدیرعامل (سرگروه)',
          part: 'آغاز، معرفی تیم و جمع‌بندی'
        },
        {
          num: '۰۲',
          name: 'ساقی اسدی',
          role: 'مدیر محصول',
          part: 'مسئله چتر و نارسایی رقبا'
        },
        {
          num: '۰۳',
          name: 'امیرعلی نویدی',
          role: 'مدیر فنی',
          part: 'معماری میراگر و راهنمای <span dir="ltr" class="en-term">FFT</span>'
        },
        {
          num: '۰۴',
          name: 'تهمینه ابویی',
          role: 'مدیر بازاریابی',
          part: 'مشتری هدف و اندازه بازار'
        },
        {
          num: '۰۵',
          name: 'آناهیتا کاکاوند',
          role: 'توسعه کسب‌وکار',
          part: 'رقبا، درآمد و بهای تمام‌شده'
        },
        {
          num: '۰۶',
          name: 'محمد بشارت',
          role: 'مدیر عملیات',
          part: 'بودجه و نقشه راه اجرا'
        }
      ];

      list.innerHTML = '';
      rows.forEach((r) => {
        const row = document.createElement('div');
        row.className = 'agenda-row step';

        row.innerHTML = `
          <span class="agenda-num">${r.num}</span>
          <span class="agenda-name">${r.name}</span>
          <span class="agenda-role">${r.role}</span>
          <span class="agenda-part">${r.part}</span>
        `;
        list.appendChild(row);
      });

      this.agendaMounted = true;
    }

    /* --------------------------------------------------------------------
     * SLIDE 03: Live 60fps Cantilever Chatter + Surface Waviness Schematic
     * -------------------------------------------------------------------- */
    startProblemChatter() {
      const canvas = document.getElementById('problem-chatter-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = 0;

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-03') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 946;
        const h = canvas.clientHeight || 680;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        // Smooth stage transition: Step 1 = upper elevation centered; Step 2+ = lower comparison fades in
        const lowerTarget = this.problemStep >= 2 ? 1 : 0;
        if (Math.abs(lowerTarget - this.problemLowerAlpha) < 0.005) {
          this.problemLowerAlpha = lowerTarget;
        } else {
          this.problemLowerAlpha += (lowerTarget - this.problemLowerAlpha) * 0.14;
        }
        const lowerAlpha = this.problemLowerAlpha;
        const upperShiftY = (1 - lowerAlpha) * 86;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // --- Upper Zone: Cantilever Bar (L/D = 8) vs Stepped Shaft ---
        ctx.save();
        ctx.translate(0, upperShiftY);
        const chuckX0 = 24;
        const barStart = 136;
        const barEnd = w * 0.675;
        const barLen = barEnd - barStart;
        const cyBar = 244;
        const barHalfH = 19;

        // Top dimension bracket ("بیرون‌زدگی ۶۴۰ میلی‌متر (نسبت ۸)")
        const dimY = 58;
        ctx.strokeStyle = '#43545F';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(barStart, dimY);
        ctx.lineTo(barEnd, dimY);
        ctx.moveTo(barStart, dimY - 10);
        ctx.lineTo(barStart, dimY + 10);
        ctx.moveTo(barEnd, dimY - 10);
        ctx.lineTo(barEnd, dimY + 10);
        ctx.stroke();

        ctx.save();
        ctx.direction = 'rtl';
        ctx.fillStyle = '#1C262D';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText('بیرون‌زدگی ۶۴۰ میلی‌متر (نسبت ۸)', (barStart + barEnd) / 2, dimY - 12);
        ctx.restore();

        // Stepped Heavy Shaft (right side — blocks steady rest)
        const shaftX1 = barEnd + 6;
        const shaftX2 = w * 0.82;
        const shaftX3 = w - 24;
        const cutY = cyBar - barHalfH - 18; // Cutting wall at y = 207
        const shaftCy = 152;
        const step1Top = shaftCy - (cutY - shaftCy); // Symmetric around shaftCy
        const step2Half = 82;

        ctx.save();
        ctx.fillStyle = '#F8FAFB';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(shaftX1, step1Top);
        ctx.lineTo(shaftX2, step1Top);
        ctx.lineTo(shaftX2, shaftCy - step2Half);
        ctx.lineTo(shaftX3, shaftCy - step2Half);
        ctx.lineTo(shaftX3, shaftCy + step2Half);
        ctx.lineTo(shaftX2, shaftCy + step2Half);
        ctx.lineTo(shaftX2, cutY);
        ctx.lineTo(shaftX1, cutY);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Subtle shaft centerline across cutting neck (stops before shoulder label)
        ctx.strokeStyle = '#B8C5CE';
        ctx.setLineDash([10, 6, 3, 6]);
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(shaftX1 - 12, shaftCy);
        ctx.lineTo(shaftX2 - 6, shaftCy);
        ctx.stroke();
        ctx.setLineDash([]);

        // Label inside large stepped shoulder
        ctx.direction = 'rtl';
        ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
        ctx.fillStyle = '#43545F';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText('شفت پله‌دار', (shaftX2 + shaftX3) / 2, shaftCy);
        ctx.restore();

        // Regeneratively cut wavy marks along Step 1 lower edge
        ctx.save();
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4;
        ctx.beginPath();
        for (let sx = shaftX1 + 2; sx <= shaftX2 - 4; sx += 2) {
          const wy = cutY + 4.5 * Math.sin(0.24 * sx - t * 6.5);
          if (sx === shaftX1 + 2) ctx.moveTo(sx, wy);
          else ctx.lineTo(sx, wy);
        }
        ctx.stroke();
        ctx.restore();

        // Turret / Chuck Clamp Block (left side)
        ctx.save();
        ctx.fillStyle = '#F2F6F9';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.rect(chuckX0, cyBar - 110, barStart - chuckX0, 220);
        ctx.fill();
        ctx.stroke();

        // Diagonal chuck hatching
        ctx.beginPath();
        ctx.rect(chuckX0, cyBar - 110, barStart - chuckX0, 220);
        ctx.clip();
        ctx.strokeStyle = '#CFD9E0';
        ctx.lineWidth = 2;
        for (let hx = chuckX0 - 220; hx < barStart + 220; hx += 20) {
          ctx.beginPath();
          ctx.moveTo(hx, cyBar - 110);
          ctx.lineTo(hx + 180, cyBar + 110);
          ctx.stroke();
        }
        ctx.restore();

        // Undeflected neutral axis
        ctx.save();
        ctx.strokeStyle = '#9AAAB5';
        ctx.setLineDash([7, 7]);
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(barStart, cyBar);
        ctx.lineTo(barEnd + 18, cyBar);
        ctx.stroke();
        ctx.restore();

        // Cantilever 1st bending mode deflection: phi(u) = 0.5 * (3u^2 - u^3)
        const tipDy = 17 * Math.sin(t * 4.8);
        const modeShape = (u) => 0.5 * (3 * u * u - u * u * u);

        const topPts = [];
        const botPts = [];
        const steps = 48;
        for (let i = 0; i <= steps; i += 1) {
          const u = i / steps;
          const x = barStart + u * barLen;
          const dy = tipDy * modeShape(u);
          topPts.push([x, cyBar - barHalfH + dy]);
          botPts.push([x, cyBar + barHalfH + dy]);
        }

        // Boring bar body
        ctx.save();
        ctx.fillStyle = '#FFFFFF';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 3.2;
        ctx.beginPath();
        topPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
        for (let i = botPts.length - 1; i >= 0; i -= 1) {
          ctx.lineTo(botPts[i][0], botPts[i][1]);
        }
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // Carbide Cutting Insert at bar tip (Vermilion #D55E00)
        const tipTopY = cyBar - barHalfH + tipDy;
        ctx.save();
        ctx.fillStyle = '#D55E00';
        ctx.beginPath();
        ctx.moveTo(barEnd - 16, tipTopY + 2);
        ctx.lineTo(barEnd + 12, tipTopY - 15);
        ctx.lineTo(barEnd + 4, tipTopY + 12);
        ctx.closePath();
        ctx.fill();

        // Vibration amplitude double arrow at tip
        const arrX = barEnd + 28;
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 2.8;
        ctx.beginPath();
        ctx.moveTo(arrX, cyBar - 30);
        ctx.lineTo(arrX, cyBar + 30);
        ctx.moveTo(arrX - 6, cyBar - 22);
        ctx.lineTo(arrX, cyBar - 30);
        ctx.lineTo(arrX + 6, cyBar - 22);
        ctx.moveTo(arrX - 6, cyBar + 22);
        ctx.lineTo(arrX, cyBar + 30);
        ctx.lineTo(arrX + 6, cyBar + 22);
        ctx.stroke();
        ctx.restore();
        ctx.restore(); // End upperShiftY transform

        // --- Lower Zone (Fades in cleanly at Step 2+) ---
        if (lowerAlpha > 0.005) {
          ctx.save();
          ctx.globalAlpha = lowerAlpha;
          ctx.translate(0, (1 - lowerAlpha) * 18);

          // Separator
          const sepY = 408;
          ctx.strokeStyle = '#E6ECF0';
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.moveTo(16, sepY);
          ctx.lineTo(w - 16, sepY);
          ctx.stroke();

          // Steady Cut (Right) vs Regenerative Chatter (Left)
          const boxY = 432;
          const boxH = h - boxY - 16;
          const gap = 26;
          const boxW = (w - 32 - gap) / 2;
          const leftBoxX = 16;
          const rightBoxX = leftBoxX + boxW + gap;

          // Right Box: Steady Cut (برش پایدار)
          ctx.save();
          ctx.fillStyle = '#FFFFFF';
          ctx.strokeStyle = '#DDE5EA';
          ctx.lineWidth = 1.6;
          ctx.strokeRect(rightBoxX, boxY, boxW, boxH);

          ctx.direction = 'rtl';
          ctx.fillStyle = '#005A9C';
          ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.fillText('برش پایدار', rightBoxX + boxW / 2, boxY + 20);

          const steadyY = boxY + boxH * 0.64;
          ctx.strokeStyle = '#005A9C';
          ctx.lineWidth = 4.8;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(rightBoxX + 34, steadyY);
          ctx.lineTo(rightBoxX + boxW - 34, steadyY);
          ctx.stroke();
          ctx.restore();

          // Left Box: Regenerative Chatter (چتر بازتولیدی)
          ctx.save();
          ctx.fillStyle = '#FFFFFF';
          ctx.strokeStyle = '#DDE5EA';
          ctx.lineWidth = 1.6;
          ctx.strokeRect(leftBoxX, boxY, boxW, boxH);

          ctx.direction = 'rtl';
          ctx.fillStyle = '#D55E00';
          ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.fillText('چتر بازتولیدی', leftBoxX + boxW / 2, boxY + 20);

          const wx0 = leftBoxX + 34;
          const wx1 = leftBoxX + boxW - 34;
          const waveCy = boxY + boxH * 0.64;
          const prevPts = [];
          const currPts = [];
          for (let wx = wx0; wx <= wx1; wx += 2) {
            const yp = waveCy - 12 + 22 * Math.sin(0.052 * wx - t * 3.8);
            const yc = waveCy + 12 + 22 * Math.sin(0.052 * wx - t * 3.8 + 1.45);
            prevPts.push([wx, yp]);
            currPts.push([wx, yc]);
          }

          // Shaded chip-thickness modulation band
          ctx.fillStyle = 'rgba(213, 94, 0, 0.13)';
          ctx.beginPath();
          prevPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
          for (let i = currPts.length - 1; i >= 0; i -= 1) {
            ctx.lineTo(currPts[i][0], currPts[i][1]);
          }
          ctx.closePath();
          ctx.fill();

          // Previous pass (dashed)
          ctx.strokeStyle = 'rgba(213, 94, 0, 0.45)';
          ctx.lineWidth = 3;
          ctx.setLineDash([8, 6]);
          ctx.beginPath();
          prevPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
          ctx.stroke();
          ctx.setLineDash([]);

          // Current pass (solid vermilion)
          ctx.strokeStyle = '#D55E00';
          ctx.lineWidth = 4.4;
          ctx.lineCap = 'round';
          ctx.beginPath();
          currPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
          ctx.stroke();
          ctx.restore();

          ctx.restore();
        }

        ctx.restore();
        t += 0.028;
        this.rafIds.push(requestAnimationFrame(draw));
      };

      this.rafIds.push(requestAnimationFrame(draw));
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
