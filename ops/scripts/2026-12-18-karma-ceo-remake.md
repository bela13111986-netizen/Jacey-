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
| 1 | 0.00–2.20 | WIDE, eye level, static | She stands on the curb, left of frame, in PROFILE facing RIGHT, holding the bag against her body at the waist. The sedan is already by the curb on the right. 0.25: a brown slush wave erupts from its wheel. 0.50–0.75: it hits her full body. 1.00–2.20: she stands frozen, soaked, mouth opening in a silent gasp (1.25). The car pulls away to the right. | — |
| 2 | 2.20–5.00 | MCU, rear side window of the sedan, static | 2.25–2.50: he leans out of the window, a big open laugh. 2.75–4.25: he says the line with a mocking smirk. 4.25–4.50: the car starts moving away to the right. 4.75: he laughs again, head tilted back. | HE: "Merry Christmas, sweetheart." |
| 3 | 5.00–10.00 | CU, frontal, centred, static | Wet slush stains on her forehead and cheek, drops on the skin. 5.00–5.60: brows raised and pinched, eyes wet, lips parted: hurt. 5.75–6.60: lips press together, chin tight: holding back tears. 6.75–7.75: eyes close slowly. 7.75–9.00: eyes closed; lips part in one shaky exhale (8.25). 9.25–10.00: eyes open, glossy, lips parted, still hurt. No tears roll. | — |
| 4 | 10.00–11.75 | MCU, frontal, centred | He sits in a white armchair. A tall window with a red-bow wreath and snow is behind him, with crystal sconces. Legs apart, forearms crossed at the waist. His right hand turns the gold watch on his left wrist. Smug half-smile, looking off camera-left, then right (11.50). | — |
| 5 | 11.75–13.70 | MEDIUM, he sits left, she stands right | The assistant stands to his right, head bowed, looking down at him, hands behind her back. She says the line. 13.25: he looks up at her, brows raised, self-satisfied grin. | ASSISTANT: "You can come in." |
| 6 | 13.75–15.70 | MEDIUM, side profile, camera tracks right | 13.75: he rises from the chair, leaning forward. 14.25–15.00: walking right in profile, he buttons his jacket with both hands. Passes white columns, brass sconces and gold-framed paintings. Chin up, smug. | — |
| 7 | 15.75–17.45 | MEDIUM WIDE, from behind him, static | He walks away from camera towards the tall double doors, which are ALREADY OPEN; inside are a red carpet and wreaths. The assistant stands right of the doorway. 16.00–16.50: she turns her head into the office and says the line. 16.75–17.45: she looks back at him, neutral. | ASSISTANT: "Your next candidate is here." |
| 8 | 17.50–17.95 | INSERT, wide, static | The empty CEO office: dark wood desk, brass lamp, burgundy leather chair FACING CAMERA, empty. Garland on the window sill, snowy skyline, red carpet. | — |
| 9 | 18.00–19.60 | CU, frontal, centred | 18.00: confident, faint smile. 18.50: eyes widen. 18.75: lips part. 19.00–19.60: frozen shock. | — |
| 10 | 19.65–24.65 | MCU, frontal, she sits in a burgundy leather chair | 19.75–20.25: eyes down, she turns a page of the resume with her right hand. 20.50–23.50: still reading, she says the line calmly, unhurried. 23.75: she lifts her eyes to him. 24.00–24.50: cool, steady look, a hint of a knowing smile. | SHE: "You have an impressive resume but something is missing." |
| 11 | 24.70–26.15 | ECU, frontal | Wide eyes, frozen. 25.00: he says the word, lips barely moving. Stunned. | HE: "What?" |
| 12 | 26.20–28.50 | CU, frontal, END FRAME | 26.25–27.00: she holds his eyes, a soft closed-mouth smile. 27.25: she says the word with a small warm smile, teeth visible. 27.75–28.50: a calm smile, slight head tilt, holds. | SHE: "Kindness." |

## C. Asset Map
| Label | File | Controls | Must NOT take from it |
|---|---|---|---|
| JACEY | `assets/jacey_ref_kindness_2026-12-18.jpg` | face, hair, silver hoop earrings, red nails | black top, sunlight, background |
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
| G3 | Shots 9–12 (office) | JACEY, HIM, COAT, BLOUSE, OFFICE (5) | text + references to video | 10 s (reference 10.5 s; shot 10 is shortened by 0.5 s, see E) |

The price is quoted from Higgsfield before each launch. Each part launches only after Bella's "да".

