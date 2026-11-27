import os

# Dual theme CSS: Light by default, elegant dark theme
BASE_CSS = """
:root, [data-theme="light"] {
  color-scheme: light;
  --bg: #f8f8fb;
  --panel: #ffffff;
  --card-bg: #ffffff;
  --card-border: rgba(0, 0, 0, 0.08);
  --card-hover-border: rgba(110, 86, 207, 0.45);
  --card-shadow: 0 10px 28px rgba(0, 0, 0, 0.06), 0 0 16px rgba(110, 86, 207, 0.06);
  --line: rgba(0, 0, 0, 0.08);
  --text-primary: #121217;
  --text-secondary: #4a4954;
  --muted: #6b6a78;
  --violet: #6e56cf;
  --blue: #0071e3;
  --nav-bg: rgba(248, 248, 251, 0.82);
  --search-bg: #ffffff;
  --search-border: rgba(0, 0, 0, 0.12);
  --search-text: #121217;
  --search-placeholder: #8a8996;
  --pill-bg: rgba(0, 0, 0, 0.045);
  --pill-text: #4a4954;
  --pill-active-bg: #121217;
  --pill-active-text: #ffffff;
  --copy-btn-bg: rgba(0, 0, 0, 0.05);
  --copy-btn-text: #121217;
  --copy-btn-hover-bg: #121217;
  --copy-btn-hover-text: #ffffff;
  --circle-btn-bg: rgba(0, 0, 0, 0.04);
  --circle-btn-border: rgba(0, 0, 0, 0.08);
  --circle-btn-hover-bg: #121217;
  --circle-btn-hover-text: #ffffff;
  --modal-bg: #ffffff;
  --modal-backdrop: rgba(18, 18, 23, 0.5);
  --modal-prompt-bg: #f3f3f7;
  --modal-prompt-text: #1a1a24;
  --glow-1: rgba(130, 150, 255, 0.16);
  --glow-2: rgba(180, 130, 255, 0.14);
  --glow-3: rgba(100, 180, 255, 0.12);
  --glow-ring: rgba(140, 120, 255, 0.16);
  --gradient-heading: linear-gradient(100deg, #7c3aed 5%, #4f46e5 48%, #0284c7 95%);
  --badge-violet-bg: rgba(110, 86, 207, 0.08);
  --badge-violet-color: #6e56cf;
  --badge-violet-border: rgba(110, 86, 207, 0.2);
  --badge-blue-bg: rgba(0, 113, 227, 0.08);
  --badge-blue-color: #0071e3;
  --badge-green-bg: rgba(5, 150, 105, 0.08);
  --badge-green-color: #059669;
}

[data-theme="dark"] {
  color-scheme: dark;
  --bg: #050508;
  --panel: #111116;
  --card-bg: linear-gradient(125deg, rgba(24, 24, 34, 0.98), rgba(15, 15, 21, 0.98));
  --card-border: rgba(156, 145, 255, 0.18);
  --card-hover-border: rgba(140, 155, 255, 0.48);
  --card-shadow: 0 12px 35px rgba(0, 0, 0, 0.3), 0 0 24px rgba(105, 110, 255, 0.08);
  --line: rgba(255, 255, 255, 0.105);
  --text-primary: #f7f7fb;
  --text-secondary: #c0bfca;
  --muted: #a5a5b2;
  --violet: #b78cff;
  --blue: #72baff;
  --nav-bg: rgba(5, 5, 8, 0.65);
  --search-bg: rgba(23, 23, 30, 0.88);
  --search-border: rgba(255, 255, 255, 0.12);
  --search-text: #ffffff;
  --search-placeholder: #898894;
  --pill-bg: rgba(255, 255, 255, 0.065);
  --pill-text: #dedde5;
  --pill-active-bg: #f5f4fa;
  --pill-active-text: #17151d;
  --copy-btn-bg: rgba(255, 255, 255, 0.10);
  --copy-btn-text: #ffffff;
  --copy-btn-hover-bg: #f4f3fa;
  --copy-btn-hover-text: #111111;
  --circle-btn-bg: rgba(255, 255, 255, 0.08);
  --circle-btn-border: rgba(255, 255, 255, 0.09);
  --circle-btn-hover-bg: #ffffff;
  --circle-btn-hover-text: #111111;
  --modal-bg: #111116;
  --modal-backdrop: rgba(0, 0, 0, 0.78);
  --modal-prompt-bg: #09090d;
  --modal-prompt-text: #d2d0dc;
  --glow-1: rgba(89, 111, 255, 0.18);
  --glow-2: rgba(143, 91, 255, 0.14);
  --glow-3: rgba(52, 104, 211, 0.10);
  --glow-ring: rgba(172, 164, 255, 0.16);
  --gradient-heading: linear-gradient(100deg, #c99aff 5%, #9b9dff 48%, #74bdff 95%);
  --badge-violet-bg: rgba(151, 99, 255, 0.07);
  --badge-violet-color: #c6a0ff;
  --badge-violet-border: rgba(255, 255, 255, 0.11);
  --badge-blue-bg: rgba(75, 154, 255, 0.07);
  --badge-blue-color: #75bdff;
  --badge-green-bg: rgba(52, 198, 115, 0.07);
  --badge-green-color: #66dc93;
}

*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text-primary);font-family:"DM Sans",sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden;transition:background .25s,color .25s}
body.page-enter{animation:pageEntrance .18s cubic-bezier(.16,1,.3,1)}
body.page-exit{opacity:.75;transition:opacity .22s ease}

@keyframes pageEntrance{
  0%{opacity:.75}
  100%{opacity:1}
}

button,input{font:inherit}
button{cursor:pointer}
.page-glow{position:absolute;z-index:-1;pointer-events:none;inset:0 0 auto;height:680px;overflow:hidden;background:
radial-gradient(ellipse 45% 32% at 74% 23%,var(--glow-1),transparent 72%),
radial-gradient(ellipse 38% 28% at 8% 42%,var(--glow-2),transparent 72%),
radial-gradient(ellipse 55% 32% at 54% 70%,var(--glow-3),transparent 72%)}
.page-glow:before,.page-glow:after{content:"";position:absolute;width:120%;height:410px;left:-10%;border:1px solid var(--glow-ring);border-radius:50%;transform:rotate(-7deg);filter:drop-shadow(0 0 13px var(--glow-2))}
.page-glow:before{top:120px;box-shadow:0 -14px 34px -29px var(--glow-1),0 13px 38px -30px var(--glow-3)}
.page-glow:after{top:190px;left:24%;width:100%;height:300px;transform:rotate(8deg);border-color:var(--glow-ring)}
.nav{height:70px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 4.5%;position:relative;z-index:100;background:var(--nav-bg);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);transition:background .25s,border-color .25s}
.brand{display:flex;align-items:center;color:var(--text-primary);text-decoration:none;font-family:Manrope,sans-serif;font-weight:800;font-size:20px;letter-spacing:-.8px;flex-shrink:0}
.nav-links{display:flex;align-items:center;gap:10px}
@media (min-width: 1150px){.nav-links{position:absolute;left:50%;transform:translateX(-50%)}}
.nav-links a{color:var(--text-secondary);text-decoration:none;font-size:12px;padding:8px 16px;border-radius:22px;transition:.2s;display:inline-block;position:relative}
.nav-links a:hover,.nav-links a.active{background:var(--pill-bg);color:var(--text-primary)}
.nav-actions{display:flex;align-items:center;gap:12px;position:relative;z-index:110;flex-shrink:0}

/* ========================================================
   CLEAN MINIMAL BUTTONS WITH NORMAL HOVER EFFECT
   Clean modern pills & circles with simple color transitions
   ======================================================== */
.nav-cta {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 8px 18px;
  font-size: 12.5px;
  font-weight: 600;
  font-family: inherit;
  text-decoration: none;
  border-radius: 9999px;
  cursor: pointer;
  line-height: 1.2;
  border: 1px solid var(--line);
  background: var(--pill-bg);
  color: var(--text-primary) !important;
  transition: background 0.2s ease, border-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
  user-select: none;
  -webkit-user-select: none;
}

.nav-cta:hover {
  background: var(--text-primary);
  color: var(--bg) !important;
  border-color: var(--text-primary);
  transform: translateY(-1px);
}

.nav-cta:active {
  transform: translateY(0);
}

/* Theme Toggle Button */
.theme-toggle-btn {
  width: 36px;
  height: 36px;
  border-radius: 50% !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  padding: 0;
  border: 1px solid var(--line);
  background: var(--pill-bg);
  color: var(--text-primary);
  transition: background 0.2s ease, border-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
  user-select: none;
  -webkit-user-select: none;
  flex-shrink: 0;
}

.theme-toggle-btn:hover {
  background: var(--text-primary);
  color: var(--bg);
  border-color: var(--text-primary);
  transform: translateY(-1px);
}

.theme-toggle-btn:active {
  transform: translateY(0);
}

.theme-toggle-btn svg {
  width: 16px;
  height: 16px;
  stroke: currentColor;
}

:root .theme-icon-sun,[data-theme="light"] .theme-icon-sun{display:none}
:root .theme-icon-moon,[data-theme="light"] .theme-icon-moon{display:block}
[data-theme="dark"] .theme-icon-moon{display:none}
[data-theme="dark"] .theme-icon-sun{display:block}

/* Tab Morph Box: Scales up from clicked tab to cover viewport with smooth blur */
.tab-morph-box{position:fixed;pointer-events:none;z-index:99999;border-radius:22px;background:var(--nav-bg);border:1px solid var(--violet);box-shadow:0 0 35px rgba(110,86,207,.35);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);opacity:1;transition:top .22s cubic-bezier(.16,1,.3,1),left .22s cubic-bezier(.16,1,.3,1),width .22s cubic-bezier(.16,1,.3,1),height .22s cubic-bezier(.16,1,.3,1),border-radius .22s cubic-bezier(.16,1,.3,1),backdrop-filter .22s ease,background .22s ease}
.tab-morph-box.fullscreen{top:0!important;left:0!important;width:100vw!important;height:100vh!important;border-radius:0!important;background:var(--bg)!important;backdrop-filter:blur(22px)!important;-webkit-backdrop-filter:blur(22px)!important}

.hero{text-align:center;max-width:950px;margin:0 auto;padding:32px 22px 23px;position:relative}
.eyebrow{display:inline-flex;align-items:center;gap:9px;border:1px solid var(--line);background:var(--pill-bg);border-radius:30px;padding:8px 14px;color:var(--text-secondary);font-size:11px;margin-bottom:15px}
.eyebrow .spark{color:var(--violet);font-size:15px}
h1{font-family:Manrope,sans-serif;font-size:clamp(44px,5.5vw,64px);line-height:1.08;letter-spacing:-3.2px;margin:0;font-weight:750;color:var(--text-primary)}

/* ========================================================
   GLASSMORPHIC HOVER EFFECT ANIMATION ON HEADLINES
   Outer container provides frosted glass capsule & shimmer,
   inner .gradient retains full text clipping and contrast!
   ======================================================== */
.glass-headline-row{
  display:block;
  margin-top:6px;
  line-height:1.15;
}

.glass-headline{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  position:relative;
  padding:4px 22px 6px;
  border-radius:26px;
  border:1px solid transparent;
  transition:all .32s cubic-bezier(.16,1,.3,1);
  cursor:pointer;
  overflow:hidden;
  vertical-align:middle;
}

.glass-headline .gradient{
  display:inline-block;
  font-weight:600;
  background:var(--gradient-heading);
  -webkit-background-clip:text;
  background-clip:text;
  color:transparent;
  transition:filter .3s ease,transform .3s ease;
}

.glass-headline:hover{
  transform:translateY(-3px) scale(1.025);
  background:rgba(255,255,255,.09);
  border-color:rgba(255,255,255,.28);
  backdrop-filter:blur(18px) saturate(170%);
  -webkit-backdrop-filter:blur(18px) saturate(170%);
  box-shadow:0 18px 45px rgba(110,86,207,.26),
              inset 0 1px 1px rgba(255,255,255,.45),
              0 0 24px rgba(183,140,255,.2);
}

[data-theme="light"] .glass-headline:hover{
  background:rgba(255,255,255,.82);
  border-color:rgba(110,86,207,.32);
  box-shadow:0 16px 40px rgba(110,86,207,.18),
              inset 0 1px 2px rgba(255,255,255,.95),
              0 0 18px rgba(110,86,207,.14);
}

.glass-headline:hover .gradient{
  filter:drop-shadow(0 2px 8px rgba(110,86,207,.35));
}

.glass-headline::after{
  content:"";
  position:absolute;
  top:0;
  left:-130%;
  width:60%;
  height:100%;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent);
  transform:skewX(-25deg);
  pointer-events:none;
  transition:none;
}

.glass-headline:hover::after{
  left:160%;
  transition:left .7s cubic-bezier(.16,1,.3,1);
}

.hero-copy{color:var(--text-secondary);font-size:15px;line-height:1.65;margin:15px 0 2px}
.hero-tagline{color:var(--muted);font-size:12px;margin:0 0 18px}
.search{width:min(100%,670px);height:54px;margin:0 auto 15px;border:1px solid var(--search-border);border-radius:30px;background:var(--search-bg);box-shadow:0 10px 35px rgba(0,0,0,.12),inset 0 1px rgba(255,255,255,.035);display:flex;align-items:center;padding:0 17px;gap:13px;transition:border-color .2s,background .2s}
.search:focus-within{border-color:var(--violet)}
.search-icon{font-size:20px;color:var(--muted)}
.search input{flex:1;min-width:0;border:0;outline:0;background:transparent;color:var(--search-text);font-size:13px}
.search input::placeholder{color:var(--search-placeholder)}
.shortcut{border:1px solid var(--line);background:var(--pill-bg);border-radius:7px;color:var(--muted);padding:4px 8px;font-size:11px}

/* Tags in a continuous line moving from left to right (Infinite Marquee) */
.tags-marquee-wrapper{width:100%;max-width:100vw;overflow:hidden;position:relative;padding:8px 0;margin:12px auto 26px;-webkit-mask-image:linear-gradient(to right,transparent 0%,black 6%,black 94%,transparent 100%);mask-image:linear-gradient(to right,transparent 0%,black 6%,black 94%,transparent 100%)}
.tags-marquee-track{display:flex;width:max-content;gap:10px;animation:marqueeLeftToRight 38s linear infinite;will-change:transform}
.tags-marquee-wrapper:hover .tags-marquee-track{animation-play-state:paused}
@keyframes marqueeLeftToRight{
  0%{transform:translateX(-50%)}
  100%{transform:translateX(0%)}
}
.filter{flex-shrink:0;border:1px solid transparent;border-radius:22px;background:var(--pill-bg);color:var(--pill-text);padding:9px 19px;font-size:12px;transition:background .2s,color .2s,border .2s,transform .15s;cursor:pointer;white-space:nowrap;user-select:none}
.filter:hover{background:var(--line);color:var(--text-primary);transform:translateY(-1px)}
.filter.active{background:var(--pill-active-bg);color:var(--pill-active-text);font-weight:700}

.library{max-width:1450px;margin:0 auto;padding:0 6.1% 26px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.prompt-card {
  min-width: 0;
  min-height: 194px;
  display: grid;
  grid-template-columns: 40% 1fr;
  gap: 0;
  padding: 6px;
  border: 1px solid var(--card-border);
  border-radius: 20px;
  background: var(--card-bg);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04), inset 0 1px rgba(255, 255, 255, 0.04);
  overflow: hidden;
  position: relative;
  cursor: pointer;
  transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1),
              border-color 0.28s ease,
              box-shadow 0.28s ease;
  will-change: transform, box-shadow;
}

.prompt-card:hover {
  transform: translateY(-3px);
  border-color: var(--card-hover-border);
  box-shadow: 0 16px 36px -8px rgba(0, 0, 0, 0.28),
              0 0 20px -4px rgba(168, 85, 247, 0.12),
              inset 0 1px 1px rgba(255, 255, 255, 0.15);
}

[data-theme="light"] .prompt-card:hover {
  border-color: rgba(110, 86, 207, 0.32);
  box-shadow: 0 14px 30px -6px rgba(110, 86, 207, 0.12),
              0 3px 10px rgba(0, 0, 0, 0.03),
              inset 0 1px 1px rgba(255, 255, 255, 0.95);
}

.image-wrap {
  min-height: 178px;
  overflow: hidden;
  border-radius: 14px;
  background: var(--panel);
  position: relative;
}

.prompt-image {
  width: 100%;
  height: 100%;
  min-height: 178px;
  display: block;
  object-fit: cover;
  transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1),
              filter 0.4s ease;
  will-change: transform, filter;
  filter: brightness(0.97) saturate(1);
}

.prompt-card:hover .prompt-image {
  transform: scale(1.015);
  filter: brightness(1.01) saturate(1.03);
}

.card-content {
  padding: 12px 14px 10px 17px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  min-width: 0;
}

.category {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  border: 1px solid var(--badge-violet-border);
  border-radius: 20px;
  padding: 5px 9px;
  color: var(--badge-violet-color);
  background: var(--badge-violet-bg);
  font-size: 10px;
  white-space: nowrap;
  transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}

.category.blue {
  color: var(--badge-blue-color);
  background: var(--badge-blue-bg);
  border-color: rgba(0, 113, 227, 0.18);
}

.category.green {
  color: var(--badge-green-color);
  background: var(--badge-green-bg);
  border-color: rgba(5, 150, 105, 0.18);
}

.card-content h2 {
  font-family: Manrope, sans-serif;
  font-size: 15px;
  line-height: 1.3;
  letter-spacing: -0.35px;
  margin: 9px 0 6px;
  font-weight: 650;
  color: var(--text-primary);
  transition: color 0.35s ease, text-shadow 0.35s ease;
}

[data-theme="dark"] .prompt-card:hover .card-content h2 {
  text-shadow: 0 0 20px rgba(183, 140, 255, 0.35);
}

.description {
  color: var(--muted);
  font-size: 11.5px;
  line-height: 1.55;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  transition: color 0.35s ease;
}

.prompt-card:hover .description {
  color: var(--text-secondary);
}

.card-actions {
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: 6px;
  margin-top: auto;
  padding-top: 10px;
  width: 100%;
}

.copy {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  border: 1px solid transparent;
  border-radius: 22px;
  background: var(--copy-btn-bg);
  color: var(--copy-btn-text);
  padding: 8px 12px;
  font-size: 10.5px;
  font-weight: 600;
  line-height: 1.2;
  white-space: nowrap;
  flex-shrink: 0;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  cursor: pointer;
}

.copy:hover {
  background: var(--copy-btn-hover-bg);
  color: var(--copy-btn-hover-text);
  transform: translateY(-1.5px);
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.15);
}

.copy.copied {
  background: #16a34a !important;
  color: #fff !important;
}

.details {
  width: 32px;
  height: 32px;
  flex: 0 0 32px;
  margin-left: auto;
  border: 1px solid var(--circle-btn-border);
  border-radius: 50%;
  background: var(--circle-btn-bg);
  color: var(--text-primary);
  font-size: 17px;
  transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  cursor: pointer;
  display: grid;
  place-items: center;
}

.details:hover {
  background: var(--circle-btn-hover-bg) !important;
  color: var(--circle-btn-hover-text) !important;
  transform: scale(1.08) !important;
  box-shadow: 0 0 16px rgba(110, 86, 207, 0.35);
}
.footer{max-width:1450px;margin:0 auto;padding:0 6.5% 26px;display:flex;justify-content:space-between;align-items:center;color:var(--muted);font-size:10px}
.footer-brand{display:flex;align-items:center;gap:8px}
.heart{color:var(--violet)}
.socials{display:flex;gap:22px;color:var(--muted);font-size:15px}

/* ========================================================
   MODERN STUDIO SPLIT MODAL & FULLSCREEN LIGHTBOX
   ======================================================== */
.modal {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  width: 100vw;
  height: 100vh;
  z-index: 100000;
  background: var(--modal-backdrop);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  padding: 24px;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  opacity: 0;
  transition: opacity 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}

.modal.open {
  display: flex;
  opacity: 1;
}

.modal-box {
  width: min(1120px, 95vw);
  max-height: 90vh;
  overflow-y: auto;
  overflow-x: hidden;
  background: var(--modal-bg);
  border: 1px solid var(--line);
  border-radius: 24px;
  padding: 26px 30px 30px;
  box-shadow: 0 28px 70px rgba(0, 0, 0, 0.38), inset 0 1px 1px rgba(255, 255, 255, 0.1);
  position: relative;
  z-index: 100001;
  display: flex;
  flex-direction: column;
  gap: 20px;
  transform: scale(0.97) translateY(12px);
  transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1);
}

[data-theme="light"] .modal-box {
  box-shadow: 0 28px 65px rgba(0, 0, 0, 0.16), 0 4px 16px rgba(0, 0, 0, 0.04), inset 0 1px 2px rgba(255, 255, 255, 0.95);
}

.modal.open .modal-box {
  transform: scale(1) translateY(0);
}

.modal-box::-webkit-scrollbar {
  width: 7px;
}
.modal-box::-webkit-scrollbar-track {
  background: transparent;
}
.modal-box::-webkit-scrollbar-thumb {
  background: var(--line);
  border-radius: 10px;
}
.modal-box::-webkit-scrollbar-thumb:hover {
  background: var(--muted);
}

.modal-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--line);
}

.modal-head-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.modal-badge-hint {
  font-size: 11px;
  color: var(--muted);
  font-weight: 500;
  letter-spacing: 0.2px;
}

.modal-head-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.modal-action-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 14px;
  border-radius: 20px;
  border: 1px solid var(--line);
  background: var(--pill-bg);
  color: var(--text-primary);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.modal-action-btn:hover {
  background: var(--text-primary);
  color: var(--bg);
  border-color: var(--text-primary);
  transform: translateY(-1px);
}

.modal-close {
  border: 1px solid var(--circle-btn-border);
  background: var(--circle-btn-bg);
  color: var(--text-primary);
  border-radius: 50%;
  width: 34px;
  height: 34px;
  font-size: 19px;
  display: grid;
  place-items: center;
  cursor: pointer;
  transition: background 0.2s, color 0.2s, transform 0.2s;
}

.modal-close:hover {
  background: var(--circle-btn-hover-bg);
  color: var(--circle-btn-hover-text);
  transform: rotate(90deg);
}

.modal-body-split {
  display: grid;
  grid-template-columns: 46% 1fr;
  gap: 28px;
  align-items: start;
}

.modal-visual-panel {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.modal-image-stage {
  width: 100%;
  min-height: 280px;
  max-height: 480px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--modal-prompt-bg);
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: 12px;
  position: relative;
  overflow: hidden;
  box-sizing: border-box;
}

.modal-image-stage img {
  max-width: 100%;
  max-height: 456px;
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 12px;
  display: block;
  cursor: zoom-in;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.12);
}

.modal-image-stage:hover img {
  transform: scale(1.015);
}

.modal-image-expand-btn {
  position: absolute;
  bottom: 16px;
  right: 16px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(18, 18, 23, 0.85);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.25);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: 20px;
  padding: 6px 14px;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
  transition: all 0.2s ease;
  opacity: 0.9;
}

.modal-image-expand-btn:hover {
  background: #ffffff;
  color: #000000;
  border-color: #ffffff;
  transform: translateY(-2px) scale(1.04);
  opacity: 1;
}

.modal-visual-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 4px;
  font-size: 11px;
  color: var(--muted);
}

.modal-info-panel {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.modal-info-panel h2 {
  font-family: Manrope, sans-serif;
  font-size: 24px;
  font-weight: 750;
  line-height: 1.25;
  letter-spacing: -0.5px;
  margin: 0;
  color: var(--text-primary);
}

.modal-info-panel .description {
  color: var(--text-secondary);
  font-size: 13.5px;
  line-height: 1.6;
  margin: 0;
  display: block;
  -webkit-line-clamp: unset;
}

.modal-prompt-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: 6px;
}

.modal-prompt-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.prompt-header-title {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.6px;
  color: var(--muted);
  text-transform: uppercase;
}

.prompt-header-tag {
  font-size: 11px;
  color: var(--violet);
  font-weight: 600;
}

.modal-prompt-container {
  position: relative;
  background: var(--modal-prompt-bg);
  border: 1px solid var(--line);
  border-radius: 14px;
  overflow: hidden;
}

.modal-prompt {
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  padding: 16px 18px;
  color: var(--modal-prompt-text);
  font-size: 13px;
  line-height: 1.7;
  font-family: 'DM Sans', sans-serif;
  margin: 0;
  max-height: 200px;
  overflow-y: auto;
  user-select: text;
  -webkit-user-select: text;
}

.modal-prompt::-webkit-scrollbar {
  width: 5px;
}
.modal-prompt::-webkit-scrollbar-thumb {
  background: var(--line);
  border-radius: 10px;
}

.modal-actions-row {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  margin-top: 6px;
}

.modal-copy-btn {
  padding: 9px 20px !important;
  font-size: 12.5px !important;
  font-weight: 600 !important;
  border-radius: 24px !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  background: var(--text-primary) !important;
  color: var(--bg) !important;
  border: 1px solid var(--text-primary) !important;
  cursor: pointer !important;
  transition: all 0.2s ease !important;
}

.modal-copy-btn:hover {
  transform: translateY(-1.5px) !important;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.16) !important;
  opacity: 0.95;
}

.modal-copy-btn.copied {
  background: #16a34a !important;
  border-color: #16a34a !important;
  color: #ffffff !important;
}

.modal-copy-tip {
  font-size: 11.5px;
  color: var(--muted);
}

.modal-recommended-section {
  border-top: 1px solid var(--line);
  padding-top: 20px;
  margin-top: 8px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.modal-recommended-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 6px;
}

.modal-recommended-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 750;
  letter-spacing: 0.5px;
  color: var(--text-primary);
  text-transform: uppercase;
}

.modal-recommended-count {
  font-size: 11px;
  color: var(--muted);
  font-weight: 500;
  text-transform: none;
}

.modal-recommended-sub {
  font-size: 12px;
  color: var(--muted);
}

.modal-recommended-grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 14px;
}

.modal-rec-card {
  display: flex;
  flex-direction: column;
  background: var(--card-bg);
  border: 1px solid var(--card-border);
  border-radius: 14px;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.2s, box-shadow 0.25s;
  padding: 6px;
}

.modal-rec-card:hover {
  transform: translateY(-4px);
  border-color: var(--card-hover-border);
  box-shadow: 0 10px 24px -6px rgba(0, 0, 0, 0.2);
}

[data-theme="light"] .modal-rec-card:hover {
  box-shadow: 0 10px 22px -6px rgba(110, 86, 207, 0.12), 0 2px 8px rgba(0, 0, 0, 0.04);
}

.modal-rec-img-wrap {
  width: 100%;
  height: 96px;
  border-radius: 10px;
  overflow: hidden;
  background: var(--panel);
}

.modal-rec-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.3s ease;
}

.modal-rec-card:hover .modal-rec-img-wrap img {
  transform: scale(1.05);
}

.modal-rec-info {
  padding: 8px 6px 4px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.modal-rec-title {
  font-family: Manrope, sans-serif;
  font-size: 11.5px;
  font-weight: 650;
  color: var(--text-primary);
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.fullscreen-lightbox {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  width: 100vw;
  height: 100vh;
  z-index: 200000;
  background: rgba(4, 4, 7, 0.94);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  padding: 24px;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  opacity: 0;
  transition: opacity 0.25s ease;
}

.fullscreen-lightbox.open {
  display: flex;
  opacity: 1;
}

.fullscreen-lightbox-inner {
  position: relative;
  max-width: 96vw;
  max-height: 94vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.fullscreen-lightbox-inner img {
  max-width: 94vw;
  max-height: 86vh;
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
  cursor: zoom-out;
  transform: scale(0.96);
  transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}

.fullscreen-lightbox.open .fullscreen-lightbox-inner img {
  transform: scale(1);
}

.fullscreen-lightbox-controls {
  margin-top: 14px;
  display: flex;
  align-items: center;
  gap: 16px;
  color: #f7f7fb;
}

.fullscreen-title {
  font-family: Manrope, sans-serif;
  font-size: 14px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.85);
}

.fullscreen-close-btn {
  background: rgba(255, 255, 255, 0.14);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.25);
  border-radius: 20px;
  padding: 6px 16px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.fullscreen-close-btn:hover {
  background: #ffffff;
  color: #000000;
  border-color: #ffffff;
}

@media(max-width:1100px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.nav{padding-inline:4%}.library{padding-inline:4%}}
@media(max-width:880px){
  .modal-body-split{grid-template-columns:1fr;gap:20px}
  .modal-image-stage{max-height:340px}
  .modal-recommended-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:700px){.nav{height:62px;padding:0 5%}.nav-links{display:none}.brand{font-size:18px}.hero{padding:37px 18px 25px}h1{font-size:46px;letter-spacing:-2.6px}.hero-copy{font-size:13px}.library{padding:0 16px 24px}.grid{grid-template-columns:1fr;gap:13px}.prompt-card{min-height:170px;grid-template-columns:39% 1fr}.image-wrap,.prompt-image{min-height:158px}.card-content{padding:10px 10px 7px 13px}.card-content h2{font-size:14px}.description{font-size:11px}.footer{padding:0 18px 24px;gap:15px;flex-wrap:wrap}.filters{gap:7px}.filter{padding:8px 13px}.shortcut{display:none}}
@media(max-width:520px){
  .modal-box{padding:18px 16px}
  .modal-recommended-grid{grid-template-columns:1fr}
}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}

/* Expandable Search Component */
.expand-search-wrap{display:flex;justify-content:center;margin:16px 0 22px}
.expand-search-box{display:inline-flex;align-items:center;height:44px;width:44px;border-radius:22px;background:var(--search-bg);border:1px solid var(--search-border);box-shadow:0 4px 20px rgba(0,0,0,.15);overflow:hidden;transition:width .35s cubic-bezier(.16,1,.3,1),border-color .25s,box-shadow .25s;position:relative}
.expand-search-box.expanded,.expand-search-box:focus-within{width:min(350px,90vw);border-color:var(--violet);box-shadow:0 8px 30px rgba(0,0,0,.2),0 0 16px rgba(183,140,255,.14)}
.expand-search-btn{width:44px;height:44px;flex:0 0 44px;border:0;background:transparent;color:var(--muted);display:grid;place-items:center;font-size:20px;cursor:pointer;padding:0;transition:color .2s}
.expand-search-box.expanded .expand-search-btn,.expand-search-box:focus-within .expand-search-btn{color:var(--violet)}
.expand-search-input{flex:1;min-width:0;border:0;outline:0;background:transparent;color:var(--search-text);font-size:13px;padding:0 16px 0 0;opacity:0;pointer-events:none;transition:opacity .2s .08s}
.expand-search-box.expanded .expand-search-input,.expand-search-box:focus-within .expand-search-input{opacity:1;pointer-events:auto}
.expand-search-input::placeholder{color:var(--search-placeholder)}
"""

