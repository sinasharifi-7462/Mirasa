/**
 * MIRASA (میراسا) — Minimalist White-Mode Stage Controller Engine
 * Modeled on #Presentations/#Ours (AmiraliNotFound/srs_presentation)
 *
 * Features:
 *  - Manifest-driven 20-slide assembly (Built slides + Auto-generated Placeholders)
 *  - Exact #Ours corner logo hiding (Slide 01) & closing fadeout (Slide 12)
 *  - Minimal bottom-right footer ("S. Sharifi • 01 / 20") w/ inline jump input
 *  - Dynamic physics & visual lifecycle hooks (window.MirasaVisuals)
 *  - Hidden Rehearsal Presenter HUD ('H'), Slide/Backup Drawer ('B'), Timers ('R')
 *  - KaTeX auto-rendering & 2s cursor inactivity auto-hide
 */

class MirasaStageController {
  constructor() {
    this.stage = document.getElementById('stage');
    this.manifest = Array.isArray(window.MIRASA_SLIDES) ? window.MIRASA_SLIDES : [];

    // Footer & Minimal Corner Chrome
    this.deckLogos = document.getElementById('deck-logos');
    this.deckSource = document.getElementById('deck-source');
    this.deckStatus = document.getElementById('deck-status');
    this.speakerBadge = document.getElementById('speaker-badge');
    this.slideNumInput = document.getElementById('slide-num-input');
    this.slideTotal = document.getElementById('slide-total');
    this.backupTag = document.getElementById('status-backup-tag');

    // Presenter HUD ('H')
    this.hud = document.getElementById('presenter-hud');
    this.hudSlide = document.getElementById('hud-slide');
    this.hudSpeaker = document.getElementById('hud-speaker');
    this.hudElapsed = document.getElementById('hud-elapsed');
    this.hudRemain = document.getElementById('hud-remain');
    this.hudNotes = document.getElementById('hud-notes');

    // Slide & Backup Navigator Drawer ('B')
    this.drawer = document.getElementById('backup-drawer');
    this.drawerGrid = document.getElementById('drawer-grid');
    this.drawerClose = document.getElementById('drawer-close');

    this.slides = [];
    this.totalSlides = 0;
    this.coreSlidesCount = 12;
    this.currentSlideIndex = 0;
    this.currentStepIndex = -1;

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
    this.goToSlide(initialIdx, { revealAllSteps: false });
  }

