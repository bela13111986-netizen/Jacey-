# "Kindness": 1:1 remake of Bella's reference reel (v3, 18.12)

Status: script, frame-accurate breakdown and 3 prompts. Nothing generated. Each part launches only after Bella's "да" and an exact price.
Bella's rule: locations, shots, timing, lines, staging and facial acting EXACTLY as in her reel. Only the characters and their clothes change.
Built to Dreamfall's 12 layers plus FRAMEWORK's 11 systems (`ops/prompting/framework_11_systems.md`).

---

## A. Creative Blueprint
- **Story.** Christmas morning in Manhattan. A spoiled young man in a black sedan splashes a woman with slush and mocks her. The same day he walks into his dream job interview, and the CEO is her. She rejects him with one word: "Kindness."
- **Core intention:** instant karma. The viewer feels the injustice, then the relief, then wants to share.
- **Visual identity:** 35mm film look, cold winter daylight outside, warm practical light inside. Exactly as in the reference reel.
- **Attention strategy:** the splash in the first 0.5 s, then her hurt face, then the reveal.
- **Progression:** humiliation → his arrogance → shock → verdict.
- **Brand layer:**
  - Category: fashion and accessories.
  - Product moments:
    - Little Liffner Belted Tote Mini, dark brown suede (shot 1);
    - SENTALER Suri Alpaca shawl-collar wrap coat, caramel (shots 10 and 12);
    - With Nothing Underneath Kew blouse, white linen (shots 10 and 12);
    - Larroudé Cindy Hi Boot, black leather, 3.8" stiletto (shot 1, full figure).
  - End frame: Jacey close-up, smiling; lower third clean for a logo.
  - Caption ends with: "Brands: this could be your product. DM for collabs."

## B. Timeline Map (from the reference, frame-checked at 4 fps)
| # | Timecode | Shot | What happens (frame by frame) | Line |
|---|---|---|---|---|
| 1 | 0.00–2.20 | WIDE, eye level, static | She stands on the curb, left of frame, in PROFILE facing RIGHT, the bag hanging in the crook of her LEFT elbow, in front of her waist. Camera on the sidewalk at her left side. The sedan is already by the curb on the right. 0.25: a brown slush wave erupts from its wheel. 0.50–0.75: it hits her full body. 1.00–2.20: she stands frozen, soaked, mouth opening in a silent gasp (1.25). The car pulls away to the right. | — |
| 2 | 2.20–5.00 | MCU, rear side window of the sedan, static | 2.25–2.50: he leans out of the window, a big open laugh. 2.75–4.25: he says the line with a mocking smirk. 4.25–4.50: the car starts moving away to the right. 4.75: he laughs again, head tilted back. | HE: "Merry Christmas, sweetheart." |
| 3 | 5.00–10.00 | CU, frontal, centred, static | Wet slush stains on her forehead and cheek, drops on the skin. 5.00–5.60: brows raised and pinched, eyes wet, lips parted: hurt. 5.75–6.60: lips press together, chin tight: holding back tears. 6.75–7.75: eyes close slowly. 7.75–9.00: eyes closed; lips part in one shaky exhale (8.25). 9.25–10.00: eyes open, glossy, lips parted, still hurt. No tears roll. | — |
| 4 | 10.00–11.75 | MCU, frontal, centred | He sits in a white armchair. A tall window with a red-bow wreath and snow is behind him, with crystal sconces. Legs apart, forearms crossed at the waist. His right hand turns the gold watch on his left wrist. Smug half-smile, looking off camera-left, then right (11.50). | — |
| 5 | 11.75–13.70 | MEDIUM, he sits left, she stands right | The assistant stands frame-right (his left), body turned to him, head bowed, looking down at him, hands behind her back. She says the line. 13.25: he looks up at her, brows raised, self-satisfied grin. | ASSISTANT: "You can come in." |
| 6 | 13.75–15.70 | MEDIUM, side profile, camera tracks right | 13.75: he rises from the chair, leaning forward. 14.25–15.00: walking right in profile, he buttons his jacket with both hands. Passes white columns, brass sconces and gold-framed paintings. Chin up, smug. | — |
| 7 | 15.75–17.45 | MEDIUM WIDE, from behind him, static | He walks away from camera towards the tall double doors, which are ALREADY OPEN; inside are a red carpet and wreaths. The assistant stands right of the doorway, turned toward him, hand near the door; white flowers far left. 16.00–16.50: she turns her head into the office and says the line. 16.75–17.45: she looks back at him, neutral. | ASSISTANT: "Your next candidate is here." |
| 8 | 17.50–17.95 | INSERT, wide, static | The empty CEO office: dark wood desk, brass lamp, burgundy leather chair FACING CAMERA, empty. Garland on the window sill, snowy skyline, red carpet. | — |
| 9 | 18.00–19.60 | CU, frontal, centred | Looks STRAIGHT INTO THE LENS (POV). 18.00: confident, faint smile. 18.50: eyes widen. 18.75: lips part. 19.00–19.60: frozen shock. | — |
| 10 | 19.65–24.65 | MCU, frontal, she sits in a burgundy leather chair | 19.75–20.25: eyes down, she turns a page of the resume with her right hand. 20.50–23.50: still reading, she says the line calmly, unhurried. 23.75: she lifts her eyes STRAIGHT INTO THE LENS (POV). 24.00–24.50: cool, steady look, a hint of a knowing smile. | SHE: "You have an impressive resume but something is missing." |
| 11 | 24.70–26.15 | ECU, frontal | Looks STRAIGHT INTO THE LENS. Wide eyes, frozen. 25.00: he says the word, lips barely moving. Stunned. | HE: "What?" |
| 12 | 26.20–28.50 | CU, frontal, END FRAME | Looks STRAIGHT INTO THE LENS. 26.25–27.00: she holds his eyes, a soft closed-mouth smile. 27.25: she says the word with a small warm smile, teeth visible. 27.75–28.50: a calm smile, slight head tilt, holds. | SHE: "Kindness." |

