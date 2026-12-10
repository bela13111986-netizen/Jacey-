# Jacey — Dubai photoshoot, JSON prompts (10.12.2026)

How to use (each JSON = one generation, copy-paste whole block):
- @image1 = Jacey face reference: `assets/jacey_ref_2026-12-08.png` (Higgsfield media 7a617dd0-70e8-4725-a0c9-cd0d16021e77). Always uploaded FIRST.
- @image2 = location plate from `assets/locations/dubai/` (named in each JSON). Always uploaded SECOND.
- Model: an image-EDIT model with references (Nano Banana Pro / GPT Image in Higgsfield). Keep the plate's own aspect ratio (do not outpaint). Crop to 4:5 for the feed afterwards.

---

## A. HIDDEN desert café — photoshoot (one outfit, 7 poses)

Outfit for all 7 (same in every frame): ivory washed-linen long-sleeve button-up shirt, collar buttoned to a modest height, sleeves loosely rolled to the forearm, softly tucked into matching high-waisted wide-leg ivory linen trousers that reach the ankle; flat tan leather slide sandals; thin gold hoop earrings, delicate gold watch, small tan woven straw shoulder bag.

### A1 — under the HIDDEN sign (plate: hidden_sign.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only. Face, nose, lips, eyes, skin, hair and proportions exactly as @image1. Never alter. Never describe or beautify.",
    "@image2": "LOCATION PLATE — the exact background. Not a style reference."
  },
  "location_lock": "Keep @image2 pixel-faithful: the hanging HIDDEN letters on the wire, their order, angle and spacing, the palm tree on the right, the low buildings and tents on the horizon, the dune, the sand texture, the sky gradient and clouds, the camera angle, lens perspective and horizon line. Do not add, remove, move, resize or restyle anything. Only add SHE.",
  "subject": "SHE (@image1) only, one person.",
  "outfit": "ivory washed-linen long-sleeve shirt buttoned to a modest collar, sleeves rolled to forearm, tucked into high-waisted wide-leg ivory linen trousers to the ankle, flat tan leather slides, thin gold hoops, delicate gold watch, small tan woven straw shoulder bag",
  "pose": "standing on the sand in the lower-middle third, three-quarter turn toward camera-left, chin lifted, eyes looking up at the HIDDEN letters, one hand lightly holding the bag strap, weight on the back leg, relaxed shoulders",
  "expression": "quiet curiosity turning into a soft closed-lip smile; no wide laugh, no squint",
  "camera": "low angle from ~1 m, 28 mm equivalent, deep focus so the letters stay sharp, SHE occupies ~35% of frame height, feet visible and planted in the sand with soft footprints",
  "lighting": "match @image2: late golden hour, warm sun from camera-right, cool blue sky fill, natural shadow of SHE cast onto the sand in the same direction as the palm shadow",
  "realism": "real skin microtexture, natural linen creases and slight breeze movement, true colours, Kodak Portra 400 film look, fine grain, no HDR, no plastic skin, no orange cast",
  "negative": "no extra people in focus, no second woman, no changed letters, no new props, no text other than the existing HIDDEN sign, no face change, no smaller lips, no altered nose, no revealing clothing, no AI glow"
}
```

### A2 — walking past the mirror cube (plate: hidden_mirror_cube.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only. Face, nose, lips, eyes, skin, hair and proportions exactly as @image1. Never alter.",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 pixel-faithful: the mirrored cube and what it reflects, the ruined stone walls on both sides, the white butterfly chairs and small round white tables in the foreground, the sand, the sky and the camera angle. Remove only the small background people; fill the space with matching sand. Do not move or restyle any object.",
  "subject": "SHE (@image1) only.",
  "outfit": "same ivory linen shirt and wide-leg ivory linen trousers, tan slides, gold hoops, gold watch, straw shoulder bag",
  "pose": "mid-stride walking from left to right between the chairs and the mirror cube, body in profile, head turned three-quarters toward camera, one hand brushing hair behind the ear, trousers flowing with the step; her reflection is visible in the mirror cube and matches her pose",
  "expression": "relaxed, unposed, a soft half-smile as if she just noticed the camera",
  "camera": "eye level, 35 mm, SHE in the middle ground at ~45% frame height, focus on SHE, foreground chairs slightly soft",
  "lighting": "match @image2: soft late-afternoon haze, warm low sun, gentle shadows on the sand",
  "realism": "real skin texture, natural fabric motion, film grain, true colours, no HDR",
  "negative": "no broken reflection, no duplicated SHE, no extra chairs, no face change, no revealing clothing, no text"
}
```

