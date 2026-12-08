# «Сама» v5 — вилла на Пальме: раскадровка (12 кадров, 30 с = 2 × 15 с)
Для генерации в веб-приложении Higgsfield на безлимите (через MCP безлимит недоступен: unlim.available = false, 08.12).
Модель: Nano Banana Pro (unlim) или GPT Image 2 (unlim). Формат 9:16, 2k.
Референсы к КАЖДОМУ кадру: 1) фото Jacey assets/jacey_ref_2026-12-08.png; 2) для интерьеров — кадр виллы из ops/refs/dream-home/palm-villa/ (указан у кадра).
Образ (Белла, 08.12, реф ops/refs/dream-home/outfit_white_suit.jpg): костюм цвета слоновой кости — оверсайз-пиджак с шалевыми лацканами и глубоким V без топа, широкий атласный пояс с длинными концами, широкие брюки со складками, туфли с квадратным носом, крупные золотые геометрические серьги с жемчужиной (кадры 1–7, 12); приложить фото образа вторым референсом, шёлковый халат цвета слоновой кости (8–9), белое платье-миди (10–11).
Лицо: 1:1 как на фото, нос и губы НЕ менять.

## Общий стиль (вставить в конец каждого промпта)
```
WARDROBE (when she wears the suit): exactly the outfit from the outfit reference image — an ivory oversized blazer with strong shoulders and satin shawl lapels worn with a deep V and no top, cinched by a wide ivory satin sash tied at the waist with long flowing ends, high-waisted pleated wide-leg ivory trousers pooling over ivory square-toe pumps, large sculptural gold geometric earrings with a pearl.
STYLE: the exact woman from reference image 1 — identical face, nose, lips, eyes, brows, skin and hair, nothing altered. Real photography, a still frame from an American feature film shot on ARRI Alexa 35 with Cooke S4 lenses; soft diffused natural Dubai light, flattering three-quarter angles, authentic skin microtexture, natural fabric folds, subtle organic film grain, true-to-life colour, correct depth of field. No HDR, no plastic or airbrushed skin, no CGI gloss, no text, no logos, no watermarks. Vertical 9:16.
```

## Кадры
| # | Время | Кадр | Голос / субтитр | Реф виллы |
|---|---|---|---|---|
| 1 | 0–2,5 | Общий симметричный: улица ветви Пальмы, вашингтонии по обе стороны, белая вилла; подъезжает белый люкс-внедорожник без логотипов, валет открывает дверь. Титр «"Сама" ft. Jacey». | — | exterior_t6 |
| 2 | 2,5–4,5 | Средне-общий: Jacey выходит из машины, выпрямляется, смотрит на виллу. | «Jacey buys things for herself.» | exterior_t6 |
| 3 | 4,5–6,5 | Средне-крупный: идёт на камеру, наклон головы, одна бровь приподнята, полуулыбка. | — | exterior_t6 |
| 4 | 6,5–9 | Наклон камеры вниз: костюм → рука с ключами → туфли на светлом камне. | «It started with the car.» | exterior_t6 |
| 5 | 9–12 | Симметричный общий план гостиной, она одна в центре дивана, за стеклом бирюзовая вода. | «Then the villa.» | t30 |
| 6 | 12–15 | Кухонный остров: подпись договора, риелтор (женщина, со спины) кладёт ключи. | «Signed by her. Only her.» | t52 |
| 7 | 15–18 | Пульт в руке → лёгкие шторы разъезжаются → вода и пляж соседней ветви. | «Then the view.» | t58 |
| 8 | 18–21 | Утро: кофе у панорамного окна, шёлковый халат. | «Coffee with the sea.» | t30 |
| 9 | 21–24 | Сидит на краю ванны у окна, длинный шёлковый халат. | — | — |
| 10 | 24–26 | Сборы: у зеркала надевает серьгу, белое платье. | — | t45 |
| 11 | 26–28,5 | Закат у бассейна-инфинити, бокал свежевыжатого сока. | «Nobody else is allowed to sit here.» | t1-pool |
| 12 | 28,5–30 | Ночь, терраса, средне-крупный взгляд в камеру, огни Дубая вдали. Титр «Сама.» | — | — |