## E. Assembly Guide
- **Cuts at the reference timecodes:** 2.20 / 5.00 / 10.00 / 11.75 / 13.75 / 15.75 / 17.50 / 18.00 / 19.65 / 24.65 / 26.20. End at 28.50.
- **G2:** use 0.00–7.50, cut at the reference points.
- **G3 inside the part:** shot 9 0.0–1.6, shot 10 1.6–6.2, shot 11 6.2–7.7, shot 12 7.7–10.0.
  - In montage, shot 10 runs 4.6 s instead of 5.0 s. This is the only deviation from the reference timing and keeps the part within the 10 s generation.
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
Upload order: @image1 JACEY, @image2 HIM, @image3 BAG, @image4 STREET, @image5 CAR, @image6 COAT (coat_sentaler_shawl_wrap_caramel_front.jpg), @image7 BLOUSE, @image8 BOOTS (boots_larroude_cindy_hi_black.jpg)

```
REFERENCES
SHE ALWAYS means @image1. HE ALWAYS means @image2. Never merge or blend their faces. Keep her face exactly as in @image1: nose, lips, eyes, brows, jawline, skin texture and proportions unchanged; hair, silver hoop earrings and red nails as in @image1. From @image1 take ONLY her identity: NOT its black top, NOT its sunlight, NOT its background. From @image2 take ONLY his face and haircut. The bag is EXACTLY the bag in @image3. Street, building, garlands, slush, light, colour and film look EXACTLY as in @image4. The black sedan EXACTLY as in @image5. Her coat is EXACTLY the coat in @image6 (take only the coat: NOT the model, NOT the boots she wears there). Her boots are EXACTLY the boots in @image8: black smooth leather, knee-high, pointed toe, high thin stiletto heel. Her blouse is EXACTLY the white linen blouse in @image7, buttoned to the neck. Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
Christmas morning, Manhattan. She waits at the curb. A spoiled young man in the back of a black sedan has his driver hit the slush next to her on purpose, soaks her, and laughs. She is hurt, close to tears, but swallows it in silence.
FINAL GOAL: the viewer feels the injustice and is fully on her side.

FORMAT
9:16 vertical, exactly 10.0 seconds, 3 shots, hard cuts at 2.2s and 5.0s. 35mm film look, cold overcast winter daylight, natural skin microtexture, real fabric weight, no HDR, no plastic skin, no yellow or orange cast.

GEOGRAPHY
She stands on the sidewalk edge in the LEFT third of the frame, body in strict PROFILE facing frame-RIGHT. The building with Christmas garlands and lit entrance is behind her. A ridge of grey slush and snow lines the curb at her feet. The black sedan stands at the curb in the RIGHT half of the frame, then drives off to the RIGHT. Yellow cabs pass in the background.

WARDROBE (fixed)
SHE: the caramel shawl-collar wrap coat from @image6, belted, over the white linen blouse from @image7 buttoned to the neck, the black knee-high stiletto boots from @image8, the bag from @image3 held against her waist with her left forearm, left hand on its handles. HE: dark wool coat, burgundy wool scarf, ivory turtleneck.

TIMELINE

SHOT 1, 0.0–2.2s: WIDE, 35mm lens, eye level, locked-off, full figure.
0.0–0.25s: she stands still in profile, calm, looking down the street, waiting.
0.25s: the sedan's rear wheel hits the slush; a thick brown-grey wave of slush erupts upward from the curb on frame-right.
0.5–0.75s: the wave hits her from feet to head; slush and water spray across her coat, bag and the side of her face; she flinches only slightly, too shocked to move.
1.0–2.2s: she stands frozen, coat streaked with wet slush, drops falling off the hem; at 1.25s her mouth opens in a silent gasp and stays open. The sedan rolls away to the right.
SOUND: wet city traffic, tyre hiss, the heavy slap of the slush, dripping.

SHOT 2, 2.2–5.0s: MEDIUM CLOSE-UP on the sedan's rear side window, 50mm, static, wet black paint with water beads and a chrome window frame as in @image5.
2.2–2.6s, EVENT → REACTION: HE leans out of the open window, sees her soaked and bursts into a big open-mouthed laugh. Motive: he finds her humiliation entertaining. His expression says: "Look at her."
2.75–4.25s: still leaning out, a mocking smirk, he says the line slowly, with fake sweetness.
4.25–4.6s: the sedan starts pulling away to the right; the camera stays, the window slides right in frame.
4.75–5.0s: he throws his head back and laughs again as he leaves.
DIALOGUE (HE, mocking, American accent): "Merry Christmas, sweetheart."
SOUND: engine pulling away, his laugh fading.

SHOT 3, 5.0–10.0s: CLOSE-UP, 85mm, frontal, face centred, static, warm round bokeh of Christmas lights behind her. Wet grey slush marks on her forehead and one cheek, tiny drops on the skin and hair.
Emotion chain: SHOCK → HURT → HOLDING BACK TEARS → SILENT BREATH → HURT, STILL STANDING.
5.0–5.6s: brows raised and pinched together, eyes wet and glossy, lips parted. Cause: she has just been humiliated in public. Her expression says: "Why would anyone do that?"
5.75–6.6s: she presses her lips together, chin tight, holding back tears. She will not cry here.
6.75–7.75s: she closes her eyes slowly.
7.75–9.0s: eyes stay closed; at 8.25s her lips part and she lets out one slow, shaky exhale.
9.25–10.0s: she opens her eyes, glossy, lips slightly parted, looking just past the camera, hurt but standing.
No tears running down, no sobbing, no anger, no smile.
SOUND: muffled street, one breath.

PHYSICAL REALISM
Slush is heavy, wet and dirty; it falls with gravity, darkens and streaks the coat, and drips. One car, one splash. The bag stays against her waist in shot 1 and never changes hands or floats.

NEGATIVE
No face change or morphing, no second splash, no extra people in focus, no text or logos, no slow motion, no duplicated hands, no sunshine, no smile from her in shot 3.

FINAL FRAME
Her close-up, eyes open, glossy and hurt. Hard cut at 10.0s.

HARD RULES
Her face only from @image1; his only from @image2. Bag only from @image3. Street only from @image4; car only from @image5. She faces frame-right in shot 1. Exactly 10.0s, hard cuts at 2.2s and 5.0s.
```

