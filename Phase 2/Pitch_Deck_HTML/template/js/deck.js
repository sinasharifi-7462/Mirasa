/**
 * MIRASA (میراسا) — Minimalist White-Mode HTML Presentation Controller
 * Adapted from AmiraliNotFound/srs_presentation for Pure #FFFFFF 16:9 Decks
 *
 * Controls:
 *  - Space / ArrowRight / PageDown / Click : Advance step or next slide
 *  - ArrowLeft / PageUp / Backspace        : Step back or previous slide
 *  - Home / End                             : First / Last slide
 *  - Click slide counter + Enter            : Jump directly to slide ID/index
 *  - H                                      : Toggle Presenter HUD + timers
 *  - R                                      : Reset presentation & slot timers
 *  - B                                      : Toggle Slide / Backup Q&A Drawer
 *  - F                                      : Toggle Fullscreen
 */

class MirasaDeckController {
  constructor() {
    this.stage = document.getElementById('stage');
    this.slides = Array.from(document.querySelectorAll('.slide'));
    this.totalSlides = this.slides.length;
    this.coreSlidesCount = this.slides.filter((s) => s.dataset.isBackup !== 'true').length || this.totalSlides;

    this.currentSlideIndex = 0;
    this.currentStepIndex = -1;

    // Chrome elements
    this.deckLogos = document.getElementById('deck-logos');
    this.deckSource = document.getElementById('deck-source');
    this.deckStatus = document.getElementById('deck-status');
    this.speakerBadge = document.getElementById('speaker-badge');
    this.slideNumInput = document.getElementById('slide-num-input');
    this.slideTotal = document.getElementById('slide-total');

    // Presenter HUD elements
    this.hud = document.getElementById('presenter-hud');
    this.hudSlide = document.getElementById('hud-slide');
    this.hudSpeaker = document.getElementById('hud-speaker');
    this.hudElapsed = document.getElementById('hud-elapsed');
    this.hudRemain = document.getElementById('hud-remain');
    this.hudNotes = document.getElementById('hud-notes');

    // Backup Drawer
    this.drawer = document.getElementById('backup-drawer');
    this.drawerGrid = document.getElementById('drawer-grid');
    this.drawerClose = document.getElementById('drawer-close');

    // Timers
    this.totalElapsedSec = 0;
    this.slotRemainingSec = 0;
    this.timerHandle = null;
    this.cursorTimer = null;

    this.init();
  }

  init() {
    this.scaleStage();
    window.addEventListener('resize', () => this.scaleStage());

    this.buildDrawer();
    this.bindEvents();
    this.goToSlide(0, { revealAllSteps: false });
    this.startTimerLoop();
    this.resetCursorTimer();
  }

  /* Scale logical 1920x1080 stage cleanly into any viewport */
  scaleStage() {
    if (!this.stage) return;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const scale = Math.min(vw / 1920, vh / 1080);
    this.stage.style.transform = `scale(${scale})`;
  }

  getSlideSteps(slideEl) {
    return Array.from(slideEl.querySelectorAll('.step'));
  }

  goToSlide(index, { revealAllSteps = false } = {}) {
    if (index < 0 || index >= this.totalSlides) return;

    // Hide all slides
    this.slides.forEach((s) => s.classList.remove('active'));

    this.currentSlideIndex = index;
    const activeSlide = this.slides[index];
    activeSlide.classList.add('active');

    // Reset or reveal steps
    const steps = this.getSlideSteps(activeSlide);
    if (revealAllSteps) {
      steps.forEach((st) => st.classList.add('visible'));
      this.currentStepIndex = steps.length - 1;
    } else {
      steps.forEach((st) => st.classList.remove('visible'));
      this.currentStepIndex = -1;
      // Reveal any step marked data-step-initial="true"
      steps.forEach((st, idx) => {
        if (st.dataset.stepInitial === 'true') {
          st.classList.add('visible');
          this.currentStepIndex = idx;
        }
      });
    }

    // Update visual swap layers if slide uses data-swap-step
    this.syncVisualSwap(activeSlide);

    // Update slot countdown budget
    this.slotRemainingSec = parseInt(activeSlide.dataset.timeBudget || '60', 10);

    // Sync corner chrome & HUD
    this.syncChrome(activeSlide);
    this.syncHud(activeSlide);
    this.syncDrawerHighlight();
  }