HEAD_EARLY_SCRIPT = """<script>
(function(){
  try {
    var saved = localStorage.getItem('theymakes_theme');
    // Default theme is light, but respect user preference if saved
    var theme = (saved === 'dark' || saved === 'light') ? saved : 'light';
    document.documentElement.setAttribute('data-theme', theme);
  } catch(e) {}
})();
</script>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script src="/api/config.js"></script>
<script src="supabase-client.js"></script>
<script src="theymakes-platform.js"></script>"""

THEME_TOGGLE_HTML = """<button class="theme-toggle-btn" id="themeToggleBtn" aria-label="Toggle theme" title="Toggle theme (Light / Dark)">
  <svg class="theme-icon-sun" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="12" cy="12" r="5"></circle>
    <line x1="12" y1="1" x2="12" y2="3"></line>
    <line x1="12" y1="21" x2="12" y2="23"></line>
    <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
    <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
    <line x1="1" y1="12" x2="3" y2="12"></line>
    <line x1="21" y1="12" x2="23" y2="12"></line>
    <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
    <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
  </svg>
  <svg class="theme-icon-moon" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
  </svg>
</button>"""

COMMON_PAGE_JS = """// Theme Persistence Toggle (Default: Light)
(function(){
  const btn = document.getElementById('themeToggleBtn');
  if (btn) {
    btn.addEventListener('click', () => {
      const cur = document.documentElement.getAttribute('data-theme') || 'light';
      const next = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('theymakes_theme', next); } catch(e) {}
    });
  }
})();

// Quick Tab Switch Transition (Pill Scales Up to Fullscreen with Glass Blur)
(function(){
  document.body.classList.add('page-enter');
  setTimeout(() => {
    document.body.classList.remove('page-enter');
  }, 220);

  const links = document.querySelectorAll('.nav-links a, .nav-cta, a.brand');
  links.forEach(link => {
    link.addEventListener('click', e => {
      const href = link.getAttribute('href');
      if (!href || href.startsWith('#') || link.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey) return;
      
      const curPath = window.location.pathname.split('/').pop() || 'index.html';
      const targetPath = href.split('?')[0].split('#')[0];
      if (curPath === targetPath && !href.includes('?')) return;

      e.preventDefault();

      // Get origin coordinates of clicked tab
      const rect = link.getBoundingClientRect();
      const morphBox = document.createElement('div');
      morphBox.className = 'tab-morph-box';
      morphBox.style.top = rect.top + 'px';
      morphBox.style.left = rect.left + 'px';
      morphBox.style.width = rect.width + 'px';
      morphBox.style.height = rect.height + 'px';
      document.body.appendChild(morphBox);

      // Trigger scale-up and blur
      document.body.classList.add('page-exit');
      requestAnimationFrame(() => {
        morphBox.classList.add('fullscreen');
      });

      // Quick snappy transition: 210ms
      setTimeout(() => {
        window.location.href = href;
      }, 210);
    });
  });
})();

// Fullscreen Lightbox & Modal Controls
window.openFullscreenModal = function() {
  const fs = document.getElementById('fullscreenLightbox');
  if (fs) {
    fs.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
};

window.closeFullscreenModal = function() {
  const fs = document.getElementById('fullscreenLightbox');
  if (fs) {
    fs.classList.remove('open');
    const m = document.getElementById('modal');
    if (!m || !m.classList.contains('open')) {
      document.body.style.overflow = '';
    }
  }
};

window.closeModal = function() {
  const m = document.getElementById('modal');
  if (m) m.classList.remove('open');
  if (window.closeFullscreenModal) window.closeFullscreenModal();
  document.body.style.overflow = '';
};

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    const fs = document.getElementById('fullscreenLightbox');
    if (fs && fs.classList.contains('open')) {
      window.closeFullscreenModal();
      return;
    }
    const m = document.getElementById('modal');
    if (m && m.classList.contains('open')) {
      window.closeModal();
    }
  }
});"""

