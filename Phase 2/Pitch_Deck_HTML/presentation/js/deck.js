/**
 * MIRASA (میراسا) — Minimalist White-Mode Stage Controller Engine
 * 12-Slide Persian RTL Engine (ArrowLeft = Next, ArrowRight = Prev)
 *
 * Features:
 *  - Manifest-driven 12-slide assembly (Built slides + Auto-generated Placeholders)
 *  - Zero backup slides in deck (Q&A data kept in JURY_QA_CHEATSHEET.md)
 *  - Zero bottom source strip & zero top-left section kicker
 *  - Sharp bottom-left corner logos (hidden on Slide 01, faded on Slide 12)
 *  - Persian bottom-right footer ("س. شریفی • 01 / 12") w/ inline jump input
 *  - Hidden Presenter HUD ('H'), Slide Drawer ('B'), Timers ('R'), Fullscreen ('F')
 */

class MirasaStageController {
  constructor() {
    this.stage = document.getElementById('stage');
    this.manifest = Array.isArray(window.MIRASA_SLIDES) ? window.MIRASA_SLIDES : [];

    // Footer & Minimal Corner Chrome
    this.deckLogos = document.getElementById('deck-logos');
    this.deckStatus = document.getElementById('deck-status');
    this.speakerBadge = document.getElementById('speaker-badge');
    this.slideNumInput = document.getElementById('slide-num-input');
    this.slideTotal = document.getElementById('slide-total');

    // Presenter HUD ('H')
    this.hud = document.getElementById('presenter-hud');
    this.hudSlide = document.getElementById('hud-slide');
    this.hudSpeaker = document.getElementById('hud-speaker');
    this.hudElapsed = document.getElementById('hud-elapsed');
    this.hudRemain = document.getElementById('hud-remain');
    this.hudNotes = document.getElementById('hud-notes');

    // Slide Navigator Drawer ('B')
    this.drawer = document.getElementById('backup-drawer');
    this.drawerGrid = document.getElementById('drawer-grid');
    this.drawerClose = document.getElementById('drawer-close');

    this.slides = [];
    this.totalSlides = 0;
    this.currentSlideIndex = 0;
    this.currentStep = 0;

    this.totalElapsedSec = 0;
    this.slotRemainingSec = 30;
    this.timerInterval = null;
    this.cursorTimer = null;

    this.init();
  }

  init() {
    this.mountSlidesFromManifest();
    this.scaleStage();
    window.addEventListener('resize', () => this.scaleStage());

    this.buildDrawer();
    this.bindEvents();
    this.initCursorHiding();
    this.initKaTeX();
    this.startClockLoop();

    const initialIdx = this.resolveInitialHashIndex();
    const params = new URLSearchParams(window.location.search);
    const revealAll = params.get('all') === '1';
    const stepParam = params.get('step');
    const targetStep = stepParam !== null && !Number.isNaN(parseInt(stepParam, 10))
      ? parseInt(stepParam, 10)
      : null;
    this.goToSlide(initialIdx, { revealAllSteps: revealAll, targetStep });
  }

  /* ------------------------------------------------------------------------
   * 1. Manifest-Driven 12-Slide Assembly & Auto-Placeholder Generation
   * ------------------------------------------------------------------------ */
  mountSlidesFromManifest() {
    if (!this.stage || !this.manifest.length) {
      this.slides = Array.from(document.querySelectorAll('.slide'));
      this.totalSlides = this.slides.length;
      return;
    }

    const existingById = new Map();
    Array.from(this.stage.querySelectorAll('section.slide')).forEach((el) => {
      if (el.dataset.slideId) existingById.set(el.dataset.slideId, el);
    });

    const anchorBefore = this.deckLogos || null;
    const orderedSlides = [];

    this.manifest.forEach((meta, idx) => {
      let section = existingById.get(meta.id);
      if (!section) {
        section = this.createPlaceholderSection(meta);
      }

      section.dataset.slideId = meta.id;
      section.dataset.slideNum = meta.num;
      section.dataset.speaker = meta.speaker;
      section.dataset.speakerShort = meta.speakerShort;
      section.dataset.timeBudget = String(meta.timeBudget);
      section.dataset.hideLogos = meta.hideLogos ? 'true' : 'false';
      section.dataset.hideFooter = meta.hideFooter ? 'true' : 'false';
      section.dataset.speakerNotes = meta.notes || '';
      section.dataset.status = meta.status;
      section.dataset.index = String(idx);

      if (anchorBefore) {
        this.stage.insertBefore(section, anchorBefore);
      } else {
        this.stage.appendChild(section);
      }
      orderedSlides.push(section);
    });

    this.slides = orderedSlides;
    this.totalSlides = this.slides.length;
  }

