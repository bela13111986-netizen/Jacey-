# Jacey — Dubai LUXURY EDITORIAL photoshoot, JSON prompts v2 (10.12.2026)

Use exactly like v1:
- @image1 = Jacey face reference `assets/jacey_ref_2026-12-08.png` (uploaded FIRST).
- @image2 = location plate from `assets/locations/dubai/` (uploaded SECOND).
- Image-EDIT model with references (Nano Banana Pro / GPT Image). Keep the plate's aspect ratio, no outpainting. 4:5 crop for the feed afterwards.

What changed vs v1: luxury editorial grade (medium-format film look, sculpted light, depth instead of flat light) and expensive Dubai outfits. Still modest: covered chest, no minis, no cut-outs, no sheer.

Hidden looks:
- LOOK 1 "Desert Day" (A1–A4): camel silk-satin co-ord, high soft-draped neckline blouse with long sleeves + fluid palazzo trousers; sculptural gold cuff, gold drop earrings, tan suede pointed mules, small cream leather top-handle bag.
- LOOK 2 "Golden Hour" (A5–A7): ivory pleated chiffon maxi gown, high mock neck, long sleeves with opaque lining, thin gold waist belt, gold drop earrings, barefoot or gold flat sandals.

---

## A. HIDDEN desert café

### A1 — under the HIDDEN sign · LOOK 1 · plate hidden_sign.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only. Face, nose, lips, eyes, skin, hair and proportions exactly as @image1. Never alter, never beautify, never make lips smaller.",
    "@image2": "LOCATION PLATE — the exact place. Not a style reference."
  },
  "location_lock": "Keep every element of @image2 in place and unchanged: the hanging HIDDEN letters on the wire (same order, angle, spacing), the palm on the right, the low buildings and tents on the horizon, the dune, the sand, the sky and clouds, the camera angle and horizon line. No objects added, removed, moved or restyled. Only SHE is added; the grade below changes colour and light, never the place.",
  "subject": "SHE (@image1), one person, full body.",
  "styling": "camel silk-satin co-ord: long-sleeve blouse with a high, softly draped neckline and fluid wide palazzo trousers pooling slightly over tan suede pointed mules; sculptural gold cuff, gold drop earrings, small cream leather top-handle bag held at the side. Fabric catches the wind and shows liquid satin highlights.",
  "pose": "standing on the sand in the lower-middle third, three-quarter to camera-left, chin lifted toward the letters, one hand holding the bag, the other arm relaxed, long elegant line from head to hem, weight on the back leg",
  "expression": "serene, self-assured, soft closed-lip smile; no wide laugh, no squint",
  "camera": "low angle from ~80 cm, plate perspective preserved, SHE ~40% of frame height, letters sharp",
  "light": "golden hour key from camera-right raking across her body, 3:1 ratio, warm rim light on hair and shoulder separating her from the sky, long soft shadow on the sand, gentle flare from the low sun",
  "editorial_grade": "Vogue Arabia / Pinterest quiet-luxury editorial; Hasselblad X2D medium-format look; Kodak Portra 400 emulation; palette of sand, camel, ivory, champagne and soft gold; rich gentle mid-tone contrast, deep soft shadows, creamy highlight roll-off, subtle halation around the sun, fine organic grain; skin luminous with real pores and texture",
  "negative": "no flat lighting, no HDR, no oversaturation, no orange/yellow cast, no plastic skin, no logos, no extra people in focus, no changed letters, no new props, no face change, no revealing clothing"
}
```

### A2 — walking past the mirror cube · LOOK 1 · plate hidden_mirror_cube.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only. Face exactly as @image1, never altered.",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the mirrored cube and its reflection, the ruined stone walls on both sides, the white butterfly chairs and small round white tables in the foreground, the sand, the sky, the camera angle. Remove only the small background people and fill with matching sand.",
  "subject": "SHE (@image1), full body.",
  "styling": "LOOK 1: camel silk-satin high-neck long-sleeve blouse and fluid palazzo trousers, tan suede pointed mules, gold cuff, gold drop earrings, cream leather top-handle bag in the crook of the arm",
  "pose": "mid-stride from left to right between the chairs and the cube, body in profile, head turned three-quarters to camera, free hand touching the earring, trousers flaring with the step; her reflection in the mirror cube matches her exactly",
  "expression": "effortless, caught-in-motion, soft half-smile",
  "camera": "eye level, plate perspective, foreground chair edge softly out of focus as a framing layer, SHE sharp in the middle ground",
  "light": "low warm sun from camera-right, glowing edge light on the satin, cube reflecting bright sky behind her for separation, soft haze in the distance",
  "editorial_grade": "luxury desert editorial; medium-format film look, Kodak Portra 400; sand-camel-ivory-gold palette; sculpted contrast, creamy highlights, gentle halation, fine grain; luminous real skin",
  "negative": "no flat light, no HDR, no broken reflection, no duplicated SHE, no extra chairs, no logos, no face change, no revealing clothing"
}
```