MODAL_HTML = """<!-- Studio Split-View Modal -->
<div class="modal" id="modal" onclick="if(event.target===this)closeModal()">
  <div class="modal-box">
    <!-- Modal Head -->
    <div class="modal-head">
      <div class="modal-head-left">
        <span class="category" id="modalCategory"></span>
        <span class="modal-badge-hint">Interactive Visual Directive</span>
      </div>
      <div class="modal-head-actions">
        <button class="modal-action-btn" id="modalFullscreenBtn" title="View Fullscreen Sample" onclick="openFullscreenModal()">
          <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="15 3 21 3 21 9"></polyline>
            <polyline points="9 21 3 21 3 15"></polyline>
            <line x1="21" y1="3" x2="14" y2="10"></line>
            <line x1="3" y1="21" x2="10" y2="14"></line>
          </svg>
          <span>Fullscreen</span>
        </button>
        <button class="modal-close" onclick="closeModal()" title="Close (Esc)">×</button>
      </div>
    </div>

    <!-- Main Split Body: Sample on Left, Prompt on Right -->
    <div class="modal-body-split">
      <!-- Left Panel: Visual Sample -->
      <div class="modal-visual-panel">
        <div class="modal-image-stage">
          <img id="modalImage" alt="" onclick="openFullscreenModal()" title="Click image to view fullscreen">
          <button class="modal-image-expand-btn" onclick="openFullscreenModal()" title="Expand Fullscreen">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"></path>
            </svg>
            <span>Full View</span>
          </button>
        </div>
        <div class="modal-visual-meta">
          <span class="meta-item">◈ High-Fidelity Rendering</span>
          <span class="meta-item">▢ Click Image for Fullscreen</span>
        </div>
      </div>

      <!-- Right Panel: Prompt Details & Actions -->
      <div class="modal-info-panel">
        <h2 id="modalTitle"></h2>
        <p class="description" id="modalDescription"></p>

        <div class="modal-prompt-section">
          <div class="modal-prompt-header">
            <span class="prompt-header-title">PROMPT DIRECTIVE</span>
            <span class="prompt-header-tag">Ready to run</span>
          </div>
          <div class="modal-prompt-container">
            <div class="modal-prompt" id="modalPrompt"></div>
          </div>
          <div class="modal-actions-row" style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
            <button class="copy modal-copy-btn" id="modalCopy">
              <span>▢ &nbsp;Copy Prompt</span>
            </button>
            <button class="nav-cta modal-generate-btn" id="modalGenerateBtn" style="background:var(--violet); color:#fff!important; border-color:var(--violet); padding:9px 18px; font-size:12px;">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
              <span>Generate Now</span>
            </button>
            <span class="modal-copy-tip">Works with Midjourney, Flux, SD &amp; DALL-E</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 5 Recommended Directives (Based on open archetype) -->
    <div class="modal-recommended-section">
      <div class="modal-recommended-header">
        <div class="modal-recommended-title">
          <span>RECOMMENDED DIRECTIVES</span>
          <span class="modal-recommended-count">5 related styles</span>
        </div>
        <span class="modal-recommended-sub">Curated prompts matching this visual archetype</span>
      </div>
      <div class="modal-recommended-grid" id="modalRecommendedList"></div>
    </div>
  </div>
</div>

<!-- Dedicated Fullscreen Lightbox Overlay -->
<div class="fullscreen-lightbox" id="fullscreenLightbox" onclick="closeFullscreenModal()">
  <div class="fullscreen-lightbox-inner" onclick="event.stopPropagation()">
    <img id="fullscreenImage" alt="" onclick="closeFullscreenModal()" title="Click image to exit fullscreen">
    <div class="fullscreen-lightbox-controls">
      <span class="fullscreen-title" id="fullscreenTitle"></span>
      <button class="fullscreen-close-btn" onclick="closeFullscreenModal()" title="Close Fullscreen (Esc)">
        ✕ Close
      </button>
    </div>
  </div>
</div>
"""

# =========================================================================
# 1. INDEX.HTML (HOME)
# =========================================================================
INDEX_HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TheyMakes — AI Image Prompts</title>
<link rel="icon" type="image/svg+xml" href="they-makes-profile-picture.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{HEAD_EARLY_SCRIPT}
<style>
{BASE_CSS}

/* Home Page Alternating Infinite Scrolling Marquee Rows (Only in Home Page) */
.home-marquee-wrapper {{
  display: flex;
  flex-direction: column;
  gap: 22px;
  width: 100vw;
  margin-left: calc(-50vw + 50%);
  margin-right: calc(-50vw + 50%);
  overflow: hidden;
  padding: 10px 0 24px;
}}

.home-scroll-row {{
  width: 100%;
  overflow: hidden;
  position: relative;
  padding: 8px 0;
  -webkit-mask-image: linear-gradient(to right, transparent 0%, black 5%, black 95%, transparent 100%);
  mask-image: linear-gradient(to right, transparent 0%, black 5%, black 95%, transparent 100%);
}}

.home-scroll-track {{
  display: flex;
  width: max-content;
  gap: 20px;
  will-change: transform;
}}

/* Row 1: Left to Right */
.home-scroll-track.ltr {{
  animation: homeScrollLTR 42s linear infinite;
}}

/* Row 2: Right to Left */
.home-scroll-track.rtl {{
  animation: homeScrollRTL 42s linear infinite;
}}

/* Row 3: Left to Right */
.home-scroll-track.ltr-alt {{
  animation: homeScrollLTR 46s linear infinite;
}}


@keyframes homeScrollLTR {{
  0% {{ transform: translateX(-50%); }}
  100% {{ transform: translateX(0%); }}
}}

@keyframes homeScrollRTL {{
  0% {{ transform: translateX(0%); }}
  100% {{ transform: translateX(-50%); }}
}}

.home-scroll-track .prompt-card {{
  width: 390px;
  flex-shrink: 0;
  cursor: pointer;
}}

@media (max-width: 768px) {{
  .home-scroll-track .prompt-card {{
    width: 310px;
    min-height: 175px;
  }}
}}

/* ========================================================
   HOME MULTI-DIRECTIONAL SCROLL-FORMED SOCIAL BUBBLES (IG, YT, X)
   ======================================================== */
.social-forge-section {{
  --p: 0;
  --p1: 0;
  --p2: 0;
  --p3: 0;
  position: relative;
  max-width: 1120px;
  margin: 56px auto 64px;
  padding: 50px 16px 76px;
  min-height: 290px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  overflow: visible;
}}

/* Converging Liquid-Glass Droplets during Scroll Formation */
.forge-droplet {{
  position: absolute;
  border-radius: 50%;
  pointer-events: none;
  background: radial-gradient(circle at 30% 25%, rgba(255, 255, 255, 0.9), rgba(167, 139, 250, 0.32) 55%, rgba(236, 72, 153, 0.16) 100%);
  border: 1px solid rgba(255, 255, 255, 0.72);
  box-shadow:
    inset 0 2px 4px rgba(255, 255, 255, 0.95),
    0 10px 26px rgba(110, 86, 207, 0.22);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  z-index: 0;
  will-change: transform, opacity;
}}
[data-theme="dark"] .forge-droplet {{
  background: radial-gradient(circle at 30% 25%, rgba(255, 255, 255, 0.36), rgba(139, 92, 246, 0.28) 55%, rgba(236, 72, 153, 0.16) 100%);
  border-color: rgba(255, 255, 255, 0.25);
  box-shadow:
    inset 0 1px 3px rgba(255, 255, 255, 0.38),
    0 12px 28px rgba(0, 0, 0, 0.5);
}}
.forge-droplet.d1 {{
  width: 40px; height: 40px;
  top: 12px; left: 4%;
  opacity: calc(0.2 + var(--p) * 0.75);
  transform: translate3d(calc((1 - var(--p)) * -180px), calc((1 - var(--p)) * -90px), 0) scale(calc(1.45 - var(--p) * 0.45));
}}
.forge-droplet.d2 {{
  width: 26px; height: 26px;
  top: 16px; right: 5%;
  opacity: calc(0.2 + var(--p) * 0.75);
  transform: translate3d(calc((1 - var(--p)) * 180px), calc((1 - var(--p)) * -80px), 0) scale(calc(1.45 - var(--p) * 0.45));
}}
.forge-droplet.d3 {{
  width: 22px; height: 22px;
  bottom: 12px; left: 14%;
  opacity: calc(0.2 + var(--p) * 0.75);
  transform: translate3d(calc((1 - var(--p)) * -140px), calc((1 - var(--p)) * 110px), 0) scale(calc(1.35 - var(--p) * 0.35));
}}
.forge-droplet.d4 {{
  width: 30px; height: 30px;
  bottom: 10px; right: 14%;
  opacity: calc(0.2 + var(--p) * 0.75);
  transform: translate3d(calc((1 - var(--p)) * 140px), calc((1 - var(--p)) * 110px), 0) scale(calc(1.4 - var(--p) * 0.4));
}}

.social-forge-head {{
  text-align: center;
  margin-bottom: 28px;
  position: relative;
  z-index: 1;
  opacity: clamp(0, calc(var(--p) * 1.4), 1);
  transform: translateY(calc((1 - var(--p)) * 28px)) scale(calc(0.92 + var(--p) * 0.08));
  filter: blur(calc((1 - var(--p)) * 6px));
}}
.social-forge-title {{
  font-family: Manrope, sans-serif;
  font-size: 20px;
  font-weight: 800;
  letter-spacing: -0.5px;
  color: var(--text-primary);
  margin: 0 0 4px;
}}
.social-forge-sub {{
  font-size: 12.5px;
  color: var(--muted);
}}

/* 3 Separate Social Handle Bubbles Grid */
.social-handles-grid {{
  position: relative;
  z-index: 1;
  width: 100%;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
  perspective: 1100px;
}}
@media (max-width: 860px) {{
  .social-handles-grid {{
    grid-template-columns: 1fr;
    max-width: 440px;
  }}
}}

/* Standalone Liquid-Glass Bubble Card */
.social-handle-pill {{
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 15px 16px 15px 15px;
  text-decoration: none;
  color: var(--text-primary);
  background:
    radial-gradient(circle at var(--hx, 30%) var(--hy, 25%), rgba(255, 255, 255, 0.78), transparent 58%),
    linear-gradient(145deg, rgba(255, 255, 255, 0.88), rgba(244, 242, 255, 0.7));
  border: 1px solid rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(26px) saturate(210%);
  -webkit-backdrop-filter: blur(26px) saturate(210%);
  box-shadow:
    inset 0 2px 4px rgba(255, 255, 255, 0.96),
    inset 0 -6px 14px rgba(110, 86, 207, 0.12),
    0 16px 38px rgba(18, 18, 30, 0.08),
    0 4px 12px rgba(110, 86, 207, 0.1);
  overflow: hidden;
  transform-style: preserve-3d;
  will-change: transform, opacity, filter, border-radius;
  transition:
    box-shadow 0.35s ease,
    border-color 0.35s ease;
}}
[data-theme="dark"] .social-handle-pill {{
  background:
    radial-gradient(circle at var(--hx, 30%) var(--hy, 25%), rgba(255, 255, 255, 0.16), transparent 58%),
    linear-gradient(145deg, rgba(26, 25, 42, 0.9), rgba(14, 14, 24, 0.84));
  border: 1px solid rgba(255, 255, 255, 0.16);
  box-shadow:
    inset 0 1.5px 3px rgba(255, 255, 255, 0.24),
    inset 0 -6px 16px rgba(110, 86, 207, 0.22),
    0 18px 44px rgba(0, 0, 0, 0.52);
}}

/* Directional Scroll Formation per Card */
.social-handle-pill.ig {{
  opacity: clamp(0, calc(var(--p1) * 1.25), 1);
  border-radius: calc(99px - var(--p1) * 73px);
  filter: blur(calc((1 - var(--p1)) * 10px));
  transform:
    rotateX(var(--hrx, 0deg))
    rotateY(var(--hry, 0deg))
    rotateZ(calc((1 - var(--p1)) * -10deg))
    translate3d(
      calc(var(--htx, 0px) + (1 - var(--p1)) * -210px),
      calc(var(--hty, 0px) + (1 - var(--p1)) * 115px),
      0
    )
    scale(calc(0.45 + var(--p1) * 0.55));
}}
.social-handle-pill.yt {{
  opacity: clamp(0, calc(var(--p2) * 1.25), 1);
  border-radius: calc(99px - var(--p2) * 73px);
  filter: blur(calc((1 - var(--p2)) * 10px));
  transform:
    rotateX(var(--hrx, 0deg))
    rotateY(var(--hry, 0deg))
    translate3d(
      var(--htx, 0px),
      calc(var(--hty, 0px) + (1 - var(--p2)) * 165px),
      0
    )
    scale(calc(0.38 + var(--p2) * 0.62));
}}
.social-handle-pill.x {{
  opacity: clamp(0, calc(var(--p3) * 1.25), 1);
  border-radius: calc(99px - var(--p3) * 73px);
  filter: blur(calc((1 - var(--p3)) * 10px));
  transform:
    rotateX(var(--hrx, 0deg))
    rotateY(var(--hry, 0deg))
    rotateZ(calc((1 - var(--p3)) * 10deg))
    translate3d(
      calc(var(--htx, 0px) + (1 - var(--p3)) * 210px),
      calc(var(--hty, 0px) + (1 - var(--p3)) * 115px),
      0
    )
    scale(calc(0.45 + var(--p3) * 0.55));
}}

/* Top Glass Meniscus */
.social-handle-pill::before {{
  content: "";
  position: absolute;
  top: 2px;
  left: 10%;
  right: 10%;
  height: 42%;
  border-radius: 9999px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.58), rgba(255, 255, 255, 0));
  pointer-events: none;
}}
[data-theme="dark"] .social-handle-pill::before {{
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.14), rgba(255, 255, 255, 0));
}}

