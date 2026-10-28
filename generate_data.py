# -*- coding: utf-8 -*-
"""
Generates data.js for THEY MAKES Design Picker.
Includes 244 curated design styles with high-fidelity WebP imagery,
category mapping, historical era, detailed descriptions, tags,
dominant color palettes, and AI generation prompt directives.
"""
import os
import json
from PIL import Image

def get_dominant_colors(path, n=3):
    try:
        with Image.open(path) as img:
            img = img.convert('RGB').resize((64, 64))
            result = img.quantize(colors=n, method=2)
            palette = result.getpalette()[:n*3]
            hex_colors = ['#{:02x}{:02x}{:02x}'.format(palette[i*3], palette[i*3+1], palette[i*3+2]) for i in range(n)]
            return hex_colors
    except Exception as e:
        return ['#6366f1', '#a855f7', '#ec4899']

# Comprehensive Metadata Dictionary for 244 Design Movements
STYLE_INFO = {
    "1-Bit Dither (MacPaint Style)": {
        "cat": "Digital & UI",
        "era": "1984 – Early 1990s",
        "desc": "High-contrast monochrome bitmap graphics composed of algorithmic Atkinson or Floyd-Steinberg dithering patterns and raw 72-DPI pixels.",
        "tags": [
            "1-Bit",
            "MacPaint",
            "Dither",
            "Monochrome Pixel",
            "Retro Computing"
        ]
    },
    "2-Tone & Ska Revival": {
        "cat": "Retro & Vintage",
        "era": "Late 1970s – 1980s",
        "desc": "High-contrast black-and-white checkerboard patterns, sharp monochrome suits, pork pie hats, and bold Jamaican-British ska typography.",
        "tags": [
            "2-Tone",
            "Ska",
            "Checkerboard",
            "Black & White",
            "Mod"
        ]
    },
    "Afrobeat & Vintage Vinyl": {
        "cat": "Retro & Vintage",
        "era": "1970s",
        "desc": "Vibrant hand-lettered LP album covers, explosive polyrhythmic color contrasts, psychedelic folk illustrations, and celebratory African funk iconography.",
        "tags": [
            "Afrobeat",
            "Vinyl Cover",
            "Hand-Lettered",
            "Polyrhythmic",
            "Funk Iconography"
        ]
    },
    "Bauhaus Revival (Neo-Bauhaus)": {
        "cat": "Modernism & Avant-Garde",
        "era": "Late 20th Century – Present",
        "desc": "Contemporary reimagining of Bauhaus principles, uniting primary color triads, stark geometric grids, and crisp sans-serif constructivist typography.",
        "tags": [
            "Neo-Bauhaus",
            "Primary Colors",
            "Constructivist Grid",
            "Geometric Purity",
            "Functional Form"
        ]
    },
    "Black Metal & Extreme Metal": {
        "cat": "Counterculture & Raw",
        "era": "1990s – Present",
        "desc": "Raw, illegible thorny logo lettering, monochromatic photocopied textures, desolate Scandinavian forest imagery, and occult anti-aesthetic motifs.",
        "tags": [
            "Black Metal",
            "Thorny Lettering",
            "Raw Photocopy",
            "Dark Occult",
            "Monochrome Grit"
        ]
    },
    "Blobmorphism": {
        "cat": "Digital & UI",
        "era": "Late 2010s – Present",
        "desc": "Playful organic UI aesthetic featuring asymmetric fluid metaballs, smooth pastel gradients, floating amoeba silhouettes, and friendly squishy contours.",
        "tags": [
            "Blobmorphism",
            "Organic Shapes",
            "Fluid Metaball",
            "Pastel Gradient",
            "Playful UI"
        ]
    },
    "Blue Note Jazz (Reid Miles Style)": {
        "cat": "Retro & Vintage",
        "era": "1950s – 1960s",
        "desc": "Legendary modernist album cover design pioneering bold tinted duotone photography, tight architectural typography, and asymmetrical graphic tension.",
        "tags": [
            "Blue Note",
            "Reid Miles",
            "Jazz Vinyl",
            "Duotone Tint",
            "Modernist Layout"
        ]
    },
    "Cel-Shaded & Jet Set Style": {
        "cat": "Illustration & 3D",
        "era": "2000s (Dreamcast Era) – Present",
        "desc": "Stylized cartoon 3D graphics defined by bold black edge ink strokes, flat stepped shading bands, street-graffiti swagger, and vibrant funk-punk palettes.",
        "tags": [
            "Cel Shaded",
            "Jet Set Radio",
            "Graffiti Swagger",
            "Ink Contours",
            "Stylized 3D"
        ]
    },
    "Chalkboard & Bistro Art": {
        "cat": "Illustration & 3D",
        "era": "19th Century – Contemporary Artisan",
        "desc": "Hand-rendered white and pastel chalk illustrations on textured slate boards, displaying elaborate decorative banners, flourishes, and vintage café lettering.",
        "tags": [
            "Chalkboard",
            "Bistro Lettering",
            "Hand-Drawn Flourish",
            "Slate Texture",
            "Artisan Café"
        ]
    },
    "Chicano Art & Lowrider": {
        "cat": "Counterculture & Raw",
        "era": "1960s – Present",
        "desc": "Chicano movement pride featuring candy-flake metallic airbrush finishes, intricate baroque pinstriping, gothic calligraphy, and sun-drenched East LA lowrider culture.",
        "tags": [
            "Chicano",
            "Lowrider",
            "Pinstriping",
            "Candy Airbrush",
            "Gothic Calligraphy"
        ]
    },
    "Chinoiserie": {
        "cat": "Art History & Classic",
        "era": "17th – 18th Century",
        "desc": "European decorative art celebrating stylized Chinese motifs, delicate porcelain pavilions, fantastical pagodas, golden pheasants, and blooming peony wallpaper tapestries.",
        "tags": [
            "Chinoiserie",
            "Peonies",
            "Pagodas",
            "Porcelain Pavilion",
            "Gilded Rococo"
        ]
    },
    "City Pop (80s Japanese)": {
        "cat": "Retro & Vintage",
        "era": "1979 – 1989 (Japan Bubble Era)",
        "desc": "Sun-drenched Tokyo resort nostalgia characterized by glistening swimming pools, seaside convertibles, Hiroshi Nagai pastel skies, and breezy urban luxury.",
        "tags": [
            "City Pop",
            "Hiroshi Nagai",
            "Bubble Economy",
            "Resort Nostalgia",
            "Sunset Palette"
        ]
    },
    "Coquette": {
        "cat": "Retro & Vintage",
        "era": "2020s Aesthetic",
        "desc": "Ultra-feminine romantic aesthetic dripping in dainty satin bows, pastel pink ribbons, vintage lace ruffles, pearls, and soft dreamy Victorian nostalgia.",
        "tags": [
            "Coquette",
            "Satin Bows",
            "Dainty Lace",
            "Pastel Pink",
            "Romantic Nostalgia"
        ]
    },
    "Corporate Cyberpunk (Techno-Orientalism)": {
        "cat": "Sci-Fi & Futurism",
        "era": "1980s – Present",
        "desc": "Monolithic megacorporation brutalism, ominous neon kanji projections, chrome boardrooms overlooking acid rain skies, and sinister high-tech transhumanism.",
        "tags": [
            "Megacorp",
            "Cyberpunk",
            "Neon Kanji",
            "Chrome Monolith",
            "Acid Rain"
        ]
    },
    "Cottagecore": {
        "cat": "Retro & Vintage",
        "era": "2010s – Present",
        "desc": "Pastoral, rural romanticism honoring wildflower meadows, hand-baked bread, stone cottages, botanical embroidery, and harmonious slow-living warmth.",
        "tags": [
            "Cottagecore",
            "Pastoral",
            "Wildflowers",
            "Warm Hearth",
            "Slow Living"
        ]
    },
    "Dada-Tech & Post-Internet": {
        "cat": "Counterculture & Raw",
        "era": "2010s – Present",
        "desc": "Subversive juxtaposition of 3D asset trash, internet meme satire, hyper-capitalist clip art, jarring typography, and disorienting post-digital collage.",
        "tags": [
            "Post-Internet",
            "Dada-Tech",
            "Digital Collage",
            "Subversive Satire",
            "Glitch Aesthetic"
        ]
    },
    "Dark Academia": {
        "cat": "Art History & Classic",
        "era": "2010s – Present (Classical Revival)",
        "desc": "Scholarly Gothic romanticism steeped in leather-bound philosophy tomes, ivy-covered Oxford brickwork, vintage fountain pens, tweed jackets, and moody candlelight.",
        "tags": [
            "Dark Academia",
            "Gothic Romance",
            "Leather Books",
            "Oxford Tweed",
            "Candlelit Study"
        ]
    },
    "Deutscher Werkbund & Sachplakat": {
        "cat": "Modernism & Avant-Garde",
        "era": "1900s – 1920s",
        "desc": "Pioneering German Object Poster style stripping away ornamental clutter to celebrate the stark, heroic product silhouette and clean bold brand typography.",
        "tags": [
            "Sachplakat",
            "Object Poster",
            "Lucian Bernhard",
            "German Modernism",
            "Bold Simplicity"
        ]
    },
    "Dutch Design": {
        "cat": "Modernism & Avant-Garde",
        "era": "1990s – Present",
        "desc": "Renowned for irreverent conceptual wit, minimalist industrial functionality, playful structural solutions, and unpretentious dry humor.",
        "tags": [
            "Dutch Design",
            "Droog",
            "Conceptual Wit",
            "Dry Humor",
            "Functional Minimalism"
        ]
    },
    "Embroidery & Tufted Textile": {
        "cat": "Illustration & 3D",
        "era": "Traditional Craft – Contemporary Revival",
        "desc": "Tactile relief artwork showcasing dense yarn tufting, intricate satin embroidery stitches, raised wool textures, and handcrafted plush dimensionality.",
        "tags": [
            "Embroidery",
            "Tufted Yarn",
            "Tactile Fiber",
            "Stitch Texture",
            "Plush Craft"
        ]
    },
    "Factory Records & Post-Punk": {
        "cat": "Counterculture & Raw",
        "era": "Late 1970s – 1980s",
        "desc": "Peter Saville's austere industrial typography, hazard warning diagonals, obscure scientific diagrams, and melancholic Manchester post-punk record design.",
        "tags": [
            "Factory Records",
            "Peter Saville",
            "Post-Punk",
            "Industrial Hazard",
            "Minimalist Album"
        ]
    },
    "Frasurbane": {
        "cat": "Retro & Vintage",
        "era": "1990s – Early 2000s",
        "desc": "Upper-middle-class 90s urban sophistication inspired by Frasier: beige suede armchairs, serif book typography, subtle earth tones, and muted jazz club warmth.",
        "tags": [
            "Frasurbane",
            "90s Sophistication",
            "Beige & Suede",
            "Serif Typography",
            "Urban Elegance"
        ]
    },
    "Gen X Soft Club": {
        "cat": "Retro & Vintage",
        "era": "Mid 1990s – 2000",
        "desc": "Translucent curved plastics, ambient downtempo chillout room graphics, soft aqua lighting, inflatable modular furniture, and early millennial optimism.",
        "tags": [
            "Soft Club",
            "Gen X Chillout",
            "Aqua Lighting",
            "Translucent Plastic",
            "Lounge Ambient"
        ]
    },
    "Giallo & Italian": {
        "cat": "Retro & Vintage",
        "era": "1960s – 1970s",
        "desc": "Vivid Italian mystery thriller cinema posters bathed in saturated crimson, cobalt, and emerald lighting, high-contrast shadows, and stylish pulp suspense.",
        "tags": [
            "Giallo",
            "Italian Cinema",
            "Crimson Suspense",
            "Pulp Mystery",
            "Saturated Shadows"
        ]
    },
    "Goblin-Core": {
        "cat": "Counterculture & Raw",
        "era": "Late 2010s – Present",
        "desc": "Earthy celebration of muddy moss forest floors, shiny collected trinkets, peculiar mushrooms, weathered snail shells, and unpolished damp woodland beauty.",
        "tags": [
            "Goblincore",
            "Moss & Mushrooms",
            "Woodland Forest",
            "Collected Trinkets",
            "Earthy Mud"
        ]
    },
    "Gorpcore & Outdoor Utilitarian": {
        "cat": "Modernism & Avant-Garde",
        "era": "2010s – Present",
        "desc": "Technical alpine apparel aesthetics featuring ripstop nylon, waterproof seam seals, neon paracord accents, topographic trail maps, and utilitarian gear branding.",
        "tags": [
            "Gorpcore",
            "Technical Utility",
            "Ripstop Nylon",
            "Topographic Map",
            "Alpine Outdoor"
        ]
    },
    "Grainy Gradient & Noise Mesh": {
        "cat": "Digital & UI",
        "era": "2020s – Present",
        "desc": "Atmospheric digital backdrops merging diffuse spectral color meshes with heavy monochromatic film grain, providing tactile depth to modern interface layouts.",
        "tags": [
            "Grainy Gradient",
            "Noise Mesh",
            "Spectral Color",
            "Tactile Digital",
            "Modern UI"
        ]
    },
    "Halftone Print & Duotone": {
        "cat": "Illustration & 3D",
        "era": "20th Century – Present",
        "desc": "Classic CMYK dot screen pattern aesthetics, high-impact two-color duotone splits, misaligned registration overlays, and bold newsprint graphics.",
        "tags": [
            "Halftone",
            "Duotone",
            "Dot Screen",
            "Print Registration",
            "Newsprint"
        ]
    },
    "Hollywood Regency": {
        "cat": "Retro & Vintage",
        "era": "1930s – 1950s",
        "desc": "Gilded Golden Age cinema luxury featuring lacquered brass palm fronds, mirrored furniture surfaces, bold animal print velour, and dramatic theatrical glamour.",
        "tags": [
            "Hollywood Regency",
            "Lacquered Brass",
            "Mirrored Glamour",
            "Golden Age",
            "Theatrical Luxury"
        ]
    },
    "Ligne Claire (Clear Line)": {
        "cat": "Illustration & 3D",
        "era": "1930s – Present (Franco-Belgian)",
        "desc": "Hergé's signature Tintin comic technique: uniformly thick ink contours, crystal-clear line discipline, flat ungraduated color planes, and immaculate architectural perspective.",
        "tags": [
            "Ligne Claire",
            "Clear Line",
            "Tintin Style",
            "Uniform Ink",
            "Franco-Belgian Comic"
        ]
    },
    "Liminal Space": {
        "cat": "Counterculture & Raw",
        "era": "2010s – Present",
        "desc": "Eerie, vacant transitional spaces: fluorescent-lit hotel hallways at 3 AM, endless yellow wallpaper backrooms, empty airport concourses, and surreal quiet.",
        "tags": [
            "Liminal Space",
            "The Backrooms",
            "Fluorescent Hallway",
            "Eerie Quiet",
            "Uncanny Emptiness"
        ]
    },
    "Line Craft & Technical Cutaway": {
        "cat": "Illustration & 3D",
        "era": "Mid 20th Century – Present",
        "desc": "Hyper-detailed engineering cutaways displaying intricate internal piston assemblies, labeled cross-sections, precision exploded diagrams, and crisp vector inkwork.",
        "tags": [
            "Technical Cutaway",
            "Exploded Diagram",
            "Engineering",
            "Precision Vector",
            "Cross Section"
        ]
    },
    "Liquid Metal & Chrome Type": {
        "cat": "Digital & UI",
        "era": "Late 1990s & 2020s Revival",
        "desc": "Molten mercurial typography, 3D fluid chrome droplets, iridescent specular highlights, and futuristic liquid-metal cybernetic typography.",
        "tags": [
            "Liquid Metal",
            "Chrome Type",
            "Molten Mercury",
            "Specular Highlight",
            "Y2K Cyber"
        ]
    },
    "Lucha Libre & Mexican Arena": {
        "cat": "Counterculture & Raw",
        "era": "1950s – Present",
        "desc": "Vibrant Mexican masked wrestling posters featuring day-glo screenprinted inks, heroic typography, masked luchadores, and explosive arena drama.",
        "tags": [
            "Lucha Libre",
            "Masked Wrestler",
            "Day-Glo Ink",
            "Mexican Poster",
            "Arena Drama"
        ]
    },
    "Memphis Postmodern (Interior)": {
        "cat": "Retro & Vintage",
        "era": "1980s",
        "desc": "Ettore Sottsass-inspired interior rebellion: squiggly Bacterio laminates, asymmetrical candy-colored shelving, clashing geometric columns, and joyful pop chaos.",
        "tags": [
            "Memphis Interior",
            "Ettore Sottsass",
            "Squiggly Laminate",
            "Pop Color Columns",
            "Postmodern Joy"
        ]
    },
    "Parametricism": {
        "cat": "Modernism & Avant-Garde",
        "era": "2000s – Present",
        "desc": "Zaha Hadid-style computational architecture featuring seamless double-curved surfaces, fluid aerodynamic topologies, continuous ribbed lattices, and algorithmic beauty.",
        "tags": [
            "Parametricism",
            "Zaha Hadid",
            "Computational Surface",
            "Fluid Topology",
            "Aerodynamic Curve"
        ]
    },
    "Polish School of Posters": {
        "cat": "Art History & Classic",
        "era": "1950s – 1980s",
        "desc": "Provocative hand-painted cinema and theater posters boasting raw expressionist brushwork, ironic intellectual metaphors, surrealist angst, and hand-scrawled lettering.",
        "tags": [
            "Polish Poster",
            "Expressionist Brush",
            "Surrealist Metaphor",
            "Cyrankiewicz & Lenica",
            "Raw Satire"
        ]
    },
    "Pre-Rendered 90s CGI": {
        "cat": "Digital & UI",
        "era": "1993 – 1999 (SGI / Myst Era)",
        "desc": "Nostalgic pre-rendered Silicon Graphics landscapes, raytraced checkerboard spheres, glossy textured terrains, and moody cinematic lighting from classic CD-ROM adventures.",
        "tags": [
            "Pre-Rendered CGI",
            "90s SGI",
            "Myst Style",
            "Raytraced Sphere",
            "CD-ROM Nostalgia"
        ]
    },
    "Pulp Noir & Hardboiled": {
        "cat": "Retro & Vintage",
        "era": "1930s – 1950s",
        "desc": "Gouache-painted crime paperback covers depicting shadowy trench-coated detectives, smoke-filled venetian blinds, rain-slick neon streets, and lurid sensational typography.",
        "tags": [
            "Pulp Noir",
            "Hardboiled Detective",
            "Venetian Blinds",
            "Neon Rain",
            "Gouache Cover"
        ]
    },
    "Raygun Gothic": {
        "cat": "Sci-Fi & Futurism",
        "era": "1930s – 1950s Retro-Futurism",
        "desc": "Flash Gordon and Buck Rogers futurism combining streamlined chrome rocket nozzles, Art Deco fins, crackling Jacob's ladders, and gleaming domed towers.",
        "tags": [
            "Raygun Gothic",
            "Buck Rogers",
            "Rocket Fins",
            "Chrome Futurism",
            "Space Age Deco"
        ]
    },
    "Riot Grrrl & 90s Indie Zine": {
        "cat": "Counterculture & Raw",
        "era": "1990s",
        "desc": "Underground feminist punk zines crafted with cut-and-paste typewriter snippets, jagged Xerox grain, handwritten manifestos, and raw photocopier high contrast.",
        "tags": [
            "Riot Grrrl",
            "Punk Zine",
            "Xerox Grain",
            "Typewriter Cutout",
            "DIY Manifesto"
        ]
    },
    "Roaring Tiger Embroidered Denim Patch": {
        "cat": "Illustration & 3D",
        "era": "Mid 20th Century – Sukajan Streetwear",
        "desc": "Traditional Japanese Souvenir Jacket (Sukajan) embroidery: ferocious golden tigers with gleaming silk thread highlights, embroidered cherry blossoms, and heavy denim weave.",
        "tags": [
            "Sukajan",
            "Tiger Embroidery",
            "Silk Thread",
            "Souvenir Jacket",
            "Denim Patch"
        ]
    },
    "Shibuya Punk & Harajuku Decora": {
        "cat": "Counterculture & Raw",
        "era": "1990s – 2000s",
        "desc": "Hyper-layered Tokyo street fashion bursting with dozens of plastic rainbow hair clips, neon leg warmers, anime sticker bombardments, and joyful kawaii-punk rebellion.",
        "tags": [
            "Harajuku Decora",
            "Shibuya Street",
            "Rainbow Hair Clips",
            "Kawaii Punk",
            "Tokyo Fashion"
        ]
    },
    "Southwestern & Santa Fe": {
        "cat": "Retro & Vintage",
        "era": "1980s – 1990s (Regional Heritage)",
        "desc": "Desert terracotta adobe walls, turquoise and coral gemstone inlays, geometric Navajo-inspired weaving patterns, bleaching steer skulls, and soft sunset pastels.",
        "tags": [
            "Southwestern",
            "Santa Fe",
            "Adobe Terracotta",
            "Navajo Geometry",
            "Turquoise Accent"
        ]
    },
    "Soviet Modernism (Sovmod)": {
        "cat": "Modernism & Avant-Garde",
        "era": "1955 – 1980s",
        "desc": "Monumental socialist architecture boasting cosmic concrete mosaics, aerodynamic cantilevers, futuristic bus stops, and heroic space-race optimism in concrete.",
        "tags": [
            "Sovmod",
            "Soviet Modernism",
            "Concrete Monument",
            "Cosmic Mosaic",
            "Space Race Optimism"
        ]
    },
    "Stained Glass & Cloisonné": {
        "cat": "Art History & Classic",
        "era": "Medieval – Art Nouveau",
        "desc": "Luminous jewel-toned colored glass panes soldered within dark lead came matrices, casting celestial chromatic sunbeams and rich decorative brilliance.",
        "tags": [
            "Stained Glass",
            "Cloisonné",
            "Lead Came Matrix",
            "Jeweled Glass",
            "Cathedral Light"
        ]
    },
    "Sticker Bomb & Streetwear": {
        "cat": "Counterculture & Raw",
        "era": "1990s – Present",
        "desc": "Chaotic overlapping collage of vinyl die-cut stickers, skate emblems, pop culture parodies, graffiti tags, and weathered urban street surfaces.",
        "tags": [
            "Sticker Bomb",
            "Die-Cut Vinyl",
            "Skate Brand",
            "Urban Collage",
            "Streetwear"
        ]
    },
    "Stoner Rock & Doom Psychedelia": {
        "cat": "Counterculture & Raw",
        "era": "1990s – Present",
        "desc": "Slow, heavy fuzz-drenched visual aesthetic: desert cactus silhouettes under blood-red twin suns, cosmic sabbath occult sigils, and heavy vintage 70s line art.",
        "tags": [
            "Stoner Rock",
            "Doom Metal",
            "Desert Sun",
            "Fuzz Psychedelia",
            "Occult Heavy"
        ]
    },
    "Superflat (Takashi Murakami Style)": {
        "cat": "Illustration & 3D",
        "era": "2000s – Present",
        "desc": "Takashi Murakami's postmodern theory combining Japanese Otaku anime flat planes, smiling kaleidoscopic daisies, pop lacquer colors, and high-low art synthesis.",
        "tags": [
            "Superflat",
            "Takashi Murakami",
            "Smiling Daisy",
            "Otaku Flat",
            "Pop Lacquer"
        ]
    },
    "Thermal & Infrared Vision": {
        "cat": "Digital & UI",
        "era": "Late 20th Century – Contemporary Cyberpunk",
        "desc": "Pseudocolor heat signature imaging mapping body temperatures across an intense chromatic gradient from deep violet through cyan, canary yellow, and blazing white-hot magenta.",
        "tags": [
            "Thermal Vision",
            "Infrared Heat",
            "Pseudocolor Map",
            "Night Optics",
            "Cyber Sensor"
        ]
    },
    "Tiki & Exotica": {
        "cat": "Retro & Vintage",
        "era": "1930s – 1960s",
        "desc": "Mid-century Polynesian pop fantasy featuring carved wooden tiki totems, bamboo cocktail lounges, glowing pufferfish lamps, and Martin Denny exotica lounge music vibes.",
        "tags": [
            "Tiki Bar",
            "Polynesian Pop",
            "Exotica",
            "Bamboo & Thatch",
            "Carved Totem"
        ]
    },
    "Tropical Modernism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1940s – 1970s",
        "desc": "Geoffrey Bawa's architectural synthesis adapting International Style concrete pavilions with deep louvers, passive monsoon ventilation, lush indoor courtyards, and native hardwoods.",
        "tags": [
            "Tropical Modernism",
            "Geoffrey Bawa",
            "Louvered Concrete",
            "Monsoon Courtyard",
            "Teak Wood"
        ]
    },
    "Utopian Scholastic": {
        "cat": "Modernism & Avant-Garde",
        "era": "Late 1970s – 1990s",
        "desc": "Optimistic civic educational aesthetic: colorful isometric textbook diagrams, primary-colored school buildings, joyful educational infographics, and sunny democratic progress.",
        "tags": [
            "Utopian Scholastic",
            "Educational Infographic",
            "Sunny Optimism",
            "Isometric Diagram",
            "Civic Architecture"
        ]
    },
    "Vectorheart": {
        "cat": "Illustration & 3D",
        "era": "Early 2000s (Flash & DeviantArt Era)",
        "desc": "Intricate vector filigree, swirling floral flourishes, winged hearts, starry bursts, and high-stylized cyber-romantic illustration made famous in early digital art communities.",
        "tags": [
            "Vectorheart",
            "Swirling Flourish",
            "Winged Heart",
            "Early 2000s Flash",
            "Cyber Romantic"
        ]
    },
    "Vernacular & Hand-Painted Signage": {
        "cat": "Retro & Vintage",
        "era": "Early to Mid 20th Century",
        "desc": "Traditional trade signwriting crafted with one-shot enamel on brick and tin: charming imperfect drop shadows, gilded glass window lettering, and authentic folk commerce.",
        "tags": [
            "Vernacular Sign",
            "Hand-Painted",
            "Enamel Lettering",
            "Gold Leaf",
            "Trade Signwriting"
        ]
    },
    "Wacky Pomo (90s Global Village Coffeehouse)": {
        "cat": "Retro & Vintage",
        "era": "1990s",
        "desc": "Whimsical coffeehouse aesthetic: dancing coffee cups, wavy hand-drawn borders, earth-tone squiggles, jazz musician silhouettes, and cozy bohemian café warmth.",
        "tags": [
            "Wacky Pomo",
            "Coffeehouse 90s",
            "Dancing Cups",
            "Earth Squiggles",
            "Bohemian Café"
        ]
    },
    "Whimsigoth": {
        "cat": "Retro & Vintage",
        "era": "Late 1980s – 1990s",
        "desc": "Mystical bohemian gothic aesthetic inspired by Stevie Nicks and Practical Magic: midnight velvet, celestial sun-and-moon prints, dark jewel tones, and tarot romance.",
        "tags": [
            "Whimsigoth",
            "Celestial Moon",
            "Velvet & Lace",
            "Jewel Tones",
            "Mystical Tarot"
        ]
    },
    "X-Ray & Translucent Spec": {
        "cat": "Digital & UI",
        "era": "Late 1990s (iMac G3 Era) – Present",
        "desc": "See-through frosted polycarbonate shells revealing internal logic boards, copper heatsinks, glowing indicator LEDs, and the tactile beauty of transparent industrial design.",
        "tags": [
            "Translucent",
            "X-Ray Specs",
            "iMac G3",
            "Visible Circuitry",
            "Frosted Polycarbonate"
        ]
    },
    "Acid Graphics": {
        "cat": "Counterculture & Raw",
        "era": "Late 1990s – 2000s (Revival: 2020s)",
        "desc": "Trippy, high-saturation vector graphics featuring chrome liquified typography, hypnotic distorted grids, neon fluorescence, and rave subculture motifs.",
        "tags": [
            "Acid",
            "Rave",
            "Distorted",
            "Fluorescent",
            "Chrome Typography"
        ]
    },
    "Afrofuturism": {
        "cat": "Sci-Fi & Futurism",
        "era": "Late 20th Century – Present",
        "desc": "A cultural and aesthetic philosophy blending African diaspora culture, ancient mythology, advanced technology, cosmic mysticism, and futuristic liberation.",
        "tags": [
            "Afrofuturism",
            "Cosmic",
            "African Diaspora",
            "Futuristic",
            "Gold & Neon"
        ]
    },
    "Anime & Manga Style": {
        "cat": "Illustration & 3D",
        "era": "1960s – Present",
        "desc": "Classic and contemporary Japanese animation aesthetic featuring expressive large eyes, dynamic cel-shaded line art, dramatic emotional staging, and vivid stylized color palettes.",
        "tags": [
            "Anime",
            "Manga",
            "Cel Shading",
            "Japanese Animation",
            "Expressive"
        ]
    },
    "Biophilic Design": {
        "cat": "Modernism & Avant-Garde",
        "era": "1980s – Present",
        "desc": "An architectural and interior philosophy integrating living botanical systems, natural ambient daylight, curvilinear organic forms, and raw sustainable earth materials.",
        "tags": [
            "Biophilic",
            "Living Greenery",
            "Natural Light",
            "Organic Architecture",
            "Sustainable"
        ]
    },
    "Bohemian (Boho)": {
        "cat": "Retro & Vintage",
        "era": "1960s – 1970s (Revival: Present)",
        "desc": "Eclectic, free-spirited aesthetic defined by woven macramé, layered kilim textiles, warm earthy terracotta hues, lush indoor flora, and artisanal global relics.",
        "tags": [
            "Boho",
            "Macrame",
            "Earthy",
            "Eclectic",
            "Textiles"
        ]
    },
    "Chibi": {
        "cat": "Illustration & 3D",
        "era": "1980s – Present",
        "desc": "Super-deformed character style originating in Japanese pop culture, distinguished by oversized heads, pint-sized miniature bodies, exaggerated cute expressions, and bright pastel color schemes.",
        "tags": [
            "Chibi",
            "Super-Deformed",
            "Cute",
            "Kawaii",
            "Miniature Character"
        ]
    },
    "Coastal & Nautical": {
        "cat": "Retro & Vintage",
        "era": "19th Century – Present",
        "desc": "Maritime-inspired design characterized by crisp navy-and-white stripes, weathered driftwoods, brass ship instruments, sun-bleached linens, and tranquil ocean vistas.",
        "tags": [
            "Coastal",
            "Nautical",
            "Maritime",
            "Driftwood",
            "Navy & White"
        ]
    },
    "Future Medieval (Neo-Medieval)": {
        "cat": "Sci-Fi & Futurism",
        "era": "2010s – Present",
        "desc": "A speculative synthesis fusing medieval heraldry, blackened forged plate armor, gothic stone spires, and monastic solemnity with cybernetic augmentations and high-tech weaponry.",
        "tags": [
            "Neo-Medieval",
            "Gothic Cyberpunk",
            "Plate Armor",
            "Heraldry",
            "Dark Tech"
        ]
    },
    "Glitch Art & Datamoshing": {
        "cat": "Digital & UI",
        "era": "2000s – Present",
        "desc": "Aestheticization of digital signal corruption, pixel sorting, I-frame video compression artifacts, interlacing scanlines, and RGB chromatic channel shifts.",
        "tags": [
            "Glitch Art",
            "Datamoshing",
            "Pixel Sorting",
            "RGB Shift",
            "Digital Artifacts"
        ]
    },
    "Industrial": {
        "cat": "Modernism & Avant-Garde",
        "era": "Late 19th Century – Present",
        "desc": "Utilitarian warehouse aesthetic showcasing exposed structural steel beams, raw brickwork, unpolished concrete floors, visible ductwork, and weathered factory machinery.",
        "tags": [
            "Industrial",
            "Raw Concrete",
            "Exposed Steel",
            "Warehouse",
            "Utilitarian"
        ]
    },
    "Japandi": {
        "cat": "Modernism & Avant-Garde",
        "era": "2010s – Present",
        "desc": "Harmonious fusion of Scandinavian functional simplicity and Japanese Wabi-Sabi philosophy, emphasizing clean lines, warm pale woods, muted earth tones, and uncluttered serenity.",
        "tags": [
            "Japandi",
            "Minimalism",
            "Warm Wood",
            "Japanese-Nordic",
            "Serene"
        ]
    },
    "Kawaii": {
        "cat": "Illustration & 3D",
        "era": "1970s – Present",
        "desc": "The celebrated Japanese culture of cuteness, characterized by sweet pastel palettes, rounded soft contours, innocent cheerful faces, and whimsical candy-like motifs.",
        "tags": [
            "Kawaii",
            "Cute",
            "Pastel",
            "Whimsical",
            "Japanese Pop"
        ]
    },
    "Modern Farmhouse & Rustic": {
        "cat": "Retro & Vintage",
        "era": "2000s – Present",
        "desc": "Contemporary rustic charm pairing classic white shiplap walls, reclaimed timber trusses, and wrought iron hardware with clean modern architectural proportions.",
        "tags": [
            "Farmhouse",
            "Rustic",
            "Shiplap",
            "Reclaimed Wood",
            "Warm Cozy"
        ]
    },
    "Scandinavian (Scandi)": {
        "cat": "Modernism & Avant-Garde",
        "era": "1930s – Present",
        "desc": "Nordic design ethos centered on bright airy minimalism, blond birch and beech woods, clean functional geometry, cozy hygge warmth, and abundant natural light.",
        "tags": [
            "Scandi",
            "Nordic",
            "Birch Wood",
            "Hygge",
            "Functional Minimalism"
        ]
    },
    "Shabby Chic": {
        "cat": "Retro & Vintage",
        "era": "1980s – 1990s",
        "desc": "Romantic vintage aesthetic celebrating gracefully distressed antique furniture, soft faded rose florals, whitewashed patinas, and cozy cottage nostalgia.",
        "tags": [
            "Shabby Chic",
            "Distressed Patina",
            "Romantic",
            "Vintage Floral",
            "Cottage"
        ]
    },
    "Wabi-Sabi": {
        "cat": "Art History & Classic",
        "era": "15th Century – Present",
        "desc": "Traditional Japanese aesthetic philosophy centered on finding profound beauty in imperfection, impermanence, and simplicity, seen in cracked ceramics, kintsugi, weathered moss stones, and organic asymmetry.",
        "tags": [
            "Wabi-Sabi",
            "Imperfect Beauty",
            "Kintsugi",
            "Japanese Philosophy",
            "Weathered"
        ]
    },
    "Weirdcore & Dreamcore": {
        "cat": "Counterculture & Raw",
        "era": "Late 2010s – Present",
        "desc": "Surreal internet aesthetics exploring liminal spaces, lo-fi nostalgic 1990s digital camera artifacts, dreamlike uncanny disorientation, and existential comfort.",
        "tags": [
            "Weirdcore",
            "Dreamcore",
            "Liminal Spaces",
            "Uncanny",
            "Lo-Fi Nostalgia"
        ]
    },
    "3D Hyper-Realism": {
        "cat": "Illustration & 3D",
        "era": "2010s – Present",
        "desc": "Sub-surface scattering, photorealistic textures, micro-lighting, and physics-accurate materials that blur the boundary between digital render and real life.",
        "tags": [
            "Photorealism",
            "Ray-Tracing",
            "CGI",
            "Textural",
            "Subsurface"
        ]
    },
    "ASCII & ANSI Art": {
        "cat": "Digital & UI",
        "era": "1970s – 1990s (BBS Era)",
        "desc": "Monochrome or 16-color computer art composed entirely from typographic glyphs, escape sequences, and text terminal characters.",
        "tags": [
            "Terminal",
            "Monochrome",
            "BBS",
            "Retro Tech",
            "Typography"
        ]
    },
    "Aesthetic Movement": {
        "cat": "Art History & Classic",
        "era": "Late 19th Century",
        "desc": "An art movement dedicated to 'art for art's sake', characterized by sensual beauty, decorative peacock motifs, lilies, and sumptuous ornamentation.",
        "tags": [
            "Elegance",
            "Decorative",
            "Victorian",
            "Peacocks",
            "Sensual"
        ]
    },
    "Airbrush & 70s Chrome": {
        "cat": "Retro & Vintage",
        "era": "1970s – 1980s",
        "desc": "Gleaming specular reflections, airbrushed chrome bevels, starry lens flares, and glossy twilight gradients reminiscent of classic album covers.",
        "tags": [
            "Chrome",
            "Airbrush",
            "Metallic",
            "Lens Flare",
            "70s Glamour"
        ]
    },
    "American Kitsch": {
        "cat": "Retro & Vintage",
        "era": "1940s – 1950s",
        "desc": "Unapologetically sentimental pop Americana featuring roadside diners, vibrant neon signs, pin-up aesthetics, and enthusiastic commercial cheer.",
        "tags": [
            "Diner",
            "Americana",
            "Neon",
            "Nostalgic",
            "Bold Colors"
        ]
    },
    "Anthropomorphic & Mascot": {
        "cat": "Illustration & 3D",
        "era": "1930s – Present",
        "desc": "Charming character designs imbuing objects, animals, and abstract shapes with human expressions, rubber-hose limbs, and playful personality.",
        "tags": [
            "Mascot",
            "Character Design",
            "Playful",
            "Cartoon",
            "Expressive"
        ]
    },
    "Anti-Design": {
        "cat": "Counterculture & Raw",
        "era": "1960s – Present",
        "desc": "Deliberately rebellious against traditional usability and grid systems, embracing raw disproportion, clashing typography, and provocative asymmetry.",
        "tags": [
            "Asymmetry",
            "Subversive",
            "Chaotic",
            "Rule Breaking",
            "Experimental"
        ]
    },
    "Art Deco": {
        "cat": "Retro & Vintage",
        "era": "1920s – 1930s",
        "desc": "Geometric glamour characterized by lavish symmetry, chevron patterns, sunbursts, rich metallics, and architectural luxury.",
        "tags": [
            "Geometric",
            "Glamour",
            "Gold & Black",
            "Symmetry",
            "Roaring Twenties"
        ]
    },
    "Art Nouveau": {
        "cat": "Art History & Classic",
        "era": "1890 – 1910",
        "desc": "Organic serpentine curves, sinuous whiplash lines, flowing flora and fauna, and graceful feminine forms inspired by natural biology.",
        "tags": [
            "Whiplash Curves",
            "Organic",
            "Floral",
            "Elegance",
            "Botanical"
        ]
    },
    "Arts and Crafts": {
        "cat": "Art History & Classic",
        "era": "1880 – 1920",
        "desc": "A celebration of artisanal craftsmanship, medieval motifs, hand-carved woodblocks, and William Morris-inspired botanical tapestries.",
        "tags": [
            "Artisanal",
            "Handcrafted",
            "William Morris",
            "Woodcut",
            "Natural"
        ]
    },
    "Atomic Age Googie": {
        "cat": "Retro & Vintage",
        "era": "1940s – 1960s",
        "desc": "Space Age optimism inspired by the rocket race, boomerangs, atomic orbitals, upward cantilevers, and dazzling neon motels.",
        "tags": [
            "Space Age",
            "Boomerang",
            "Futurama",
            "Diner",
            "Atomic"
        ]
    },
    "Atompunk": {
        "cat": "Sci-Fi & Futurism",
        "era": "1945 – 1965 Retrofuturism",
        "desc": "Retrofuturistic vision of nuclear power, streamlined rayguns, chrome domed cities, and mid-century space exploration optimism.",
        "tags": [
            "Nuclear",
            "Retro-Sci-Fi",
            "Raygun",
            "Streamline",
            "Mid-Century"
        ]
    },
    "Aurora UI": {
        "cat": "Digital & UI",
        "era": "2020s – Present",
        "desc": "Dreamy fluid mesh gradients reminiscent of polar auroras, glowing translucent backdrops, and soft diffused colorful lighting.",
        "tags": [
            "Mesh Gradients",
            "Vibrant Glow",
            "Soft Light",
            "Glass",
            "Modern UI"
        ]
    },
    "Aurora": {
        "cat": "Digital & UI",
        "era": "2020s",
        "desc": "Atmospheric luminescent gradients with ethereal neon trails, diffused light spreads, and calming organic color transitions.",
        "tags": [
            "Luminescence",
            "Gradient",
            "Ethereal",
            "Ambient",
            "Soft"
        ]
    },
    "Baroque": {
        "cat": "Art History & Classic",
        "era": "1600 – 1750",
        "desc": "Dramatic chiaroscuro lighting, deep theatrical contrast, ornate gold leafing, and swirling emotional compositions of immense grandeur.",
        "tags": [
            "Chiaroscuro",
            "Ornate",
            "Theatrical",
            "Gold Leaf",
            "Dramatic"
        ]
    },
    "Bauhaus": {
        "cat": "Modernism & Avant-Garde",
        "era": "1919 – 1933",
        "desc": "Form follows function: radical geometric purity, asymmetric grid layouts, primary color accents (red, blue, yellow), and clean sans-serif typography.",
        "tags": [
            "Form Follows Function",
            "Primary Colors",
            "Grid",
            "Geometric",
            "Minimalist"
        ]
    },
    "Bento Box & Bento Grid": {
        "cat": "Digital & UI",
        "era": "2022 – Present",
        "desc": "Modular card-based layouts grouping features into neat, rounded rectangular compartments inspired by Japanese bento boxes and modern dashboard design.",
        "tags": [
            "Modular",
            "Cards",
            "Apple Style",
            "Dashboard",
            "Clean Grid"
        ]
    },
    "Biopunk & Organic Sci-Fi": {
        "cat": "Sci-Fi & Futurism",
        "era": "1980s – Present",
        "desc": "Synthetic biology, bioluminescent flora, visceral organic architectures, cybernetic DNA spirals, and speculative biotechnological organisms.",
        "tags": [
            "Bio-luminescent",
            "Organic",
            "DNA",
            "Genetic Sci-Fi",
            "Cyber-Organic"
        ]
    },
    "Blueprint & Technical Schematic": {
        "cat": "Illustration & 3D",
        "era": "19th Century – Present",
        "desc": "Crisp cyanotype white linework on deep Prussian blue, isometric wireframes, dimensional callouts, and meticulous engineering annotations.",
        "tags": [
            "Engineering",
            "Cyanotype",
            "Drafting",
            "Schematic",
            "Precision"
        ]
    },
    "Bohemian": {
        "cat": "Retro & Vintage",
        "era": "1960s – 1970s",
        "desc": "Earthy eclectic warmth, macramé textures, botanical patterns, rich jewel tones, and relaxed free-spirited artistic expression.",
        "tags": [
            "Eclectic",
            "Warm Tones",
            "Earthy",
            "Folkloric",
            "Free Spirit"
        ]
    },
    "Botanical & Scientific Illustration": {
        "cat": "Illustration & 3D",
        "era": "17th – 19th Century",
        "desc": "Intricately detailed copperplate engravings of flora, fauna, microscopic seeds, and anatomical dissections with Latin taxonomic annotations.",
        "tags": [
            "Taxonomy",
            "Botanical",
            "Engraving",
            "Scientific",
            "Detailed"
        ]
    },
    "Brutalism (Architectural & Print)": {
        "cat": "Modernism & Avant-Garde",
        "era": "1950s – 1970s",
        "desc": "Raw, monolithic exposed concrete, monumental geometric masses, unpolished honesty of materials, and uncompromising functional scale.",
        "tags": [
            "Monolithic",
            "Concrete",
            "Unadorned",
            "Heavy",
            "Monumental"
        ]
    },
    "Byzantine": {
        "cat": "Art History & Classic",
        "era": "5th – 15th Century",
        "desc": "Shimmering gold tesserae mosaics, reverent spiritual iconography, geometric borders, and solemn regal portraits in lapis lazuli and gold.",
        "tags": [
            "Gold Mosaic",
            "Spiritual",
            "Iconography",
            "Lapis Lazuli",
            "Regal"
        ]
    },
    "Cassette Futurism": {
        "cat": "Sci-Fi & Futurism",
        "era": "Late 1970s – 1980s",
        "desc": "CRT display monitors with green phosphors, tactile mechanical toggles, magnetic tape decks, and boxy beige plastic hardware from early sci-fi.",
        "tags": [
            "CRT Glow",
            "Analog",
            "Magnetic Tape",
            "Tactile Buttons",
            "80s Sci-Fi"
        ]
    },
    "Classical & Greco-Roman": {
        "cat": "Art History & Classic",
        "era": "8th Century BC – 5th Century AD",
        "desc": "Fluted Corinthian columns, pristine white marble sculptures, golden ratio proportions, friezes, and timeless architectural harmony.",
        "tags": [
            "Marble",
            "Golden Ratio",
            "Columns",
            "Sculpture",
            "Harmony"
        ]
    },
    "Clay Style": {
        "cat": "Illustration & 3D",
        "era": "2020s – Present",
        "desc": "Tactile plasticine 3D renders with soft matte finishes, pillowy rounded edges, stop-motion charm, and playful dimensional volume.",
        "tags": [
            "Claymorphic",
            "Tactile",
            "Matte",
            "Plasticine",
            "Soft 3D"
        ]
    },
    "Collage Art & Mixed Media": {
        "cat": "Counterculture & Raw",
        "era": "20th Century – Present",
        "desc": "Juxtaposition of disparate textures, vintage newsprint, halftone cutouts, photography, and hand-painted strokes into layered surreal collages.",
        "tags": [
            "Mixed Media",
            "Cutouts",
            "Halftone",
            "Layered",
            "Juxtaposition"
        ]
    },
    "Constructivism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1915 – 1930s",
        "desc": "Dynamic diagonal compositions, bold red and black palettes, industrial photomontage, and aggressive geometric vectors championing social production.",
        "tags": [
            "Russian Avant-Garde",
            "Red & Black",
            "Diagonal",
            "Industrial",
            "Bold"
        ]
    },
    "Continuous Line Art": {
        "cat": "Modernism & Avant-Garde",
        "era": "Modern & Contemporary",
        "desc": "Minimalist single unbroken stroke that weaves across the canvas to define human faces, bodies, and botanical forms with effortless elegance.",
        "tags": [
            "One Line",
            "Minimalist",
            "Elegance",
            "Continuous",
            "Contour"
        ]
    },
    "Corporate Memphis & Alegria": {
        "cat": "Digital & UI",
        "era": "Late 2010s – Early 2020s",
        "desc": "Disproportionate bendy limbs, playful geometric silhouettes, skin tones in blues and purples, and upbeat flat vector characters made famous by Big Tech.",
        "tags": [
            "Big Tech",
            "Bendy Limbs",
            "Flat Vector",
            "Cheerful",
            "Illustrative"
        ]
    },
    "Cubism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1907 – 1920s",
        "desc": "Fractured perspective planes, deconstructed geometries, multi-angle viewpoints shown simultaneously, and muted ochre and earth tones.",
        "tags": [
            "Picasso",
            "Fractured",
            "Multiple Angles",
            "Geometric",
            "Abstract"
        ]
    },
    "Cyberpunk": {
        "cat": "Sci-Fi & Futurism",
        "era": "1980s – Present",
        "desc": "High tech and low life: rain-slicked city streets, electric cyan and magenta neon signs, holographic billboards, and gritty cybernetic enhancements.",
        "tags": [
            "Neon",
            "High Tech Low Life",
            "Cybernetic",
            "Hologram",
            "Dystopian"
        ]
    },
    "Dadaism": {
        "cat": "Counterculture & Raw",
        "era": "1916 – 1924",
        "desc": "Anti-art absurdity, irrational photomontage, nonsense typography, and deliberate mockery of conventional social and artistic values.",
        "tags": [
            "Anti-Art",
            "Absurd",
            "Photomontage",
            "Rebellious",
            "Surreal"
        ]
    },
    "Dark Mode & High-Contrast Glow": {
        "cat": "Digital & UI",
        "era": "2018 – Present",
        "desc": "Deep pitch obsidian backgrounds paired with vivid neon edge highlights, electric luminescence, and ultra-readable high contrast interfaces.",
        "tags": [
            "OLED Black",
            "Neon Glow",
            "Sleek",
            "High Contrast",
            "Cyber Interface"
        ]
    },
    "De Stijl & Neoplasticism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1917 – 1931",
        "desc": "Rigid black perpendicular grid lines intersecting asymmetrical rectangles of pure primary colors (red, yellow, blue) and clean white space.",
        "tags": [
            "Piet Mondrian",
            "Primary Colors",
            "Orthogonal",
            "Pure Form",
            "Grid"
        ]
    },
    "Deconstructivism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1980s – Present",
        "desc": "Fragmentation of form, non-rectilinear shapes, dynamic visual instability, and distorted surfaces that defy conventional structural logic.",
        "tags": [
            "Frank Gehry",
            "Fragmented",
            "Angular",
            "Dynamic Instability",
            "Architectural"
        ]
    },
    "Dieselpunk & Decopunk": {
        "cat": "Sci-Fi & Futurism",
        "era": "1920s – 1950s Retrofuturism",
        "desc": "Locomotives clad in riveted chrome, heavy combustion engines, art deco aerodynamic streamliners, and industrial war-era machinery.",
        "tags": [
            "Riveted Steel",
            "Locomotive",
            "Combustion",
            "Art Deco Sci-Fi",
            "Heavy Metal"
        ]
    },
    "Doodle & Conceptual Sketch": {
        "cat": "Illustration & 3D",
        "era": "Contemporary",
        "desc": "Whimsical pen-and-ink doodles, stream-of-consciousness scribbles, spontaneous brainstorm sketches, and playful handwritten marginalia.",
        "tags": [
            "Scribble",
            "Spontaneous",
            "Pen & Ink",
            "Whimsical",
            "Notebook"
        ]
    },
    "Editorial": {
        "cat": "Modernism & Avant-Garde",
        "era": "Mid-20th Century – Present",
        "desc": "High-fashion typographic sophistication, stark negative space, haute couture photography, and exquisite serif titling layouts.",
        "tags": [
            "High Fashion",
            "Vogue",
            "Serif Typography",
            "Luxury",
            "Editorial Grid"
        ]
    },
    "Filigree & Guilloché": {
        "cat": "Art History & Classic",
        "era": "18th – 19th Century",
        "desc": "Hypnotic geometric engine-turned rosettes, intricate security bank-note guilloché curves, and delicate lace-like metallic scrollwork.",
        "tags": [
            "Banknote",
            "Geometric Rosette",
            "Delicate",
            "Ornate",
            "Engraved"
        ]
    },
    "Flat Design": {
        "cat": "Digital & UI",
        "era": "2010 – 2015",
        "desc": "Rejection of skeuomorphic gloss in favor of crisp 2D planes, bold solid color palettes, generous whitespace, and pure minimalist iconography.",
        "tags": [
            "2D",
            "Minimalist",
            "Solid Colors",
            "Clean",
            "Windows Metro"
        ]
    },
    "Fluent Design": {
        "cat": "Digital & UI",
        "era": "2017 – Present",
        "desc": "Microsoft's design language built on five pillars: Light, Depth, Motion, Material (acrylic blur), and Scale, bringing physical depth to digital surfaces.",
        "tags": [
            "Acrylic",
            "Translucency",
            "Windows 11",
            "Depth & Light",
            "Modern UI"
        ]
    },
    "Frutiger Aero": {
        "cat": "Digital & UI",
        "era": "2004 – 2013",
        "desc": "Glossy water droplets, auroras, tropical fish, lens flares, glass skeuomorphism, and optimistic eco-futurism typical of Windows Vista and early iOS.",
        "tags": [
            "Windows Vista",
            "Water Bubbles",
            "Eco-Futurism",
            "Glossy Glass",
            "Nostalgia"
        ]
    },
    "Futurism (Historical)": {
        "cat": "Modernism & Avant-Garde",
        "era": "1909 – 1944",
        "desc": "Italian movement obsessed with dynamic speed, roaring locomotives, explosive kinetic vectors, and the aggressive thrill of the machine age.",
        "tags": [
            "Speed",
            "Kinetic Energy",
            "Machine Age",
            "Italian Avant-Garde",
            "Motion"
        ]
    },
    "Futuristic": {
        "cat": "Sci-Fi & Futurism",
        "era": "Contemporary Speculative",
        "desc": "Ultra-clean white curves, floating holographic user interfaces, parametric spatial architecture, and sleek advanced technology.",
        "tags": [
            "Sci-Fi",
            "Holographic",
            "Curvilinear",
            "Advanced Tech",
            "Parametric"
        ]
    },
    "Glasgow Style": {
        "cat": "Art History & Classic",
        "era": "1890s – 1910s",
        "desc": "Charles Rennie Mackintosh's Scottish Art Nouveau variant with elongated vertical geometry, stylized roses, and Celtic mythical motifs.",
        "tags": [
            "Mackintosh",
            "Scottish Art Nouveau",
            "Verticality",
            "Stylized Rose",
            "Celtic"
        ]
    },
    "Glass Morphism": {
        "cat": "Digital & UI",
        "era": "2020 – Present",
        "desc": "Multi-layered frosted glass panels, background backdrop blur, iridescent borders, and semi-transparent depth creating spatial hierarchy.",
        "tags": [
            "Frosted Glass",
            "Backdrop Blur",
            "Translucent",
            "Spatial Depth",
            "Modern UI"
        ]
    },
    "Glassmorphism": {
        "cat": "Digital & UI",
        "era": "2020 – Present",
        "desc": "Vivid colorful backgrounds showing through frosted glass cards, subtle hairline rim lighting, and elegant floating depth.",
        "tags": [
            "Glass UI",
            "Blur",
            "Light Borders",
            "Translucent Cards",
            "iOS Style"
        ]
    },
    "Gothic Revival": {
        "cat": "Art History & Classic",
        "era": "Mid-18th – 19th Century",
        "desc": "Romantic resurrection of medieval pointed lancet arches, ribbed vaults, dark ornate tracery, and cathedral stained-glass grandeur.",
        "tags": [
            "Lancet Arch",
            "Cathedral",
            "Ribbed Vaults",
            "Ornate Tracery",
            "Medieval"
        ]
    },
    "Gothic": {
        "cat": "Art History & Classic",
        "era": "12th – 16th Century",
        "desc": "Monumental stone cathedrals soaring towards the heavens, glowing rose windows, flying buttresses, and solemn spiritual grandeur.",
        "tags": [
            "Rose Window",
            "Cathedral",
            "Medieval",
            "Gothic Architecture",
            "Spires"
        ]
    },
    "Grunge": {
        "cat": "Counterculture & Raw",
        "era": "1990s",
        "desc": "Distressed paper textures, cracked photocopier grain, splattered ink, raw underground typography, and gritty anti-establishment aesthetics.",
        "tags": [
            "Distressed",
            "Photocopy Grain",
            "David Carson",
            "Raw",
            "Alternative Rock"
        ]
    },
    "Handwritten & Hand-Lettering": {
        "cat": "Illustration & 3D",
        "era": "Timeless / Contemporary",
        "desc": "Expressive calligraphic brush scripts, organic imperfect flourishes, hand-drawn typography with distinct warmth and artisanal soul.",
        "tags": [
            "Calligraphy",
            "Brush Script",
            "Handcrafted",
            "Flourishes",
            "Artisanal"
        ]
    },
    "Handwritten": {
        "cat": "Illustration & 3D",
        "era": "Timeless",
        "desc": "Casual spontaneous script, cursive ink strokes, and personal handwriting aesthetic conveying authentic human connection.",
        "tags": [
            "Cursive",
            "Personal",
            "Ink",
            "Warm",
            "Organic"
        ]
    },
    "Infographic & Data Vis": {
        "cat": "Digital & UI",
        "era": "Modern & Contemporary",
        "desc": "Quantitative visual storytelling featuring elegant chord diagrams, layered maps, proportional geometries, and chromatic data hierarchies.",
        "tags": [
            "Data Visualization",
            "Information Design",
            "Charts",
            "Precision",
            "Analytics"
        ]
    },
    "Isometric Design": {
        "cat": "Illustration & 3D",
        "era": "1980s – Present",
        "desc": "Non-converging parallel perspective at 30-degree angles displaying intricate mini worlds, voxel architecture, and cutaway dioramas.",
        "tags": [
            "Isometric",
            "30-Degree Grid",
            "Diorama",
            "Cutaway",
            "Clean 3D"
        ]
    },
    "Kinetic Typography": {
        "cat": "Digital & UI",
        "era": "2010s – Present",
        "desc": "Animated expressive letterforms that stretch, ripple, twist, and pulsate with rhythm, emotion, and temporal momentum.",
        "tags": [
            "Motion Type",
            "Expressive",
            "Dynamic",
            "Rhythmic",
            "Experimental Type"
        ]
    },
    "Linocut & Woodcut": {
        "cat": "Art History & Classic",
        "era": "15th Century – Present",
        "desc": "Relief printmaking aesthetics with bold gouged negative cuts, raw ink textures, high contrast woodgrain, and folkloric vigor.",
        "tags": [
            "Relief Print",
            "Gouged Lines",
            "Woodblock",
            "Hand Inked",
            "Artisanal"
        ]
    },
    "Low-Poly 3D": {
        "cat": "Illustration & 3D",
        "era": "1990s – Present",
        "desc": "Stylized 3D geometry rendered with minimal flat-shaded polygonal facets, crisp angular edges, and nostalgic low-resolution charm.",
        "tags": [
            "Polygonal",
            "Flat Shading",
            "Faceted",
            "Geometric 3D",
            "Stylized"
        ]
    },
    "Mannerism": {
        "cat": "Art History & Classic",
        "era": "1520 – 1600",
        "desc": "Late Renaissance art characterized by elongated human proportions, theatrical poses, discordant pastel hues, and sophisticated artificial elegance.",
        "tags": [
            "Elongated",
            "Late Renaissance",
            "Theatrical Pose",
            "Elegance",
            "Mannerist"
        ]
    },
    "Material Design": {
        "cat": "Digital & UI",
        "era": "2014 – Present",
        "desc": "Google's digital design system inspired by the tactile physics of paper and ink, featuring cast drop shadows, responsive ripples, and bold color surfaces.",
        "tags": [
            "Google",
            "Paper & Ink",
            "Elevation Shadows",
            "Responsive",
            "Card UI"
        ]
    },
    "Maximalism": {
        "cat": "Counterculture & Raw",
        "era": "Timeless / 2020s Revival",
        "desc": "More is more: sensory overload, clashing vibrant patterns, dense collage layers, eclectic embellishments, and lavish visual extravagance.",
        "tags": [
            "More Is More",
            "Extravagance",
            "Dense Patterns",
            "Vibrant",
            "Ornamental"
        ]
    },
    "Memphis Milano": {
        "cat": "Retro & Vintage",
        "era": "1981 – 1987",
        "desc": "Ettore Sottsass's post-modern Italian collective featuring squiggle patterns, pastel laminates, geometric asymmetry, and joyous playful rebellion.",
        "tags": [
            "Ettore Sottsass",
            "Squiggles",
            "Pastel Geometries",
            "80s Design",
            "Playful"
        ]
    },
    "Mid-Century Modern": {
        "cat": "Retro & Vintage",
        "era": "1945 – 1969",
        "desc": "Clean sculptural silhouettes, warm teak wood, atomic starbursts, organic curves, and seamless indoor-outdoor architectural elegance.",
        "tags": [
            "Eames",
            "Teak Wood",
            "Organic Curves",
            "Functional",
            "Warm Minimalist"
        ]
    },
    "Minimalism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1960s – Present",
        "desc": "Radical reduction to essential elements: expansive negative space, monochromatic purity, precise proportions, and tranquil visual silence.",
        "tags": [
            "Less Is More",
            "Negative Space",
            "Clean",
            "Monochrome",
            "Pure Form"
        ]
    },
    "Modular Typography": {
        "cat": "Modernism & Avant-Garde",
        "era": "1970s – Present",
        "desc": "Systematic typographic letterforms constructed from standardized modular grid units, geometric arcs, and mechanical building blocks.",
        "tags": [
            "Grid Type",
            "Modular",
            "Constructed Letters",
            "Geometric",
            "Systemic"
        ]
    },
    "Neo-Brutalism (Web)": {
        "cat": "Digital & UI",
        "era": "2021 – Present",
        "desc": "Web design trend featuring stark black outlines (stroke 2px+), raw un-blurred drop shadows, vivid pop colors, and quirky unapologetic layouts.",
        "tags": [
            "Hard Shadows",
            "Black Outlines",
            "Pop Colors",
            "Figma Style",
            "Bold Web"
        ]
    },
    "Neoclassical": {
        "cat": "Art History & Classic",
        "era": "Mid-18th – Early 19th Century",
        "desc": "Revival of classical Antiquity characterized by sober symmetry, noble simplicity, stoic mythological heroes, and architectural order.",
        "tags": [
            "Antiquity",
            "Symmetry",
            "Stoic",
            "Noble Simplicity",
            "Marble Columns"
        ]
    },
    "New Wave Typography": {
        "cat": "Counterculture & Raw",
        "era": "Late 1970s – 1980s",
        "desc": "Wolfgang Weingart's rebellion against rigid Swiss typography, featuring stepped letter spacing, chaotic underlines, collaged half-tones, and energetic rhythm.",
        "tags": [
            "Wolfgang Weingart",
            "Punk Swiss",
            "Stepped Spacing",
            "Energetic",
            "Postmodern Type"
        ]
    },
    "Op Art": {
        "cat": "Modernism & Avant-Garde",
        "era": "1960s",
        "desc": "Optical illusion art using high-contrast black-and-white geometric moiré patterns that generate perceptions of vibration, pulsing movement, and warp.",
        "tags": [
            "Optical Illusion",
            "Moiré",
            "Black & White",
            "Vibrating",
            "Perceptual"
        ]
    },
    "Organic Modernism": {
        "cat": "Retro & Vintage",
        "era": "1950s – Present",
        "desc": "Harmonious union of modernist functionalism with fluid bio-morphic curves, sculpted timber, river stones, and natural organic materials.",
        "tags": [
            "Biomorphic",
            "Sculpted Wood",
            "Fluid Curves",
            "Warm Natural",
            "Architecture"
        ]
    },
    "Origami & Faceted Fold": {
        "cat": "Illustration & 3D",
        "era": "Ancient Japanese / Modern 3D",
        "desc": "Crisp geometric creased paper planes, triangular facets, cast folded shadows, and meditative Japanese paper-folding precision.",
        "tags": [
            "Origami",
            "Faceted",
            "Creased Paper",
            "Geometric Folds",
            "Shadows"
        ]
    },
    "Papercut & Layered Paper": {
        "cat": "Illustration & 3D",
        "era": "Traditional Craft / Contemporary UI",
        "desc": "Multi-tiered diorama cutouts with realistic drop shadows between layers, creating dimensional depth, silhouette narratives, and storybook charm.",
        "tags": [
            "Papercut",
            "Layered Depth",
            "Diorama",
            "Drop Shadows",
            "Storybook"
        ]
    },
    "Pixel Art (8-Bit & 16-Bit)": {
        "cat": "Illustration & 3D",
        "era": "1980s – 1990s Gaming Era",
        "desc": "Deliberately placed individual raster pixels, limited retro color palettes, dithering gradients, and golden age video game nostalgia.",
        "tags": [
            "8-Bit",
            "16-Bit",
            "Sprites",
            "Arcade",
            "Dithering"
        ]
    },
    "Pixel Art": {
        "cat": "Illustration & 3D",
        "era": "1980s – Present",
        "desc": "Micro-precision grid pixel craftsmanship capturing nostalgic worlds, expressive character sprites, and digital isometric landscapes.",
        "tags": [
            "Pixel Grid",
            "Retro Gaming",
            "Sprites",
            "Nostalgia",
            "Chiptune"
        ]
    },
    "Plakatstil": {
        "cat": "Modernism & Avant-Garde",
        "era": "1905 – 1915",
        "desc": "Early German poster style: radical simplicity showing only a single prominent product illustration, bold flat colors, and the brand name.",
        "tags": [
            "German Poster",
            "Lucian Bernhard",
            "Bold Flat Colors",
            "Graphic Punch",
            "Early Ad"
        ]
    },
    "Postmodernism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1970s – 1990s",
        "desc": "Playful irony, historical quotation, eclecticism, bright clashing palettes, and intentional subversion of modernist dogma.",
        "tags": [
            "Irony",
            "Eclectic",
            "Pastel & Neon",
            "Architectural",
            "Deconstructive"
        ]
    },
    "Psychedelic": {
        "cat": "Counterculture & Raw",
        "era": "1960s Counterculture",
        "desc": "Vibrating complementary colors, melting liquid typography, kaleidoscopic mandalas, and mind-expanding visual hallucinations of the Summer of Love.",
        "tags": [
            "Vibrating Colors",
            "Melting Type",
            "Kaleidoscope",
            "Summer of Love",
            "Trippy"
        ]
    },
    "Punk & Zine": {
        "cat": "Counterculture & Raw",
        "era": "Mid-1970s – 1980s",
        "desc": "DIY cut-and-paste ransom note typography, high-contrast photocopier halftone noise, safety pin motifs, and raw anti-corporate fury.",
        "tags": [
            "DIY Zine",
            "Ransom Note",
            "Photocopy Noise",
            "Raw Rebellion",
            "Sex Pistols"
        ]
    },
    "Push Pin Style": {
        "cat": "Retro & Vintage",
        "era": "1950s – 1970s",
        "desc": "Milton Glaser and Seymour Chwast's influential studio blending Art Nouveau curves, historic pastiche, witty illustration, and vibrant ink outlines.",
        "tags": [
            "Milton Glaser",
            "Push Pin Studios",
            "Witty Illustration",
            "Warm Colors",
            "Graphic"
        ]
    },
    "Rave & Acid House": {
        "cat": "Counterculture & Raw",
        "era": "Late 1980s – 1990s",
        "desc": "Blinding neon yellow smiley faces, psychedelic fractal swirls, strobing typography, day-glo flyers, and euphoric warehouse party energy.",
        "tags": [
            "Acid House",
            "Smiley Face",
            "Day-Glo Neon",
            "Warehouse Rave",
            "Euphoric"
        ]
    },
    "Renaissance": {
        "cat": "Art History & Classic",
        "era": "14th – 17th Century",
        "desc": "Mathematical linear perspective, humanistic anatomical mastery, sfumato blending, harmonious balance, and golden age Florentine grace.",
        "tags": [
            "Da Vinci",
            "Linear Perspective",
            "Sfumato",
            "Humanism",
            "Florentine"
        ]
    },
    "Risograph (Riso)": {
        "cat": "Counterculture & Raw",
        "era": "1980s – Present",
        "desc": "Soy-ink duplicator aesthetic with delightful misregistration errors, tactile paper tooth, vibrant semi-transparent fluorescent inks, and halftone dithers.",
        "tags": [
            "Riso Print",
            "Misregistration",
            "Soy Ink",
            "Fluorescent Pink",
            "Halftone"
        ]
    },
    "Rococo": {
        "cat": "Art History & Classic",
        "era": "1730s – 1770s",
        "desc": "Whimsical pastel frivolity, seashell curves, gilded asymmetric scrollwork, romantic pastoral scenes, and delicate aristocratic luxury.",
        "tags": [
            "Pastel",
            "Seashell Scroll",
            "Gilded",
            "Frivolous",
            "Aristocratic"
        ]
    },
    "Romanesque": {
        "cat": "Art History & Classic",
        "era": "1000 – 1150 AD",
        "desc": "Heavy stone masonry, semicircular barrel arches, thick defensive castle walls, illuminated monastic manuscripts, and solemn spiritual fortitude.",
        "tags": [
            "Barrel Vault",
            "Medieval Masonry",
            "Thick Walls",
            "Monastic",
            "Ancient"
        ]
    },
    "Romanticism": {
        "cat": "Art History & Classic",
        "era": "Late 18th – Mid-19th Century",
        "desc": "Glorification of sublime nature, untamed storms, brooding emotional wanderers, tempestuous seas, and heroic human spirit.",
        "tags": [
            "Sublime",
            "Dramatic Nature",
            "Caspar David Friedrich",
            "Emotional",
            "Atmospheric"
        ]
    },
    "Scrollytelling & Kinetic UI": {
        "cat": "Digital & UI",
        "era": "2018 – Present",
        "desc": "Immersive narrative web experiences driven by scroll position, choreographing 3D models, smooth camera transitions, and dynamic typography.",
        "tags": [
            "Scroll Interaction",
            "Storytelling",
            "Choreographed",
            "Web Experience",
            "Motion"
        ]
    },
    "Skate & Surf Graphics": {
        "cat": "Counterculture & Raw",
        "era": "1980s – 1990s",
        "desc": "Jim Phillips-style screaming hands, rebellious cartoon skulls, deck airbrushing, tropical sunbursts, and California street attitude.",
        "tags": [
            "Skate Deck",
            "Jim Phillips",
            "California",
            "Screaming Hand",
            "Streetwear"
        ]
    },
    "Skeuomorphism": {
        "cat": "Digital & UI",
        "era": "2007 – 2012 (Early iOS/macOS)",
        "desc": "Digital interfaces mimicking real-world textures: stitched leather, brushed aluminum dials, glossy glass reflections, and green felt tables.",
        "tags": [
            "Stitched Leather",
            "Brushed Metal",
            "Glossy Bevels",
            "Real Textures",
            "Steve Jobs Era"
        ]
    },
    "Socialist Realism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1930s – 1960s",
        "desc": "Heroic workers, muscular wheat farmers, monumental factory chimneys, and optimistic socialist propaganda rendered in dramatic figurative style.",
        "tags": [
            "Propaganda",
            "Heroic Figure",
            "Monumental",
            "Industrial Worker",
            "Dramatic"
        ]
    },
    "Solarpunk": {
        "cat": "Sci-Fi & Futurism",
        "era": "2010s – Present",
        "desc": "Eco-optimistic vision blending renewable solar/wind technology, Art Nouveau stained glass, lush vertical rooftop gardens, and community harmony.",
        "tags": [
            "Eco-Optimism",
            "Solar Energy",
            "Lush Greens",
            "Stained Glass",
            "Sustainable Sci-Fi"
        ]
    },
    "Spatial UI": {
        "cat": "Digital & UI",
        "era": "2023 – Present (Vision Pro Era)",
        "desc": "Floating spatial glass panels in 3D physical environment, dynamic ambient shadows cast into real rooms, eye-tracking glows, and spatial depth.",
        "tags": [
            "VisionOS",
            "Spatial Computing",
            "Ambient Glass",
            "Volumetric",
            "3D UI"
        ]
    },
    "Steampunk": {
        "cat": "Sci-Fi & Futurism",
        "era": "19th Century Victorian Retrofuturism",
        "desc": "Gleaming brass gears, copper steam pipes, clockwork mechanisms, leather aviator goggles, and airships navigating Victorian skies.",
        "tags": [
            "Brass & Copper",
            "Gears",
            "Steam Powered",
            "Clockwork",
            "Victorian Sci-Fi"
        ]
    },
    "Stippling & Pointillism": {
        "cat": "Art History & Classic",
        "era": "Late 19th Century – Present",
        "desc": "Painstakingly rendered compositions formed from thousands of distinct ink dots or unmixed color points that optical-blend in the viewer's eye.",
        "tags": [
            "Georges Seurat",
            "Ink Dots",
            "Pointillism",
            "Textural",
            "Optical Blend"
        ]
    },
    "Streamline Moderne": {
        "cat": "Retro & Vintage",
        "era": "1930s",
        "desc": "Late Art Deco emphasizing long aerodynamic horizontal lines, bullet-nosed locomotives, nautical portholes, and chrome aerodynamic speed.",
        "tags": [
            "Aerodynamic",
            "Bullet Train",
            "Horizontal Speedlines",
            "Chrome",
            "Nautical"
        ]
    },
    "Suprematism": {
        "cat": "Modernism & Avant-Garde",
        "era": "1913 – 1920s",
        "desc": "Kazimir Malevich's quest for zero form: floating pure geometric squares, circles, and crosses suspended in infinite white space.",
        "tags": [
            "Kazimir Malevich",
            "Black Square",
            "Zero Form",
            "Pure Geometry",
            "Spiritual"
        ]
    },
    "Surreal Design": {
        "cat": "Modernism & Avant-Garde",
        "era": "1920s – Present",
        "desc": "Salvador Dalí-inspired dream logic, melting clocks, paradoxical gravity, floating metaphysical eyeballs, and subconscious symbolism.",
        "tags": [
            "Salvador Dali",
            "Dream Logic",
            "Paradoxical",
            "Metaphysical",
            "Subconscious"
        ]
    },
    "Swiss Design": {
        "cat": "Modernism & Avant-Garde",
        "era": "1950s (International Typographic Style)",
        "desc": "Objective mathematical grid systems, asymmetrical layouts, flush-left rag-right Helvetica typography, and pure functional clarity.",
        "tags": [
            "Helvetica",
            "Grid System",
            "Josef Müller-Brockmann",
            "Clarity",
            "International Style"
        ]
    },
    "Swiss Grit": {
        "cat": "Counterculture & Raw",
        "era": "Contemporary / 2020s",
        "desc": "Collision of precise Swiss grid typography with raw distressed photocopier grime, ripped tape, halftone noise, and street-level weathering.",
        "tags": [
            "Swiss Grid",
            "Distressed Texture",
            "Halftone Noise",
            "Grime",
            "Post-Modern Swiss"
        ]
    },
    "Synthwave & Outrun": {
        "cat": "Sci-Fi & Futurism",
        "era": "1980s Retro-Electro",
        "desc": "Neon wireframe horizon grids, glowing purple sunsets, wireframe sports cars, palm tree silhouettes, and 80s analog synthesizer nostalgia.",
        "tags": [
            "Outrun",
            "Neon Grid",
            "Purple Sunset",
            "Synth Pop",
            "80s Cyber"
        ]
    },
    "Trompe-l'œil": {
        "cat": "Art History & Classic",
        "era": "Antiquity – Present",
        "desc": "French for 'deceive the eye': ultra-convincing optical illusions that make flat painted surfaces appear three-dimensional and bursting into reality.",
        "tags": [
            "Deceive the Eye",
            "Optical Illusion",
            "Photorealistic Depth",
            "Architectural",
            "Baroque"
        ]
    },
    "Ukiyo-e & Japonisme": {
        "cat": "Art History & Classic",
        "era": "17th – 19th Century (Edo Period)",
        "desc": "'Pictures of the floating world': Japanese woodblock prints with flat colors, bold outlines, serene Mount Fuji vistas, and dynamic breaking waves.",
        "tags": [
            "Hokusai",
            "Great Wave",
            "Woodblock Print",
            "Edo Period",
            "Japonisme"
        ]
    },
    "Vaporwave": {
        "cat": "Sci-Fi & Futurism",
        "era": "2010s Internet Subculture",
        "desc": "Pastel pink and cyan nostalgia, Greco-Roman marble busts, Windows 95 UI dialogs, glitch art, Arizona green tea cherry blossoms, and slowed-down muzak.",
        "tags": [
            "Windows 95",
            "Marble Bust",
            "Pink & Cyan",
            "Glitch",
            "Mall Nostalgia"
        ]
    },
    "Victorian Style": {
        "cat": "Retro & Vintage",
        "era": "1837 – 1901",
        "desc": "Opulent romanticism, complex engraved scrollwork, ornamental typography with ornate drop caps, dark velvet tones, and high empire elegance.",
        "tags": [
            "Ornate Typography",
            "Engraving",
            "Velvet",
            "Gilded",
            "19th Century"
        ]
    },
    "Vienna Secession": {
        "cat": "Art History & Classic",
        "era": "1897 – 1905",
        "desc": "Gustav Klimt's golden phase, shimmering gold leaf mosaics, organic geometric patterns, and sensual Viennese Jugendstil rebellion.",
        "tags": [
            "Gustav Klimt",
            "The Kiss",
            "Gold Leaf Mosaic",
            "Jugendstil",
            "Sensual Pattern"
        ]
    },
    "Vintage & Heritage": {
        "cat": "Retro & Vintage",
        "era": "Late 19th – Mid 20th Century",
        "desc": "Aged sepia patinas, heritage badge crests, apothecary labels, hand-tooled typography, and timeless enduring Americana craftsmanship.",
        "tags": [
            "Heritage Badge",
            "Sepia Patina",
            "Apothecary",
            "Craftsmanship",
            "Rustic"
        ]
    },
    "Voxel Art": {
        "cat": "Illustration & 3D",
        "era": "2000s – Present",
        "desc": "Three-dimensional pixels (volumetric pixels) creating charming cubic worlds, dioramas, and characters reminiscent of Minecraft and MagicaVoxel.",
        "tags": [
            "Voxel",
            "3D Pixel",
            "MagicaVoxel",
            "Cubic",
            "Diorama"
        ]
    },
    "Wayfinding & Pictographic": {
        "cat": "Digital & UI",
        "era": "1960s – Present",
        "desc": "Otis airport pictograms, universally understood sign systems, bold high-contrast directional arrows, and international public iconography.",
        "tags": [
            "Pictogram",
            "Signage",
            "Universal Symbols",
            "Airport UI",
            "Iconic"
        ]
    },
    "Y2K Design": {
        "cat": "Retro & Vintage",
        "era": "Late 1990s – Early 2000s",
        "desc": "Millennium optimism, metallic iridescent silver, blobitecture, translucent inflatable plastic, chunky techno fonts, and cyber-pop exuberance.",
        "tags": [
            "Millennium Bug",
            "Iridescent Silver",
            "Blobitecture",
            "Techno Fonts",
            "Late 90s Cyber"
        ]
    },
    "Collage Art": {
        "cat": "Counterculture & Raw",
        "era": "Modern & Contemporary",
        "desc": "Hand-torn paper edges, photographic juxtapositions, retro print cutouts, and multi-layered textured surrealist compositions.",
        "tags": [
            "Torn Paper",
            "Cutouts",
            "Surreal",
            "Texture",
            "Layered Collage"
        ]
    },
    "Graffiti": {
        "cat": "Counterculture & Raw",
        "era": "1970s – Present",
        "desc": "Wildstyle spray can lettering, bold aerosol drips, vibrant urban street murals, sharp arrows, and energetic underground hip-hop culture.",
        "tags": [
            "Street Art",
            "Spray Paint",
            "Wildstyle",
            "Aerosol Drips",
            "Urban"
        ]
    },
    "Pop Art": {
        "cat": "Counterculture & Raw",
        "era": "1950s – 1960s",
        "desc": "Andy Warhol and Roy Lichtenstein's revolution: comic book Ben-Day dots, mass media consumer icons, silk-screened vibrant repetitions, and irony.",
        "tags": [
            "Andy Warhol",
            "Ben-Day Dots",
            "Lichtenstein",
            "Screenprint",
            "Consumer Pop"
        ]
    },
    "Retro": {
        "cat": "Retro & Vintage",
        "era": "1970s – 1980s",
        "desc": "Warm avocado green, mustard yellow, burnt orange stripes, disco curves, groovy typography, and warm nostalgic analog fuzz.",
        "tags": [
            "Groovy",
            "Orange & Mustard",
            "Disco Stripes",
            "Warm Nostalgia",
            "70s Vibes"
        ]
    },
    "Vector Art": {
        "cat": "Illustration & 3D",
        "era": "1990s – Present",
        "desc": "Infinitely scalable Bézier curves, razor-sharp clean outlines, vibrant gradient meshes, and crisp modern digital vector illustration.",
        "tags": [
            "Bézier Curves",
            "Scalable",
            "Clean Lines",
            "Illustrator",
            "Sharp Vector"
        ]
    },
    "Aboriginal Dot Art (Papunya Tula)": {
        "cat": "Fine Art & Tradition",
        "era": "1970s – Present",
        "desc": "Sacred indigenous Australian visual storytelling featuring intricate concentric acrylic dotting, earth pigments, aerial topographies, and ancestral Dreamtime symbols.",
        "tags": [
            "Dot Art",
            "Papunya Tula",
            "Dreamtime",
            "Indigenous Australian",
            "Earth Pigments"
        ]
    },
    "Anaglyph 3D (Red-Cyan)": {
        "cat": "Retro & Vintage",
        "era": "1950s – 1980s",
        "desc": "Stereoscopic chromatic aberration offsetting red and cyan channels to create retro cinematic depth illusion and striking graphic fringing.",
        "tags": [
            "Anaglyph",
            "Stereoscopic 3D",
            "Red-Cyan",
            "Chromatic Aberration",
            "Retro Cinema"
        ]
    },
    "Antique Cartography (Portolan Style)": {
        "cat": "Fine Art & Tradition",
        "era": "14th – 17th Century",
        "desc": "Hand-inked nautical charts featuring intricate navigational rhumb line networks, ornate compass roses, aged parchment textures, and mythical sea monsters.",
        "tags": [
            "Cartography",
            "Portolan Chart",
            "Rhumb Lines",
            "Compass Rose",
            "Aged Parchment"
        ]
    },
    "Art Brut & Outsider Art": {
        "cat": "Counterculture & Raw",
        "era": "1940s – Present",
        "desc": "Raw, uninhibited visual expression created outside academic artistic traditions, marked by obsessive detailing, psychiatric intuition, and primal spontaneity.",
        "tags": [
            "Art Brut",
            "Outsider Art",
            "Raw Expression",
            "Jean Dubuffet",
            "Obsessive Pattern"
        ]
    },
    "Avant-Garde Couture (Antwerp Six & Rei Kawakubo)": {
        "cat": "Fashion & Lifestyle",
        "era": "1980s – Present",
        "desc": "Radical architectural fashion deconstruction featuring asymmetric draping, monochromatic sculptural silhouettes, raw fraying hems, and anti-conventional tailoring.",
        "tags": [
            "Avant-Garde Fashion",
            "Deconstructivism",
            "Rei Kawakubo",
            "Antwerp Six",
            "Sculptural Silhouette"
        ]
    },
    "Azulejo (Iberian Ceramic Tile)": {
        "cat": "Craft & Materiality",
        "era": "16th – 18th Century",
        "desc": "Glazed ceramic tilework characterized by cobalt blue and white tin-glazed maiolica patterns, geometric arabesques, and historic Portuguese narrative murals.",
        "tags": [
            "Azulejo",
            "Cobalt Blue",
            "Ceramic Tile",
            "Iberian Craft",
            "Tin-Glazed"
        ]
    },
    "Biedermeier": {
        "cat": "Architecture & Interior",
        "era": "1815 – 1848",
        "desc": "Central European middle-class domestic design emphasizing graceful unadorned walnut veneering, neoclassical simplicity, functional comfort, and bourgeois intimacy.",
        "tags": [
            "Biedermeier",
            "Walnut Veneer",
            "Central European",
            "Domestic Simplicity",
            "Neoclassical"
        ]
    },
    "Kidcore": {
        "cat": "Pop & Playful",
        "era": "1990s – Early 2000s Nostalgia",
        "desc": "Nostalgic, hyper-vibrant aesthetic celebrating childhood joy through primary color saturation, rainbow motifs, plastic toy textures, and innocent playfulness.",
        "tags": [
            "Kidcore",
            "Rainbow",
            "90s Toys",
            "Primary Colors",
            "Nostalgia"
        ]
    },
    "Blobitecture (Biomorphic Architecture)": {
        "cat": "Architecture & Interior",
        "era": "1990s – 2000s",
        "desc": "Amorphous, fluid organic architectural forms enabled by parametric CAD algorithms, resembling cellular structures, amoebas, and curvilinear aerodynamic skins.",
        "tags": [
            "Blobitecture",
            "Biomorphic",
            "Parametric CAD",
            "Curvilinear",
            "Future Architecture"
        ]
    },
    "Cluttercore": {
        "cat": "Fashion & Lifestyle",
        "era": "2020s – Present",
        "desc": "An unapologetically sentimental maximalism that embraces densely packed eclectic personal collections, layered vintage trinkets, crowded bookshelves, and curated sensory warmth.",
        "tags": [
            "Cluttercore",
            "Maximalist",
            "Eclectic Layering",
            "Sentimental",
            "Curated Chaos"
        ]
    },
    "Cyanotype & Sun Print": {
        "cat": "Fine Art & Tradition",
        "era": "1840s – Present",
        "desc": "Prussian blue monochrome photographic contact printing utilizing ferric ammonium citrate and sunlight to capture botanical silhouettes and delicate ghost-like exposures.",
        "tags": [
            "Cyanotype",
            "Prussian Blue",
            "Sun Print",
            "Photogram",
            "Botanical Silhouette"
        ]
    },
    "Cymatics (Sound Geometry)": {
        "cat": "Abstract & Modern",
        "era": "1960s – Present",
        "desc": "Physical modal vibrational phenomena made visible through resonant particulate patterns, generating immaculate harmonic concentric mandalas and sacred geometric interference.",
        "tags": [
            "Cymatics",
            "Modal Vibration",
            "Harmonic Mandala",
            "Acoustic Geometry",
            "Resonant Pattern"
        ]
    },
    "Delftware (Dutch Tin-Glazed)": {
        "cat": "Craft & Materiality",
        "era": "17th – 18th Century",
        "desc": "Iconic Netherlandish white tin-glazed earthenware painted with intricate cobalt blue chinoiserie landscapes, historic windmills, and delicate floral border ornamentation.",
        "tags": [
            "Delftware",
            "Cobalt Blue",
            "Tin-Glazed",
            "Dutch Pottery",
            "Chinoiserie"
        ]
    },
    "Empire Style (Napoleonic)": {
        "cat": "Architecture & Interior",
        "era": "1804 – 1815",
        "desc": "Monumental French decorative style celebrating imperial majesty with gilt-bronze ormolu mounts, rich mahogany, laurel wreaths, Egyptian revival sphinxes, and Napoleonic eagles.",
        "tags": [
            "Empire Style",
            "Napoleonic",
            "Ormolu Mounts",
            "Mahogany",
            "Imperial Grandeur"
        ]
    },
    "Fairycore": {
        "cat": "Pop & Playful",
        "era": "2010s – Present",
        "desc": "Dreamy pastoral fantasy aesthetics themed around enchanted forest folklore, translucent gossamer dragonfly wings, speckled toadstools, dappled sunbeams, and misty moss groves.",
        "tags": [
            "Fairycore",
            "Enchanted Forest",
            "Gossamer Wings",
            "Woodland",
            "Pastoral Fantasy"
        ]
    },
    "Festival & EDM Mainstage (Maximalist 3D)": {
        "cat": "3D & Immersive",
        "era": "2010s – Present",
        "desc": "Maximalist concert stage production boasting monumental kinetic LED totems, blinding laser arrays, pyro kinetics, and ultra-dense 3D psychedelic volumetric lighting.",
        "tags": [
            "EDM Festival",
            "Stage Production",
            "Volumetric Lasers",
            "Kinetic LED",
            "Maximalist 3D"
        ]
    },
    "Fruit Crate Label (California Agrarian)": {
        "cat": "Retro & Vintage",
        "era": "1880s – 1950s",
        "desc": "Lush multi-stone commercial chromolithography featuring romanticized agrarian sun-drenched orchards, bold vintage poster typography, and vibrant citrus fruit illustrations.",
        "tags": [
            "Fruit Crate Label",
            "Chromolithography",
            "California Agrarian",
            "Vintage Commercial",
            "Sun-Drenched"
        ]
    },
    "Gond Art (Central Indian Folk)": {
        "cat": "Fine Art & Tradition",
        "era": "Ancient – Present",
        "desc": "Indigenous Madhya Pradesh tribal folk art rendered with intricate rhythmic dotting, fine parallel hatching, vibrant natural pigments, and interconnected totemic nature spirits.",
        "tags": [
            "Gond Art",
            "Indian Folk Art",
            "Totemic",
            "Rhythmic Hatching",
            "Tribal Pattern"
        ]
    },
    "Halftone Newspaper & Tabloid": {
        "cat": "Print & Editorial",
        "era": "1920s – 1980s",
        "desc": "Gritty newsprint photojournalism composed of coarse halftone dot rasters, sensationally heavy slab-serif headlines, low-grade pulp paper grain, and smudged litho ink.",
        "tags": [
            "Halftone Dot",
            "Newsprint",
            "Tabloid Headline",
            "Pulp Texture",
            "Litho Ink"
        ]
    },
    "High-Tech Architecture (Pompidou & Structural Expressionism)": {
        "cat": "Architecture & Interior",
        "era": "1970s – 1990s",
        "desc": "Radical architectural movement exposing industrial skeletal mechanics, color-coded exterior utility piping, tubular steel trusses, glass elevators, and high-tensile engineering.",
        "tags": [
            "High-Tech",
            "Structural Expressionism",
            "Pompidou",
            "Steel Trusses",
            "Exposed Piping"
        ]
    },
    "Holographic & Iridescent Foil": {
        "cat": "3D & Immersive",
        "era": "1980s – Present",
        "desc": "Prismatic diffraction grating foil producing mesmerizing iridescent rainbow light shifts, metallic pearlescence, specular sheen, and futuristic tactile reflections.",
        "tags": [
            "Holographic",
            "Iridescent Foil",
            "Diffraction",
            "Prismatic Sheen",
            "Rainbow Metallic"
        ]
    },
    "Hyperpop & Dariacore": {
        "cat": "Counterculture & Raw",
        "era": "Late 2010s – Present",
        "desc": "Chaotic post-internet maximalist digital collage packed with blown-out compressed memes, anime screencaps, razor-sharp vector logos, acid hues, and hyper-kinetic glitch.",
        "tags": [
            "Hyperpop",
            "Dariacore",
            "Post-Internet",
            "Maximalist Collage",
            "Glitch Aesthetic"
        ]
    },
    "Indie Sleaze (Late 2000s)": {
        "cat": "Counterculture & Raw",
        "era": "2006 – 2012",
        "desc": "Raw hedonistic party flash photography, smeared eyeliner, vintage American Apparel lamé, blown-out digital camera flash, grainy polaroids, and electroclash grit.",
        "tags": [
            "Indie Sleaze",
            "Party Flash",
            "Electroclash",
            "Grainy Digital",
            "Lo-Fi Hedonism"
        ]
    },
    "Intarsia & Wood Marquetry": {
        "cat": "Craft & Materiality",
        "era": "Renaissance – Present",
        "desc": "Meticulous woodworking craft inlaying contrasting exotic timber veneers, burl grains, and stained woods to construct trompe-l'œil pictorial mosaics and geometric perspective.",
        "tags": [
            "Intarsia",
            "Wood Marquetry",
            "Timber Inlay",
            "Burl Grain",
            "Trompe-l'œil"
        ]
    },
    "Kente & West African Woven Geometry": {
        "cat": "Craft & Materiality",
        "era": "17th Century – Present",
        "desc": "Prestigious Ghanaian royal textile art woven in narrow interlocking silk and cotton strips, bearing profound philosophical proverbs through vibrant gold, green, and red geometric bands.",
        "tags": [
            "Kente Cloth",
            "Ghanaian Royalty",
            "Woven Strip",
            "Geometric Bands",
            "African Heritage"
        ]
    },
    "Kirlian Photography & Aura Glow": {
        "cat": "Abstract & Modern",
        "era": "1939 – 1970s New Age",
        "desc": "High-voltage photographic contact electrography revealing luminous corona discharge halos, neon bio-electric spark fringing, and mystical radiant silhouettes.",
        "tags": [
            "Kirlian Photography",
            "Corona Discharge",
            "Bio-Electric",
            "Aura Glow",
            "Electrography"
        ]
    },
    "Knolling & Flat-Lay Taxonomy": {
        "cat": "Minimalism & Clean",
        "era": "1987 – Present",
        "desc": "Obsessively organized flat-lay overhead photography arranging disassembled toolsets, gear, or parts in strict parallel 90-degree angular alignment on uniform neutral surfaces.",
        "tags": [
            "Knolling",
            "Flat-Lay",
            "90-Degree Alignment",
            "Organized Taxonomy",
            "Overhead Grid"
        ]
    },
    "Lenticular & Kinetic Moiré": {
        "cat": "3D & Immersive",
        "era": "1940s – Present",
        "desc": "Optical illusion printing combining interlaced micro-cylindrical lenticular ridges and overlapping line gratings to animate motion, depth morphing, and kinetic moiré interference.",
        "tags": [
            "Lenticular",
            "Kinetic Moiré",
            "Motion Illusion",
            "Interlaced Lens",
            "Optical Pattern"
        ]
    },
    "Letterpress & Debossed Craft": {
        "cat": "Print & Editorial",
        "era": "Mid-15th Century – Contemporary Revival",
        "desc": "Tactile relief printing utilizing antique cast metal type and heavy mechanical impression into plush 100% cotton rag stock, creating exquisite sculptural debossed shadows.",
        "tags": [
            "Letterpress",
            "Debossed Relief",
            "Cotton Stock",
            "Tactile Impression",
            "Metal Type"
        ]
    },
    "Light Academia": {
        "cat": "Fashion & Lifestyle",
        "era": "2010s – Present",
        "desc": "Sunlit romantic intellectualism characterized by linen shirts, beige cable-knits, classical Greek marble sculpture, sepia-toned classic literature, and warm afternoon study halls.",
        "tags": [
            "Light Academia",
            "Warm Neutral",
            "Classical Humanities",
            "Sunlit Library",
            "Linen & Knit"
        ]
    },
    "Marbled Paper (Ebru & Suminagashi)": {
        "cat": "Craft & Materiality",
        "era": "12th Century – Present",
        "desc": "Ancient aqueous surface design floating organic pigments on viscous sizing or water, combed into hypnotic swirling veins, peacock feather motifs, and transferred onto archival sheets.",
        "tags": [
            "Paper Marbling",
            "Ebru",
            "Suminagashi",
            "Swirling Veins",
            "Aqueous Pattern"
        ]
    },
    "Matchbox & Phillumeny Art": {
        "cat": "Retro & Vintage",
        "era": "1920s – 1970s",
        "desc": "Miniature commercial graphics printed in two or three spot inks on coarse unbleached pulp cardboard, featuring iconic mid-century folk, travel, and socialist safety illustrations.",
        "tags": [
            "Matchbox Art",
            "Phillumeny",
            "Spot Inks",
            "Miniature Label",
            "Mid-Century Graphic"
        ]
    },
    "Mermaidcore & Aquacore": {
        "cat": "Pop & Playful",
        "era": "2020s – Present",
        "desc": "Ethereal aquatic glamour immersed in seafoam greens, iridescent pearl luminescence, wet-look silk textures, scallop shell motifs, and shimmering oceanic reflections.",
        "tags": [
            "Mermaidcore",
            "Aquacore",
            "Seafoam Green",
            "Iridescent Pearl",
            "Oceanic Glamour"
        ]
    },
    "Metabolism (Japanese Post-War Architecture)": {
        "cat": "Architecture & Interior",
        "era": "1960s – 1970s",
        "desc": "Visionary Japanese architectural movement merging megastructure biomimicry with modular plug-in living capsules, raw exposed concrete, and organic urban regeneration.",
        "tags": [
            "Metabolism",
            "Kurokawa Capsule",
            "Plug-in Module",
            "Brutalist Concrete",
            "Megastructure"
        ]
    },
    "Microfiche & Archival Microfilm": {
        "cat": "Retro & Vintage",
        "era": "1960s – 1990s",
        "desc": "Archival library information retrieval aesthetic with luminous glowing green or amber CRT microfilm viewer projection, dark film borders, document grids, and tactile dust specs.",
        "tags": [
            "Microfiche",
            "Archival Film",
            "Microfilm Viewer",
            "CRT Green Glow",
            "Information Grid"
        ]
    },
    "Miniature Tilt-Shift Diorama": {
        "cat": "3D & Immersive",
        "era": "2000s – Present",
        "desc": "Optical selective-focus photography simulating miniature model scale through extreme razor-thin focal planes, creamy shallow depth-of-field blur, and toy-like hyper-saturation.",
        "tags": [
            "Tilt-Shift",
            "Miniature Diorama",
            "Selective Focus",
            "Toy Model Effect",
            "Shallow Depth"
        ]
    },
    "Ndebele Geometric Painting": {
        "cat": "Fine Art & Tradition",
        "era": "18th Century – Present",
        "desc": "Monumental South African mural tradition painted by Ndebele women, displaying razor-sharp black structural outlines filled with brilliant polychrome geometric symbols and modern motifs.",
        "tags": [
            "Ndebele Art",
            "South African Mural",
            "Geometric Polychrome",
            "Structural Outlines",
            "Esther Mahlangu"
        ]
    },
    "Neon Ferrofluid Crown": {
        "cat": "Abstract & Modern",
        "era": "Contemporary – Present",
        "desc": "Mesmerizing magnetic liquid physics generating sharp organic spike arrays, specular gloss black crowns, and iridescent bioluminescent neon edge highlights under neodymium fields.",
        "tags": [
            "Ferrofluid",
            "Magnetic Spikes",
            "Specular Gloss",
            "Neon Crown",
            "Fluid Physics"
        ]
    },
    "Normcore & Utilitarian Generic": {
        "cat": "Minimalism & Clean",
        "era": "2010s – Present",
        "desc": "Deliberately unpretentious anti-style embracing institutional beige, blank white tees, plain athletic sneakers, industrial safety typography, and ubiquitous everyday genericism.",
        "tags": [
            "Normcore",
            "Utilitarian",
            "Generic Design",
            "Anti-Fashion",
            "Industrial Plain"
        ]
    },
    "Old Money & Quiet Luxury": {
        "cat": "Fashion & Lifestyle",
        "era": "Classic Heritage – Present",
        "desc": "Subtle aristocratic understated wealth defined by logo-free bespoke tailoring, rich cream cashmere, heritage equestrian leather, polished mahogany, and generational refinement.",
        "tags": [
            "Old Money",
            "Quiet Luxury",
            "Cashmere Neutral",
            "Equestrian Heritage",
            "Understated Elegance"
        ]
    },
    "Oscilloscope & Vector Lissajous": {
        "cat": "Digital & UI",
        "era": "1950s – 1970s",
        "desc": "Phosphor CRT electron-beam vector graphics creating luminous green and cyan harmonic Lissajous waveforms, mathematical resonant curves, and continuous glow trails.",
        "tags": [
            "Oscilloscope",
            "Vector Waveform",
            "Lissajous Curve",
            "Phosphor Green",
            "CRT Electron Beam"
        ]
    },
    "Otomi (Mexican Folk Embroidery)": {
        "cat": "Craft & Materiality",
        "era": "1960s – Present",
        "desc": "Vibrant indigenous Tenango de Doria hand-embroidery featuring playful stylized woodland beasts, four-legged mythical fauna, and flora stitched in dense satin color blocks on muslin.",
        "tags": [
            "Otomi Embroidery",
            "Tenango",
            "Mexican Folk Craft",
            "Stylized Fauna",
            "Satin Stitch"
        ]
    },
    "Peranakan & Nyonya Ware": {
        "cat": "Craft & Materiality",
        "era": "19th – Early 20th Century",
        "desc": "Opulent Straits Chinese porcelain and shophouse architecture adorned with polychrome enameled peacocks, pink lotus blossoms, turquoise glazes, and intricate fretwork tiles.",
        "tags": [
            "Peranakan",
            "Nyonya Ware",
            "Straits Chinese",
            "Polychrome Porcelain",
            "Turquoise Glaze"
        ]
    },
    "Quilling & Paper Filigree": {
        "cat": "Craft & Materiality",
        "era": "Renaissance – Contemporary Revival",
        "desc": "Delicate papercraft art coiling, rolling, and pinching narrow paper strips into intricate dimensional scrolls, botanical filigree medallions, and tactile relief sculptures.",
        "tags": [
            "Paper Quilling",
            "Filigree",
            "Coiled Strips",
            "Tactile Papercraft",
            "Dimensional Relief"
        ]
    },
    "Receipt & Thermal Print Aesthetic": {
        "cat": "Digital & UI",
        "era": "1980s – Present",
        "desc": "Monochromatic heat-activated point-of-sale thermal paper graphics featuring jagged 8-dot print heads, barcode rasters, faux registration slips, and monospaced itemized tallies.",
        "tags": [
            "Thermal Print",
            "Receipt Aesthetic",
            "Point of Sale",
            "Dot-Matrix Monospace",
            "Barcode Raster"
        ]
    },
    "Royalcore & Regencycore": {
        "cat": "Fashion & Lifestyle",
        "era": "Late Georgian – Regency (1795–1837)",
        "desc": "Aristocratic courtly romanticism adorned with empire-waist silk ballgowns, ornate gilded rococo plasterwork, velvet drapes, pearl tiaras, and baroque chandelier crystal.",
        "tags": [
            "Royalcore",
            "Regencycore",
            "Empire Silhouette",
            "Gilded Plaster",
            "Court Elegance"
        ]
    },
    "Russian Lubok (Folk Woodcut)": {
        "cat": "Fine Art & Tradition",
        "era": "17th – Early 20th Century",
        "desc": "Popular Russian broadsheet folk prints rendered in heavy black woodcut outlines and hand-tinted in raw tempera primaries, illustrating humorous fables and epic fairy tales.",
        "tags": [
            "Lubok",
            "Folk Woodcut",
            "Russian Broadsheet",
            "Tempera Hand-Tint",
            "Fable Illustration"
        ]
    },
    "Saul Bass Kinetic Title Style": {
        "cat": "Print & Editorial",
        "era": "1950s – 1960s",
        "desc": "Iconic cinematic title design pioneering cut-paper silhouette minimalism, hard-edged geometric kinetic tension, stark black-and-orange contrast, and off-kilter typography.",
        "tags": [
            "Saul Bass",
            "Kinetic Titles",
            "Cut-Paper Silhouette",
            "Cinematic Poster",
            "Graphic Tension"
        ]
    },
    "Spacecore & Cosmic Aesthetic": {
        "cat": "Pop & Playful",
        "era": "2010s – Present",
        "desc": "Deep cosmos visual fascination centered on Hubble deep-field nebulae, starry constellations, retro NASA mission photography, astronaut helmets, and starlit nocturnal wonder.",
        "tags": [
            "Spacecore",
            "Nebula Glow",
            "Cosmic Starlight",
            "NASA Heritage",
            "Deep Universe"
        ]
    },
    "Swiss Pharmaceutical (Basel Style)": {
        "cat": "Minimalism & Clean",
        "era": "1950s – 1970s",
        "desc": "Hyper-rationalist corporate graphic design pioneered by Basel and Zurich pharmaceutical labs (Geigy, CIBA), featuring objective grids, Helvetica, and abstract chemical diagrams.",
        "tags": [
            "Basel Style",
            "Geigy Design",
            "Swiss Rationalism",
            "Helvetica Grid",
            "Pharmaceutical Graphic"
        ]
    },
    "Talavera Pottery (Puebla)": {
        "cat": "Craft & Materiality",
        "era": "16th Century – Present",
        "desc": "Celebrated Mexican tin-glazed majolica earthenware distinguished by thick, raised milky-white enamel glazes, cobalt blue relief line work, and vivid yellow and terra cotta floral flourishes.",
        "tags": [
            "Talavera Pottery",
            "Puebla Majolica",
            "Tin-Glazed Ceramic",
            "Cobalt Relief",
            "Mexican Heritage"
        ]
    },
    "Tantric Art (Rajasthan Minimalist Geometric)": {
        "cat": "Fine Art & Tradition",
        "era": "17th Century – Contemporary Rediscovery",
        "desc": "Sacred Rajasthani meditation paintings on aged handmade paper, featuring pure elemental color fields, transcendent lingam ovals, concentric chakras, and cosmic minimalism.",
        "tags": [
            "Tantric Painting",
            "Rajasthan",
            "Cosmic Minimalism",
            "Meditative Geometry",
            "Sacred Ovals"
        ]
    },
    "Techwear & Acronym Aesthetic": {
        "cat": "Fashion & Lifestyle",
        "era": "2010s – Present",
        "desc": "High-performance urban cyber-tactical design combining waterproof Gore-Tex textiles, modular MOLLE webbing, matte black utilitarian hardware, and fidlock magnetic buckles.",
        "tags": [
            "Techwear",
            "Acronym",
            "Cyber-Functional",
            "Matte Black",
            "MOLLE Webbing"
        ]
    },
    "Terrazzo & Composite Stone": {
        "cat": "Craft & Materiality",
        "era": "15th Century Venetian – Modern Revival",
        "desc": "Composite architectural surface embedding irregularly chipped marble, quartz, and granite aggregate within pigmented cement or resin, polished to a silky satin sheen.",
        "tags": [
            "Terrazzo",
            "Marble Aggregate",
            "Composite Stone",
            "Venetian Craft",
            "Satin Polish"
        ]
    },
    "Vintage Cigar Box & Tobacciana": {
        "cat": "Retro & Vintage",
        "era": "1880s – 1930s",
        "desc": "Sumptuous lithographic packaging art featuring multi-pass embossed gold foil relief, royal heraldic crests, medals of honor, and opulent portrait medallions.",
        "tags": [
            "Cigar Box Label",
            "Embossed Gold Foil",
            "Lithography",
            "Heraldic Crest",
            "Tobacciana"
        ]
    },
    "Y3K (Year 3000)": {
        "cat": "3D & Immersive",
        "era": "2020s – Present",
        "desc": "Next-millennium cyber-futurism evolving beyond Y2K with fluid chrome liquid metal, extraterrestrial neon iridescence, AI bio-cybernetics, and hyper-gloss holographic dimensionality.",
        "tags": [
            "Y3K",
            "Liquid Chrome",
            "Next-Gen Cyber",
            "Hyper-Gloss",
            "Future Horizon"
        ]
    }
}