### A3 — in the butterfly chair with the HIDDEN cup (plate: hidden_mirror_cube.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 exactly: mirror cube, stone ruins, sand, sky, the white butterfly chairs and round white side tables in their exact positions. Remove the background people and fill with matching sand. Nothing else changes.",
  "subject": "SHE (@image1) only.",
  "outfit": "same ivory linen shirt and wide-leg ivory linen trousers, tan slides, gold hoops, gold watch; straw bag on the sand beside the chair",
  "pose": "seated in the front-left white butterfly chair, legs crossed at the knee, leaning back slightly, holding a white HIDDEN takeaway cup in both hands at chest height, head tilted, looking off camera-right toward the cube",
  "expression": "content, calm, eyes soft, closed-lip smile",
  "camera": "slightly above eye level, 50 mm, three-quarter angle, SHE fills ~60% of frame height, background mirror cube gently out of focus",
  "lighting": "match @image2 soft warm haze, gentle highlight on face from camera-right",
  "realism": "cup paper texture and small HIDDEN logo crisp, real hands with 5 fingers, natural nails, skin microtexture, fine film grain",
  "negative": "no extra cups, no changed chair design, no deformed hands, no face change, no revealing clothing"
}
```

### A4 — the bamboo lantern (plate: hidden_lantern_pole.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 exactly: the bamboo pole, its arm and rope lashing, the woven rattan lantern hanging at the same height and angle, the clean blue-to-pale sky. Do not add any objects.",
  "subject": "SHE (@image1) only, framed from the waist up.",
  "outfit": "same ivory linen shirt, gold hoops, gold watch",
  "pose": "standing just right of the bamboo pole, one hand resting on the pole at shoulder height, body three-quarter to camera-left, face turned toward the lantern, the lantern above her head in the upper-left of the frame",
  "expression": "dreamy, eyes half-lowered, serene",
  "camera": "low angle looking up, 35 mm, sky as a clean backdrop, SHE in the lower-right two thirds",
  "lighting": "match @image2: bright late-afternoon sun from camera-right, warm rim light on hair and shoulder",
  "realism": "linen weave visible, natural skin, film grain, true colours",
  "negative": "no second lantern, no changed pole, no face change, no text, no revealing clothing"
}
```

### A5 — white cabana lounge (plate: hidden_cabana.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 exactly: the white canopy cabana with the scalloped valance, its four dark wooden posts, the white sofa and armchairs, the wooden coffee table, the round woven poufs, the potted plants, the palms and the sand. Nothing moves, nothing is added.",
  "subject": "SHE (@image1) only.",
  "outfit": "same ivory linen shirt and wide-leg ivory linen trousers, tan slides on the sand, gold hoops, gold watch",
  "pose": "sitting on the left end of the white sofa, legs folded to one side, one arm along the sofa back, the HIDDEN cup on the coffee table, looking straight at the camera",
  "expression": "warm, friendly, soft genuine smile with relaxed eyes",
  "camera": "eye level from ~4 m, 40 mm, whole cabana in frame, SHE at ~30% frame height",
  "lighting": "match @image2: bright soft daylight, shade under the canopy, sunlit sand in front",
  "realism": "natural shadows under the canopy, fabric texture, film grain, no HDR",
  "negative": "no extra people, no changed furniture, no face change, no revealing clothing"
}
```

### A6 — long tent lounge (plate: hidden_tent_lounge.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 exactly: the long sand-coloured tent with its wavy edge, the wooden poles in a row, the white armchairs and low tables, the poufs, the plants, the warm lights on the back wall, the sand. Nothing added or moved.",
  "subject": "SHE (@image1) only.",
  "outfit": "same ivory linen shirt and wide-leg ivory linen trousers, tan slides, gold hoops, gold watch, straw bag on the shoulder",
  "pose": "walking toward camera along the outer row of poles, one hand touching a wooden pole as she passes, looking slightly down and to the side",
  "expression": "relaxed, private moment, the beginning of a smile",
  "camera": "eye level, 50 mm, leading lines of the poles converge behind her, focus on SHE, deep background soft",
  "lighting": "match @image2: warm hazy evening light, soft shade under the tent",
  "realism": "natural walking motion, linen movement, film grain, true colours",
  "negative": "no extra people, no face change, no revealing clothing, no text"
}
```

