# Maybelline SuperStay Vinyl Ink — "Christmas lip combo" UGC (1:1 recreation of @glam.byyuliya)

Status: SCRIPT + PROMPT for Bella's approval. NOTHING LAUNCHED.

## Brand frame (CLAUDE.md)
- Category: beauty (lip makeup).
- Product moment: liner pencil → Vinyl Ink liquid lipstick, bare lips → glossy cherry vinyl lips; final close-up with both products at the chin.
- Hook 0–2.5 s: her face, wand on already-red lips, soft open-mouth look into lens (flash-forward, as in the reference).
- End frame: extreme close-up lips + products = packshot; the upper-left cheek/background area stays free for a logo.
- Caption: "The perfect red for Christmas 💋 liner + Vinyl Ink combo 🎄 / Brands: this could be your product. DM for collabs."

## Reference breakdown (ref_video.mp4, 37.2 s, one handheld take with jump cuts, no speech, music = "All I Want for Christmas Is You")
| Ref time | What happens | Emotion |
|---|---|---|
| 0.0–2.8 | HOOK flash-forward: finished red lips, liquid wand on lower lip, then wand away, mouth soft open "ahh" to lens | calm, self-assured |
| 3.0–4.0 | jump cut: bare nude lips, liner at upper-lip corner, head slightly tilted, eyes half-lowered | focus |
| 4.0–8.0 | front: lines cupid's bow, then lower lip; lips softly parted; eyes flick screen ↔ lens | concentration, relaxed |
| 8.5–9.5 | head 3/4 to her right, lines outer corner | precise |
| 10.0–10.5 | front, lips pressed, liner lowered, checks the line | quiet approval, faint half-smile |
| 11.0–12.5 | 3/4 other side, lines lower corner, mouth open | focus |
| 13.0–14.5 | front, fills the whole lip with liner, short strokes | routine ease |
| 14.5–15.5 | lowers liner, picks up the liquid lipstick, a short genuine smile off-axis | warmth, "here comes the good part" |
| 15.5–16.5 | twists cap off at chin level, draws wand | anticipation |
| 17.0–19.0 | applies liquid to lower lip centre-out, mouth relaxed open | focus |
| 19.5–20.0 | wand away, soft "o" mouth to lens | showing |
| 20.5–25.5 | 3/4, wand tip refines upper-lip edge | precision |
| 26.0–30.5 | cupid's bow touch-up, eyes down to screen then up | calm |
| 31.0 | lips pressed together once | quiet satisfaction |
| 31.5–33.5 | slow head tilt, shows lips from two angles, closed lips | confident, unhurried |
| 34.0–37.0 | jump cut to extreme close-up 3/4 lips, products at chin, lips parted → natural smile with teeth | pleased, real |

Graphic overlay "The Perfect Red" + lips sticker = post-production; not in the prompt (can be added in Instagram).

## Plan (recommended: ONE generation)
- Seedance 2.5, omni_reference, 30 s, 480p, 9:16 = **90 credits**.
- Final montage (planned now, not afterwards): hook 0–2.5 s = the generation's own 17.0–19.5 s fragment placed first, then the full 30 s → final ≈ 32.5 s. Music: added in Instagram ("Use audio" on the reference sound).
- Alternative B (more control, more expensive): two generations 13 s + 20 s = 99 credits; part 2 starts on part 1's last frame (frame cut with ffmpeg, no image generation).
- Honest risk: 480p softens lip-line detail in close-ups; 720p for 30 s = 210 credits.

## References (upload order)
- @image1 = `assets/refs_incoming/lipstick-maybelline/jacey_face_nude_2026-12-15.jpg` (Bella approved 15.12 for this video; bare-lip version of `jacey_face_redlips_2026-12-15.jpg`, face identity ONLY)
- @image2 = `product_box.png` (NOT a box: the closed Vinyl Ink product, front with prints)
- @image3 = `product_bottle_open.png` (bottle body, cap off, black threaded neck)
- @image4 = `product_liner_pencil.png`
- @image5 = `lips_result_ref.png` (final lip colour/finish swatch ONLY)
- @image6 = `lips_bare_before_ref.png` (starting bare-lip state swatch ONLY)
- @image7 = `product_cap_wand.png` (the cap with the wand, held as when applying)

