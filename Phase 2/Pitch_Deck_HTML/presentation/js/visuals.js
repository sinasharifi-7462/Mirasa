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
      this.frfBound = false;
      this.currentTurns = freqHzToTurns(getSetBDynamics().fdSims);
      this.tweenRaf = null;
      this.frfMorph = 1;
      this.frfMorphRaf = null;
      this.problemStep = 0;
      this.problemLowerAlpha = 0;
      this.solutionStep = 0;
      this.marketStep = 0;
      this.marketProgress = [0, 0, 0];
      this.iranMapProgress = 0;
      this.iranMapPulseT0 = 0;
      this.cogsStep = 0;
      this.cogsProgress = [0, 0];
      this.marginCountRaf = null;
      this.budgetStep = 0;
      this.budgetProgress = 0;
      this.budgetHeroRaf = null;
      this.budgetSpotlightSlice = -1;
      this.budgetHoverSlice = -1;
      this.budgetHoverBound = false;
      this.budgetSliceAlphas = [1, 1, 1, 1, 1, 1, 1];
      this.fundingStep = 0;
      this.fundingProgress = 0;
      this.fundingDealRaf = null;
      this.fundingHoverSlice = -1;
      this.fundingHoverBound = false;
      this.fundingSliceAlphas = [1, 1, 1];
    }

    onStep(slideId, stepNum, instant = false) {
      if (slideId === 'SLIDE-02') {
        this.syncStoryArc(stepNum, instant);
      } else if (slideId === 'SLIDE-03') {
        this.problemStep = stepNum;
        this.syncProblemBullets(stepNum);
        if (instant) {
          this.problemLowerAlpha = stepNum >= 2 ? 1 : 0;
        }
      } else if (slideId === 'SLIDE-04') {
        const prevStep = this.solutionStep;
        this.solutionStep = stepNum;
        this.syncSolutionBullets(stepNum);
        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        if (prevStep < 6 && stepNum >= 6 && !instant && !isRevealAll && !reducedMotion) {
          this.triggerFrfPeakCollapse();
        } else {
          if (this.frfMorphRaf) {
            cancelAnimationFrame(this.frfMorphRaf);
            this.frfMorphRaf = null;
          }
          this.frfMorph = 1;
          if (stepNum >= 6) {
            const c = document.getElementById('frf-tuner-canvas');
            if (c) {
              const dyn = getSetBDynamics();
              this.drawFrfPlot(c, dyn, this.currentTurns, turnsToFreqHz(this.currentTurns));
            }
          }
        }
      } else if (slideId === 'SLIDE-05') {
        this.syncBuyingTriad(stepNum);
      } else if (slideId === 'SLIDE-06') {
        const prevStep = this.marketStep;
        this.marketStep = stepNum;
        this.syncMarketBullets(stepNum);
        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        if (instant || isRevealAll || reducedMotion) {
          this.marketProgress = [
            stepNum >= 1 ? 1 : 0,
            stepNum >= 2 ? 1 : 0,
            stepNum >= 3 ? 1 : 0
          ];
          this.iranMapProgress = stepNum >= 4 ? 1 : 0;
        } else if (prevStep < 4 && stepNum >= 4) {
          this.iranMapProgress = 0;
          this.iranMapPulseT0 = performance.now();
        } else if (stepNum < 4) {
          this.iranMapProgress = 0;
        }
      } else if (slideId === 'SLIDE-07') {
        this.syncCompetitorMatrix(stepNum);
      } else if (slideId === 'SLIDE-08') {
        const prevStep = this.cogsStep;
        this.cogsStep = stepNum;
        this.syncCogsSlide(stepNum);
        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        if (instant || isRevealAll || reducedMotion) {
          this.cogsProgress = [
            stepNum >= 1 ? 1 : 0,
            stepNum >= 5 ? 1 : 0
          ];
          this.setMarginDisplay(61.8);
        } else if (prevStep < 5 && stepNum >= 5) {
          this.triggerMarginCountUp();
        } else if (stepNum < 5) {
          if (this.marginCountRaf) {
            cancelAnimationFrame(this.marginCountRaf);
            this.marginCountRaf = null;
          }
          this.setMarginDisplay(61.8);
        }
      } else if (slideId === 'SLIDE-10') {
        const prevStep = this.budgetStep;
        this.budgetStep = stepNum;
        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        this.bindBudgetHover();
        if (isRevealAll || reducedMotion) {
          this.budgetSpotlightSlice = -1;
        } else if (stepNum === 2) {
          this.budgetSpotlightSlice = 0;
        } else if (stepNum === 3) {
          this.budgetSpotlightSlice = 2;
        } else if (stepNum === 4) {
          this.budgetSpotlightSlice = 4;
        } else if (stepNum === 5) {
          this.budgetSpotlightSlice = 1;
        } else {
          this.budgetSpotlightSlice = -1;
        }
        this.syncBudgetSlide(stepNum);
        const focus = (isRevealAll || reducedMotion)
          ? -1
          : (this.budgetHoverSlice >= 0 ? this.budgetHoverSlice : this.budgetSpotlightSlice);
        if (isRevealAll || reducedMotion) {
          this.budgetProgress = stepNum >= 1 ? 1 : 0;
          this.budgetSliceAlphas = [1, 1, 1, 1, 1, 1, 1];
          this.setBudgetHeroDisplay(4.64);
        } else if (instant) {
          this.budgetProgress = (stepNum === 1 && prevStep === 0) ? 0 : (stepNum >= 1 ? 1 : 0);
          this.budgetSliceAlphas = this.budgetSliceAlphas.map((_, idx) => (focus === -1 || focus === idx ? 1 : 0.34));
          if (stepNum === 1 && prevStep === 0) {
            this.triggerBudgetHeroCountUp();
          } else {
            this.setBudgetHeroDisplay(4.64);
          }
        }
      } else if (slideId === 'SLIDE-11') {
        const prevStep = this.fundingStep;
        this.fundingStep = stepNum;
        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        this.bindFundingHover();
        if (isRevealAll || reducedMotion) {
          this.fundingProgress = stepNum >= 1 ? 1 : 0;
          this.fundingSliceAlphas = [1, 1, 1];
          this.setDealDisplays(25, 2.3);
        } else if (instant) {
          this.fundingProgress = (stepNum === 1 && prevStep === 0) ? 0 : (stepNum >= 1 ? 1 : 0);
          this.setDealDisplays(25, 2.3);
        } else if (prevStep < 3 && stepNum >= 3) {
          this.triggerDealCountUp();
        } else if (stepNum < 3) {
          if (this.fundingDealRaf) {
            cancelAnimationFrame(this.fundingDealRaf);
            this.fundingDealRaf = null;
          }
          this.setDealDisplays(25, 2.3);
        }
      } else if (slideId === 'SLIDE-12') {
        this.syncBmcSlide(stepNum);
      } else if (slideId === 'SLIDE-13') {
        this.syncClosingTeam(stepNum);
      }
    }

    computeBmcHeroTransforms() {
      const grid = document.querySelector('section[data-slide-id="SLIDE-12"] .s12-bmc-grid');
      if (!grid) return;
      const gcx = grid.offsetWidth / 2;
      const gcy = grid.offsetHeight / 2 + 24;
      const byCls = (cls) => grid.querySelector(`.${cls}`);
      const place = (cls, targetCx, targetCy, scale) => {
        const cell = byCls(cls);
        if (!cell) return;
        const curCx = cell.offsetLeft + cell.offsetWidth / 2;
        const curCy = cell.offsetTop + cell.offsetHeight / 2;
        cell.style.setProperty('--hero-tx', `${(targetCx - curCx).toFixed(1)}px`);
        cell.style.setProperty('--hero-ty', `${(targetCy - curCy).toFixed(1)}px`);
        cell.style.setProperty('--hero-scale', String(scale));
      };

      // Cluster 1: Customer Segments & Value Proposition (tall pair, scale 1.20)
      place('bmc-cs', gcx + 232.5, gcy, 1.20);
      place('bmc-vp', gcx - 232.5, gcy, 1.20);

      // Cluster 2: Customer Relationships & Channels (compact pair, scale 1.48)
      place('bmc-cr', gcx + 284.5, gcy, 1.48);
      place('bmc-ch', gcx - 284.5, gcy, 1.48);

      // Cluster 3: Activities + Resources (stacked right) & Partners (tall left, scale 1.20)
      place('bmc-ka', gcx + 230.5, gcy - 164.4, 1.20);
      place('bmc-kr', gcx + 230.5, gcy + 164.4, 1.20);
      place('bmc-kp', gcx - 230.5, gcy, 1.20);

      // Cluster 4: Revenue Streams & Cost Structure (50/50 wide pair stacked, scale 1.24)
      place('bmc-rs', gcx, gcy - 149.5, 1.24);
      place('bmc-cost', gcx, gcy + 149.5, 1.24);
    }

    syncBmcSlide(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-12"]');
      if (!slide) return;
      const cells = Array.from(slide.querySelectorAll('.s12-bmc-grid .bmc-cell'));
      const ribbon = document.getElementById('s12-cluster-ribbon');
      const ribbonText = document.getElementById('s12-ribbon-text');
      if (!cells.length) return;

      this.computeBmcHeroTransforms();

      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
      if (isRevealAll || reducedMotion || stepNum >= 5 || stepNum <= 0) {
        cells.forEach((cell) => cell.classList.remove('is-bmc-future', 'is-bmc-hero', 'is-bmc-settled'));
        if (ribbon) ribbon.classList.remove('is-visible', 'is-money');
        return;
      }

      const labels = {
        1: '۱ از ۴ · مشتری و ارزش پیشنهادی',
        2: '۲ از ۴ · روابط و کانال‌های فروش',
        3: '۳ از ۴ · موتور اجرا و شرکای کلیدی',
        4: '۴ از ۴ · جریان‌های درآمد و ساختار هزینه‌ها'
      };
      if (ribbon && ribbonText) {
        ribbonText.textContent = labels[stepNum] || '';
        ribbon.classList.toggle('is-money', stepNum === 4);
        ribbon.classList.add('is-visible');
      }

      cells.forEach((cell) => {
        const cluster = parseInt(cell.dataset.bmcCluster || '0', 10);
        cell.classList.toggle('is-bmc-future', cluster > stepNum);
        cell.classList.toggle('is-bmc-hero', cluster === stepNum);
        cell.classList.toggle('is-bmc-settled', cluster < stepNum);
      });
    }

    syncClosingTeam(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-13"]');
      if (!slide) return;
      const hero = slide.querySelector('.s13-hero');
      const cols = Array.from(slide.querySelectorAll('.s13-pillars .pl-col'));

      if (hero && slide.clientHeight > 0) {
        const targetCenterY = (slide.clientHeight - 40) / 2;
        const currentCenterY = hero.offsetTop + hero.offsetHeight / 2;
        const deltaY = Math.round(targetCenterY - currentCenterY);
        slide.style.setProperty('--s13-hero-cy', `${deltaY}px`);
      }

      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
      if (isRevealAll || reducedMotion || stepNum >= 5 || stepNum <= 0) {
        slide.classList.remove('is-hero-centered');
        cols.forEach((col) => col.classList.remove('is-current-pillar', 'is-past-pillar'));
        return;
      }

      if (stepNum === 1) {
        slide.classList.add('is-hero-centered');
        cols.forEach((col) => col.classList.remove('is-current-pillar', 'is-past-pillar'));
        return;
      }

      slide.classList.remove('is-hero-centered');
      cols.forEach((col) => {
        const colStep = parseInt(col.dataset.step || '0', 10);
        col.classList.toggle('is-current-pillar', colStep === stepNum);
        col.classList.toggle('is-past-pillar', colStep < stepNum);
      });
    }

    syncStoryArc(stepNum, instant = false) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-02"]');
      if (!slide) return;
      const grid = slide.querySelector('.story-arc-grid');
      const cols = Array.from(slide.querySelectorAll('.arc-col'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const clamped = Math.max(1, Math.min(4, stepNum || 1));
      const progress = isRevealAll ? 1 : (clamped - 1) / 3;

      if (grid) {
        grid.style.setProperty('--arc-progress', String(progress));
      }
      cols.forEach((col) => {
        const colStep = parseInt(col.dataset.step || '0', 10);
        const isCurrent = !isRevealAll && colStep === clamped;
        const isPast = !isRevealAll && colStep < clamped;
        col.classList.toggle('is-current-step', isCurrent);
        col.classList.toggle('is-past-step', isPast);
      });
    }

    syncProblemBullets(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-03"]');
      if (!slide) return;
      const items = Array.from(slide.querySelectorAll('.clean-list li'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      let activeIdx = -1;
      if (!isRevealAll) {
        if (stepNum <= 1) activeIdx = 0;
        else if (stepNum === 2) activeIdx = 1;
        else if (stepNum === 3) activeIdx = 2;
        else if (stepNum === 4 || stepNum === 5) activeIdx = 3;
        else activeIdx = 4;
      }
      items.forEach((li, idx) => {
        li.classList.toggle('is-active-bullet', !isRevealAll && idx === activeIdx);
        li.classList.toggle('is-past-bullet', !isRevealAll && idx < activeIdx);
      });
    }

    syncSolutionBullets(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-04"]');
      if (!slide) return;
      const items = Array.from(slide.querySelectorAll('.clean-list li'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const activeIdx = isRevealAll ? -1 : Math.max(0, Math.min(items.length - 1, (stepNum || 1) - 1));
      items.forEach((li, idx) => {
        li.classList.toggle('is-active-bullet', !isRevealAll && idx === activeIdx);
        li.classList.toggle('is-past-bullet', !isRevealAll && idx < activeIdx);
      });
    }

    syncBuyingTriad(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-05"]');
      if (!slide) return;
      const cols = Array.from(slide.querySelectorAll('.triad-col'));
      const salesBoxes = Array.from(slide.querySelectorAll('.s05-sales-strip .sales-box'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const step = isRevealAll ? 5 : Math.max(1, Math.min(5, stepNum || 1));

      cols.forEach((col) => {
        const colStep = parseInt(col.dataset.step || '0', 10);
        const isCurrent = !isRevealAll && step <= 3 && colStep === step;
        const isPast = !isRevealAll && step <= 3 && colStep < step;
        const isContext = !isRevealAll && step === 4;
        col.classList.toggle('is-current-step', isCurrent);
        col.classList.toggle('is-past-step', isPast);
        col.classList.toggle('is-context-step', isContext);
      });

      salesBoxes.forEach((box) => {
        box.classList.toggle('is-current-step', !isRevealAll && step === 4 && box.classList.contains('is-b2b'));
      });
    }

    syncMarketBullets(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-06"]');
      if (!slide) return;
      const items = Array.from(slide.querySelectorAll('.s06-list li'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const unlockAll = isRevealAll || stepNum >= 5;
      const activeIdx = unlockAll ? -1 : Math.max(0, Math.min(items.length - 1, (stepNum || 1) - 1));
      items.forEach((li, idx) => {
        li.classList.toggle('is-active-bullet', !unlockAll && idx === activeIdx);
        li.classList.toggle('is-past-bullet', !unlockAll && idx < activeIdx);
      });
    }

    syncCompetitorMatrix(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-07"]');
      if (!slide) return;
      const table = slide.querySelector('.s07-table');
      const bodyRows = Array.from(slide.querySelectorAll('.s07-table .matrix-row:not(.matrix-head)'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const step = isRevealAll ? 5 : Math.max(1, Math.min(5, stepNum || 1));
      const unlockAll = isRevealAll || step >= 5;

      bodyRows.forEach((row) => {
        const rStep = parseInt(row.dataset.step || '0', 10);
        row.classList.toggle('is-active-row', !unlockAll && rStep === step);
        row.classList.toggle('is-past-row', !unlockAll && rStep < step);
      });
      if (table) {
        table.classList.toggle('is-mirasa-locked', unlockAll);
      }
    }

    syncCogsSlide(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-08"]');
      if (!slide) return;
      const items = Array.from(slide.querySelectorAll('.s08-list li'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      const step = isRevealAll ? 5 : Math.max(1, Math.min(5, stepNum || 1));
      const unlockAll = isRevealAll || step >= 5;

      items.forEach((li) => {
        const liStep = parseInt(li.dataset.step || '0', 10);
        const isActive = !unlockAll && step <= 3 && liStep === step;
        const isPast = !unlockAll && (step === 4 || (step <= 3 && liStep < step));
        li.classList.toggle('is-active-bullet', isActive);
        li.classList.toggle('is-past-bullet', isPast);
      });
    }

    setMarginDisplay(val) {
      const el = document.getElementById('s08-margin-target');
      if (!el) return;
      el.textContent = `${this.toFaDigits(val.toFixed(1))}٪`;
    }

    triggerMarginCountUp() {
      if (this.marginCountRaf) {
        cancelAnimationFrame(this.marginCountRaf);
        this.marginCountRaf = null;
      }
      const startVal = 30.0;
      const endVal = 61.8;
      const dur = 850;
      const t0 = performance.now();
      this.setMarginDisplay(startVal);

      const tick = (now) => {
        if (this.activeSlideId !== 'SLIDE-08' || this.cogsStep < 5) {
          this.setMarginDisplay(endVal);
          this.marginCountRaf = null;
          return;
        }
        const u = Math.max(0, Math.min(1, (now - t0) / dur));
        const ease = 1 - Math.pow(1 - u, 3);
        this.setMarginDisplay(startVal + (endVal - startVal) * ease);
        if (u < 1) {
          this.marginCountRaf = requestAnimationFrame(tick);
        } else {
          this.setMarginDisplay(endVal);
          this.marginCountRaf = null;
        }
      };
      this.marginCountRaf = requestAnimationFrame(tick);
    }

    triggerFrfPeakCollapse() {
      const canvas = document.getElementById('frf-tuner-canvas');
      if (!canvas) {
        this.frfMorph = 1;
        return;
      }
      if (this.frfMorphRaf) {
        cancelAnimationFrame(this.frfMorphRaf);
        this.frfMorphRaf = null;
      }
      if (this.marginCountRaf) {
        cancelAnimationFrame(this.marginCountRaf);
        this.marginCountRaf = null;
      }
      const dyn = getSetBDynamics();
      const t0 = performance.now();
      const dur = 1100;
      this.frfMorph = 0;

      const tick = (now) => {
        if (this.activeSlideId !== 'SLIDE-04' || this.solutionStep < 6) {
          this.frfMorph = 1;
          this.frfMorphRaf = null;
          return;
        }
        const u = Math.max(0, Math.min(1, (now - t0) / dur));
        this.frfMorph = 1 - Math.pow(1 - u, 3);
        this.drawFrfPlot(canvas, dyn, this.currentTurns, turnsToFreqHz(this.currentTurns));
        if (u < 1) {
          this.frfMorphRaf = requestAnimationFrame(tick);
        } else {
          this.frfMorph = 1;
          this.frfMorphRaf = null;
        }
      };
      this.frfMorphRaf = requestAnimationFrame(tick);
    }

    renderAllStaticForPrint() {
      const prevActive = this.activeSlideId;
      this.syncStoryArc(4, true);
      const s02 = document.querySelector('section[data-slide-id="SLIDE-02"]');
      if (s02) {
        const grid = s02.querySelector('.story-arc-grid');
        if (grid) grid.style.setProperty('--arc-progress', '1');
        s02.querySelectorAll('.arc-col').forEach((col) => {
          col.classList.remove('is-current-step', 'is-past-step');
        });
      }
      const s03 = document.querySelector('section[data-slide-id="SLIDE-03"]');
      if (s03) {
        s03.querySelectorAll('.clean-list li').forEach((li) => {
          li.classList.remove('is-active-bullet', 'is-past-bullet');
        });
      }
      const s04 = document.querySelector('section[data-slide-id="SLIDE-04"]');
      if (s04) {
        s04.querySelectorAll('.clean-list li').forEach((li) => {
          li.classList.remove('is-active-bullet', 'is-past-bullet');
        });
      }
      const s06 = document.querySelector('section[data-slide-id="SLIDE-06"]');
      if (s06) {
        s06.querySelectorAll('.s06-list li').forEach((li) => {
          li.classList.remove('is-active-bullet', 'is-past-bullet');
        });
      }
      const s07 = document.querySelector('section[data-slide-id="SLIDE-07"]');
      if (s07) {
        const tbl = s07.querySelector('.s07-table');
        if (tbl) tbl.classList.add('is-mirasa-locked');
        s07.querySelectorAll('.matrix-row').forEach((row) => {
          row.classList.remove('is-active-row', 'is-past-row');
        });
      }
      this.problemStep = 6;
      this.problemLowerAlpha = 1;
      this.solutionStep = 6;
      this.frfMorph = 1;
      this.marketStep = 5;
      this.marketProgress = [1, 1, 1];
      this.iranMapProgress = 1;
      const s08 = document.querySelector('section[data-slide-id="SLIDE-08"]');
      if (s08) {
        s08.querySelectorAll('.s08-list li').forEach((li) => {
          li.classList.remove('is-active-bullet', 'is-past-bullet');
        });
      }
      this.setMarginDisplay(61.8);
      this.cogsStep = 5;
      this.cogsProgress = [1, 1];
      const s10 = document.querySelector('section[data-slide-id="SLIDE-10"]');
      if (s10) {
        s10.querySelectorAll('.s10-table tr').forEach((row) => {
          row.classList.remove('is-active-row', 'is-past-row');
        });
      }
      this.setBudgetHeroDisplay(4.64);
      this.budgetStep = 6;
      this.budgetProgress = 1;
      this.budgetSpotlightSlice = -1;
      this.budgetHoverSlice = -1;
      this.budgetSliceAlphas = [1, 1, 1, 1, 1, 1, 1];
      const s11 = document.querySelector('section[data-slide-id="SLIDE-11"]');
      if (s11) {
        s11.querySelectorAll('.s11-funding-table tbody tr').forEach((row) => {
          row.classList.remove('is-hover-row');
        });
      }
      this.setDealDisplays(25, 2.3);
      this.fundingStep = 4;
      this.fundingProgress = 1;
      this.fundingHoverSlice = -1;
      this.fundingSliceAlphas = [1, 1, 1];
      document.querySelectorAll('section[data-slide-id="SLIDE-12"] .s12-bmc-grid .bmc-cell').forEach((cell) => {
        cell.classList.remove('is-bmc-future', 'is-bmc-hero', 'is-bmc-settled');
      });
      const s12Ribbon = document.getElementById('s12-cluster-ribbon');
      if (s12Ribbon) s12Ribbon.classList.remove('is-visible', 'is-money');
      const s13Slide = document.querySelector('section[data-slide-id="SLIDE-13"]');
      if (s13Slide) {
        s13Slide.classList.remove('is-hero-centered');
        s13Slide.querySelectorAll('.s13-pillars .pl-col').forEach((col) => {
          col.classList.remove('is-current-pillar', 'is-past-pillar');
        });
      }

      const drawOnce = (id, fn) => {
        this.activeSlideId = id;
        fn();
      };
      drawOnce('SLIDE-01', () => this.startCoverWave(true));
      drawOnce('SLIDE-03', () => this.startProblemChatter(true));
      drawOnce('SLIDE-04', () => {
        this.startSolutionCutaway(true);
        this.mountFrfTuner();
      });
      drawOnce('SLIDE-06', () => {
        this.startMarketChart(true);
        this.startIranBeachheadMap(true);
      });
      drawOnce('SLIDE-08', () => this.startCogsChart(true));
      drawOnce('SLIDE-10', () => this.startBudgetChart(true));
      drawOnce('SLIDE-11', () => this.startFundingDonut(true));
      drawOnce('SLIDE-13', () => this.startClosingDamper(true));
      this.activeSlideId = prevActive;
    }

    stopAnimations() {
      this.rafIds.forEach((id) => cancelAnimationFrame(id));
      this.rafIds = [];
      if (this.tweenRaf) {
        cancelAnimationFrame(this.tweenRaf);
        this.tweenRaf = null;
      }
      if (this.frfMorphRaf) {
        cancelAnimationFrame(this.frfMorphRaf);
        this.frfMorphRaf = null;
      }
      if (this.marginCountRaf) {
        cancelAnimationFrame(this.marginCountRaf);
        this.marginCountRaf = null;
      }
      if (this.budgetHeroRaf) {
        cancelAnimationFrame(this.budgetHeroRaf);
        this.budgetHeroRaf = null;
      }
      if (this.fundingDealRaf) {
        cancelAnimationFrame(this.fundingDealRaf);
        this.fundingDealRaf = null;
      }
    }

    activate(slideId) {
      this.stopAnimations();
      this.activeSlideId = slideId;

      if (slideId === 'SLIDE-01') {
        this.startCoverWave();
      } else if (slideId === 'SLIDE-03') {
        this.startProblemChatter();
      } else if (slideId === 'SLIDE-04') {
        this.startSolutionCutaway();
        this.mountFrfTuner();
      } else if (slideId === 'SLIDE-06') {
        this.startMarketChart();
        this.startIranBeachheadMap();
      } else if (slideId === 'SLIDE-08') {
        this.startCogsChart();
      } else if (slideId === 'SLIDE-10') {
        this.budgetStep = 0;
        this.budgetHoverSlice = -1;
        this.bindBudgetHover();
        this.startBudgetChart();
      } else if (slideId === 'SLIDE-11') {
        this.fundingStep = 0;
        this.fundingHoverSlice = -1;
        this.bindFundingHover();
        this.startFundingDonut();
      } else if (slideId === 'SLIDE-12') {
        this.computeBmcHeroTransforms();
      } else if (slideId === 'SLIDE-13') {
        this.startClosingDamper(false);
      }
    }

    /* --------------------------------------------------------------------
     * SLIDE 13: Living Mirasa Damper Medallion (Chatter -> Core -> Calm)
     * -------------------------------------------------------------------- */
    startClosingDamper(staticOnly = false) {
      const canvas = document.getElementById('s13-damper-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      const reducedMotion = Boolean(
        window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches
      );
      const isStaticMode = staticOnly || reducedMotion || Boolean(
        document.body && document.body.classList.contains('reveal-all-mode')
      );

      let phase = 0;

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-13') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 1120;
        const h = canvas.clientHeight || 154;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.clearRect(0, 0, w, h);

        const cx = w / 2;
        const cy = h / 2;
        const leftStart = 20;
        const leftEnd = cx - 58;
        const rightStart = cx + 58;
        const rightEnd = w - 20;
        const collarR = 59;

        // Subtle calibrated horizontal datum baseline + micro-ticks
        ctx.strokeStyle = '#DCE5EC';
        ctx.lineWidth = 1.25;
        ctx.beginPath();
        ctx.moveTo(leftStart, cy);
        ctx.lineTo(leftEnd, cy);
        ctx.moveTo(rightStart, cy);
        ctx.lineTo(rightEnd, cy);
        ctx.stroke();

        ctx.strokeStyle = '#CBD8E2';
        ctx.lineWidth = 1.1;
        for (let x = leftStart; x <= leftEnd; x += 28) {
          const tickH = (Math.round((x - leftStart) / 28) % 2 === 0) ? 7 : 4;
          ctx.beginPath();
          ctx.moveTo(x, cy - tickH);
          ctx.lineTo(x, cy + tickH);
          ctx.stroke();
        }
        for (let x = rightStart; x <= rightEnd; x += 28) {
          const tickH = (Math.round((x - rightStart) / 28) % 2 === 0) ? 7 : 4;
          ctx.beginPath();
          ctx.moveTo(x, cy - tickH);
          ctx.lineTo(x, cy + tickH);
          ctx.stroke();
        }

        // Left Wing: Live damped multi-harmonic chatter wave feeding logo's left port
        const sampleWave = (x, pOffset) => {
          const u = Math.max(0, Math.min(1, (x - leftStart) / (leftEnd - leftStart)));
          const entryFade = Math.min(1, u / 0.08);
          const dampingEnv = Math.pow(1 - u, 1.55) * entryFade;
          const base = Math.sin(u * 23 - phase * 1.45 + pOffset);
          const harm = 0.34 * Math.sin(u * 47 - phase * 2.15 + pOffset * 1.4);
          return cy + (base + harm) * 34 * dampingEnv;
        };

        // Translucent harmonic echo behind main chatter wave
        ctx.save();
        ctx.strokeStyle = 'rgba(70, 139, 185, 0.24)';
        ctx.lineWidth = 2.2;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let x = leftStart; x <= leftEnd; x += 2) {
          const y = sampleWave(x, -0.75);
          if (x === leftStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();

        // Main blue damped chatter wave
        const waveGrad = ctx.createLinearGradient(leftStart, cy, leftEnd, cy);
        waveGrad.addColorStop(0, 'rgba(70, 139, 185, 0.38)');
        waveGrad.addColorStop(0.22, '#468BB9');
        waveGrad.addColorStop(1, '#2D6C99');
        ctx.strokeStyle = waveGrad;
        ctx.lineWidth = 3.2;
        ctx.beginPath();
        for (let x = leftStart; x <= leftEnd; x += 2) {
          const y = sampleWave(x, 0);
          if (x === leftStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Subtle left input cap dot
        ctx.fillStyle = '#468BB9';
        ctx.beginPath();
        ctx.arc(leftStart, cy, 3.6, 0, Math.PI * 2);
        ctx.fill();

        // Center Vernier Frequency Collar + soft breathing damping halo
        const pulse = isStaticMode ? 0.5 : (0.5 + 0.5 * Math.sin(phase * 0.95));
        const haloGrad = ctx.createRadialGradient(cx, cy, collarR - 14, cx, cy, collarR + 18 + pulse * 6);
        haloGrad.addColorStop(0, 'rgba(70, 139, 185, 0.18)');
        haloGrad.addColorStop(1, 'rgba(70, 139, 185, 0)');
        ctx.fillStyle = haloGrad;
        ctx.beginPath();
        ctx.arc(cx, cy, collarR + 18 + pulse * 6, 0, Math.PI * 2);
        ctx.fill();

        ctx.strokeStyle = 'rgba(20, 28, 34, 0.18)';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.arc(cx, cy, collarR, 0, Math.PI * 2);
        ctx.stroke();

        // 24 calibrated radial vernier ticks
        for (let i = 0; i < 24; i += 1) {
          const ang = (i / 24) * Math.PI * 2;
          const isMajor = i % 6 === 0;
          const r0 = collarR - (isMajor ? 2 : 0);
          const r1 = collarR + (isMajor ? 9 : 4.5);
          ctx.strokeStyle = isMajor ? 'rgba(20, 28, 34, 0.42)' : 'rgba(20, 28, 34, 0.22)';
          ctx.lineWidth = isMajor ? 2 : 1.2;
          ctx.beginPath();
          ctx.moveTo(cx + Math.cos(ang) * r0, cy + Math.sin(ang) * r0);
          ctx.lineTo(cx + Math.cos(ang) * r1, cy + Math.sin(ang) * r1);
          ctx.stroke();
        }

        // Two opposing #D98A36 precision index needles gently oscillating ±10 deg
        const needleOsc = isStaticMode ? 0 : Math.sin(phase * 0.72) * (10 * Math.PI / 180);
        [-Math.PI / 2 + needleOsc, Math.PI / 2 + needleOsc].forEach((ang) => {
          const nr0 = collarR - 3;
          const nr1 = collarR + 12;
          ctx.strokeStyle = '#D98A36';
          ctx.lineWidth = 3;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(cx + Math.cos(ang) * nr0, cy + Math.sin(ang) * nr0);
          ctx.lineTo(cx + Math.cos(ang) * nr1, cy + Math.sin(ang) * nr1);
          ctx.stroke();
        });

        // Right Wing: Calm steady precision green stability line exiting logo's right port
        const calmGrad = ctx.createLinearGradient(rightStart, cy, rightEnd, cy);
        calmGrad.addColorStop(0, '#15633B');
        calmGrad.addColorStop(0.82, '#1A7A49');
        calmGrad.addColorStop(1, 'rgba(21, 99, 59, 0.48)');
        ctx.strokeStyle = calmGrad;
        ctx.lineWidth = 3.2;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(rightStart, cy);
        ctx.lineTo(rightEnd, cy);
        ctx.stroke();

        // Two subtle calm-energy luminous beads gliding smoothly outward
        const span = rightEnd - rightStart - 16;
        [0, 0.5].forEach((offset) => {
          const u = isStaticMode ? (0.28 + offset * 0.85) % 1 : ((phase * 0.14 + offset) % 1);
          const bx = rightStart + 8 + u * span;
          const fade = Math.sin(u * Math.PI);
          const glow = ctx.createRadialGradient(bx, cy, 0, bx, cy, 11);
          glow.addColorStop(0, `rgba(21, 99, 59, ${(0.55 * fade).toFixed(3)})`);
          glow.addColorStop(1, 'rgba(21, 99, 59, 0)');
          ctx.fillStyle = glow;
          ctx.beginPath();
          ctx.arc(bx, cy, 11, 0, Math.PI * 2);
          ctx.fill();

          ctx.fillStyle = `rgba(255, 255, 255, ${(0.92 * fade).toFixed(3)})`;
          ctx.beginPath();
          ctx.arc(bx, cy, 3, 0, Math.PI * 2);
          ctx.fill();
        });

        // Clean right vertical datum cap
        ctx.strokeStyle = '#15633B';
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(rightEnd, cy - 11);
        ctx.lineTo(rightEnd, cy + 11);
        ctx.stroke();

        ctx.restore();

        if (!isStaticMode) {
          phase += 0.042;
          const id = requestAnimationFrame(draw);
          this.rafIds.push(id);
        }
      };

      draw();
    }

    /* --------------------------------------------------------------------
     * SLIDE 01: Damping Lock-In Horizon Wave (Smooth Port Coupling + Intro)
     * -------------------------------------------------------------------- */
    startCoverWave(once = false) {
      const canvas = document.getElementById('cover-wave-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = 0;

      const reducedMotion = Boolean(
        window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches
      );
      const isStaticMode = once || reducedMotion || (
        document.body && document.body.classList.contains('reveal-all-mode')
      );
      const startTime = performance.now();

      const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
      const easeOutCubic = (u) => 1 - Math.pow(1 - u, 3);
      const easeInOutCubic = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);

      const draw = (now = performance.now()) => {
        if (this.activeSlideId !== 'SLIDE-01') return;

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 1752;
        const h = canvas.clientHeight || 224;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        const introElapsedSec = isStaticMode ? 99 : Math.max(0, (now - startTime) / 1000);
        const ringLockRaw = clamp((introElapsedSec - 0.15) / 0.65, 0, 1);
        const ringLock = easeOutCubic(ringLockRaw);
        const ringScale = 0.68 + 0.32 * ringLock;
        const ringAlpha = ringLock;

        const quenchRaw = clamp((introElapsedSec - 0.50) / 1.60, 0, 1);
        const quenchFront = easeInOutCubic(quenchRaw);

        const phase = t * 2.8;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const cy = h * 0.5;
        const coreX = w * 0.5;
        const padX = 48;
        const ringR = 58;

        // Anti-phase 2-DOF core kinematics synchronized with sine phase
        const shellDy = 2.5 * Math.sin(phase) * (0.25 + 0.75 * ringLock);
        const coreDy = 8.5 * Math.sin(phase + Math.PI) * ringLock;

        // Subtle centerline axis
        ctx.strokeStyle = '#E6ECF0';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(padX, cy);
        ctx.lineTo(w - padX, cy);
        ctx.stroke();

        // Left incoming chatter wave (Vermilion #D55E00) smoothly coupled into left ring port
        const leftStart = padX;
        const leftEnd = coreX - ringR + 2;
        ctx.save();
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4.6;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let x = leftStart; x <= leftEnd; x += 1) {
          const u = (x - leftStart) / Math.max(1, leftEnd - leftStart);
          const startTaper = 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, u * 3.0));
          const portTaper = 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, (1 - u) * 5.0));
          const chatterAmp = 58 * startTaper * portTaper;
          const baseShift = shellDy * (1 - portTaper) * ringLock;
          const y = cy + baseShift + chatterAmp * Math.sin(0.028 * x - phase);
          if (x === leftStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Right outgoing wave: blends from vermilion chatter to calm Mirasa-blue line behind quench front
        const outStart = coreX + ringR - 2;
        const outEnd = w - padX;
        const outSpan = Math.max(1, outEnd - outStart);
        ctx.save();
        if (quenchFront >= 0.999) {
          ctx.strokeStyle = '#005A9C';
          ctx.lineWidth = 5.0;
        } else {
          const grad = ctx.createLinearGradient(outStart, cy, outEnd, cy);
          const stopBlue = clamp(quenchFront * 1.15 - 0.14, 0, 1);
          const stopBlend = clamp(quenchFront * 1.15, 0, 1);
          if (stopBlue > 0) grad.addColorStop(0, '#005A9C');
          if (stopBlue > 0 && stopBlue < 1) grad.addColorStop(stopBlue, '#005A9C');
          if (stopBlend > stopBlue && stopBlend < 1) grad.addColorStop(stopBlend, '#D55E00');
          grad.addColorStop(1, quenchFront > 0.92 ? '#005A9C' : '#D55E00');
          ctx.strokeStyle = grad;
          ctx.lineWidth = 4.6 + 0.4 * quenchFront;
        }
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let x = outStart; x <= outEnd; x += 1) {
          const d = (x - outStart) / outSpan;
          const portOutTaper = 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, d * 5.0));
          const endOutTaper = 0.5 - 0.5 * Math.cos(Math.PI * Math.min(1, (1 - d) * 3.0));
          const sinVal = Math.sin(0.028 * x - phase);

          const baseShift = shellDy * (1 - portOutTaper) * ringLock;
          const yUndamped = cy + baseShift + 54 * portOutTaper * endOutTaper * sinVal;
          const yDamped = cy + baseShift + 11 * portOutTaper * Math.exp(-4.8 * d) * sinVal;

          const localDamp = easeInOutCubic(clamp((quenchFront * 1.25 - d) / 0.25, 0, 1));
          const y = yUndamped + (yDamped - yUndamped) * localDamp;
          if (x === outStart) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.restore();

        // Damper assembly drawn ON TOP of wave endpoints with white inner backing disc
        if (ringAlpha > 0.005) {
          ctx.save();
          ctx.globalAlpha = ringAlpha;
          ctx.translate(coreX, cy + shellDy);
          ctx.scale(ringScale, ringScale);

          // White backing disc so incoming/outgoing strokes tuck seamlessly into the collar
          ctx.fillStyle = '#FFFFFF';
          ctx.beginPath();
          ctx.arc(0, 0, ringR, 0, Math.PI * 2);
          ctx.fill();

          // Outer steel bar ring (#1C262D)
          ctx.strokeStyle = '#1C262D';
          ctx.lineWidth = 6.5;
          ctx.beginPath();
          ctx.arc(0, 0, ringR, 0, Math.PI * 2);
          ctx.stroke();

          // PDMS fluid gap halo
          ctx.strokeStyle = 'rgba(70, 139, 185, 0.24)';
          ctx.lineWidth = 10;
          ctx.beginPath();
          ctx.arc(0, -shellDy * 0.5, 44, 0, Math.PI * 2);
          ctx.stroke();

          // Tungsten absorber core (#D98A36) oscillating 180 deg out of phase
          ctx.fillStyle = '#D98A36';
          ctx.beginPath();
          ctx.arc(0, coreDy - shellDy, 26, 0, Math.PI * 2);
          ctx.fill();

          ctx.restore();
        }

        ctx.restore();
        t += 0.028;
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw(startTime + 100000);
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    toFaDigits(val) {
      const fa = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
      return String(val || '').replace(/[0-9]/g, (d) => fa[Number(d)]);
    }

    /* --------------------------------------------------------------------
     * SLIDE 03: Studio-Grade 3D Left-Front Half-Section Boring Cutaway
     * Consistent rightward (-90..+90) back rims, proportional bar-to-bore,
     * dynamic brushed-steel bending bar, 3D chatter ribs & ارتعاش خمشی
     * -------------------------------------------------------------------- */
    startProblemChatter(once = false) {
      const canvas = document.getElementById('problem-chatter-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = once ? 0.22 : 0;

      const drawHatch = (pathFn, x0, y0, x1, y1, color = '#B7C7D3', step = 11) => {
        ctx.save();
        pathFn();
        ctx.clip();
        ctx.strokeStyle = color;
        ctx.lineWidth = 1.4;
        const hSpan = y1 - y0;
        for (let hx = x0 - hSpan; hx < x1 + hSpan; hx += step) {
          ctx.beginPath();
          ctx.moveTo(hx, y1);
          ctx.lineTo(hx + hSpan, y0);
          ctx.stroke();
        }
        ctx.restore();
      };

      const drawRoundRect = (x, y, rw, rh, rad) => {
        ctx.beginPath();
        ctx.moveTo(x + rad, y);
        ctx.lineTo(x + rw - rad, y);
        ctx.quadraticCurveTo(x + rw, y, x + rw, y + rad);
        ctx.lineTo(x + rw, y + rh - rad);
        ctx.quadraticCurveTo(x + rw, y + rh, x + rw - rad, y + rh);
        ctx.lineTo(x + rad, y + rh);
        ctx.quadraticCurveTo(x, y + rh, x, y + rh - rad);
        ctx.lineTo(x, y + rad);
        ctx.quadraticCurveTo(x, y, x + rad, y);
        ctx.closePath();
      };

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
        if (once) {
          this.problemLowerAlpha = lowerTarget;
        } else if (Math.abs(lowerTarget - this.problemLowerAlpha) < 0.005) {
          this.problemLowerAlpha = lowerTarget;
        } else {
          this.problemLowerAlpha += (lowerTarget - this.problemLowerAlpha) * 0.14;
        }
        const lowerAlpha = this.problemLowerAlpha;
        const upperShiftY = (1 - lowerAlpha) * 68;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // --- Upper Zone: Studio 3D Horizontal Coaxial Internal-Boring Cutaway ---
        ctx.save();
        ctx.translate(0, upperShiftY);

        const axisY = 230;
        // Left chamfered dark-steel turret & split-clamp collet holder
        const turX0 = 18;
        const turX1 = 108;
        const colX1 = 162;
        const turR = 70;
        const colR = 42;
        // Right stepped hollow workpiece (left-front half-section cutaway)
        const mouthX = 468;
        const stepX = 656;
        const rearX = 838;
        const boreEndX = 808;
        const rInner = 46;
        const rOuter1 = 88;
        const rOuter2 = 114;
        const rxRim = 16;

        // Boring bar (authentic Ø80-class ~48% bore fill)
        const rootX = 160;
        const tipX = 586;
        const barR = 22;
        const insX = tipX - 20;
        const barSpan = tipX - rootX;
        const tipDy = -7.5 * Math.sin((t + 0.35) * 4.8);
        const modeDy = (x) => {
          const u = Math.max(0, Math.min(1, (x - rootX) / barSpan));
          return tipDy * 0.5 * u * u * (3 - u);
        };

        // 0. Subtle ambient floor shadows (grounds floating 3D hardware on pure #FFFFFF)
        ctx.save();
        const shTur = ctx.createRadialGradient(84, axisY + turR + 28, 6, 84, axisY + turR + 28, 86);
        shTur.addColorStop(0, 'rgba(20, 28, 34, 0.08)');
        shTur.addColorStop(1, 'rgba(20, 28, 34, 0)');
        ctx.fillStyle = shTur;
        ctx.beginPath();
        ctx.ellipse(84, axisY + turR + 28, 86, 12, 0, 0, Math.PI * 2);
        ctx.fill();

        const shShaft = ctx.createRadialGradient(658, axisY + rOuter2 + 12, 16, 658, axisY + rOuter2 + 12, 200);
        shShaft.addColorStop(0, 'rgba(20, 28, 34, 0.07)');
        shShaft.addColorStop(1, 'rgba(20, 28, 34, 0)');
        ctx.fillStyle = shShaft;
        ctx.beginPath();
        ctx.ellipse(658, axisY + rOuter2 + 12, 200, 14, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // Subtle horizontal spindle/boring centerline
        ctx.save();
        ctx.strokeStyle = '#DCE5EC';
        ctx.setLineDash([10, 6, 3, 6]);
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(10, axisY);
        ctx.lineTo(w - 18, axisY);
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.restore();

        // 1. Right Stepped Hollow Workpiece — Consistent Rightward Back-Half Outer Rims
        ctx.save();
        const steelOuter = ctx.createLinearGradient(0, axisY - rOuter2, 0, axisY + rOuter2);
        steelOuter.addColorStop(0.0, '#4C5E6C');
        steelOuter.addColorStop(0.16, '#8CA0AF');
        steelOuter.addColorStop(0.32, '#EEF4F8');
        steelOuter.addColorStop(0.42, '#FFFFFF');
        steelOuter.addColorStop(0.66, '#C5D3DE');
        steelOuter.addColorStop(0.86, '#758998');
        steelOuter.addColorStop(1.0, '#4A5C6A');

        // Rear shoulder right-curving outer bevel rim ONLY (consistent -90..+90 perspective!)
        ctx.fillStyle = steelOuter;
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.ellipse(rearX, axisY, rxRim, rOuter2, 0, -Math.PI * 0.5, Math.PI * 0.5);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Subtle chamfered rim highlight arc at rear right edge
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.55)';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.ellipse(rearX - 1, axisY, rxRim - 3, rOuter2 - 4, 0, -Math.PI * 0.45, Math.PI * 0.45);
        ctx.stroke();

        // Subtle exposed outer cylindrical turning sheen right behind the front section plane
        // Step shoulder small right-curving outer lip (stepX)
        const stepRimGrad = ctx.createLinearGradient(0, axisY - rOuter2, 0, axisY + rOuter2);
        stepRimGrad.addColorStop(0.0, '#5A6D7C');
        stepRimGrad.addColorStop(0.28, '#DCE6EE');
        stepRimGrad.addColorStop(0.5, '#F4F8FA');
        stepRimGrad.addColorStop(0.82, '#8CA0AF');
        stepRimGrad.addColorStop(1.0, '#4D606E');
        ctx.fillStyle = stepRimGrad;
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.ellipse(stepX, axisY, 7, rOuter2, 0, -Math.PI * 0.5, Math.PI * 0.5);
        ctx.ellipse(stepX, axisY, 5, rOuter1, 0, Math.PI * 0.5, -Math.PI * 0.5, true);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();

        // 2. Concave Interior Hollow Bore Cylinder (True Left-Front Half-Section!)
        ctx.save();
        const borePath = () => {
          ctx.beginPath();
          ctx.ellipse(mouthX, axisY, 12, rInner, 0, -Math.PI * 0.5, Math.PI * 0.5);
          ctx.lineTo(boreEndX, axisY + rInner);
          ctx.ellipse(boreEndX, axisY, 11, rInner, 0, Math.PI * 0.5, -Math.PI * 0.5, true);
          ctx.closePath();
        };

        // Inverted concave cylindrical gradient (shadowed ceiling, lit lower bounce)
        const boreGrad = ctx.createLinearGradient(0, axisY - rInner, 0, axisY + rInner);
        boreGrad.addColorStop(0.0, '#5B6F7E');
        boreGrad.addColorStop(0.16, '#92A6B5');
        boreGrad.addColorStop(0.38, '#DCE6EE');
        boreGrad.addColorStop(0.68, '#F7FAFC');
        boreGrad.addColorStop(0.88, '#B6C6D2');
        boreGrad.addColorStop(1.0, '#768998');

        ctx.fillStyle = boreGrad;
        borePath();
        ctx.fill();

        // Clip interior details strictly inside concave bore cavity
        ctx.save();
        borePath();
        ctx.clip();

        // 3D curved regenerative chatter rib troughs wrapping down the upper concave bore wall
        const ribEnd = insX;
        for (let rx = mouthX + 6; rx <= ribEnd; rx += 16) {
          const wave = Math.sin(0.22 * rx - t * 5.8);
          const ribAlpha = 0.14 + 0.13 * Math.max(0, wave);
          ctx.fillStyle = `rgba(213, 94, 0, ${ribAlpha.toFixed(3)})`;
          ctx.beginPath();
          ctx.ellipse(rx, axisY - rInner * 0.15, 5.5, rInner * 0.85, 0, -Math.PI * 0.52, -0.12);
          ctx.ellipse(rx + 7.5, axisY - rInner * 0.15, 5.5, rInner * 0.85, 0, -0.12, -Math.PI * 0.52, true);
          ctx.closePath();
          ctx.fill();
        }

        // Subtle circumferential lathe turning marks inside the unmachined deeper bore
        ctx.strokeStyle = 'rgba(28, 38, 45, 0.12)';
        ctx.lineWidth = 1.2;
        for (let gx = 610; gx < boreEndX; gx += 34) {
          ctx.beginPath();
          ctx.ellipse(gx, axisY, 10, rInner - 0.5, 0, -Math.PI * 0.48, Math.PI * 0.48);
          ctx.stroke();
        }

        // Subtle soft shadow cast by the cantilevered boring bar onto lower bore wall
        const barShadowGrad = ctx.createLinearGradient(0, axisY + 20, 0, axisY + rInner);
        barShadowGrad.addColorStop(0, 'rgba(20, 28, 34, 0.16)');
        barShadowGrad.addColorStop(1, 'rgba(20, 28, 34, 0)');
        ctx.fillStyle = barShadowGrad;
        ctx.fillRect(mouthX, axisY + 20, tipX - mouthX + 10, 26);

        ctx.restore(); // End bore clip

        // Rear inner cavity face cap (right-curving darker machined blind end)
        ctx.fillStyle = '#738796';
        ctx.strokeStyle = '#2B3A44';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.ellipse(boreEndX, axisY, 11, rInner, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Bold vermilion chatter profile along the upper bore ceiling cut edge
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 4.0;
        ctx.lineCap = 'round';
        ctx.beginPath();
        for (let sx = mouthX + 2; sx <= insX; sx += 2) {
          const wy = (axisY - rInner) + 3.6 * Math.sin(0.24 * sx - t * 6.0);
          if (sx === mouthX + 2) ctx.moveTo(sx, wy);
          else ctx.lineTo(sx, wy);
        }
        ctx.stroke();

        // Subtle shaded bore centerline
        ctx.strokeStyle = 'rgba(44, 59, 69, 0.28)';
        ctx.setLineDash([7, 6]);
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(mouthX, axisY);
        ctx.lineTo(boreEndX, axisY);
        ctx.stroke();
        ctx.setLineDash([]);
        ctx.restore();

        // 3. Front Half-Section Cutaway Walls (Top & Bottom on z = 0 plane, solid rear closed wall)
        const topWallPath = () => {
          ctx.beginPath();
          ctx.moveTo(mouthX, axisY - rInner);
          ctx.lineTo(mouthX, axisY - rOuter1);
          ctx.lineTo(stepX, axisY - rOuter1);
          ctx.lineTo(stepX, axisY - rOuter2);
          ctx.lineTo(rearX, axisY - rOuter2);
          ctx.lineTo(rearX, axisY + rOuter2);
          ctx.lineTo(stepX, axisY + rOuter2);
          ctx.lineTo(stepX, axisY + rOuter1);
          ctx.lineTo(mouthX, axisY + rOuter1);
          ctx.lineTo(mouthX, axisY + rInner);
          ctx.lineTo(boreEndX, axisY + rInner);
          ctx.lineTo(boreEndX, axisY - rInner);
          ctx.closePath();
        };

        ctx.save();
        ctx.fillStyle = '#EEF4F8';
        topWallPath();
        ctx.fill();
        drawHatch(topWallPath, mouthX, axisY - rOuter2, rearX, axisY + rOuter2, '#B7C7D3', 11);

        // Crisp bevel highlight along top/bottom outer edges
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.72)';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.moveTo(mouthX + 3, axisY - rOuter1 + 3);
        ctx.lineTo(stepX - 2, axisY - rOuter1 + 3);
        ctx.moveTo(stepX + 3, axisY - rOuter2 + 3);
        ctx.lineTo(rearX - 3, axisY - rOuter2 + 3);
        ctx.stroke();

        // Crisp #1C262D section boundary outline
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.5;
        ctx.lineJoin = 'round';
        topWallPath();
        ctx.stroke();

        // Subtle inner machined bore mouth chamfer lines
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(mouthX, axisY - rInner);
        ctx.lineTo(mouthX + 5, axisY - rInner - 5);
        ctx.moveTo(mouthX, axisY + rInner);
        ctx.lineTo(mouthX + 5, axisY + rInner + 5);
        ctx.stroke();
        ctx.restore();

        // 4. Horizontal Cantilevered 3D Shaded Boring Bar (Per-Slice Specular Tracking!)
        ctx.save();
        // Subtle dashed ghost outline of undeflected neutral bar (shows bending even statically)
        ctx.strokeStyle = 'rgba(110, 130, 145, 0.30)';
        ctx.setLineDash([6, 6]);
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(rootX, axisY - barR);
        ctx.lineTo(tipX, axisY - barR);
        ctx.moveTo(rootX, axisY + barR);
        ctx.lineTo(tipX, axisY + barR);
        ctx.stroke();
        ctx.setLineDash([]);

        // Per-slice 7-stop brushed-chrome cylinder following Euler-Bernoulli curve
        const headStartX = tipX - 44;
        const sliceStep = 4;
        for (let sx = rootX; sx < tipX; sx += sliceStep) {
          const sxNext = Math.min(tipX, sx + sliceStep + 0.6);
          const dy0 = modeDy(sx);
          const dy1 = modeDy(sxNext);
          const midDy = (dy0 + dy1) * 0.5;
          const isHead = sx >= headStartX;

          const sg = ctx.createLinearGradient(0, axisY - barR + midDy, 0, axisY + barR + midDy);
          if (isHead) {
            sg.addColorStop(0.0, '#2B3A45');
            sg.addColorStop(0.20, '#4E6270');
            sg.addColorStop(0.38, '#7A909E');
            sg.addColorStop(0.50, '#96ABB8');
            sg.addColorStop(0.72, '#4A5E6C');
            sg.addColorStop(1.0, '#23303A');
          } else {
            sg.addColorStop(0.0, '#4E6170');
            sg.addColorStop(0.18, '#9EB2C0');
            sg.addColorStop(0.34, '#F7FAFC');
            sg.addColorStop(0.42, '#FFFFFF');
            sg.addColorStop(0.62, '#B9C9D4');
            sg.addColorStop(0.84, '#6D8291');
            sg.addColorStop(1.0, '#3F515E');
          }
          ctx.fillStyle = sg;
          ctx.beginPath();
          ctx.moveTo(sx, axisY - barR + dy0);
          ctx.lineTo(sxNext, axisY - barR + dy1);
          ctx.lineTo(sxNext, axisY + barR + dy1);
          ctx.lineTo(sx, axisY + barR + dy0);
          ctx.closePath();
          ctx.fill();
        }

        // Crisp dark outline along top/bottom bending silhouette + stress-relief collar seam
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.4;
        ctx.lineJoin = 'round';
        ctx.beginPath();
        for (let sx = rootX; sx <= tipX; sx += 4) {
          const y = axisY - barR + modeDy(sx);
          if (sx === rootX) ctx.moveTo(sx, y);
          else ctx.lineTo(sx, y);
        }
        ctx.stroke();
        ctx.beginPath();
        for (let sx = rootX; sx <= tipX; sx += 4) {
          const y = axisY + barR + modeDy(sx);
          if (sx === rootX) ctx.moveTo(sx, y);
          else ctx.lineTo(sx, y);
        }
        ctx.stroke();

        // Cutting-head junction seam & machined root collar ring
        const collarX = rootX + 14;
        const cDy = modeDy(collarX);
        const hDy = modeDy(headStartX);
        ctx.strokeStyle = '#334654';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.ellipse(collarX, axisY + cDy, 4, barR - 0.5, 0, -Math.PI * 0.5, Math.PI * 0.5);
        ctx.stroke();
        ctx.beginPath();
        ctx.ellipse(headStartX, axisY + hDy, 5, barR, 0, -Math.PI * 0.5, Math.PI * 0.5);
        ctx.stroke();

        // Subtle curved neutral centerline on bar
        ctx.strokeStyle = 'rgba(28, 38, 45, 0.28)';
        ctx.setLineDash([7, 5]);
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        for (let sx = rootX + 12; sx <= tipX - 10; sx += 8) {
          const y = axisY + modeDy(sx);
          if (sx === rootX + 12) ctx.moveTo(sx, y);
          else ctx.lineTo(sx, y);
        }
        ctx.stroke();
        ctx.setLineDash([]);

        // 3D elliptical front cutting-head cap
        const tipCy = axisY + modeDy(tipX);
        ctx.fillStyle = '#344654';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.4;
        ctx.beginPath();
        ctx.ellipse(tipX, tipCy, 7, barR, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Compact precision angled carbide insert pocket bridging realistic ~24px gap
        const insBaseY = axisY - barR + modeDy(insX);
        const insTipY = axisY - rInner + Math.min(2, tipDy * 0.35) + 1;
        // Dark tool-pocket boss
        ctx.fillStyle = '#2B3A45';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(insX - 18, insBaseY + 3);
        ctx.lineTo(insX + 14, insBaseY + 3);
        ctx.lineTo(insX + 10, insBaseY - 10);
        ctx.lineTo(insX - 13, insBaseY - 10);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Crisp triangular vermilion carbide insert with golden bevel edge & Torx center screw
        ctx.fillStyle = '#D55E00';
        ctx.strokeStyle = '#8F3900';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(insX - 13, insBaseY - 4);
        ctx.lineTo(insX + 11, insBaseY - 6);
        ctx.lineTo(insX + 2, insTipY);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Gold TiN cutting-edge bevel highlight
        ctx.strokeStyle = '#F59E0B';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.moveTo(insX - 11, insBaseY - 5);
        ctx.lineTo(insX + 2, insTipY + 1);
        ctx.stroke();

        // Center Torx clamping screw dot
        ctx.fillStyle = '#1C262D';
        ctx.beginPath();
        ctx.arc(insX - 1, (insBaseY - 5 + insTipY) * 0.5 + 2, 2.6, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // 5. Left Heavy Chamfered Dark-Steel 3D Turret & Split-Clamp Collet Holder
        ctx.save();
        // Main chamfered turret block
        const turBodyGrad = ctx.createLinearGradient(0, axisY - turR, 0, axisY + turR);
        turBodyGrad.addColorStop(0.0, '#344450');
        turBodyGrad.addColorStop(0.22, '#516574');
        turBodyGrad.addColorStop(0.36, '#647989');
        turBodyGrad.addColorStop(0.72, '#344450');
        turBodyGrad.addColorStop(1.0, '#222F38');

        // Back-left top chamfer bevel face (catches studio key light)
        ctx.fillStyle = '#6A7F8F';
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(turX0 + 12, axisY - turR);
        ctx.lineTo(turX1 - 8, axisY - turR);
        ctx.lineTo(turX1, axisY - turR + 12);
        ctx.lineTo(turX0, axisY - turR + 12);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Main front turret face housing
        ctx.fillStyle = turBodyGrad;
        ctx.beginPath();
        ctx.moveTo(turX0, axisY - turR + 12);
        ctx.lineTo(turX1, axisY - turR + 12);
        ctx.lineTo(turX1, axisY + turR - 12);
        ctx.lineTo(turX1 - 8, axisY + turR);
        ctx.lineTo(turX0 + 12, axisY + turR);
        ctx.lineTo(turX0, axisY + turR - 12);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Vertical toolpost mounting groove
        ctx.strokeStyle = 'rgba(20, 28, 34, 0.55)';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(turX0 + 36, axisY - turR + 16);
        ctx.lineTo(turX0 + 36, axisY + turR - 16);
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.16)';
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(turX0 + 38, axisY - turR + 16);
        ctx.lineTo(turX0 + 38, axisY + turR - 16);
        ctx.stroke();

        // 4 recessed hex socket bolts on turret face
        [[turX0 + 62, axisY - 40], [turX0 + 88, axisY - 40], [turX0 + 62, axisY + 40], [turX0 + 88, axisY + 40]].forEach(([bx, by]) => {
          ctx.fillStyle = '#1E2A32';
          ctx.beginPath();
          ctx.arc(bx, by, 6.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = '#7D92A1';
          ctx.lineWidth = 1.2;
          ctx.stroke();
          ctx.fillStyle = '#0F161B';
          ctx.beginPath();
          ctx.arc(bx, by, 2.8, 0, Math.PI * 2);
          ctx.fill();
        });

        // Cylindrical split-clamp collet nose emerging coaxially
        const colGrad = ctx.createLinearGradient(0, axisY - colR, 0, axisY + colR);
        colGrad.addColorStop(0.0, '#2E3D48');
        colGrad.addColorStop(0.24, '#6A7F8F');
        colGrad.addColorStop(0.40, '#9FB2C0');
        colGrad.addColorStop(0.68, '#465967');
        colGrad.addColorStop(1.0, '#222F38');
        ctx.fillStyle = colGrad;
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(turX1, axisY - colR);
        ctx.lineTo(colX1, axisY - colR);
        ctx.ellipse(colX1, axisY, 10, colR, 0, -Math.PI * 0.5, Math.PI * 0.5);
        ctx.lineTo(turX1, axisY + colR);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();

        // Clamping split slot + 2 metallic cap screws on collet
        ctx.strokeStyle = '#11191E';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(turX1 + 8, axisY - 24);
        ctx.lineTo(colX1 - 6, axisY - 24);
        ctx.stroke();
        [turX1 + 20, turX1 + 38].forEach((sx) => {
          ctx.fillStyle = '#CFDCE6';
          ctx.strokeStyle = '#1C262D';
          ctx.lineWidth = 1.4;
          ctx.beginPath();
          ctx.arc(sx, axisY - 33, 4.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        });

        // Recessed front collet clamping bore gripping bar root tightly
        ctx.fillStyle = '#1C262D';
        ctx.beginPath();
        ctx.ellipse(colX1, axisY, 6, barR + 3, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // 6. Clean Pulsing Contact Shockwave Arcs at Insert-Wall Engagement
        ctx.save();
        const rCenterX = insX + 2;
        const rCenterY = insTipY + 1;
        const pulses = once ? [0.40] : [(t * 0.55) % 1, (t * 0.55 + 0.5) % 1];
        pulses.forEach((p) => {
          const rad = 10 + p * 40;
          const alpha = (1 - p) * 0.58;
          ctx.strokeStyle = `rgba(213, 94, 0, ${alpha.toFixed(3)})`;
          ctx.lineWidth = 2.8 * (1 - p * 0.45);
          ctx.beginPath();
          ctx.arc(rCenterX, rCenterY, rad, 0.15, Math.PI - 0.15);
          ctx.stroke();
        });
        ctx.restore();

        // 7. 3D Elliptical Spindle Rotation Arrow Orbiting Rear Axis (unclipped)
        ctx.save();
        const rotCX = rearX + 40;
        const rotRX = 20;
        const rotRY = 60;
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = 3.2;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.ellipse(rotCX, axisY, rotRX, rotRY, 0, -Math.PI * 0.42, Math.PI * 0.42);
        ctx.stroke();
        const endAng = Math.PI * 0.42;
        const ax = rotCX + rotRX * Math.cos(endAng);
        const ay = axisY + rotRY * Math.sin(endAng);
        ctx.fillStyle = '#005A9C';
        ctx.beginPath();
        ctx.moveTo(ax - 2, ay + 6);
        ctx.lineTo(ax - 12, ay - 7);
        ctx.lineTo(ax + 6, ay - 9);
        ctx.closePath();
        ctx.fill();
        ctx.restore();

        // 8. 7m-Legible Architectural Labels (30px bold Anjoman, Zero Collisions)
        // Top overhang dimension bracket with filled arrowheads
        ctx.save();
        const brY = 86;
        ctx.strokeStyle = '#2C3B45';
        ctx.fillStyle = '#2C3B45';
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(rootX + 8, brY);
        ctx.lineTo(tipX - 8, brY);
        ctx.stroke();
        // Left arrowhead
        ctx.beginPath();
        ctx.moveTo(rootX, brY);
        ctx.lineTo(rootX + 12, brY - 5.5);
        ctx.lineTo(rootX + 12, brY + 5.5);
        ctx.closePath();
        ctx.fill();
        // Right arrowhead
        ctx.beginPath();
        ctx.moveTo(tipX, brY);
        ctx.lineTo(tipX - 12, brY - 5.5);
        ctx.lineTo(tipX - 12, brY + 5.5);
        ctx.closePath();
        ctx.fill();

        // Thin vertical extension guides
        ctx.strokeStyle = '#8A9AA6';
        ctx.setLineDash([4, 5]);
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.moveTo(rootX, brY + 8);
        ctx.lineTo(rootX, axisY - colR - 8);
        ctx.moveTo(tipX, brY + 8);
        ctx.lineTo(tipX, axisY - rOuter1 - 6);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.direction = 'rtl';
        ctx.fillStyle = '#141C22';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'bottom';
        ctx.fillText('بیرون‌زدگی ۶۴۰ م.م (نسبت ۸)', (rootX + tipX) * 0.5, brY - 14);
        ctx.restore();

        // Flexural / Bending vibration double-headed arrow & label (ارتعاش خمشی!)
        ctx.save();
        const arrX = 408;
        const arrY0 = axisY + barR + 18;
        const arrY1 = arrY0 + 60;
        ctx.strokeStyle = '#D55E00';
        ctx.lineWidth = 3.2;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(arrX, arrY0);
        ctx.lineTo(arrX, arrY1);
        ctx.moveTo(arrX - 8, arrY0 + 11);
        ctx.lineTo(arrX, arrY0);
        ctx.lineTo(arrX + 8, arrY0 + 11);
        ctx.moveTo(arrX - 8, arrY1 - 11);
        ctx.lineTo(arrX, arrY1);
        ctx.lineTo(arrX + 8, arrY1 - 11);
        ctx.stroke();

        ctx.direction = 'rtl';
        ctx.fillStyle = '#D55E00';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.textAlign = 'right';
        ctx.textBaseline = 'middle';
        ctx.fillText('ارتعاش خمشی', arrX - 18, (arrY0 + arrY1) * 0.5);
        ctx.restore();

        // Workpiece caption below the hollow stepped shaft
        ctx.save();
        ctx.direction = 'rtl';
        ctx.fillStyle = '#2C3B45';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        ctx.fillText('شفت توخالی دوّار', (mouthX + rearX) * 0.5, axisY + rOuter2 + 16);
        ctx.restore();

        ctx.restore(); // End upperShiftY transform

        // --- Lower Zone (Fades in cleanly at Step 2+: Rounded Comparison Cards) ---
        if (lowerAlpha > 0.005) {
          ctx.save();
          ctx.globalAlpha = lowerAlpha;
          ctx.translate(0, (1 - lowerAlpha) * 18);

          const sepY = 414;
          ctx.strokeStyle = '#E6ECF0';
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.moveTo(16, sepY);
          ctx.lineTo(w - 16, sepY);
          ctx.stroke();

          const boxY = 436;
          const boxH = h - boxY - 14;
          const gap = 26;
          const boxW = (w - 32 - gap) / 2;
          const leftBoxX = 16;
          const rightBoxX = leftBoxX + boxW + gap;

          // Right Box: Steady Cut (برش پایدار)
          ctx.save();
          ctx.fillStyle = '#F8FBFD';
          ctx.strokeStyle = '#D6E3ED';
          ctx.lineWidth = 1.8;
          drawRoundRect(rightBoxX, boxY, boxW, boxH, 8);
          ctx.fill();
          ctx.stroke();

          ctx.direction = 'rtl';
          ctx.fillStyle = '#005A9C';
          ctx.font = '700 32px Anjoman, Tahoma, sans-serif';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.fillText('برش پایدار', rightBoxX + boxW / 2, boxY + 18);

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
          ctx.fillStyle = '#FEF9F6';
          ctx.strokeStyle = '#F0D5C2';
          ctx.lineWidth = 1.8;
          drawRoundRect(leftBoxX, boxY, boxW, boxH, 8);
          ctx.fill();
          ctx.stroke();

          ctx.direction = 'rtl';
          ctx.fillStyle = '#D55E00';
          ctx.font = '700 32px Anjoman, Tahoma, sans-serif';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.fillText('چتر بازتولیدی', leftBoxX + boxW / 2, boxY + 18);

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

          ctx.fillStyle = 'rgba(213, 94, 0, 0.14)';
          ctx.beginPath();
          prevPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
          for (let i = currPts.length - 1; i >= 0; i -= 1) {
            ctx.lineTo(currPts[i][0], currPts[i][1]);
          }
          ctx.closePath();
          ctx.fill();

          ctx.strokeStyle = 'rgba(213, 94, 0, 0.45)';
          ctx.lineWidth = 3;
          ctx.setLineDash([8, 6]);
          ctx.beginPath();
          prevPts.forEach(([x, y], idx) => (idx === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
          ctx.stroke();
          ctx.setLineDash([]);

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
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 04 (Layer 1): Studio Brushed-Steel Cutaway w/ Damped Transverse Motion
     * Tungsten absorber oscillates transversely (↕) with realistic damped phase lag
     * (~115° = 2.0 rad) against bar bending — NOT rigid 180°!
     * -------------------------------------------------------------------- */
    startSolutionCutaway(once = false) {
      const canvas = document.getElementById('solution-cutaway-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');
      let t = once ? 0.35 : 0;

      const drawLeader = (x1, y1, x2, y2, text, active, revealed) => {
        if (!revealed) return;
        const ink = active ? '#005A9C' : '#2C3B45';
        ctx.save();
        ctx.strokeStyle = ink;
        ctx.lineWidth = active ? 2.6 : 1.9;
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();

        // Target dot
        ctx.fillStyle = ink;
        ctx.beginPath();
        ctx.arc(x2, y2, active ? 5.5 : 4.2, 0, Math.PI * 2);
        ctx.fill();

        // Component label (28-30px bold Anjoman)
        ctx.direction = 'rtl';
        ctx.font = active ? '800 30px Anjoman, Tahoma, sans-serif' : '700 28px Anjoman, Tahoma, sans-serif';
        const tw = ctx.measureText(text).width;
        const textY = y1 < y2 ? y1 - 14 : y1 + 14;
        if (active) {
          ctx.fillStyle = '#EEF5FA';
          ctx.strokeStyle = '#C5DCF0';
          ctx.lineWidth = 1.4;
          const bx = x1 - tw / 2 - 16;
          const by = textY - (y1 < y2 ? 36 : 8);
          ctx.fillRect(bx, by, tw + 32, 46);
          ctx.strokeRect(bx, by, tw + 32, 46);
        }
        ctx.fillStyle = ink;
        ctx.textAlign = 'center';
        ctx.textBaseline = y1 < y2 ? 'bottom' : 'top';
        ctx.fillText(text, x1, textY);
        ctx.restore();
      };

      const drawORing = (ox, oy, rx, ry, highlighted) => {
        ctx.save();
        const og = ctx.createRadialGradient(ox - rx * 0.3, oy - ry * 0.3, 1, ox, oy, Math.max(rx, ry));
        if (highlighted) {
          og.addColorStop(0, '#6AB0DE');
          og.addColorStop(0.55, '#005A9C');
          og.addColorStop(1, '#003862');
        } else {
          og.addColorStop(0, '#637683');
          og.addColorStop(0.55, '#2E3B44');
          og.addColorStop(1, '#141C22');
        }
        ctx.fillStyle = og;
        ctx.strokeStyle = '#141C22';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.ellipse(ox, oy, rx, ry, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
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
        const coreActive = step === 1;
        const fluidActive = step === 2;
        const ptfeActive = step === 3;
        const screwActive = step === 4;
        const sensorActive = step === 5;

        // Transverse (vertical ↕) boring bar oscillation + damped tungsten phase lag (~115° = 2.0 rad)
        const omega = 3.2;
        const barDy = (coreActive ? 4.0 : 2.2) * Math.sin(omega * t);
        const coreDy = (coreActive ? 10.5 : 5.5) * Math.sin(omega * t - 2.0);
        const relDy = coreDy - barDy;

        const baseCy = h * 0.5;
        const cy = baseCy + barDy;
        const barX0 = 56;
        const barX1 = w - 92;
        const barHalf = 86;
        const barTop = cy - barHalf;
        const barBot = cy + barHalf;

        const cavX0 = 122;
        const cavX1 = 412;
        const cavHalf = 54;

        // 0. Subtle ambient floor shadow (stays anchored at baseCy)
        ctx.save();
        const shBar = ctx.createRadialGradient((barX0 + barX1) * 0.5, baseCy + barHalf + 26, 20, (barX0 + barX1) * 0.5, baseCy + barHalf + 26, 400);
        shBar.addColorStop(0, 'rgba(20, 28, 34, 0.08)');
        shBar.addColorStop(1, 'rgba(20, 28, 34, 0)');
        ctx.fillStyle = shBar;
        ctx.beginPath();
        ctx.ellipse((barX0 + barX1) * 0.5, baseCy + barHalf + 26, 400, 15, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // 1. Brushed-Steel Chamfered Outer Body w/ Crisp 45° Cross-Hatching
        const outerPath = new Path2D();
        outerPath.moveTo(barX0 + 26, barTop);
        outerPath.lineTo(barX1, barTop);
        outerPath.lineTo(barX1, barBot);
        outerPath.lineTo(barX0 + 26, barBot);
        outerPath.lineTo(barX0, barBot - 24);
        outerPath.lineTo(barX0, barTop + 24);
        outerPath.closePath();

        ctx.save();
        const wallGrad = ctx.createLinearGradient(0, barTop, 0, barBot);
        wallGrad.addColorStop(0.0, '#DCE6EE');
        wallGrad.addColorStop(0.14, '#F5F8FA');
        wallGrad.addColorStop(0.5, '#E9F0F5');
        wallGrad.addColorStop(0.86, '#F4F7FA');
        wallGrad.addColorStop(1.0, '#CDD9E2');
        ctx.fillStyle = wallGrad;
        ctx.fill(outerPath);

        ctx.save();
        ctx.clip(outerPath);
        ctx.strokeStyle = '#BCCBD6';
        ctx.lineWidth = 1.6;
        for (let hx = barX0 - 200; hx < barX1 + 200; hx += 13) {
          ctx.beginPath();
          ctx.moveTo(hx, barTop);
          ctx.lineTo(hx + 180, barBot);
          ctx.stroke();
        }
        ctx.restore();

        // Crisp bevel highlight lines along top/bottom outer edges
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.78)';
        ctx.lineWidth = 2.0;
        ctx.beginPath();
        ctx.moveTo(barX0 + 28, barTop + 3);
        ctx.lineTo(barX1 - 3, barTop + 3);
        ctx.stroke();

        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.8;
        ctx.stroke(outerPath);
        ctx.restore();

        // Precision triangular vermilion/gold TiN carbide insert at nose
        ctx.save();
        ctx.fillStyle = '#D55E00';
        ctx.strokeStyle = '#8F3900';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(barX0 + 24, barTop + 2);
        ctx.lineTo(barX0 + 54, barTop + 2);
        ctx.lineTo(barX0 + 46, barTop + 27);
        ctx.lineTo(barX0 + 18, barTop + 21);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        // Gold TiN edge highlight + Torx dot
        ctx.strokeStyle = '#F59E0B';
        ctx.lineWidth = 1.9;
        ctx.beginPath();
        ctx.moveTo(barX0 + 25, barTop + 3.5);
        ctx.lineTo(barX0 + 52, barTop + 3.5);
        ctx.stroke();
        ctx.fillStyle = '#1C262D';
        ctx.beginPath();
        ctx.arc(barX0 + 36, barTop + 14, 2.8, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        // 2. Concave Machined Cavities (Damper Chamber + Pushrod Bore + Screw Chamber)
        ctx.save();
        const cavGrad = ctx.createLinearGradient(0, cy - cavHalf, 0, cy + cavHalf);
        cavGrad.addColorStop(0.0, '#D4E4EF');
        cavGrad.addColorStop(0.25, '#EFF5F9');
        cavGrad.addColorStop(0.75, '#F8FBFD');
        cavGrad.addColorStop(1.0, '#CBE0EE');
        ctx.fillStyle = cavGrad;
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.4;
        ctx.fillRect(cavX0, cy - cavHalf, cavX1 - cavX0, cavHalf * 2);
        ctx.strokeRect(cavX0, cy - cavHalf, cavX1 - cavX0, cavHalf * 2);

        // Pushrod bore
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(cavX1, cy - 15, 250, 30);
        ctx.strokeRect(cavX1, cy - 15, 250, 30);

        // Rear screw & thrust chamber
        ctx.fillRect(cavX1 + 250, cy - 38, barX1 - (cavX1 + 250), 76);
        ctx.strokeRect(cavX1 + 250, cy - 38, barX1 - (cavX1 + 250), 76);
        ctx.restore();

        // Clamping plane indicator (subtle dashed vertical line)
        const clampX = 568;
        ctx.save();
        ctx.strokeStyle = 'rgba(213, 94, 0, 0.52)';
        ctx.setLineDash([8, 6]);
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        ctx.moveTo(clampX, barTop - 22);
        ctx.lineTo(clampX, barBot + 22);
        ctx.stroke();
        ctx.restore();

        // 3. Translucent Silicone PDMS Fluid Layer (Step 2 highlight)
        ctx.save();
        ctx.fillStyle = fluidActive ? 'rgba(0, 90, 156, 0.28)' : 'rgba(70, 139, 185, 0.17)';
        ctx.fillRect(cavX0 + 2, cy - cavHalf + 2, cavX1 - cavX0 - 4, cavHalf * 2 - 4);
        if (fluidActive) {
          ctx.strokeStyle = 'rgba(0, 90, 156, 0.45)';
          ctx.lineWidth = 2.0;
          ctx.strokeRect(cavX0 + 4, cy - cavHalf + 4, cavX1 - cavX0 - 8, cavHalf * 2 - 8);
        }
        ctx.restore();

        // 4. PTFE Guide Sleeve Pads (0.75 mm radial clearance, Step 3 highlight)
        const padCoords = [
          [cavX0 + 40, cy - cavHalf + 2, 54, 10],
          [cavX1 - 96, cy - cavHalf + 2, 54, 10],
          [cavX0 + 40, cy + cavHalf - 12, 54, 10],
          [cavX1 - 96, cy + cavHalf - 12, 54, 10]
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

        // 5. Heavy Metallic Tungsten Core (Transverse ↕ w/ Realistic ~115° Damped Phase Lag!)
        const coreX = cavX0 + 44;
        const coreW = cavX1 - cavX0 - 94;
        const coreHalf = 32;
        const coreCy = baseCy + coreDy;

        // Radial Viton/FKM elastomer O-rings compressing/expanding VERTICALLY with relDy!
        const topGap = Math.max(8, (coreCy - coreHalf) - (cy - cavHalf));
        const botGap = Math.max(8, (cy + cavHalf) - (coreCy + coreHalf));
        const topRingRy = Math.max(5.5, Math.min(11.5, topGap * 0.50));
        const botRingRy = Math.max(5.5, Math.min(11.5, botGap * 0.50));
        const topRingRx = 9.5 + (9.5 - topRingRy) * 0.45;
        const botRingRx = 9.5 + (9.5 - botRingRy) * 0.45;

        drawORing(cavX0 + 28, (cy - cavHalf) + topRingRy + 1, topRingRx, topRingRy, fluidActive);
        drawORing(cavX0 + 28, (cy + cavHalf) - botRingRy - 1, botRingRx, botRingRy, fluidActive);
        drawORing(cavX1 - 32, (cy - cavHalf) + topRingRy + 1, topRingRx, topRingRy, fluidActive);
        drawORing(cavX1 - 32, (cy + cavHalf) - botRingRy - 1, botRingRx, botRingRy, fluidActive);

        // Brushed cylindrical metallic Tungsten (W-Ni-Fe) absorber mass
        ctx.save();
        const coreGrad = ctx.createLinearGradient(0, coreCy - coreHalf, 0, coreCy + coreHalf);
        if (coreActive) {
          coreGrad.addColorStop(0.0, '#8A4F10');
          coreGrad.addColorStop(0.24, '#D98A36');
          coreGrad.addColorStop(0.42, '#F7D29A');
          coreGrad.addColorStop(0.72, '#C07222');
          coreGrad.addColorStop(1.0, '#73400A');
        } else {
          coreGrad.addColorStop(0.0, '#364550');
          coreGrad.addColorStop(0.24, '#6A7E8C');
          coreGrad.addColorStop(0.42, '#B6C5D0');
          coreGrad.addColorStop(0.72, '#536674');
          coreGrad.addColorStop(1.0, '#2B3842');
        }
        ctx.fillStyle = coreGrad;
        ctx.beginPath();
        ctx.rect(coreX, coreCy - coreHalf, coreW, coreHalf * 2);
        ctx.fill();

        // Subtle diamond knurl texture inside tungsten core
        ctx.save();
        ctx.clip();
        ctx.strokeStyle = coreActive ? 'rgba(28, 38, 45, 0.14)' : 'rgba(255, 255, 255, 0.16)';
        ctx.lineWidth = 1.2;
        for (let cx0 = coreX - 100; cx0 < coreX + coreW + 100; cx0 += 14) {
          ctx.beginPath();
          ctx.moveTo(cx0, coreCy - coreHalf);
          ctx.lineTo(cx0 + 64, coreCy + coreHalf);
          ctx.moveTo(cx0 + 64, coreCy - coreHalf);
          ctx.lineTo(cx0, coreCy + coreHalf);
          ctx.stroke();
        }
        ctx.restore();

        ctx.strokeStyle = coreActive ? '#005A9C' : '#1C262D';
        ctx.lineWidth = coreActive ? 3.2 : 2.5;
        ctx.strokeRect(coreX, coreCy - coreHalf, coreW, coreHalf * 2);

        // Crisp VERTICAL (↕) transverse oscillation arrow centered on tungsten core on Step 1
        if (coreActive) {
          const axMid = coreX + coreW * 0.5;
          ctx.fillStyle = 'rgba(255, 255, 255, 0.92)';
          ctx.fillRect(axMid - 14, coreCy - 24, 28, 48);
          ctx.strokeStyle = '#005A9C';
          ctx.lineWidth = 2.8;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(axMid, coreCy - 19);
          ctx.lineTo(axMid, coreCy + 19);
          ctx.moveTo(axMid - 7, coreCy - 11);
          ctx.lineTo(axMid, coreCy - 19);
          ctx.lineTo(axMid + 7, coreCy - 11);
          ctx.moveTo(axMid - 7, coreCy + 11);
          ctx.lineTo(axMid, coreCy + 19);
          ctx.lineTo(axMid + 7, coreCy + 11);
          ctx.stroke();
        }
        ctx.restore();

        // 6. Brushed-Steel Axial Pushrod + 51102 Thrust Bearing + M16×1.5 Preload Screw
        const screwStroke = screwActive ? '#005A9C' : '#1C262D';
        const rodShift = screwActive ? -4 * (0.5 + 0.5 * Math.sin(t * 3.0)) : 0;

        ctx.save();
        // Cavity compression end plate
        ctx.fillStyle = '#C9D6E0';
        ctx.strokeStyle = screwStroke;
        ctx.lineWidth = 2;
        ctx.fillRect(cavX1 - 14 + rodShift, cy - 42, 12, 84);
        ctx.strokeRect(cavX1 - 14 + rodShift, cy - 42, 12, 84);

        // Metallic shaded pushrod
        const rodGrad = ctx.createLinearGradient(0, cy - 11, 0, cy + 11);
        rodGrad.addColorStop(0, '#516574');
        rodGrad.addColorStop(0.38, '#E6EEF3');
        rodGrad.addColorStop(1, '#4C5F6E');
        ctx.fillStyle = screwActive ? '#468BB9' : rodGrad;
        ctx.fillRect(cavX1 - 2 + rodShift, cy - 11, 266, 22);
        ctx.strokeRect(cavX1 - 2 + rodShift, cy - 11, 266, 22);

        // 51102 Thrust ball-bearing housing
        const brX = cavX1 + 264;
        ctx.fillStyle = '#E4EBF0';
        ctx.fillRect(brX, cy - 33, 28, 66);
        ctx.strokeRect(brX, cy - 33, 28, 66);
        ctx.fillStyle = screwStroke;
        ctx.beginPath();
        ctx.arc(brX + 14, cy - 20, 7, 0, Math.PI * 2);
        ctx.arc(brX + 14, cy + 20, 7, 0, Math.PI * 2);
        ctx.fill();

        // Threaded M16×1.5 preload screw
        const scX = brX + 28;
        const scW = barX1 - scX - 8;
        const scGrad = ctx.createLinearGradient(0, cy - 24, 0, cy + 24);
        scGrad.addColorStop(0, screwActive ? '#7CB5DC' : '#8A9DAA');
        scGrad.addColorStop(0.4, screwActive ? '#D9EDF8' : '#EBF1F5');
        scGrad.addColorStop(1, screwActive ? '#5693BE' : '#738796');
        ctx.fillStyle = scGrad;
        ctx.fillRect(scX, cy - 24, scW, 48);
        ctx.strokeRect(scX, cy - 24, scW, 48);
        ctx.strokeStyle = screwStroke;
        ctx.lineWidth = 1.6;
        for (let tx = scX + 12; tx < scX + scW - 10; tx += 13) {
          ctx.beginPath();
          ctx.moveTo(tx, cy - 24);
          ctx.lineTo(tx - 6, cy + 24);
          ctx.stroke();
        }
        ctx.restore();

        // 7. Rear-Flange IP67 Sensor Housing
        ctx.save();
        const senGrad = ctx.createLinearGradient(0, cy - 36, 0, cy + 36);
        senGrad.addColorStop(0, sensorActive ? '#156599' : '#25333E');
        senGrad.addColorStop(0.4, sensorActive ? '#468BB9' : '#4C6170');
        senGrad.addColorStop(1, sensorActive ? '#003C6B' : '#1A252D');
        ctx.fillStyle = senGrad;
        ctx.strokeStyle = '#141C22';
        ctx.lineWidth = 2.4;
        ctx.fillRect(barX1 + 2, cy - 36, 38, 72);
        ctx.strokeRect(barX1 + 2, cy - 36, 38, 72);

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

        // Progressive Component-Name-Only Persian Callouts (28-30px bold)
        drawLeader(200, 130, coreX + coreW * 0.45, coreCy - coreHalf, 'هسته تنگستن', coreActive, step >= 1);
        drawLeader(236, 548, cavX0 + 28, (cy + cavHalf) - botRingRy, 'روغن سیلیکون و آب‌بند', fluidActive, step >= 2);
        drawLeader(468, 130, cavX1 - 69, cy - cavHalf + 6, 'بوش راهنمای تفلونی', ptfeActive, step >= 3);
        drawLeader(735, 548, cavX1 + 318, cy + 24, 'پیچ پیش‌بار', screwActive, step >= 4);
        drawLeader(815, 130, barX1 + 21, cy - 36, 'شتاب‌سنج عقبی', sensorActive, step >= 5);

        ctx.restore();
        t += 0.028;
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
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
          if (this.frfMorphRaf) {
            cancelAnimationFrame(this.frfMorphRaf);
            this.frfMorphRaf = null;
          }
          this.frfMorph = 1;
          this.currentTurns = parseFloat(slider.value);
          updateAndDraw();
        });

        optBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          if (this.frfMorphRaf) {
            cancelAnimationFrame(this.frfMorphRaf);
            this.frfMorphRaf = null;
          }
          this.frfMorph = 1;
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
      const pad = { top: 48, right: 26, bottom: 90, left: 112 };
      const plotW = w - pad.left - pad.right;
      const plotH = h - pad.top - pad.bottom;

      const xOf = (f) => pad.left + ((f - fMin) / (fMax - fMin)) * plotW;
      const yOf = (val) => pad.top + plotH - (Math.min(yMax, val) / yMax) * plotH;

      const morph = Math.max(0, Math.min(1, this.frfMorph));
      let peakUnc = 0;
      let fPeakUnc = dyn.f1;
      let peakSavd = 0;
      let fPeakSavd = fdHz;
      const ptsUnc = [];
      const ptsSavd = [];

      for (let f = fMin; f <= fMax; f += 0.5) {
        const hu = evalFrfMagUmPerN(f, dyn, fdHz, dyn.zetaNom, false);
        const hs = evalFrfMagUmPerN(f, dyn, fdHz, dyn.zetaNom, true);
        const hDraw = hu + (hs - hu) * morph;
        if (hu > peakUnc) {
          peakUnc = hu;
          fPeakUnc = f;
        }
        if (hs > peakSavd) {
          peakSavd = hs;
          fPeakSavd = f;
        }
        ptsUnc.push([xOf(f), yOf(hu)]);
        ptsSavd.push([xOf(f), yOf(hDraw)]);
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
      ctx.lineWidth = 2.6;
      ctx.beginPath();
      ctx.moveTo(pad.left, pad.top);
      ctx.lineTo(pad.left, pad.top + plotH);
      ctx.lineTo(pad.left + plotW, pad.top + plotH);
      ctx.stroke();

      // Axis Ticks (30px bold AAA Anjoman Persian digits)
      ctx.fillStyle = '#2C3B45';
      ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      for (let yv = 2; yv <= 6; yv += 2) {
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
      ctx.fillStyle = '#141C22';
      ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
      ctx.fillText('بسامد (هرتز)', pad.left + plotW / 2, pad.top + plotH + 50);
      ctx.restore();

      ctx.save();
      ctx.translate(16, pad.top + plotH / 2);
      ctx.rotate(-Math.PI / 2);
      ctx.direction = 'rtl';
      ctx.fillStyle = '#141C22';
      ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      ctx.fillText('دامنه پاسخ (میکرومتر بر نیوتن)', 0, 0);
      ctx.restore();

      // Vertical marker at tuned absorber frequency f_d + Tuned Readout Pill
      const fdX = xOf(fdHz);
      ctx.save();
      ctx.strokeStyle = '#7A8E9B';
      ctx.setLineDash([5, 6]);
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.moveTo(fdX, pad.top);
      ctx.lineTo(fdX, pad.top + plotH);
      ctx.stroke();
      ctx.setLineDash([]);

      const fdLabel = `${this.toFaDigits(fdHz.toFixed(1))} هرتز`;
      ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
      ctx.direction = 'rtl';
      const fdW = ctx.measureText(fdLabel).width + 22;
      const fdPillX = Math.max(pad.left + 6, Math.min(pad.left + plotW - fdW - 6, fdX - fdW * 0.5));
      const fdPillY = 4;
      ctx.fillStyle = '#EEF5FA';
      ctx.strokeStyle = '#B8D4E8';
      ctx.lineWidth = 1.6;
      ctx.fillRect(fdPillX, fdPillY, fdW, 38);
      ctx.strokeRect(fdPillX, fdPillY, fdW, 38);
      ctx.fillStyle = '#005A9C';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(fdLabel, fdPillX + fdW * 0.5, fdPillY + 20);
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

      // Peak dot on Mirasa curve (tracks morphed curve height cleanly)
      const shownPeakY = yOf(peakUnc + (peakSavd - peakUnc) * morph);
      const shownPeakX = morph > 0.65 ? xOf(fPeakSavd) : xOf(fPeakUnc + (fPeakSavd - fPeakUnc) * morph);
      ctx.fillStyle = '#005A9C';
      ctx.beginPath();
      ctx.arc(shownPeakX, shownPeakY, 7.5, 0, Math.PI * 2);
      ctx.fill();

      // Live downward peak-reduction arrow + Persian badge (fades in during morph 0.35 -> 1)
      const calloutAlpha = Math.max(0, Math.min(1, (morph - 0.35) / 0.65));
      if (calloutAlpha > 0.02 && peakUnc - peakSavd > 0.5) {
        const ax = xOf(fPeakUnc) + 28;
        const ayTop = yOf(peakUnc) + 6;
        const ayBot = yOf(peakSavd) - 4;
        const isGood = redPct >= 72;
        const cInk = isGood ? '#1B7A4A' : '#C05100';
        const cBg = isGood ? '#F2F9F5' : '#FDF6F0';
        const cBd = isGood ? '#B7DCC8' : '#ECC7AC';

        ctx.save();
        ctx.globalAlpha = calloutAlpha;
        // Vertical dashed reference from damped peak level to arrow bottom
        ctx.strokeStyle = cInk;
        ctx.lineWidth = 3.0;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(ax, ayTop);
        ctx.lineTo(ax, ayBot);
        // Downward arrowhead
        ctx.moveTo(ax - 7, ayBot - 11);
        ctx.lineTo(ax, ayBot);
        ctx.lineTo(ax + 7, ayBot - 11);
        ctx.stroke();

        // Crisp reduction badge right next to the arrow
        const redTxt = `افت ${this.toFaDigits(redPct.toFixed(1))}٪`;
        ctx.direction = 'rtl';
        ctx.font = '800 28px Anjoman, Tahoma, sans-serif';
        const bw = ctx.measureText(redTxt).width + 24;
        const bh = 42;
        const bx = Math.min(pad.left + plotW - bw - 8, ax + 14);
        const by = (ayTop + ayBot) * 0.5 - bh * 0.5 + 18;
        ctx.fillStyle = cBg;
        ctx.strokeStyle = cBd;
        ctx.lineWidth = 1.8;
        ctx.fillRect(bx, by, bw, bh);
        ctx.strokeRect(bx, by, bw, bh);
        ctx.fillStyle = cInk;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(redTxt, bx + bw * 0.5, by + bh * 0.5 + 1);
        ctx.restore();
      }

      // 2-Line 100% Persian Legend (30px bold AAA)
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
      ctx.moveTo(swatchL, pad.top + 68);
      ctx.lineTo(swatchR, pad.top + 68);
      ctx.stroke();

      ctx.direction = 'rtl';
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
      ctx.fillStyle = '#C05100';
      ctx.fillText(`بدون میراگر (${this.toFaDigits(peakUnc.toFixed(2))})`, textX, pad.top + 28);
      ctx.fillStyle = '#005A9C';
      ctx.fillText(`میراسا (${this.toFaDigits(peakSavd.toFixed(2))})`, textX, pad.top + 68);
      ctx.restore();

      ctx.restore();
    }

    /* --------------------------------------------------------------------
     * SLIDE 06: 100% Pure Persian Step-Animated Grouped Bar Chart
     * -------------------------------------------------------------------- */
    startMarketChart(once = false) {
      const canvas = document.getElementById('market-sizing-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      const groups = [
        { label: 'بازار کل', direct: 110.4, directTxt: '۱۱۰.۴', list: 476.0, listTxt: '۴۷۶' },
        { label: 'بازار در دسترس', direct: 55.2, directTxt: '۵۵.۲', list: 238.0, listTxt: '۲۳۸' },
        { label: 'سهم سه‌ساله', direct: 11.0, directTxt: '۱۱', list: 51.0, listTxt: '۵۱' }
      ];

      const topRoundedRect = (x, y, width, height, r) => {
        const path = new Path2D();
        if (height <= 0.5) return path;
        const rad = Math.min(r, width * 0.5, height);
        path.moveTo(x, y + height);
        path.lineTo(x, y + rad);
        path.quadraticCurveTo(x, y, x + rad, y);
        path.lineTo(x + width - rad, y);
        path.quadraticCurveTo(x + width, y, x + width, y + rad);
        path.lineTo(x + width, y + height);
        path.closePath();
        return path;
      };

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-06') return;

        for (let i = 0; i < groups.length; i += 1) {
          const target = this.marketStep >= i + 1 ? 1 : 0;
          const diff = target - this.marketProgress[i];
          if (Math.abs(diff) < 0.004) {
            this.marketProgress[i] = target;
          } else {
            this.marketProgress[i] += diff * 0.14;
          }
        }

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 946;
        const h = canvas.clientHeight || 680;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        const isCompact = h < 460;
        const pad = isCompact
          ? { top: 68, right: 24, bottom: 56, left: 86 }
          : { top: 104, right: 28, bottom: 92, left: 102 };
        const fsTick = isCompact ? 24 : 30;
        const fsUnit = isCompact ? 24 : 30;
        const fsLeg = isCompact ? 24 : 30;
        const fsX = isCompact ? 24 : 30;
        const fsVal = isCompact ? 24 : 30;
        const plotW = w - pad.left - pad.right;
        const plotH = h - pad.top - pad.bottom;
        const yMax = 540;
        const yOf = (val) => pad.top + plotH - (val / yMax) * plotH;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.direction = 'ltr';
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // Horizontal reference gridlines & Persian Y-axis ticks
        const yTicks = [0, 100, 200, 300, 400, 500];
        ctx.font = `600 ${fsTick}px Anjoman, Tahoma, sans-serif`;
        ctx.textBaseline = 'middle';
        yTicks.forEach((yv) => {
          const yy = yOf(yv);
          if (yv > 0) {
            ctx.strokeStyle = '#E6ECF0';
            ctx.lineWidth = 1.6;
            ctx.beginPath();
            ctx.moveTo(pad.left, yy);
            ctx.lineTo(pad.left + plotW, yy);
            ctx.stroke();
          }
          ctx.fillStyle = '#2C3B45';
          ctx.textAlign = 'right';
          ctx.fillText(this.toFaDigits(String(yv)), pad.left - 16, yy);
        });

        // Baseline & left axis
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(pad.left, pad.top);
        ctx.lineTo(pad.left, pad.top + plotH);
        ctx.lineTo(pad.left + plotW, pad.top + plotH);
        ctx.stroke();

        // Y-axis unit label (top-left)
        const legY = isCompact ? 30 : 42;
        ctx.save();
        ctx.direction = 'rtl';
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.font = `700 ${fsUnit}px Anjoman, Tahoma, sans-serif`;
        ctx.fillStyle = '#2C3B45';
        ctx.fillText('میلیارد تومان', isCompact ? 14 : 18, legY);
        ctx.restore();

        // Top-right 2-series horizontal legend
        const swW = isCompact ? 24 : 28;
        const swH = isCompact ? 20 : 22;
        const rightEdge = pad.left + plotW - 4;

        ctx.save();
        ctx.fillStyle = '#005A9C';
        ctx.fillRect(rightEdge - swW, legY - swH / 2, swW, swH);

        ctx.direction = 'rtl';
        ctx.textAlign = 'right';
        ctx.textBaseline = 'middle';
        ctx.font = `700 ${fsLeg}px Anjoman, Tahoma, sans-serif`;
        ctx.fillStyle = '#141C22';
        const lblDirect = 'کف فروش مستقیم';
        const lblDirectX = rightEdge - swW - 10;
        ctx.fillText(lblDirect, lblDirectX, legY);

        const lblDirectW = ctx.measureText(lblDirect).width;
        const sw2Right = lblDirectX - lblDirectW - (isCompact ? 24 : 28);
        const sw2Left = sw2Right - swW;
        const sw2Top = legY - swH / 2;

        ctx.save();
        const swPath = new Path2D();
        swPath.rect(sw2Left, sw2Top, swW, swH);
        ctx.fillStyle = '#FDF2EB';
        ctx.fill(swPath);
        ctx.clip(swPath);
        ctx.strokeStyle = '#C45300';
        ctx.lineWidth = 2.4;
        for (let hx = sw2Left - swH; hx <= sw2Right + swH; hx += 8) {
          ctx.beginPath();
          ctx.moveTo(hx, sw2Top + swH);
          ctx.lineTo(hx + swH, sw2Top);
          ctx.stroke();
        }
        ctx.restore();
        ctx.strokeStyle = '#C45300';
        ctx.lineWidth = 2.4;
        ctx.strokeRect(sw2Left, sw2Top, swW, swH);

        ctx.fillStyle = '#141C22';
        ctx.fillText('سقف نرخ لیست', sw2Left - 10, legY);
        ctx.restore();

        // Grouped Bars (RTL Funnel: right = بازار کل, middle = بازار در دسترس, left = سهم سه‌ساله)
        const baseY = pad.top + plotH;
        const barW = isCompact ? 64 : 74;
        const barGap = isCompact ? 14 : 18;

        groups.forEach((g, idx) => {
          const cx = pad.left + plotW * ((5 - idx * 2) / 6);
          const p = Math.max(0, Math.min(1, this.marketProgress[idx]));
          const ease = 1 - Math.pow(1 - p, 3);

          // X-axis group label (always visible cleanly once chart is shown)
          ctx.save();
          ctx.direction = 'rtl';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.font = `800 ${fsX}px Anjoman, Tahoma, sans-serif`;
          ctx.fillStyle = this.marketStep >= idx + 1 ? '#141C22' : '#9AA9B3';
          ctx.fillText(g.label, cx, baseY + (isCompact ? 16 : 22));
          ctx.restore();

          if (ease <= 0.005) return;

          const directVal = g.direct * ease;
          const listVal = g.list * ease;
          const xDirect = cx + barGap / 2;
          const xList = cx - barGap / 2 - barW;
          const yDirect = yOf(directVal);
          const yList = yOf(listVal);
          const hDirect = baseY - yDirect;
          const hList = baseY - yList;

          // Direct B2B Bar (Solid #005A9C)
          const directPath = topRoundedRect(xDirect, yDirect, barW, hDirect, 6);
          ctx.fillStyle = '#005A9C';
          ctx.fill(directPath);

          // Channel List Ceiling Bar (Hatched #C45300)
          const listPath = topRoundedRect(xList, yList, barW, hList, 6);
          ctx.save();
          ctx.fillStyle = '#FDF2EB';
          ctx.fill(listPath);
          ctx.clip(listPath);
          ctx.strokeStyle = 'rgba(196, 83, 0, 0.52)';
          ctx.lineWidth = 2.4;
          for (let hy = baseY + barW; hy >= yList - barW; hy -= 14) {
            ctx.beginPath();
            ctx.moveTo(xList - 4, hy);
            ctx.lineTo(xList + barW + 4, hy - barW);
            ctx.stroke();
          }
          ctx.restore();
          ctx.strokeStyle = '#C45300';
          ctx.lineWidth = 2.6;
          ctx.stroke(listPath);

          // Value labels cleanly above each bar (WCAG AAA inks)
          ctx.save();
          ctx.globalAlpha = Math.min(1, ease * 1.15);
          ctx.textAlign = 'center';
          ctx.textBaseline = 'bottom';
          ctx.font = `800 ${fsVal}px Anjoman, Tahoma, sans-serif`;

          ctx.fillStyle = '#005A9C';
          ctx.fillText(g.directTxt, xDirect + barW / 2, yDirect - (isCompact ? 7 : 10));

          ctx.fillStyle = '#9A3E00';
          ctx.fillText(g.listTxt, xList + barW / 2, yList - (isCompact ? 7 : 10));
          ctx.restore();
        });

        ctx.restore();
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 06 Layer 2: Stylized Iran Beachhead Map (Tehran–Alborz + Ph3)
     * -------------------------------------------------------------------- */
    startIranBeachheadMap(once = false) {
      const canvas = document.getElementById('iran-beachhead-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      const iranPoly = [
        [44.8, 39.7], [45.5, 38.9], [46.5, 38.9], [48.0, 39.6], [48.9, 38.4],
        [49.4, 37.5], [50.2, 37.2], [51.4, 36.65], [52.6, 36.7], [53.9, 36.85], [53.95, 37.45],
        [55.2, 37.9], [56.5, 38.2], [58.5, 37.9], [60.3, 36.7], [61.2, 35.6],
        [60.6, 34.4], [60.9, 33.4], [60.6, 32.0], [61.7, 30.8], [60.9, 29.9],
        [62.5, 29.3], [63.3, 27.1], [61.5, 25.2], [60.6, 25.3], [58.9, 25.5],
        [57.8, 25.7], [57.1, 26.6], [56.3, 27.18], [55.2, 26.7], [53.8, 26.8],
        [52.5, 27.5], [50.8, 28.95], [50.1, 30.1], [48.9, 30.05], [48.0, 30.5],
        [47.7, 31.8], [46.2, 33.0], [45.5, 34.3], [46.0, 35.4], [45.2, 36.3],
        [44.8, 37.2], [44.2, 38.2], [44.1, 39.4]
      ];

      const tehranGeo = [51.25, 35.75];
      const expansions = [
        { name: 'اراک', lon: 49.69, lat: 34.09, dx: -18, dy: 0, align: 'right', ctrlLon: 50.15, ctrlLat: 35.25 },
        { name: 'اصفهان', lon: 51.67, lat: 32.65, dx: 16, dy: 6, align: 'left', ctrlLon: 52.6, ctrlLat: 34.1 },
        { name: 'اهواز', lon: 48.67, lat: 31.32, dx: -18, dy: 12, align: 'right', ctrlLon: 49.1, ctrlLat: 33.4 }
      ];

      const roundedRect = (x, y, rw, rh, rad) => {
        const p = new Path2D();
        p.moveTo(x + rad, y);
        p.lineTo(x + rw - rad, y);
        p.quadraticCurveTo(x + rw, y, x + rw, y + rad);
        p.lineTo(x + rw, y + rh - rad);
        p.quadraticCurveTo(x + rw, y + rh, x + rw - rad, y + rh);
        p.lineTo(x + rad, y + rh);
        p.quadraticCurveTo(x, y + rh, x, y + rh - rad);
        p.lineTo(x, y + rad);
        p.quadraticCurveTo(x, y, x + rad, y);
        p.closePath();
        return p;
      };

      const reducedMotion = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

      const draw = (now) => {
        if (this.activeSlideId !== 'SLIDE-06') return;
        if (!once && this.marketStep < 4) {
          this.rafIds.push(requestAnimationFrame(draw));
          return;
        }

        const tNow = now || performance.now();
        if (once || reducedMotion) {
          this.iranMapProgress = 1;
        } else {
          const diff = 1 - this.iranMapProgress;
          this.iranMapProgress = Math.abs(diff) < 0.004 ? 1 : this.iranMapProgress + diff * 0.085;
        }
        const ease = 1 - Math.pow(1 - Math.max(0, Math.min(1, this.iranMapProgress)), 3);

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 946;
        const h = canvas.clientHeight || 680;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        const isCompact = h < 460;
        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.direction = 'ltr';
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // Geo projection box on left (~54% width)
        const lonMin = 44.0, lonMax = 63.5;
        const latMin = 25.0, latMax = 39.8;
        const geoAspect = ((lonMax - lonMin) * 0.843) / (latMax - latMin);

        const mapBoxX = isCompact ? 16 : 10;
        const mapBoxY = isCompact ? 14 : 52;
        const mapBoxW = isCompact ? w * 0.44 : w * 0.54;
        const mapBoxH = isCompact ? h - 28 : h - 104;

        let drawW = mapBoxW;
        let drawH = drawW / geoAspect;
        if (drawH > mapBoxH) {
          drawH = mapBoxH;
          drawW = drawH * geoAspect;
        }
        const offX = mapBoxX + (mapBoxW - drawW) / 2;
        const offY = mapBoxY + (mapBoxH - drawH) / 2;

        const proj = (lon, lat) => [
          offX + ((lon - lonMin) / (lonMax - lonMin)) * drawW,
          offY + ((latMax - lat) / (latMax - latMin)) * drawH
        ];

        // Smooth Iran silhouette path
        const pts = iranPoly.map(([lo, la]) => proj(lo, la));
        const mapPath = new Path2D();
        const firstMidX = (pts[pts.length - 1][0] + pts[0][0]) / 2;
        const firstMidY = (pts[pts.length - 1][1] + pts[0][1]) / 2;
        mapPath.moveTo(firstMidX, firstMidY);
        for (let i = 0; i < pts.length; i += 1) {
          const next = pts[(i + 1) % pts.length];
          const midX = (pts[i][0] + next[0]) / 2;
          const midY = (pts[i][1] + next[1]) / 2;
          mapPath.quadraticCurveTo(pts[i][0], pts[i][1], midX, midY);
        }
        mapPath.closePath();

        // Subtle shadow + crisp editorial fill & border
        ctx.save();
        ctx.fillStyle = '#EEF4F9';
        ctx.strokeStyle = '#8FA6B7';
        ctx.lineWidth = isCompact ? 2.2 : 2.8;
        ctx.lineJoin = 'round';
        ctx.fill(mapPath);
        ctx.stroke(mapPath);
        ctx.restore();

        // Subtle geographic grid dots inside Iran
        ctx.save();
        ctx.clip(mapPath);
        ctx.fillStyle = 'rgba(0, 90, 156, 0.08)';
        const gridStep = isCompact ? 26 : 34;
        for (let gx = offX; gx <= offX + drawW; gx += gridStep) {
          for (let gy = offY; gy <= offY + drawH; gy += gridStep) {
            ctx.beginPath();
            ctx.arc(gx, gy, 1.5, 0, Math.PI * 2);
            ctx.fill();
          }
        }
        ctx.restore();

        const [thX, thY] = proj(tehranGeo[0], tehranGeo[1]);

        // Animated curved dashed expansion arcs (Tehran–Alborz -> Arak / Isfahan / Ahvaz)
        const fsCity = isCompact ? 22 : 28;
        expansions.forEach((city) => {
          const [cx, cy] = proj(city.lon, city.lat);
          const [kx, ky] = proj(city.ctrlLon, city.ctrlLat);

          if (ease > 0.02) {
            ctx.save();
            ctx.strokeStyle = '#9A3E00';
            ctx.lineWidth = isCompact ? 2.2 : 2.8;
            ctx.lineCap = 'round';
            ctx.setLineDash(isCompact ? [6, 5] : [8, 6]);
            ctx.beginPath();
            const segs = 28;
            const maxSeg = Math.max(1, Math.round(segs * ease));
            for (let s = 0; s <= maxSeg; s += 1) {
              const u = (s / segs);
              const inv = 1 - u;
              const px = inv * inv * thX + 2 * inv * u * kx + u * u * cx;
              const py = inv * inv * thY + 2 * inv * u * ky + u * u * cy;
              if (s === 0) ctx.moveTo(px, py);
              else ctx.lineTo(px, py);
            }
            ctx.stroke();
            ctx.restore();
          }

          // Expansion city ring node
          const nodeAlpha = Math.max(0, Math.min(1, (ease - 0.35) / 0.5));
          if (nodeAlpha > 0.02) {
            ctx.save();
            ctx.globalAlpha = nodeAlpha;
            ctx.fillStyle = '#FFFFFF';
            ctx.strokeStyle = '#9A3E00';
            ctx.lineWidth = isCompact ? 2.4 : 3;
            ctx.beginPath();
            ctx.arc(cx, cy, isCompact ? 5.5 : 7.5, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.direction = 'rtl';
            ctx.textAlign = city.align;
            ctx.textBaseline = 'middle';
            ctx.font = `700 ${fsCity}px Anjoman, Tahoma, sans-serif`;
            ctx.fillStyle = '#2C3B45';
            ctx.fillText(city.name, cx + (isCompact ? city.dx * 0.85 : city.dx), cy + (isCompact ? city.dy * 0.8 : city.dy));
            ctx.restore();
          }
        });

        // Pulsing blue radar rings on Tehran–Alborz focal zone
        if (once || reducedMotion) {
          ctx.save();
          ctx.fillStyle = 'rgba(0, 90, 156, 0.14)';
          ctx.beginPath();
          ctx.arc(thX, thY, isCompact ? 24 : 34, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = 'rgba(0, 90, 156, 0.45)';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(thX, thY, isCompact ? 16 : 22, 0, Math.PI * 2);
          ctx.stroke();
          ctx.restore();
        } else {
          const cycle = ((tNow - this.iranMapPulseT0) % 2400) / 2400;
          [0, 0.5].forEach((offset) => {
            const ph = (cycle + offset) % 1;
            const rad = 11 + ph * 34;
            const alpha = (1 - ph) * 0.55;
            ctx.save();
            ctx.strokeStyle = `rgba(0, 90, 156, ${alpha.toFixed(3)})`;
            ctx.lineWidth = 2.6;
            ctx.beginPath();
            ctx.arc(thX, thY, rad, 0, Math.PI * 2);
            ctx.stroke();
            ctx.restore();
          });
        }

        // Tehran–Alborz focal pin
        ctx.save();
        ctx.fillStyle = '#005A9C';
        ctx.beginPath();
        ctx.arc(thX, thY, isCompact ? 7.5 : 10, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = '#FFFFFF';
        ctx.lineWidth = isCompact ? 2.5 : 3.2;
        ctx.stroke();
        ctx.restore();

        // Right-side callout cards
        const cardX = isCompact ? w * 0.465 : w * 0.57;
        const cardW = w - cardX - 8;
        const c1Y = isCompact ? 26 : 114;
        const c1H = isCompact ? 196 : 276;
        const c2Y = isCompact ? c1Y + c1H + 18 : c1Y + c1H + 34;
        const c2H = isCompact ? 104 : 144;

        // Clean blue elbow leader line from Tehran–Alborz pin to Card 1
        ctx.save();
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = isCompact ? 2.2 : 2.6;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        const kneeY = isCompact ? Math.max(c1Y + 42, thY - 12) : thY - 22;
        ctx.beginPath();
        ctx.moveTo(thX + (isCompact ? 10 : 12), thY - (isCompact ? 4 : 6));
        ctx.lineTo(thX + (isCompact ? 28 : 42), kneeY);
        ctx.lineTo(cardX, kneeY);
        ctx.stroke();
        ctx.restore();

        // Card 1: Phase 1 & 2 Tehran–Alborz Beachhead
        const c1Path = roundedRect(cardX, c1Y, cardW, c1H, 10);
        ctx.save();
        ctx.fillStyle = '#F3F8FC';
        ctx.fill(c1Path);
        ctx.strokeStyle = '#005A9C';
        ctx.lineWidth = 2;
        ctx.stroke(c1Path);
        // Right accent bar
        ctx.fillStyle = '#005A9C';
        ctx.fillRect(cardX + cardW - 7, c1Y, 7, c1H);

        const c1R = cardX + cardW - 22;
        ctx.direction = 'rtl';
        ctx.textAlign = 'right';
        ctx.textBaseline = 'top';

        ctx.fillStyle = '#005A9C';
        ctx.font = `800 ${isCompact ? 24 : 30}px Anjoman, Tahoma, sans-serif`;
        ctx.fillText('فاز ۱ و ۲: تهران و البرز', c1R, c1Y + (isCompact ? 18 : 26));

        ctx.fillStyle = '#141C22';
        ctx.font = `800 ${isCompact ? 22 : 28}px Anjoman, Tahoma, sans-serif`;
        ctx.fillText('۳۵ تا ۴۰٪ (۱۴ تا ۲۸ کارگاه)', c1R, c1Y + (isCompact ? 62 : 84));

        // Hairline divider
        ctx.strokeStyle = '#C5DCF0';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(cardX + 18, c1Y + (isCompact ? 102 : 142));
        ctx.lineTo(cardX + cardW - 18, c1Y + (isCompact ? 102 : 142));
        ctx.stroke();

        ctx.fillStyle = '#2C3B45';
        ctx.font = `600 ${isCompact ? 22 : 28}px Anjoman, Tahoma, sans-serif`;
        ctx.fillText('شمس‌آباد · چهاردانگه', c1R, c1Y + (isCompact ? 116 : 162));
        ctx.fillText('شهر قدس · فردیس', c1R, c1Y + (isCompact ? 150 : 210));
        ctx.restore();

        // Card 2: Phase 3+ Expansion
        const c2Path = roundedRect(cardX, c2Y, cardW, c2H, 10);
        ctx.save();
        ctx.fillStyle = '#FAF8F5';
        ctx.fill(c2Path);
        ctx.strokeStyle = '#E4D6C2';
        ctx.lineWidth = 1.8;
        ctx.stroke(c2Path);
        ctx.fillStyle = '#9A3E00';
        ctx.fillRect(cardX + cardW - 6, c2Y, 6, c2H);

        const c2R = cardX + cardW - 22;
        ctx.direction = 'rtl';
        ctx.textAlign = 'right';
        ctx.textBaseline = 'top';

        ctx.fillStyle = '#9A3E00';
        ctx.font = `800 ${isCompact ? 23 : 28}px Anjoman, Tahoma, sans-serif`;
        ctx.fillText('فاز ۳ به بعد (توسعه)', c2R, c2Y + (isCompact ? 16 : 24));

        ctx.fillStyle = '#2C3B45';
        ctx.font = `600 ${isCompact ? 22 : 28}px Anjoman, Tahoma, sans-serif`;
        ctx.fillText('اصفهان · اراک · اهواز', c2R, c2Y + (isCompact ? 56 : 78));
        ctx.restore();

        ctx.restore();
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 08: 100% Pure Persian COGS Localization Stacked Comparison Chart
     * -------------------------------------------------------------------- */
    startCogsChart(once = false) {
      const canvas = document.getElementById('cogs-localization-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      const bars = [
        { label: 'مبنای واردات کامل', local: 39.98, imp: 884.86, total: 924.84, totalTxt: '۹۲۵', accent: '#141C22' },
        { label: 'پس از بومی‌سازی', local: 39.98, imp: 445.30, total: 485.28, totalTxt: '۴۸۵', accent: '#15633B' }
      ];

      const topRoundedRect = (x, y, width, height, r) => {
        const path = new Path2D();
        if (height <= 0.5) return path;
        const rad = Math.min(r, width * 0.5, height);
        path.moveTo(x, y + height);
        path.lineTo(x, y + rad);
        path.quadraticCurveTo(x, y, x + rad, y);
        path.lineTo(x + width - rad, y);
        path.quadraticCurveTo(x + width, y, x + width, y + rad);
        path.lineTo(x + width, y + height);
        path.closePath();
        return path;
      };

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-08') return;

        const targets = [this.cogsStep >= 1 ? 1 : 0, this.cogsStep >= 5 ? 1 : 0];
        for (let i = 0; i < 2; i += 1) {
          const diff = targets[i] - this.cogsProgress[i];
          if (Math.abs(diff) < 0.004) {
            this.cogsProgress[i] = targets[i];
          } else {
            this.cogsProgress[i] += diff * 0.14;
          }
        }

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 946;
        const h = canvas.clientHeight || 590;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        const pad = { top: 102, right: 28, bottom: 90, left: 108 };
        const plotW = w - pad.left - pad.right;
        const plotH = h - pad.top - pad.bottom;
        const yMax = 1080;
        const yOf = (val) => pad.top + plotH - (val / yMax) * plotH;
        const baseY = pad.top + plotH;

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.direction = 'ltr';
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        // Horizontal gridlines & Persian Y ticks
        const yTicks = [0, 200, 400, 600, 800, 1000];
        ctx.font = '600 30px Anjoman, Tahoma, sans-serif';
        ctx.textBaseline = 'middle';
        yTicks.forEach((yv) => {
          const yy = yOf(yv);
          if (yv > 0) {
            ctx.strokeStyle = '#E6ECF0';
            ctx.lineWidth = 1.6;
            ctx.beginPath();
            ctx.moveTo(pad.left, yy);
            ctx.lineTo(pad.left + plotW, yy);
            ctx.stroke();
          }
          ctx.fillStyle = '#2C3B45';
          ctx.textAlign = 'right';
          ctx.fillText(this.toFaDigits(yv.toLocaleString('en-US')), pad.left - 16, yy);
        });

        // Axes
        ctx.strokeStyle = '#1C262D';
        ctx.lineWidth = 2.6;
        ctx.beginPath();
        ctx.moveTo(pad.left, pad.top);
        ctx.lineTo(pad.left, baseY);
        ctx.lineTo(pad.left + plotW, baseY);
        ctx.stroke();

        // Top-left Y-axis unit label
        ctx.save();
        ctx.direction = 'rtl';
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.fillStyle = '#2C3B45';
        ctx.fillText('میلیون تومان', 16, 42);
        ctx.restore();

        // Top-right 2-series horizontal legend
        const legY = 42;
        const swW = 28;
        const swH = 22;
        const rightEdge = pad.left + plotW - 4;

        ctx.save();
        ctx.fillStyle = '#005A9C';
        ctx.fillRect(rightEdge - swW, legY - swH / 2, swW, swH);

        ctx.direction = 'rtl';
        ctx.textAlign = 'right';
        ctx.textBaseline = 'middle';
        ctx.font = '700 30px Anjoman, Tahoma, sans-serif';
        ctx.fillStyle = '#141C22';
        const lblLocal = 'ساخت داخل';
        const lblLocalX = rightEdge - swW - 10;
        ctx.fillText(lblLocal, lblLocalX, legY);

        const lblLocalW = ctx.measureText(lblLocal).width;
        const sw2Right = lblLocalX - lblLocalW - 30;
        const sw2Left = sw2Right - swW;
        const sw2Top = legY - swH / 2;

        ctx.save();
        const swPath = new Path2D();
        swPath.rect(sw2Left, sw2Top, swW, swH);
        ctx.fillStyle = '#FDF2EB';
        ctx.fill(swPath);
        ctx.clip(swPath);
        ctx.strokeStyle = '#C45300';
        ctx.lineWidth = 2.4;
        for (let hx = sw2Left - swH; hx <= sw2Right + swH; hx += 8) {
          ctx.beginPath();
          ctx.moveTo(hx, sw2Top + swH);
          ctx.lineTo(hx + swH, sw2Top);
          ctx.stroke();
        }
        ctx.restore();
        ctx.strokeStyle = '#C45300';
        ctx.lineWidth = 2.4;
        ctx.strokeRect(sw2Left, sw2Top, swW, swH);

        ctx.fillStyle = '#141C22';
        ctx.fillText('واردات و سربار', sw2Left - 10, legY);
        ctx.restore();

        // Two stacked bars (RTL reading order: Right = Baseline 925, Left = Localized 485)
        const barW = 152;
        const cxArr = [pad.left + plotW * 0.72, pad.left + plotW * 0.28];

        bars.forEach((b, idx) => {
          const cx = cxArr[idx];
          const p = Math.max(0, Math.min(1, this.cogsProgress[idx]));
          const ease = 1 - Math.pow(1 - p, 3);
          const isRevealed = idx === 0 ? this.cogsStep >= 1 : this.cogsStep >= 5;

          ctx.save();
          ctx.direction = 'rtl';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'top';
          ctx.font = '800 30px Anjoman, Tahoma, sans-serif';
          ctx.fillStyle = isRevealed ? b.accent : '#9AA9B3';
          ctx.fillText(b.label, cx, baseY + 22);
          ctx.restore();

          if (ease <= 0.005) return;

          const curLocal = b.local * ease;
          const curTotal = b.total * ease;
          const xL = cx - barW / 2;
          const yLocalTop = yOf(curLocal);
          const yBarTop = yOf(curTotal);

          // Bottom segment: Local Machining (#005A9C)
          ctx.fillStyle = '#005A9C';
          ctx.fillRect(xL, yLocalTop, barW, baseY - yLocalTop);

          // Top segment: Imported Material & Surcharge (Hatched #C45300)
          const impH = yLocalTop - yBarTop;
          const impPath = topRoundedRect(xL, yBarTop, barW, impH, 8);
          ctx.save();
          ctx.fillStyle = '#FDF2EB';
          ctx.fill(impPath);
          ctx.clip(impPath);
          ctx.strokeStyle = 'rgba(196, 83, 0, 0.52)';
          ctx.lineWidth = 2.6;
          for (let hy = yLocalTop + barW; hy >= yBarTop - barW; hy -= 16) {
            ctx.beginPath();
            ctx.moveTo(xL - 6, hy);
            ctx.lineTo(xL + barW + 6, hy - barW);
            ctx.stroke();
          }
          ctx.restore();
          ctx.strokeStyle = '#C45300';
          ctx.lineWidth = 2.6;
          ctx.stroke(impPath);

          // Crisp bold total above bar
          ctx.save();
          ctx.globalAlpha = Math.min(1, ease * 1.15);
          ctx.textAlign = 'center';
          ctx.textBaseline = 'bottom';
          ctx.font = '800 34px Anjoman, Tahoma, sans-serif';
          ctx.fillStyle = b.accent;
          ctx.fillText(b.totalTxt, cx, yBarTop - 10);
          ctx.restore();
        });

        // Reduction callout: -47.5% drop from 924.84 down to 485.28
        const p2 = Math.max(0, Math.min(1, this.cogsProgress[1]));
        const ease2 = 1 - Math.pow(1 - p2, 3);
        if (ease2 > 0.05) {
          const yHigh = yOf(bars[0].total);
          const yLowLabelTop = yOf(bars[1].total) - 50;
          const cx0 = cxArr[0];
          const cx1 = cxArr[1];
          const arrowTipY = yLowLabelTop - 10;

          ctx.save();
          ctx.globalAlpha = ease2;

          // Dashed reference line across from top of 925 bar
          ctx.strokeStyle = 'rgba(21, 99, 59, 0.65)';
          ctx.lineWidth = 2.6;
          ctx.setLineDash([8, 6]);
          ctx.beginPath();
          ctx.moveTo(cx0 - barW / 2 - 8, yHigh);
          ctx.lineTo(cx1, yHigh);
          ctx.stroke();
          ctx.setLineDash([]);

          // Vertical green drop arrow at cx1
          ctx.strokeStyle = '#15633B';
          ctx.lineWidth = 3.4;
          ctx.beginPath();
          ctx.moveTo(cx1, yHigh);
          ctx.lineTo(cx1, arrowTipY - 4);
          ctx.stroke();

          ctx.fillStyle = '#15633B';
          ctx.beginPath();
          ctx.moveTo(cx1, arrowTipY);
          ctx.lineTo(cx1 - 9, arrowTipY - 14);
          ctx.lineTo(cx1 + 9, arrowTipY - 14);
          ctx.closePath();
          ctx.fill();

          // Rounded green badge centered along vertical arrow
          const pillW = 166;
          const pillH = 48;
          const pillY = (yHigh + arrowTipY - 10) / 2 - pillH / 2;
          const pillX = cx1 - pillW / 2;
          const pillPath = new Path2D();
          pillPath.roundRect(pillX, pillY, pillW, pillH, 24);
          ctx.fillStyle = '#EEF7F2';
          ctx.fill(pillPath);
          ctx.strokeStyle = '#15633B';
          ctx.lineWidth = 2.6;
          ctx.stroke(pillPath);

          ctx.direction = 'ltr';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'middle';
          ctx.font = '800 30px Anjoman, Tahoma, sans-serif';
          ctx.fillStyle = '#15633B';
          ctx.fillText('−۴۷.۵٪', cx1, pillY + pillH / 2 + 1);

          ctx.restore();
        }

        ctx.restore();
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 10: 7-Row 9-Month Capital Allocation Bar (4,640.14 MT Exact Sync)
     * Bidirectional Row <-> Bar Spotlight + Hover Support for Jury Q&A
     * -------------------------------------------------------------------- */
    setBudgetHeroDisplay(val) {
      const el = document.getElementById('s10-hero-val');
      if (!el) return;
      el.textContent = this.toFaDigits(val.toFixed(2));
    }

    triggerBudgetHeroCountUp() {
      if (this.budgetHeroRaf) {
        cancelAnimationFrame(this.budgetHeroRaf);
        this.budgetHeroRaf = null;
      }
      const endVal = 4.64;
      const dur = 700;
      const t0 = performance.now();
      this.setBudgetHeroDisplay(0);

      const tick = (now) => {
        if (this.activeSlideId !== 'SLIDE-10') {
          this.setBudgetHeroDisplay(endVal);
          this.budgetHeroRaf = null;
          return;
        }
        const u = Math.max(0, Math.min(1, (now - t0) / dur));
        const ease = 1 - Math.pow(1 - u, 3);
        this.setBudgetHeroDisplay(endVal * ease);
        if (u < 1) {
          this.budgetHeroRaf = requestAnimationFrame(tick);
        } else {
          this.setBudgetHeroDisplay(endVal);
          this.budgetHeroRaf = null;
        }
      };
      this.budgetHeroRaf = requestAnimationFrame(tick);
    }

    bindBudgetHover() {
      if (this.budgetHoverBound) return;
      const rows = document.querySelectorAll('section[data-slide-id="SLIDE-10"] .s10-table tbody tr[data-slice]');
      if (!rows.length) return;
      this.budgetHoverBound = true;
      rows.forEach((row) => {
        row.addEventListener('mouseenter', () => {
          const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
          if (isRevealAll) return;
          const idx = parseInt(row.dataset.slice || '-1', 10);
          if (!Number.isNaN(idx) && idx >= 0) {
            this.budgetHoverSlice = idx;
            this.syncBudgetSlide(this.budgetStep);
          }
        });
        row.addEventListener('mouseleave', () => {
          this.budgetHoverSlice = -1;
          this.syncBudgetSlide(this.budgetStep);
        });
      });
    }

    syncBudgetSlide(stepNum) {
      const slide = document.querySelector('section[data-slide-id="SLIDE-10"]');
      if (!slide) return;
      const rows = Array.from(slide.querySelectorAll('.s10-table tbody tr'));
      const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
      if (isRevealAll) {
        rows.forEach((r) => r.classList.remove('is-active-row', 'is-past-row'));
        return;
      }

      if (this.budgetHoverSlice >= 0) {
        const hoverStr = String(this.budgetHoverSlice);
        rows.forEach((r) => {
          const match = r.dataset.slice === hoverStr;
          r.classList.toggle('is-active-row', match);
          r.classList.toggle('is-past-row', !match && r.classList.contains('visible'));
        });
        return;
      }

      if (stepNum >= 6 || stepNum <= 1) {
        rows.forEach((r) => r.classList.remove('is-active-row', 'is-past-row'));
        return;
      }

      const activeSliceByStep = { 2: '0', 3: '2', 4: '4', 5: '1' };
      const activeSlice = activeSliceByStep[stepNum] || '';
      rows.forEach((r) => {
        const rStep = parseInt(r.dataset.step || '0', 10);
        const isActive = r.dataset.slice === activeSlice;
        const isPast = !isActive && rStep <= stepNum && rStep >= 2;
        r.classList.toggle('is-active-row', isActive);
        r.classList.toggle('is-past-row', isPast);
      });
    }

    startBudgetChart(once = false) {
      const canvas = document.getElementById('budget-alloc-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      const total = 4640.1421;
      const slices = [
        { share: 3006.7497 / total, color: '#005A9C', pctTxt: '۶۴.۸٪' }, // slice 0 — Row 2
        { share: 773.1571 / total, color: '#9A3E00', pctTxt: '۱۶.۷٪' },  // slice 1 — Row 7
        { share: 281.4937 / total, color: '#15633B', pctTxt: '۶.۰٪' },   // slice 2 — Row 5
        { share: 183.3650 / total, color: '#43545F', pctTxt: '' },        // slice 3 — Row 4
        { share: 180.0000 / total, color: '#854D0E', pctTxt: '' },        // slice 4 — Row 6
        { share: 133.1193 / total, color: '#0F5A8C', pctTxt: '' },        // slice 5 — Row 3
        { share: 82.2572 / total, color: '#6B7D8A', pctTxt: '' }          // slice 6 — Row 1
      ];

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-10') return;

        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        const target = this.budgetStep >= 1 ? 1 : 0;
        if (once || isRevealAll) {
          this.budgetProgress = 1;
        } else {
          const diff = target - this.budgetProgress;
          if (Math.abs(diff) < 0.004) {
            this.budgetProgress = target;
          } else {
            this.budgetProgress += diff * 0.14;
          }
        }

        const activeFocus = (once || isRevealAll)
          ? -1
          : (this.budgetHoverSlice >= 0 ? this.budgetHoverSlice : this.budgetSpotlightSlice);

        for (let i = 0; i < slices.length; i += 1) {
          const aTarget = (activeFocus === -1 || activeFocus === i) ? 1.0 : 0.34;
          if (once || isRevealAll) {
            this.budgetSliceAlphas[i] = aTarget;
          } else {
            const ad = aTarget - this.budgetSliceAlphas[i];
            if (Math.abs(ad) < 0.01) this.budgetSliceAlphas[i] = aTarget;
            else this.budgetSliceAlphas[i] += ad * 0.18;
          }
        }

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 1752;
        const h = canvas.clientHeight || 62;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.direction = 'ltr';
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const barH = 50;
        const barY = (h - barH) * 0.5;
        const trackPath = new Path2D();
        trackPath.roundRect(0, barY, w, barH, 10);

        ctx.fillStyle = '#F1F5F8';
        ctx.fill(trackPath);

        const ease = 1 - Math.pow(1 - Math.max(0, Math.min(1, this.budgetProgress)), 3);
        let focusRect = null;
        if (ease > 0.005) {
          ctx.save();
          ctx.clip(trackPath);

          const sweepPath = new Path2D();
          sweepPath.rect(w * (1 - ease), barY, w * ease, barH);
          ctx.clip(sweepPath);

          let cursorR = w;
          slices.forEach((s, idx) => {
            const sliceW = s.share * w;
            const xL = idx === slices.length - 1 ? 0 : cursorR - sliceW;
            const drawW = idx === slices.length - 1 ? cursorR : sliceW;

            ctx.save();
            ctx.globalAlpha = this.budgetSliceAlphas[idx];
            ctx.fillStyle = s.color;
            ctx.fillRect(xL, barY, drawW, barH);
            ctx.restore();

            if (idx > 0) {
              ctx.fillStyle = '#FFFFFF';
              ctx.fillRect(cursorR - 1.5, barY, 3, barH);
            }

            if (s.pctTxt && drawW >= 78) {
              ctx.save();
              ctx.globalAlpha = Math.min(1, ease * 1.2) * Math.max(0.55, this.budgetSliceAlphas[idx]);
              ctx.textAlign = 'center';
              ctx.textBaseline = 'middle';
              ctx.font = '800 28px Anjoman, Tahoma, sans-serif';
              ctx.fillStyle = '#FFFFFF';
              ctx.fillText(s.pctTxt, xL + drawW * 0.5, barY + barH * 0.5 + 1);
              ctx.restore();
            }

            if (idx === activeFocus) {
              focusRect = { x: xL, y: barY, w: drawW, h: barH };
            }

            cursorR -= sliceW;
          });

          ctx.restore();
        }

        // Crisp focus frame around the spotlighted slice (high visibility on narrow slices like 3.9% gold)
        if (focusRect && ease > 0.7) {
          ctx.save();
          const fx = Math.max(2, focusRect.x);
          const fw = Math.min(w - fx - 2, focusRect.w);
          const fPath = new Path2D();
          fPath.roundRect(fx, focusRect.y - 2, fw, focusRect.h + 4, 6);
          ctx.strokeStyle = '#141C22';
          ctx.lineWidth = 3.5;
          ctx.stroke(fPath);
          ctx.restore();
        }

        ctx.restore();
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }

    /* --------------------------------------------------------------------
     * SLIDE 11: Funding Structure Ring Chart (4,738.88 MT Exact Sync)
     * Radial Sweep + Deal KPI Count-Ups + Table-Row -> Arc Hover Spotlight
     * -------------------------------------------------------------------- */
    setDealDisplays(eqPct, moicVal) {
      const eqEl = document.getElementById('s11-equity-val');
      const mEl = document.getElementById('s11-moic-val');
      if (eqEl) eqEl.textContent = `${this.toFaDigits(Math.round(eqPct))}٪`;
      if (mEl) mEl.textContent = this.toFaDigits(moicVal.toFixed(1));
    }

    triggerDealCountUp() {
      if (this.fundingDealRaf) {
        cancelAnimationFrame(this.fundingDealRaf);
        this.fundingDealRaf = null;
      }
      const dur = 750;
      const t0 = performance.now();
      this.setDealDisplays(0, 1.0);

      const tick = (now) => {
        if (this.activeSlideId !== 'SLIDE-11' || this.fundingStep < 3) {
          this.setDealDisplays(25, 2.3);
          this.fundingDealRaf = null;
          return;
        }
        const u = Math.max(0, Math.min(1, (now - t0) / dur));
        const ease = 1 - Math.pow(1 - u, 3);
        this.setDealDisplays(25 * ease, 1.0 + 1.3 * ease);
        if (u < 1) {
          this.fundingDealRaf = requestAnimationFrame(tick);
        } else {
          this.setDealDisplays(25, 2.3);
          this.fundingDealRaf = null;
        }
      };
      this.fundingDealRaf = requestAnimationFrame(tick);
    }

    bindFundingHover() {
      if (this.fundingHoverBound) return;
      const rows = document.querySelectorAll('section[data-slide-id="SLIDE-11"] .s11-funding-table tbody tr[data-donut-slice]');
      if (!rows.length) return;
      this.fundingHoverBound = true;
      rows.forEach((row) => {
        row.addEventListener('mouseenter', () => {
          const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
          if (isRevealAll) return;
          const idx = parseInt(row.dataset.donutSlice || '-1', 10);
          if (!Number.isNaN(idx) && idx >= 0) {
            this.fundingHoverSlice = idx;
            rows.forEach((r) => r.classList.toggle('is-hover-row', r === row));
          }
        });
        row.addEventListener('mouseleave', () => {
          this.fundingHoverSlice = -1;
          rows.forEach((r) => r.classList.remove('is-hover-row'));
        });
      });
    }

    startFundingDonut(once = false) {
      const canvas = document.getElementById('funding-donut-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d');

      const slices = [
        { val: 3654.8052, color: '#005A9C' }, // slice 0 — Ph2 (77.1%)
        { val: 985.3369, color: '#3682B5' },  // slice 1 — Ph1 (20.8%)
        { val: 98.7350, color: '#9A3E00' }    // slice 2 — Team (2.1%)
      ];
      const total = 4738.8771;

      const draw = () => {
        if (this.activeSlideId !== 'SLIDE-11') return;

        const isRevealAll = Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
        if (once || isRevealAll) {
          this.fundingProgress = 1;
        } else {
          const target = this.fundingStep >= 1 ? 1 : 0;
          const diff = target - this.fundingProgress;
          if (Math.abs(diff) < 0.004) this.fundingProgress = target;
          else this.fundingProgress += diff * 0.14;
        }

        const activeHover = (once || isRevealAll) ? -1 : this.fundingHoverSlice;
        for (let i = 0; i < slices.length; i += 1) {
          const aTarget = (activeHover === -1 || activeHover === i) ? 1.0 : 0.32;
          if (once || isRevealAll) {
            this.fundingSliceAlphas[i] = aTarget;
          } else {
            const ad = aTarget - this.fundingSliceAlphas[i];
            if (Math.abs(ad) < 0.01) this.fundingSliceAlphas[i] = aTarget;
            else this.fundingSliceAlphas[i] += ad * 0.18;
          }
        }

        const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
        const w = canvas.clientWidth || 700;
        const h = canvas.clientHeight || 365;
        if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
          canvas.width = Math.round(w * dpr);
          canvas.height = Math.round(h * dpr);
        }

        ctx.save();
        ctx.scale(dpr, dpr);
        ctx.direction = 'ltr';
        ctx.fillStyle = '#FFFFFF';
        ctx.fillRect(0, 0, w, h);

        const cx = w * 0.5;
        const cy = h * 0.50;
        const r = Math.min(w, h) * 0.37;
        const ringW = 44;
        const ease = 1 - Math.pow(1 - Math.max(0, Math.min(1, this.fundingProgress)), 3);

        ctx.strokeStyle = '#EEF3F6';
        ctx.lineWidth = ringW;
        ctx.beginPath();
        ctx.arc(cx, cy, r, 0, Math.PI * 2);
        ctx.stroke();

        let ang = -Math.PI / 2;
        const sweepMax = Math.PI * 2 * ease;
        let used = 0;
        slices.forEach((s, idx) => {
          const span = (s.val / total) * Math.PI * 2;
          const drawSpan = Math.min(span, Math.max(0, sweepMax - used));
          if (drawSpan > 0.005) {
            ctx.save();
            ctx.globalAlpha = this.fundingSliceAlphas[idx];
            ctx.strokeStyle = s.color;
            ctx.lineWidth = activeHover === idx ? ringW + 5 : ringW;
            ctx.lineCap = 'butt';
            ctx.beginPath();
            ctx.arc(cx, cy, r, ang + 0.014, ang + drawSpan - 0.014);
            ctx.stroke();
            ctx.restore();
          }
          ang += span;
          used += span;
        });

        ctx.direction = 'rtl';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillStyle = '#141C22';
        ctx.font = '900 56px Anjoman, Tahoma, sans-serif';
        ctx.fillText(this.toFaDigits((4.74 * ease).toFixed(2)), cx, cy - 16);
        ctx.fillStyle = '#2C3B45';
        ctx.font = '700 28px Anjoman, Tahoma, sans-serif';
        ctx.fillText('میلیارد تومان', cx, cy + 32);

        ctx.restore();
        if (!once) this.rafIds.push(requestAnimationFrame(draw));
      };

      if (once) draw();
      else this.rafIds.push(requestAnimationFrame(draw));
    }
  }

  window.MirasaVisuals = new VisualEngine();
})();