### A3 — butterfly chair with the HIDDEN cup · LOOK 1 · plate hidden_mirror_cube.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: mirror cube, stone ruins, sand, sky, the white butterfly chairs and round white side tables in their exact positions. Remove background people, fill with matching sand.",
  "subject": "SHE (@image1), seated, knees-up framing.",
  "styling": "LOOK 1: camel silk-satin high-neck blouse and palazzo trousers, tan suede mules, gold cuff, gold drop earrings; cream top-handle bag on the side table",
  "pose": "seated in the front-left white butterfly chair, legs crossed at the knee, back elongated, white HIDDEN cup held in one hand at collarbone height, other hand resting on the chair arm, gaze past camera-right toward the cube",
  "expression": "calm luxury, soft eyes, closed-lip smile",
  "camera": "slightly above eye level, 85 mm editorial compression feel within the plate, SHE fills ~60% of frame height, cube behind softly defocused",
  "light": "warm directional key from camera-right on face and satin, cool sky fill in shadows, golden rim on hair",
  "editorial_grade": "quiet-luxury Pinterest editorial; medium-format film, Portra 400; sculpted contrast, deep soft shadows, creamy highlights, fine grain; real skin texture with healthy glow",
  "negative": "no flat light, no HDR, no extra cups, no changed chair, no deformed hands (five fingers), no logos except the existing HIDDEN cup, no face change"
}
```

### A4 — the bamboo lantern · LOOK 1 · plate hidden_lantern_pole.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the bamboo pole, its arm and rope lashing, the woven rattan lantern at the same height and angle, the clean sky gradient. No added objects.",
  "subject": "SHE (@image1), waist-up.",
  "styling": "LOOK 1: camel silk-satin high-neck long-sleeve blouse, gold cuff on the raised wrist, gold drop earrings catching the sun",
  "pose": "standing just right of the pole, one hand resting high on the bamboo, body three-quarter to camera-left, profile turned toward the lantern, lantern floating above her head upper-left",
  "expression": "dreamy, eyes lowered, serene",
  "camera": "low angle looking up, plate perspective, sky as a seamless backdrop, SHE in the lower-right two thirds",
  "light": "strong warm backlight/rim from the sun behind-right outlining her profile and the satin, soft bounce fill on the face, subtle lens flare",
  "editorial_grade": "luxury editorial portrait; medium-format, Portra 400; sky turned soft warm-to-pale-blue gradient, satin highlights glowing, creamy skin with real texture, fine grain",
  "negative": "no flat light, no HDR, no second lantern, no changed pole, no logos, no face change"
}
```

### A5 — white cabana · LOOK 2 · plate hidden_cabana.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the white canopy cabana with the scalloped valance, its four dark wooden posts, the white sofa and armchairs, the wooden coffee table, the woven poufs, the potted plants, the palms and the sand.",
  "subject": "SHE (@image1), full body.",
  "styling": "LOOK 2: ivory pleated chiffon maxi gown with a high mock neck and long sleeves (opaque lining), thin gold waist belt, gold drop earrings, gold flat sandals; the pleats spill over the sofa edge onto the sand",
  "pose": "reclining on the left end of the white sofa, legs folded to one side under the gown, one arm along the sofa back, the other hand at the collarbone, looking straight at the camera",
  "expression": "warm, magnetic, soft genuine smile",
  "camera": "eye level from ~4 m, plate perspective, whole cabana framed, SHE ~30% of frame height, foreground sand slightly soft",
  "light": "late golden hour: warm sun skimming under the canopy from the side, glowing chiffon, deep cool shade inside the cabana for contrast",
  "editorial_grade": "luxury resort editorial; medium-format film, Portra 400; ivory-sand-gold palette, sculpted contrast, glowing highlights, subtle halation, fine grain",
  "negative": "no flat light, no HDR, no extra people, no changed furniture, no logos, no see-through fabric, no face change"
}
```

### A6 — long tent lounge · LOOK 2 · plate hidden_tent_lounge.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the long sand-coloured tent with its wavy edge, the row of wooden poles, the white armchairs and low tables, the poufs, the plants, the warm lights on the back wall, the sand.",
  "subject": "SHE (@image1), full body.",
  "styling": "LOOK 2: ivory pleated chiffon high-neck long-sleeve maxi gown, thin gold belt, gold drop earrings, gold flat sandals",
  "pose": "walking toward camera along the outer row of poles, fingertips trailing across a pole as she passes, gown flowing behind her in the breeze, gaze slightly down and to the side",
  "expression": "private, graceful, the start of a smile",
  "camera": "eye level, plate perspective, poles as leading lines converging behind her, SHE sharp, depth falling off softly",
  "light": "golden hour side light from outside the tent painting one side of her, warm practical lights glowing in the background, soft haze",
  "editorial_grade": "luxury editorial; medium-format film look, Portra 400; warm sand-ivory palette, rich gentle contrast, creamy highlights, fine grain",
  "negative": "no flat light, no HDR, no extra people, no logos, no see-through fabric, no face change"
}
```