/* Diagonal Prismatic Sheen Sweep */
.social-handle-pill::after {{
  content: "";
  position: absolute;
  top: 0;
  left: -135%;
  width: 60%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.62), transparent);
  transform: skewX(-24deg);
  pointer-events: none;
  transition: left 0.72s cubic-bezier(0.16, 1, 0.3, 1);
}}
.social-forge-section.is-formed .social-handle-pill::after,
.social-handle-pill:hover::after {{
  left: 165%;
}}
.social-handle-pill:hover {{
  transform:
    rotateX(var(--hrx, 0deg))
    rotateY(var(--hry, 0deg))
    translate3d(var(--htx, 0px), calc(var(--hty, 0px) - 7px), 0)
    scale(1.045) !important;
  transition:
    transform 0.25s cubic-bezier(0.22, 1.4, 0.36, 1),
    box-shadow 0.32s ease,
    border-color 0.32s ease;
}}
.social-handle-pill:active {{
  transform: scale(0.96) !important;
}}

/* Platform-specific Hover Glows */
.social-handle-pill.ig:hover {{
  border-color: rgba(221, 42, 123, 0.58);
  box-shadow: 0 22px 48px rgba(221, 42, 123, 0.28), 0 0 28px rgba(245, 133, 41, 0.18), inset 0 2px 4px rgba(255, 255, 255, 0.85);
}}
.social-handle-pill.yt:hover {{
  border-color: rgba(239, 68, 68, 0.58);
  box-shadow: 0 22px 48px rgba(239, 68, 68, 0.28), 0 0 28px rgba(220, 38, 38, 0.18), inset 0 2px 4px rgba(255, 255, 255, 0.85);
}}
.social-handle-pill.x:hover {{
  border-color: rgba(110, 86, 207, 0.58);
  box-shadow: 0 22px 48px rgba(110, 86, 207, 0.3), 0 0 28px rgba(56, 189, 248, 0.18), inset 0 2px 4px rgba(255, 255, 255, 0.85);
}}

