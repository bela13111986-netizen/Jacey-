import cv2, numpy as np, sys, json
S = '/tmp/claude-0/s/430902471402/scratchpad'
src, out, start, end = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])

# --- lip print sprite from the original reel ---
p = cv2.imread('/home/user/Jacey-/assets/refs_incoming/lipstick/kiss_print.jpg').astype(np.float32)
r, g = p[..., 2], p[..., 1]
a = np.clip((r - g - 98) / 22.0, 0, 1)            # lipstick vs skin (skin ~62, lips ~120)
k_, lab_, st_, _ = cv2.connectedComponentsWithStats((a > 0.25).astype(np.uint8))
keep = np.zeros_like(a)
big_ = st_[1:, 4].max()
for j_ in range(1, k_):
    if st_[j_, 4] >= 0.25 * big_ and st_[j_, 0] > 0 and st_[j_, 1] + st_[j_, 3] < a.shape[0]: keep[lab_ == j_] = 1
a = a * cv2.dilate(keep, np.ones((3, 3), np.uint8))
a = cv2.GaussianBlur(a, (3, 3), 0)
lum = cv2.cvtColor(p.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
tex = (lum - lum.mean()) / 255.0                   # keep lip lines
base = np.array([28, 18, 215], np.float32)        # bright lipstick red (BGR)
spr = np.clip(base[None, None, :] * (1 + 1.4 * tex[..., None]), 0, 255)
ys, xs = np.where(a > 0.3)
y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
spr, a = spr[y0:y1, x0:x1], a[y0:y1, x0:x1]
SPR_AR = spr.shape[1] / spr.shape[0]

det = cv2.FaceDetectorYN.create(f'{S}/yunet.onnx', '', (480, 854), 0.6)
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
W, H = int(cap.get(3)), int(cap.get(4))
vw = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*'mp4v'), fps, (W, H))
det.setInputSize((W, H))
tracks = []   # smoothed his-face prints: dict(x,y,w,ang,seen)
n = 0
log = []
while True:
    ok, f = cap.read()
    if not ok: break
    t = n / fps; n += 1
    if t < start or t > end:
        vw.write(f); continue
    _, faces = det.detect(f)
    faces = [] if faces is None else sorted(faces.tolist(), key=lambda q: q[0] + q[2] / 2)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    red = (((hsv[..., 0] < 8) | (hsv[..., 0] > 171)) & (hsv[..., 1] > 140) & (hsv[..., 2] > 90)).astype(np.uint8)
    remove = np.zeros_like(red); found = []
    if len(faces) == 1:
        fx, fy, fw_, fh_ = faces[0][:4]
        if False:
            faces.append([fx + fw_ * 1.05, fy, min(W - fx - fw_ * 1.05, fw_ * 1.1), fh_ * 1.3] + [None] * 11)
    for i, fc in enumerate(faces):
        x, y, w, h = [int(v) for v in fc[:4]]
        region = np.zeros_like(red)
        cv2.rectangle(region, (x - w // 8, y), (x + w + w // 8, y + h), 1, -1)
        # protect the mouth (her lips stay)
        if fc[10] is not None:
            mx = (fc[10] + fc[12]) / 2; my = (fc[11] + fc[13]) / 2
            mw = abs(fc[12] - fc[10])
            cv2.ellipse(region, (int(mx), int(my)), (int(mw * 0.95), int(mw * 0.62)), 0, 0, 360, 0, -1)
        else:  # no landmarks: protect the biggest red blob (her mouth)
            kk, ll, ss_, _ = cv2.connectedComponentsWithStats(red & region)
            if kk > 1:
                jb = 1 + int(np.argmax(ss_[1:, 4])); region[cv2.dilate((ll == jb).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = 0
        if i == 0 and len(faces) >= 2:
            for o in faces[1:]:
                ox, oy, ow, oh = [int(v) for v in o[:4]]
                cv2.rectangle(region, (ox - ow // 10, oy - oh // 10), (ox + ow + ow // 10, oy + oh + oh // 10), 0, -1)
        redl = (((hsv[..., 0] < 10) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 115) & (hsv[..., 2] > 80)).astype(np.uint8)
        m = red & region
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        mg = cv2.dilate(m, np.ones((9, 9), np.uint8)) & region
        k, lab, st, cen = cv2.connectedComponentsWithStats(mg)
        is_him = (i == 0 and len(faces) >= 2) or (len(faces) == 1 and x + w / 2 < W * 0.45)
        for j in range(1, k):
            if (lab == j).sum() < max(30, w * h * 0.004): continue
            blob = (lab == j).astype(np.uint8) & m
            remove |= cv2.dilate(blob, np.ones((5, 5), np.uint8))
            if is_him:
                found.append((cen[j][0], cen[j][1], max(st[j, 2], st[j, 3] * SPR_AR), w))
    # inpaint every smudge (his and hers)
    if remove.any():
        f = cv2.inpaint(f, remove * 255, 5, cv2.INPAINT_TELEA)
    # smooth his prints over time (match by nearest centre)
    new = []
    for (cx, cy, bw, fw) in found:
        best = None
        for tr in tracks:
            d = np.hypot(tr['x'] - cx, tr['y'] - cy)
            if d < fw * 0.12 and (best is None or d < best[0]): best = (d, tr)
        size = float(np.clip(bw * 1.05, fw * 0.16, fw * 0.30))
        if best:
            tr = best[1]; tracks.remove(tr)
            tr.update(x=0.5 * tr['x'] + 0.5 * cx, y=0.5 * tr['y'] + 0.5 * cy, w=0.8 * tr['w'] + 0.2 * size, seen=n)
        else:
            tr = dict(x=cx, y=cy, w=size, seen=n, ang=float(np.random.uniform(-18, 18)))
        new.append(tr)
    # keep prints briefly when a blob is hidden (no flicker)
    ded = []
    for tr in sorted(new, key=lambda q: -q['w']):
        if all(np.hypot(tr['x'] - o['x'], tr['y'] - o['y']) > 0.55 * max(tr['w'], o['w']) for o in ded): ded.append(tr)
    tracks = ded + [tr for tr in tracks if n - tr['seen'] <= 3 and tr not in new]
    for tr in tracks:
        pw = max(8, int(tr['w'])); ph = max(6, int(pw / SPR_AR))
        s = cv2.resize(spr, (pw, ph)); al = cv2.resize(a, (pw, ph))
        Mr = cv2.getRotationMatrix2D((pw / 2, ph / 2), tr['ang'], 1.0)
        s = cv2.warpAffine(s, Mr, (pw, ph)); al = cv2.warpAffine(al, Mr, (pw, ph))
        x0 = int(tr['x'] - pw / 2); y0 = int(tr['y'] - ph / 2)
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + pw), min(H, y0 + ph)
        if xb <= xa or yb <= ya: continue
        ss = s[ya - y0:yb - y0, xa - x0:xb - x0]; aa = al[ya - y0:yb - y0, xa - x0:xb - x0, None] * 0.95
        roi = f[ya:yb, xa:xb].astype(np.float32)
        # multiply-blend keeps skin shading under the print
        shade = (roi.mean(axis=2, keepdims=True) / 200.0).clip(0.6, 1.2)
        f[ya:yb, xa:xb] = (roi * (1 - aa) + ss * shade * aa).clip(0, 255).astype(np.uint8)
    log.append((round(t, 3), len(faces), len(found)))
    vw.write(f)
vw.release()
json.dump(log, open(f'{S}/prints_log.json', 'w'))
print('frames', n)