### A7 — dunes at sunset, back view (plate: hidden_dunes_sunset.jpg)
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only (hair and silhouette must match @image1).",
    "@image2": "LOCATION PLATE — the exact background."
  },
  "location_lock": "Keep @image2 exactly: the dune line, the hazy pink sky and the sun disc at the same position on the right. Remove the foreground cup. Nothing else added.",
  "subject": "SHE (@image1) only, seen from behind.",
  "outfit": "same ivory linen shirt and wide-leg ivory linen trousers, sandals in her hand",
  "pose": "walking barefoot away from camera up the dune toward the sun, sandals hanging from one hand, the other arm slightly out for balance, light breeze moving the shirt and hair",
  "expression": "not visible (back view)",
  "camera": "low angle from the sand, 35 mm, SHE small in the upper-middle third, footprints leading to her",
  "lighting": "match @image2: sunset backlight, warm rim light around the silhouette, soft haze",
  "realism": "real footprints, fine sand grain, film grain, no HDR",
  "negative": "no second person, no changed sun position, no text"
}
```

---

## B. Bella's pool (plate: pool_bella.jpg — Bella's own photo)

### B1 — on the lounger
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — Bella's real pool. The exact background."
  },
  "location_lock": "Keep @image2 pixel-faithful: the rooftop infinity pool with blue mosaic tiles and sparkling water, the steel ladder on the left, the drainage grate, the stone deck and its marks, the planters, the trees, the dark cube structure, the tower on the right, the far skyline, the clouds and the sun position, the grey lounger in the foreground. Remove Bella's legs from the lounger. Nothing else changes.",
  "subject": "SHE (@image1) only.",
  "outfit": "ivory linen long-sleeve shirt worn open over a black high-neck one-piece swimsuit, ivory linen wide-leg trousers, oversized tortoiseshell sunglasses held in one hand",
  "pose": "half-reclining on the grey lounger in the foreground, legs crossed at the ankle toward the pool, propped on one elbow, face turned three-quarters to camera",
  "expression": "sun-warmed, calm, soft closed-lip smile",
  "camera": "same camera position, height and lens as @image2 (wide phone lens), SHE in the lower half, pool and sky above",
  "lighting": "match @image2: bright midday sun behind the clouds top-right, sparkle on the water, soft fill on her face",
  "realism": "real skin texture with slight sheen, natural fabric, phone-camera look matching @image2",
  "negative": "no extra people, no changed buildings, no changed clouds, no face change, no revealing clothing"
}
```

### B2 — at the pool edge
```json
{
  "task": "photoreal edit: insert one woman into an existing location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — Bella's real pool. The exact background."
  },
  "location_lock": "Keep @image2 exactly: pool, tiles, ladder, deck, planters, cube structure, tower, skyline, clouds, sun. Remove the legs and the foreground lounger edge; extend the deck in matching tiles. Nothing else changes.",
  "subject": "SHE (@image1) only.",
  "outfit": "same open ivory linen shirt over a black high-neck one-piece swimsuit, ivory linen wide-leg trousers",
  "pose": "standing at the pool edge just right of the ladder, back three-quarters to camera, looking over her shoulder at the camera, one hand holding the shirt collar",
  "expression": "light, playful but gentle, soft smile",
  "camera": "same angle and lens as @image2, SHE at ~40% frame height",
  "lighting": "match @image2 sunlight and water sparkle",
  "realism": "natural skin, fabric moving slightly in the breeze, phone-camera look",
  "negative": "no extra people, no changed buildings, no face change, no revealing clothing"
}
```

---

