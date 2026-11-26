# -*- coding: utf-8 -*-
"""
Generator for logo_data.js in THEY MAKES Logo Archive.
Builds the comprehensive 50-logo dataset with extracted color palettes,
educational design research descriptions, real-world examples,
recommended industries, and tailored AI prompt directives.
"""
import os
import json
from PIL import Image

def get_dominant_colors(path, n=4):
    try:
        with Image.open(path) as img:
            q = img.convert('RGB').resize((64, 64)).quantize(colors=n, method=2)
            palette = q.getpalette()[:n*3]
            return ['#{:02x}{:02x}{:02x}'.format(palette[i*3], palette[i*3+1], palette[i*3+2]) for i in range(n)]
    except Exception as e:
        return ['#0a0c13', '#6366f1', '#e0e7ff', '#ffffff']

LOGO_RESEARCH = {
    # -------------------------------------------------------------
    # 1. CORE LOGO STRUCTURES (7)
    # -------------------------------------------------------------
    "Wordmark (Logotype)": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "A purely typographic mark focusing entirely on a brand's name expressed through custom bespoke lettering, kerning optical adjustments, and distinctive letterform geometry. Free from companion icons, it directs 100% of consumer mental bandwidth toward memorizing the company name.",
        "tags": ["Wordmark", "Logotype", "Custom Type", "Direct Memorability", "Bespoke Typography"],
        "examples": "Google, Sony, Disney, Coca-Cola, Calvin Klein, Braun",
        "idealFor": "Brands with distinctive, short-to-medium names (under 3 syllables), fashion houses, law firms, and media companies.",
        "promptSubject": "modern geometric wordmark typography spelling 'NEXUS', customized ligatures, razor-sharp kerning, flat vector graphic, solid neutral background"
    },
    "Lettermark (Monogram Logo)": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "A minimalist typographic mark consisting of 1 to 3 brand initials, engineered to transform long, complex, or multi-word corporate names into an instant, punchy visual shortcut. Monograms rely heavily on custom interlocking geometry, balance, and distinctive negative space.",
        "tags": ["Lettermark", "Monogram", "Initials", "Compact Typography", "High-Status"],
        "examples": "IBM, HBO, NASA (worm), Chanel (CC), Louis Vuitton (LV), Yves Saint Laurent (YSL)",
        "idealFor": "Enterprises with multi-word titles, luxury fashion houses, universities, legal conglomerates, and financial institutions.",
        "promptSubject": "interlocking luxury monogram lettermark 'TM', architectural golden-ratio geometry, razor-sharp vector line art, isolated on dark onyx"
    },
    "Brandmark (Pictorial Mark & Symbol)": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "A stylized, instantly recognizable visual icon representing a tangible real-world object. The pictorial mark acts as a universal graphic metaphor, crossing linguistic and cultural barriers without requiring any accompanying typography.",
        "tags": ["Pictorial Mark", "Brandmark", "Tangible Icon", "Universal Metaphor", "Silhouette"],
        "examples": "Apple (bitten apple), Twitter / X (bird silhouette), Target (bullseye), Shell (scallop shell)",
        "idealFor": "Established global brands, consumer technology products, retail leaders, and mobile applications with massive international audiences.",
        "promptSubject": "minimalist flat vector brandmark of a stylized geometric falcon, clean unbroken silhouette, single solid color, vector SVG aesthetic"
    },
    "Abstract Logo Mark": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "A non-representational geometric or organic shape that conveys conceptual emotion, technological dynamism, or philosophical momentum without literal real-world depiction. Abstract marks establish unique proprietary trademarks unconstrained by tangible objects.",
        "tags": ["Abstract Mark", "Conceptual Geometry", "Dynamic Form", "Proprietary Shape", "Modernist"],
        "examples": "Nike (Swoosh), Pepsi (circular globe), Chase Bank (octagram), BP (Helios energy mark)",
        "idealFor": "Tech innovators, financial services, logistics networks, venture capital firms, and modern multidisciplinary conglomerates.",
        "promptSubject": "abstract modernist vector logo mark conveying dynamic forward velocity, parametric concentric curved ribbon, flat vector, high contrast"
    },
    "Mascot Logo": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "An illustrated character, animal, or human ambassador embodying the company's warmth, hospitality, or competitive fighting spirit. Mascots foster deep emotional rapport, appeal strongly to family demographics, and bring personability to corporate identities.",
        "tags": ["Mascot", "Character Design", "Brand Ambassador", "Emotional Rapport", "Expressive"],
        "examples": "KFC (Colonel Sanders), Michelin (Bibendum), Pringles (Julius Pringle), Wendy's, Mailchimp (Freddie)",
        "idealFor": "Fast food chains, snack foods, sports franchises, gaming teams, children's products, and developer tool platforms.",
        "promptSubject": "charismatic retro-modern vector mascot logo of an athletic cybernetic tiger, clean graphic outlines, bold team sports emblem styling"
    },
    "Combination Mark": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "The most versatile and widely deployed logo structure, uniting a pictorial or abstract symbol with a typographic wordmark. The mark and type reinforce each other, providing dual recognition that can eventually be decoupled as the brand grows in stature.",
        "tags": ["Combination Mark", "Symbol + Type", "Versatile Lockup", "Dual Recognition", "Industry Standard"],
        "examples": "Lacoste (alligator + wordmark), Adidas (trefoil/mountain + wordmark), Burger King, Mastercard",
        "idealFor": "New startups, retail brands, consumer packaged goods (CPG), and companies requiring unambiguous brand communication.",
        "promptSubject": "balanced modern combination mark featuring a geometric crystal icon beside bold bespoke humanist wordmark, clean flat vector layout"
    },
    "Emblem Logo": {
        "cat": "Core Logo Structures",
        "slug": "core",
        "desc": "A compact, self-contained badge or seal that encloses typography, imagery, and founding dates within a unified outer border. Emblems evoke timeless heritage, academic prestige, institutional authority, and artisanal craftsmanship.",
        "tags": ["Emblem", "Contained Seal", "Artisanal Badge", "Heritage Authority", "Traditional"],
        "examples": "Starbucks (Siren circular seal), Harley-Davidson (Bar and Shield), NFL, Harvard University",
        "idealFor": "Automotive manufacturers, universities, sports leagues, coffee roasters, craft breweries, and government agencies.",
        "promptSubject": "prestigious circular emblem logo with concentric typography, central heraldic lion silhouette, fine perimeter beading, vintage engraving style"
    },

    # -------------------------------------------------------------
    # 2. ENCLOSURE, BADGE & HERALDIC TYPES (7)
    # -------------------------------------------------------------
    "Badge & Patch Logo": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A bordered geometric enclosure (hexagon, diamond, or arch) evoking fabric patches, outdoor expedition crests, and workwear labels. Designed to look exceptional whether printed on digital screens, stamped in brass, or embroidered onto heavy canvas.",
        "tags": ["Badge", "Embroidered Patch", "Workwear", "Expedition", "Utilitarian"],
        "examples": "Patagonia, Carhartt, NASA mission patches, Boy Scouts, Levi's leather patch",
        "idealFor": "Outdoor apparel, workwear brands, overland adventure vehicles, coffee roasters, and tactical gear.",
        "promptSubject": "retro-modern hexagonal adventure badge logo, stylized mountain peak and compass rose, clean stitched border, flat vector graphic"
    },
    "Cartouche Logo": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "An ornate oblong or oval enclosure with decorative scrolled ends, originating in ancient Egyptian royal inscriptions and flourishing during the French Baroque and Rococo eras. It conveys regal prestige, antiquity, and aristocratic provenance.",
        "tags": ["Cartouche", "Royal Oval", "Baroque Enclosure", "Luxury Provenance", "Ornamental Frame"],
        "examples": "Stella Artois, Champagne houses (Dom Pérignon), Cartier historical cartouches, heritage perfume labels",
        "idealFor": "Luxury cosmetics, fine champagne, heritage jewelry, bespoke fragrance houses, and boutique European hospitality.",
        "promptSubject": "ornate neoclassical oval cartouche logo, fine gilded filigree scrolls framing delicate bespoke serif initials, vintage luxury engraving"
    },
    "Crest & Coat of Arms": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A formal armorial achievement featuring supporters (animals or mythical beasts), a central escutcheon (shield), a helmet, torse, and motto ribbon. It communicates dynastic lineage, centuries-old integrity, and aristocratic sovereignty.",
        "tags": ["Crest", "Coat of Arms", "Armorial Achievement", "Dynastic Heritage", "Heraldic"],
        "examples": "Porsche, UPS (historical shield crest), Premier League clubs, Oxford & Cambridge collegiate crests",
        "idealFor": "Private banks, legacy law firms, elite prep schools, luxury sports cars, and centuries-old European estates.",
        "promptSubject": "noble heraldic coat of arms crest logo with rampant griffins supporting a quartered shield, banner ribbon with motto, regal gold and black vector"
    },
    "Monastic & Wax Seal Mark": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A textured circular mark reminiscent of medieval ecclesiastical signets and hot red sealing wax stamped with an intaglio signet ring. It signifies secrecy, authenticity, handwritten devotion, and uncompromised artisanal pedigree.",
        "tags": ["Wax Seal", "Monastic Mark", "Intaglio Signet", "Hand-Stamped", "Archival Authenticity"],
        "examples": "Maker's Mark bourbon, Trappist brewery seals, Vatican archival stamps, luxury stationers",
        "idealFor": "Distilleries, fine winemakers, luxury leather artisans, bespoke bookbinders, and heirloom apothecary goods.",
        "promptSubject": "tactile crimson wax seal logo mark, irregular molten edges, debossed central botanical monogram, authentic intaglio relief texture"
    },
    "Ribbon & Banner Mark": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A flowing, dimensional scroll or textile ribbon folded into dynamic architectural layers to house brand slogans, dates, or titles. The ribbon introduces fluid curvature and physical depth to anchor otherwise rigid emblems.",
        "tags": ["Ribbon", "Banner Mark", "Folded Scroll", "Dimensional Text", "Vintage Typography"],
        "examples": "Pabst Blue Ribbon, Levi's two-horse banner, heritage tobacco labels, vintage naval crests",
        "idealFor": "Heritage breweries, denim and denimwear labels, artisan butchers, traditional barbershops, and custom sign makers.",
        "promptSubject": "flowing folded vintage banner ribbon logo, hand-lettered bold serif text, engraved crosshatch shading, classic Americana graphic design"
    },
    "Seal & Stamp Logo": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A circular bureaucratic or postal stamp with concentric typographic rings, decorative stars, and central motifs. Emulates inked rubber or metal embossing dies to project official certification, quality inspection, and verified authority.",
        "tags": ["Stamp Logo", "Official Seal", "Rubber Stamp", "Certified Quality", "Concentric Rings"],
        "examples": "Converse All Star ankle stamp, USDA Organic seal, official state seals, passport cancellation stamps",
        "idealFor": "Certification bodies, heritage sneaker brands, organic food labels, maritime shippers, and industrial inspection tools.",
        "promptSubject": "vintage circular inspection seal stamp logo, concentric text rings with star dividers, distressed ink texture, clean vector mark"
    },
    "Shield & Heraldic Blazon": {
        "cat": "Enclosure, Badge & Heraldic",
        "slug": "enclosure-badge",
        "desc": "A classic heater shield or French escutcheon silhouette divided into quarters, horizontal fesses, or diagonal bends. The shield symbolizes uncompromising protection, martial honor, and institutional security.",
        "tags": ["Shield", "Heraldic Blazon", "Protective Escutcheon", "Martial Honor", "Security Symbol"],
        "examples": "Warner Bros. shield, Ferrari (Cavallino Rampante shield), Alfa Romeo, Norton Antivirus shield",
        "idealFor": "Cybersecurity firms, private insurance companies, automotive brands, defense contractors, and private wealth managers.",
        "promptSubject": "sleek modern faceted heraldic shield logo mark, divided geometry with subtle metallic sheen, crisp vector contours, dark background"
    },

    # -------------------------------------------------------------
    # 3. MODERN, DIGITAL & ADAPTIVE LOGO SYSTEMS (9)
    # -------------------------------------------------------------
    "3D & Volumetric Logo Mark": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "A logo engineered with three-dimensional mass, realistic lighting, specular highlights, and ambient occlusion. While flat logos dominate print, 3D marks excel in high-resolution interactive displays, games, spatial interfaces, and motion graphics.",
        "tags": ["3D Logo", "Volumetric", "Specular Highlight", "Spatial Identity", "Dimensional"],
        "examples": "PlayStation (PS symbol), Xbox glowing orb, Pixar (Luxo ball), Paramount mountain 3D idents",
        "idealFor": "Video game studios, VR/AR spatial computing apps, visual effects houses, and cinema production companies.",
        "promptSubject": "volumetric 3D geometric logo mark, matte obsidian and iridescent chrome surfaces, ambient studio lighting, soft occluded shadows, clean render"
    },
    "Animated & Kinetic Logo": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "An identity conceived from day one with choreography, fluidity, and transformation. Rather than remaining static, the kinetic mark morphs, pulses, rotates, or unfurls to reward digital viewers and signal responsiveness.",
        "tags": ["Kinetic Logo", "Animated Identity", "Morphing Geometry", "Fluid Motion", "Screen-First"],
        "examples": "Netflix ('N' ribbon unfurl), Google (4 color dots transformation), Meta (infinity twist), Android bugdroid motion",
        "idealFor": "Streaming platforms, mobile apps, media production studios, digital agencies, and interactive event brands.",
        "promptSubject": "kinetic vector logo showing three continuous stages of dynamic geometric morphing, ribbon-like optical illusion, vibrant digital color palette"
    },
    "App Icon & Squircle Avatar": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "A modern super-ellipse 'squircle' silhouette engineered specifically to thrive inside the strict constraint of iOS, macOS, and Android home screens. It balances micro-contrast, optical weight, and vivid background depth.",
        "tags": ["App Icon", "Squircle", "Super-Ellipse", "Mobile Interface", "Screen Tile"],
        "examples": "Instagram gradient squircle, Spotify, Uber, Slack, Apple native app icons",
        "idealFor": "Mobile apps, SaaS cloud software, consumer digital products, smart home devices, and developer tools.",
        "promptSubject": "modern iOS app icon squircle logo, glowing neon glyph on frosted glass dark gradient background, razor-sharp 1024x1024 vector UI preview"
    },
    "Container & Living Frame Logo": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "A flexible window or hollow structural outline that acts as a viewport into ever-changing imagery, patterns, artist collaborations, or live data. The border stays rigid while the interior content breathes and adapts.",
        "tags": ["Container Logo", "Living Frame", "Window System", "Dynamic Content", "Flexible Identity"],
        "examples": "MTV (changing 'M' textures), National Geographic (yellow rectangle), Swisscom, City of Melbourne ('M' facet container)",
        "idealFor": "Broadcasters, art galleries, creative festivals, music labels, and multimedia publishing organizations.",
        "promptSubject": "bold geometric container logo frame with negative cutout window revealing vivid colorful artistic textures within, clean external contours"
    },
    "Dynamic & Generative Logo": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "An algorithmic identity driven by code, data feeds, or generative mathematics. The mark exists as a ruleset rather than a static vector: it shifts shape based on sound inputs, weather, time of day, or user interactions.",
        "tags": ["Dynamic Logo", "Generative Code", "Algorithmic Design", "Data-Driven", "Procedural"],
        "examples": "MIT Media Lab (40,000 algorithmic variations), Hillary Clinton campaign arrow system, Casa da Música Porto",
        "idealFor": "AI research labs, data analytics platforms, interactive art festivals, digital music networks, and tech universities.",
        "promptSubject": "generative parametric vector logo mark composed of computational algorithmic node lattice, glowing mathematical lines, futuristic digital"
    },
    "Favicon & Micro-Mark": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "The ultimate test of visual reduction: an ultra-distilled graphic mark designed to remain razor-sharp and instantly recognizable at 16×16 and 32×32 pixel browser tabs, smart watches, and notification badges.",
        "tags": ["Favicon", "Micro-Mark", "16px Optimization", "Extreme Reduction", "Pixel Precision"],
        "examples": "Google ('G' four-color micro-mark), Wikipedia ('W'), GitHub (Octocat head silhouette), Pinterest ('P')",
        "idealFor": "Web applications, browser extensions, browser tab indicators, smart watch apps, and micro-wearables.",
        "promptSubject": "ultra-minimalist high-contrast micro-mark logo glyph, perfect optical legibility at tiny scale, bold geometry, flat vector on solid background"
    },
    "Responsive & Adaptive Logo System": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "A cohesive family of marks calibrated to automatically scale across display viewports: from a master complex combination mark on desktop headers, down to a submark on tablets, and down to a lone monogram on mobile screens.",
        "tags": ["Responsive Logo", "Adaptive System", "Viewport Scaling", "Modular Brand", "Multi-Tier"],
        "examples": "Joe Harrison's Responsive Logos project, Chanel (Full type -> CC -> C), Heineken, Disney",
        "idealFor": "Omnichannel corporate brands, modern e-commerce retailers, global tech ecosystems, and web platforms.",
        "promptSubject": "horizontal responsive logo system demonstration showing full combination mark, condensed submark, and micro lettermark in strict alignment"
    },
    "Sonic + Visual Sync Mark": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "An audiovisual brandmark engineered in lockstep with a signature acoustic mnemonic. The physical curves of the logo correspond directly to the frequency, tempo, and timbre of the brand's sound signature.",
        "tags": ["Sonic Logo", "Audio-Visual Sync", "Sound Mnemonic", "Waveform", "Auditory Branding"],
        "examples": "Netflix ('Ta-dum' visual ribbon pulse), Intel (4-tone chime sync), THX (deep note crescendo), Dolby audio mark",
        "idealFor": "Podcasts, streaming audio services, smart speaker voice brands, consumer electronics, and cinematic audio.",
        "promptSubject": "abstract sonic audio-visual logo mark shaped like vibrating acoustic soundwaves and resonant harmonic rings, clean vector design"
    },
    "Submark & Secondary Stamp": {
        "cat": "Modern, Digital & Adaptive",
        "slug": "modern-adaptive",
        "desc": "A simplified circular, square, or stacked companion mark created by extracting key symbols, monograms, or founding dates from a company's complex primary logo. It excels in tight corners where the main logo would choke.",
        "tags": ["Submark", "Secondary Stamp", "Compact Alternative", "Watermark", "Packaging Seal"],
        "examples": "Hermès 'H' carriage stamp, Apple monochrome mini-apple, Nike mini-swoosh, Starbucks secondary green circle",
        "idealFor": "Boutique packaging seals, email footers, tissue paper repeating patterns, social media profile photos, and receipts.",
        "promptSubject": "refined circular submark logo with central initial and delicate perimeter stars, clean minimalist seal layout, high contrast vector"
    },

    # -------------------------------------------------------------
    # 4. STRUCTURAL & OPTICAL CONSTRUCTION TYPES (8)
    # -------------------------------------------------------------
    "Continuous & Single-Line Logo": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "An elegant graphic mark executed as an unbroken, continuous monoline trajectory drawn without lifting the stylus. It demonstrates consummate draftsmanship, organic grace, and fluid connectivity.",
        "tags": ["Single-Line", "Continuous Line", "Unbroken Path", "Draftsmanship", "Flowing Silhouette"],
        "examples": "Picasso single-line animals, Courrèges historical lines, modern boutique line-art logos",
        "idealFor": "High-end interior design studios, fine art consultancies, boutique wineries, organic cosmetics, and luxury wellness.",
        "promptSubject": "minimalist continuous single-line vector logo of a gazelle in mid-leap, elegant unbroken monoline stroke, uniform weight, clean white background"
    },
    "Geometric Grid & Golden Ratio Mark": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "An engineered mark whose every arc, tangent, and intersection is governed by pure geometric circles, modular grids, or the Fibonacci golden spiral (1:1.618). It radiates subconscious optical harmony and mathematical precision.",
        "tags": ["Golden Ratio", "Geometric Grid", "Fibonacci Arc", "Mathematical Harmony", "Precision Drafting"],
        "examples": "Apple logo (circular tangents), Twitter bird (circle arcs), National Geographic, BP Helios grid",
        "idealFor": "Architecture firms, industrial design consultancies, precision engineering enterprises, and elite technology brands.",
        "promptSubject": "precision vector logo mark engineered with visible golden ratio circles and geometric construction wireframe guides, mathematical perfection"
    },
    "Gestalt & Optical Closure Logo": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "Exploits the human perceptual phenomenon of closure: the brain automatically bridges visual gaps to complete an implied shape from fragmented strokes. The viewer participates in solving the visual puzzle, deepening brand recall.",
        "tags": ["Gestalt", "Optical Closure", "Implicit Shape", "Viewer Participation", "Brain Engagement"],
        "examples": "WWF (Panda silhouette formed by open strokes), IBM (8 horizontal bars creating letters), USA Network",
        "idealFor": "Wildlife foundations, intellectual consultancies, cybersecurity providers, and think tanks.",
        "promptSubject": "brilliant gestalt optical closure vector logo mark of an eagle in flight, formed by incomplete high-contrast black shapes, clean white ground"
    },
    "Impossible Object & Escher Mark": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "An isometric optical illusion featuring non-Euclidean geometric paradoxes (such as Penrose triangles, impossible cubes, or Möbius ribbons). The paradox mesmerizes the viewer's gaze as the eye attempts to resolve the spatial impossibility.",
        "tags": ["Impossible Object", "Escher Illusion", "Penrose Triangle", "Non-Euclidean", "Spatial Paradox"],
        "examples": "Penrose Triangle corporate marks, Renault diamond (Vasarely historical optical stripes), Palace Skateboards (Tri-Ferg)",
        "idealFor": "Game development studios, mathematical software, streetwear labels, VR platforms, and avant-garde architectural studios.",
        "promptSubject": "impossible object optical illusion vector logo mark resembling an impossible geometric prism, clean isometric vector art, high contrast"
    },
    "Monoline Icon": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "A modern symbol constructed using a single, strictly uniform stroke width throughout the entire composition. Free from calligraphic thick-thin variation, it offers supreme clarity, digital elegance, and harmonious scalability.",
        "tags": ["Monoline", "Uniform Stroke", "Clean Geometry", "Modernist Line", "Architectural"],
        "examples": "Airbnb (Bélo loop mark), Virgin Atlantic wingline, modern tech SaaS product glyphs",
        "idealFor": "Modern web platforms, consumer hospitality apps, financial technology, and minimalist lifestyle brands.",
        "promptSubject": "ultra-clean monoline vector logo icon of an open compass, perfectly uniform 4px stroke weight with rounded terminals, minimal modern aesthetic"
    },
    "Negative Space Logo": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "A masterclass in clever graphic economy: the negative white space trapped between or inside primary shapes forms a secondary, hidden graphic surprise. The 'aha!' moment of discovery cements the brand indelibly in memory.",
        "tags": ["Negative Space", "Hidden Symbol", "Dual Visual", "Clever Economy", "Optical Surprise"],
        "examples": "FedEx (hidden arrow between E and x), Toblerone (bear inside Matterhorn mountain), Formula 1 (negative '1')",
        "idealFor": "Logistics and courier services, intelligence consultancies, puzzle games, and creative design agencies.",
        "promptSubject": "ingenious negative space vector logo mark of a wrench whose internal negative space forms a key silhouette, flat vector, high contrast black and white"
    },
    "Symmetrical (Bilateral & Radial) Mark": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "A mark featuring mathematical mirror symmetry across a central vertical/horizontal axis or kaleidoscopic radial rotational balance around a central origin. Symmetry triggers innate psychological perceptions of stability, justice, and timeless trust.",
        "tags": ["Symmetrical", "Radial Balance", "Mirror Axis", "Psychological Balance", "Timeless Trust"],
        "examples": "Chanel (interlocking mirror CC), Mitsubishi (3-diamond radial star), Starbucks, Target",
        "idealFor": "Luxury beauty, automotive empires, pharmaceutical giants, sovereign wealth funds, and prestigious academic bodies.",
        "promptSubject": "perfectly symmetrical radial geometric vector logo mark, 6-point rotational balance, crystalline aesthetic, razor-sharp clean lines"
    },
    "Tessellation & Interlocking Tile Logo": {
        "cat": "Structural & Optical Construction",
        "slug": "structural-optical",
        "desc": "Constructed from identical or complementary geometric polygons that interlock seamlessly across the plane without gaps or overlaps. It symbolizes unity, modular efficiency, infinite scalability, and collective strength.",
        "tags": ["Tessellation", "Interlocking Tiles", "Modular Grid", "Seamless Fit", "Collective Unity"],
        "examples": "M.C. Escher tile art, Islamic geometric arabesques, modular architectural tile identities",
        "idealFor": "Civil engineering consortiums, supply chain logistics, cloud database infrastructure, and modular construction brands.",
        "promptSubject": "interlocking geometric tessellation vector logo mark, three modular tiles locking into a coherent hexagonal silhouette, flat vector graphic"
    },

    # -------------------------------------------------------------
    # 5. TYPOGRAPHIC & LETTER-STRUCTURE VARIATIONS (11)
    # -------------------------------------------------------------
    "Acronym & Initialism Block": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A sturdy, modular geometric block housing uppercase initials within a solid square or rectangular silhouette. It projects architectural solidity, corporate permanence, and journalistic objectivity.",
        "tags": ["Acronym Block", "Initialism", "Solid Grid", "Architectural Typography", "Corporate Power"],
        "examples": "MoMA, CNN, BBC (3 square blocks), PwC, ESPN, MTV",
        "idealFor": "News networks, modern art museums, international accounting firms, and broadcast media conglomerates.",
        "promptSubject": "heavy industrial acronym block logo mark spelling 'KRN', bold sans-serif negative cutouts inside a solid dark rectangle, brutalist typography"
    },
    "Ambigram Logo": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "An astonishing typographic construction that reads as the exact same word or phrase when rotated 180 degrees upside-down or mirrored. It showcases peerless letterform mastery and rewards sustained visual scrutiny.",
        "tags": ["Ambigram", "180 Rotation", "Typographic Wizardry", "Rotational Symmetry", "Dual Reading"],
        "examples": "ABBA, Sun Microsystems (diamond ambigram reading 'sun' from all 4 directions), Angels & Demons ambigrams",
        "idealFor": "High-concept streetwear, illusionist entertainments, cryptic software platforms, and experimental lifestyle brands.",
        "promptSubject": "flawless 180-degree rotational ambigram logo lettering spelling 'NOON', symmetrical geometric glyphs, clean vector line art"
    },
    "Anagram & Palindrome Mark": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A linguistic identity mark constructed around a word that reads identically backward and forward, or whose letters re-arrange into meaningful secondary brand messages. Palindromes convey mathematical balance and phonetic symmetry.",
        "tags": ["Palindrome", "Anagram", "Bidirectional", "Phonetic Balance", "Linguistic Symmetry"],
        "examples": "KAYAK, MOM, TENET (Nolan's inverted logo), RACECAR",
        "idealFor": "Travel booking platforms, cryptographic services, cinema production studios, and mathematical applications.",
        "promptSubject": "clean mirrored palindrome typographic logo mark spelling 'RADAR', bilateral letter balance with subtle center inversion, minimalist vector"
    },
    "Calligram & Typographic Portrait": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "An artistic composition where lines of micro-typography, poetry, or corporate values are contoured to illustrate a larger physical silhouette (such as an animal, face, or landmark). Words become pixels to paint a pictorial scene.",
        "tags": ["Calligram", "Typographic Art", "Text As Image", "Poetic Contour", "Detailed Craft"],
        "examples": "Guillaume Apollinaire calligrams, vintage typographic portraits of historical founders, packaging illustrations",
        "idealFor": "Literary festivals, boutique publishing houses, independent coffee roasters, and historical cultural institutions.",
        "promptSubject": "striking vector calligram logo mark of a soaring owl composed entirely of flowing micro-typography and word contours, high detail graphic"
    },
    "Calligraphic & Brush Script Mark": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A vibrant, human mark executed with wet sumi-e ink brushes, pointed steel dip pens, or broad chisel markers. It bursts with visceral energy, gestural spontaneity, and undeniable human warmth.",
        "tags": ["Brush Script", "Calligraphy", "Gestural Mark", "Human Touch", "Expressive Stroke"],
        "examples": "Virgin, Instagram (original calligraphic wordmark), Johnson & Johnson, Fender guitar script",
        "idealFor": "Independent fashion labels, skate & surf brands, artisan bakeries, organic lifestyle brands, and music festivals.",
        "promptSubject": "bold expressive Japanese sumi brush script logo mark, dynamic dry-brush stroke texture, confident artistic swoop, isolated on clean parchment"
    },
    "Cypher Logo": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "An intricate cryptographic monogram combining multiple alphabetic characters, numerals, or secret runes into an enigmatic, single interwoven insignia. Evokes medieval royal ciphers, esoteric guild badges, and cryptographic security.",
        "tags": ["Cypher", "Royal Cipher", "Cryptographic Mark", "Interwoven Runes", "Esoteric Prestige"],
        "examples": "Royal ER ciphers (Queen Elizabeth / King Charles), secret society insignias, high-end private clubs",
        "idealFor": "Exclusive private members clubs, cryptography & blockchain security startups, bespoke tailors, and luxury estates.",
        "promptSubject": "intricate royal cypher logo mark intertwining letters 'A', 'M', and 'V' into a single enigmatic insignia, fine gold line art on dark background"
    },
    "Ligature Logo": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A typographic mark that physically conjoins two or more adjacent letters by fusing their stems, crossbars, or serifs into an inseparable new letterform. Ligatures introduce structural flow, eliminating visual friction between letters.",
        "tags": ["Ligature", "Fused Glyphs", "Typographic Union", "Seamless Flow", "Bespoke Lettering"],
        "examples": "The ampersand (&), CNN (conjoined 'NN'), Braun ('A' and 'U' ligature), luxury editorial logotypes",
        "idealFor": "High-fashion editorials, architectural monographs, bespoke lifestyle publications, and typography-first brands.",
        "promptSubject": "sophisticated bespoke ligature logo fusing letters 'f' and 'i' into a seamless sculptural serif glyph, luxury editorial typography, flat vector"
    },
    "Rebus Logo": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A playful, intellectual puzzle identity that substitutes pictorial illustrations for words or syllables (e.g., an eye for 'I', a bee for 'B'). It turns brand comprehension into an engaging cognitive riddle.",
        "tags": ["Rebus", "Visual Puzzle", "Cognitive Play", "Paul Rand", "Playful Wit"],
        "examples": "Paul Rand's legendary 1981 IBM Rebus poster (Eye, Bee, M), vintage tavern signs",
        "idealFor": "Educational children's institutions, creative advertising agencies, puzzle platforms, and witty lifestyle brands.",
        "promptSubject": "modern vector rebus logo mark combining a stylized human eye icon, a geometric bumblebee, and a letter block, Paul Rand modernist aesthetic"
    },
    "Signature & Autograph Logo": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "A handwritten cursive autograph modeled on the founder's authentic personal signature. It signals bespoke personal accountability, founder-level craftsmanship, and individual connoisseurship.",
        "tags": ["Signature", "Autograph", "Founder Guarantee", "Personal Craft", "Bespoke Script"],
        "examples": "Walt Disney, Johnnie Walker (Striding Man + signature), Ralph Lauren, John Hancock",
        "idealFor": "Celebrity chef restaurants, boutique fashion designers, private wealth advisors, and bespoke architectural ateliers.",
        "promptSubject": "authentic expressive founder signature logo mark, flowing cursive fountain pen ink stroke, personal flourish, clean vector on dark slate"
    },
    "Single-Letter Icon (Letterform Logo)": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "The ultimate test of typographic distillation: a solitary alphabet letter transformed into an iconic, standalone cultural powerhouse. Because it is a single glyph, it must possess extraordinary sculptural distinctiveness.",
        "tags": ["Single-Letter", "Letterform Icon", "Lone Glyph", "Supreme Simplicity", "Iconic Powerhouse"],
        "examples": "McDonald's Golden Arches ('M'), Netflix ('N' ribbon), Tesla ('T'), Facebook ('f'), Pinterest ('P')",
        "idealFor": "Global tech platforms, social media networks, automotive leaders, and consumer hardware makers.",
        "promptSubject": "sculptural modern single-letter logo icon 'K', razor-sharp architectural bevels, bold silhouette, flat vector on clean background"
    },
    "Stencil Mark": {
        "cat": "Typographic & Letter-Structure",
        "slug": "typographic",
        "desc": "An industrial lettering style characterized by intentional cut breaks and bridging ties, historically required to prevent the centers of letters (like 'O', 'P', 'B') from falling out of sheet-metal spray stencils.",
        "tags": ["Stencil Mark", "Industrial Bridges", "Utilitarian", "Cargo & Military", "Raw Function"],
        "examples": "Military shipping crates, Off-White industrial belts, Banksy street art stencils, cargo freight containers",
        "idealFor": "Workwear apparel, craft breweries, logistics warehousing, urban streetwear, and rugged hardware manufacturers.",
        "promptSubject": "utilitarian industrial stencil logo mark lettering 'CARGO', bold geometric bridges, military cargo freight aesthetic, flat vector graphic"
    },

    # -------------------------------------------------------------
    # 6. NICHE & PHYSICAL STRUCTURES (8)
    # -------------------------------------------------------------
    "2.5D & Axonometric Logo": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "An isometric or axonometric 30-degree projection that displays three dimensions across a two-dimensional surface without vanishing-point perspective distortion. It conveys spatial intelligence, modular engineering, and architectural precision.",
        "tags": ["2.5D", "Axonometric", "Isometric", "No Vanishing Point", "Modular Precision"],
        "examples": "Nintendo 64 ('N' 3D cube), Kubik, modular software engineering logos, isometric tech icons",
        "idealFor": "Game development engines, architecture software, data storage platforms, and prefabricated housing systems.",
        "promptSubject": "isometric 2.5D axonometric vector logo mark of a geometric cube with impossible interlocking steps, precision 30-degree projection, clean vector"
    },
    "Anamorphic & Perspective-Locked Logo": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "A deliberately distorted visual mark that appears stretched or chaotic from arbitrary vantage points, but snaps into a coherent, perfect logo only when viewed from one exact physical angle or camera perspective.",
        "tags": ["Anamorphic", "Perspective-Locked", "Spatial Illusion", "Vantage Point", "Optical Art"],
        "examples": "Felice Varini architectural projections, airport floor signage, experimental museum installations",
        "idealFor": "Experimental art museums, flagship retail stores, public wayfinding, and immersive experiential agencies.",
        "promptSubject": "anamorphic perspective-locked vector logo mark appearing dramatically skewed in 3D space, sharp optical illusion, clean vector illustration"
    },
    "Architectural & Spatial Facade Mark": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "A brandmark conceived not as flat ink, but as an integral physical component of a building's architecture: cast into structural concrete, cut into solar facade louvers, or extruded as an illuminated spatial threshold.",
        "tags": ["Architectural Mark", "Spatial Facade", "Tectonic Signage", "Built Environment", "Brutalist Relief"],
        "examples": "Apple Fifth Avenue glass cube, Bauhaus Dessau exterior facade lettering, Pompidou Centre signage",
        "idealFor": "Commercial real estate developers, architectural ateliers, luxury hotels, and civic institutions.",
        "promptSubject": "architectural facade logo mark cast as a dimensional bas-relief into brutalist textured concrete wall, dramatic architectural shadow"
    },
    "Bilingual & Dual-Script Lockup": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "A culturally sophisticated identity pairing two disparate writing scripts (e.g., Latin + Arabic, Latin + Kanji, or Latin + Devanagari) calibrated to achieve identical optical weight, stroke rhythm, and personality.",
        "tags": ["Bilingual Lockup", "Dual-Script", "Cross-Cultural", "Typographic Harmony", "Global Diplomacy"],
        "examples": "Emirates (English + Arabic), Al Jazeera, Muji (Kanji + Latin), Tokyo Metro bilingual identities",
        "idealFor": "International airlines, cross-border financial institutions, cultural embassies, and multinational hospitality brands.",
        "promptSubject": "harmonious bilingual dual-script logo lockup balancing bold modern Latin serif lettering with fluid classical Arabic calligraphic wordmark"
    },
    "Die-Cut & Subtractive Physical Mark": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "A physical identity created through the absence of material: laser-cut perforations, punched holes, or negative debossed voids through business cards, packaging stock, metal tags, or textile labels.",
        "tags": ["Die-Cut", "Subtractive Void", "Laser Perforation", "Tactile Absence", "Physical Craft"],
        "examples": "Luxury perfume carton cutouts, high-end business card laser cuts, industrial steel machinery badges",
        "idealFor": "Boutique packaging design, luxury stationery, premium cosmetic containers, and industrial manufacturing.",
        "promptSubject": "tactile die-cut subtractive logo mark showing clean laser-cut geometric voids through heavy matte black cardstock, casting sharp cast shadows"
    },
    "Morse, Braille & Binary Cipher Mark": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "An encoded identity system that translates the brand's name or motto into tactile dots, telegraphic dits-and-dahs, or machine binary codes (0s and 1s). It rewards inquisitive consumers with hidden layers of meaning.",
        "tags": ["Morse Code", "Braille Mark", "Binary Cipher", "Hidden Meaning", "Sensory Accessibility"],
        "examples": "Nokia SMS morse code tone, intelligence agency challenge coins, tactile sensory brands",
        "idealFor": "Cryptography startups, sensory-accessible nonprofits, cybersecurity laboratories, and underground electronic music.",
        "promptSubject": "minimalist high-tech vector logo mark encoding the word 'SECRET' in elegant tactile Braille dots and Morse dash rhythms, clean dark aesthetic"
    },
    "Variable Font & Parametric Slider Logo": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "A state-of-the-art responsive identity powered by OpenType Variable Font axes. The logo letterforms smoothly adjust their weight, width, slant, and optical thickness in real time based on browser width, user interaction, or ambient sound.",
        "tags": ["Variable Font", "Parametric Slider", "OpenType Axis", "Dynamic Typography", "Interactive Type"],
        "examples": "Underware variable font experiments, modern dynamic identity systems (Wieden+Kennedy, Pentagram)",
        "idealFor": "Cutting-edge web platforms, generative design studios, digital type foundries, and interactive software products.",
        "promptSubject": "cutting-edge variable font logo mark shown in three parametric states of weight and width expansion, modern fluid typography, vector graphic"
    },
    "Watermark & Security Filigree Mark": {
        "cat": "Niche & Physical Structures",
        "slug": "niche-physical",
        "desc": "An exquisite anti-counterfeiting security mark composed of multi-layered guilloché banknote line work, micro-printed security rosettes, and translucent watermarks. It is the pinnacle of fiduciary trust and monetary prestige.",
        "tags": ["Watermark", "Guilloché", "Security Filigree", "Banknote Pattern", "Fiduciary Trust"],
        "examples": "Bank of England currency rosettes, Swiss franc micro-print watermarks, American Express centurion watermark",
        "idealFor": "Central banks, bullion mints, cryptographic security keys, luxury certificate authentication, and legal titles.",
        "promptSubject": "intricate security watermark logo mark with fine guilloché geometric lathe-work rosettes, micro-line filigree, luxury banknote engraving aesthetic"
    }
}