## PART 2 / G2: 8 s
Upload order: @image1 HIM, @image2 ASSISTANT, @image3 LOBBY (plate_lobby), @image4 LOBBY WINDOWS (plate_lobby_windows)

```
REFERENCES
HE ALWAYS means @image1. THE ASSISTANT ALWAYS means @image2. Never merge or blend their faces. From @image1 take ONLY his face and haircut; from @image2 ONLY her face and hair. The reception room, its light, colours and film look EXACTLY as in @image3 (white columns, brass sconces, gold-framed paintings, armchairs) and @image4 (tall window, red-bow wreath, falling snow, crystal sconces, snowy Christmas tree). Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
Hours later the same young man waits for the top job interview of his life, completely sure of himself. The assistant calls him in. He walks to the CEO's office as if he already owns it.
FINAL GOAL: his arrogance peaks right before the fall.

FORMAT
9:16 vertical, exactly 8.0 seconds, 4 shots, hard cuts at 1.75s, 3.75s and 5.75s. 35mm film look matching @image3 and @image4, warm practical light, natural skin, no HDR.

GEOGRAPHY
The window with the wreath is behind his armchair. The assistant stands to HIS LEFT (frame-right). The open double doors to the CEO office are further to the RIGHT. He always moves frame-RIGHT. Keep the 180° line.

WARDROBE (fixed)
HE: navy suit with gold buttons, white shirt, burgundy-and-white striped tie, gold watch on his left wrist, signet ring. ASSISTANT: white blouse, black pencil skirt, black heels, hair pulled back.

TIMELINE

SHOT 4, 0.0–1.75s: MEDIUM CLOSE-UP, 50mm, frontal, centred, static; he sits in a white armchair, the wreath window behind him.
He sits back, legs apart, forearms crossed at his waist; his right fingers slowly turn the gold watch on his left wrist. Smug half-smile, eyes drifting to frame-left, then to frame-right at 1.5s. Motive: he is admiring the place he believes is his. His expression says: "This job is mine."

SHOT 5, 1.75–3.75s: MEDIUM, 35mm, static; he sits frame-left, the assistant stands frame-right next to his chair, head bowed, looking down at him, hands behind her back.
1.75–2.9s: she says the line, polite and neutral.
3.25–3.75s: he looks up at her, brows raised, a self-satisfied grin.
DIALOGUE (ASSISTANT, polite, neutral, American accent): "You can come in."

SHOT 6, 3.75–5.75s: MEDIUM, side profile, 40mm, camera tracking right with him.
3.75–4.1s: he rises from the armchair, leaning forward.
4.25–5.0s: walking frame-right in profile, he buttons his jacket with both hands.
5.0–5.75s: he keeps walking past white columns and brass sconces, chin up, pleased.

SHOT 7, 5.75–8.0s: MEDIUM WIDE, 35mm, static, from behind him.
He walks away from camera towards tall double dark-wood doors that are ALREADY OPEN (red carpet and wreaths inside, candle sconces either side). The assistant stands just right of the doorway; at 6.0s she turns her head into the office and says the line, then looks back at him, neutral, as he reaches the doorway.
DIALOGUE (ASSISTANT, into the office): "Your next candidate is here."

SOUND (whole part): quiet office ambience, his footsteps, distant traffic through the glass.

NEGATIVE
The same suit and tie in every shot, one assistant only, the doors are open from the start (no one opens them), no text, no logos, no extra people, no face morphing.

FINAL FRAME
His back in the open doorway, the assistant to the right. Hard cut at 8.0s.

HARD RULES
His face only from @image1, hers only from @image2. Room only from @image3 and @image4. He moves frame-right. Exactly 8.0s, hard cuts at 1.75s, 3.75s and 5.75s.
```

