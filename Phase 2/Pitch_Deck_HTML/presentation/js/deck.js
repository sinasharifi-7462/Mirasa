/**
 * MIRASA (میراسا) — Minimalist White-Mode Stage Controller Engine
 * 14-Slide Persian RTL Engine (Space / ArrowLeft = Next, ArrowRight = Prev)
 *
 * Features:
 *  - Manifest-driven 14-slide assembly
 *  - Zero speaker names on visible chrome (slides 01-13 & footer); HUD-only metadata
 *  - Bottom-left: UT & Faculty of Engineering logos ONLY (Mirasa mark moved large to top-left!)
 *  - Bottom-right: Clean Persian counter ("۰۱ / ۱۴") with inline jump input
 *  - Hidden Spacebar-Synced Presenter HUD ('H' / 'M'), Slide Drawer ('B'), Timers ('R'), Fullscreen ('F')
 */

class MirasaStageController {
  constructor() {
    this.stage = document.getElementById('stage');
    this.manifest = Array.isArray(window.MIRASA_SLIDES) ? window.MIRASA_SLIDES : [];

    // Footer & Minimal Corner Chrome
    this.deckLogos = document.getElementById('deck-logos');
    this.deckStatus = document.getElementById('deck-status');
    this.slideNumInput = document.getElementById('slide-num-input');
    this.slideTotal = document.getElementById('slide-total');

    // Presenter HUD ('H') — Spacebar-Synced Teleprompter
    this.hud = document.getElementById('presenter-hud');
    this.hudSlide = document.getElementById('hud-slide');
    this.hudSpeaker = document.getElementById('hud-speaker');
    this.hudElapsed = document.getElementById('hud-elapsed');
    this.hudRemain = document.getElementById('hud-remain');
    this.hudStepBadge = document.getElementById('hud-step-badge');
    this.hudStepDots = document.getElementById('hud-step-dots');
    this.hudModeBtn = document.getElementById('hud-mode-btn');
    this.hudCoaching = document.getElementById('hud-coaching');
    this.hudNotes = document.getElementById('hud-notes');
    this.hudNextPreview = document.getElementById('hud-next-preview');
    this.hudShowAllBeats = false;
    this.metaBySlideId = new Map();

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

    if (revealAll && document.body) {
      document.body.classList.add('reveal-all-mode');
    }

    this.goToSlide(initialIdx, { revealAllSteps: revealAll, targetStep });

    if (revealAll) {
      const renderAll = () => this.prepareForPrint();
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(() => setTimeout(renderAll, 200));
      } else {
        setTimeout(renderAll, 300);
      }
    }