## Промпты кадров (каждый + STYLE)
1. `Wide symmetrical establishing shot, eye level, 35mm: a quiet residential street on a Palm Jumeirah frond in Dubai, tall Washingtonia palms lining both sides, exactly the white symmetrical villa from the villa reference image (tall columns, central black glass entrance, trimmed cypress-like trees, low stone planters), shot head-on and centred; a white luxury SUV with no badges or logos has just pulled up at the gate, a valet in a white uniform opening the rear door. Midday golden light, light heat haze.`
2. `Medium-wide shot, 50mm, low three-quarter angle: the woman steps out of the white SUV in the ivory suit with the satin sash, sunglasses in her hand, straightening up and looking at the white villa; the valet holds the door, palms and villa facade behind her.`
3. `Medium close-up, 85mm, f/2: she walks slowly straight toward the lens and looks directly into the camera; head tilted slightly to one side, ONE eyebrow raised, lips closed, one corner of her mouth curled into a subtle self-assured half-smile, as if saying "I know you're watching". The ivory suit; palms and white villa softly out of focus behind her.`
4. `Tilt-down detail shot, 50mm: from the satin sash at her waist down to her hand holding a single key on a minimal ring, then her nude pointed heels stepping on pale limestone paving; palm shadows on the stone.`
5. `Wide symmetrical interior, 24mm, centred: a bright minimalist villa living room with white stone floor and floor-to-ceiling glass, turquoise water and the sandy beach of the next frond beyond; she sits alone in the exact centre of a long cream sofa, legs crossed, the ivory suit, calm and proud. Match the room of reference image 2.`
6. `Medium shot, 50mm: a curved stone kitchen island with warm wood shelving behind; she signs a contract with a fountain pen; a female realtor seen from behind and in soft focus, holding a leather folder, slides a key across the stone toward her. Match the kitchen of reference image 2.`
7. `Over-the-shoulder medium shot, 35mm: her hand presses a slim remote; sheer floor-length curtains glide apart revealing a glass balustrade, turquoise water and the villas of the next frond in bright daylight. Match the view of reference image 2.`
8. `Medium shot, 50mm, soft morning side light: she stands at the floor-to-ceiling glass in a long ivory silk robe, holding a white cup of coffee in both hands, looking out at the calm turquoise water; steam rising from the cup.`
9. `Medium-wide shot, 35mm: a white stone bathroom with a freestanding bathtub by a large window, sea light pouring in; she sits on the edge of the tub in a long, fully closed ivory silk robe, one hand trailing in the foam, relaxed.`
10. `Medium close-up, 85mm: in a bright dressing area by a mirror she fastens a small gold earring, wearing an elegant white midi dress; the double-height villa gallery with glass railing softly out of focus behind.`
11. `Medium-wide shot, 35mm, golden-hour sunset: she sits on a sun lounger at the edge of an infinity pool with an old olive tree beside it, white midi dress, raising a glass of fresh orange juice toward the sea; warm low sun, long soft shadows.`
12. `Medium close-up, 85mm, night: on the villa terrace, warm interior light behind her and the distant lights of the Dubai skyline across the dark water; she looks straight into the lens with the same raised eyebrow and closed-lip half-smile as before. The ivory suit.`

## После раскадровки
Белла присылает 12 кадров → собираю лист раскадровки с номерами, таймингом и репликами (локально, бесплатно) → утверждение → видео 2 × 15 с, Seedance 2.5, 480p, 9:16 — цена перед запуском, только по команде.

## Фасад для въезда (Белла, 08.12)
Кадры 1–4: фасад из ролика риелтора без машины — ops/refs/dream-home/palm-villa/exterior_t6.jpg (симметричная белая вилла, подпись риелтора удалена). Машину не вырезаем: взят кадр, где её нет. Белый внедорожник генерируется у входа.