  createPlaceholderSection(meta) {
    const sec = document.createElement('section');
    sec.className = 'slide layout-placeholder';

    const bulletsHtml = (meta.plannedBullets || [])
      .map((line, i) => `<li class="step${i < 2 ? '" data-step-initial="true' : ''}">${this.escapeHtml(line)}</li>`)
      .join('');

    sec.innerHTML = `
      <header class="slide-head">
        <h2 class="slide-title">${this.escapeHtml(meta.titleFa)}</h2>
      </header>
      <div class="placeholder-frame">
        <div class="placeholder-top-meta">
          <span class="placeholder-badge">PLACEHOLDER · SLIDE ${this.escapeHtml(meta.num)} / ${this.manifest.length}</span>
          <span class="placeholder-meta-info">${this.escapeHtml(meta.speakerShort)} · <span dir="ltr" class="ltr-num">${this.escapeHtml(meta.window)} (${meta.timeBudget}s)</span></span>
        </div>
        <div class="placeholder-body">
          <ul class="clean-list">
            ${bulletsHtml || '<li class="step" data-step-initial="true">محتوای این اسلاید بر اساس سند چارچوب در حال تکمیل است.</li>'}
          </ul>
          <div class="placeholder-spec-box">
            <div>
              <div class="placeholder-spec-label">Planned Archetype</div>
              <div class="placeholder-spec-val">${this.escapeHtml(meta.archetype)}</div>
            </div>
            <div>
              <div class="placeholder-spec-label">Target Visual / SSOT Asset</div>
              <div class="placeholder-spec-val">${this.escapeHtml(meta.asset)}</div>
            </div>
          </div>
        </div>
      </div>
    `;
    return sec;
  }