## C. Asset Map
| Label | File | Controls | Must NOT take from it |
|---|---|---|---|
| JACEY | `assets/jacey_ref_kindness_film35_2026-12-18.jpg` | face, hair, silver hoop earrings, red nails | black top, sunlight, background |
| HIM | `assets/refs_incoming/karma-ceo/pinterest/man_D_short_hair.jpg` | face, haircut | his clothes in the photo, background |
| ASSISTANT | `assets/refs_incoming/karma-ceo/pinterest/assistant_D_white_shirt_office.jpg` | face, hair | the background |
| BAG | `assets/refs_incoming/karma-ceo/products/bag_littleliffner_belted_tote_mini_a.jpg` | the exact bag | — |
| COAT | `assets/refs_incoming/karma-ceo/products/coat_sentaler_shawl_wrap_caramel_front.jpg` | the exact coat | the model's face and pose |
| BLOUSE | `assets/refs_incoming/karma-ceo/products/blouse_wnu_kew_white_b.jpg` | the exact blouse | the model's face |
| BOOTS | `assets/refs_incoming/karma-ceo/products/boots_larroude_cindy_hi_black.jpg` | the exact boots | — |
| STREET | `assets/refs_incoming/karma-ceo/plates/plate_street.jpg` | street, facade, garlands, slush, light | — |
| CAR | `assets/refs_incoming/karma-ceo/plates/plate_car.jpg` | black sedan body, wet paint, chrome | — |
| LOBBY | `assets/refs_incoming/karma-ceo/plates/plate_lobby.jpg` + `plate_lobby_windows.jpg` | reception room, columns, sconces, windows, wreath | — |
| OFFICE | `assets/refs_incoming/karma-ceo/plates/plate_office.jpg` | CEO office, desk, chair, skyline, light | — |