def clean_title(f):
    name = f
    if name.endswith('.png.webp'):
        name = name[:-9]
    elif name.endswith('.webp'):
        name = name[:-5]
    elif name.endswith('.png.png'):
        name = name[:-8]
    elif name.endswith('.png'):
        name = name[:-4]
    name = name.replace('[cite 1]', '').strip()
    name = name.replace('  ', ' & ')

    if 'Trompe' in name:
        return "Trompe-l'œil"
    elif 'Guilloch' in name:
        return 'Filigree & Guilloché'
    elif 'Cloisonn' in name:
        return 'Stained Glass & Cloisonné'
    elif 'Lenticular' in name or 'Moir' in name:
        return 'Lenticular & Kinetic Moiré'
    elif name == 'BiedermeierKidcore':
        return 'Kidcore'
    elif name == 'knolling & Flat-Lay Taxonomy':
        return 'Knolling & Flat-Lay Taxonomy'
    elif name == 'Brutalism (ArchitecturalPrint)':
        return 'Brutalism (Architectural & Print)'
    elif name == 'goblin-core':
        return 'Goblin-Core'
    elif name == 'Anaglyph 3D (RedCyan)':
        return 'Anaglyph 3D (Red-Cyan)'
    elif name.islower():
        name = name.title()
    return name

