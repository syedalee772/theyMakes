# THEY MAKES // Design Style & AI Direction Studio
> **DESIGN • DEVELOP • DELIVER** — An agency-grade, interactive design movement encyclopedia & generative AI direction laboratory showcasing **244 iconic design aesthetics**.

---

## ⚡ What's New

### 1. 🖼️ Pristine WebP Conversion (78.3% File Size Reduction with Zero Visual Compromise)
- **High-Fidelity WebP Encoding**: All 244 high-resolution master images and thumbnails converted to modern WebP using `quality=95` with `method=6` compression.
- **Dramatically Lighter Footprint**: Total asset directory size slashed from **778.7 MB down to 169.2 MB** (saving over **609 MB**), accelerating page load and rendering performance across all devices.
- **Zero Quality Loss**: Pixel-for-pixel fidelity, crystal-clear line art, rich tonal gradients, and full color accuracy preserved without visible artifacts.

### 2. 📚 244 Curated Design Movements (56 New Movements Integrated)
- Expanded from 188 to **244 verified design aesthetics** across 16 primary disciplines:
  - **Retro & Vintage** (40 movements)
  - **Counterculture & Raw** (31 movements)
  - **Modernism & Avant-Garde** (30 movements)
  - **Digital & UI** (29 movements)
  - **Illustration & 3D** (28 movements)
  - **Art History & Classic** (26 movements)
  - **Sci-Fi & Futurism** (14 movements)
  - **Craft & Materiality** (10 movements)
  - **Fine Art & Tradition** (7 movements)
  - **Fashion & Lifestyle** (6 movements)
  - **Architecture & Interior** (5 movements)
  - **3D & Immersive** (5 movements)
  - **Pop & Playful** (4 movements)
  - **Abstract & Modern** (3 movements)
  - **Print & Editorial** (3 movements)
  - **Minimalism & Clean** (3 movements)
- Every style includes high-resolution artwork, responsive thumbnails, 3-stop dominant color extraction, and tailored AI prompt directives.

### 3. 🏢 Brand Identity: THEY MAKES
- Official agency branding inspired by **[@theymakes](https://www.instagram.com/theymakes)** (`DESIGN • DEVELOP • DELIVER`).
- Embedded SVG mark (`they-makes-profile-picture.svg`) with signature vermilion red dot accent (`#D9381E`), deep onyx background (`#111111`), and crisp typography.

### 4. 🔬 Studio Features & Resilient Layout
- **Rock-Solid Grid Layout**: Rigid item min-heights (`134px`) prevent flex card squishing or 4px row collapse across all screen aspect ratios.
- **✨ AI Prompt Lab (Customizer Studio)**:
  - Custom subject & scene input with 🎲 Surprise Concept generator.
  - Model engine presets: **Midjourney v6**, **DALL-E 3**, **Flux 1.1 Pro**, **Stable Diffusion 3.5**, and **Gemini Imagen 3**.
  - Target aspect ratio chips (`16:9`, `1:1`, `4:5`, `9:16`, `21:9`).
  - Creative visual modifier toggles (*Volumetric Lighting*, *35mm Film Grain*, *Octane 3D*, *Chiaroscuro*, *Macro Detail*, *Minimalist High-Key*, *Studio Lighting*).
  - Real-time generated prompt output with one-click copy (Press <kbd>P</kbd>).
- **⇄ Dual-Style Split Compare Mode**:
  - Compare any two movements side-by-side with split-screen dual viewports (Press <kbd>X</kbd>).
- **📐 Aspect Ratio & Social Framing Masks**:
  - Cycle framing masks: `Fit (Free)`, `1:1 (Square / Feed)`, `4:5 (Instagram Portrait)`, `9:16 (Stories / Reels)`, and `16:9 (Cinema / Banner)`.
- **🎨 Interactive Palette Lab & Ambient Aura**:
  - Click any color swatch to copy its exact HEX code and set it as the dynamic ambient halo.
- **⌨️ Keyboard Shortcuts Cheat-Sheet Modal**: Press <kbd>?</kbd>.

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| <kbd>→</kbd> / <kbd>←</kbd> or <kbd>L</kbd> / <kbd>H</kbd> | Next / Previous style |
| <kbd>Space</kbd> or <kbd>R</kbd> | Surprise / Random movement |
| <kbd>C</kbd> | Copy AI Prompt Directive |
| <kbd>P</kbd> | Open AI Prompt Lab Studio |
| <kbd>X</kbd> | Toggle Split Compare Mode |
| <kbd>G</kbd> | Open Full Movement Grid Library |
| <kbd>F</kbd> | Open Fullscreen Lightbox |
| <kbd>/</kbd> | Focus Search Box |
| <kbd>+</kbd> / <kbd>-</kbd> or Mouse Wheel | Zoom in / Zoom out (1.0x to 5.0x) |
| Click & Drag | Pan around magnified artwork |
| Double Click | Toggle 1.0x Fit and 2.4x Zoom |
| <kbd>0</kbd> | Reset Zoom to Fit |
| <kbd>?</kbd> | Open Shortcuts Cheat-Sheet |
| <kbd>Esc</kbd> | Close any modal / exit compare / reset zoom |

---

## 🚀 Running the Studio

### Option 1: Direct File Open
Open [index.html](file:///d:/antigravity/design%20picker/index.html) in any modern browser (Chrome, Edge, Firefox, Safari).

### Option 2: Local HTTP Server
Double-click `start_server.bat` or run:
```bash
python -m http.server 8000
```
Then visit [http://localhost:8000](http://localhost:8000).

---

## 📁 Repository Structure

```text
├── index.html                   # Studio UI with Split Stage, Modals & Controls
├── styles.css                   # THEY MAKES branding, layout, masks & modal styles
├── app.js                       # Logic for Pan/Zoom, Prompt Lab, Compare, Framing
├── data.js                      # 244 verified design movements with palettes & prompts
├── they-makes-profile-picture.svg # Official THEY MAKES brand logo mark
├── design styles/               # 244 high-resolution WebP master artworks (q95)
├── thumbnails/                  # 244 optimized 360px WebP previews (q92)
├── generate_data.py             # Metadata catalog & dataset generator
├── convert_images.py            # High-fidelity WebP converter
└── start_server.bat             # Quick launch Windows server
```