## D. Generation Queue (Seedance 2.5, 480p, 9:16)
| # | Purpose | References (minimum set) | Method | Duration |
|---|---|---|---|---|
| G1 | Shots 1–3 (street) | JACEY, HIM, BAG, STREET, CAR, COAT, BLOUSE, BOOTS (8) | text + references to video | 10 s |
| G2 | Shots 4–7 (reception) | HIM, ASSISTANT, LOBBY ×2 (4) | text + references to video | 8 s (the 7.45 s used) |
| — | Shot 8 (office insert, 0.45 s) | OFFICE plate | **post-production**: the still from the reel with a slow push-in, free. Too short to generate reliably. | 0.45 s |
| G3 | Shots 9–12 (office) | JACEY, HIM, COAT, BLOUSE, OFFICE (5) | text + references to video | 11 s (the reference's 10.5 s used, no shortening) |

The price is quoted from Higgsfield before each launch. Each part launches only after Bella's "да".

## E. Assembly Guide
- **Cuts at the reference timecodes:** 2.20 / 5.00 / 10.00 / 11.75 / 13.75 / 15.75 / 17.50 / 18.00 / 19.65 / 24.65 / 26.20. End at 28.50.
- **G2:** use 0.00–7.50, cut at the reference points.
- **G3 inside the part:** shot 9 0.0–1.6, shot 10 1.6–6.6, shot 11 6.6–8.15, shot 12 8.15–10.5; use 0.0–10.5. All timings equal the reference (Bella, 18.12: one to one, no deviations).
- **Captions as in the reel:** white bold serif, centred, lower-middle third, sentence case, on screen exactly while the line is spoken.
- **Sound:**
  - Each generation keeps its own native dialogue.
  - Under the whole film: soft piano Christmas music.
  - Duck the music under the lines.
  - About 0.5 s of near-silence before "Kindness."
- **Export:** 1080×1920, H.264.

## F. Consistency Notes
- **SHE:**
  - one outfit for the whole film (Bella, 18.12): caramel SENTALER coat over the white WNU linen blouse buttoned to the neck, Larroudé Cindy Hi black leather knee-high boots, pointed toe, high stiletto;
  - street: plus the brown suede bag held against her waist with her left arm; the slush soaks the coat;
  - office: the same coat, clean and dry;
  - both: silver hoops and red nails.
- **HE:**
  - street: dark wool coat, burgundy wool scarf, ivory turtleneck;
  - office: navy suit with gold buttons, white shirt, burgundy-and-white striped tie, gold watch on his left wrist.
- **ASSISTANT:** white blouse, black pencil skirt, black heels, hair pulled back.
- **Screen direction:** on the street the action moves to the RIGHT; in the reception he always moves to the RIGHT; in the office she sits facing camera, and the eyelines cross the desk.
- **Light:** cold overcast daylight outside; warm sconces and lamps inside.
- **Honest limits:**
  - Seedance may slightly change faces between parts.
  - Four cuts in 8 s (G2) is near the model's limit; if a cut blends, it is fixed in montage, not with a new generation, unless Bella asks.
  - Nothing has been tested yet.

---

## PART 1 / G1: 10 s
Upload order: @image1 JACEY, @image2 HIM, @image3 BAG, @image4 STREET, @image5 CAR, @image6 COAT, @image7 BLOUSE, @image8 BOOTS

```
REFERENCES
SHE ALWAYS means @image1. HE ALWAYS means @image2. Never merge or blend their faces. Keep her face exactly as in @image1: nose, lips, eyes, brows, jawline, skin texture and proportions unchanged; hair, silver hoop earrings and red nails as in @image1. From @image1 take ONLY her identity: NOT its black top, NOT its sunlight, NOT its background. From @image2 take ONLY his face and haircut. Bag EXACTLY as @image3. Street, building, garlands, slush, light, colour and film look EXACTLY as @image4. Black sedan EXACTLY as @image5. Coat EXACTLY as @image6 (only the coat: NOT the model, NOT her boots). Blouse EXACTLY as @image7, buttoned to the neck. Boots EXACTLY as @image8. Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
Christmas morning, Manhattan. She waits at the curb. A spoiled young man in the back of a black sedan has his driver hit the slush next to her on purpose, soaks her, and laughs. She is hurt, close to tears, and swallows it in silence.
FINAL GOAL: the viewer feels the injustice and is fully on her side.

FORMAT
9:16 vertical, exactly 10.0 seconds, 3 shots, hard cuts at 2.2s and 5.0s. 35mm film look, cold overcast winter daylight, soft and even, no direct sun. Natural skin microtexture, real fabric weight.

FILM LOOK (identical in every shot, matching the street, car, lobby and office reference images)
A late-1990s Hollywood romantic drama shot on 35mm film, Kodak Vision 500T stock, spherical vintage lenses: a real movie frame, not digital video.
- Organic, visible but fine film grain over the whole frame, including the shadows and the skin.
- Soft, gentle contrast; blacks slightly lifted and milky, never crushed; highlights roll off softly, never clipped.
- Halation: a soft warm glow around practical lights, sconces, garland bulbs and bright windows; round creamy bokeh.
- Colour: cool, muted grey-blue exteriors and snow; warm cream, gold, burgundy and deep red accents; desaturated greens; natural skin tones, warm but never yellow or orange.
- Slightly soft vintage-lens sharpness, gentle edge falloff, a light bloom on highlights.
- No HDR, no digital sharpening, no smooth plastic skin, no modern teal-and-orange grade, no oversaturation.

HER FACE ON FILM (critical)
@image1 is already a 35mm film still of her: take who she is from it (the exact face, every proportion, nose, lips, eyes, brows, jawline, her make-up, hair, earrings, nails) and keep the same film texture on her face. Do NOT take its close selfie framing, its black top or its background. She is filmed by a movie camera on 35mm film:
- photographed at a normal portrait distance with a 50–85mm lens, so the features look natural and calm, while every proportion stays exactly as in @image1;
- soft, diffused, flattering movie light from the scene itself, gentle shadow under the cheekbones and jaw, light that wraps around the face;
- real skin with pores, fine texture and soft peach fuzz, a natural satin finish, no shine, no beauty filter, no smoothing;
- the same fine film grain on her skin as on the rest of the frame, soft film highlights on the forehead and nose, never blown out;
- living eyes: real moisture, small catchlights from the scene's lights, natural blinking;
- her face belongs to the same film as everything else: same grain, same softness, same colour.
She must look like the lead actress of a 1990s Hollywood film, not like an AI image or a selfie pasted into a movie.

ACTING STYLE (most important)
Naturalistic, underplayed screen acting, as in a real American drama shot like real life. Emotions live inside: they show in the eyes, the breath and tiny muscle changes, never in big faces. Reactions start a beat late and stay small, exactly as real people react. Nobody performs for the camera. No theatrical expressions, no mugging, no exaggerated brows or mouth, no posing, no cartoon villain, no soap-opera crying.

GEOGRAPHY (one fixed axis for the whole part)
The sidewalk is on frame-LEFT; the street is on frame-RIGHT. She stands at the curb edge, in profile, facing frame-RIGHT (down the street). Behind her, filling the background: a cream stone building with Christmas garlands, red ribbons and warm lit lamps over the entrance. Grey slush and dirty snow piles lie along the curb at her feet. The black sedan arrives from behind camera, along the curb on frame-RIGHT, and drives away to frame-RIGHT. A yellow cab passes far in the background on the left.

WARDROBE (fixed)
SHE: caramel shawl-collar wrap coat from @image6, belted, to mid-calf; white linen blouse from @image7 buttoned to the neck under it; black knee-high stiletto boots from @image8; the bag from @image3 hanging in the crook of her LEFT elbow, in front of her waist, left hand resting on its top. HE: dark wool coat, burgundy wool scarf, ivory turtleneck.

SHOT 1, 0.0–2.2s, WIDE
CAMERA: on the sidewalk, about 4 m from her, at her LEFT side, lens at chest height, level, 35mm, locked-off, no movement. She is full figure, head in the upper fifth of the frame, placed on the left third, facing frame-right. The street and the car occupy the right half. Deep focus on her, the building softly sharp.
ACTION:
0.00–0.25s: she stands still, weight on both feet, looking down the street to frame-right, waiting for a cab; calm, neutral face.
0.25s: the sedan's rear wheel hits the slush beside her; a thick wave of brown-grey slush erupts upward from the curb, from frame-right toward her.
0.50–0.75s: the wave covers her from boots to head; slush and water spray across the coat, bag and the right side of her face; she flinches only a little, eyes squeezing shut for a moment, too shocked to move.
1.00–1.25s: the spray falls away; she stands frozen in the same profile, coat streaked with wet grey slush, drops falling from the hem.
1.25–2.20s: her lips part a little with a short involuntary intake of breath; she stays still, stunned, the way people really freeze for a second; she does not wipe anything. The sedan rolls away to frame-right.
SOUND: wet city traffic, tyre hiss, the heavy slap of slush, dripping, a faint gasp.

SHOT 2, 2.2–5.0s, MEDIUM CLOSE-UP
CAMERA: in the street, facing the sedan's rear passenger window from outside, lens at window height, slightly below his eyes, 50mm, locked-off. The window frame fills the frame diagonally, wet black paint with water beads, chrome trim, a door handle at the bottom right. Focus on his face; the decorated street behind softly blurred.
ACTION:
2.20–2.60s, EVENT → REACTION: he leans his head and shoulders out of the open window, looks back at her soaked, and laughs for real: a loose, genuine laugh of someone who truly finds it funny, not a villain's laugh. Motive: her humiliation entertains him. His expression says: "Look at her."
2.75–4.25s: still leaning out, an easy, careless smile; he says the line casually, lightly teasing, eyes on her (just off frame-left of the lens).
4.25–4.60s: the sedan starts pulling away; the camera stays; the window slides toward frame-right.
4.75–5.00s: he laughs again, his head tipping back slightly, as he goes.
DIALOGUE (HE, mocking, American accent): "Merry Christmas, sweetheart."
SOUND: idling engine, then pulling away, his laugh fading.

SHOT 3, 5.0–10.0s, CLOSE-UP
CAMERA: directly in front of her, lens at eye level, 85mm, locked-off, no zoom. Face centred, from the top of the head to the coat collar; eyes on the upper third line. Background: warm round bokeh of Christmas lights and dark greenery. Focus on her eyes.
MAKE-UP STATE: wet grey slush clumps on her forehead and hairline, drops of slush water running down one cheek, tiny drops on the skin, damp strands of hair. This stays identical for the whole shot.
ACTION (her eyes look into the lens, slightly above it):
Emotion chain: SHOCK → HURT → HOLDING BACK TEARS → SILENT BREATH → HURT BUT STANDING.
5.00–5.60s: a barely visible tension between the brows, eyes wet and glossy, lips slightly parted; the face stays almost still, the hurt is held inside. Cause: she has just been humiliated in public. Her expression says: "Why would anyone do that?"
5.75–6.60s: she closes her lips and presses them together, a tiny, barely visible tremble in the chin; she will not cry here.
6.75–7.75s: her eyelids lower slowly until closed.
7.75–9.00s: eyes closed; at 8.25s her lips part and she lets out one slow, shaky exhale.
9.25–10.00s: she opens her eyes, glossy, lips slightly parted, looking into the lens, still hurt.
No tears running down, no sobbing, no anger, no smile, no head movement.
SOUND: muffled street, her one breath.

PHYSICAL REALISM
Slush is heavy, wet and dirty; it falls with gravity, darkens and streaks the coat and drips from it. One car, one splash. The bag stays in the crook of her left elbow and never changes hands or floats.

NEGATIVE
No theatrical or exaggerated acting. No face change or morphing, no second splash, no extra people in focus, no text or logos, no slow motion, no duplicated hands, no sunshine, no smile from her in shot 3, no camera movement in any shot, no change of camera side.

FINAL FRAME
Her close-up, eyes open into the lens, glossy and hurt. Hard cut at 10.0s.

HARD RULES
Her face only from @image1; his only from @image2. Bag @image3, street @image4, car @image5, coat @image6, blouse @image7, boots @image8. Shot 1: camera at her left side, she faces frame-right. Exactly 10.0s, hard cuts at 2.2s and 5.0s.
```

## PART 2 / G2: 8 s
Upload order: @image1 HIM, @image2 ASSISTANT, @image3 LOBBY (plate_lobby), @image4 LOBBY WINDOWS (plate_lobby_windows)

```
REFERENCES
HE ALWAYS means @image1. THE ASSISTANT ALWAYS means @image2. Never merge or blend their faces. From @image1 take ONLY his face and haircut; from @image2 ONLY her face and hair. The reception room, light, colours and film look EXACTLY as @image3 (white columns, brass sconces, gold-framed paintings, cream armchairs) and @image4 (tall window, red-bow wreath, falling snow, crystal sconces, snowy Christmas tree). Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
Hours later the same young man waits for the top job interview of his life, completely sure of himself. The assistant calls him in. He walks to the CEO's office as if he already owns it.
FINAL GOAL: his arrogance peaks right before the fall.

FORMAT
9:16 vertical, exactly 8.0 seconds, 4 shots, hard cuts at 1.75s, 3.75s and 5.75s. 35mm film look matching @image3 and @image4, warm practical light from sconces plus cool daylight from the window, natural skin.

FILM LOOK (identical in every shot, matching the street, car, lobby and office reference images)
A late-1990s Hollywood romantic drama shot on 35mm film, Kodak Vision 500T stock, spherical vintage lenses: a real movie frame, not digital video.
- Organic, visible but fine film grain over the whole frame, including the shadows and the skin.
- Soft, gentle contrast; blacks slightly lifted and milky, never crushed; highlights roll off softly, never clipped.
- Halation: a soft warm glow around practical lights, sconces, garland bulbs and bright windows; round creamy bokeh.
- Colour: cool, muted grey-blue exteriors and snow; warm cream, gold, burgundy and deep red accents; desaturated greens; natural skin tones, warm but never yellow or orange.
- Slightly soft vintage-lens sharpness, gentle edge falloff, a light bloom on highlights.
- No HDR, no digital sharpening, no smooth plastic skin, no modern teal-and-orange grade, no oversaturation.

ACTING STYLE (most important)
Naturalistic, underplayed screen acting, as in a real American drama shot like real life. Emotions live inside: they show in the eyes, the breath and tiny muscle changes, never in big faces. Reactions start a beat late and stay small, exactly as real people react. Nobody performs for the camera. No theatrical expressions, no mugging, no exaggerated brows or mouth, no posing, no cartoon villain, no soap-opera crying.

GEOGRAPHY (one fixed axis)
The tall window with the wreath is on the far wall, behind his white armchair. The assistant stands at HIS LEFT side, which is frame-RIGHT. The open double doors to the CEO office are further frame-RIGHT. He always moves toward frame-RIGHT. The camera always stays on the same side of this line.

WARDROBE (fixed)
HE: navy double-breasted suit with gold buttons, white shirt with cufflinks, burgundy-and-white striped tie, gold watch on his left wrist, gold signet ring on his right hand. ASSISTANT: white blouse, black pencil skirt below the knee, black heels, hair pulled back in a low bun.

SHOT 4, 0.0–1.75s, MEDIUM CLOSE-UP
CAMERA: directly in front of him, lens at his chest height, slightly below eye level, 50mm, locked-off. He is centred, framed from the top of the head to the knees, the wreath window and two crystal sconces symmetrical behind him. Focus on him.
ACTION: he sits deep in the white armchair, legs apart, forearms crossed over his lap; his right fingers slowly turn the gold watch on his left wrist. 0.0–1.2s: a relaxed, self-satisfied look, almost no smile, eyes drifting toward frame-left as if admiring the room. 1.5s: eyes drift to frame-right. Motive: he admires the place he believes is already his. His expression says: "This job is mine."

SHOT 5, 1.75–3.75s, MEDIUM
CAMERA: in front of them, a little wider, lens at sitting-head height, 35mm, locked-off. He sits in the lower LEFT of the frame in the white armchair; the assistant stands on the RIGHT, full height cut at the knees, beside the armchair, body turned toward him, head bowed, looking down at him, hands behind her back. The window with the wreath and the snowy tree sit between them in the background.
ACTION: 1.75–2.90s: she says the line, polite and neutral. 2.90–3.20s: he holds still. 3.25–3.75s: he raises his eyes to her, with a small confident smile.
DIALOGUE (ASSISTANT, polite, neutral, American accent): "You can come in."

SHOT 6, 3.75–5.75s, MEDIUM, SIDE PROFILE
CAMERA: at his RIGHT side, lens at chest height, 40mm, tracking slowly to frame-right with him at his walking speed. He is seen in right profile, facing frame-right, framed from the head to the hips.
ACTION: 3.75–4.10s: he rises out of the armchair, leaning forward. 4.25–5.00s: walking toward frame-right, he buttons his jacket with both hands, head up, a faint confident look. 5.00–5.75s: he keeps walking past white columns, brass sconces and gold-framed paintings.

SHOT 7, 5.75–8.0s, MEDIUM WIDE, FROM BEHIND
CAMERA: directly behind him, lens at shoulder height, 35mm, locked-off. He is in the centre-left, his back to camera, walking away into depth. In front of him: tall double dark-wood doors, ALREADY OPEN, with wreaths and candle sconces on both sides, a red carpet and a dark wood office beyond. White flowers on the far left. The assistant stands just right of the doorway, facing toward him, one hand near the open door.
ACTION: 5.75–6.00s: he walks toward the doors. 6.00–6.50s: she turns her head over her shoulder into the office and says the line. 6.75–8.00s: she looks back at him, neutral, as he reaches the doorway.
DIALOGUE (ASSISTANT, into the office): "Your next candidate is here."

SOUND (whole part): quiet office ambience, his footsteps on the floor, distant traffic through the glass.

NEGATIVE
No theatrical or exaggerated acting. The same suit and tie in every shot, one assistant only, the doors are open from the start (no one opens them), no camera crossing the axis, no text, no logos, no extra people, no face morphing.

FINAL FRAME
His back in the open doorway, the assistant to the right. Hard cut at 8.0s.

HARD RULES
His face only from @image1, hers only from @image2. Room only from @image3 and @image4. He always moves frame-right; the assistant is always frame-right of him. Exactly 8.0s, hard cuts at 1.75s, 3.75s and 5.75s.
```

## PART 3 / G3: 11 s
Upload order (19.12, Bella): @image1 JACEY = `assets/jacey_robe_loose_retouch_film35_2026-12-19.jpg`, @image2 HIM, @image3 COAT + BLOUSE (one image `coat_blouse_combo_noface.jpg`), @image4 OFFICE

```
REFERENCES
SHE ALWAYS means @image1. HE ALWAYS means @image2. Never merge or blend their faces. Keep her face exactly as in @image1: nose, lips, eyes, brows, jawline, skin texture and proportions unchanged; her hair EXACTLY as in @image1: long, loose, dark wavy hair falling below the chest, worn down over the shoulders and the coat in every shot of her. From @image1 take ONLY her identity and hair: NOT its white robe, NOT its necklace, NOT its sunlight, NOT its background. From @image2 take ONLY his face and haircut. Coat and blouse EXACTLY as @image3: the caramel alpaca coat (wide shawl collar, wrap front, ribbed cuffs) and the white linen blouse buttoned to the neck. The office, burgundy leather, tall windows with the grey snowy skyline, light, colour and film look EXACTLY as @image4. Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
He enters the CEO's office and sees the CEO: the woman he soaked and laughed at this morning. Calm, unhurried, she reads his resume and gives the verdict in one word.
FINAL GOAL: instant karma. She wins with class, not revenge.

FORMAT
9:16 vertical, exactly 11.0 seconds, 4 shots, hard cuts at 1.6s, 6.6s and 8.15s. Shot / reverse shot as POINT-OF-VIEW: each of them looks DIRECTLY INTO THE LENS, as if looking at the other. 35mm film look matching @image4, soft grey daylight from the window, natural skin microtexture.

FILM LOOK (identical in every shot, matching the street, car, lobby and office reference images)
A late-1990s Hollywood romantic drama shot on 35mm film, Kodak Vision 500T stock, spherical vintage lenses: a real movie frame, not digital video.
- Organic, visible but fine film grain over the whole frame, including the shadows and the skin.
- Soft, gentle contrast; blacks slightly lifted and milky, never crushed; highlights roll off softly, never clipped.
- Halation: a soft warm glow around practical lights, sconces, garland bulbs and bright windows; round creamy bokeh.
- Colour: cool, muted grey-blue exteriors and snow; warm cream, gold, burgundy and deep red accents; desaturated greens; natural skin tones, warm but never yellow or orange.
- Slightly soft vintage-lens sharpness, gentle edge falloff, a light bloom on highlights.
- No HDR, no digital sharpening, no smooth plastic skin, no modern teal-and-orange grade, no oversaturation.

HER FACE ON FILM (critical)
@image1 is already a 35mm film still of her: take who she is from it (the exact face, every proportion, nose, lips, eyes, brows, jawline, her make-up, her long loose wavy hair below the chest) and keep the same film texture on her face. Do NOT take its close selfie framing, its robe, its necklace or its background. She is filmed by a movie camera on 35mm film:
- photographed at a normal portrait distance with a 50–85mm lens, so the features look natural and calm, while every proportion stays exactly as in @image1;
- soft, diffused, flattering movie light from the scene itself, gentle shadow under the cheekbones and jaw, light that wraps around the face;
- real skin with pores, fine texture and soft peach fuzz, a natural satin finish, no shine, no beauty filter, no smoothing;
- the same fine film grain on her skin as on the rest of the frame, soft film highlights on the forehead and nose, never blown out;
- living eyes: real moisture, small catchlights from the scene's lights, natural blinking;
- her face belongs to the same film as everything else: same grain, same softness, same colour.
She must look like the lead actress of a 1990s Hollywood film, not like an AI image or a selfie pasted into a movie.

ACTING STYLE (most important)
Naturalistic, underplayed screen acting, as in a real American drama shot like real life. Emotions live inside: they show in the eyes, the breath and tiny muscle changes, never in big faces. Reactions start a beat late and stay small, exactly as real people react. Nobody performs for the camera. No theatrical expressions, no mugging, no exaggerated brows or mouth, no posing, no cartoon villain, no soap-opera crying.

GEOGRAPHY
She sits behind her desk in a high-back burgundy leather chair, the window with the grey snowy skyline behind her. He stands across the desk from her. His shots are frontal against dark wood panelling; her shots are frontal against the burgundy leather and the window.

SHOT 9, 0.0–1.6s, CLOSE-UP of HIM
CAMERA: directly in front of him, lens at eye level, 75mm, locked-off. Face centred from the top of the head to the tie knot; dark wood background, soft. Focus on his eyes. He looks straight into the lens.
ACTION (emotion chain CONFIDENCE → RECOGNITION → SHOCK):
0.00–0.40s: relaxed and confident, a faint smile.
0.50s: his eyes widen slightly and the smile drains from his face. Cause: he recognises her. His expression says: "No. It's her."
0.75s: his lips part a little.
1.00–1.60s: he goes still; a small swallow.

SHOT 10, 1.6–6.6s, MEDIUM CLOSE-UP of HER
CAMERA: directly in front of her across the desk, lens slightly above her eye level, 65mm, locked-off. Framed from the top of the head to the chest; the paper resume in her hands at the bottom of the frame. The burgundy leather chair back and the window behind her.
ACTION:
1.60–2.10s: eyes down, she turns a page of his paper resume with her right hand.
2.40–5.90s: still reading, eyes down on the paper, she says the line calmly, unhurried, almost casual.
6.00s: she lifts her eyes and looks straight into the lens.
6.10–6.60s: a calm, steady look; the faintest hint of a smile, almost not there. Her expression says: "I remember you."
DIALOGUE (SHE, calm, soft, American accent): "You have an impressive resume but something is missing."

SHOT 11, 6.6–8.15s, EXTREME CLOSE-UP of HIM
CAMERA: directly in front of him, lens at eye level, 85mm, locked-off, tighter than shot 9: from the forehead to the shirt collar. He looks straight into the lens.
ACTION: still, eyes a little wider than normal. At 6.9s he says the word quietly, confused, lips barely moving. Motive: he still hopes he misheard.
DIALOGUE (HE, quiet, thrown): "What?"

SHOT 12, 8.15–11.0s, CLOSE-UP of HER. END FRAME.
CAMERA: directly in front of her, lens at eye level, 85mm, locked-off. Face centred from the top of the head to the coat collar; window and burgundy leather softly blurred behind. She looks straight into the lens. Keep the lower third of the frame clean.
ACTION (emotion chain STILLNESS → VERDICT → QUIET KINDNESS):
8.15–9.00s: she holds his eyes in silence, a soft closed-mouth smile.
9.20s: she says the word gently, with a small warm smile, teeth just visible.
9.70–11.00s: a calm smile, a tiny head tilt, she holds still. The coat collar and the blouse are visible.
DIALOGUE (SHE, gentle, final): "Kindness."
No smirk, no wink, no laugh, no raised eyebrow.

PHYSICAL REALISM
The resume is a few sheets of white paper; the page turns with real paper weight and stays in her hands in shot 10. The coat sits naturally on her shoulders, soft alpaca texture.

NEGATIVE
No theatrical or exaggerated acting. No face change or morphing, no updo or short hair, no robe, no necklace, no fur, no different coat, no open neckline, no text or logos on screen, no extra people, no slow motion, no camera movement, no looking away from the lens except while reading in shot 10.

FINAL FRAME
Her close-up, a calm kind smile, looking into the lens. Hard cut at 11.0s.

HARD RULES
Her face only from @image1, his only from @image2. Hair long and loose below the chest as in @image1. Coat and blouse @image3, office @image4. Every shot frontal, every look straight into the lens. Exactly 11.0s, hard cuts at 1.6s, 6.6s and 8.15s.
```

---

## FIX 19.12 — Part 1, shot 3 redo (Jacey close-up only, 5.0–10.0 s)

Bella 19.12: redo only the shots with Jacey's face; keep everything else (wide shot 0–2.5 s, the man in the car 2.5–5.0 s).
Part 1 has one Jacey close-up, 5.0–10.0 s (5 s). Parts 2 and 3 are not generated yet; they will use the new face from the start.
Montage (asked for by Bella): part1_G1.mp4 0–5.0 s + the new 5 s clip = 10 s.

Storyboard (text):
- 0.0–1.5 s: ECU, three-quarter (her right side to camera), slush droplets just landed on coat collar and hair; she stands frozen, eyes open, unblinking.
- 1.5–3.5 s: a slow breath in through the nose; the jaw tightens slightly; the eyes lower for a moment, then come back up.
- 3.5–5.0 s: she slowly closes her eyes and exhales, composed and dignified. No tears. Hard cut.

References (2 only): @image1 = Jacey face (robe/updo film still, face and gathered hair only), @image2 = coat + white blouse.

PROMPT (Seedance 2.5, omni_reference, 5 s, 480p, 9:16):

Extreme close-up, 35mm film still from a late-1990s Hollywood drama. SHE ALWAYS means @image1: keep her face exactly as in @image1 — same nose, lips, eyes, eyeliner, brows, skin, gathered hair. Use @image1 ONLY for her face and hair: ignore the robe, the necklace, the earring and the restaurant. She wears the camel wool coat and the white blouse from @image2. DO NOT use any reference as the first frame.

Setting: a snowy city street in winter, soft overcast daylight, cool grey-blue background out of focus, warm blurred Christmas lights far behind her.

CAMERA: 85mm lens, locked off on a tripod, eye level, three-quarter angle on the right side of her face, framed from the top of the hair bun to the coat collar — the whole head is in frame with a little headroom, nothing cropped. Shallow depth of field, focus on her near eye. No zoom, no camera shake.

0.0–1.5 s — ACTION: a car has just splashed grey slush onto her. A few small wet drops sit on her coat collar and on loose strands of hair; her face stays clean. She stands completely still, eyes open, looking slightly off-camera to the left where the car drove away. Her expression says: "Did that really just happen?"
1.5–3.5 s — ACTION: one slow breath in through the nose; her jaw tightens very slightly, a faint tension between the brows; her eyes drop down for a moment, then come back up. No tears.
3.5–5.0 s — ACTION: she slowly closes her eyes and lets the breath out through softly parted lips, keeping her dignity. Final frame: eyes fully closed, calm, composed face. Hard cut.

DIALOGUE: none. SOUND: muffled street traffic, a car driving away, her soft exhale.

ACTING STYLE: naturalistic, underplayed, real human emotion, like a real actress in a 1990s drama — the emotion is held inside, visible only in the breath, the jaw and the eyes.

FILM LOOK: Kodak Vision 500T, late 1990s, visible organic grain, soft milky blacks, gentle halation on highlights, cool exterior tones with warm accents, natural skin texture with pores, no HDR, no plastic skin, no beauty filter.

NEGATIVE: no tears, no crying grimace, no mud or slush on the face, no half-open eyes at the end, no smile, no theatrical or exaggerated acting, no cropping of the head, no changes to the face, nose or lips, no robe, no necklace, no extra people, no text.

HARD RULES: face exactly as @image1; whole head in frame; 3/4 angle; clean face; eyes fully closed at the end; 5 s.

---

## FIX 19.12 — Shot 8 (office insert, chair turn), 1:1 from the reference
Breakdown at 24 fps (reference 17.50–18.00): wide static shot of the CEO office. A tall window with the grey snowy skyline fills the top half; a garland with warm lights on the sill; a dark wood desk across the frame with a brass desk lamp (green-gold shade) on the left and papers on the desk. Behind the desk, centred, a high-back burgundy leather executive chair with its BACK to the camera (she sits in it facing the window, hidden). 17.50–17.70: still. 17.70–18.00: the chair swivels toward camera-right; her shoulder and arm in the coat appear on the right side of the chair back; her face stays hidden. Hard cut mid-turn to his close-up.
Generation: 4 s, refs @image1 OFFICE plate, @image2 COAT. Montage: take the 0.5 s window from the start of the swivel, as in the reference.

PROMPT (Seedance 2.5, omni_reference, 4 s, 480p, 9:16):
REFERENCES
The office, desk, brass lamp, burgundy leather chair, window, snowy skyline, garland, light, colour and film look EXACTLY as @image1. The coat on her shoulder EXACTLY as @image2 (caramel alpaca, wide shawl collar; only the coat, no person from it). Do NOT use any reference as the first frame.

STORY
The young man walks into the CEO's office. The boss sits in a high-back leather chair with her back to the door, looking out of the window. The chair begins to turn: the reveal is coming.

FORMAT
9:16 vertical, exactly 4.0 seconds, one continuous shot, no cuts. Late-1990s Hollywood drama on 35mm film, Kodak Vision 500T: fine organic grain, soft contrast, milky lifted blacks, soft halation around the garland lights, cool grey daylight from the window, warm burgundy, gold and dark wood. No HDR, no digital sharpness.

CAMERA
WIDE shot from the doorway, lens at seated-head height, 35mm, locked-off on a tripod, no movement at all. Composition: the tall window with the grey snowy skyline fills the top half of the frame; a long garland with small warm lights runs along the window sill; below it the dark wood desk crosses the frame; a brass desk lamp with a dark green-gold shade on the left of the desk, a few papers and a leather folder on the desk; a red carpet in the foreground. Centred behind the desk: a high-back burgundy leather executive chair, its BACK turned to the camera. Deep focus.

ACTION
0.00–1.00s: complete stillness. The chair stands with its high back to the camera; whoever sits in it faces the window and is fully hidden by the chair back. Snow falls softly outside.
1.00–1.60s: the chair slowly and smoothly swivels on its base toward frame-right, about a quarter turn. As it turns, on the right side of the chair back appear her shoulder and arm in the caramel coat and a few strands of long dark wavy hair. Her face stays hidden behind the chair back the whole time.
1.60–4.00s: the chair stops three-quarters turned; she stays still, face still hidden. Nothing else moves.

SOUND
Quiet office, the soft creak of a leather chair turning, distant muffled city.

NEGATIVE
No face visible, no person standing, no extra people, no camera movement, no zoom, no cut, no text, no logos, no chair facing the camera at the start, no second chair, no change of the room.

FINAL FRAME
The chair three-quarters turned, her coat shoulder visible on the right, face hidden. Hard cut.

HARD RULES
Room only from @image1, coat only from @image2. Locked-off wide shot. Chair starts with its back to camera and swivels toward frame-right. Her face is never seen. Exactly 4.0s.

## FIX 19.12 — Shot 8b, chair turn continued to the end (Bella: "до конца должна повернуться")
Start frame = last frame of shot8_chair_turn.mp4 (`renders/kindness/shot8_last_frame.jpg`). 4 s. Refs: start_image = last frame, @image1 JACEY (retouch film35), @image2 COAT + BLOUSE.

PROMPT:
Continue this exact shot from the start frame: the same CEO office, the same wide locked-off camera, the same window with the snowy skyline, garland, desk, brass lamp and burgundy leather chair, the same light and 35mm film look (Kodak Vision 500T, fine grain, soft milky blacks, no HDR). SHE ALWAYS means @image1: her face exactly as in @image1 (nose, lips, eyes, brows, jawline unchanged), long loose dark wavy hair below the chest as in @image1; NOT its robe, NOT its necklace, NOT its background. She wears the caramel alpaca coat with a wide shawl collar and the white blouse buttoned to the neck EXACTLY as @image2.
CAMERA: wide, locked-off, no movement, no zoom, no cut; exactly the framing of the start frame.
0.00–1.50s: the high-back chair keeps swivelling smoothly toward the camera, continuing the same turn, until it faces the camera straight on.
1.50–4.00s: the chair stops facing the camera. She sits in it behind the desk, upright and calm, hands resting on the desk, and looks straight at the camera (at the man in the doorway); a cool, composed face, the faintest hint of a smile. She stays still. Small in the frame, full figure from the waist up above the desk.
SOUND: the soft creak of the leather chair, quiet office.
ACTING: naturalistic, underplayed; no big expression, no smirk, no wink.
NEGATIVE: no face change or morphing, no robe, no necklace, no fur, no updo, no camera movement, no zoom, no cut, no extra people, no text.
FINAL FRAME: wide shot, the chair facing the camera, she looks into the lens, calm. Hard cut.
