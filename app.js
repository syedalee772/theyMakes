/**
 * THEY MAKES // DESIGN STYLE & AI DIRECTION STUDIO
 * Comprehensive interactive logic with Advanced Zoom, Prompt Lab, Split Compare, and Framing
 */

document.addEventListener('DOMContentLoaded', () => {
  const styles = window.DESIGN_STYLES || [];
  if (!styles.length) {
    console.error('No design styles data found.');
    return;
  }

  // --- Core State ---
  let currentIndex = 0;
  let activeCategory = 'All';
  let searchQuery = '';
  let favoritesOnly = false;

  // Zoom & Pan State (Viewer)
  let zoomLevel = 1.0;
  let panX = 0;
  let panY = 0;
  let isDragging = false;
  let dragStartX = 0;
  let dragStartY = 0;
  let startPanX = 0;
  let startPanY = 0;

  // Advanced Feature States
  let isCompareMode = false;
  let compareIndex = (currentIndex + 1) % styles.length;
  const aspectRatios = ['fit', '1:1', '4:5', '9:16', '16:9'];
  let currentRatioIdx = 0;

  // Prompt Lab State
  let labModel = 'midjourney';
  let labRatio = '16:9';
  let labModifiers = new Set(['volumetric lighting', '35mm analog film grain']);
  const surpriseConcepts = [
    "A futuristic architectural pavilion at sunset",
    "A cybernetic samurai walking through a rain-slick metropolis",
    "Luxury glass perfume bottle packaging on black obsidian",
    "A vintage electric sports car parked outside an alpine chalet",
    "An editorial fashion portrait with bold avant-garde draping",
    "A cozy retro coffee shop interior in Kyoto during autumn",
    "A surreal desert oasis with floating prismatic monoliths",
    "A retro-futuristic audio cassette deck with glowing Nixie tubes",
    "A botanical laboratory filled with luminescent flora and moss",
    "An expressive heroic bronze sculpture in a brutalist plaza",
    "A vibrant street food festival under neon lantern canopies",
    "A deep-space orbital station observing an emerald aurora nebula"
  ];

  // Load favorites
  let favorites = new Set();
  try {
    const savedFavs = localStorage.getItem('theymakes_favorites');
    if (savedFavs) {
      favorites = new Set(JSON.parse(savedFavs));
    }
  } catch (e) {}

  // Restore last selected index
  try {
    const savedIdx = localStorage.getItem('theymakes_last_index');
    if (savedIdx !== null && !isNaN(parseInt(savedIdx, 10))) {
      const parsed = parseInt(savedIdx, 10);
      if (parsed >= 0 && parsed < styles.length) {
        currentIndex = parsed;
        compareIndex = (currentIndex + 1) % styles.length;
      }
    }
  } catch (e) {}

  const categories = ['All', ...new Set(styles.map(s => s.category))];

  // --- DOM Elements ---
  const styleCounterBadge = document.getElementById('styleCounterBadge');
  if (styleCounterBadge) {
    styleCounterBadge.textContent = `${styles.length} MOVEMENTS`;
  }
  const viewerStage = document.getElementById('viewerStage');
  const viewerAmbientHalo = document.getElementById('viewerAmbientHalo');
  const mainArtImage = document.getElementById('mainArtImage');
  const imageSkeleton = document.getElementById('imageSkeleton');
  const zoomPanViewport = document.getElementById('zoomPanViewport');
  const framingMaskContainer = document.getElementById('framingMaskContainer');

  // Viewer Floating Badges & Controls
  const viewerBadgeIndex = document.getElementById('viewerBadgeIndex');
  const viewerBadgeCategory = document.getElementById('viewerBadgeCategory');
  const viewerChipTitle = document.getElementById('viewerChipTitle');
  const viewerChipEra = document.getElementById('viewerChipEra');
  const viewerAiBtn = document.getElementById('viewerAiBtn');
  const toggleCompareBtn = document.getElementById('toggleCompareBtn');
  const aspectRatioBtn = document.getElementById('aspectRatioBtn');
  const aspectRatioLabel = document.getElementById('aspectRatioLabel');

  // Zoom Controls
  const zoomInBtn = document.getElementById('zoomInBtn');
  const zoomOutBtn = document.getElementById('zoomOutBtn');
  const zoomResetBtn = document.getElementById('zoomResetBtn');
  const zoomLevelBtn = document.getElementById('zoomLevelBtn');
  const zoomLevelText = document.getElementById('zoomLevelText');

  // Left Panel Details
  const frameIndexBadge = document.getElementById('frameIndexBadge');
  const frameCategoryBadge = document.getElementById('frameCategoryBadge');
  const specimenTitle = document.getElementById('specimenTitle');
  const specimenEra = document.getElementById('specimenEra');
  const specimenDescription = document.getElementById('specimenDescription');
  const specimenTags = document.getElementById('specimenTags');
  const paletteSwatches = document.getElementById('paletteSwatches');
  const copyPaletteBtn = document.getElementById('copyPaletteBtn');

  // AI Prompt Directives
  const aiPromptText = document.getElementById('aiPromptText');
  const copyAiPromptBtn = document.getElementById('copyAiPromptBtn');
  const copyAiKeywordsBtn = document.getElementById('copyAiKeywordsBtn');
  const cardPromptLabBtn = document.getElementById('cardPromptLabBtn');
  const exportBriefBtn = document.getElementById('exportBriefBtn');

  // Left Action Buttons
  const copyNameBtn = document.getElementById('copyNameBtn');
  const favoriteToggleBtn = document.getElementById('favoriteToggleBtn');
  const downloadBtn = document.getElementById('downloadBtn');
  const fullscreenBtn = document.getElementById('fullscreenBtn');

  // Navigation Buttons
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const viewerPrevBtn = document.getElementById('viewerPrevBtn');
  const viewerNextBtn = document.getElementById('viewerNextBtn');
  const randomBtn = document.getElementById('randomBtn');

  // Search & Explorer List
  const searchInput = document.getElementById('searchInput');
  const searchClearBtn = document.getElementById('searchClearBtn');
  const categoryTabs = document.getElementById('categoryTabs');
  const favFilterBtn = document.getElementById('favFilterBtn');
  const openGridBtn = document.getElementById('openGridBtn');
  const openPromptLabBtn = document.getElementById('openPromptLabBtn');
  const shortcutsBtn = document.getElementById('shortcutsBtn');
  const pickerStyleList = document.getElementById('pickerStyleList');
  const collectionCount = document.getElementById('collectionCount');

  // Compare Stage Elements
  const compareStage = document.getElementById('compareStage');
  const compareTitleA = document.getElementById('compareTitleA');
  const compareEraA = document.getElementById('compareEraA');
  const compareImgA = document.getElementById('compareImgA');
  const compareSwatchesA = document.getElementById('compareSwatchesA');
  const compareCopyBtnA = document.getElementById('compareCopyBtnA');
  const compareSelectB = document.getElementById('compareSelectB');
  const compareEraB = document.getElementById('compareEraB');
  const compareImgB = document.getElementById('compareImgB');
  const compareSwatchesB = document.getElementById('compareSwatchesB');
  const compareCopyBtnB = document.getElementById('compareCopyBtnB');

  // Grid Modal
  const gridModal = document.getElementById('gridModal');
  const closeGridBtn = document.getElementById('closeGridBtn');
  const modalSearchInput = document.getElementById('modalSearchInput');
  const modalFilterBar = document.getElementById('modalFilterBar');
  const modalGridContent = document.getElementById('modalGridContent');

  // Prompt Lab Modal
  const promptLabModal = document.getElementById('promptLabModal');
  const closePromptLabBtn = document.getElementById('closePromptLabBtn');
  const promptLabStyleName = document.getElementById('promptLabStyleName');
  const labSubjectInput = document.getElementById('labSubjectInput');
  const labSurpriseSubjectBtn = document.getElementById('labSurpriseSubjectBtn');
  const promptModelPills = document.getElementById('promptModelPills');
  const promptRatioPills = document.getElementById('promptRatioPills');
  const promptModifierPills = document.getElementById('promptModifierPills');
  const labPromptOutput = document.getElementById('labPromptOutput');
  const labCopyPromptBtn = document.getElementById('labCopyPromptBtn');

  // Shortcuts Modal
  const shortcutsModal = document.getElementById('shortcutsModal');
  const closeShortcutsBtn = document.getElementById('closeShortcutsBtn');

  // Lightbox
  const lightboxOverlay = document.getElementById('lightboxOverlay');
  const closeLightboxBtn = document.getElementById('closeLightboxBtn');
  const lightboxImage = document.getElementById('lightboxImage');
  const lightboxTitle = document.getElementById('lightboxTitle');
  const lightboxEra = document.getElementById('lightboxEra');
  const lightboxCopyAiBtn = document.getElementById('lightboxCopyAiBtn');

  // Toast
  const toast = document.getElementById('toast');
  const toastText = document.getElementById('toastText');
  let toastTimer = null;

  function showToast(message) {
    if (toastTimer) clearTimeout(toastTimer);
    toastText.textContent = message;
    toast.classList.add('show');
    toastTimer = setTimeout(() => {
      toast.classList.remove('show');
    }, 2400);
  }

  // --- Dynamic Lighting Engine ---
  function updateDynamicLighting(palette, customAuraColor = null) {
    if (!palette || !palette.length) return;
    const c1 = customAuraColor || palette[0] || '#D9381E';
    const c2 = palette[1] || '#8b5cf6';
    const c3 = palette[2] || '#ec4899';

    document.documentElement.style.setProperty('--accent-1', c1);
    document.documentElement.style.setProperty('--accent-2', c2);
    document.documentElement.style.setProperty('--accent-3', c3);
    document.documentElement.style.setProperty('--accent-glow', `${c1}44`);

    if (viewerAmbientHalo) {
      viewerAmbientHalo.style.background = `radial-gradient(ellipse at 50% 50%, ${c1}3d 0%, ${c2}22 45%, transparent 75%)`;
    }
  }

  // --- Advanced Pan & Zoom Engine ---
  function applyTransform() {
    mainArtImage.style.transform = `translate3d(${panX}px, ${panY}px, 0px) scale(${zoomLevel})`;
    zoomLevelText.textContent = `${Math.round(zoomLevel * 100)}%`;

    if (zoomLevel > 1.0) {
      zoomPanViewport.classList.add('is-zoomed');
    } else {
      zoomPanViewport.classList.remove('is-zoomed');
    }
  }

  function resetZoom() {
    zoomLevel = 1.0;
    panX = 0;
    panY = 0;
    applyTransform();
  }

  function setZoom(newZoom, targetClientX = null, targetClientY = null) {
    const clamped = Math.min(5.0, Math.max(1.0, newZoom));
    if (clamped === zoomLevel) return;

    if (targetClientX !== null && targetClientY !== null && zoomPanViewport) {
      const rect = zoomPanViewport.getBoundingClientRect();
      const originX = targetClientX - (rect.left + rect.width / 2);
      const originY = targetClientY - (rect.top + rect.height / 2);
      const factor = clamped / zoomLevel;
      panX = originX - (originX - panX) * factor;
      panY = originY - (originY - panY) * factor;
    }

    zoomLevel = clamped;
    if (zoomLevel <= 1.0) {
      panX = 0;
      panY = 0;
    }
    applyTransform();
  }

  function zoomStep(delta) {
    setZoom(zoomLevel + delta);
  }

  // Wheel Zoom
  if (zoomPanViewport) {
    zoomPanViewport.addEventListener('wheel', (e) => {
      e.preventDefault();
      const zoomFactor = -e.deltaY * 0.0018;
      setZoom(zoomLevel + zoomFactor * zoomLevel, e.clientX, e.clientY);
    }, { passive: false });

    // Drag to Pan
    zoomPanViewport.addEventListener('mousedown', (e) => {
      if (zoomLevel <= 1.0) return;
      isDragging = true;
      dragStartX = e.clientX;
      dragStartY = e.clientY;
      startPanX = panX;
      startPanY = panY;
      zoomPanViewport.classList.add('is-dragging');
    });

    window.addEventListener('mousemove', (e) => {
      if (!isDragging) return;
      panX = startPanX + (e.clientX - dragStartX);
      panY = startPanY + (e.clientY - dragStartY);
      applyTransform();
    });

    window.addEventListener('mouseup', () => {
      if (isDragging) {
        isDragging = false;
        zoomPanViewport.classList.remove('is-dragging');
      }
    });

    // Double-click toggle
    zoomPanViewport.addEventListener('dblclick', (e) => {
      if (zoomLevel > 1.1) {
        resetZoom();
      } else {
        setZoom(2.4, e.clientX, e.clientY);
      }
    });
  }

  zoomInBtn.addEventListener('click', () => zoomStep(0.35));
  zoomOutBtn.addEventListener('click', () => zoomStep(-0.35));
  zoomResetBtn.addEventListener('click', resetZoom);
  zoomLevelBtn.addEventListener('click', resetZoom);

  // --- Aspect Ratio Framing Cycle ---
  function cycleAspectRatio() {
    currentRatioIdx = (currentRatioIdx + 1) % aspectRatios.length;
    const ratio = aspectRatios[currentRatioIdx];
    framingMaskContainer.setAttribute('data-ratio', ratio);
    aspectRatioLabel.textContent = ratio.toUpperCase();
    showToast(`Framing set to ${ratio.toUpperCase()}`);
    resetZoom();
  }

  if (aspectRatioBtn) {
    aspectRatioBtn.addEventListener('click', cycleAspectRatio);
  }

  // --- Core Style Selector ---
  function selectStyle(index, shouldScrollList = false) {
    if (index < 0) index = styles.length - 1;
    if (index >= styles.length) index = 0;
    currentIndex = index;

    const style = styles[currentIndex];
    resetZoom();

    // Persist
    try {
      localStorage.setItem('theymakes_last_index', currentIndex);
    } catch (e) {}

    // Dynamic lighting
    updateDynamicLighting(style.palette);

    // Update Viewer Badges
    const indexStr = `${String(style.index).padStart(3, '0')} / ${String(styles.length).padStart(3, '0')}`;
    if (viewerBadgeIndex) viewerBadgeIndex.textContent = indexStr;
    if (viewerBadgeCategory) viewerBadgeCategory.textContent = style.category;
    if (viewerChipTitle) viewerChipTitle.textContent = style.title;
    if (viewerChipEra) viewerChipEra.textContent = style.era;

    // Update Left Panel Details
    if (frameIndexBadge) frameIndexBadge.textContent = indexStr;
    if (frameCategoryBadge) frameCategoryBadge.textContent = style.category;
    if (specimenTitle) specimenTitle.textContent = style.title;
    if (specimenEra) specimenEra.textContent = `— ${style.era}`;
    if (specimenDescription) specimenDescription.textContent = style.description;

    // AI Prompt Directives
    const promptString = style.aiPrompt || `in the design style of ${style.title}: ${style.description}`;
    if (aiPromptText) {
      aiPromptText.textContent = promptString;
    }

    // Palette Swatches (Interactive: Click to copy hex or set aura!)
    if (paletteSwatches) {
      paletteSwatches.innerHTML = '';
      style.palette.forEach((hex, i) => {
        const dot = document.createElement('div');
        dot.className = 'swatch-dot';
        dot.style.backgroundColor = hex;
        dot.title = `Color: ${hex.toUpperCase()} (Click to copy & activate aura)`;
        dot.addEventListener('click', (e) => {
          e.stopPropagation();
          updateDynamicLighting(style.palette, hex);
          navigator.clipboard.writeText(hex.toUpperCase()).then(() => {
            showToast(`Copied ${hex.toUpperCase()} & set aura`);
          });
        });
        paletteSwatches.appendChild(dot);
      });
    }

    // Tags
    if (specimenTags) {
      specimenTags.innerHTML = '';
      style.tags.forEach(tag => {
        const pill = document.createElement('span');
        pill.className = 'tag-pill';
        pill.textContent = `#${tag}`;
        pill.addEventListener('click', () => {
          searchInput.value = tag;
          searchQuery = tag;
          searchClearBtn.style.display = 'inline';
          renderPickerList();
        });
        specimenTags.appendChild(pill);
      });
    }

    // Favorite State
    const isFav = favorites.has(style.id);
    favoriteToggleBtn.classList.toggle('active', isFav);

    // Large Image Loading
    const imgPath = style.imagePath;
    const thumbPath = style.thumbPath;

    imageSkeleton.classList.remove('hidden');
    mainArtImage.classList.remove('loaded');

    const tempImg = new Image();
    tempImg.src = imgPath;
    tempImg.onload = () => {
      mainArtImage.src = imgPath;
      mainArtImage.alt = `${style.title} design style specimen`;
      mainArtImage.classList.add('loaded');
      imageSkeleton.classList.add('hidden');
    };
    tempImg.onerror = () => {
      mainArtImage.src = thumbPath;
      mainArtImage.classList.add('loaded');
      imageSkeleton.classList.add('hidden');
    };

    // Update Highlight in Left List
    updatePickerListActive(shouldScrollList);

    // If compare mode active, update compare pane A
    if (isCompareMode) {
      renderCompareStage();
    }
  }

  // --- Copy Palette & Brief ---
  if (copyPaletteBtn) {
    copyPaletteBtn.addEventListener('click', () => {
      const pal = styles[currentIndex].palette;
      const text = pal.join(', ').toUpperCase();
      navigator.clipboard.writeText(text).then(() => {
        showToast(`Palette copied: ${text}`);
      });
    });
  }

  if (exportBriefBtn) {
    exportBriefBtn.addEventListener('click', () => {
      const s = styles[currentIndex];
      const brief = [
        `### THEY MAKES // Creative Direction Brief`,
        `**Movement**: ${s.title}`,
        `**Category**: ${s.category}`,
        `**Era**: ${s.era}`,
        `**Description**: ${s.description}`,
        `**Palette**: ${s.palette.join(', ').toUpperCase()}`,
        `**Keywords**: ${s.aiKeywords}`,
        `**AI Prompt Directive**:`,
        `> ${s.aiPrompt}`
      ].join('\n\n');

      navigator.clipboard.writeText(brief).then(() => {
        showToast(`Exported "${s.title}" Creative Brief to clipboard!`);
      });
    });
  }

  // --- Render Categories Tabs (Left Panel) ---
  function renderCategoryTabs() {
    categoryTabs.innerHTML = '';
    categories.forEach(cat => {
      const tab = document.createElement('button');
      tab.type = 'button';
      tab.className = `category-tab ${cat === activeCategory ? 'active' : ''}`;
      tab.textContent = cat;
      tab.addEventListener('click', () => {
        activeCategory = cat;
        updateActiveCategoryTabs();
        renderPickerList();
      });
      categoryTabs.appendChild(tab);
    });
  }

  function updateActiveCategoryTabs() {
    categoryTabs.querySelectorAll('.category-tab').forEach(tab => {
      tab.classList.toggle('active', tab.textContent === activeCategory);
    });
    modalFilterBar.querySelectorAll('.modal-filter-pill').forEach(pill => {
      pill.classList.toggle('active', pill.dataset.category === activeCategory);
    });
  }

  // --- Render Picker List (Left Panel) ---
  function renderPickerList() {
    pickerStyleList.innerHTML = '';
    const q = (searchInput.value || '').toLowerCase().trim();

    const filtered = styles.filter(item => {
      const matchCat = (activeCategory === 'All') || (item.category === activeCategory);
      const matchFav = !favoritesOnly || favorites.has(item.id);
      if (!q) return matchCat && matchFav;
      return matchCat && matchFav && (
        item.title.toLowerCase().includes(q) ||
        item.era.toLowerCase().includes(q) ||
        item.category.toLowerCase().includes(q) ||
        item.tags.some(t => t.toLowerCase().includes(q))
      );
    });

    collectionCount.textContent = `Showing ${filtered.length} styles`;

    if (!filtered.length) {
      pickerStyleList.innerHTML = `<div style="grid-column: 1/-1; padding: 40px 10px; text-align: center; color: var(--text-muted); font-size: 0.85rem;">No design styles match your filter.</div>`;
      return;
    }

    filtered.forEach(item => {
      const origIdx = styles.findIndex(s => s.id === item.id);
      const isSelected = (origIdx === currentIndex);

      const card = document.createElement('div');
      card.className = `picker-card ${isSelected ? 'active' : ''}`;
      card.id = `picker-card-${origIdx}`;
      card.innerHTML = `
        <div class="picker-card-thumb-wrap">
          <img class="picker-card-thumb" src="${item.thumbPath}" alt="${item.title}" loading="lazy" onerror="this.src='${item.imagePath}'" />
        </div>
        <div class="picker-card-body">
          <span class="picker-card-title" title="${item.title}">${item.title}</span>
          <span class="picker-card-era">${item.era}</span>
        </div>
      `;

      card.addEventListener('click', () => {
        selectStyle(origIdx, true);
      });

      pickerStyleList.appendChild(card);
    });
  }

  function updatePickerListActive(shouldScroll = true) {
    document.querySelectorAll('.picker-card').forEach(card => {
      card.classList.remove('active');
    });
    const activeEl = document.getElementById(`picker-card-${currentIndex}`);
    if (activeEl) {
      activeEl.classList.add('active');
      if (shouldScroll) {
        activeEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    }
  }

  // --- Dual-Style Split Compare Mode ---
  function initCompareDropdown() {
    if (!compareSelectB) return;
    compareSelectB.innerHTML = '';
    styles.forEach((s, idx) => {
      const opt = document.createElement('option');
      opt.value = idx;
      opt.textContent = `${s.title} (${s.era})`;
      if (idx === compareIndex) opt.selected = true;
      compareSelectB.appendChild(opt);
    });

    compareSelectB.addEventListener('change', () => {
      compareIndex = parseInt(compareSelectB.value, 10);
      renderCompareStage();
    });
  }

  function toggleCompareMode(forceState = null) {
    isCompareMode = (forceState !== null) ? forceState : !isCompareMode;
    if (isCompareMode) {
      compareStage.style.display = 'flex';
      toggleCompareBtn.classList.add('active');
      renderCompareStage();
      showToast('Split Compare Mode active');
    } else {
      compareStage.style.display = 'none';
      toggleCompareBtn.classList.remove('active');
      showToast('Exited Compare Mode');
    }
  }

  function renderCompareStage() {
    if (!isCompareMode) return;
    const sA = styles[currentIndex];
    const sB = styles[compareIndex];

    // Side A
    compareTitleA.textContent = sA.title;
    compareEraA.textContent = `${sA.category} • ${sA.era}`;
    compareImgA.src = sA.imagePath;
    compareSwatchesA.innerHTML = '';
    sA.palette.forEach(hex => {
      const dot = document.createElement('div');
      dot.className = 'compare-swatch';
      dot.style.backgroundColor = hex;
      compareSwatchesA.appendChild(dot);
    });
    compareCopyBtnA.onclick = () => {
      navigator.clipboard.writeText(sA.aiPrompt).then(() => showToast(`Copied ${sA.title} prompt`));
    };

    // Side B
    compareSelectB.value = compareIndex;
    compareEraB.textContent = `${sB.category} • ${sB.era}`;
    compareImgB.src = sB.imagePath;
    compareSwatchesB.innerHTML = '';
    sB.palette.forEach(hex => {
      const dot = document.createElement('div');
      dot.className = 'compare-swatch';
      dot.style.backgroundColor = hex;
      compareSwatchesB.appendChild(dot);
    });
    compareCopyBtnB.onclick = () => {
      navigator.clipboard.writeText(sB.aiPrompt).then(() => showToast(`Copied ${sB.title} prompt`));
    };
  }

  if (toggleCompareBtn) {
    toggleCompareBtn.addEventListener('click', () => toggleCompareMode());
  }

  // --- AI Prompt Lab & Customizer Studio ---
  function openPromptLab() {
    const s = styles[currentIndex];
    promptLabStyleName.textContent = `Active Movement: ${s.title} (${s.category})`;
    promptLabModal.classList.add('open');
    promptLabModal.setAttribute('aria-hidden', 'false');
    updatePromptLabOutput();
    labSubjectInput.focus();
  }

  function closePromptLab() {
    promptLabModal.classList.remove('open');
    promptLabModal.setAttribute('aria-hidden', 'true');
  }

  function updatePromptLabOutput() {
    const s = styles[currentIndex];
    const subject = (labSubjectInput.value || 'A design concept').trim();
    const styleCore = s.title;
    const category = s.category.toLowerCase();
    const tags = s.tags.slice(0, 4).map(t => t.toLowerCase()).join(', ');
    const mods = Array.from(labModifiers).join(', ');

    let prompt = '';
    if (labModel === 'midjourney') {
      prompt = `${subject}, in the distinctive design style of ${styleCore}, featuring ${tags}, authentic ${category} visual language, ${mods} --ar ${labRatio} --style raw --v 6.1 --stylize 250`;
    } else if (labModel === 'dalle') {
      prompt = `High quality aesthetic illustration depicting ${subject}. Rendered authentically in the ${styleCore} design movement (${category}). Incorporating ${tags}. Dramatic ${mods}, meticulous art direction, ultra-detailed textures.`;
    } else if (labModel === 'flux') {
      prompt = `${subject}, ${styleCore} design style, ${tags}, ${mods}, authentic ${category} aesthetic, editorial art direction, 8k crisp details`;
    } else if (labModel === 'sd') {
      prompt = `(${styleCore} style:1.3), ${subject}, (${tags}:1.1), (${mods}:1.2), masterwork, high aesthetic, authentic ${category} design, intricate details`;
    } else { // gemini imagen
      prompt = `A stunning visual composition of ${subject} crafted in the classic ${styleCore} design style. Featuring signature ${tags}, ${mods}, high-fidelity art direction, true to ${category} design principles.`;
    }

    labPromptOutput.textContent = prompt;
  }

  if (openPromptLabBtn) openPromptLabBtn.addEventListener('click', openPromptLab);
  if (cardPromptLabBtn) cardPromptLabBtn.addEventListener('click', openPromptLab);
  if (closePromptLabBtn) closePromptLabBtn.addEventListener('click', closePromptLab);
  if (promptLabModal) {
    promptLabModal.addEventListener('click', (e) => {
      if (e.target === promptLabModal) closePromptLab();
    });
  }

  if (labSubjectInput) {
    labSubjectInput.addEventListener('input', updatePromptLabOutput);
  }

  if (labSurpriseSubjectBtn) {
    labSurpriseSubjectBtn.addEventListener('click', () => {
      const pick = surpriseConcepts[Math.floor(Math.random() * surpriseConcepts.length)];
      labSubjectInput.value = pick;
      updatePromptLabOutput();
    });
  }

  // Model Pills
  if (promptModelPills) {
    promptModelPills.querySelectorAll('.model-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        promptModelPills.querySelectorAll('.model-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        labModel = btn.dataset.model;
        updatePromptLabOutput();
      });
    });
  }

  // Ratio Pills
  if (promptRatioPills) {
    promptRatioPills.querySelectorAll('.ratio-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        promptRatioPills.querySelectorAll('.ratio-pill').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        labRatio = btn.dataset.ar;
        updatePromptLabOutput();
      });
    });
  }

  // Modifier Pills
  if (promptModifierPills) {
    promptModifierPills.querySelectorAll('.mod-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        const mod = btn.dataset.mod;
        if (labModifiers.has(mod)) {
          labModifiers.delete(mod);
          btn.classList.remove('active');
        } else {
          labModifiers.add(mod);
          btn.classList.add('active');
        }
        updatePromptLabOutput();
      });
    });
  }

  if (labCopyPromptBtn) {
    labCopyPromptBtn.addEventListener('click', () => {
      const text = labPromptOutput.textContent;
      navigator.clipboard.writeText(text).then(() => {
        showToast(`Copied customized ${labModel.toUpperCase()} prompt!`);
        closePromptLab();
      });
    });
  }

  // --- Shortcuts Cheat-Sheet Modal ---
  function openShortcutsModal() {
    shortcutsModal.classList.add('open');
    shortcutsModal.setAttribute('aria-hidden', 'false');
  }

  function closeShortcutsModal() {
    shortcutsModal.classList.remove('open');
    shortcutsModal.setAttribute('aria-hidden', 'true');
  }

  if (shortcutsBtn) shortcutsBtn.addEventListener('click', openShortcutsModal);
  if (closeShortcutsBtn) closeShortcutsBtn.addEventListener('click', closeShortcutsModal);
  if (shortcutsModal) {
    shortcutsModal.addEventListener('click', (e) => {
      if (e.target === shortcutsModal) closeShortcutsModal();
    });
  }

  // --- Visual Grid View Modal ---
  function openGridModal() {
    gridModal.classList.add('open');
    gridModal.setAttribute('aria-hidden', 'false');
    modalSearchInput.value = '';
    modalSearchInput.focus();
    renderModalGrid();
  }

  function closeGridModal() {
    gridModal.classList.remove('open');
    gridModal.setAttribute('aria-hidden', 'true');
  }

  function initModalFilters() {
    modalFilterBar.innerHTML = '';
    categories.forEach(cat => {
      const pill = document.createElement('button');
      pill.type = 'button';
      pill.className = `modal-filter-pill ${cat === activeCategory ? 'active' : ''}`;
      pill.textContent = cat;
      pill.dataset.category = cat;
      pill.addEventListener('click', () => {
        activeCategory = cat;
        updateActiveCategoryTabs();
        renderPickerList();
        renderModalGrid();
      });
      modalFilterBar.appendChild(pill);
    });
  }

  function renderModalGrid() {
    modalGridContent.innerHTML = '';
    const q = (modalSearchInput.value || '').toLowerCase().trim();

    const filtered = styles.filter(item => {
      const matchCat = (activeCategory === 'All') || (item.category === activeCategory);
      const matchFav = !favoritesOnly || favorites.has(item.id);
      if (!q) return matchCat && matchFav;
      return matchCat && matchFav && (
        item.title.toLowerCase().includes(q) ||
        item.era.toLowerCase().includes(q) ||
        item.category.toLowerCase().includes(q) ||
        item.tags.some(t => t.toLowerCase().includes(q))
      );
    });

    if (!filtered.length) {
      modalGridContent.innerHTML = `<div style="grid-column: 1/-1; padding: 60px 20px; text-align: center; color: var(--text-muted);">No design movements found.</div>`;
      return;
    }

    filtered.forEach(item => {
      const origIdx = styles.findIndex(s => s.id === item.id);
      const isSelected = (origIdx === currentIndex);

      const card = document.createElement('div');
      card.className = `grid-card ${isSelected ? 'active' : ''}`;
      card.innerHTML = `
        <div class="grid-card-thumb-wrap">
          <img class="grid-card-thumb" src="${item.thumbPath}" alt="${item.title}" loading="lazy" onerror="this.src='${item.imagePath}'" />
          <div class="grid-card-badge">${item.category}</div>
        </div>
        <div class="grid-card-body">
          <div class="grid-card-title">${item.title}</div>
          <div class="grid-card-era">${item.era}</div>
          <div class="grid-card-desc">${item.description}</div>
        </div>
      `;

      card.addEventListener('click', () => {
        selectStyle(origIdx, true);
        closeGridModal();
      });

      modalGridContent.appendChild(card);
    });
  }

  // --- Fullscreen Lightbox ---
  function openLightbox() {
    const style = styles[currentIndex];
    lightboxImage.src = style.imagePath;
    lightboxTitle.textContent = style.title;
    lightboxEra.textContent = `${style.category} • ${style.era}`;
    lightboxOverlay.classList.add('open');
    lightboxOverlay.setAttribute('aria-hidden', 'false');
  }

  function closeLightbox() {
    lightboxOverlay.classList.remove('open');
    lightboxOverlay.setAttribute('aria-hidden', 'true');
  }

  // --- Prompt Clipboard Copy ---
  function copyStyleAiPrompt() {
    const style = styles[currentIndex];
    const textToCopy = style.aiPrompt || `in the design style of ${style.title}: ${style.description}`;

    navigator.clipboard.writeText(textToCopy).then(() => {
      showToast(`✨ Copied AI prompt for ${style.title}`);
    }).catch(err => {
      console.error('Clipboard copy failed:', err);
      showToast('Copied to clipboard');
    });
  }

  function copyStyleKeywords() {
    const style = styles[currentIndex];
    const textToCopy = style.aiKeywords || `${style.title.toLowerCase()} style, ${style.tags.join(', ').toLowerCase()}`;

    navigator.clipboard.writeText(textToCopy).then(() => {
      showToast(`Copied keywords for ${style.title}`);
    });
  }

  copyAiPromptBtn.addEventListener('click', copyStyleAiPrompt);
  copyAiKeywordsBtn.addEventListener('click', copyStyleKeywords);
  if (viewerAiBtn) viewerAiBtn.addEventListener('click', copyStyleAiPrompt);
  if (lightboxCopyAiBtn) lightboxCopyAiBtn.addEventListener('click', copyStyleAiPrompt);

  // --- Standard Button Events ---
  prevBtn.addEventListener('click', () => selectStyle(currentIndex - 1, true));
  nextBtn.addEventListener('click', () => selectStyle(currentIndex + 1, true));
  viewerPrevBtn.addEventListener('click', () => selectStyle(currentIndex - 1, true));
  viewerNextBtn.addEventListener('click', () => selectStyle(currentIndex + 1, true));

  randomBtn.addEventListener('click', () => {
    let newIdx = currentIndex;
    while (styles.length > 1 && newIdx === currentIndex) {
      newIdx = Math.floor(Math.random() * styles.length);
    }
    selectStyle(newIdx, true);
    showToast(`Surprise: ${styles[newIdx].title}`);
  });

  // Favorite Button
  favoriteToggleBtn.addEventListener('click', () => {
    const id = styles[currentIndex].id;
    if (favorites.has(id)) {
      favorites.delete(id);
      favoriteToggleBtn.classList.remove('active');
      showToast(`Removed from favorites`);
    } else {
      favorites.add(id);
      favoriteToggleBtn.classList.add('active');
      showToast(`Saved to favorites`);
    }
    try {
      localStorage.setItem('theymakes_favorites', JSON.stringify(Array.from(favorites)));
    } catch (e) {}
    renderPickerList();
  });

  // Filter Favorites Only
  favFilterBtn.addEventListener('click', () => {
    favoritesOnly = !favoritesOnly;
    favFilterBtn.classList.toggle('active', favoritesOnly);
    showToast(favoritesOnly ? 'Showing favorites only' : 'Showing all styles');
    renderPickerList();
  });

  // Copy Name
  copyNameBtn.addEventListener('click', () => {
    const title = styles[currentIndex].title;
    navigator.clipboard.writeText(title).then(() => {
      showToast(`Copied "${title}" to clipboard`);
    });
  });

  // Download High-Res
  downloadBtn.addEventListener('click', () => {
    const style = styles[currentIndex];
    const link = document.createElement('a');
    link.href = style.imagePath;
    link.download = style.filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    showToast(`Downloading ${style.title}...`);
  });

  // Fullscreen
  fullscreenBtn.addEventListener('click', openLightbox);

  // Search input
  searchInput.addEventListener('input', () => {
    searchClearBtn.style.display = searchInput.value ? 'inline' : 'none';
    renderPickerList();
  });

  searchClearBtn.addEventListener('click', () => {
    searchInput.value = '';
    searchClearBtn.style.display = 'none';
    renderPickerList();
    searchInput.focus();
  });

  // Grid Modal
  openGridBtn.addEventListener('click', openGridModal);
  closeGridBtn.addEventListener('click', closeGridModal);
  gridModal.addEventListener('click', (e) => {
    if (e.target === gridModal) closeGridModal();
  });
  modalSearchInput.addEventListener('input', renderModalGrid);

  // Lightbox Close
  closeLightboxBtn.addEventListener('click', closeLightbox);
  lightboxOverlay.addEventListener('click', (e) => {
    if (e.target === lightboxOverlay) closeLightbox();
  });

  // Keyboard Shortcuts
  document.addEventListener('keydown', (e) => {
    const isInputFocused = (
      document.activeElement === searchInput || 
      document.activeElement === modalSearchInput || 
      document.activeElement === labSubjectInput
    );

    if (e.key === 'Escape') {
      if (promptLabModal.classList.contains('open')) {
        closePromptLab();
      } else if (shortcutsModal.classList.contains('open')) {
        closeShortcutsModal();
      } else if (gridModal.classList.contains('open')) {
        closeGridModal();
      } else if (lightboxOverlay.classList.contains('open')) {
        closeLightbox();
      } else if (isCompareMode) {
        toggleCompareMode(false);
      } else {
        resetZoom();
      }
      return;
    }

    if (isInputFocused) return;

    if (e.key === 'ArrowLeft' || e.key === 'h') {
      selectStyle(currentIndex - 1, true);
    } else if (e.key === 'ArrowRight' || e.key === 'l') {
      selectStyle(currentIndex + 1, true);
    } else if (e.key === ' ' || e.key === 'r') {
      e.preventDefault();
      randomBtn.click();
    } else if (e.key === '/') {
      e.preventDefault();
      searchInput.focus();
    } else if (e.key === 'f') {
      if (lightboxOverlay.classList.contains('open')) {
        closeLightbox();
      } else {
        openLightbox();
      }
    } else if (e.key === 'g') {
      if (gridModal.classList.contains('open')) {
        closeGridModal();
      } else {
        openGridModal();
      }
    } else if (e.key === 'x') {
      toggleCompareMode();
    } else if (e.key === 'p') {
      openPromptLab();
    } else if (e.key === '?') {
      openShortcutsModal();
    } else if (e.key === '+' || e.key === '=') {
      zoomStep(0.35);
    } else if (e.key === '-' || e.key === '_') {
      zoomStep(-0.35);
    } else if (e.key === '0') {
      resetZoom();
    } else if (e.key === 'c') {
      copyStyleAiPrompt();
    }
  });

  // --- Initial Boot ---
  renderCategoryTabs();
  initModalFilters();
  initCompareDropdown();
  renderPickerList();
  selectStyle(currentIndex, true);
});