def build_data():
    img_dir = 'logo_images'
    thumb_dir = 'logo_thumbnails'
    
    files = sorted(os.listdir(img_dir))
    logos = []
    
    for idx, f in enumerate(files):
        title = os.path.splitext(f)[0]
        full_path = os.path.join(img_dir, f)
        thumb_path = os.path.join(thumb_dir, f)
        
        # Color extraction
        colors = get_dominant_colors(thumb_path)
        
        # Lookup research
        info = LOGO_RESEARCH.get(title, {
            "cat": "Core Logo Structures",
            "slug": "core",
            "desc": f"An iconic logo archetype exemplifying structural visual identity principles through {title.lower()}.",
            "tags": [title, "Logo Archetype", "Visual Identity"],
            "examples": "Global corporate brandmarks",
            "idealFor": "Modern commercial brands & creative studios",
            "promptSubject": f"minimalist vector logo mark in the style of {title}, clean lines, flat vector, isolated on clean background"
        })
        
        tags_str = ", ".join(t.lower() for t in info["tags"])
        ai_prompt = (
            f"in the logo design style of {title}: {info['promptSubject']}, "
            f"featuring {tags_str}, flat vector logo graphic, minimalist aesthetic, "
            f"clean contours, no realistic 3D shading, vector SVG format, commercial branding mark, high resolution"
        )
        ai_keywords = f"{title.lower()} logo, {tags_str}, {info['cat'].lower()}, vector logo mark, flat vector"
        
        logos.append({
            "id": f"logo-{idx+1:03d}",
            "index": idx + 1,
            "title": title,
            "filename": f,
            "imagePath": f"logo_images/{f}",
            "thumbPath": f"logo_thumbnails/{f}",
            "category": info["cat"],
            "categorySlug": info["slug"],
            "description": info["desc"],
            "tags": info["tags"],
            "realWorldExamples": info["examples"],
            "idealFor": info["idealFor"],
            "palette": colors,
            "aiPrompt": ai_prompt,
            "aiKeywords": ai_keywords
        })
    
    js_content = "window.LOGO_TYPES = " + json.dumps(logos, ensure_ascii=False, indent=2) + ";\n"
    with open("logo_data.js", "w", encoding="utf-8") as out:
        out.write(js_content)
        
    print(f"Successfully generated logo_data.js with all {len(logos)} logos!")

if __name__ == '__main__':
    build_data()