.social-pill-left {{
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
  transform: translateZ(16px);
}}
.social-orb {{
  width: 42px;
  height: 42px;
  border-radius: 50%;
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  transition: transform 0.5s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.35s ease;
}}
.social-orb.ig {{
  background: linear-gradient(135deg, #f58529 0%, #dd2a7b 52%, #8134af 100%);
  box-shadow: inset 0 2px 3px rgba(255,255,255,0.65), 0 6px 16px rgba(221, 42, 123, 0.35);
}}
.social-orb.yt {{
  background: linear-gradient(135deg, #ff3b30 0%, #dc2626 55%, #991b1b 100%);
  box-shadow: inset 0 2px 3px rgba(255,255,255,0.65), 0 6px 16px rgba(220, 38, 38, 0.35);
}}
.social-orb.x {{
  background: linear-gradient(135deg, #27272a 0%, #4f46e5 65%, #0284c7 100%);
  box-shadow: inset 0 2px 3px rgba(255,255,255,0.55), 0 6px 16px rgba(79, 70, 229, 0.35);
}}
.social-handle-pill:hover .social-orb {{
  transform: scale(1.14) rotate(-10deg);
}}
.social-orb svg {{
  width: 20px;
  height: 20px;
  transition: transform 0.45s cubic-bezier(0.34, 1.56, 0.64, 1);
}}
.social-handle-pill:hover .social-orb svg {{
  transform: scale(1.1) rotate(10deg);
}}

.social-meta {{
  display: flex;
  flex-direction: column;
  min-width: 0;
}}
.social-platform {{
  font-size: 9.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.9px;
  color: var(--muted);
}}
.social-id {{
  font-family: Manrope, sans-serif;
  font-size: 14.5px;
  font-weight: 800;
  letter-spacing: -0.3px;
  color: var(--text-primary);
  white-space: nowrap;
  transition: color 0.25s ease;
}}
.social-handle-pill.ig:hover .social-id {{ color: #dd2a7b; }}
.social-handle-pill.yt:hover .social-id {{ color: #ef4444; }}
.social-handle-pill.x:hover .social-id {{ color: var(--violet); }}

.social-action-chip {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  font-size: 13px;
  font-weight: 700;
  background: var(--pill-bg);
  color: var(--text-secondary);
  border: 1px solid var(--line);
  flex-shrink: 0;
  transform: translateZ(18px);
  transition: all 0.35s cubic-bezier(0.22, 1.4, 0.36, 1);
}}
.social-handle-pill:hover .social-action-chip {{
  transform: translateZ(18px) scale(1.14) translateX(2px);
}}
.social-handle-pill.ig:hover .social-action-chip {{
  background: linear-gradient(135deg, #f58529, #dd2a7b);
  color: #fff;
  border-color: transparent;
}}
.social-handle-pill.yt:hover .social-action-chip {{
  background: linear-gradient(135deg, #ff3b30, #dc2626);
  color: #fff;
  border-color: transparent;
}}
.social-handle-pill.x:hover .social-action-chip {{
  background: linear-gradient(135deg, #4f46e5, #0284c7);
  color: #fff;
  border-color: transparent;
}}

/* ========================================================
   HOME 7-LOGO FANNED ARC SCROLL SHOWCASE
   ======================================================== */
.logo-deck-showcase {{
  --lp: 0;
  --spread: 1;
  position: relative;
  max-width: 1120px;
  margin: 40px auto 68px;
  padding: 50px 16px 36px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  overflow: visible;
}}

.logo-deck-stage {{
  position: relative;
  width: 100%;
  height: 290px;
  display: flex;
  align-items: center;
  justify-content: center;
  perspective: 1200px;
  margin-bottom: 22px;
}}

/* Ambient glow behind the fanned deck */
.logo-deck-glow {{
  position: absolute;
  width: 440px;
  height: 210px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(124, 58, 237, 0.24), rgba(56, 189, 248, 0.14), transparent 72%);
  filter: blur(36px);
  opacity: calc(0.2 + var(--lp) * 0.8);
  transform: scale(calc(0.65 + var(--lp) * 0.45));
  pointer-events: none;
  z-index: 0;
}}

.logo-fan-card {{
  position: absolute;
  width: 158px;
  height: 186px;
  border-radius: 24px;
  padding: 10px;
  text-decoration: none;
  background:
    linear-gradient(145deg, rgba(255, 255, 255, 0.92), rgba(244, 242, 255, 0.78));
  border: 1px solid rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(22px) saturate(190%);
  -webkit-backdrop-filter: blur(22px) saturate(190%);
  box-shadow:
    inset 0 2px 3px rgba(255, 255, 255, 0.98),
    0 18px 40px rgba(18, 18, 30, 0.14),
    0 4px 12px rgba(110, 86, 207, 0.12);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transform-origin: center 140%;
  /* Scroll-driven fan-out from center deck */
  opacity: clamp(0, calc(0.25 + var(--lp) * 0.9), 1);
  filter: blur(calc((1 - var(--lp)) * 6px));
  transform:
    translate3d(
      calc(var(--lp) * var(--fx, 0px) * var(--spread)),
      calc((1 - var(--lp)) * 75px + var(--lp) * var(--fy, 0px)),
      calc(var(--fz, 0px))
    )
    rotateZ(calc(var(--lp) * var(--fr, 0deg) + (1 - var(--lp)) * var(--sr, 0deg)))
    scale(calc(0.72 + var(--lp) * var(--fs, 0.28)));
  transition:
    box-shadow 0.32s ease,
    border-color 0.32s ease,
    z-index 0s;
  will-change: transform, opacity, filter;
}}
[data-theme="dark"] .logo-fan-card {{
  background: linear-gradient(145deg, rgba(30, 29, 48, 0.94), rgba(16, 16, 28, 0.9));
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow:
    inset 0 1.5px 2px rgba(255, 255, 255, 0.22),
    0 20px 48px rgba(0, 0, 0, 0.62);
}}

.logo-fan-card img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 16px;
  display: block;
  pointer-events: none;
}}

/* Floating Title Pill revealed on hover */
.logo-fan-label {{
  position: absolute;
  bottom: -14px;
  left: 50%;
  transform: translateX(-50%) translateY(6px);
  padding: 5px 11px;
  border-radius: 9999px;
  background: var(--panel);
  border: 1px solid var(--card-border);
  color: var(--text-primary);
  font-family: Manrope, sans-serif;
  font-size: 10.5px;
  font-weight: 700;
  white-space: nowrap;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.18);
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.25s ease, transform 0.3s cubic-bezier(0.22, 1.4, 0.36, 1);
}}

/* Hover pop-out of the fan */
.logo-fan-card:hover {{
  z-index: 50 !important;
  border-color: var(--violet);
  box-shadow:
    inset 0 2px 4px rgba(255, 255, 255, 0.85),
    0 26px 56px rgba(110, 86, 207, 0.34),
    0 0 28px rgba(124, 58, 237, 0.28);
  transform:
    translate3d(
      calc(var(--lp) * var(--fx, 0px) * var(--spread)),
      calc(var(--lp) * var(--fy, 0px) - 22px),
      40px
    )
    rotateZ(0deg)
    scale(1.16) !important;
  transition:
    transform 0.32s cubic-bezier(0.22, 1.4, 0.36, 1),
    box-shadow 0.32s ease,
    border-color 0.32s ease;
}}
.logo-fan-card:hover .logo-fan-label {{
  opacity: 1;
  transform: translateX(-50%) translateY(0);
}}

/* Tagline & CTA */
.logo-deck-copy {{
  max-width: 620px;
  opacity: clamp(0, calc((var(--lp) - 0.25) * 1.45), 1);
  transform: translateY(calc((1 - var(--lp)) * 34px));
  filter: blur(calc((1 - var(--lp)) * 6px));
}}
.logo-deck-eyebrow {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 13px;
  border-radius: 9999px;
  background: var(--badge-violet-bg);
  color: var(--violet);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.4px;
  text-transform: uppercase;
  margin-bottom: 12px;
}}
.logo-deck-heading {{
  font-family: Manrope, sans-serif;
  font-size: clamp(26px, 3.6vw, 38px);
  font-weight: 800;
  letter-spacing: -1.3px;
  line-height: 1.15;
  margin: 0 0 10px;
  color: var(--text-primary);
}}
.logo-deck-heading .gradient {{
  background: var(--gradient-heading);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}}
.logo-deck-sub {{
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.6;
  margin: 0 0 22px;
}}
.logo-deck-cta {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 13px 28px;
  border-radius: 9999px;
  text-decoration: none;
  font-size: 13.5px;
  font-weight: 700;
  background: var(--violet);
  color: #ffffff !important;
  border: 1px solid var(--violet);
  box-shadow: 0 12px 28px rgba(110, 86, 207, 0.32);
  transition: transform 0.25s cubic-bezier(0.22, 1.4, 0.36, 1), box-shadow 0.25s ease;
}}
.logo-deck-cta:hover {{
  transform: translateY(-3px) scale(1.03);
  box-shadow: 0 16px 36px rgba(110, 86, 207, 0.44);
}}

@media (max-width: 900px) {{
  .logo-deck-showcase {{ --spread: 0.68; }}
  .logo-fan-card {{ width: 130px; height: 156px; }}
}}
@media (max-width: 600px) {{
  .logo-deck-showcase {{ --spread: 0.42; }}
  .logo-deck-stage {{ height: 220px; }}
  .logo-fan-card {{ width: 102px; height: 124px; border-radius: 18px; padding: 7px; }}
  .logo-fan-card img {{ border-radius: 12px; }}
}}

/* ========================================================
   HOME 5-IMAGE CLEAN CASCADING GALLERY REVEAL
   ======================================================== */
.image-portal-showcase {{
  --ip: 0;
  position: relative;
  max-width: 1120px;
  margin: 48px auto 80px;
  padding: 56px 16px 40px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}}

.wave-gallery-grid {{
  position: relative;
  width: 100%;
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 18px;
  align-items: stretch;
  margin-bottom: 42px;
  padding: 12px 0;
}}
@media (max-width: 900px) {{
  .wave-gallery-grid {{
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
  }}
}}
@media (max-width: 560px) {{
  .wave-gallery-grid {{
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
  }}
}}

.wave-img-card {{
  --cp: 0;
  position: relative;
  aspect-ratio: 3 / 4;
  border-radius: 22px;
  overflow: hidden;
  text-decoration: none;
  background: var(--panel);
  border: 1px solid var(--card-border);
  box-shadow:
    0 14px 34px rgba(18, 18, 30, 0.1),
    0 4px 12px rgba(110, 86, 207, 0.06);
  cursor: pointer;
  /* Clean sequential left-to-right cascade into a level gallery row */
  opacity: clamp(0, calc(0.12 + var(--cp) * 0.92), 1);
  filter: blur(calc((1 - var(--cp)) * 8px));
  transform:
    translateY(calc((1 - var(--cp)) * 64px))
    scale(calc(0.88 + var(--cp) * 0.12));
  transition:
    box-shadow 0.32s ease,
    border-color 0.32s ease;
  will-change: transform, opacity, filter;
}}
[data-theme="dark"] .wave-img-card {{
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow:
    0 18px 42px rgba(0, 0, 0, 0.52),
    0 0 18px rgba(110, 86, 207, 0.08);
}}

.wave-img-card img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transform: scale(calc(1.14 - var(--cp) * 0.14));
  transition: transform 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}}

.wave-card-overlay {{
  position: absolute;
  inset: auto 0 0 0;
  padding: 36px 14px 14px;
  background: linear-gradient(180deg, transparent, rgba(8, 8, 16, 0.9));
  color: #ffffff;
  text-align: left;
  opacity: 0;
  transform: translateY(8px);
  transition: opacity 0.28s ease, transform 0.32s cubic-bezier(0.22, 1.4, 0.36, 1);
  pointer-events: none;
}}
.wave-card-cat {{
  font-size: 9px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: #a5b4fc;
  display: block;
  margin-bottom: 3px;
}}
.wave-card-title {{
  font-family: Manrope, sans-serif;
  font-size: 12.5px;
  font-weight: 700;
  line-height: 1.25;
  color: #ffffff;
}}

/* Clean Hover Lift */
.wave-img-card:hover {{
  z-index: 10;
  border-color: var(--violet);
  box-shadow:
    0 24px 52px rgba(110, 86, 207, 0.26),
    0 0 22px rgba(56, 189, 248, 0.16);
  transform: translateY(-10px) scale(1.035) !important;
  transition:
    transform 0.32s cubic-bezier(0.22, 1.4, 0.36, 1),
    box-shadow 0.32s ease,
    border-color 0.32s ease;
}}
.wave-img-card:hover img {{
  transform: scale(1.06);
}}
.wave-img-card:hover .wave-card-overlay {{
  opacity: 1;
  transform: translateY(0);
}}

/* Tagline & CTA */
.portal-copy {{
  position: relative;
  z-index: 2;
  max-width: 620px;
  opacity: clamp(0, calc((var(--ip) - 0.2) * 1.4), 1);
  transform: translateY(calc((1 - var(--ip)) * 30px));
  filter: blur(calc((1 - var(--ip)) * 5px));
}}
.portal-cta {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 13px 28px;
  border-radius: 9999px;
  text-decoration: none;
  font-size: 13.5px;
  font-weight: 700;
  background: linear-gradient(135deg, #0284c7, #6e56cf);
  color: #ffffff !important;
  border: 1px solid rgba(255, 255, 255, 0.25);
  box-shadow: 0 12px 28px rgba(0, 113, 227, 0.28);
  transition: transform 0.25s cubic-bezier(0.22, 1.4, 0.36, 1), box-shadow 0.25s ease;
}}
.portal-cta:hover {{
  transform: translateY(-3px) scale(1.03);
  box-shadow: 0 16px 36px rgba(0, 113, 227, 0.42);
}}
</style>
</head>
<body>
<div class="page-glow"></div>
<header class="nav">
  <a class="brand" href="index.html">TheyMakes</a>
  <nav class="nav-links">
    <a href="index.html" class="active">Home</a>
    <a href="images.html">Images</a>
    <a href="logos.html">Logos</a>
    <a href="pricing.html">Pricing</a>
    <a href="about.html">About</a>
  </nav>
  <div class="nav-actions">
    {THEME_TOGGLE_HTML}
    <a class="nav-cta" href="images.html">Explore All Prompts&nbsp; →</a>
  </div>
</header>

<section class="hero">
  <div class="eyebrow"><span class="spark">✦</span> Premium Image Prompts</div>
  <h1>TheyMakes<span class="glass-headline-row"><span class="glass-headline" title="Prompt Library"><span class="gradient">Prompt Library</span></span></span></h1>
  <p class="hero-copy">Discover powerful image prompts crafted for stunning visuals.</p>
  <p class="hero-tagline">Copy. Create. Inspire.</p>
  
  <!-- Prominent Home Search Bar -->
  <label class="search">
    <span class="search-icon">⌕</span>
    <input id="search" type="search" placeholder="Search prompts or press Enter for full archive..." aria-label="Search prompts">
    <span class="shortcut">⌘ K</span>
  </label>
</section>

<main class="library" id="prompts">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px; padding:0 4px;">
    <span style="font-family:Manrope,sans-serif; font-size:16px; font-weight:700; letter-spacing:-.3px; color:var(--text-primary);">
      Curated Directives <span style="font-size:12px; color:var(--muted); font-weight:400; margin-left:8px;">(Sample Selection)</span>
    </span>
    <a href="images.html" style="color:var(--violet); font-size:12px; text-decoration:none;">View All 244 Prompts →</a>
  </div>
  
  <div class="grid" id="grid"></div>
  
  <div style="text-align: center; margin: 44px 0 16px;">
    <a href="images.html" class="nav-cta" style="font-size:13px; padding:12px 28px;">Explore Complete Library (244 Prompts)&nbsp; →</a>
  </div>

  <!-- Multi-Directional Scroll-Formed Separate Social Bubbles (Instagram, YouTube, X) -->
  <section class="social-forge-section" id="socialForgeSection" aria-label="TheyMakes Social Community">
    <div class="forge-droplet d1"></div>
    <div class="forge-droplet d2"></div>
    <div class="forge-droplet d3"></div>
    <div class="forge-droplet d4"></div>

    <div class="social-forge-head">
      <h3 class="social-forge-title">Connect with TheyMakes</h3>
      <span class="social-forge-sub">Daily prompts, reels &amp; visual breakdowns</span>
    </div>

    <div class="social-handles-grid">
      <!-- Instagram (forms from bottom-left) -->
      <a class="social-handle-pill ig" href="https://instagram.com/theymakes.studio" target="_blank" rel="noopener noreferrer">
        <div class="social-pill-left">
          <div class="social-orb ig">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>
          </div>
          <div class="social-meta">
            <span class="social-platform">Instagram</span>
            <span class="social-id">@theymakes.studio</span>
          </div>
        </div>
        <span class="social-action-chip">→</span>
      </a>

      <!-- YouTube (forms from deep below) -->
      <a class="social-handle-pill yt" href="https://youtube.com/@TheyMakes" target="_blank" rel="noopener noreferrer">
        <div class="social-pill-left">
          <div class="social-orb yt">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3v6Z"/></svg>
          </div>
          <div class="social-meta">
            <span class="social-platform">YouTube</span>
            <span class="social-id">@TheyMakes</span>
          </div>
        </div>
        <span class="social-action-chip">→</span>
      </a>

      <!-- X (forms from bottom-right) -->
      <a class="social-handle-pill x" href="https://x.com/theymakes" target="_blank" rel="noopener noreferrer">
        <div class="social-pill-left">
          <div class="social-orb x">
            <svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
          </div>
          <div class="social-meta">
            <span class="social-platform">X</span>
            <span class="social-id">@theymakes</span>
          </div>
        </div>
        <span class="social-action-chip">→</span>
      </a>
    </div>
  </section>

  <!-- 7-Logo Fanned Arc Scroll Showcase -->
  <section class="logo-deck-showcase" id="logoDeckShowcase" aria-label="AI Logo Design Showcase">
    <div class="logo-deck-stage" id="logoDeckStage">
      <div class="logo-deck-glow"></div>
      <!-- 7 fanned logo cards populated by JS -->
    </div>

    <div class="logo-deck-copy">
      <div class="logo-deck-eyebrow">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
        Logo Archetypes
      </div>
      <h2 class="logo-deck-heading">Design the Best Logos <span class="gradient">Using AI</span></h2>
      <p class="logo-deck-sub">Explore 50+ iconic brand marks, geometric monograms, and vector logo prompts ready to generate in seconds.</p>
      <a class="logo-deck-cta" href="logos.html">
        <span>Explore Logo Library</span>
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
      </a>
    </div>
  </section>

  <!-- 5-Image Wave-to-Arch Scroll Showcase -->
  <section class="image-portal-showcase" id="imagePortalShowcase" aria-label="AI Image Directives Showcase">
    <div class="wave-gallery-grid" id="waveGalleryGrid">
      <!-- 5 curated image cards populated by JS -->
    </div>

    <div class="portal-copy">
      <div class="logo-deck-eyebrow">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/></svg>
        Image Archive
      </div>
      <h2 class="logo-deck-heading">Master Every <span class="gradient">Visual Style</span></h2>
      <p class="logo-deck-sub">From retro 1-bit dithering to hyper-detailed studio photography, unlock 244+ ready-to-generate image prompts.</p>
      <a class="portal-cta" href="images.html">
        <span>Explore Image Prompts</span>
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
      </a>
    </div>
  </section>
</main>

<footer class="footer" id="about">
  <div class="footer-brand">Crafted with <span class="heart">♥</span> by TheyMakes</div>
  <div class="socials"><span>◉</span><span>▶</span><span>◎</span><span>𝕏</span></div>
</footer>

{MODAL_HTML}

<script src="data.js"></script>
<script src="logo_data.js"></script>
<script>
{COMMON_PAGE_JS}

/* TheyMakes Home Engine (Curated Sample Directives) */
const allPrompts = (window.THEYMAKES_PROMPTS || (window.DESIGN_STYLES || []).map((p, idx) => ({{
  id: p.id || `prompt-${{idx + 1}}`,
  title: p.title || 'Untitled Prompt',
  description: p.description || '',
  category: p.category || 'General',
  image: p.thumbPath || p.imagePath || '',
  fullImage: p.imagePath || p.thumbPath || '',
  prompt: p.aiPrompt || p.prompt || ''
}})));

// Select ~18 diverse sample prompts for the home section
const step = Math.max(1, Math.floor(allPrompts.length / 18));
const samplePrompts = [];
for (let i = 0; i < allPrompts.length && samplePrompts.length < 18; i += step) {{
  samplePrompts.push(allPrompts[i]);
}}

let prompts = samplePrompts;
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"}}[c]));

function categoryClass(c) {{
  const map = {{
    Nature: "green",
    "Digital & UI": "blue",
    "Sci-Fi & Futurism": "blue",
    "Retro & Vintage": "green",
    "Modernism & Avant-Garde": "blue",
    "3D & Immersive": "blue",
    Cars: "blue",
    "Sci-Fi": "blue",
    Gaming: "blue"
  }};
  return map[c] || "";
}}

function renderCard(p) {{
  return `
    <article class="prompt-card" data-view="${{esc(p.id)}}">
      <div class="image-wrap">
        <img class="prompt-image" src="${{esc(p.image)}}" alt="${{esc(p.title)}}" loading="lazy" onerror="this.style.opacity='.18'">
      </div>
      <div class="card-content">
        <span class="category ${{categoryClass(p.category)}}">${{esc(p.category)}}</span>
        <h2>${{esc(p.title)}}</h2>
        <p class="description">${{esc(p.description)}}</p>
        <div class="card-actions">
          <button class="copy" data-copy="${{esc(p.id)}}" title="Copy image prompt"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>Copy</button>
          <button class="card-generate-btn" data-generate="${{esc(p.id)}}" title="Generate with AI"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>Generate</button>
          <button class="details" data-view="${{esc(p.id)}}" aria-label="View prompt details">→</button>
        </div>
      </div>
    </article>
  `;
}}

function render() {{
  const q = $("#search").value.toLowerCase().trim();
  const grid = $("#grid");

  if (q) {{
    // Search active: display filtered cards in responsive standard grid
    grid.className = "grid";
    const matches = allPrompts.filter(p => 
      [p.title, p.description, p.category, p.prompt].some(v => String(v || "").toLowerCase().includes(q))
    ).slice(0, 18);

    grid.innerHTML = matches.length ? matches.map(renderCard).join("") : `<div style="grid-column:1/-1;text-align:center;color:var(--muted);padding:60px 20px;font-size:14px">
      No sample prompts found matching "${{esc(q)}}". 
      <div style="margin-top:12px;"><a href="images.html?q=${{encodeURIComponent(q)}}" style="color:var(--violet); text-decoration:none;">Search entire 244-prompt archive →</a></div>
    </div>`;
  }} else {{
    // Home Default: 3 lines of 6 cards each, scrolling in alternating directions
    grid.className = "home-marquee-wrapper";

    const row1 = samplePrompts.slice(0, 6);
    const row2 = samplePrompts.slice(6, 12);
    const row3 = samplePrompts.slice(12, 18);

    const makeTrack = (cards, dirClass) => {{
      const html = cards.map(renderCard).join("");
      return `
        <div class="home-scroll-row">
          <div class="home-scroll-track ${{dirClass}}">
            ${{html}}
            ${{html}}
          </div>
        </div>
      `;
    }};

    grid.innerHTML = `
      ${{makeTrack(row1, "ltr")}}
      ${{makeTrack(row2, "rtl")}}
      ${{makeTrack(row3, "ltr-alt")}}
    `;
  }}
}}

async function copyPrompt(id, btn) {{
  const p = allPrompts.find(x => String(x.id) === String(id));
  if (!p) return;
  const text = p.prompt || "";
  let success = false;
  if (navigator.clipboard && window.isSecureContext) {{
    try {{ await navigator.clipboard.writeText(text); success = true; }} catch (e) {{ success = false; }}
  }}
  if (!success) {{
    try {{
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand("copy");
      document.body.removeChild(textarea);
      success = true;
    }} catch (e) {{ success = false; }}
  }}

  if (success) {{
    const origHtml = btn.innerHTML;
    btn.textContent = "Copied!";
    btn.classList.add("copied");
    setTimeout(() => {{
      btn.innerHTML = origHtml;
      btn.classList.remove("copied");
    }}, 1600);
  }} else {{
    btn.textContent = "Copy failed";
  }}
}}

function openModal(id) {{
  const pool = allPrompts;
  const p = pool.find(x => String(x.id) === String(id));
  if (!p) return;
  $("#modalCategory").textContent = p.category || "";
  $("#modalCategory").className = "category " + categoryClass(p.category);
  $("#modalTitle").textContent = p.title || "";
  const imgUrl = p.fullImage || p.image || "";
  $("#modalImage").src = imgUrl;
  $("#modalImage").alt = p.title || "";
  $("#modalDescription").textContent = p.description || "";
  $("#modalPrompt").textContent = p.prompt || "";
  $("#modalCopy").onclick = () => copyPrompt(id, $("#modalCopy"));
  const mGen = $("#modalGenerateBtn");
  if (mGen) {{
    mGen.onclick = () => {{
      if (typeof window.openGeneratorModal === "function") {{
        window.openGeneratorModal(p.prompt || "");
      }}
    }};
  }}

  const fsImg = $("#fullscreenImage");
  if (fsImg) fsImg.src = imgUrl;
  const fsTitle = $("#fullscreenTitle");
  if (fsTitle) fsTitle.textContent = p.title || "";

  // 5 Recommended Prompts
  const recs = getRecommendations(p, pool, 5);
  const recList = $("#modalRecommendedList");
  if (recList) {{
    recList.innerHTML = recs.map(r => `
      <div class="modal-rec-card" data-rec-id="${{esc(r.id)}}" title="View ${{esc(r.title)}}">
        <div class="modal-rec-img-wrap">
          <img src="${{esc(r.image || r.fullImage)}}" alt="${{esc(r.title)}}" loading="lazy" onerror="this.style.opacity='.2'">
        </div>
        <div class="modal-rec-info">
          <span class="category ${{categoryClass(r.category)}}" style="font-size:9px; padding:2px 7px;">${{esc(r.category)}}</span>
          <div class="modal-rec-title">${{esc(r.title)}}</div>
        </div>
      </div>
    `).join("");
  }}

  const box = document.querySelector("#modal .modal-box");
  if (box) box.scrollTop = 0;
  $("#modal").classList.add("open");
  document.body.style.overflow = "hidden";
}}

function getRecommendations(current, pool, count = 5) {{
  if (!current || !pool) return [];
  const sameCat = pool.filter(x => String(x.id) !== String(current.id) && String(x.category).toLowerCase() === String(current.category).toLowerCase());
  const results = [...sameCat];
  if (results.length < count) {{
    const others = pool.filter(x => String(x.id) !== String(current.id) && !results.some(r => String(r.id) === String(x.id)));
    results.push(...others);
  }}
  return results.slice(0, count);
}}

function closeModal() {{
  $("#modal").classList.remove("open");
  if (window.closeFullscreenModal) window.closeFullscreenModal();
  document.body.style.overflow = "";
}}

$("#grid").addEventListener("click", e => {{
  const g = e.target.closest("[data-generate]");
  if (g) {{
    e.stopPropagation();
    const pool = (typeof prompts !== "undefined" ? prompts : (typeof logoArchetypes !== "undefined" ? logoArchetypes : allPrompts));
    const p = pool.find(x => String(x.id) === String(g.dataset.generate));
    if (p && typeof window.openGeneratorModal === "function") {{
      window.openGeneratorModal(p.prompt || "");
    }}
    return;
  }}
  const c = e.target.closest("[data-copy]");
  if (c) {{
    e.stopPropagation();
    copyPrompt(c.dataset.copy, c);
    return;
  }}
  const v = e.target.closest("[data-view]");
  if (v) {{
    openModal(v.dataset.view);
  }}
}});

const recList = $("#modalRecommendedList");
if (recList) {{
  recList.addEventListener("click", e => {{
    const card = e.target.closest("[data-rec-id]");
    if (card) {{
      openModal(card.dataset.recId);
    }}
  }});
}}

$("#search").addEventListener("input", render);
$("#search").addEventListener("keydown", e => {{
  if (e.key === "Enter") {{
    const q = $("#search").value.trim();
    if (q) window.location.href = `images.html?q=${{encodeURIComponent(q)}}`;
  }}
}});

document.addEventListener("keydown", e => {{
  if (e.key === "Escape") closeModal();
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {{
    e.preventDefault();
    $("#search").focus();
  }}
}});

render();

// Multi-Directional Scroll-Scrubbed Bubblemorphic Formation + Smooth Inertia
(function() {{
  const section = document.getElementById("socialForgeSection");
  if (!section) return;

  let targetP = 0;
  let currentP = 0;
  let animRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutBack(x) {{
    const c1 = 1.15;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }}

  function computeTargetProgress() {{
    const rect = section.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    // Wide scroll travel (~68% of viewport height) so formation is super noticeable
    const startY = vh * 1.02;
    const endY = vh * 0.34;
    let raw = (startY - rect.top) / (startY - endY);

    // Only force complete if scrolled right to the very bottom of the page
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;

    targetP = clamp01(raw);
    if (!animRaf) animRaf = requestAnimationFrame(tick);
  }}

  function tick() {{
    const diff = targetP - currentP;
    if (Math.abs(diff) < 0.001) {{
      currentP = targetP;
      animRaf = null;
    }} else {{
      // Smooth liquid inertia
      currentP += diff * 0.12;
      animRaf = requestAnimationFrame(tick);
    }}

    // Staggered progress for Instagram (left), YouTube (center), X (right)
    const p1 = easeOutBack(clamp01(currentP / 0.82));
    const p2 = easeOutBack(clamp01((currentP - 0.08) / 0.84));
    const p3 = easeOutBack(clamp01((currentP - 0.16) / 0.84));

    section.style.setProperty("--p", currentP.toFixed(4));
    section.style.setProperty("--p1", p1.toFixed(4));
    section.style.setProperty("--p2", p2.toFixed(4));
    section.style.setProperty("--p3", p3.toFixed(4));

    if (currentP >= 0.92) {{
      section.classList.add("is-formed");
    }} else {{
      section.classList.remove("is-formed");
    }}
  }}

  window.addEventListener("scroll", computeTargetProgress, {{ passive: true }});
  window.addEventListener("resize", computeTargetProgress, {{ passive: true }});
  computeTargetProgress();

  // Individual 3D Magnetic Tilt + Specular Light per Separate Social Bubble
  section.querySelectorAll(".social-handle-pill").forEach((pill) => {{
    pill.addEventListener("mousemove", (e) => {{
      const rect = pill.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const nx = (x / rect.width) - 0.5;
      const ny = (y / rect.height) - 0.5;
      pill.style.setProperty("--hx", `${{Math.max(0, Math.min(100, (x / rect.width) * 100))}}%`);
      pill.style.setProperty("--hy", `${{Math.max(0, Math.min(100, (y / rect.height) * 100))}}%`);
      pill.style.setProperty("--hrx", `${{(-ny * 13).toFixed(2)}}deg`);
      pill.style.setProperty("--hry", `${{(nx * 15).toFixed(2)}}deg`);
      pill.style.setProperty("--htx", `${{(nx * 9).toFixed(1)}}px`);
      pill.style.setProperty("--hty", `${{(ny * 7).toFixed(1)}}px`);
    }});
    pill.addEventListener("mouseleave", () => {{
      pill.style.setProperty("--hx", "30%");
      pill.style.setProperty("--hy", "25%");
      pill.style.setProperty("--hrx", "0deg");
      pill.style.setProperty("--hry", "0deg");
      pill.style.setProperty("--htx", "0px");
      pill.style.setProperty("--hty", "0px");
    }});
  }});
}})();

// 7-Logo Fanned Arc Scroll Animation + Smooth Inertia
(function() {{
  const deckSection = document.getElementById("logoDeckShowcase");
  const stage = document.getElementById("logoDeckStage");
  if (!deckSection || !stage) return;

  const allLogos = Array.isArray(window.LOGO_TYPES) ? window.LOGO_TYPES : [];
  const targetTitles = [
    "Negative Space Logo",
    "Monoline Icon",
    "Continuous & Single-Line Logo",
    "Architectural & Spatial Facade Mark",
    "2.5D & Axonometric Logo",
    "Seal & Stamp Logo",
    "Gestalt & Optical Closure Logo"
  ];
  const picked = targetTitles
    .map(t => allLogos.find(l => (l.title || "").toLowerCase() === t.toLowerCase()))
    .filter(Boolean);
  const logos7 = picked.length === 7 ? picked : allLogos.slice(0, 7);

  const fanFX = [-330, -220, -110, 0, 110, 220, 330];
  const fanFY = [42, 20, 6, -12, 6, 20, 42];
  const fanFR = [-18, -12, -6, 0, 6, 12, 18];
  const fanFS = [0.18, 0.22, 0.26, 0.36, 0.26, 0.22, 0.18];
  const fanZ  = [1, 2, 3, 10, 3, 2, 1];
  const stackR = [-6, 4, -3, 0, 3, -4, 6];

  logos7.forEach((logo, idx) => {{
    const a = document.createElement("a");
    a.href = "logos.html";
    a.className = "logo-fan-card";
    a.style.zIndex = String(fanZ[idx]);
    a.style.setProperty("--fx", `${{fanFX[idx]}}px`);
    a.style.setProperty("--fy", `${{fanFY[idx]}}px`);
    a.style.setProperty("--fr", `${{fanFR[idx]}}deg`);
    a.style.setProperty("--fs", String(fanFS[idx]));
    a.style.setProperty("--sr", `${{stackR[idx]}}deg`);
    const imgSrc = logo.thumbPath || logo.imagePath || "";
    const title = logo.title || "Logo Archetype";
    a.innerHTML = `<img src="${{imgSrc}}" alt="${{title}}" loading="lazy" /><span class="logo-fan-label">${{title}}</span>`;
    stage.appendChild(a);
  }});

  let targetLP = 0;
  let currentLP = 0;
  let lpRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}

  function updateLogoTarget() {{
    const rect = deckSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.35;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetLP = clamp01(raw);
    if (!lpRaf) lpRaf = requestAnimationFrame(lpTick);
  }}

  function lpTick() {{
    const diff = targetLP - currentLP;
    if (Math.abs(diff) < 0.001) {{
      currentLP = targetLP;
      lpRaf = null;
    }} else {{
      currentLP += diff * 0.11;
      lpRaf = requestAnimationFrame(lpTick);
    }}
    deckSection.style.setProperty("--lp", currentLP.toFixed(4));
  }}

  window.addEventListener("scroll", updateLogoTarget, {{ passive: true }});
  window.addEventListener("resize", updateLogoTarget, {{ passive: true }});
  updateLogoTarget();
}})();