## PART 3 / G3: 10 s
Upload order: @image1 JACEY, @image2 HIM, @image3 COAT, @image4 BLOUSE, @image5 OFFICE

```
REFERENCES
SHE ALWAYS means @image1. HE ALWAYS means @image2. Never merge or blend their faces. Keep her face exactly as in @image1: nose, lips, eyes, brows, jawline, skin texture and proportions unchanged; hair, silver hoop earrings and red nails as in @image1. From @image1 take ONLY her identity: NOT its black top, NOT its sunlight, NOT its background. From @image2 take ONLY his face and haircut. Her coat is EXACTLY the coat in @image3 (caramel alpaca, wide shawl collar, wrap front, ribbed cuffs). Her blouse is EXACTLY the white linen blouse in @image4, buttoned to the neck. Office, burgundy leather, windows with the grey snowy skyline, light, colour and film look EXACTLY as in @image5. Do NOT use any reference as the first frame. The model does not know the rest of the film: everything needed is written here.

STORY
He enters the CEO's office and sees the CEO: the woman he soaked and laughed at this morning. Calm, unhurried, she reads his resume and gives the verdict in one word.
FINAL GOAL: instant karma. She wins with class, not revenge.

FORMAT
9:16 vertical, exactly 10.0 seconds, 4 shots, shot / reverse shot, hard cuts at 1.6s, 6.2s and 7.7s. 35mm film look matching @image5, natural skin microtexture, no HDR, no yellow cast.

GEOGRAPHY
She sits facing camera in a high-back burgundy leather chair, a window with the grey skyline behind her. He stands across the desk facing her. Her eyeline: slightly up, just camera-left of the lens. His eyeline: slightly down, just camera-right of the lens. Keep the 180° line.

TIMELINE

SHOT 9, 0.0–1.6s: CLOSE-UP of HIM, 75mm, frontal, centred, dark wood behind.
Emotion chain: CONFIDENCE → RECOGNITION → SHOCK.
0.0–0.4s: confident, a faint smile.
0.5s: his eyes widen. Cause: he recognises her. His expression says: "No. It's her."
0.75s: his lips part.
1.0–1.6s: frozen, not breathing.

SHOT 10, 1.6–6.2s: MEDIUM CLOSE-UP of HER, 65mm, frontal; she wears the coat from @image3 over the blouse from @image4.
1.6–2.1s: eyes down, she turns a page of his paper resume with her right hand.
2.2–5.4s: still reading, eyes down, she says the line calmly, unhurried, almost casual.
5.5s: she lifts her eyes to him.
5.7–6.2s: a cool, steady look, the hint of a knowing smile at one corner of her mouth. Her expression says: "I remember you."
DIALOGUE (SHE, calm, soft, American accent): "You have an impressive resume but something is missing."

SHOT 11, 6.2–7.7s: EXTREME CLOSE-UP of HIM, 85mm, frontal.
Wide eyes, frozen. At 6.5s he says the word, lips barely moving, stunned. Motive: he still hopes he misheard.
DIALOGUE (HE, quiet, thrown): "What?"

SHOT 12, 7.7–10.0s: CLOSE-UP of HER, 85mm, frontal, static. END FRAME.
Emotion chain: STILLNESS → VERDICT → QUIET KINDNESS.
7.7–8.5s: she holds his eyes, soft closed-mouth smile, silence.
8.75s: she says the word gently, with a small warm smile, teeth just visible.
9.2–10.0s: a calm smile, slight head tilt, she holds still. The coat collar and the blouse are visible. Keep the lower third of the frame clean.
DIALOGUE (SHE, gentle, final): "Kindness."
No smirk, no wink, no laugh, no raised eyebrow.

PHYSICAL REALISM
The resume is a few sheets of white paper; the page turns with real paper weight and stays in her hands in shot 10. The coat sits naturally on her shoulders, with soft alpaca texture.

NEGATIVE
No face change or morphing, no fur, no different coat, no open neckline, no text or logos on screen, no extra people, no slow motion.

FINAL FRAME
Her close-up, calm kind smile, looking at him. Hard cut at 10.0s.

HARD RULES
Her face only from @image1, his only from @image2. Coat only from @image3, blouse only from @image4, office only from @image5. Exactly 10.0s, hard cuts at 1.6s, 6.2s and 7.7s.
```