  syncVisualSwap(slideEl) {
    const layers = Array.from(slideEl.querySelectorAll('.visual-swap > .visual-layer'));
    if (!layers.length) return;
    const stepNum = this.currentStepIndex + 1;
    let activeLayer = layers[0];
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
    const steps = this.getSlideSteps(activeSlide);
    if (this.currentStepIndex + 1 < steps.length) {
      this.currentStepIndex += 1;
      steps[this.currentStepIndex].classList.add('visible');
      this.syncVisualSwap(activeSlide);
      return;
    }
    if (this.currentSlideIndex + 1 < this.totalSlides) {
      this.goToSlide(this.currentSlideIndex + 1, { revealAllSteps: false });
    }
  }

  prev() {
    const activeSlide = this.slides[this.currentSlideIndex];
    const steps = this.getSlideSteps(activeSlide);
    if (this.currentStepIndex >= 0 && steps[this.currentStepIndex]?.dataset.stepInitial !== 'true') {
      steps[this.currentStepIndex].classList.remove('visible');
      this.currentStepIndex -= 1;
      this.syncVisualSwap(activeSlide);
      return;
    }
    if (this.currentSlideIndex > 0) {
      this.goToSlide(this.currentSlideIndex - 1, { revealAllSteps: true });
    }
  }

  syncChrome(slideEl) {
    const hideChrome = slideEl.dataset.hideChrome === 'true';
    const isBackup = slideEl.dataset.isBackup === 'true';
    const slideNum = slideEl.dataset.slideNum || String(this.currentSlideIndex + 1).padStart(2, '0');
    const speaker = slideEl.dataset.speaker || '';
    const source = slideEl.dataset.source || '';

    if (this.deckLogos) {
      this.deckLogos.classList.toggle('is-hidden', hideChrome);
    }
    if (this.deckStatus) {
      this.deckStatus.classList.toggle('is-hidden', hideChrome);
    }
    if (this.deckSource) {
      this.deckSource.textContent = source;
      this.deckSource.classList.toggle('is-hidden', !source || hideChrome);
    }
    if (this.speakerBadge) {
      this.speakerBadge.textContent = speaker;
    }
    if (this.slideNumInput) {
      this.slideNumInput.value = slideNum;
    }
    if (this.slideTotal) {
      this.slideTotal.textContent = isBackup ? 'Backup' : String(this.coreSlidesCount);
    }
  }

  syncHud(slideEl) {
    if (!this.hud) return;
    const slideId = slideEl.dataset.slideId || `SLIDE-${this.currentSlideIndex + 1}`;
    const speaker = slideEl.dataset.speaker || 'Team';
    const notes = slideEl.dataset.speakerNotes || 'No spoken notes set for this slide.';

    if (this.hudSlide) this.hudSlide.textContent = `${slideId} (${this.currentSlideIndex + 1}/${this.totalSlides})`;
    if (this.hudSpeaker) this.hudSpeaker.textContent = speaker;
    if (this.hudNotes) this.hudNotes.textContent = notes;
    this.renderTimers();
  }