def main():
    src_dir = 'design styles'
    thumb_dir = 'thumbnails'
    files = sorted([f for f in os.listdir(src_dir) if f.lower().endswith('.webp')])

    styles = []
    for idx, f in enumerate(files):
        title = clean_title(f)
        thumb_path = os.path.join(thumb_dir, f)
        orig_path = os.path.join(src_dir, f)

        # Get dominant colors from WebP
        colors = get_dominant_colors(thumb_path if os.path.exists(thumb_path) else orig_path)

        # Lookup info
        info = STYLE_INFO.get(title, {
            "cat": "Art & Design",
            "era": "Classic & Contemporary",
            "desc": f"An iconic visual movement expressing distinct aesthetic philosophy and visual vocabulary through {title.lower()}.",
            "tags": [title, "Aesthetic", "Design Movement"]
        })

        tags = info.get("tags", [])
        tags_str = ", ".join(t.lower() for t in tags)
        desc = info.get("desc", "")
        desc_core = desc.split(".")[0].strip() if desc else ""

        ai_prompt = f"in the design style of {title}: {desc_core.lower()}, featuring {tags_str}, authentic {info['cat'].lower()} visual language, trending art direction, high detail"
        ai_keywords = f"{title.lower()} style, {tags_str}, {info['cat'].lower()}, {info.get('era', '').lower()}"

        styles.append({
            "id": f"style-{idx+1:03d}",
            "index": idx + 1,
            "title": title,
            "filename": f,
            "imagePath": f"design styles/{f}",
            "thumbPath": f"thumbnails/{f}",
            "category": info["cat"],
            "era": info["era"],
            "description": info["desc"],
            "tags": info["tags"],
            "palette": colors,
            "aiPrompt": ai_prompt,
            "aiKeywords": ai_keywords
        })

    # Output JS file
    js_content = "window.DESIGN_STYLES = " + json.dumps(styles, ensure_ascii=False, indent=2) + ";\n"
    with open("data.js", "w", encoding="utf-8") as out:
        out.write(js_content)

    print(f"Successfully generated data.js with {len(styles)} styles!")

if __name__ == "__main__":
    main()