### A7 — dunes at sunset, back view · LOOK 2 · plate hidden_dunes_sunset.jpg
```json
{
  "task": "luxury fashion editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only (hair and silhouette must match @image1).",
    "@image2": "LOCATION PLATE — the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the dune line, the hazy pink sky, the sun disc at the same position on the right. Remove the foreground cup. Nothing else added.",
  "subject": "SHE (@image1), seen from behind.",
  "styling": "LOOK 2: ivory pleated chiffon high-neck long-sleeve maxi gown with a long train of fabric lifting in the wind, thin gold belt, barefoot, gold sandals hanging from one hand",
  "pose": "walking barefoot up the dune toward the sun, free arm slightly out, gown and hair streaming sideways in the wind",
  "expression": "not visible (back view)",
  "camera": "low from the sand, plate perspective, SHE small in the upper-middle third, footprints leading to her as a foreground line",
  "light": "sunset backlight, glowing translucent edge of the chiffon (still opaque body), warm halo rim around her silhouette",
  "editorial_grade": "cinematic luxury editorial; medium-format film, Portra 400; pink-gold-sand palette, soft bloom around the sun, fine grain",
  "negative": "no flat light, no HDR, no second person, no changed sun position, no text"
}
```

---

## B. Bella's pool (plate pool_bella.jpg)

Look "Rooftop Resort": ivory silk long-sleeve kaftan with fine gold embroidery at the neckline, worn over a black high-neck one-piece swimsuit; gold flat sandals, sculptural gold earrings, oversized tortoiseshell sunglasses.

### B1 — on the lounger
```json
{
  "task": "luxury resort editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — Bella's real pool, the exact place."
  },
  "location_lock": "Keep @image2 unchanged: the rooftop infinity pool with blue mosaic tiles and sparkling water, the steel ladder on the left, the drainage grate, the stone deck and its marks, the planters and trees, the dark cube structure, the tower on the right, the far skyline, the clouds and the sun position, the grey lounger in the foreground. Remove Bella's legs.",
  "subject": "SHE (@image1).",
  "styling": "ivory silk long-sleeve kaftan with gold-embroidered neckline over a black high-neck one-piece swimsuit, gold flat sandals, sculptural gold earrings, tortoiseshell sunglasses held in one hand",
  "pose": "half-reclining on the grey lounger, propped on one elbow, legs long and crossed at the ankle toward the pool, silk pooling over the lounger edge, face three-quarters to camera",
  "expression": "sun-kissed calm, soft closed-lip smile",
  "camera": "same position and wide perspective as @image2, SHE in the lower half, pool and sky above",
  "light": "midday sun behind clouds top-right acting as a soft backlight, sparkling water, warm reflected fill from the stone deck on her face",
  "editorial_grade": "luxury resort editorial; medium-format film look, Portra 400; azure-ivory-gold palette, deep clean blues without oversaturation, creamy highlights, gentle contrast, fine grain; real glowing skin",
  "negative": "no flat light, no HDR, no extra people, no changed buildings or clouds, no logos, no face change, no revealing clothing"
}
```

### B2 — at the pool edge
```json
{
  "task": "luxury resort editorial photo: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — Bella's real pool, the exact place."
  },
  "location_lock": "Keep @image2 unchanged: pool, tiles, ladder, deck, planters, cube structure, tower, skyline, clouds, sun. Remove the legs and the foreground lounger edge; extend the deck with matching stone.",
  "subject": "SHE (@image1), full body.",
  "styling": "ivory silk gold-embroidered kaftan over a black high-neck one-piece, gold flat sandals, sculptural gold earrings",
  "pose": "standing at the pool edge just right of the ladder, back three-quarters to camera, looking over her shoulder at the lens, one hand lifting the kaftan hem slightly, silk moving in the breeze",
  "expression": "light, graceful, soft smile",
  "camera": "same angle and perspective as @image2, SHE ~45% of frame height",
  "light": "sun top-right as backlight, rim on hair and silk, water sparkle behind her",
  "editorial_grade": "luxury resort editorial; medium-format, Portra 400; azure-ivory-gold palette, sculpted contrast, creamy highlights, fine grain",
  "negative": "no flat light, no HDR, no extra people, no changed buildings, no logos, no face change, no revealing clothing"
}
```