    // Ensure print preview reveals canvas visuals cleanly even without ?all=1
    window.addEventListener('beforeprint', () => this.prepareForPrint());
  }

  prepareForPrint() {
    this.slides.forEach((s) => {
      s.querySelectorAll('.step').forEach((el) => el.classList.add('visible'));
    });
    if (window.MirasaVisuals && typeof window.MirasaVisuals.renderAllStaticForPrint === 'function') {
      window.MirasaVisuals.renderAllStaticForPrint();
    }
  }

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
      this.metaBySlideId.set(meta.id, meta);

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
    sec.innerHTML = `
      <header class="slide-head">
        <h2 class="slide-title">${this.escapeHtml(meta.titleFa)}</h2>
      </header>
      <div class="placeholder-frame"><p>در حال تکمیل...</p></div>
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
    this.renderHudMonologue(slideEl, stepMeta);
  }

  goToSlide(targetIndex, { revealAllSteps = false, targetStep = null } = {}) {
    if (targetIndex < 0 || targetIndex >= this.totalSlides) return;

    this.slides.forEach((s, idx) => {
      s.classList.toggle('active', idx === targetIndex);
      s.classList.toggle('is-before', idx < targetIndex);
      s.classList.toggle('is-after', idx > targetIndex);
    });
    this.currentSlideIndex = targetIndex;
    const activeSlide = this.slides[targetIndex];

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
    this.updateFooterAndHud(activeSlide, { skipMonologue: true });
    this.syncDrawerHighlight();
    this.syncSlideVideos(activeSlide, { revealAllSteps });

    try {
      const hashTag = activeSlide.dataset.slideNum || String(targetIndex + 1).padStart(2, '0');
      window.history.replaceState(null, '', `#${hashTag}`);
    } catch (err) {}
  }

  syncSlideVideos(activeSlide, { revealAllSteps = false } = {}) {
    const isRevealAll = revealAllSteps || Boolean(document.body && document.body.classList.contains('reveal-all-mode'));
    this.slides.forEach((slide) => {
      const videos = slide.querySelectorAll('video');
      videos.forEach((video) => {
        if (slide !== activeSlide || isRevealAll) {
          try {
            video.pause();
            video.currentTime = 0;
          } catch (err) {}
        } else {
          try {
            video.currentTime = 0;
            const playPromise = video.play();
            if (playPromise && typeof playPromise.catch === 'function') {
              playPromise.catch(() => {
                video.muted = true;
                this.syncMuteButton(video);
                video.play().catch(() => {});
              });
            }
          } catch (err) {}
        }
        this.syncMuteButton(video);
      });
    });
  }

  syncMuteButton(video) {
    if (!video || !video.id) return;
    const muteBtn = document.querySelector(`.video-btn-mute[data-video-target="${video.id}"]`);
    if (muteBtn) {
      muteBtn.textContent = video.muted ? 'وصل صدا' : 'قطع صدا';
    }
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
      const isActive = layer === activeLayer;
      layer.classList.toggle('is-active-layer', isActive);
      layer.style.opacity = isActive ? '1' : '0';
      layer.style.pointerEvents = isActive ? 'auto' : 'none';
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

  updateFooterAndHud(slide, { skipMonologue = false } = {}) {
    this.syncFooterVisibility(slide);

    const currentNum = String(this.currentSlideIndex + 1).padStart(2, '0');
    const totalNum = String(this.totalSlides).padStart(2, '0');

    if (this.slideNumInput && document.activeElement !== this.slideNumInput) {
      this.slideNumInput.value = this.toFaDigits(currentNum);
    }
    if (this.slideTotal) this.slideTotal.textContent = this.toFaDigits(totalNum);

    if (this.hud) {
      const slideId = slide.dataset.slideId || `SLIDE-${currentNum}`;
      if (this.hudSlide) this.hudSlide.textContent = `${slideId} (${currentNum}/${totalNum})`;
      if (this.hudSpeaker) this.hudSpeaker.textContent = slide.dataset.speaker || '-';
      if (!skipMonologue) {
        this.renderHudMonologue(slide, this.getStepGroups(slide));
      }
      this.renderTimers();
    }
  }

  getSlideMeta(slideEl) {
    if (!slideEl) return null;
    return this.metaBySlideId.get(slideEl.dataset.slideId) || this.manifest[this.currentSlideIndex] || null;
  }

  renderHudMonologue(slideEl, stepMeta) {
    if (!this.hud || !this.hudNotes || !slideEl) return;
    const meta = this.getSlideMeta(slideEl);
    const beats = Array.isArray(meta?.stepMonologues) ? meta.stepMonologues : [];
    const totalBeats = beats.length;

    if (this.hudCoaching) {
      this.hudCoaching.textContent = meta?.coaching ? `لحن و اجرا: ${meta.coaching}` : '';
    }

    if (!totalBeats) {
      if (this.hudStepBadge) this.hudStepBadge.textContent = 'یادداشت اسلاید';
      if (this.hudStepDots) this.hudStepDots.innerHTML = '';
      this.hudNotes.textContent = slideEl.dataset.speakerNotes || '';
      if (this.hudNextPreview) this.hudNextPreview.innerHTML = '';
      return;
    }

    // Match the exact active beat for this.currentStep (exact match first, else nearest <= currentStep)
    let activeIdx = beats.findIndex((b) => Number(b.step) === this.currentStep);
    if (activeIdx < 0) {
      activeIdx = 0;
      beats.forEach((b, idx) => {
        if (Number(b.step) <= this.currentStep) activeIdx = idx;
      });
    }

    const activeBeat = beats[activeIdx];
    const nextBeat = beats[activeIdx + 1] || null;
    const nextSlideMeta = this.manifest[this.currentSlideIndex + 1] || null;

    if (this.hudStepBadge) {
      this.hudStepBadge.textContent =
        totalBeats === 1
          ? 'اسلاید تک‌مرحله‌ای'
          : `گام ${this.toFaDigits(activeIdx + 1)} از ${this.toFaDigits(totalBeats)}`;
    }

    if (this.hudStepDots) {
      this.hudStepDots.innerHTML = '';
      beats.forEach((b, idx) => {
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.className = 'hud-step-dot' + (idx === activeIdx ? ' is-active' : idx < activeIdx ? ' is-past' : '');
        dot.title = b.label || `گام ${idx + 1}`;
        dot.setAttribute('aria-label', dot.title);
        dot.addEventListener('click', (e) => {
          e.stopPropagation();
          e.currentTarget?.blur?.();
          const sm = stepMeta || this.getStepGroups(slideEl);
          this.currentStep = Math.max(sm.minInitialStep, Math.min(sm.maxStep, Number(b.step)));
          this.applyStepState(slideEl, sm, { instant: false });
        });
        this.hudStepDots.appendChild(dot);
      });
    }

    if (this.hudModeBtn) {
      this.hudModeBtn.textContent = this.hudShowAllBeats ? 'فقط گام فعلی [M]' : 'نمای کل [M]';
      this.hudModeBtn.classList.toggle('is-all-mode', this.hudShowAllBeats);
    }

    const renderCard = (beat, isActive) => {
      const cls = isActive ? 'hud-beat-card is-active' : 'hud-beat-card is-inactive';
      const cueHtml = beat.cue
        ? `<div class="hud-beat-cue">${this.escapeHtml(beat.cue)}</div>`
        : '';
      return `
        <div class="${cls}" data-hud-beat-step="${Number(beat.step)}">
          <div class="hud-beat-head">
            <span class="hud-beat-title">${this.escapeHtml(beat.label || '')}</span>
          </div>
          ${cueHtml}
          <div class="hud-beat-text">${this.escapeHtml(beat.text || '')}</div>
        </div>
      `;
    };

    if (this.hudShowAllBeats) {
      this.hudNotes.innerHTML = beats.map((b, idx) => renderCard(b, idx === activeIdx)).join('');
      this.hudNotes.querySelectorAll('.hud-beat-card[data-hud-beat-step]').forEach((card) => {
        card.addEventListener('click', (e) => {
          e.stopPropagation();
          const targetBeatStep = parseInt(card.dataset.hudBeatStep || '0', 10);
          const sm = stepMeta || this.getStepGroups(slideEl);
          this.currentStep = Math.max(sm.minInitialStep, Math.min(sm.maxStep, targetBeatStep));
          this.applyStepState(slideEl, sm, { instant: false });
        });
      });
      const activeEl = this.hudNotes.querySelector('.hud-beat-card.is-active');
      if (activeEl && typeof activeEl.scrollIntoView === 'function') {
        try {
          activeEl.scrollIntoView({ block: 'nearest', behavior: 'auto' });
        } catch (err) {}
      }
    } else {
      this.hudNotes.innerHTML = renderCard(activeBeat, true);
      this.hudNotes.scrollTop = 0;
    }

    if (this.hudNextPreview) {
      if (nextBeat) {
        this.hudNextPreview.innerHTML = `<strong>با Space بعدی:</strong> ${this.escapeHtml(nextBeat.label || '')}`;
      } else if (nextSlideMeta) {
        this.hudNextPreview.innerHTML = `<strong>با Space بعدی ← اسلاید بعد:</strong> ${this.escapeHtml(nextSlideMeta.titleFa)} (${this.escapeHtml(nextSlideMeta.speakerShort)})`;
      } else {
        this.hudNextPreview.innerHTML = '<strong>پایان ارائه:</strong> آماده پرسش و پاسخ داوران (Q&amp;A)';
      }
    }
  }

  toggleHudMode() {
    this.hudShowAllBeats = !this.hudShowAllBeats;
    const activeSlide = this.slides[this.currentSlideIndex];
    if (activeSlide) {
      this.renderHudMonologue(activeSlide, this.getStepGroups(activeSlide));
    }
  }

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
      const statusBadge = `<span class="tag-status built">BUILT</span>`;

      btn.innerHTML = `
        <span class="drawer-btn-head">
          <strong>${num} · ${this.escapeHtml(id)}</strong>
          ${statusBadge}
        </span>
        <span class="drawer-btn-title">${this.escapeHtml(title)}</span>
        <small class="drawer-btn-speaker">${this.escapeHtml(slide.dataset.speakerShort || '')}</small>
      `;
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
    if (!this.hud) return;
    const isHidden = this.hud.classList.toggle('hud-hidden');
    this.hud.setAttribute('aria-hidden', isHidden ? 'true' : 'false');
  }

  toggleDrawer(forceState) {
    if (!this.drawer) return;
    let isHidden;
    if (typeof forceState === 'boolean') {
      isHidden = this.drawer.classList.toggle('drawer-hidden', !forceState);
    } else {
      isHidden = this.drawer.classList.toggle('drawer-hidden');
    }
    this.drawer.setAttribute('aria-hidden', isHidden ? 'true' : 'false');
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
    // Use physical e.code fallback so shortcuts work even in Persian (FA) keyboard layout
    window.addEventListener('keydown', (e) => {
      if (document.activeElement === this.slideNumInput) return;
      const key = (e.key || '').toLowerCase();
      const code = e.code || '';
      const hasMod = e.ctrlKey || e.metaKey || e.altKey;

      if (e.key === ' ' || code === 'Space' || e.key === 'ArrowLeft' || e.key === 'PageDown') {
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
      } else if (!hasMod && (key === 'h' || code === 'KeyH')) {
        e.preventDefault();
        this.toggleHud();
      } else if (!hasMod && (key === 'm' || code === 'KeyM')) {
        e.preventDefault();
        this.toggleHudMode();
      } else if (!hasMod && (key === 'b' || code === 'KeyB')) {
        e.preventDefault();
        this.toggleDrawer();
      } else if (!hasMod && (key === 'r' || code === 'KeyR')) {
        e.preventDefault();
        this.resetTimers();
      } else if (!hasMod && (key === 'f' || code === 'KeyF')) {
        e.preventDefault();
        this.toggleFullscreen();
      } else if (e.key === 'Escape') {
        this.toggleDrawer(false);
      }
    });

    document.querySelectorAll('.video-btn-replay').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const vid = document.getElementById(btn.dataset.videoTarget || '');
        if (!vid) return;
        try {
          vid.currentTime = 0;
          vid.play().catch(() => {});
        } catch (err) {}
      });
    });

    document.querySelectorAll('.video-btn-mute').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const vid = document.getElementById(btn.dataset.videoTarget || '');
        if (!vid) return;
        vid.muted = !vid.muted;
        this.syncMuteButton(vid);
      });
    });

    document.querySelectorAll('video.video-hook-player').forEach((vid) => {
      vid.addEventListener('click', (e) => {
        e.stopPropagation();
        if (vid.paused) {
          vid.play().catch(() => {});
        } else {
          vid.pause();
        }
      });
    });

    document.addEventListener('click', (e) => {
      if (e.target.closest('input, button, a, label, video, .video-controls, .sim-controls, #presenter-hud, #backup-drawer, #deck-status')) {
        return;
      }
      this.next();
    });

    this.hudModeBtn?.addEventListener('click', (e) => {
      e.stopPropagation();
      e.currentTarget?.blur?.();
      this.toggleHudMode();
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
