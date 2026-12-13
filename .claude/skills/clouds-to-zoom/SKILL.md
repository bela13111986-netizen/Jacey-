---
name: clouds-to-zoom
description: Jacey Moretti "clouds to zoom" reel. The camera starts high in the sky among clouds and flies down in one continuous move to a location (hotel, resort, pool, rooftop, beach) and ends close on Jacey with a product or brand moment. Use when Bella types /clouds-to-zoom or asks for a sky-to-location dive reel.
---

# /clouds-to-zoom — sky dive to Jacey

Talk to Bella in Russian. Write generator prompts in professional English.

## Bella's rules (CLAUDE.md) apply in full
- Nothing is generated, uploaded or sent without Bella's explicit "да" for that exact step.
- No images in Higgsfield ever. Storyboard = text only.
- Video: Seedance 2.5, 480p, 9:16, unless Bella names something else in that message.
- Give the exact price (estimate_video_cost, free) before asking for "да".
- Launched = leave as is. Never relaunch or redo without her request.
- Face only from the master reference `assets/jacey_etalon_2026-12-11.png` (Higgsfield ee3c7131-3b94-417e-99c1-6364e9d533fb). Never describe her face or hair in words. Modest styling, no cleavage.
- Every Jacey video speaks to brands: category, product moment, face hook in the first 2 s, end frame with space for a logo, caption ending "Brands: this could be your ... DM for collabs".

## Steps
1. From Bella's message, screenshot or video, find: the location (ask for the hotel name if unknown), Jacey's action, the product or brand, and the duration (default 10 s).
2. If she sent a video, extract frames with ffmpeg and break it down shot by shot first.
3. Brand brief: category (usually hotel/resort or travel), product moment, hook, end frame.
4. Hook problem: a sky opening has no face. Solve it one of two ways and name the choice to Bella:
   - A (recommended): 0–1.5 s a quick close-up of Jacey looking up at the sky, then hard cut to the clouds dive;
   - B: a true continuous dive with a caption hook burned in for free with ffmpeg over the first 2 s.
5. Write the full script, the text storyboard with timings, and the English prompt (template below) to `ops/prompts/reels/<date>-clouds-to-zoom-<place>.md`. Commit and push.
6. Price it with estimate_video_cost. Send Bella the storyboard, the price and one question. Wait for "да".

## Prompt template (Seedance 2.5, omni_reference, 10 s)
```
A 10-second vertical 9:16 cinematic travel commercial, one continuous camera move, shot like a real luxury resort film on 35mm (Kodak Vision3 250D), natural daylight, believable exposure, authentic skin microtexture, organic film grain. No HDR, no plastic skin, no CGI look.

REFERENCES:
@image1 = THE WOMAN. SHE ALWAYS means @image1. Her face, nose, lips, eyes, chin, jawline, skin and hair stay exactly as in @image1. Never change or merge her face.
@image2 = THE LOCATION (if supplied): architecture, pool, rocks and furniture as in @image2.
DO NOT use any reference as the first frame.

WARDROBE: [modest outfit, closed neckline], unchanged throughout.

TIMELINE:
0.0–1.5s | HOOK
CAMERA: 85mm close-up, low angle. ACTION: she tilts her head up toward the sky, sunlight on her face, eyes open, calm curiosity. Hard cut.
1.5–6.0s | CLOUD DIVE
CAMERA: drone-style descent starting inside soft white clouds high in a blue sky, breaking through the clouds, then a smooth accelerating dive straight down toward [LOCATION], the [pool / terrace / beach] growing in frame. One continuous move, no cuts, stable horizon, realistic motion blur only at the fastest point.
6.0–8.5s | ARRIVAL
CAMERA: the dive slows and curves into a low tracking shot at human height toward her. ACTION: she [walks to the pool edge / lies on the daybed / sips the drink], dress moving in the wind.
8.5–10.0s | PRODUCT + END FRAME
CAMERA: 65mm medium close-up, slow push-in, then hold. ACTION: [product moment: she raises the glass / shows the bottle / looks at the view], looks into the lens with a small warm smile. Upper third of the frame is clean sky for a logo.

SOUND: high wind inside the clouds, whoosh during the dive, then calm water and soft ambience at the location.

NEGATIVE: no face change, no extra people near her, no duplicated objects, no warped architecture, no text or logos, no cleavage, no HDR, no yellow-orange cast, no exaggerated smile.
HARD RULES: @image1 face identical in every frame. One continuous dive from 1.5 to 8.5 s. Final frame = still medium close-up with clean sky on top.
```
Duration options: 10 s = 30 credits, 15 s = 45 credits (480p). Check with estimate_video_cost before quoting.