  escapeHtml(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /* ------------------------------------------------------------------------
   * 2. Stage Scaling & Navigation
   * ------------------------------------------------------------------------ */
  scaleStage() {
    if (!this.stage) return;
    const scale = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    this.stage.style.transform = `scale(${scale})`;
  }

  resolveInitialHashIndex() {
    const hash = window.location.hash.replace('#', '').trim().toUpperCase();
    if (!hash) return 0;
    const byNum = parseInt(hash, 10);
    if (!Number.isNaN(byNum) && byNum >= 1 && byNum <= this.totalSlides) {
      return byNum - 1;
    }
    const idx = this.slides.findIndex(
      (s) =>
        (s.dataset.slideId || '').toUpperCase() === hash ||
        (s.dataset.slideNum || '').toUpperCase() === hash
    );
    return idx >= 0 ? idx : 0;
  }

  getStepGroups(slideEl) {
    const els = Array.from(slideEl.querySelectorAll('.step'));
    const groups = new Map();
    let autoSeq = 1;
    let minInitialStep = 0;

    els.forEach((el) => {
      const explicit = el.dataset.step !== undefined ? parseInt(el.dataset.step, 10) : NaN;
      const stepNum = !Number.isNaN(explicit) && explicit >= 1 ? explicit : autoSeq++;
      if (!groups.has(stepNum)) groups.set(stepNum, []);
      groups.get(stepNum).push(el);
      if (el.dataset.stepInitial === 'true' && stepNum > minInitialStep) {
        minInitialStep = stepNum;
      }
    });

    const orderedSteps = Array.from(groups.keys()).sort((a, b) => a - b);
    const maxStep = orderedSteps.length ? orderedSteps[orderedSteps.length - 1] : 0;
    return { groups, orderedSteps, minInitialStep, maxStep };
  }

  applyStepState(slideEl, stepMeta, { instant = false } = {}) {
    stepMeta.groups.forEach((els, stepNum) => {
      const show = stepNum <= this.currentStep;
      els.forEach((el) => el.classList.toggle('visible', show));
    });
    this.syncVisualSwap(slideEl);
    if (window.MirasaVisuals && typeof window.MirasaVisuals.onStep === 'function') {
      window.MirasaVisuals.onStep(slideEl.dataset.slideId, this.currentStep, instant);
    }
  }

  goToSlide(targetIndex, { revealAllSteps = false, targetStep = null } = {}) {
    if (targetIndex < 0 || targetIndex >= this.totalSlides) return;

    this.slides.forEach((s) => s.classList.remove('active'));
    this.currentSlideIndex = targetIndex;
    const activeSlide = this.slides[targetIndex];
    activeSlide.classList.add('active');

    // Activate dynamic visual builders BEFORE querying .step elements (e.g., Dynamic Agenda)
    if (window.MirasaVisuals && typeof window.MirasaVisuals.activate === 'function') {
      window.MirasaVisuals.activate(activeSlide.dataset.slideId);
    }

    const stepMeta = this.getStepGroups(activeSlide);
    if (revealAllSteps) {
      this.currentStep = stepMeta.maxStep;
    } else if (typeof targetStep === 'number') {
      this.currentStep = Math.max(0, Math.min(stepMeta.maxStep, targetStep));
    } else {
      this.currentStep = stepMeta.minInitialStep;
    }

    this.applyStepState(activeSlide, stepMeta, { instant: true });

    this.slotRemainingSec = parseInt(activeSlide.dataset.timeBudget || '60', 10);
    this.updateFooterAndHud(activeSlide);
    this.syncDrawerHighlight();

    try {
      const hashTag = activeSlide.dataset.slideNum || String(targetIndex + 1).padStart(2, '0');
      window.history.replaceState(null, '', `#${hashTag}`);
    } catch (err) {}
  }

  syncVisualSwap(slideEl) {
    const layers = Array.from(slideEl.querySelectorAll('.visual-swap > .visual-layer'));
    if (!layers.length) return;
    const stepNum = this.currentStep;
    let activeLayer = null;
    layers.forEach((layer) => {
      const minStep = parseInt(layer.dataset.showFromStep || '0', 10);
      if (stepNum >= minStep) {
        activeLayer = layer;
      }
    });
    layers.forEach((layer) => {
      layer.style.opacity = layer === activeLayer ? '1' : '0';
      layer.style.pointerEvents = layer === activeLayer ? 'auto' : 'none';
    });
  }

  next() {
    const activeSlide = this.slides[this.currentSlideIndex];
    const stepMeta = this.getStepGroups(activeSlide);
    const nextStep = stepMeta.orderedSteps.find((s) => s > this.currentStep);
    if (nextStep !== undefined) {
      this.currentStep = nextStep;
      this.applyStepState(activeSlide, stepMeta, { instant: false });
      return;
    }
    if (this.currentSlideIndex + 1 < this.totalSlides) {
      this.goToSlide(this.currentSlideIndex + 1, { revealAllSteps: false });
    }
  }

  prev() {
    const activeSlide = this.slides[this.currentSlideIndex];
    const stepMeta = this.getStepGroups(activeSlide);
    if (this.currentStep > stepMeta.minInitialStep) {
      const prevSteps = stepMeta.orderedSteps.filter((s) => s < this.currentStep);
      const prevStep = prevSteps.length ? prevSteps[prevSteps.length - 1] : stepMeta.minInitialStep;
      this.currentStep = Math.max(stepMeta.minInitialStep, prevStep);
      this.applyStepState(activeSlide, stepMeta, { instant: false });
      return;
    }
    if (this.currentSlideIndex > 0) {
      this.goToSlide(this.currentSlideIndex - 1, { revealAllSteps: true });
    }
  }

  /* ------------------------------------------------------------------------
   * 3. Sharp Corner Logos & Persian Minimal Footer Synchronization
   * ------------------------------------------------------------------------ */
  syncFooterVisibility(slide) {
    const hideLogos = this.currentSlideIndex === 0 || slide?.dataset.hideLogos === 'true';
    const hideFooter = slide?.dataset.hideFooter === 'true';

    if (this.deckLogos) {
      this.deckLogos.classList.toggle('is-hidden', hideLogos);
      this.deckLogos.classList.toggle('footer-faded', hideFooter);
    }
    if (this.deckStatus) {
      this.deckStatus.classList.toggle('footer-faded', hideFooter);
    }
  }

  toFaDigits(val) {
    const fa = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
    return String(val || '').replace(/[0-9]/g, (d) => fa[Number(d)]);
  }

  toEnDigits(val) {
    return String(val || '')
      .replace(/[۰-۹]/g, (d) => String('۰۱۲۳۴۵۶۷۸۹'.indexOf(d)))
      .replace(/[٠-٩]/g, (d) => String('٠١٢٣٤٥٦٧٨٩'.indexOf(d)));
  }

  updateFooterAndHud(slide) {
    this.syncFooterVisibility(slide);

    const currentNum = String(this.currentSlideIndex + 1).padStart(2, '0');
    const totalNum = String(this.totalSlides).padStart(2, '0');
    const speakerShort = slide.dataset.speakerShort || 'تیم میراسا';

    if (this.speakerBadge) this.speakerBadge.textContent = speakerShort;
    if (this.slideNumInput && document.activeElement !== this.slideNumInput) {
      this.slideNumInput.value = this.toFaDigits(currentNum);
    }
    if (this.slideTotal) this.slideTotal.textContent = this.toFaDigits(totalNum);

    if (this.hud) {
      const slideId = slide.dataset.slideId || `SLIDE-${currentNum}`;
      const statusLabel = slide.dataset.status === 'placeholder' ? ' [Placeholder]' : '';
      if (this.hudSlide) this.hudSlide.textContent = `${slideId} (${currentNum}/${totalNum})${statusLabel}`;
      if (this.hudSpeaker) this.hudSpeaker.textContent = slide.dataset.speaker || speakerShort;
      if (this.hudNotes) this.hudNotes.textContent = slide.dataset.speakerNotes || '';
      this.renderTimers();
    }
  }

  /* ------------------------------------------------------------------------
   * 4. Timers, Drawer & Swapped Persian RTL Keyboard Controls
   * ------------------------------------------------------------------------ */
  formatClock(sec) {
    const sign = sec < 0 ? '-' : '';
    const abs = Math.abs(sec);
    const m = Math.floor(abs / 60);
    const s = abs % 60;
    return `${sign}${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }

  renderTimers() {
    if (this.hudElapsed) {
      this.hudElapsed.textContent = `${this.formatClock(this.totalElapsedSec)} / 18:00`;
    }
    if (this.hudRemain) {
      this.hudRemain.textContent = this.formatClock(this.slotRemainingSec);
      this.hudRemain.classList.remove('warn', 'over');
      if (this.slotRemainingSec <= 0) {
        this.hudRemain.classList.add('over');
      } else if (this.slotRemainingSec <= 30) {
        this.hudRemain.classList.add('warn');
      }
    }
  }

  startClockLoop() {
    if (this.timerInterval) clearInterval(this.timerInterval);
    this.timerInterval = setInterval(() => {
      this.totalElapsedSec += 1;
      this.slotRemainingSec -= 1;
      this.renderTimers();
    }, 1000);
  }

  resetTimers() {
    this.totalElapsedSec = 0;
    const active = this.slides[this.currentSlideIndex];
    this.slotRemainingSec = parseInt(active?.dataset.timeBudget || '60', 10);
    this.renderTimers();
  }

  buildDrawer() {
    if (!this.drawerGrid) return;
    this.drawerGrid.innerHTML = '';
    this.slides.forEach((slide, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'drawer-btn';
      const id = slide.dataset.slideId || `SLIDE-${idx + 1}`;
      const num = String(idx + 1).padStart(2, '0');
      const title = slide.querySelector('.slide-title, .cover-hero, .closing-title')?.textContent?.trim() || id;
      const isBuilt = slide.dataset.status === 'built';
      const statusBadge = `<span class="tag-status ${isBuilt ? 'built' : 'placeholder'}">${isBuilt ? 'BUILT' : 'PLACEHOLDER'}</span>`;

      btn.innerHTML = `${statusBadge}<strong>${num} · ${this.escapeHtml(id)}</strong> — ${this.escapeHtml(title)}<small>${this.escapeHtml(slide.dataset.speakerShort || '')}</small>`;
      btn.addEventListener('click', () => {
        this.goToSlide(idx, { revealAllSteps: false });
        this.toggleDrawer(false);
      });
      this.drawerGrid.appendChild(btn);
    });
  }

  syncDrawerHighlight() {
    if (!this.drawerGrid) return;
    Array.from(this.drawerGrid.children).forEach((btn, idx) => {
      btn.classList.toggle('is-current', idx === this.currentSlideIndex);
    });
  }

  toggleHud() {
    if (this.hud) this.hud.classList.toggle('hud-hidden');
  }

  toggleDrawer(forceState) {
    if (!this.drawer) return;
    if (typeof forceState === 'boolean') {
      this.drawer.classList.toggle('drawer-hidden', !forceState);
    } else {
      this.drawer.classList.toggle('drawer-hidden');
    }
  }

  toggleFullscreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.().catch(() => {});
    } else {
      document.exitFullscreen?.().catch(() => {});
    }
  }

  initCursorHiding() {
    const showCursor = () => {
      document.body.classList.remove('cursor-hidden');
      clearTimeout(this.cursorTimer);
      this.cursorTimer = setTimeout(() => {
        if (document.activeElement !== this.slideNumInput) {
          document.body.classList.add('cursor-hidden');
        }
      }, 2000);
    };
    window.addEventListener('mousemove', showCursor);
    window.addEventListener('mousedown', showCursor);
    window.addEventListener('keydown', showCursor);
    showCursor();
  }

  initKaTeX() {
    const renderMath = () => {
      if (window.renderMathInElement) {
        try {
          window.renderMathInElement(document.body, {
            delimiters: [
              { left: '$$', right: '$$', display: true },
              { left: '$', right: '$', display: false },
              { left: '\\[', right: '\\]', display: true },
              { left: '\\(', right: '\\)', display: false }
            ],
            throwOnError: false
          });
        } catch (err) {}
      } else {
        setTimeout(renderMath, 300);
      }
    };
    renderMath();
  }

  jumpByQuery(rawVal) {
    const q = this.toEnDigits(rawVal).trim().toUpperCase();
    if (!q) return false;
    const parsed = parseInt(q, 10);
    if (!Number.isNaN(parsed) && parsed >= 1 && parsed <= this.totalSlides) {
      this.goToSlide(parsed - 1, { revealAllSteps: false });
      return true;
    }
    const foundIdx = this.slides.findIndex(
      (s) => (s.dataset.slideId || '').toUpperCase() === q
    );
    if (foundIdx >= 0) {
      this.goToSlide(foundIdx, { revealAllSteps: false });
      return true;
    }
    return false;
  }

  bindEvents() {
    if (this.slideNumInput) {
      const syncInput = () => {
        this.slideNumInput.value = this.toFaDigits(String(this.currentSlideIndex + 1).padStart(2, '0'));
      };

      const releaseFocus = () => {
        try {
          const len = this.slideNumInput.value.length;
          this.slideNumInput.setSelectionRange(len, len);
        } catch (err) {}
        this.slideNumInput.blur();
        this.stage?.focus({ preventScroll: true });
      };

      this.slideNumInput.addEventListener('click', (e) => {
        e.stopPropagation();
        this.slideNumInput.select();
      });

      this.slideNumInput.addEventListener('focus', () => {
        this.slideNumInput.select();
      });

      this.slideNumInput.addEventListener('keydown', (e) => {
        e.stopPropagation();
        if (e.key === 'Enter') {
          e.preventDefault();
          if (!this.jumpByQuery(this.slideNumInput.value)) syncInput();
          releaseFocus();
        } else if (e.key === 'Escape') {
          e.preventDefault();
          syncInput();
          releaseFocus();
        }
      });

      this.slideNumInput.addEventListener('blur', () => {
        syncInput();
        try {
          window.getSelection()?.removeAllRanges();
        } catch (err) {}
      });
    }

    // Swapped Persian RTL Arrows: ArrowLeft = Next, ArrowRight = Previous
    window.addEventListener('keydown', (e) => {
      if (document.activeElement === this.slideNumInput) return;

      if (e.key === ' ' || e.key === 'ArrowLeft' || e.key === 'PageDown') {
        e.preventDefault();
        this.next();
      } else if (e.key === 'ArrowRight' || e.key === 'PageUp' || e.key === 'Backspace') {
        e.preventDefault();
        this.prev();
      } else if (e.key === 'Home') {
        e.preventDefault();
        this.goToSlide(0);
      } else if (e.key === 'End') {
        e.preventDefault();
        this.goToSlide(this.totalSlides - 1);
      } else if (e.key.toLowerCase() === 'h') {
        e.preventDefault();
        this.toggleHud();
      } else if (e.key.toLowerCase() === 'b') {
        e.preventDefault();
        this.toggleDrawer();
      } else if (e.key.toLowerCase() === 'r') {
        e.preventDefault();
        this.resetTimers();
      } else if (e.key.toLowerCase() === 'f') {
        e.preventDefault();
        this.toggleFullscreen();
      } else if (e.key === 'Escape') {
        this.toggleDrawer(false);
      }
    });

    document.addEventListener('click', (e) => {
      if (e.target.closest('input, button, a, label, .sim-controls, #presenter-hud, #backup-drawer, #deck-status')) {
        return;
      }
      this.next();
    });

    this.drawerClose?.addEventListener('click', () => this.toggleDrawer(false));
    this.drawer?.addEventListener('click', (e) => {
      if (e.target === this.drawer) this.toggleDrawer(false);
    });
  }
}

document.addEventListener('DOMContentLoaded', () => {
  window.mirasaDeck = new MirasaStageController();
});