## C. Pinterest locations (the original woman is REMOVED; only the place is kept)

### C1 — rooftop with Burj Khalifa (plate: pin_burj_khalifa_rooftop.jpg)
```json
{
  "task": "photoreal edit: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the place, remove the woman completely. Do not take her face, hair, body or dress."
  },
  "location_lock": "Keep @image2 exactly: Burj Khalifa in the centre, the surrounding towers, the glass railing, the stone floor, the pastel sunset sky and the camera angle. Only the woman is replaced.",
  "subject": "SHE (@image1) only.",
  "outfit": "ankle-length champagne silk crepe column dress with a high bateau neckline and elbow-length sleeves, no slit; white minimalist heeled mules, thin gold bracelet, small gold earrings",
  "pose": "same spot as the original woman: standing in front of the railing, body three-quarter, one arm resting along the railing, the other relaxed by her side, weight on one hip, head turned to camera",
  "expression": "calm confidence, soft closed-lip smile",
  "camera": "same as @image2: eye level, 35 mm, full body, Burj Khalifa rising directly above her head",
  "lighting": "match @image2: soft pastel sunset, gentle warm light on the face",
  "realism": "silk sheen and natural folds, real skin, fine film grain, no HDR",
  "negative": "no trace of the original woman, no blonde hair unless in @image1, no tight sweetheart neckline, no straps, no face change"
}
```

### C2 — beach daybed with Ain Dubai (plate: pin_jbr_ain_dubai_beach.jpg)
```json
{
  "task": "photoreal edit: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the beach, remove the woman completely. Do not take her face, hair, body or clothes."
  },
  "location_lock": "Keep @image2 exactly: the Ain Dubai wheel, the umbrellas, the white loungers and people far behind, the sea, the sand, the beige daybed, the sky. Only the woman is replaced.",
  "subject": "SHE (@image1) only.",
  "outfit": "ivory linen long-sleeve maxi shirt-dress buttoned to the collar, fabric draping naturally to the calves; gold watch, thin gold bracelet, rimless tinted sunglasses",
  "pose": "lying on her stomach on the beige daybed, propped on her forearms, chin resting on one hand, an open book under her other hand, lower legs raised and crossed at the ankles behind her",
  "expression": "relaxed, dreamy, gentle closed-lip smile",
  "camera": "same as @image2: low angle from the daybed level, 35 mm, Ain Dubai above her head",
  "lighting": "match @image2: warm hazy late-afternoon sun from the left",
  "realism": "linen texture, real skin, book pages slightly bent, film grain",
  "negative": "no swimwear, no bare back, no trace of the original woman, no face change"
}
```

### C3 — selfie with Burj Al Arab (plate: pin_burj_al_arab_beach.jpg)
```json
{
  "task": "photoreal edit: replace the person in a location photo",
  "references": {
    "@image1": "SHE — identity reference only, face exactly as @image1.",
    "@image2": "LOCATION PLATE — keep the beach, remove the woman completely. Do not take her face, hair, body or clothes."
  },
  "location_lock": "Keep @image2 exactly: Burj Al Arab on the left, the sea, the waves, the beach, the sky and the selfie camera angle.",
  "subject": "SHE (@image1) only, selfie.",
  "outfit": "black fine-knit crew-neck top with short sleeves, black linen maxi skirt, stacked gold bangles, chunky gold earrings",
  "pose": "arm-extended selfie toward camera-left, head slightly tilted, hair moving in the sea breeze",
  "expression": "warm, natural, soft smile with both eyes open; no wink",
  "camera": "same as @image2: phone front camera, slight wide-angle, chest-up framing, Burj Al Arab over her shoulder",
  "lighting": "match @image2: soft golden sunset light on the face",
  "realism": "phone-selfie realism, real skin texture, natural hair strands",
  "negative": "no wink, no sheer panels, no low neckline, no trace of the original woman, no face change"
}
```

---

Notes
- Plates in `assets/locations/dubai/` were cut from Bella's Hidden video (720×1280) and her screenshots; the Pinterest crops still contain the original women, so the prompts remove them.
- Honest limit: even an edit model can slightly redraw small details of a plate. Generate one test frame first and compare it with the plate before running the rest.