## PROMPT (EN)

```
30-second vertical 9:16 beauty UGC, one handheld selfie-mode take with natural jump cuts, filmed on a phone front camera propped at face height, real Instagram creator tutorial, NOT an advert look.

REFERENCES
- SHE ALWAYS means @image1. Her face, nose, lips shape and size, eyes, skin and hair come ONLY from @image1. Never alter, slim, reshape or beautify them. Never merge with any other face. Any lip colour visible in @image1 is NOT part of her identity: take only the lip SHAPE and SIZE from it, never its colour. The applicator and black cap in her hand in @image1 are NOT the product: ignore them completely; the only lip products in the video are the ones in @image2-@image4.
- PRODUCTS (copy exactly, they are the hero of the ad):
  @image2 = the CLOSED Maybelline SuperStay Vinyl Ink: a tall square-section deep cherry-red unit, faceted body with large raised zigzag letters running along its length, white print "SUPER STAY / VINYL INK" near the top, white vertical label "MAYBELLINE NEW YORK" on the side.
  @image3 = the same product OPEN: the cherry-red faceted bottle body with its black threaded neck showing.
  @image7 = the cap with the applicator: a short cherry-red square cap with a small white label on one side, a slim deep-red stem coming out of it, ending in a doe-foot tip loaded with glossy red liquid.
  @image4 = the matching slim deep cherry-red lip liner pencil with printed text along the barrel and a light sharpened tip.
  Use ONLY these objects from @image2/@image3/@image4/@image7; ignore every hand, nail and face in them.
- @image5 = colour and finish swatch of the FINAL lips only (deep cherry red, high-shine wet vinyl, crisp darker lined edge). @image6 = swatch of the STARTING lips only (bare, natural nude, no product). @image5 and @image6 are never faces.
- DO NOT use any reference as the first frame.

LOOK & SET
Bright, quiet living room in soft overcast daylight: a large frosted window camera-right gives a soft wrap key light, a light neutral wall and ceiling behind her, softly out of focus. She wears the same red fine-knit high-neck sweater, large polished silver hoop earrings and glossy red almond nails as in @image1. Her eye makeup is as in @image1, but her lips start completely BARE, natural nude with no product (@image6).
Framing: chest-up to tight face close-up, lens ~26mm phone wide at arm's length, face fills upper two-thirds, slight handheld micro-drift. Authentic skin microtexture, visible pores, natural colour, subtle grain, no HDR, no plastic skin, no beauty filter.

ACTING NOTE
She is doing her lips while watching herself in the phone screen, which works as a mirror. Her eyes mostly rest on the screen just below the lens, glancing into the lens only at marked moments. Calm, unhurried, a quiet half-smile in the eyes. Real human micro-expressions: slight lip parting for precision, small breaths, tiny head tilts. No posing, no exaggerated pout, no wink, no smirk, no mugging, no wide laugh.

TIMELINE
0.0-2.0s | CAMERA: tight chest-up, face slightly tilted to her left. ACTION: bare nude lips. Right hand brings the liner pencil (@image4) to the left corner of her upper lip and draws the first short line; eyes half-lowered to the screen. Her expression says: "let's start."
2.0-6.0s | CAMERA: frontal, same distance. ACTION: she lines the cupid's bow with two short careful strokes, then the full lower lip outline from centre to corners; lips softly parted for precision, jaw relaxed; eyes move screen -> lens once at 4.5s, then back. Liner leaves a clean deep cherry-red line on bare lips.
6.0-8.0s | JUMP CUT. CAMERA: her head turned three-quarter to her right, window light wraps across the cheek. ACTION: she lines the outer corner of the lower lip, mouth slightly open, focused.
8.0-9.0s | CAMERA: frontal. ACTION: liner lowered below the chin, lips gently pressed together, she checks the line in the screen; a faint, private half-smile of approval.
9.0-11.0s | JUMP CUT. CAMERA: three-quarter to her left. ACTION: she lines the remaining corner, mouth open, steady hand, tiny breath.
11.0-13.0s | CAMERA: frontal. ACTION: she fills the whole lips with the liner in short soft strokes; lips now evenly stained deep cherry, matte, not yet glossy.
13.0-15.0s | ACTION: she lowers the liner out of frame with her right hand and lifts the closed Vinyl Ink (@image2) into frame with the same hand and holds it still beside her cheek for one beat, front print facing the lens, sharp and readable; as she does, a short genuine closed-mouth smile, eyes briefly off to the side, then back. Her expression says: "now the good part."
15.0-16.5s | CAMERA: chest-up. ACTION: at chin level she holds the bottle body (@image3) in her left hand and twists the cherry-red cap off with her right; the wand comes out attached to the cap exactly as @image7, glossy red liquid on its tip; the open bottle body with its black neck stays in her left hand, low in frame.
16.5-19.0s | CAMERA: frontal close-up. ACTION: she applies the liquid to the centre of her lower lip and sweeps outward to each corner, mouth relaxed open; the lips turn wet high-shine cherry red exactly like @image5 where the wand passes.
19.0-20.0s | ACTION: she lifts the wand away and holds a soft open "o" mouth toward the lens for one beat, eyes into the lens. Calm, confident.
20.0-24.0s | JUMP CUT. CAMERA: three-quarter to her right. ACTION: with the wand tip she precisely traces the upper-lip edge from the corner to the cupid's bow, then fills the upper lip; mouth open, eyes on the screen.
24.0-26.5s | CAMERA: between frontal and three-quarter. ACTION: small touch-up on the cupid's bow; eyes go down to the screen, then up to the lens.
26.5-27.5s | ACTION: wand lowered; she presses her lips together once, softly, and releases; a quiet closed-lip half-smile. Both lips now fully glossy deep cherry vinyl with the crisp darker lined edge (@image5).
27.5-30.0s | JUMP CUT. CAMERA: extreme close-up, three-quarter, lips and lower face fill the frame, products held perfectly still at her chin in her right hand: the closed Vinyl Ink (@image2) and the liner pencil (@image4) side by side, fronts squarely facing the lens, in sharp focus, every print legible. ACTION: lips softly parted showing the shine, then a slow, natural smile that opens to show the teeth. Hold. Last frame: smile, products sharp, free calm wall area in the upper-left corner. Hard end.

SOUND
Quiet room tone, a soft click of the cap at 15.5s, subtle wand-on-lips sound. No music, no voice, no speech.

HARD RULES
- Face = @image1 only, unchanged; never alter nose, never make lips smaller; no other faces.
- Lips start bare (@image6), turn cherry only where the liner / wand touches; never red before 2.0s, never pre-glossed before 16.5s.
- Final lips = @image5: deep cherry red, wet vinyl shine, crisp darker liner edge; no bleeding, no smudging on teeth or skin.
- PRODUCT FIDELITY: exactly one liner and one Vinyl Ink; same cherry-red colour, square faceted shape, raised letters, white prints and labels as @image2/@image3/@image4/@image7 in EVERY frame; text never warps, melts, mirrors, swaps letters or drifts; no invented logos.
- Physics: cap + wand are one piece, bottle body + neck are one piece; the cap goes back on only at 27.5s; nothing duplicates, morphs, teleports or vanishes; fingers never pass through the product.
- Correct hands: five fingers each, no extra hands, natural grip.
- Red high-neck sweater, fully covered; same hoops and nails as @image1 all through.
- No text, no captions, no logos added, no stickers, no filters, no HDR, no plastic skin, no exaggerated expressions.
```

## Launch log
(empty — awaiting Bella's choice of plan, face photo confirmation and "да")
