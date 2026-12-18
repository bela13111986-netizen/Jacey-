# FRAMEWORK (11 systems): what we take from it (Bella's reel of 18.12)

The source is a 30 s reel showing an "Adaptive AI Video Production System" prompt in 11 parts.
We combine it with the Dreamfall 12 layers. Dreamfall covers what goes inside ONE generation prompt (story, identity, geography, camera, light, timeline, acting, dialogue, physics, negatives, pacing, final frame).
FRAMEWORK adds the production layer around the prompts.

## What we add to every Jacey film
1. **Assignment first (S01):** purpose, audience, platform and format, total duration, pacing, what success looks like. For us the brand layer is always part of this.
2. **Four creative decisions (S02):**
   - core intention: what the viewer should understand, feel and do;
   - visual identity;
   - attention strategy;
   - progression from the opening to the end.
   Don't invent conflicts or twists the project doesn't need.
3. **Architecture (S03):** sequence → scene → shot → generation task → editing task. Work backwards from the finished film.
4. **Audio is the timing master (S04):**
   - The dialogue and timecodes of the reference are the timing reference.
   - Keep the script word for word.
   - Leave room for silence and breath.
5. **Asset map (S06):**
   - Every reference gets a stable label and says WHAT it controls (face / product / location / light).
   - Each generation uses the MINIMUM set of references.
   - Separate what must stay unchanged from what may vary.
   - The model does NOT remember earlier parts, so every prompt restates everything.
   - Never claim a reference guarantees the identity.
6. **Choreography (S07):** for each character, the starting position and orientation, then the main action, the physical contact, the camera, and the end position. If an action is too complex for one generation, simplify it or split it.
7. **The edit is designed in advance (S08):**
   - Cut types, screen direction, object positions and light continuity are planned before generating.
   - No action is repeated across a cut.
   - There are not so many cuts inside one generation that the model can't execute them.
   - Anything the generator can't do well becomes a post-production task.
8. **Right method per shot (S09):** text-to-video, image-to-video, or post-production (montage, captions, a still with a push-in).
9. **Deliverable in 6 blocks (S10):**
   - A: Creative Blueprint
   - B: Timeline Map
   - C: Asset Map
   - D: Generation Queue (purpose, assets, method, duration, copy-ready prompt)
   - E: Assembly Guide
   - F: Consistency Notes
10. **Production check (S11):**
    - Check effectiveness, timing integrity, visual coherence, technical feasibility and execution clarity.
    - If a limitation can't be solved by the prompt, name the practical alternative.
    - Never imply a generation was tested when it wasn't.

## Our own addition for 1:1 remakes
Before writing any prompt, break the reference down at 4 frames per second. For every shot, note:
- the timecode in and out;
- the shot size and angle;
- who is where and facing where;
- where the hands and props are;
- the facial expression every 0.25–0.5 s, with its cause and the inner thought.

The prompt describes THAT, not our idea of the scene.
