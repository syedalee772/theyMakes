/**
 * TheyMakes AI Platform - Integrated Client Controller
 * Manages Navbar Auth, Auth Modals, Generator Modal, and Credit State
 */

(function() {
  // Styles for platform components (Auth Modal, Generator Modal, User Dropdown)
  const PLATFORM_CSS = `
    /* User Dropdown in Nav */
    .user-nav-wrap {
      position: relative;
      display: inline-flex;
      align-items: center;
    }
    .user-avatar-btn {
      display: inline-flex;
      align-items: center;
      gap: 9px;
      padding: 5px 14px 5px 6px;
      border-radius: 9999px;
      border: 1px solid var(--line);
      background: var(--pill-bg);
      color: var(--text-primary);
      cursor: pointer;
      font-size: 13px;
      font-weight: 500;
      transition: all 0.2s ease;
    }
    .user-avatar-btn:hover {
      border-color: var(--violet);
      background: rgba(110, 86, 207, 0.08);
    }
    .user-avatar-circle {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--gradient-heading);
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
    }
    .user-credit-chip {
      font-size: 11px;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 12px;
      background: rgba(110, 86, 207, 0.15);
      color: var(--violet);
    }
    .user-menu-dropdown {
      position: absolute;
      top: calc(100% + 10px);
      right: 0;
      width: 230px;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 16px;
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.25);
      backdrop-filter: blur(20px);
      padding: 8px;
      z-index: 10000;
      display: none;
      flex-direction: column;
      gap: 4px;
    }
    .user-menu-dropdown.show {
      display: flex;
      animation: fadeInDown 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .user-menu-header {
      padding: 10px 12px;
      border-bottom: 1px solid var(--line);
      margin-bottom: 4px;
    }
    .user-menu-email {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-primary);
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .user-menu-tier {
      font-size: 11px;
      color: var(--muted);
      margin-top: 3px;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .user-menu-tier .tier-tag {
      background: var(--badge-violet-bg);
      color: var(--violet);
      padding: 1px 6px;
      border-radius: 8px;
      font-weight: 700;
      text-transform: uppercase;
      font-size: 9px;
    }
    .user-menu-item {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 8px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      color: var(--text-secondary);
      text-decoration: none;
      cursor: pointer;
      border: none;
      background: transparent;
      width: 100%;
      text-align: left;
      transition: background 0.15s, color 0.15s;
    }
    .user-menu-item:hover {
      background: var(--pill-bg);
      color: var(--text-primary);
    }
    .user-menu-item.logout {
      color: #ef4444;
      border-top: 1px solid var(--line);
      margin-top: 4px;
      padding-top: 10px;
    }

    /* Modal Backdrop - Must sit above Studio Split Modal (z-index: 100000) */
    .tm-modal-backdrop {
      position: fixed;
      inset: 0;
      background: var(--modal-backdrop);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      z-index: 200000;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
      opacity: 0;
      transition: opacity 0.25s ease;
    }
    .tm-modal-backdrop.open {
      display: flex;
      opacity: 1;
    }
    .tm-modal-card {
      background: var(--panel);
      border: 1px solid var(--card-border);
      border-radius: 24px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.35);
      width: min(100%, 540px);
      max-height: 90vh;
      overflow-y: auto;
      padding: 32px;
      position: relative;
      transform: scale(0.96) translateY(10px);
      transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .tm-modal-backdrop.open .tm-modal-card {
      transform: scale(1) translateY(0);
    }
    .tm-modal-close {
      position: absolute;
      top: 20px;
      right: 20px;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid var(--line);
      background: var(--pill-bg);
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 16px;
      transition: all 0.2s ease;
    }
    .tm-modal-close:hover {
      background: var(--text-primary);
      color: var(--bg);
    }

    /* Generator Modal Specifics */
    .tm-generator-modal {
      width: min(100%, 780px);
    }
    .tm-input-group {
      margin-bottom: 18px;
    }
    .tm-label {
      display: block;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-secondary);
      margin-bottom: 7px;
      letter-spacing: -0.2px;
    }
    .tm-textarea {
      width: 100%;
      height: 110px;
      border-radius: 16px;
      border: 1px solid var(--search-border);
      background: var(--search-bg);
      color: var(--text-primary);
      padding: 14px 16px;
      font-size: 13px;
      line-height: 1.6;
      resize: vertical;
      outline: none;
      transition: border-color 0.2s;
    }
    .tm-textarea:focus {
      border-color: var(--violet);
    }
    .tm-ratio-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin-bottom: 18px;
    }
    .tm-ratio-btn {
      padding: 10px 8px;
      border-radius: 14px;
      border: 1px solid var(--line);
      background: var(--pill-bg);
      color: var(--text-secondary);
      font-size: 11px;
      font-weight: 600;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 4px;
      cursor: pointer;
      transition: all 0.2s;
    }
    .tm-ratio-btn.active, .tm-ratio-btn:hover {
      border-color: var(--violet);
      background: rgba(110, 86, 207, 0.1);
      color: var(--text-primary);
    }
    .tm-ratio-icon {
      border: 1.5px solid currentColor;
      border-radius: 3px;
    }
    .tm-ratio-icon.r-1-1 { width: 14px; height: 14px; }
    .tm-ratio-icon.r-16-9 { width: 20px; height: 11px; }
    .tm-ratio-icon.r-9-16 { width: 11px; height: 20px; }
    .tm-ratio-icon.r-4-5 { width: 13px; height: 16px; }

    /* Generator Result Preview */
    .tm-result-box {
      margin-top: 20px;
      border-radius: 18px;
      border: 1px solid var(--line);
      background: var(--modal-prompt-bg);
      padding: 16px;
      display: none;
      flex-direction: column;
      align-items: center;
      gap: 16px;
    }
    .tm-result-box.show {
      display: flex;
    }
    .tm-result-img {
      max-width: 100%;
      max-height: 440px;
      border-radius: 14px;
      object-fit: contain;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.2);
    }
    .tm-result-actions {
      display: flex;
      gap: 10px;
      width: 100%;
      justify-content: center;
      flex-wrap: wrap;
    }

    /* Loading Spinner */
    .tm-spinner {
      width: 22px;
      height: 22px;
      border: 2px solid rgba(255, 255, 255, 0.2);
      border-top-color: #ffffff;
      border-radius: 50%;
      animation: tmSpin 0.7s linear infinite;
      display: inline-block;
    }
    @keyframes tmSpin {
      to { transform: rotate(360deg); }
    }

    /* Generate Button on Cards */
    .card-generate-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      padding: 8px 12px;
      border-radius: 22px;
      font-size: 10.5px;
      font-weight: 600;
      line-height: 1.2;
      white-space: nowrap;
      flex-shrink: 0;
      border: 1px solid rgba(110, 86, 207, 0.32);
      background: rgba(110, 86, 207, 0.08);
      color: var(--violet);
      cursor: pointer;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .card-generate-btn:hover {
      background: var(--violet);
      color: #ffffff;
      border-color: var(--violet);
      transform: translateY(-1.5px);
      box-shadow: 0 4px 14px rgba(110, 86, 207, 0.28);
    }
    .card-generate-btn svg {
      width: 12px;
      height: 12px;
      flex-shrink: 0;
    }

    /* Floating Liquid-Glass Bubblemorphism Studio Button */
    .floating-studio-wrap {
      position: fixed;
      bottom: 28px;
      right: 28px;
      z-index: 95000;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      animation: studioBubbleFloat 5s ease-in-out infinite;
    }
    .floating-studio-ring {
      position: absolute;
      inset: -4px;
      border-radius: 9999px;
      background: conic-gradient(from var(--ring-angle, 0deg), rgba(124, 58, 237, 0.55), rgba(59, 130, 246, 0.45), rgba(236, 72, 153, 0.35), rgba(124, 58, 237, 0.55));
      filter: blur(10px);
      opacity: 0.45;
      pointer-events: none;
      transition: opacity 0.35s ease, inset 0.4s cubic-bezier(0.22, 1.4, 0.36, 1), filter 0.35s ease;
    }
    .floating-studio-wrap:hover .floating-studio-ring {
      opacity: 0.95;
      inset: -7px;
      filter: blur(14px);
    }
    .floating-studio-btn {
      position: relative;
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 8px 18px 8px 9px;
      border-radius: 9999px;
      text-decoration: none;
      font-family: Manrope, "DM Sans", sans-serif;
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: -0.2px;
      color: var(--text-primary) !important;
      background:
        radial-gradient(circle at var(--bx, 30%) var(--by, 20%), rgba(255, 255, 255, 0.55), transparent 58%),
        linear-gradient(145deg, rgba(255, 255, 255, 0.86), rgba(240, 238, 252, 0.72));
      border: 1px solid rgba(255, 255, 255, 0.85);
      backdrop-filter: blur(24px) saturate(200%);
      -webkit-backdrop-filter: blur(24px) saturate(200%);
      box-shadow:
        inset 0 2px 3px rgba(255, 255, 255, 0.95),
        inset 0 -4px 10px rgba(110, 86, 207, 0.14),
        0 14px 36px rgba(18, 18, 28, 0.14),
        0 4px 14px rgba(110, 86, 207, 0.18);
      overflow: hidden;
      cursor: pointer;
      transform: translate3d(var(--tx, 0px), var(--ty, 0px), 0) scale(1);
      transition:
        transform 0.32s cubic-bezier(0.22, 1.4, 0.36, 1),
        box-shadow 0.32s ease,
        border-color 0.32s ease,
        padding 0.32s cubic-bezier(0.22, 1.4, 0.36, 1);
      will-change: transform;
    }
    [data-theme="dark"] .floating-studio-btn {
      color: #ffffff !important;
      background:
        radial-gradient(circle at var(--bx, 30%) var(--by, 20%), rgba(183, 140, 255, 0.36), transparent 58%),
        linear-gradient(145deg, rgba(30, 28, 46, 0.88), rgba(16, 15, 26, 0.84));
      border: 1px solid rgba(255, 255, 255, 0.22);
      box-shadow:
        inset 0 1.5px 2px rgba(255, 255, 255, 0.32),
        inset 0 -4px 12px rgba(110, 86, 207, 0.28),
        0 16px 40px rgba(0, 0, 0, 0.55),
        0 4px 18px rgba(124, 58, 237, 0.25);
    }
    /* Liquid glass top meniscus sheen */
    .floating-studio-btn::before {
      content: "";
      position: absolute;
      top: 2px;
      left: 10%;
      right: 10%;
      height: 44%;
      border-radius: 9999px;
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.52), rgba(255, 255, 255, 0));
      pointer-events: none;
    }
    [data-theme="dark"] .floating-studio-btn::before {
      background: linear-gradient(180deg, rgba(255, 255, 255, 0.16), rgba(255, 255, 255, 0));
    }
    /* Prismatic sweep on hover */
    .floating-studio-btn::after {
      content: "";
      position: absolute;
      top: 0;
      left: -130%;
      width: 60%;
      height: 100%;
      background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.55), transparent);
      transform: skewX(-24deg);
      pointer-events: none;
      transition: left 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .floating-studio-wrap:hover {
      animation-play-state: paused;
    }
    .floating-studio-wrap:hover .floating-studio-btn {
      transform: translate3d(var(--tx, 0px), calc(var(--ty, 0px) - 3px), 0) scale(1.055);
      padding-right: 20px;
      border-color: rgba(124, 58, 237, 0.55);
      box-shadow:
        inset 0 2px 4px rgba(255, 255, 255, 0.98),
        inset 0 -5px 14px rgba(110, 86, 207, 0.22),
        0 22px 48px rgba(110, 86, 207, 0.32),
        0 6px 16px rgba(0, 0, 0, 0.12);
    }
    [data-theme="dark"] .floating-studio-wrap:hover .floating-studio-btn {
      border-color: rgba(183, 140, 255, 0.6);
      box-shadow:
        inset 0 2px 4px rgba(255, 255, 255, 0.42),
        inset 0 -5px 16px rgba(124, 58, 237, 0.45),
        0 22px 50px rgba(0, 0, 0, 0.65),
        0 0 32px rgba(139, 92, 246, 0.45);
    }
    .floating-studio-wrap:hover .floating-studio-btn::after {
      left: 165%;
    }
    .floating-studio-btn:active {
      transform: translate3d(var(--tx, 0px), var(--ty, 0px), 0) scale(0.94) !important;
      transition-duration: 0.12s;
    }
    /* Inner liquid orb for icon */
    .studio-orb-icon {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(135deg, #7c3aed, #4f46e5, #0284c7);
      color: #ffffff;
      box-shadow:
        inset 0 1.5px 3px rgba(255, 255, 255, 0.65),
        0 4px 12px rgba(110, 86, 207, 0.4);
      position: relative;
      z-index: 1;
      transition: transform 0.45s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.3s ease;
    }
    .floating-studio-wrap:hover .studio-orb-icon {
      transform: rotate(90deg) scale(1.08);
      box-shadow:
        inset 0 1.5px 4px rgba(255, 255, 255, 0.8),
        0 6px 18px rgba(124, 58, 237, 0.6);
    }
    .studio-orb-icon svg {
      width: 14px;
      height: 14px;
    }
    .studio-btn-label {
      position: relative;
      z-index: 1;
    }
    .studio-btn-arrow {
      position: relative;
      z-index: 1;
      width: 0;
      opacity: 0;
      overflow: hidden;
      display: inline-flex;
      align-items: center;
      transform: translateX(-6px);
      transition: width 0.3s cubic-bezier(0.22, 1.4, 0.36, 1), opacity 0.25s ease, transform 0.3s cubic-bezier(0.22, 1.4, 0.36, 1);
    }
    .floating-studio-wrap:hover .studio-btn-arrow {
      width: 14px;
      opacity: 0.9;
      transform: translateX(0);
    }
    @keyframes studioBubbleFloat {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-5px); }
    }
    @media (max-width: 640px) {
      .floating-studio-wrap {
        bottom: 18px;
        right: 18px;
      }
      .floating-studio-btn {
        padding: 7px 14px 7px 7px;
        font-size: 12.5px;
      }
      .studio-orb-icon {
        width: 26px;
        height: 26px;
      }
    }

    /* Blurred Prompt Lock Overlay (when signed out) */
    .modal-prompt-container {
      position: relative;
    }
    .modal-prompt-container.tm-has-lock {
      min-height: 175px;
      display: flex;
      align-items: center;
    }
    .modal-prompt.tm-locked {
      filter: blur(6px);
      -webkit-filter: blur(6px);
      user-select: none;
      -webkit-user-select: none;
      pointer-events: none;
      opacity: 0.7;
      width: 100%;
      transition: filter 0.3s ease, opacity 0.3s ease;
    }
    .tm-prompt-lock-overlay {
      position: absolute;
      inset: 0;
      z-index: 5;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 10px 14px;
      border-radius: inherit;
      background: radial-gradient(circle at center, rgba(255, 255, 255, 0.52) 0%, rgba(255, 255, 255, 0.22) 100%);
      backdrop-filter: blur(3px);
      -webkit-backdrop-filter: blur(3px);
    }
    [data-theme="dark"] .tm-prompt-lock-overlay {
      background: radial-gradient(circle at center, rgba(17, 17, 24, 0.72) 0%, rgba(12, 12, 18, 0.45) 100%);
    }
    .tm-lock-card {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      gap: 5px;
      padding: 12px 18px;
      border-radius: 16px;
      background: var(--panel);
      border: 1px solid var(--card-border);
      box-shadow: 0 10px 28px rgba(110, 86, 207, 0.18), 0 4px 10px rgba(0, 0, 0, 0.08);
      max-width: 260px;
      animation: tmLockPop 0.28s cubic-bezier(0.22, 1.4, 0.36, 1);
    }
    .tm-lock-icon-badge {
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--badge-violet-bg);
      color: var(--violet);
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .tm-lock-icon-badge svg {
      width: 13px;
      height: 13px;
    }
    .tm-lock-title {
      font-family: Manrope, sans-serif;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--text-primary);
      margin: 0;
    }
    .tm-lock-sub {
      font-size: 10.5px;
      color: var(--muted);
      margin: 0;
      line-height: 1.35;
    }
    .tm-lock-btn {
      margin-top: 3px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 15px;
      border-radius: 9999px;
      border: none;
      background: var(--violet);
      color: #ffffff;
      font-size: 11px;
      font-weight: 600;
      cursor: pointer;
      box-shadow: 0 6px 16px rgba(110, 86, 207, 0.32);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .tm-lock-btn:hover {
      transform: translateY(-1.5px);
      box-shadow: 0 8px 22px rgba(110, 86, 207, 0.42);
    }
    @keyframes tmLockPop {
      from { opacity: 0; transform: scale(0.92) translateY(6px); }
      to { opacity: 1; transform: scale(1) translateY(0); }
    }

    @keyframes fadeInDown {
      from { opacity: 0; transform: translateY(-8px); }
      to { opacity: 1; transform: translateY(0); }
    }
  `;

  // Crisp SVG Icons (No emojis)
  const ICON_SPARK = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>';
  const ICON_BOLT = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>';
  const ICON_USER = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>';
  const ICON_GEAR = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>';
  const ICON_LOGOUT = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>';
  const ICON_DOWNLOAD = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
  const ICON_REFRESH = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/></svg>';
  const ICON_HEART = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/></svg>';
  const ICON_CHEVRON = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>';
  const ICON_LOCK = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>';

  // Inject CSS
  const styleEl = document.createElement('style');
  styleEl.textContent = PLATFORM_CSS;
  document.head.appendChild(styleEl);

  // State
  let activeUser = null;
  let userCredits = { remaining: 3, limit: 3, tier: 'free' };
  let selectedAspectRatio = '1:1';

  // Initialize
  document.addEventListener('DOMContentLoaded', async () => {
    buildModals();
    buildFloatingStudioButton();
    setupAuthGates();
    await checkUserSession();
    syncModalPromptLock();
    enhanceCardsWithGenerateButtons();
    setupSplitModalGenerateButton();
  });

  function setupAuthGates() {
    // Capture-phase gate for Copy buttons across cards and modals
    document.addEventListener('click', (e) => {
      if (activeUser) return;
      const copyBtn = e.target.closest('[data-copy], #modalCopy');
      if (copyBtn) {
        e.preventDefault();
        e.stopImmediatePropagation();
        window.openAuthModal('signin');
      }
    }, true);

    // Observe Studio Split Modal (#modal) opening to blur/lock prompt when signed out
    const modalEl = document.getElementById('modal');
    if (modalEl) {
      const obs = new MutationObserver(() => {
        syncModalPromptLock();
      });
      obs.observe(modalEl, { attributes: true, attributeFilter: ['class'] });
    }
    const modalPromptEl = document.getElementById('modalPrompt');
    if (modalPromptEl) {
      const textObs = new MutationObserver(() => {
        syncModalPromptLock();
      });
      textObs.observe(modalPromptEl, { childList: true, characterData: true, subtree: true });
    }
  }

  function syncModalPromptLock() {
    const modalPrompt = document.getElementById('modalPrompt');
    const container = modalPrompt ? modalPrompt.closest('.modal-prompt-container') : null;
    if (!modalPrompt || !container) return;

    const existingOverlay = container.querySelector('.tm-prompt-lock-overlay');
    if (activeUser) {
      container.classList.remove('tm-has-lock');
      modalPrompt.classList.remove('tm-locked');
      if (existingOverlay) existingOverlay.remove();
      return;
    }

    container.classList.add('tm-has-lock');
    modalPrompt.classList.add('tm-locked');
    if (!existingOverlay) {
      const overlay = document.createElement('div');
      overlay.className = 'tm-prompt-lock-overlay';
      overlay.innerHTML = `
        <div class="tm-lock-card">
          <div class="tm-lock-icon-badge">${ICON_LOCK}</div>
          <p class="tm-lock-title">Sign in to unlock prompt</p>
          <p class="tm-lock-sub">Log in or sign up to copy &amp; generate.</p>
          <button type="button" class="tm-lock-btn">Sign In to Unlock</button>
        </div>
      `;
      overlay.querySelector('.tm-lock-btn').addEventListener('click', (e) => {
        e.stopPropagation();
        window.openAuthModal('signin');
      });
      container.appendChild(overlay);
    }
  }

  function buildFloatingStudioButton() {
    const isStudio = document.body.dataset.studioPage === 'true' || window.location.pathname.endsWith('studio.html');
    if (isStudio || document.querySelector('.floating-studio-wrap')) return;

    const wrap = document.createElement('div');
    wrap.className = 'floating-studio-wrap';

    const ring = document.createElement('div');
    ring.className = 'floating-studio-ring';

    const btn = document.createElement('a');
    btn.href = 'studio.html';
    btn.className = 'floating-studio-btn';
    btn.title = 'Open AI Image Studio';
    btn.innerHTML = `
      <span class="studio-orb-icon">${ICON_SPARK}</span>
      <span class="studio-btn-label">Studio</span>
      <span class="studio-btn-arrow">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
      </span>
    `;

    // Gate Studio button when signed out
    btn.addEventListener('click', (e) => {
      if (!activeUser) {
        e.preventDefault();
        window.openAuthModal('signin');
      }
    });

    // Interactive liquid-glass specular tracking & magnetic pull
    wrap.addEventListener('mousemove', (e) => {
      const rect = btn.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const px = Math.max(0, Math.min(100, (x / rect.width) * 100));
      const py = Math.max(0, Math.min(100, (y / rect.height) * 100));
      const dx = (x - rect.width / 2) * 0.16;
      const dy = (y - rect.height / 2) * 0.2;
      const angle = Math.atan2(y - rect.height / 2, x - rect.width / 2) * (180 / Math.PI) + 90;

      btn.style.setProperty('--bx', `${px}%`);
      btn.style.setProperty('--by', `${py}%`);
      btn.style.setProperty('--tx', `${dx.toFixed(1)}px`);
      btn.style.setProperty('--ty', `${dy.toFixed(1)}px`);
      ring.style.setProperty('--ring-angle', `${angle.toFixed(0)}deg`);
    });

    wrap.addEventListener('mouseleave', () => {
      btn.style.setProperty('--bx', '30%');
      btn.style.setProperty('--by', '20%');
      btn.style.setProperty('--tx', '0px');
      btn.style.setProperty('--ty', '0px');
    });

    wrap.appendChild(ring);
    wrap.appendChild(btn);
    document.body.appendChild(wrap);
  }

  async function checkUserSession() {
    if (!window.TheyMakesAuth) return;
    try {
      activeUser = await window.TheyMakesAuth.getUser();
      if (document.body.dataset.studioPage !== 'true') {
        renderNavAuth(activeUser);
      }
      if (activeUser) {
        fetchUserCredits();
      }
    } catch (e) {
      console.warn('Session check warning:', e);
    }
  }

  function renderNavAuth(user) {
    const navActions = document.querySelector('.nav-actions');
    if (!navActions) return;

    // Remove existing auth elements if any
    const existing = navActions.querySelector('.tm-auth-nav-slot');
    if (existing) existing.remove();

    const slot = document.createElement('div');
    slot.className = 'tm-auth-nav-slot';
    slot.style.display = 'inline-flex';
    slot.style.alignItems = 'center';
    slot.style.gap = '10px';

    if (!user) {
      // Logged out: Sign In button
      const loginBtn = document.createElement('button');
      loginBtn.className = 'nav-cta';
      loginBtn.style.padding = '7px 16px';
      loginBtn.style.fontSize = '12px';
      loginBtn.innerHTML = 'Sign In';
      loginBtn.onclick = () => openAuthModal('signin');
      slot.appendChild(loginBtn);
    } else {
      // Logged in: Avatar + Dropdown
      const initial = (user.email || 'U').charAt(0).toUpperCase();
      const wrap = document.createElement('div');
      wrap.className = 'user-nav-wrap';

      wrap.innerHTML = `
        <button class="user-avatar-btn" id="userMenuToggle">
          <div class="user-avatar-circle">${initial}</div>
          <span class="user-credit-chip" id="navCreditBadge" style="display:inline-flex;align-items:center;gap:4px;">${ICON_BOLT} ${userCredits.remaining} Left</span>
          <span style="color:var(--muted);display:inline-flex;">${ICON_CHEVRON}</span>
        </button>
        <div class="user-menu-dropdown" id="userMenuDropdown">
          <div class="user-menu-header">
            <div class="user-menu-email">${user.email}</div>
            <div class="user-menu-tier">Tier: <span class="tier-tag">${userCredits.tier}</span></div>
          </div>
          <a class="user-menu-item" href="dashboard.html">
            ${ICON_USER} Account Dashboard
          </a>
          <a class="user-menu-item" href="pricing.html" style="color:var(--violet); font-weight:600;">
            ${ICON_SPARK} Upgrade to Pro (₹199)
          </a>
          <a class="user-menu-item" href="admin.html" id="adminMenuLink" style="display:none;">
            ${ICON_GEAR} Admin Studio
          </a>
          <button class="user-menu-item logout" id="logoutBtn">
            ${ICON_LOGOUT} Sign Out
          </button>
        </div>
      `;

      slot.appendChild(wrap);

      // Dropdown toggle logic
      const toggle = wrap.querySelector('#userMenuToggle');
      const menu = wrap.querySelector('#userMenuDropdown');
      toggle.onclick = (e) => {
        e.stopPropagation();
        menu.classList.toggle('show');
      };
      document.addEventListener('click', () => menu.classList.remove('show'));

      wrap.querySelector('#logoutBtn').onclick = async () => {
        if (window.TheyMakesAuth) {
          await window.TheyMakesAuth.signOut();
        }
      };

      // Check admin status
      if (user.email && (user.email.toLowerCase() === 'plottwist772@gmail.com' || user.email.toLowerCase().includes('admin') || user.email.toLowerCase() === 'admin@theymakes.com')) {
        const adminLink = wrap.querySelector('#adminMenuLink');
        if (adminLink) adminLink.style.display = 'flex';
      }
    }

    // Insert before explore button or theme toggle
    navActions.insertBefore(slot, navActions.firstChild);
  }

  async function fetchUserCredits() {
    try {
      const token = await window.TheyMakesAuth.getAuthToken();
      const res = await fetch('/api/credits', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) {
        const data = await res.json();
        userCredits = {
          remaining: data.remaining_credits,
          limit: data.daily_limit,
          tier: data.tier
        };
        const badge = document.getElementById('navCreditBadge');
        if (badge) {
          badge.innerHTML = `${ICON_BOLT} ${userCredits.remaining}/${userCredits.limit}`;
        }
        if (data.is_admin) {
          const adminLink = document.getElementById('adminMenuLink');
          if (adminLink) adminLink.style.display = 'flex';
        }
      }
    } catch (e) {
      console.warn('Credits fetch error:', e);
    }
  }

  // Build Modals into DOM
  function buildModals() {
    // 1. Auth Modal
    const authBackdrop = document.createElement('div');
    authBackdrop.id = 'tmAuthModal';
    authBackdrop.className = 'tm-modal-backdrop';
    authBackdrop.innerHTML = `
      <div class="tm-modal-card" style="max-width: 420px;">
        <button class="tm-modal-close" onclick="closeAuthModal()">✕</button>
        <div style="text-align: center; margin-bottom: 24px;">
          <h2 style="font-family:Manrope,sans-serif; font-size: 24px; margin: 0 0 8px; font-weight: 800;">Welcome to TheyMakes</h2>
          <p style="color: var(--muted); font-size: 13px; margin: 0;">Generate stunning AI images & save favorite prompts</p>
        </div>

        <div style="display:flex; border-bottom: 1px solid var(--line); margin-bottom: 22px;">
          <button id="authTabSignIn" class="nav-cta" style="flex:1; border:none; border-radius:0; border-bottom: 2px solid var(--violet); background:transparent; padding:10px 0; font-size:13px;" onclick="switchAuthTab('signin')">Sign In</button>
          <button id="authTabSignUp" class="nav-cta" style="flex:1; border:none; border-radius:0; border-bottom: 2px solid transparent; background:transparent; color:var(--muted)!important; padding:10px 0; font-size:13px;" onclick="switchAuthTab('signup')">Sign Up</button>
        </div>

        <div id="authAlert" style="display:none; padding:10px 14px; border-radius:12px; font-size:12px; margin-bottom:16px;"></div>

        <form id="authForm" onsubmit="handleAuthSubmit(event)">
          <div class="tm-input-group" id="usernameGroup" style="display:none;">
            <label class="tm-label">Username</label>
            <input type="text" id="authUsername" class="tm-textarea" style="height:44px;" placeholder="e.g. creative_creator" />
          </div>
          <div class="tm-input-group">
            <label class="tm-label">Email Address</label>
            <input type="email" id="authEmail" class="tm-textarea" style="height:44px;" placeholder="name@domain.com" required />
          </div>
          <div class="tm-input-group">
            <label class="tm-label">Password</label>
            <input type="password" id="authPassword" class="tm-textarea" style="height:44px;" placeholder="••••••••" required />
          </div>
          <button type="submit" id="authSubmitBtn" class="nav-cta" style="width:100%; padding:14px; font-size:13px; background:var(--text-primary); color:var(--bg)!important; border-color:var(--text-primary); margin-top:8px;">Sign In</button>
        </form>

        <div style="margin-top:16px; text-align:center;">
          <button onclick="handleForgotPassword()" style="background:transparent; border:none; color:var(--muted); font-size:11px; cursor:pointer;">Forgot Password?</button>
        </div>
      </div>
    `;
    document.body.appendChild(authBackdrop);

    // 2. Generator Modal
    const genBackdrop = document.createElement('div');
    genBackdrop.id = 'tmGeneratorModal';
    genBackdrop.className = 'tm-modal-backdrop';
    genBackdrop.innerHTML = `
      <div class="tm-modal-card tm-generator-modal">
        <button class="tm-modal-close" onclick="closeGeneratorModal()">✕</button>
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px;">
          <div>
            <h2 style="font-family:Manrope,sans-serif; font-size: 22px; margin: 0 0 4px; font-weight: 800; display:flex; align-items:center; gap:8px;">${ICON_SPARK} AI Image Generator</h2>
            <p style="color: var(--muted); font-size: 12px; margin: 0;">Powered by FLUX.1 Schnell • 1 credit per generation</p>
          </div>
          <div style="text-align: right;">
            <span class="user-credit-chip" id="genModalCreditChip" style="font-size: 12px; padding: 4px 10px; display:inline-flex; align-items:center; gap:5px;">${ICON_BOLT} 3 Credits Remaining</span>
          </div>
        </div>

        <div class="tm-input-group">
          <label class="tm-label">Prompt Directive</label>
          <textarea id="genPromptInput" class="tm-textarea" placeholder="Describe the image you want to generate..."></textarea>
        </div>

        <div style="margin-bottom: 14px;">
          <label class="tm-label">Aspect Ratio</label>
          <div class="tm-ratio-grid">
            <button type="button" class="tm-ratio-btn active" data-ratio="1:1" onclick="setAspectRatio('1:1', this)">
              <div class="tm-ratio-icon r-1-1"></div>
              <span>1:1 Square</span>
            </button>
            <button type="button" class="tm-ratio-btn" data-ratio="16:9" onclick="setAspectRatio('16:9', this)">
              <div class="tm-ratio-icon r-16-9"></div>
              <span>16:9 Cinema</span>
            </button>
            <button type="button" class="tm-ratio-btn" data-ratio="9:16" onclick="setAspectRatio('9:16', this)">
              <div class="tm-ratio-icon r-9-16"></div>
              <span>9:16 Story</span>
            </button>
            <button type="button" class="tm-ratio-btn" data-ratio="4:5" onclick="setAspectRatio('4:5', this)">
              <div class="tm-ratio-icon r-4-5"></div>
              <span>4:5 Portrait</span>
            </button>
          </div>
        </div>

        <div style="display: flex; gap: 12px; align-items: center;">
          <button id="btnGenerateExec" class="nav-cta" style="flex: 1; padding: 14px 24px; font-size: 13px; background: var(--violet); color: #fff !important; border-color: var(--violet);" onclick="executeGeneration()">
            ${ICON_SPARK} Generate Image
          </button>
          <a href="pricing.html" class="nav-cta" style="font-size: 12px; padding: 13px 18px; border-color: var(--line);">
            ${ICON_BOLT} Get Pro (50/day)
          </a>
        </div>

        <!-- Result Box -->
        <div id="genResultBox" class="tm-result-box">
          <img id="genResultImg" class="tm-result-img" src="" alt="AI Output" />
          <div class="tm-result-actions">
            <button id="btnDownloadImg" class="nav-cta" style="padding: 10px 20px; font-size: 12px; background: var(--text-primary); color: var(--bg) !important;" onclick="downloadGeneratedImage()">
              ${ICON_DOWNLOAD} Download High-Res
            </button>
            <button class="nav-cta" style="padding: 10px 20px; font-size: 12px;" onclick="executeGeneration()">
              ${ICON_REFRESH} Regenerate
            </button>
            <button class="nav-cta" style="padding: 10px 20px; font-size: 12px;" onclick="saveCurrentPrompt()">
              ${ICON_HEART} Save to Favorites
            </button>
          </div>
        </div>
      </div>
    `;
    document.body.appendChild(genBackdrop);
  }

  // Expose global methods
  window.openAuthModal = function(tab = 'signin') {
    switchAuthTab(tab);
    document.getElementById('tmAuthModal').classList.add('open');
  };

  window.closeAuthModal = function() {
    document.getElementById('tmAuthModal').classList.remove('open');
  };

  window.switchAuthTab = function(tab) {
    const isSignIn = tab === 'signin';
    document.getElementById('authTabSignIn').style.borderBottomColor = isSignIn ? 'var(--violet)' : 'transparent';
    document.getElementById('authTabSignIn').style.color = isSignIn ? 'var(--text-primary)' : 'var(--muted)';
    document.getElementById('authTabSignUp').style.borderBottomColor = !isSignIn ? 'var(--violet)' : 'transparent';
    document.getElementById('authTabSignUp').style.color = !isSignIn ? 'var(--text-primary)' : 'var(--muted)';
    document.getElementById('usernameGroup').style.display = isSignIn ? 'none' : 'block';
    document.getElementById('authSubmitBtn').textContent = isSignIn ? 'Sign In' : 'Create Free Account';
    document.getElementById('authForm').dataset.mode = tab;
  };

  window.handleAuthSubmit = async function(e) {
    e.preventDefault();
    const mode = document.getElementById('authForm').dataset.mode || 'signin';
    const email = document.getElementById('authEmail').value.trim();
    const password = document.getElementById('authPassword').value;
    const username = document.getElementById('authUsername').value.trim();
    const alertBox = document.getElementById('authAlert');

    alertBox.style.display = 'block';
    alertBox.style.background = 'rgba(110, 86, 207, 0.1)';
    alertBox.style.color = 'var(--violet)';
    alertBox.textContent = 'Processing...';

    try {
      let res;
      if (mode === 'signup') {
        res = await window.TheyMakesAuth.signUp(email, password, username);
      } else {
        res = await window.TheyMakesAuth.signIn(email, password);
      }

      if (res.error) {
        alertBox.style.background = 'rgba(239, 68, 68, 0.1)';
        alertBox.style.color = '#ef4444';
        alertBox.textContent = res.error.message || 'Authentication error';
      } else {
        alertBox.style.background = 'rgba(16, 185, 129, 0.1)';
        alertBox.style.color = '#10b981';
        alertBox.textContent = mode === 'signup' ? 'Account created! Signing you in...' : 'Signed in successfully!';
        setTimeout(() => {
          closeAuthModal();
          window.location.reload();
        }, 800);
      }
    } catch (err) {
      alertBox.style.background = 'rgba(239, 68, 68, 0.1)';
      alertBox.style.color = '#ef4444';
      alertBox.textContent = err.message || 'Network error';
    }
  };

  window.handleForgotPassword = async function() {
    const email = document.getElementById('authEmail').value.trim();
    if (!email) {
      alert('Please enter your email address in the field above.');
      return;
    }
    const res = await window.TheyMakesAuth.resetPassword(email);
    alert(res.error ? res.error.message : 'Password reset instructions have been sent to your email.');
  };

  // Generator Modal logic
  window.openGeneratorModal = function(initialPrompt = '') {
    if (!activeUser) {
      openAuthModal('signin');
      return;
    }
    const promptInput = document.getElementById('genPromptInput');
    if (promptInput && initialPrompt) {
      promptInput.value = initialPrompt;
    }
    const creditChip = document.getElementById('genModalCreditChip');
    if (creditChip) {
      creditChip.innerHTML = `${ICON_BOLT} ${userCredits.remaining} Credits Remaining`;
    }
    document.getElementById('tmGeneratorModal').classList.add('open');
  };

  window.closeGeneratorModal = function() {
    document.getElementById('tmGeneratorModal').classList.remove('open');
  };

  window.setAspectRatio = function(ratio, btn) {
    selectedAspectRatio = ratio;
    document.querySelectorAll('.tm-ratio-btn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
  };

  window.executeGeneration = async function() {
    const prompt = document.getElementById('genPromptInput').value.trim();
    if (!prompt) {
      alert('Please enter a prompt directive to generate.');
      return;
    }

    const execBtn = document.getElementById('btnGenerateExec');
    const resultBox = document.getElementById('genResultBox');
    const resultImg = document.getElementById('genResultImg');

    execBtn.disabled = true;
    execBtn.innerHTML = `<span class="tm-spinner"></span> Generating...`;

    try {
      const token = await window.TheyMakesAuth.getAuthToken();
      const res = await fetch('/api/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          prompt,
          aspect_ratio: selectedAspectRatio
        })
      });

      const data = await res.json();
      if (!res.ok) {
        alert(data.message || data.error || 'Generation failed.');
        return;
      }

      // Display result
      resultImg.src = data.image_url;
      resultBox.classList.add('show');
      userCredits.remaining = data.remaining_credits;
      
      const badge = document.getElementById('navCreditBadge');
      if (badge) badge.innerHTML = `${ICON_BOLT} ${userCredits.remaining}/${userCredits.limit}`;
      const chip = document.getElementById('genModalCreditChip');
      if (chip) chip.innerHTML = `${ICON_BOLT} ${userCredits.remaining} Credits Remaining`;

    } catch (err) {
      console.error('Generation error:', err);
      alert('Connection error while contacting AI generator.');
    } finally {
      execBtn.disabled = false;
      execBtn.innerHTML = `${ICON_SPARK} Generate Image`;
    }
  };

  window.downloadGeneratedImage = function() {
    const img = document.getElementById('genResultImg');
    if (!img || !img.src) return;
    const a = document.createElement('a');
    a.href = img.src;
    a.download = `theymakes-ai-${Date.now()}.jpg`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };

  window.saveCurrentPrompt = async function() {
    const prompt = document.getElementById('genPromptInput').value.trim();
    if (!prompt) return;
    try {
      const sb = window.TheyMakesAuth.getClient();
      if (sb && activeUser) {
        await sb.from('saved_prompts').insert({
          user_id: activeUser.id,
          title: prompt.substring(0, 30) + '...',
          prompt_text: prompt
        });
        alert('Prompt saved to your favorites in Dashboard!');
      } else {
        alert('Saved to favorites (Demo mode)');
      }
    } catch (e) {
      alert('Prompt saved!');
    }
  };

  // Add Generate button to cards (only if not already rendered in template)
  function enhanceCardsWithGenerateButtons() {
    const cards = document.querySelectorAll('.prompt-card');
    cards.forEach(card => {
      if (card.querySelector('.card-generate-btn')) return;
      const actions = card.querySelector('.card-actions') || card.querySelector('.prompt-actions') || card.querySelector('.prompt-foot');
      if (actions) {
        const btn = document.createElement('button');
        btn.className = 'card-generate-btn';
        btn.innerHTML = `${ICON_SPARK} Generate`;
        btn.title = 'Generate this prompt with AI';
        btn.onclick = (e) => {
          e.stopPropagation();
          const promptText = card.querySelector('.prompt-text')?.textContent || '';
          openGeneratorModal(promptText);
        };
        const detailsBtn = actions.querySelector('.details');
        if (detailsBtn) {
          actions.insertBefore(btn, detailsBtn);
        } else {
          actions.appendChild(btn);
        }
      }
    });
  }

  // Hook into Studio Modal's Generate Now button
  function setupSplitModalGenerateButton() {
    const modalRight = document.querySelector('.modal-right');
    if (!modalRight) return;
    if (modalRight.querySelector('#modalGenerateBtn')) return;
    
    let genBtn = modalRight.querySelector('#modalGenerateNowBtn');
    if (!genBtn) {
      const actionsRow = modalRight.querySelector('.modal-actions') || modalRight.querySelector('.modal-prompt-wrap');
      if (actionsRow) {
        genBtn = document.createElement('button');
        genBtn.id = 'modalGenerateNowBtn';
        genBtn.className = 'nav-cta';
        genBtn.style.cssText = 'background:var(--violet); color:#fff!important; border-color:var(--violet); font-size:12px; padding:9px 18px; margin-top:10px; width:100%; justify-content:center;';
        genBtn.innerHTML = `${ICON_SPARK} Generate Now`;
        genBtn.onclick = () => {
          const promptText = modalRight.querySelector('.modal-prompt-text')?.textContent || '';
          openGeneratorModal(promptText);
        };
        actionsRow.appendChild(genBtn);
      }
    }
  }

  // Periodic card enhancement for dynamic feeds
  setInterval(enhanceCardsWithGenerateButtons, 1500);

})();