// 5-Image Clean Cascading Gallery Reveal
(function() {{
  const portalSection = document.getElementById("imagePortalShowcase");
  const grid = document.getElementById("waveGalleryGrid");
  if (!portalSection || !grid) return;

  const pool = typeof allPrompts !== "undefined" && Array.isArray(allPrompts) ? allPrompts : [];
  const pickIdx = [2, 9, 17, 25, 34];
  const picked = pickIdx.map(i => pool[i]).filter(Boolean);
  const imgs5 = picked.length === 5 ? picked : pool.slice(0, 5);

  const cardEls = [];
  imgs5.forEach((item) => {{
    const a = document.createElement("a");
    a.href = "images.html";
    a.className = "wave-img-card";
    const src = item.image || item.fullImage || "";
    const title = item.title || "Visual Style";
    const cat = item.category || "Style";
    a.innerHTML = `
      <img src="${{src}}" alt="${{title}}" loading="lazy" />
      <div class="wave-card-overlay">
        <span class="wave-card-cat">${{cat}}</span>
        <div class="wave-card-title">${{title}}</div>
      </div>
    `;
    grid.appendChild(a);
    cardEls.push(a);
  }});

  let targetIP = 0;
  let currentIP = 0;
  let ipRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutCubic(t) {{ return 1 - Math.pow(1 - t, 3); }}

  function updatePortalTarget() {{
    const rect = portalSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.36;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetIP = clamp01(raw);
    if (!ipRaf) ipRaf = requestAnimationFrame(ipTick);
  }}

  function ipTick() {{
    const diff = targetIP - currentIP;
    if (Math.abs(diff) < 0.001) {{
      currentIP = targetIP;
      ipRaf = null;
    }} else {{
      currentIP += diff * 0.11;
      ipRaf = requestAnimationFrame(ipTick);
    }}
    portalSection.style.setProperty("--ip", currentIP.toFixed(4));
    cardEls.forEach((el, idx) => {{
      const delay = idx * 0.08;
      const local = clamp01((currentIP - delay) / (1 - 0.32));
      el.style.setProperty("--cp", easeOutCubic(local).toFixed(4));
    }});
  }}

  window.addEventListener("scroll", updatePortalTarget, {{ passive: true }});
  window.addEventListener("resize", updatePortalTarget, {{ passive: true }});
  updatePortalTarget();
}})();
</script>
</body>
</html>
"""

# =========================================================================
# 2. IMAGES.HTML (DEDICATED IMAGES PAGE)
# =========================================================================
IMAGES_HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TheyMakes — Image Prompts Archive</title>
<link rel="icon" type="image/svg+xml" href="they-makes-profile-picture.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{HEAD_EARLY_SCRIPT}
<style>
{BASE_CSS}
</style>
</head>
<body>
<div class="page-glow"></div>
<header class="nav">
  <a class="brand" href="index.html">TheyMakes</a>
  <nav class="nav-links">
    <a href="index.html">Home</a>
    <a href="images.html" class="active">Images</a>
    <a href="logos.html">Logos</a>
    <a href="pricing.html">Pricing</a>
    <a href="about.html">About</a>
  </nav>
  <div class="nav-actions">
    {THEME_TOGGLE_HTML}
    <button class="nav-cta" onclick="document.querySelector('#archiveGrid').scrollIntoView({{behavior:'smooth'}})">Explore Prompts&nbsp; ↓</button>
  </div>
</header>

<section class="hero" style="padding: 38px 22px 14px;">
  <h1>TheyMakes<span class="glass-headline-row"><span class="glass-headline" title="Image Directives"><span class="gradient">Image Directives</span></span></span></h1>
  <p class="hero-copy">244 curated image-generation directives across 16 visual disciplines.</p>

  <!-- Sleek rounded search icon that smoothly extends into a search bar when clicked -->
  <div class="expand-search-wrap">
    <div class="expand-search-box" id="expandSearchBox">
      <button class="expand-search-btn" id="expandSearchBtn" aria-label="Open search bar" title="Search prompts">
        <span class="search-icon">⌕</span>
      </button>
      <input id="search" type="search" class="expand-search-input" placeholder="Search prompts..." aria-label="Search prompts">
    </div>
  </div>

  <!-- Tags in a continuous line moving from left to right -->
  <div class="tags-marquee-wrapper" title="Click any tag to filter (hover to pause)">
    <div class="tags-marquee-track" id="filters"></div>
  </div>
</section>

<main class="library" id="archiveGrid">
  <div class="grid" id="grid"></div>
</main>

<footer class="footer">
  <div class="footer-brand">Crafted with <span class="heart">♥</span> by TheyMakes</div>
  <div class="socials"><span>◉</span><span>▶</span><span>◎</span><span>𝕏</span></div>
</footer>

{MODAL_HTML}

<script src="data.js"></script>
<script>
{COMMON_PAGE_JS}

/* TheyMakes Images Archive Engine */
const prompts = (window.THEYMAKES_PROMPTS || (window.DESIGN_STYLES || []).map((p, idx) => ({{
  id: p.id || `prompt-${{idx + 1}}`,
  title: p.title || 'Untitled Prompt',
  description: p.description || '',
  category: p.category || 'General',
  image: p.thumbPath || p.imagePath || '',
  fullImage: p.imagePath || p.thumbPath || '',
  prompt: p.aiPrompt || p.prompt || ''
}})));

let active = "All";
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"}}[c]));

function categoryClass(c) {{
  const map = {{
    Nature: "green",
    "Digital & UI": "blue",
    "Sci-Fi & Futurism": "blue",
    "Retro & Vintage": "green",
    "Modernism & Avant-Garde": "blue",
    "3D & Immersive": "blue",
    Cars: "blue",
    "Sci-Fi": "blue",
    Gaming: "blue"
  }};
  return map[c] || "";
}}

function renderFilters() {{
  const cats = ["All", ...new Set(prompts.map(p => p.category).filter(Boolean))];
  const pills = cats.map(c => `<button class="filter ${{active === c ? "active" : ""}}" data-cat="${{esc(c)}}">${{esc(c === "All" ? "All Prompts" : c)}}</button>`).join("");
  // Duplicate for seamless infinite loop from left to right
  $("#filters").innerHTML = pills + pills;
}}

function render() {{
  const q = $("#search").value.toLowerCase().trim();
  const items = prompts.filter(p => 
    (active === "All" || p.category === active) &&
    (!q || [p.title, p.description, p.category, p.prompt].some(v => String(v || "").toLowerCase().includes(q)))
  );

  $("#grid").innerHTML = items.length ? items.map((p, i) => `
    <article class="prompt-card" data-view="${{esc(p.id)}}">
      <div class="image-wrap">
        <img class="prompt-image" src="${{esc(p.image)}}" alt="${{esc(p.title)}}" loading="lazy" onerror="this.style.opacity='.18'">
      </div>
      <div class="card-content">
        <span class="category ${{categoryClass(p.category)}}">${{esc(p.category)}}</span>
        <h2>${{esc(p.title)}}</h2>
        <p class="description">${{esc(p.description)}}</p>
        <div class="card-actions">
          <button class="copy" data-copy="${{esc(p.id)}}" title="Copy image prompt"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>Copy</button>
          <button class="card-generate-btn" data-generate="${{esc(p.id)}}" title="Generate with AI"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>Generate</button>
          <button class="details" data-view="${{esc(p.id)}}" aria-label="View prompt details">→</button>
        </div>
      </div>
    </article>
  `).join("") : `<div style="grid-column:1/-1;text-align:center;color:var(--muted);padding:60px 20px;font-size:14px">No prompts found matching your search.</div>`;
}}

async function copyPrompt(id, btn) {{
  const p = prompts.find(x => String(x.id) === String(id));
  if (!p) return;
  const text = p.prompt || "";
  let success = false;
  if (navigator.clipboard && window.isSecureContext) {{
    try {{ await navigator.clipboard.writeText(text); success = true; }} catch (e) {{ success = false; }}
  }}
  if (!success) {{
    try {{
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand("copy");
      document.body.removeChild(textarea);
      success = true;
    }} catch (e) {{ success = false; }}
  }}

  if (success) {{
    const origHtml = btn.innerHTML;
    btn.textContent = "Copied!";
    btn.classList.add("copied");
    setTimeout(() => {{
      btn.innerHTML = origHtml;
      btn.classList.remove("copied");
    }}, 1600);
  }} else {{
    btn.textContent = "Copy failed";
  }}
}}

function openModal(id) {{
  const pool = prompts;
  const p = pool.find(x => String(x.id) === String(id));
  if (!p) return;
  $("#modalCategory").textContent = p.category || "";
  $("#modalCategory").className = "category " + categoryClass(p.category);
  $("#modalTitle").textContent = p.title || "";
  const imgUrl = p.fullImage || p.image || "";
  $("#modalImage").src = imgUrl;
  $("#modalImage").alt = p.title || "";
  $("#modalDescription").textContent = p.description || "";
  $("#modalPrompt").textContent = p.prompt || "";
  $("#modalCopy").onclick = () => copyPrompt(id, $("#modalCopy"));
  const mGen = $("#modalGenerateBtn");
  if (mGen) {{
    mGen.onclick = () => {{
      if (typeof window.openGeneratorModal === "function") {{
        window.openGeneratorModal(p.prompt || "");
      }}
    }};
  }}

  const fsImg = $("#fullscreenImage");
  if (fsImg) fsImg.src = imgUrl;
  const fsTitle = $("#fullscreenTitle");
  if (fsTitle) fsTitle.textContent = p.title || "";

  // 5 Recommended Prompts
  const recs = getRecommendations(p, pool, 5);
  const recList = $("#modalRecommendedList");
  if (recList) {{
    recList.innerHTML = recs.map(r => `
      <div class="modal-rec-card" data-rec-id="${{esc(r.id)}}" title="View ${{esc(r.title)}}">
        <div class="modal-rec-img-wrap">
          <img src="${{esc(r.image || r.fullImage)}}" alt="${{esc(r.title)}}" loading="lazy" onerror="this.style.opacity='.2'">
        </div>
        <div class="modal-rec-info">
          <span class="category ${{categoryClass(r.category)}}" style="font-size:9px; padding:2px 7px;">${{esc(r.category)}}</span>
          <div class="modal-rec-title">${{esc(r.title)}}</div>
        </div>
      </div>
    `).join("");
  }}

  const box = document.querySelector("#modal .modal-box");
  if (box) box.scrollTop = 0;
  $("#modal").classList.add("open");
  document.body.style.overflow = "hidden";
}}

function getRecommendations(current, pool, count = 5) {{
  if (!current || !pool) return [];
  const sameCat = pool.filter(x => String(x.id) !== String(current.id) && String(x.category).toLowerCase() === String(current.category).toLowerCase());
  const results = [...sameCat];
  if (results.length < count) {{
    const others = pool.filter(x => String(x.id) !== String(current.id) && !results.some(r => String(r.id) === String(x.id)));
    results.push(...others);
  }}
  return results.slice(0, count);
}}

function closeModal() {{
  $("#modal").classList.remove("open");
  if (window.closeFullscreenModal) window.closeFullscreenModal();
  document.body.style.overflow = "";
}}

// Expandable search bar interactions
const searchBox = $("#expandSearchBox");
const searchBtn = $("#expandSearchBtn");
const searchInput = $("#search");

searchBtn.addEventListener("click", () => {{
  if (searchBox.classList.contains("expanded")) {{
    if (!searchInput.value.trim()) {{
      searchBox.classList.remove("expanded");
    }} else {{
      searchInput.focus();
    }}
  }} else {{
    searchBox.classList.add("expanded");
    setTimeout(() => searchInput.focus(), 150);
  }}
}});

document.addEventListener("click", (e) => {{
  if (!searchBox.contains(e.target) && !searchInput.value.trim()) {{
    searchBox.classList.remove("expanded");
  }}
}});

$("#filters").addEventListener("click", e => {{
  const b = e.target.closest("[data-cat]");
  if (!b) return;
  active = b.dataset.cat;
  renderFilters();
  render();
}});

$("#grid").addEventListener("click", e => {{
  const g = e.target.closest("[data-generate]");
  if (g) {{
    e.stopPropagation();
    const pool = (typeof prompts !== "undefined" ? prompts : (typeof logoArchetypes !== "undefined" ? logoArchetypes : allPrompts));
    const p = pool.find(x => String(x.id) === String(g.dataset.generate));
    if (p && typeof window.openGeneratorModal === "function") {{
      window.openGeneratorModal(p.prompt || "");
    }}
    return;
  }}
  const c = e.target.closest("[data-copy]");
  if (c) {{
    e.stopPropagation();
    copyPrompt(c.dataset.copy, c);
    return;
  }}
  const v = e.target.closest("[data-view]");
  if (v) {{
    openModal(v.dataset.view);
  }}
}});

const recList = $("#modalRecommendedList");
if (recList) {{
  recList.addEventListener("click", e => {{
    const card = e.target.closest("[data-rec-id]");
    if (card) {{
      openModal(card.dataset.recId);
    }}
  }});
}}

searchInput.addEventListener("input", render);

document.addEventListener("keydown", e => {{
  if (e.key === "Escape") {{
    closeModal();
    if (!searchInput.value.trim()) searchBox.classList.remove("expanded");
  }}
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {{
    e.preventDefault();
    searchBox.classList.add("expanded");
    setTimeout(() => searchInput.focus(), 120);
  }}
}});

// Read URL query parameter if present
const urlParams = new URLSearchParams(window.location.search);
const initialQuery = urlParams.get("q");
if (initialQuery) {{
  searchInput.value = initialQuery;
  searchBox.classList.add("expanded");
}}

renderFilters();
render();

// Multi-Directional Scroll-Scrubbed Bubblemorphic Formation + Smooth Inertia
(function() {{
  const section = document.getElementById("socialForgeSection");
  if (!section) return;

  let targetP = 0;
  let currentP = 0;
  let animRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutBack(x) {{
    const c1 = 1.15;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }}

  function computeTargetProgress() {{
    const rect = section.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    // Wide scroll travel (~68% of viewport height) so formation is super noticeable
    const startY = vh * 1.02;
    const endY = vh * 0.34;
    let raw = (startY - rect.top) / (startY - endY);

    // Only force complete if scrolled right to the very bottom of the page
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;

    targetP = clamp01(raw);
    if (!animRaf) animRaf = requestAnimationFrame(tick);
  }}

  function tick() {{
    const diff = targetP - currentP;
    if (Math.abs(diff) < 0.001) {{
      currentP = targetP;
      animRaf = null;
    }} else {{
      // Smooth liquid inertia
      currentP += diff * 0.12;
      animRaf = requestAnimationFrame(tick);
    }}

    // Staggered progress for Instagram (left), YouTube (center), X (right)
    const p1 = easeOutBack(clamp01(currentP / 0.82));
    const p2 = easeOutBack(clamp01((currentP - 0.08) / 0.84));
    const p3 = easeOutBack(clamp01((currentP - 0.16) / 0.84));

    section.style.setProperty("--p", currentP.toFixed(4));
    section.style.setProperty("--p1", p1.toFixed(4));
    section.style.setProperty("--p2", p2.toFixed(4));
    section.style.setProperty("--p3", p3.toFixed(4));

    if (currentP >= 0.92) {{
      section.classList.add("is-formed");
    }} else {{
      section.classList.remove("is-formed");
    }}
  }}

  window.addEventListener("scroll", computeTargetProgress, {{ passive: true }});
  window.addEventListener("resize", computeTargetProgress, {{ passive: true }});
  computeTargetProgress();

  // Individual 3D Magnetic Tilt + Specular Light per Separate Social Bubble
  section.querySelectorAll(".social-handle-pill").forEach((pill) => {{
    pill.addEventListener("mousemove", (e) => {{
      const rect = pill.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const nx = (x / rect.width) - 0.5;
      const ny = (y / rect.height) - 0.5;
      pill.style.setProperty("--hx", `${{Math.max(0, Math.min(100, (x / rect.width) * 100))}}%`);
      pill.style.setProperty("--hy", `${{Math.max(0, Math.min(100, (y / rect.height) * 100))}}%`);
      pill.style.setProperty("--hrx", `${{(-ny * 13).toFixed(2)}}deg`);
      pill.style.setProperty("--hry", `${{(nx * 15).toFixed(2)}}deg`);
      pill.style.setProperty("--htx", `${{(nx * 9).toFixed(1)}}px`);
      pill.style.setProperty("--hty", `${{(ny * 7).toFixed(1)}}px`);
    }});
    pill.addEventListener("mouseleave", () => {{
      pill.style.setProperty("--hx", "30%");
      pill.style.setProperty("--hy", "25%");
      pill.style.setProperty("--hrx", "0deg");
      pill.style.setProperty("--hry", "0deg");
      pill.style.setProperty("--htx", "0px");
      pill.style.setProperty("--hty", "0px");
    }});
  }});
}})();

// 7-Logo Fanned Arc Scroll Animation + Smooth Inertia
(function() {{
  const deckSection = document.getElementById("logoDeckShowcase");
  const stage = document.getElementById("logoDeckStage");
  if (!deckSection || !stage) return;

  const allLogos = Array.isArray(window.LOGO_TYPES) ? window.LOGO_TYPES : [];
  const targetTitles = [
    "Negative Space Logo",
    "Monoline Icon",
    "Continuous & Single-Line Logo",
    "Architectural & Spatial Facade Mark",
    "2.5D & Axonometric Logo",
    "Seal & Stamp Logo",
    "Gestalt & Optical Closure Logo"
  ];
  const picked = targetTitles
    .map(t => allLogos.find(l => (l.title || "").toLowerCase() === t.toLowerCase()))
    .filter(Boolean);
  const logos7 = picked.length === 7 ? picked : allLogos.slice(0, 7);

  const fanFX = [-330, -220, -110, 0, 110, 220, 330];
  const fanFY = [42, 20, 6, -12, 6, 20, 42];
  const fanFR = [-18, -12, -6, 0, 6, 12, 18];
  const fanFS = [0.18, 0.22, 0.26, 0.36, 0.26, 0.22, 0.18];
  const fanZ  = [1, 2, 3, 10, 3, 2, 1];
  const stackR = [-6, 4, -3, 0, 3, -4, 6];

  logos7.forEach((logo, idx) => {{
    const a = document.createElement("a");
    a.href = "logos.html";
    a.className = "logo-fan-card";
    a.style.zIndex = String(fanZ[idx]);
    a.style.setProperty("--fx", `${{fanFX[idx]}}px`);
    a.style.setProperty("--fy", `${{fanFY[idx]}}px`);
    a.style.setProperty("--fr", `${{fanFR[idx]}}deg`);
    a.style.setProperty("--fs", String(fanFS[idx]));
    a.style.setProperty("--sr", `${{stackR[idx]}}deg`);
    const imgSrc = logo.thumbPath || logo.imagePath || "";
    const title = logo.title || "Logo Archetype";
    a.innerHTML = `<img src="${{imgSrc}}" alt="${{title}}" loading="lazy" /><span class="logo-fan-label">${{title}}</span>`;
    stage.appendChild(a);
  }});

  let targetLP = 0;
  let currentLP = 0;
  let lpRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}

  function updateLogoTarget() {{
    const rect = deckSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.35;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetLP = clamp01(raw);
    if (!lpRaf) lpRaf = requestAnimationFrame(lpTick);
  }}

  function lpTick() {{
    const diff = targetLP - currentLP;
    if (Math.abs(diff) < 0.001) {{
      currentLP = targetLP;
      lpRaf = null;
    }} else {{
      currentLP += diff * 0.11;
      lpRaf = requestAnimationFrame(lpTick);
    }}
    deckSection.style.setProperty("--lp", currentLP.toFixed(4));
  }}

  window.addEventListener("scroll", updateLogoTarget, {{ passive: true }});
  window.addEventListener("resize", updateLogoTarget, {{ passive: true }});
  updateLogoTarget();
}})();

// 5-Image Clean Cascading Gallery Reveal
(function() {{
  const portalSection = document.getElementById("imagePortalShowcase");
  const grid = document.getElementById("waveGalleryGrid");
  if (!portalSection || !grid) return;

  const pool = typeof allPrompts !== "undefined" && Array.isArray(allPrompts) ? allPrompts : [];
  const pickIdx = [2, 9, 17, 25, 34];
  const picked = pickIdx.map(i => pool[i]).filter(Boolean);
  const imgs5 = picked.length === 5 ? picked : pool.slice(0, 5);

  const cardEls = [];
  imgs5.forEach((item) => {{
    const a = document.createElement("a");
    a.href = "images.html";
    a.className = "wave-img-card";
    const src = item.image || item.fullImage || "";
    const title = item.title || "Visual Style";
    const cat = item.category || "Style";
    a.innerHTML = `
      <img src="${{src}}" alt="${{title}}" loading="lazy" />
      <div class="wave-card-overlay">
        <span class="wave-card-cat">${{cat}}</span>
        <div class="wave-card-title">${{title}}</div>
      </div>
    `;
    grid.appendChild(a);
    cardEls.push(a);
  }});

  let targetIP = 0;
  let currentIP = 0;
  let ipRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutCubic(t) {{ return 1 - Math.pow(1 - t, 3); }}

  function updatePortalTarget() {{
    const rect = portalSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.36;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetIP = clamp01(raw);
    if (!ipRaf) ipRaf = requestAnimationFrame(ipTick);
  }}

  function ipTick() {{
    const diff = targetIP - currentIP;
    if (Math.abs(diff) < 0.001) {{
      currentIP = targetIP;
      ipRaf = null;
    }} else {{
      currentIP += diff * 0.11;
      ipRaf = requestAnimationFrame(ipTick);
    }}
    portalSection.style.setProperty("--ip", currentIP.toFixed(4));
    cardEls.forEach((el, idx) => {{
      const delay = idx * 0.08;
      const local = clamp01((currentIP - delay) / (1 - 0.32));
      el.style.setProperty("--cp", easeOutCubic(local).toFixed(4));
    }});
  }}

  window.addEventListener("scroll", updatePortalTarget, {{ passive: true }});
  window.addEventListener("resize", updatePortalTarget, {{ passive: true }});
  updatePortalTarget();
}})();
</script>
</body>
</html>
"""