---

## C. Pinterest locations (original woman removed, place kept)

### C1 — rooftop with Burj Khalifa · plate pin_burj_khalifa_rooftop.jpg
```json
{
  "task": "luxury evening editorial photo: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the place, remove the original woman completely; take nothing from her (face, hair, body, dress)."
  },
  "location_lock": "Keep @image2 unchanged: Burj Khalifa in the centre, the surrounding towers, the glass railing, the stone floor, the pastel sunset sky, the camera angle.",
  "subject": "SHE (@image1), full body.",
  "styling": "champagne-gold hand-sequinned column gown, high bateau neckline, long sleeves, floor length, no slit; gold mules, diamond-look drop earrings, slim gold bracelet",
  "pose": "where the original woman stood: in front of the railing, three-quarter body, one arm resting along the rail, other hand light on the hip, chin slightly down, eyes to camera",
  "expression": "quiet power, soft closed-lip smile",
  "camera": "plate perspective, full body, Burj Khalifa rising directly above her head",
  "light": "blue-hour-meets-sunset: soft pastel sky light, warm low sun kissing one side of her face, sequins sparkling with tiny controlled highlights",
  "editorial_grade": "luxury evening editorial; medium-format film look, Portra 400; champagne-blush-dusty-blue palette, rich gentle contrast, creamy highlights, fine grain",
  "negative": "no flat light, no HDR, no trace of the original woman, no straps, no sweetheart neckline, no logos, no face change"
}
```

### C2 — beach daybed with Ain Dubai · plate pin_jbr_ain_dubai_beach.jpg
```json
{
  "task": "luxury beach editorial photo: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the beach, remove the original woman completely; take nothing from her."
  },
  "location_lock": "Keep @image2 unchanged: the Ain Dubai wheel, the umbrellas, the white loungers and distant people, the sea, the sand, the beige daybed, the sky.",
  "subject": "SHE (@image1).",
  "styling": "sand-coloured silk long-sleeve maxi shirt-dress buttoned to the collar, fabric draping to the calves; gold watch, stacked thin gold bracelets, rimless tinted sunglasses",
  "pose": "lying on her stomach on the beige daybed, propped on her forearms, chin resting on one hand, an open hardcover book under the other hand, lower legs raised and crossed at the ankles",
  "expression": "dreamy, relaxed, gentle closed-lip smile",
  "camera": "plate perspective at daybed level, Ain Dubai above her head",
  "light": "warm hazy late sun from the left, golden rim on hair, soft sea glow",
  "editorial_grade": "luxury beach editorial; medium-format film, Portra 400; sand-gold-pale-aqua palette, gentle contrast, creamy highlights, fine grain",
  "negative": "no flat light, no HDR, no swimwear, no bare back, no trace of the original woman, no logos, no face change"
}
```

### C3 — selfie with Burj Al Arab · plate pin_burj_al_arab_beach.jpg
```json
{
  "task": "luxury lifestyle editorial selfie: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the beach, remove the original woman completely; take nothing from her."
  },
  "location_lock": "Keep @image2 unchanged: Burj Al Arab on the left, the sea, the waves, the beach, the sky, the selfie angle.",
  "subject": "SHE (@image1), chest-up selfie.",
  "styling": "black silk-satin long-sleeve mock-neck top, black silk maxi skirt, stacked gold bangles on the extended arm, sculptural gold earrings",
  "pose": "arm-extended selfie toward camera-left, head slightly tilted, hair moving in the sea breeze",
  "expression": "warm, natural, soft smile, both eyes open, no wink",
  "camera": "phone front camera perspective as in @image2, Burj Al Arab over her shoulder",
  "light": "golden sunset on the face, soft backlight in the hair",
  "editorial_grade": "high-end lifestyle editorial selfie; film-like warmth, gentle contrast, creamy highlights, fine grain; real skin",
  "negative": "no flat light, no HDR, no wink, no sheer panels, no low neckline, no trace of the original woman, no logos, no face change"
}
```

---

Honest limit: an edit model may slightly redraw small plate details, and a strong grade can shift the plate's colours. Run one test frame (A3 or C1 recommended) and compare with the plate before running the rest.