  /* ------------------------------------------------------------------------
   * 1. Manifest-Driven Assembly & Auto-Placeholder Generation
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

      // Sync canonical metadata attributes onto <section>
      section.dataset.slideId = meta.id;
      section.dataset.slideNum = meta.num;
      section.dataset.isBackup = meta.isBackup ? 'true' : 'false';
      section.dataset.backupLabel = meta.backupLabel || '';
      section.dataset.speaker = meta.speaker;
      section.dataset.speakerShort = meta.speakerShort;
      section.dataset.timeBudget = String(meta.timeBudget);
      section.dataset.hideLogos = meta.hideLogos ? 'true' : 'false';
      section.dataset.hideFooter = meta.hideFooter ? 'true' : 'false';
      section.dataset.source = meta.source || '';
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
    this.coreSlidesCount = this.manifest.filter((s) => !s.isBackup).length || this.totalSlides;
  }

  createPlaceholderSection(meta) {
    const sec = document.createElement('section');
    sec.className = 'slide layout-placeholder';

    const bulletsHtml = (meta.plannedBullets || [])
      .map((line, i) => `<li class="step${i < 2 ? '" data-step-initial="true' : ''}">${this.escapeHtml(line)}</li>`)
      .join('');

    const badgeText = meta.isBackup
      ? `BACKUP PLACEHOLDER · ${meta.backupLabel}`
      : `PLACEHOLDER · SLIDE ${meta.num} / 12`;

    sec.innerHTML = `
      <header class="slide-head">
        <h2 class="slide-title">${this.escapeHtml(meta.titleFa)}</h2>
        <span class="slide-kicker-en">${this.escapeHtml(meta.subtitleEn)}</span>
      </header>
      <div class="placeholder-frame">
        <div class="placeholder-top-meta">
          <span class="placeholder-badge">${this.escapeHtml(badgeText)}</span>
          <span class="placeholder-meta-info">${this.escapeHtml(meta.speaker)} · ${this.escapeHtml(meta.window)} (${meta.timeBudget}s)</span>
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
        (s.dataset.backupLabel || '').toUpperCase() === hash ||
        (s.dataset.slideNum || '').toUpperCase() === hash
    );
    return idx >= 0 ? idx : 0;
  }

  getSlideSteps(slideEl) {
    return Array.from(slideEl.querySelectorAll('.step'));
  }

  goToSlide(targetIndex, { revealAllSteps = false } = {}) {
    if (targetIndex < 0 || targetIndex >= this.totalSlides) return;

    this.slides.forEach((s) => s.classList.remove('active'));
    this.currentSlideIndex = targetIndex;
    const activeSlide = this.slides[targetIndex];
    activeSlide.classList.add('active');

    // Step reveal initialization
    const steps = this.getSlideSteps(activeSlide);
    if (revealAllSteps) {
      steps.forEach((st) => st.classList.add('visible'));
      this.currentStepIndex = steps.length - 1;
    } else {
      steps.forEach((st) => st.classList.remove('visible'));
      this.currentStepIndex = -1;
      steps.forEach((st, idx) => {
        if (st.dataset.stepInitial === 'true') {
          st.classList.add('visible');
          this.currentStepIndex = idx;
        }
      });
    }

    this.syncVisualSwap(activeSlide);

    // Activate any dynamic canvas/interactive code for this slide
    if (window.MirasaVisuals && typeof window.MirasaVisuals.activate === 'function') {
      window.MirasaVisuals.activate(activeSlide.dataset.slideId);
    }

    // Slot budget & footer/HUD sync
    this.slotRemainingSec = parseInt(activeSlide.dataset.timeBudget || '60', 10);
    this.updateFooterAndHud(activeSlide);
    this.syncDrawerHighlight();

    try {
      const hashTag = activeSlide.dataset.backupLabel || activeSlide.dataset.slideNum || String(targetIndex + 1);
      window.history.replaceState(null, '', `#${hashTag}`);
    } catch (err) {}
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

  /* ------------------------------------------------------------------------
   * 3. Exact #Ours Corner Logo & Minimal Footer Synchronization
   * ------------------------------------------------------------------------ */
  syncFooterVisibility(slide) {
    const hideLogos = this.currentSlideIndex === 0 || slide?.dataset.hideLogos === 'true';
    const hideFooter = slide?.dataset.hideFooter === 'true';
    const sourceText = slide?.dataset.source || '';

    if (this.deckLogos) {
      this.deckLogos.classList.toggle('is-hidden', hideLogos);
      this.deckLogos.classList.toggle('footer-faded', hideFooter);
    }
    if (this.deckStatus) {
      this.deckStatus.classList.toggle('footer-faded', hideFooter);
    }
    if (this.deckSource) {
      this.deckSource.textContent = sourceText;
      this.deckSource.classList.toggle('is-hidden', !sourceText || hideLogos);
      this.deckSource.classList.toggle('footer-faded', hideFooter);
    }
  }

  updateFooterAndHud(slide) {
    this.syncFooterVisibility(slide);

    const currentNum = String(this.currentSlideIndex + 1).padStart(2, '0');
    const totalNum = String(this.totalSlides).padStart(2, '0');
    const speakerShort = slide.dataset.speakerShort || 'Team';
    const backupLabel = slide.dataset.backupLabel || '';

    if (this.speakerBadge) this.speakerBadge.textContent = speakerShort;
    if (this.slideNumInput && document.activeElement !== this.slideNumInput) {
      this.slideNumInput.value = currentNum;
    }
    if (this.slideTotal) this.slideTotal.textContent = totalNum;
    if (this.backupTag) {
      this.backupTag.textContent = backupLabel ? `· ${backupLabel}` : '';
      this.backupTag.classList.toggle('is-hidden', !backupLabel);
    }

    // Update Presenter HUD ('H')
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
   * 4. Timers, Drawer & Events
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

      btn.innerHTML = `${statusBadge}<strong>${num} · ${this.escapeHtml(id)}</strong> — ${this.escapeHtml(title)}<small>${this.escapeHtml(slide.dataset.speaker || '')}</small>`;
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
    const q = rawVal.trim().toUpperCase();
    if (!q) return false;
    const parsed = parseInt(q, 10);
    if (!Number.isNaN(parsed) && parsed >= 1 && parsed <= this.totalSlides) {
      this.goToSlide(parsed - 1, { revealAllSteps: false });
      return true;
    }
    const foundIdx = this.slides.findIndex(
      (s) =>
        (s.dataset.backupLabel || '').toUpperCase() === q ||
        (s.dataset.slideId || '').toUpperCase() === q
    );
    if (foundIdx >= 0) {
      this.goToSlide(foundIdx, { revealAllSteps: false });
      return true;
    }
    return false;
  }

  bindEvents() {
    // Inline #slide-num-input handling matching #Ours exact UX
    if (this.slideNumInput) {
      const syncInput = () => {
        this.slideNumInput.value = String(this.currentSlideIndex + 1).padStart(2, '0');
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

    // Global Keyboard Shortcuts
    window.addEventListener('keydown', (e) => {
      if (document.activeElement === this.slideNumInput) return;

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

    // Click to advance (ignore interactive widgets, inputs, HUD, drawer, footer)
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