# =========================================================================
# 3. LOGOS.HTML (Logo Archetypes)
# =========================================================================
LOGOS_HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TheyMakes — Logo Archetypes</title>
<link rel="icon" type="image/svg+xml" href="they-makes-profile-picture.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{HEAD_EARLY_SCRIPT}
<style>
{BASE_CSS}
</style>
</head>
<body>
<div class="page-glow"></div>
<header class="nav">
  <a class="brand" href="index.html">TheyMakes</a>
  <nav class="nav-links">
    <a href="index.html">Home</a>
    <a href="images.html">Images</a>
    <a href="logos.html" class="active">Logos</a>
    <a href="pricing.html">Pricing</a>
    <a href="about.html">About</a>
  </nav>
  <div class="nav-actions">
    {THEME_TOGGLE_HTML}
    <!-- Renamed to 'Explore Prompts' as requested -->
    <button class="nav-cta" onclick="document.querySelector('#logosGrid').scrollIntoView({{behavior:'smooth'}})">Explore Prompts&nbsp; ↓</button>
  </div>
</header>

<section class="hero" style="padding: 38px 22px 14px;">
  <h1>TheyMakes<span class="glass-headline-row"><span class="glass-headline" title="Logo Archetypes"><span class="gradient">Logo Archetypes</span></span></span></h1>
  <p class="hero-copy" style="margin: 10px 0 16px;">50 structural brand directives and vector marks.</p>

  <!-- Expandable search button matching image section -->
  <div class="expand-search-wrap">
    <div class="expand-search-box" id="expandSearchBox">
      <button class="expand-search-btn" id="expandSearchBtn" aria-label="Open search bar" title="Search logo archetypes">
        <span class="search-icon">⌕</span>
      </button>
      <input id="search" type="search" class="expand-search-input" placeholder="Search logo archetypes..." aria-label="Search logo archetypes">
    </div>
  </div>

  <!-- Tags in a continuous line moving from left to right -->
  <div class="tags-marquee-wrapper" title="Click any tag to filter (hover to pause)">
    <div class="tags-marquee-track" id="filters"></div>
  </div>
</section>

<main class="library" id="logosGrid">
  <div class="grid" id="grid"></div>
</main>

<footer class="footer">
  <div class="footer-brand">Crafted with <span class="heart">♥</span> by TheyMakes</div>
  <div class="socials"><span>◉</span><span>▶</span><span>◎</span><span>𝕏</span></div>
</footer>

{MODAL_HTML}

<script src="logo_data.js"></script>
<script>
{COMMON_PAGE_JS}

/* TheyMakes Logo Archetypes Engine */
const logos = (window.LOGO_TYPES || []).map((p, idx) => ({{
  id: p.id || `logo-${{idx + 1}}`,
  title: p.title || 'Untitled Logo',
  description: p.description || '',
  category: p.category || 'Core Logo Structures',
  image: p.thumbPath || p.imagePath || '',
  fullImage: p.imagePath || p.thumbPath || '',
  prompt: p.aiPrompt || p.prompt || ''
}}));

let active = "All";
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"}}[c]));

function categoryClass(c) {{
  const map = {{
    "Modern, Digital & Adaptive": "blue",
    "Structural & Optical Construction": "blue",
    "Core Logo Structures": "green",
    "Typographic & Letter-Structure": "green",
    "Niche & Physical Structures": "blue",
    "Enclosure, Badge & Heraldic": ""
  }};
  return map[c] || "";
}}

function renderFilters() {{
  const cats = ["All", ...new Set(logos.map(p => p.category).filter(Boolean))];
  const pills = cats.map(c => `<button class="filter ${{active === c ? "active" : ""}}" data-cat="${{esc(c)}}">${{esc(c === "All" ? "All Archetypes" : c)}}</button>`).join("");
  // Duplicate 4 times to fill track and loop infinitely from left to right
  $("#filters").innerHTML = pills + pills + pills + pills;
}}

function render() {{
  const q = $("#search") ? $("#search").value.toLowerCase().trim() : "";
  const items = logos.filter(p => 
    (active === "All" || p.category === active) &&
    (!q || [p.title, p.description, p.category, p.prompt].some(v => String(v || "").toLowerCase().includes(q)))
  );

  $("#grid").innerHTML = items.length ? items.map((p, i) => `
    <article class="prompt-card" data-view="${{esc(p.id)}}">
      <div class="image-wrap">
        <img class="prompt-image" src="${{esc(p.image)}}" alt="${{esc(p.title)}}" loading="lazy" onerror="this.style.opacity='.18'">
      </div>
      <div class="card-content">
        <span class="category ${{categoryClass(p.category)}}">${{esc(p.category)}}</span>
        <h2>${{esc(p.title)}}</h2>
        <p class="description">${{esc(p.description)}}</p>
        <div class="card-actions">
          <button class="copy" data-copy="${{esc(p.id)}}" title="Copy logo prompt"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>Copy</button>
          <button class="card-generate-btn" data-generate="${{esc(p.id)}}" title="Generate with AI"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>Generate</button>
          <button class="details" data-view="${{esc(p.id)}}" aria-label="View logo details">→</button>
        </div>
      </div>
    </article>
  `).join("") : `<div style="grid-column:1/-1;text-align:center;color:var(--muted);padding:60px 20px;font-size:14px">No logo archetypes found.</div>`;
}}

async function copyPrompt(id, btn) {{
  const p = logos.find(x => String(x.id) === String(id));
  if (!p) return;
  const text = p.prompt || "";
  let success = false;
  if (navigator.clipboard && window.isSecureContext) {{
    try {{ await navigator.clipboard.writeText(text); success = true; }} catch (e) {{ success = false; }}
  }}
  if (!success) {{
    try {{
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand("copy");
      document.body.removeChild(textarea);
      success = true;
    }} catch (e) {{ success = false; }}
  }}

  if (success) {{
    const origHtml = btn.innerHTML;
    btn.textContent = "Copied!";
    btn.classList.add("copied");
    setTimeout(() => {{
      btn.innerHTML = origHtml;
      btn.classList.remove("copied");
    }}, 1600);
  }} else {{
    btn.textContent = "Copy failed";
  }}
}}

