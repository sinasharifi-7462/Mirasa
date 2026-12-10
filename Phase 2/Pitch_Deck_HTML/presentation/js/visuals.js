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
      this.solutionStep = 0;
    }

    onStep(slideId, stepNum, instant = false) {
      if (slideId === 'SLIDE-03') {
        this.problemStep = stepNum;
        if (instant) {
          this.problemLowerAlpha = stepNum >= 2 ? 1 : 0;
        }
      } else if (slideId === 'SLIDE-04') {
        this.solutionStep = stepNum;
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
        this.startSolutionCutaway();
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
     * SLIDE 03: Live 60fps 3D Isometric Chatter + Surface Waviness Canvas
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

        const lowerTarget = this.problemStep >= 2 ? 1 : 0;
        if (Math.abs(lowerTarget - this.problemLowerAlpha) < 0.005) {
          this.problemLowerAlpha = lowerTarget;
        } else {
          this.problemLowerAlpha += (lowerTarget - this.problemLowerAlpha) * 0.14;
        }
        const lowerAlpha = this.problemLowerAlpha;
        const upperShiftY = (1 - lowerAlpha) * 78;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // --- 3D Axonometric Projection (ex = bar axis right-down, ey = down, ez = depth back-left) ---
        const ox = 92;
        const oy = 252 + upperShiftY;
        const proj = (x, y, z) => [
          ox + x * 0.93 - z * 0.34,
          oy + x * 0.09 + y - z * 0.32
        ];

        // Silhouette angles perpendicular to ex=(0.93, 0.09)
        const thetaTop = Math.PI - 0.345;
        const thetaBot = -0.345;

        const draw3DCylinder = (x0, x1, cy, cz, r, gradColors, capColor, strokeW = 2.6, drawCap = true) => {
          const steps = 36;
          const pts0 = [];
          const pts1 = [];
          for (let i = 0; i <= steps; i += 1) {
            const th = thetaBot + (i / steps) * (thetaTop - thetaBot);
            const y = cy + r * Math.cos(th);
            const z = cz + r * Math.sin(th);
            pts0.push(proj(x0, y, z));
            pts1.push(proj(x1, y, z));
          }

          // Side body with cylindrical metallic shading
          const [gx0, gy0] = proj((x0 + x1) * 0.5, cy - r, cz + r * 0.25);
          const [gx1, gy1] = proj((x0 + x1) * 0.5, cy + r, cz - r * 0.25);
          const grad = ctx.createLinearGradient(gx0, gy0, gx1, gy1);
          grad.addColorStop(0, gradColors[0]);
          grad.addColorStop(0.35, gradColors[1]);
          grad.addColorStop(1, gradColors[2]);

          ctx.save();
          ctx.fillStyle = grad;
          ctx.strokeStyle = '#1C262D';
          ctx.lineWidth = strokeW;
          ctx.lineJoin = 'round';
          ctx.beginPath();
          pts0.forEach(([sx, sy], i) => (i === 0 ? ctx.moveTo(sx, sy) : ctx.lineTo(sx, sy)));
          for (let i = pts1.length - 1; i >= 0; i -= 1) {
            ctx.lineTo(pts1[i][0], pts1[i][1]);
          }
          ctx.closePath();
          ctx.fill();
          ctx.stroke();

          // Visible right-end circular cap at x1 (omitted when plugging into a larger step)
          if (drawCap) {
            ctx.fillStyle = capColor;
            ctx.beginPath();
            for (let i = 0; i <= 40; i += 1) {
              const th = (i / 40) * Math.PI * 2;
              const [cx, cy2] = proj(x1, cy + r * Math.cos(th), cz + r * Math.sin(th));
              if (i === 0) ctx.moveTo(cx, cy2);
              else ctx.lineTo(cx, cy2);
            }
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
          }
          ctx.restore();
        };

        // Key 3D dimensions
        const chuckX0 = 0;
        const chuckX1 = 74;
        const barLen = 472; // overhang from x=74 to x=546
        const barEnd = chuckX1 + barLen;
        const tipDx = 15 * Math.sin((t + 0.4) * 4.8);
        const curEnd = barEnd + tipDx;

        // 1. Stepped Heavy 3D Shaft (neck first w/o cap, then shoulder on top for genuine 3D step)
        const shCy = -84;
        const shCz = 20;
        const rNeck = 52;
        const rShoulder = 82;
        const neckX0 = barEnd - 54;
        const neckX1 = barEnd + 96;
        const shX1 = barEnd + 224;

        // Front machined neck (ends cleanly into shoulder step)
        draw3DCylinder(neckX0, neckX1, shCy, shCz, rNeck, ['#E8EFF4', '#FFFFFF', '#C6D3DD'], '#EDF2F6', 2.6, false);

        // Rotating 3D helical chatter ridges wrapped across visible neck flank
        ctx.save();
        ctx.lineCap = 'round';
        const spin = t * 2.2;
        for (let k = 0; k < 6; k += 1) {
          const baseTh = -0.3 + ((k * 0.44 + spin * 0.35) % 2.55);
          if (baseTh < -0.25 || baseTh > 2.35) continue;
          const edgeFade = Math.min(1, Math.min(baseTh + 0.28, 2.42 - baseTh) * 2.0);
          ctx.strokeStyle = `rgba(213, 94, 0, ${0.95 * edgeFade})`;
          ctx.lineWidth = 3.2;
          ctx.beginPath();
          let started = false;
          for (let sx = neckX0 + 6; sx <= neckX1 - 18; sx += 4) {
            const th = baseTh + 0.14 * Math.sin(0.24 * sx - t * 6.0);
            const y = shCy + (rNeck + 0.8) * Math.cos(th);
            const z = shCz + (rNeck + 0.8) * Math.sin(th);
            const [px, py] = proj(sx, y, z);
            if (!started) {
              ctx.moveTo(px, py);
              started = true;
            } else {
              ctx.lineTo(px, py);
            }
          }
          ctx.stroke();
        }
        ctx.restore();

        // Back large forged shoulder (occludes neck intersection naturally)
        draw3DCylinder(neckX1, shX1, shCy, shCz, rShoulder, ['#E2EAF0', '#FFFFFF', '#BCCAD5'], '#EAF0F5', 2.6, true);

        // Crisp chamfer ring + label inside stepped shoulder end face
        ctx.save();
        ctx.strokeStyle = '#9BAAB5';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        for (let i = 0; i <= 36; i += 1) {
          const th = (i / 36) * Math.PI * 2;
          const [cx, cy2] = proj(shX1, shCy + 14 * Math.cos(th), shCz + 14 * Math.sin(th));
          if (i === 0) ctx.moveTo(cx, cy2);
          else ctx.lineTo(cx, cy2);
        }
        ctx.stroke();

        const [lblX, lblY] = proj((neckX1 + shX1) * 0.5, shCy - rShoulder - 18, shCz + 10);
        ctx.direction = 'rtl';
        ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
        ctx.fillStyle = '#43545F';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText('شفت پله‌دار', lblX, lblY);
        ctx.restore();

        // 2. Left 3D Lathe Chuck (3-jaw stepped cylinder)
        draw3DCylinder(chuckX0, chuckX1, 0, 0, 74, ['#DCE5EC', '#F4F7FA', '#BAC8D3'], '#E7EEF3', 2.8);

        // 3 chuck jaws gripping bar center on front chuck face
        [0.45, 2.55, 4.65].forEach((ang) => {
          const [jx0, jy0] = proj(chuckX1, 22 * Math.cos(ang), 22 * Math.sin(ang));
          const [jx1, jy1] = proj(chuckX1, 64 * Math.cos(ang), 64 * Math.sin(ang));
          const nx = -Math.sin(ang) * 8;
          const ny = Math.cos(ang) * 8;
          ctx.save();
          ctx.fillStyle = '#B8C6D1';
          ctx.strokeStyle = '#1C262D';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(jx0 - nx, jy0 - ny);
          ctx.lineTo(jx1 - nx, jy1 - ny);
          ctx.lineTo(jx1 + nx, jy1 + ny);
          ctx.lineTo(jx0 + nx, jy0 + ny);
          ctx.closePath();
          ctx.fill();
          ctx.stroke();
          ctx.restore();
        });

        // 3. 3D Cylindrical Boring Bar (vibrating axially parallel to ex)
        draw3DCylinder(chuckX1, curEnd, 0, 0, 18, ['#D2DEE7', '#FFFFFF', '#AEBFCC'], '#E4ECF2', 2.8);

        // Equilibrium reference ring on bar near tip
        ctx.save();
        ctx.strokeStyle = '#9AAAB5';
        ctx.setLineDash([4, 4]);
        ctx.lineWidth = 2;
        ctx.beginPath();
        for (let i = 0; i <= 20; i += 1) {
          const th = thetaBot + (i / 20) * (thetaTop - thetaBot);
          const [rx, ry] = proj(barEnd, 20 * Math.cos(th), 20 * Math.sin(th));
          if (i === 0) ctx.moveTo(rx, ry);
          else ctx.lineTo(rx, ry);
        }
        ctx.stroke();
        ctx.restore();

        // 4. 3D Carbide Insert Tip (#D55E00) moving axially with bar tip
        ctx.save();
        const insA = proj(curEnd - 18, -16, -2);
        const insB = proj(curEnd + 8, -34, -2);
        const insC = proj(curEnd + 4, -8, -10);
        const insD = proj(curEnd - 10, -24, 12);
        ctx.fillStyle = '#D55E00';
        ctx.strokeStyle = '#8F3C00';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(insA[0], insA[1]);
        ctx.lineTo(insB[0], insB[1]);
        ctx.lineTo(insC[0], insC[1]);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = '#E8741E';
        ctx.beginPath();
        ctx.moveTo(insA[0], insA[1]);
        ctx.lineTo(insB[0], insB[1]);
        ctx.lineTo(insD[0], insD[1]);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // 5. Horizontal 3D Vibration Arrow parallel to bar axis (ex)
        ctx.save();
        const [aLx, aLy] = proj(barEnd - 48, 44, -8);
        const [aRx, aRy] = proj(barEnd + 48, 44, -8);
        const ux = (aRx - aLx) / Math.hypot(aRx - aLx, aRy - aLy);
        const uy = (aRy - aLy) / Math.hypot(aRx - aLx, aRy - aLy);
        const px = -uy;
        const py = ux;

        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 3;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(aLx, aLy);
        ctx.lineTo(aRx, aRy);
        ctx.moveTo(aLx + ux * 11 + px * 6, aLy + uy * 11 + py * 6);
        ctx.lineTo(aLx, aLy);
        ctx.lineTo(aLx + ux * 11 - px * 6, aLy + uy * 11 - py * 6);
        ctx.moveTo(aRx - ux * 11 + px * 6, aRy - uy * 11 + py * 6);
        ctx.lineTo(aRx, aRy);
        ctx.lineTo(aRx - ux * 11 - px * 6, aRy - uy * 11 - py * 6);
        ctx.stroke();
        ctx.restore();

        // 6. Top Overhang Dimension Line parallel to bar axis ("بیرون‌زدگی ۶۴۰ میلی‌متر (نسبت ۸)")
        ctx.save();
        const [dLx, dLy] = proj(chuckX1, -186, 12);
        const [dRx, dRy] = proj(barEnd, -186, 12);
        ctx.strokeStyle = '#43545F';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(dLx, dLy);
        ctx.lineTo(dRx, dRy);
        ctx.moveTo(dLx, dLy - 9);
        ctx.lineTo(dLx, dLy + 9);
        ctx.moveTo(dRx, dRy - 9);
        ctx.lineTo(dRx, dRy + 9);
        ctx.stroke();

        ctx.direction = 'rtl';
        ctx.fillStyle = '#1C262D';
        ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText('بیرون‌زدگی ۶۴۰ میلی‌متر (نسبت ۸)', (dLx + dRx) * 0.5, Math.min(dLy, dRy) - 10);
        ctx.restore();

        // --- Lower Zone (Fades in cleanly at Step 2+ with 3D Curved Surface Ribbons) ---
        if (lowerAlpha > 0.005) {
          ctx.save();
          ctx.globalAlpha = lowerAlpha;
          ctx.translate(0, (1 - lowerAlpha) * 18);

          const sepY = 412;
          ctx.strokeStyle = '#E6ECF0';
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.moveTo(16, sepY);
          ctx.lineTo(w - 16, sepY);
          ctx.stroke();

          const boxY = 434;
          const boxH = h - boxY - 14;
          const gap = 26;
          const boxW = (w - 32 - gap) / 2;
          const leftBoxX = 16;
          const rightBoxX = leftBoxX + boxW + gap;

          const draw3DSurfacePatch = (bx, isChatter) => {
            ctx.save();
            ctx.fillStyle = '#FFFFFF';
            ctx.strokeStyle = '#DDE5EA';
            ctx.lineWidth = 1.6;
            ctx.strokeRect(bx, boxY, boxW, boxH);

            ctx.direction = 'rtl';
            ctx.fillStyle = isChatter ? '#D55E00' : '#005A9C';
            ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'top';
            ctx.fillText(isChatter ? 'چتر بازتولیدی' : 'برش پایدار', bx + boxW / 2, boxY + 16);

            // 3D isometric curved workpiece surface patch
            const pOx = bx + 54;
            const pOy = boxY + boxH * 0.72;
            const patchPt = (u, v, ripple = 0) => [
              pOx + u * 276 + v * 72,
              pOy + u * 16 - v * 46 - ripple
            ];

            const uSteps = 44;
            const vSlices = 7;
            const rows = [];
            for (let vi = 0; vi <= vSlices; vi += 1) {
              const v = vi / vSlices;
              const row = [];
              for (let ui = 0; ui <= uSteps; ui += 1) {
                const u = ui / uSteps;
                const rip = isChatter
                  ? 11 * Math.sin(u * Math.PI * 6 - t * 3.6 + v * 1.6)
                  : 0;
                row.push(patchPt(u, v, rip));
              }
              rows.push(row);
            }

            // Shaded patch fill
            ctx.fillStyle = isChatter ? 'rgba(213, 94, 0, 0.10)' : 'rgba(0, 90, 156, 0.08)';
            ctx.beginPath();
            rows[0].forEach(([px0, py0], i) => (i === 0 ? ctx.moveTo(px0, py0) : ctx.lineTo(px0, py0)));
            for (let i = uSteps; i >= 0; i -= 1) {
              ctx.lineTo(rows[vSlices][i][0], rows[vSlices][i][1]);
            }
            ctx.closePath();
            ctx.fill();

            // Surface feed lines across the 3D surface
            rows.forEach((row, idx) => {
              const isFront = idx === 0 || idx === vSlices;
              ctx.strokeStyle = isChatter
                ? (isFront ? '#D55E00' : 'rgba(213, 94, 0, 0.55)')
                : (isFront ? '#005A9C' : 'rgba(0, 90, 156, 0.45)');
              ctx.lineWidth = isFront ? 3.6 : 2.0;
              ctx.beginPath();
              row.forEach(([px0, py0], i) => (i === 0 ? ctx.moveTo(px0, py0) : ctx.lineTo(px0, py0)));
              ctx.stroke();
            });

            // Front & back side borders
            [0, uSteps].forEach((ui) => {
              ctx.strokeStyle = isChatter ? '#D55E00' : '#005A9C';
              ctx.lineWidth = 3.2;
              ctx.beginPath();
              for (let vi = 0; vi <= vSlices; vi += 1) {
                const [px0, py0] = rows[vi][ui];
                if (vi === 0) ctx.moveTo(px0, py0);
                else ctx.lineTo(px0, py0);
              }
              ctx.stroke();
            });
            ctx.restore();
          };

          draw3DSurfacePatch(rightBoxX, false);
          draw3DSurfacePatch(leftBoxX, true);

          ctx.restore();
        }

        ctx.restore();
        t += 0.028;
        this.rafIds.push(requestAnimationFrame(draw));
      };

      this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 04 (Layer 1): 100% Persian Component-Only Longitudinal Cutaway
     * -------------------------------------------------------------------- */
    startSolutionCutaway() {
      const canvas = document.getElementById('solution-cutaway-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = 0;

      const drawLeader = (x1, y1, x2, y2, text, active, revealed) => {
        if (!revealed) return;
        const ink = active ? '#005A9C' : '#43545F';
        ctx.save();
        ctx.strokeStyle = ink;
        ctx.lineWidth = active ? 2.6 : 1.8;
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();

        // Dot at component target
        ctx.fillStyle = ink;
        ctx.beginPath();
        ctx.arc(x2, y2, active ? 5.5 : 4, 0, Math.PI * 2);
        ctx.fill();

        // Clean component name label (>= 28-30px bold Anjoman)
        ctx.direction = 'rtl';
        ctx.font = active ? '800 30px Anjoman, Tahoma, sans-serif' : '700 28px Anjoman, Tahoma, sans-serif';
        const tw = ctx.measureText(text).width;
        const textY = y1 < y2 ? y1 - 14 : y1 + 14;
        if (active) {
          ctx.fillStyle = '#F1F6FA';
          ctx.fillRect(x1 - tw / 2 - 14, textY - (y1 < y2 ? 32 : 8), tw + 28, 42);
        }
        ctx.fillStyle = ink;
        ctx.textAlign = 'center';
        ctx.textBaseline = y1 < y2 ? 'bottom' : 'top';
        ctx.fillText(text, x1, textY);
        ctx.restore();
      };

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-04') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 946;
        const h = canvas.clientHeight || 680;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const step = this.solutionStep;
        const cy = h * 0.5;
        const barX0 = 56;
        const barX1 = w - 92;
        const barHalf = 86;
        const barTop = cy - barHalf;
        const barBot = cy + barHalf;

        // Cavity geometry
        const cavX0 = 122;
        const cavX1 = 412;
        const cavHalf = 54;

        // Steel housing outer body + cross-hatch walls (Path2D keeps outer stroke intact)
        const outerPath = new Path2D();
        outerPath.moveTo(barX0 + 26, barTop);
        outerPath.lineTo(barX1, barTop);
        outerPath.lineTo(barX1, barBot);
        outerPath.lineTo(barX0 + 26, barBot);
        outerPath.lineTo(barX0, barBot - 24);
        outerPath.lineTo(barX0, barTop + 24);
        outerPath.closePath();

        ctx.save();
        ctx.fillStyle = '#F3F6F9';
        ctx.fill(outerPath);

        ctx.save();
        ctx.clip(outerPath);
        ctx.strokeStyle = '#D0DAE1';
        ctx.lineWidth = 2;
        for (let hx = barX0 - 200; hx < barX1 + 200; hx += 18) {
          ctx.beginPath();
          ctx.moveTo(hx, barTop);
          ctx.lineTo(hx + 180, barBot);
          ctx.stroke();
        }
        ctx.restore();

        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 3;
        ctx.stroke(outerPath);
        ctx.restore();

        // Front nose cutting insert (#D55E00)
        ctx.save();
        ctx.fillStyle = '#D55E00';
        ctx.beginPath();
        ctx.moveTo(barX0 + 28, barTop + 2);
        ctx.lineTo(barX0 + 54, barTop + 2);
        ctx.lineTo(barX0 + 48, barTop + 28);
        ctx.lineTo(barX0 + 22, barTop + 24);
        ctx.closePath();
        ctx.fill();
        ctx.restore();

        // Rear shank bore channel for pushrod & thrust bearing
        ctx.save();
        ctx.fillStyle = '#FFFFFF';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.4;
        // Front damper cavity
        ctx.fillRect(cavX0, cy - cavHalf, cavX1 - cavX0, cavHalf * 2);
        ctx.strokeRect(cavX0, cy - cavHalf, cavX1 - cavX0, cavHalf * 2);
        // Pushrod bore
        ctx.fillRect(cavX1, cy - 15, 250, 30);
        ctx.strokeRect(cavX1, cy - 15, 250, 30);
        // Rear screw & thrust chamber
        ctx.fillRect(cavX1 + 250, cy - 38, barX1 - (cavX1 + 250), 76);
        ctx.strokeRect(cavX1 + 250, cy - 38, barX1 - (cavX1 + 250), 76);
        ctx.restore();

        // Clamping plane indicator (subtle dashed vertical line)
        const clampX = 568;
        ctx.save();
        ctx.strokeStyle = 'rgba(213, 94, 0, 0.55)';
        ctx.setLineDash([8, 6]);
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.moveTo(clampX, barTop - 22);
        ctx.lineTo(clampX, barBot + 22);
        ctx.stroke();
        ctx.restore();

        // Silicone fluid layer inside front cavity (Step 2 highlight)
        const fluidActive = step === 2;
        ctx.save();
        ctx.fillStyle = fluidActive ? 'rgba(0, 90, 156, 0.24)' : 'rgba(70, 139, 185, 0.16)';
        ctx.fillRect(cavX0 + 2, cy - cavHalf + 2, cavX1 - cavX0 - 4, cavHalf * 2 - 4);
        ctx.restore();

        // PTFE guide sleeve pads at top & bottom cavity walls (Step 3 highlight)
        const ptfeActive = step === 3;
        const padCoords = [
          [cavX0 + 36, cy - cavHalf + 2, 54, 11],
          [cavX1 - 90, cy - cavHalf + 2, 54, 11],
          [cavX0 + 36, cy + cavHalf - 13, 54, 11],
          [cavX1 - 90, cy + cavHalf - 13, 54, 11]
        ];
        ctx.save();
        ctx.fillStyle = ptfeActive ? '#005A9C' : '#D98A36';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 1.6;
        padCoords.forEach(([px, py, pw, ph]) => {
          ctx.fillRect(px, py, pw, ph);
          ctx.strokeRect(px, py, pw, ph);
        });
        ctx.restore();

        // Axial vibration of tungsten core parallel to bar axis (X-axis)
        const coreActive = step === 1;
        const coreXBase = cavX0 + 46;
        const coreW = cavX1 - cavX0 - 94;
        const coreHalf = 34;
        const coreDx = (coreActive ? 8 : 4.5) * Math.sin((t + 0.4) * 3.4);
        const coreX = coreXBase + coreDx;

        // Elastomer FKM rings flanking the tungsten core (compress/relax axially with coreDx)
        const fkmStroke = fluidActive ? '#005A9C' : '#1C262D';
        const fkmFill = fluidActive ? '#468BB9' : '#2E3B44';
        const leftRingW = Math.max(12, 20 + coreDx * 0.55);
        const rightRingW = Math.max(12, 20 - coreDx * 0.55);
        const ringPositions = [
          [cavX0 + 14, cy - 40, leftRingW, 22],
          [cavX0 + 14, cy + 18, leftRingW, 22],
          [cavX1 - 16 - rightRingW, cy - 40, rightRingW, 22],
          [cavX1 - 16 - rightRingW, cy + 18, rightRingW, 22]
        ];
        ctx.save();
        ctx.fillStyle = fkmFill;
        ctx.strokeStyle = fkmStroke;
        ctx.lineWidth = 2;
        ringPositions.forEach(([rx, ry, rw, rh]) => {
          ctx.fillRect(rx, ry, rw, rh);
          ctx.strokeRect(rx, ry, rw, rh);
        });
        ctx.restore();

        // Heavy Tungsten Core W-Ni-Fe (Step 1 highlight, vibrating axially parallel to bar)
        ctx.save();
        ctx.fillStyle = coreActive ? '#D98A36' : '#586873';
        ctx.beginPath();
        ctx.rect(coreX, cy - coreHalf, coreW, coreHalf * 2);
        ctx.fill();

        // Fine diamond cross-hatch inside tungsten core
        ctx.save();
        ctx.clip();
        ctx.strokeStyle = coreActive ? 'rgba(28, 38, 45, 0.25)' : 'rgba(255, 255, 255, 0.25)';
        ctx.lineWidth = 1.6;
        for (let cx0 = coreX - 100; cx0 < coreX + coreW + 100; cx0 += 14) {
          ctx.beginPath();
          ctx.moveTo(cx0, cy - coreHalf);
          ctx.lineTo(cx0 + 70, cy + coreHalf);
          ctx.moveTo(cx0 + 70, cy - coreHalf);
          ctx.lineTo(cx0, cy + coreHalf);
          ctx.stroke();
        }
        ctx.restore();

        ctx.strokeStyle = coreActive ? '#005A9C' : '#1C262D';
        ctx.lineWidth = coreActive ? 3.5 : 2.5;
        ctx.strokeRect(coreX, cy - coreHalf, coreW, coreHalf * 2);

        // Crisp horizontal double-headed arrow centered on tungsten core when Step 1 is active
        if (coreActive) {
          const axMid = coreX + coreW * 0.5;
          ctx.fillStyle = 'rgba(255, 255, 255, 0.9)';
          ctx.fillRect(axMid - 36, cy - 12, 72, 24);
          ctx.strokeStyle = '#005A9C';
          ctx.lineWidth = 2.8;
          ctx.beginPath();
          ctx.moveTo(axMid - 28, cy);
          ctx.lineTo(axMid + 28, cy);
          ctx.moveTo(axMid - 19, cy - 6);
          ctx.lineTo(axMid - 28, cy);
          ctx.lineTo(axMid - 19, cy + 6);
          ctx.moveTo(axMid + 19, cy - 6);
          ctx.lineTo(axMid + 28, cy);
          ctx.lineTo(axMid + 19, cy + 6);
          ctx.stroke();
        }
        ctx.restore();

        // Axial Pushrod + Thrust Bearing + Preload Screw (Step 4 highlight)
        const screwActive = step === 4;
        const screwStroke = screwActive ? '#005A9C' : '#1C262D';
        const rodShift = screwActive ? -4 * (0.5 + 0.5 * Math.sin(t * 3.2)) : 0;

        ctx.save();
        // End plate inside cavity
        ctx.fillStyle = '#CFD9E0';
        ctx.strokeStyle = screwStroke;
        ctx.lineWidth = 2;
        ctx.fillRect(cavX1 - 14 + rodShift, cy - 42, 12, 84);
        ctx.strokeRect(cavX1 - 14 + rodShift, cy - 42, 12, 84);

        // Pushrod
        ctx.fillStyle = screwActive ? '#468BB9' : '#7C8E99';
        ctx.fillRect(cavX1 - 2 + rodShift, cy - 11, 266, 22);
        ctx.strokeRect(cavX1 - 2 + rodShift, cy - 11, 266, 22);

        // 51102 Thrust bearing housing
        const brX = cavX1 + 264;
        ctx.fillStyle = '#E4EBF0';
        ctx.fillRect(brX, cy - 33, 28, 66);
        ctx.strokeRect(brX, cy - 33, 28, 66);
        ctx.fillStyle = screwStroke;
        ctx.beginPath();
        ctx.arc(brX + 14, cy - 20, 7, 0, Math.PI * 2);
        ctx.arc(brX + 14, cy + 20, 7, 0, Math.PI * 2);
        ctx.fill();

        // Threaded preload screw
        const scX = brX + 28;
        const scW = barX1 - scX - 8;
        ctx.fillStyle = screwActive ? '#B8D4E8' : '#BDC9D1';
        ctx.fillRect(scX, cy - 24, scW, 48);
        ctx.strokeRect(scX, cy - 24, scW, 48);
        ctx.strokeStyle = screwStroke;
        ctx.lineWidth = 1.6;
        for (let tx = scX + 12; tx < scX + scW - 10; tx += 14) {
          ctx.beginPath();
          ctx.moveTo(tx, cy - 24);
          ctx.lineTo(tx - 6, cy + 24);
          ctx.stroke();
        }
        ctx.restore();

        // Rear-Flange Sensor (Step 5 highlight)
        const sensorActive = step === 5;
        ctx.save();
        ctx.fillStyle = sensorActive ? '#005A9C' : '#324B5C';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.4;
        ctx.fillRect(barX1 + 2, cy - 36, 38, 72);
        ctx.strokeRect(barX1 + 2, cy - 36, 38, 72);

        // Animated sensing wave arcs when Step 5 is active
        if (sensorActive) {
          const pulse = (t * 1.4) % 1;
          for (let k = 0; k < 2; k += 1) {
            const p = (pulse + k * 0.5) % 1;
            ctx.strokeStyle = `rgba(0, 90, 156, ${(1 - p) * 0.8})`;
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.arc(barX1 + 42, cy, 12 + p * 32, -0.75, 0.75);
            ctx.stroke();
          }
        }
        ctx.restore();

        // Component-Name-Only Persian Callouts (Progressive Step 1 -> 5, zero numbers)
        drawLeader(198, 128, coreX + coreW * 0.45, cy - coreHalf, 'هسته تنگستن', step === 1, step >= 1);
        drawLeader(224, 552, cavX0 + 24, cy + 36, 'روغن سیلیکون و آب‌بند', step === 2, step >= 2);
        drawLeader(465, 128, cavX1 - 63, cy - cavHalf + 8, 'بوش راهنما', step === 3, step >= 3);
        drawLeader(735, 552, cavX1 + 318, cy + 24, 'پیچ پیش‌بار', step === 4, step >= 4);
        drawLeader(815, 128, barX1 + 21, cy - 36, 'شتاب‌سنج عقبی', step === 5, step >= 5);

        ctx.restore();
        t += 0.028;
        this.rafIds.push(requestAnimationFrame(draw));
      };

      this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 04 (Layer 2): Interactive 2-DOF FRF & Preload Tuner (100% Persian)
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
      const pad = { top: 38, right: 26, bottom: 86, left: 106 };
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
      const lblRed = document.getElementById('val-red');
      if (lblTurns) lblTurns.textContent = this.toFaDigits(turns.toFixed(2));
      if (lblFreq) lblFreq.textContent = this.toFaDigits(fdHz.toFixed(1));
      if (lblRed) {
        lblRed.textContent = `${this.toFaDigits(redPct.toFixed(1))}٪`;
        lblRed.className = redPct >= 72 ? 'ltr-num c-green' : 'ltr-num c-amber';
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

      // Axis Ticks (>= 28px crisp Anjoman Persian digits)
      ctx.fillStyle = '#43545F';
      ctx.font = '600 28px Anjoman, Tahoma, sans-serif';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      for (let yv = 0; yv <= 6; yv += 2) {
        ctx.fillText(this.toFaDigits(yv), pad.left - 14, yOf(yv));
      }

      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      [80, 120, 160, 200, 240].forEach((fv) => {
        ctx.fillText(this.toFaDigits(fv), xOf(fv), pad.top + plotH + 10);
      });

      // 100% Persian Axis Titles
      ctx.save();
      ctx.direction = 'rtl';
      ctx.fillStyle = '#1C262D';
      ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
      ctx.fillText('بسامد (هرتز)', pad.left + plotW / 2, pad.top + plotH + 46);
      ctx.restore();

      ctx.save();
      ctx.translate(16, pad.top + plotH / 2);
      ctx.rotate(-Math.PI / 2);
      ctx.direction = 'rtl';
      ctx.fillStyle = '#1C262D';
      ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.fillText('دامنه پاسخ (میکرومتر بر نیوتن)', 0, 0);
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

      // Curve 2: Mirasa (Solid Engineering Blue #005A9C)
      ctx.save();
      ctx.strokeStyle = '#005A9C';
      ctx.lineWidth = 5.2;
      ctx.beginPath();
      ptsSavd.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
      ctx.stroke();
      ctx.restore();

      // Peak dot on Mirasa curve
      ctx.fillStyle = '#005A9C';
      ctx.beginPath();
      ctx.arc(xOf(fPeakSavd), yOf(peakSavd), 7.5, 0, Math.PI * 2);
      ctx.fill();

      // 2-Line 100% Persian Legend with explicit canvas line swatches
      const swatchR = pad.left + plotW - 14;
      const swatchL = swatchR - 38;
      const textX = swatchL - 12;

      ctx.save();
      ctx.strokeStyle = '#D55E00';
      ctx.lineWidth = 4.5;
      ctx.setLineDash([10, 6]);
      ctx.beginPath();
      ctx.moveTo(swatchL, pad.top + 28);
      ctx.lineTo(swatchR, pad.top + 28);
      ctx.stroke();
      ctx.setLineDash([]);

      ctx.strokeStyle = '#005A9C';
      ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.moveTo(swatchL, pad.top + 64);
      ctx.lineTo(swatchR, pad.top + 64);
      ctx.stroke();

      ctx.direction = 'rtl';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
      ctx.fillStyle = '#D55E00';
      ctx.fillText(`بدون میراگر (${this.toFaDigits(peakUnc.toFixed(2))})`, textX, pad.top + 28);
      ctx.fillStyle = '#005A9C';
      ctx.fillText(`میراسا (${this.toFaDigits(peakSavd.toFixed(2))})`, textX, pad.top + 64);
      ctx.restore();

      ctx.restore();
    }
  }

  window.MirasaVisuals = new VisualEngine();
})();
