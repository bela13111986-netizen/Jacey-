# "Avocado & wine" couple remake (Bella, 22.12)

## A. Blueprint
- **Film:** one 20.0 s video, 9:16, Seedance 2.5, 480p, one generation.
- **Base:** the AI avocado-kitchen reel (`assets/refs_incoming/terrace-dance/ref_ai_avocado_kitchen.mp4`, 15.16 s, 18 shots). Its shots, moves, camera and angles are kept 1:1. Only the kitchen changes: it becomes Bella's Pinterest kitchen.
- **Added from the real wine reel** (`ref_real_wine_terrace.mp4`, 12.37 s), the moments the AI reel lacks:
  - the wine glass raised and the spin by the open window;
  - the barefoot dance on the sea terrace, she points to the sea with her glass;
  - feeding a bite and the kiss;
  - the run-and-lift spin;
  - the final kiss with the view.
- **Story:** a couple cooks avocado toast in a sunny villa. The cooking turns into a dance, then wine, the terrace, and a kiss by the sea. Final goal: "I want that day in that villa."
- **Brand layer:**
  - Category: hotel / villa rental (main), plus wine and F&B.
  - Product moments: the wine bottle with a clean label (room for a brand's own label), the glasses, the avocado toast.
  - Hook: Jacey's face in the first 0.75 s.
  - End frame: the sea terrace, top third (sky and ocean) clean for a logo.
  - Caption ends with a soft offer.
- **Sound:** natural sound only, no music. Bella adds the track in Instagram (as in the Macy's reel).

## B. Timeline map (20.0 s)
| # | Time | Source | Shot |
|---|------|--------|------|
| 1 | 0.00–0.75 | AI 0.50 | MS, she slices avocado on a board, smiles down, glances up (hook) |
| 2 | 0.75–1.25 | AI 0.00 | MS frontal, he stands under the pendants, smiles down at a bowl |
| 3 | 1.25–2.50 | AI 0.75 | over the island, knife block in foreground: she spins in, he hugs her from behind, she laughs, knife held far out to the side |
| 4 | 2.50–3.50 | AI 1.75 | MS side by side: she swings her arms in a dance, he laughs |
| 5 | 3.50–4.50 | AI 2.75 | wide, high, from the island end: both dance, she twirls |
| 6 | 4.50–5.25 | AI 3.75 | MS reverse: he swings a tea towel over his head, she flips her hair |
| 7 | 5.25–6.25 | AI 6.25 | low frontal through the pendants: both do a shoulder dance |
| 8 | 6.25–7.25 | AI 8.00 | MCU: she laughs over the board, he stands beside her |
| 9 | 7.25–8.25 | AI 9.00 | CU hug: her face on his shoulder, eyes closed |
| 10 | 8.25–9.50 | REAL 1.25–2.25 | by the open arched window: she raises her glass, he spins her under his arm, she throws her arm up |
| 11 | 9.50–11.50 | REAL 7.25–8.25 | wide, locked off, from inside through the open doors: barefoot dance on the terrace, she points to the sea with her glass, he holds the bottle |
| 12 | 11.50–12.75 | REAL 8.50–9.00 | MCU in the kitchen: he feeds her a bite of avocado toast, she bites, a quick kiss |
| 13 | 12.75–14.50 | REAL 9.25–10.25 | terrace wide: she runs to him, he lifts her, they spin |
| 14 | 14.50–16.50 | AI 13.0–15.0 | wide from the island end: she leans over the island and kisses him, then runs into his hug |
| 15 | 16.50–20.00 | REAL 10.5–12.0 | sea terrace: they stand by the round table, he feeds her a bite, a slow kiss; hold the final frame |

## C. Asset map (upload order)
| @ | File | Controls | Not taken |
|---|------|----------|-----------|
| @image1 | `assets/jacey_MASTER_2026-12-13.jpg` | her face and hair | its top, field, light |
| @image2 | HER OUTFIT (Bella sends) | white cropped top + white wide cropped trousers | the person |
| @image3 | HIM: face (Bella decides) | his face and hair | anything else |
| @image4 | `refs_incoming/terrace-dance/his_outfit.jpg` | open light-blue linen shirt, navy shorts | his body and face |
| @image5 | `loc_kitchen.jpg` | kitchen: beams, skylight, 3 wicker pendants, marble island, arched windows, light | — |
| @image6 | `loc_terrace_dance.jpg` | sea terrace: stone floor, jute rug, round table, rope chairs, ocean, light | — |

## D. Generation queue
1. One Seedance 2.5 generation: omni_reference, 20 s, 480p, 9:16, generate_audio true (ambient only). Price checked with an estimate before launch; only after Bella's "да".

## E. Assembly guide
- No editing on top.
- Bella adds the music in Instagram.
- Caption, and a text hook if she wants one, burned in locally after she approves.

## F. Consistency notes
- The same two people and the same clothes in all 15 shots.
- One bottle and two glasses after shot 10; the knife never points at him.
- He wears a navy baseball cap in every shot.
- Light follows each location reference.

## Honest production check
- 15 cuts in 20 s is a lot for one generation. Seedance may merge 1–3 short shots (the 0.75–1.0 s ones). The 1:1 rhythm is kept anyway; if Bella agrees, shots 6 and 7 can be dropped.
- Two moments are physically risky: the lift (shot 13) and the knife in the hug (shot 3). Both are written out step by step.
- Kitchen and terrace come from two different Pinterest photos. The model will place them in one villa, but it may change details.

- Bella, 22.12: the mountain/lagoon deck location removed; shot 15 moved to the sea terrace.