function openModal(id) {{
  const pool = logos;
  const p = pool.find(x => String(x.id) === String(id));
  if (!p) return;
  $("#modalCategory").textContent = p.category || "";
  $("#modalCategory").className = "category " + categoryClass(p.category);
  $("#modalTitle").textContent = p.title || "";
  const imgUrl = p.fullImage || p.image || "";
  $("#modalImage").src = imgUrl;
  $("#modalImage").alt = p.title || "";
  $("#modalDescription").textContent = p.description || "";
  $("#modalPrompt").textContent = p.prompt || "";
  $("#modalCopy").onclick = () => copyPrompt(id, $("#modalCopy"));
  const mGen = $("#modalGenerateBtn");
  if (mGen) {{
    mGen.onclick = () => {{
      if (typeof window.openGeneratorModal === "function") {{
        window.openGeneratorModal(p.prompt || "");
      }}
    }};
  }}

  const fsImg = $("#fullscreenImage");
  if (fsImg) fsImg.src = imgUrl;
  const fsTitle = $("#fullscreenTitle");
  if (fsTitle) fsTitle.textContent = p.title || "";

  // 5 Recommended Prompts
  const recs = getRecommendations(p, pool, 5);
  const recList = $("#modalRecommendedList");
  if (recList) {{
    recList.innerHTML = recs.map(r => `
      <div class="modal-rec-card" data-rec-id="${{esc(r.id)}}" title="View ${{esc(r.title)}}">
        <div class="modal-rec-img-wrap">
          <img src="${{esc(r.image || r.fullImage)}}" alt="${{esc(r.title)}}" loading="lazy" onerror="this.style.opacity='.2'">
        </div>
        <div class="modal-rec-info">
          <span class="category ${{categoryClass(r.category)}}" style="font-size:9px; padding:2px 7px;">${{esc(r.category)}}</span>
          <div class="modal-rec-title">${{esc(r.title)}}</div>
        </div>
      </div>
    `).join("");
  }}

  const box = document.querySelector("#modal .modal-box");
  if (box) box.scrollTop = 0;
  $("#modal").classList.add("open");
  document.body.style.overflow = "hidden";
}}

function getRecommendations(current, pool, count = 5) {{
  if (!current || !pool) return [];
  const sameCat = pool.filter(x => String(x.id) !== String(current.id) && String(x.category).toLowerCase() === String(current.category).toLowerCase());
  const results = [...sameCat];
  if (results.length < count) {{
    const others = pool.filter(x => String(x.id) !== String(current.id) && !results.some(r => String(r.id) === String(x.id)));
    results.push(...others);
  }}
  return results.slice(0, count);
}}

function closeModal() {{
  $("#modal").classList.remove("open");
  if (window.closeFullscreenModal) window.closeFullscreenModal();
  document.body.style.overflow = "";
}}

// Expandable search bar interactions matching images page
const searchBox = $("#expandSearchBox");
const searchBtn = $("#expandSearchBtn");
const searchInput = $("#search");

searchBtn.addEventListener("click", () => {{
  if (searchBox.classList.contains("expanded")) {{
    if (!searchInput.value.trim()) {{
      searchBox.classList.remove("expanded");
    }} else {{
      searchInput.focus();
    }}
  }} else {{
    searchBox.classList.add("expanded");
    setTimeout(() => searchInput.focus(), 150);
  }}
}});

document.addEventListener("click", (e) => {{
  if (!searchBox.contains(e.target) && !searchInput.value.trim()) {{
    searchBox.classList.remove("expanded");
  }}
}});

searchInput.addEventListener("input", render);

document.addEventListener("keydown", e => {{
  if (e.key === "Escape") {{
    closeModal();
    if (!searchInput.value.trim()) searchBox.classList.remove("expanded");
  }}
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {{
    e.preventDefault();
    searchBox.classList.add("expanded");
    setTimeout(() => searchInput.focus(), 120);
  }}
}});

$("#filters").addEventListener("click", e => {{
  const b = e.target.closest("[data-cat]");
  if (!b) return;
  active = b.dataset.cat;
  renderFilters();
  render();
}});

$("#grid").addEventListener("click", e => {{
  const g = e.target.closest("[data-generate]");
  if (g) {{
    e.stopPropagation();
    const pool = (typeof prompts !== "undefined" ? prompts : (typeof logoArchetypes !== "undefined" ? logoArchetypes : allPrompts));
    const p = pool.find(x => String(x.id) === String(g.dataset.generate));
    if (p && typeof window.openGeneratorModal === "function") {{
      window.openGeneratorModal(p.prompt || "");
    }}
    return;
  }}
  const c = e.target.closest("[data-copy]");
  if (c) {{
    e.stopPropagation();
    copyPrompt(c.dataset.copy, c);
    return;
  }}
  const v = e.target.closest("[data-view]");
  if (v) {{
    openModal(v.dataset.view);
  }}
}});

const recList = $("#modalRecommendedList");
if (recList) {{
  recList.addEventListener("click", e => {{
    const card = e.target.closest("[data-rec-id]");
    if (card) {{
      openModal(card.dataset.recId);
    }}
  }});
}}

renderFilters();
render();

// Multi-Directional Scroll-Scrubbed Bubblemorphic Formation + Smooth Inertia
(function() {{
  const section = document.getElementById("socialForgeSection");
  if (!section) return;

  let targetP = 0;
  let currentP = 0;
  let animRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutBack(x) {{
    const c1 = 1.15;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
  }}

  function computeTargetProgress() {{
    const rect = section.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    // Wide scroll travel (~68% of viewport height) so formation is super noticeable
    const startY = vh * 1.02;
    const endY = vh * 0.34;
    let raw = (startY - rect.top) / (startY - endY);

    // Only force complete if scrolled right to the very bottom of the page
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;

    targetP = clamp01(raw);
    if (!animRaf) animRaf = requestAnimationFrame(tick);
  }}

  function tick() {{
    const diff = targetP - currentP;
    if (Math.abs(diff) < 0.001) {{
      currentP = targetP;
      animRaf = null;
    }} else {{
      // Smooth liquid inertia
      currentP += diff * 0.12;
      animRaf = requestAnimationFrame(tick);
    }}

    // Staggered progress for Instagram (left), YouTube (center), X (right)
    const p1 = easeOutBack(clamp01(currentP / 0.82));
    const p2 = easeOutBack(clamp01((currentP - 0.08) / 0.84));
    const p3 = easeOutBack(clamp01((currentP - 0.16) / 0.84));

    section.style.setProperty("--p", currentP.toFixed(4));
    section.style.setProperty("--p1", p1.toFixed(4));
    section.style.setProperty("--p2", p2.toFixed(4));
    section.style.setProperty("--p3", p3.toFixed(4));

    if (currentP >= 0.92) {{
      section.classList.add("is-formed");
    }} else {{
      section.classList.remove("is-formed");
    }}
  }}

  window.addEventListener("scroll", computeTargetProgress, {{ passive: true }});
  window.addEventListener("resize", computeTargetProgress, {{ passive: true }});
  computeTargetProgress();

  // Individual 3D Magnetic Tilt + Specular Light per Separate Social Bubble
  section.querySelectorAll(".social-handle-pill").forEach((pill) => {{
    pill.addEventListener("mousemove", (e) => {{
      const rect = pill.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const nx = (x / rect.width) - 0.5;
      const ny = (y / rect.height) - 0.5;
      pill.style.setProperty("--hx", `${{Math.max(0, Math.min(100, (x / rect.width) * 100))}}%`);
      pill.style.setProperty("--hy", `${{Math.max(0, Math.min(100, (y / rect.height) * 100))}}%`);
      pill.style.setProperty("--hrx", `${{(-ny * 13).toFixed(2)}}deg`);
      pill.style.setProperty("--hry", `${{(nx * 15).toFixed(2)}}deg`);
      pill.style.setProperty("--htx", `${{(nx * 9).toFixed(1)}}px`);
      pill.style.setProperty("--hty", `${{(ny * 7).toFixed(1)}}px`);
    }});
    pill.addEventListener("mouseleave", () => {{
      pill.style.setProperty("--hx", "30%");
      pill.style.setProperty("--hy", "25%");
      pill.style.setProperty("--hrx", "0deg");
      pill.style.setProperty("--hry", "0deg");
      pill.style.setProperty("--htx", "0px");
      pill.style.setProperty("--hty", "0px");
    }});
  }});
}})();

// 7-Logo Fanned Arc Scroll Animation + Smooth Inertia
(function() {{
  const deckSection = document.getElementById("logoDeckShowcase");
  const stage = document.getElementById("logoDeckStage");
  if (!deckSection || !stage) return;

  const allLogos = Array.isArray(window.LOGO_TYPES) ? window.LOGO_TYPES : [];
  const targetTitles = [
    "Negative Space Logo",
    "Monoline Icon",
    "Continuous & Single-Line Logo",
    "Architectural & Spatial Facade Mark",
    "2.5D & Axonometric Logo",
    "Seal & Stamp Logo",
    "Gestalt & Optical Closure Logo"
  ];
  const picked = targetTitles
    .map(t => allLogos.find(l => (l.title || "").toLowerCase() === t.toLowerCase()))
    .filter(Boolean);
  const logos7 = picked.length === 7 ? picked : allLogos.slice(0, 7);

  const fanFX = [-330, -220, -110, 0, 110, 220, 330];
  const fanFY = [42, 20, 6, -12, 6, 20, 42];
  const fanFR = [-18, -12, -6, 0, 6, 12, 18];
  const fanFS = [0.18, 0.22, 0.26, 0.36, 0.26, 0.22, 0.18];
  const fanZ  = [1, 2, 3, 10, 3, 2, 1];
  const stackR = [-6, 4, -3, 0, 3, -4, 6];

  logos7.forEach((logo, idx) => {{
    const a = document.createElement("a");
    a.href = "logos.html";
    a.className = "logo-fan-card";
    a.style.zIndex = String(fanZ[idx]);
    a.style.setProperty("--fx", `${{fanFX[idx]}}px`);
    a.style.setProperty("--fy", `${{fanFY[idx]}}px`);
    a.style.setProperty("--fr", `${{fanFR[idx]}}deg`);
    a.style.setProperty("--fs", String(fanFS[idx]));
    a.style.setProperty("--sr", `${{stackR[idx]}}deg`);
    const imgSrc = logo.thumbPath || logo.imagePath || "";
    const title = logo.title || "Logo Archetype";
    a.innerHTML = `<img src="${{imgSrc}}" alt="${{title}}" loading="lazy" /><span class="logo-fan-label">${{title}}</span>`;
    stage.appendChild(a);
  }});

  let targetLP = 0;
  let currentLP = 0;
  let lpRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}

  function updateLogoTarget() {{
    const rect = deckSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.35;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetLP = clamp01(raw);
    if (!lpRaf) lpRaf = requestAnimationFrame(lpTick);
  }}

  function lpTick() {{
    const diff = targetLP - currentLP;
    if (Math.abs(diff) < 0.001) {{
      currentLP = targetLP;
      lpRaf = null;
    }} else {{
      currentLP += diff * 0.11;
      lpRaf = requestAnimationFrame(lpTick);
    }}
    deckSection.style.setProperty("--lp", currentLP.toFixed(4));
  }}

  window.addEventListener("scroll", updateLogoTarget, {{ passive: true }});
  window.addEventListener("resize", updateLogoTarget, {{ passive: true }});
  updateLogoTarget();
}})();

// 5-Image Clean Cascading Gallery Reveal
(function() {{
  const portalSection = document.getElementById("imagePortalShowcase");
  const grid = document.getElementById("waveGalleryGrid");
  if (!portalSection || !grid) return;

  const pool = typeof allPrompts !== "undefined" && Array.isArray(allPrompts) ? allPrompts : [];
  const pickIdx = [2, 9, 17, 25, 34];
  const picked = pickIdx.map(i => pool[i]).filter(Boolean);
  const imgs5 = picked.length === 5 ? picked : pool.slice(0, 5);

  const cardEls = [];
  imgs5.forEach((item) => {{
    const a = document.createElement("a");
    a.href = "images.html";
    a.className = "wave-img-card";
    const src = item.image || item.fullImage || "";
    const title = item.title || "Visual Style";
    const cat = item.category || "Style";
    a.innerHTML = `
      <img src="${{src}}" alt="${{title}}" loading="lazy" />
      <div class="wave-card-overlay">
        <span class="wave-card-cat">${{cat}}</span>
        <div class="wave-card-title">${{title}}</div>
      </div>
    `;
    grid.appendChild(a);
    cardEls.push(a);
  }});

  let targetIP = 0;
  let currentIP = 0;
  let ipRaf = null;

  function clamp01(v) {{ return Math.max(0, Math.min(1, v)); }}
  function easeOutCubic(t) {{ return 1 - Math.pow(1 - t, 3); }}

  function updatePortalTarget() {{
    const rect = portalSection.getBoundingClientRect();
    const vh = window.innerHeight || 800;
    const startY = vh * 1.02;
    const endY = vh * 0.36;
    let raw = (startY - rect.top) / (startY - endY);
    const atBottom = (window.scrollY + vh) >= (document.documentElement.scrollHeight - 4);
    if (atBottom) raw = 1;
    targetIP = clamp01(raw);
    if (!ipRaf) ipRaf = requestAnimationFrame(ipTick);
  }}

  function ipTick() {{
    const diff = targetIP - currentIP;
    if (Math.abs(diff) < 0.001) {{
      currentIP = targetIP;
      ipRaf = null;
    }} else {{
      currentIP += diff * 0.11;
      ipRaf = requestAnimationFrame(ipTick);
    }}
    portalSection.style.setProperty("--ip", currentIP.toFixed(4));
    cardEls.forEach((el, idx) => {{
      const delay = idx * 0.08;
      const local = clamp01((currentIP - delay) / (1 - 0.32));
      el.style.setProperty("--cp", easeOutCubic(local).toFixed(4));
    }});
  }}

  window.addEventListener("scroll", updatePortalTarget, {{ passive: true }});
  window.addEventListener("resize", updatePortalTarget, {{ passive: true }});
  updatePortalTarget();
}})();
</script>
</body>
</html>
"""

# =========================================================================
# 4. ABOUT.HTML
# =========================================================================
ABOUT_HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TheyMakes — About</title>
<link rel="icon" type="image/svg+xml" href="they-makes-profile-picture.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{HEAD_EARLY_SCRIPT}
<style>
{BASE_CSS}
.blank-content{{min-height:50vh;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:13px;letter-spacing:-.2px}}
</style>
</head>
<body>
<div class="page-glow"></div>
<header class="nav">
  <a class="brand" href="index.html">TheyMakes</a>
  <nav class="nav-links">
    <a href="index.html">Home</a>
    <a href="images.html">Images</a>
    <a href="logos.html">Logos</a>
    <a href="pricing.html">Pricing</a>
    <a href="about.html" class="active">About</a>
  </nav>
  <div class="nav-actions">
    {THEME_TOGGLE_HTML}
    <a class="nav-cta" href="images.html">Explore Prompts&nbsp; →</a>
  </div>
</header>

<section class="hero" style="padding: 55px 22px 35px;">
  <h1>TheyMakes<span class="glass-headline-row"><span class="glass-headline" title="Creative Studio"><span class="gradient">Creative Studio</span></span></span></h1>
  <p class="hero-copy">Discover carefully crafted prompts for AI image generation.</p>
</section>

<main class="blank-content">
  <!-- Blank as requested -->
</main>

<footer class="footer">
  <div class="footer-brand">Crafted with <span class="heart">♥</span> by TheyMakes</div>
  <div class="socials"><span>◉</span><span>▶</span><span>◎</span><span>𝕏</span></div>
</footer>
<script>
{COMMON_PAGE_JS}
</script>
</body>
</html>
"""

# Write all pages
files_map = {
    'index.html': INDEX_HTML,
    'images.html': IMAGES_HTML,
    'prompts.html': IMAGES_HTML,
    'styles.html': IMAGES_HTML,
    'logos.html': LOGOS_HTML,
    'about.html': ABOUT_HTML,
}

for filename, content in files_map.items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    # Also sync to design picker folder
    dest_path = os.path.join(r'design pikcer -20261114T055104Z-1-001\design pikcer\design picker', filename)
    if os.path.exists(os.path.dirname(dest_path)):
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(content)
    print(f"Generated and synced: {filename}")

print("PERFECT GLASSMORPHISM HOVER & TAB SWITCH TRANSITIONS APPLIED!")