  formatTime(sec) {
    const sign = sec < 0 ? '-' : '';
    const abs = Math.abs(sec);
    const m = Math.floor(abs / 60);
    const s = abs % 60;
    return `${sign}${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }

  renderTimers() {
    if (this.hudElapsed) {
      this.hudElapsed.textContent = `${this.formatTime(this.totalElapsedSec)} / 18:00`;
    }
    if (this.hudRemain) {
      this.hudRemain.textContent = this.formatTime(this.slotRemainingSec);
      this.hudRemain.classList.remove('warn', 'over');
      if (this.slotRemainingSec <= 0) {
        this.hudRemain.classList.add('over');
      } else if (this.slotRemainingSec <= 30) {
        this.hudRemain.classList.add('warn');
      }
    }
  }

  startTimerLoop() {
    if (this.timerHandle) clearInterval(this.timerHandle);
    this.timerHandle = setInterval(() => {
      this.totalElapsedSec += 1;
      this.slotRemainingSec -= 1;
      this.renderTimers();
    }, 1000);
  }

  resetTimers() {
    this.totalElapsedSec = 0;
    const activeSlide = this.slides[this.currentSlideIndex];
    this.slotRemainingSec = parseInt(activeSlide?.dataset.timeBudget || '60', 10);
    this.renderTimers();
  }

  buildDrawer() {
    if (!this.drawerGrid) return;
    this.drawerGrid.innerHTML = '';
    this.slides.forEach((slide, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'drawer-btn';
      btn.dataset.targetIndex = String(idx);
      const id = slide.dataset.slideId || `Slide ${idx + 1}`;
      const title = slide.querySelector('.slide-title, .cover-hero, .closing-title')?.textContent?.trim() || id;
      const speaker = slide.dataset.speaker || '';
      btn.innerHTML = `<strong>${id}</strong> — ${title}<small>${speaker}</small>`;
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

  resetCursorTimer() {
    document.body.classList.remove('cursor-hidden');
    if (this.cursorTimer) clearTimeout(this.cursorTimer);
    this.cursorTimer = setTimeout(() => {
      if (document.activeElement !== this.slideNumInput) {
        document.body.classList.add('cursor-hidden');
      }
    }, 2500);
  }

  jumpByInput(rawVal) {
    const query = rawVal.trim().toUpperCase();
    if (!query) return;

    // Match by numeric index (1-based) or backup ID like B1
    const byNum = parseInt(query, 10);
    if (!Number.isNaN(byNum) && byNum >= 1 && byNum <= this.totalSlides) {
      this.goToSlide(byNum - 1, { revealAllSteps: false });
      return;
    }

    const foundIdx = this.slides.findIndex(
      (s) => (s.dataset.slideNum || '').toUpperCase() === query || (s.dataset.slideId || '').toUpperCase() === query
    );
    if (foundIdx >= 0) {
      this.goToSlide(foundIdx, { revealAllSteps: false });
    }
  }

  bindEvents() {
    document.addEventListener('keydown', (e) => {
      if (document.activeElement === this.slideNumInput) {
        if (e.key === 'Enter') {
          e.preventDefault();
          this.jumpByInput(this.slideNumInput.value);
          this.slideNumInput.blur();
          this.stage?.focus();
        } else if (e.key === 'Escape') {
          e.preventDefault();
          this.syncChrome(this.slides[this.currentSlideIndex]);
          this.slideNumInput.blur();
          this.stage?.focus();
        }
        return;
      }

      if (e.key === ' ' || e.key === 'ArrowRight' || e.key === 'PageDown') {
        e.preventDefault();
        this.next();
      } else if (e.key === 'ArrowLeft' || e.key === 'PageUp' || e.key === 'Backspace') {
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

    this.stage?.addEventListener('click', (e) => {
      if (e.target.closest('input, button, a, #presenter-hud, #backup-drawer')) return;
      this.next();
    });

    this.drawerClose?.addEventListener('click', () => this.toggleDrawer(false));
    this.drawer?.addEventListener('click', (e) => {
      if (e.target === this.drawer) this.toggleDrawer(false);
    });

    document.addEventListener('mousemove', () => this.resetCursorTimer());
  }
}

document.addEventListener('DOMContentLoaded', () => {
  window.mirasaDeck = new MirasaDeckController();
});
