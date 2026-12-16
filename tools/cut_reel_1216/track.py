# 切っている所（足・手・道具）を追いかけて、切り出す窓の左右の位置を決める
# 窓は元の動画の 540x1280（高さは全部）。左右だけ動かす（0〜180）。
# 暗い灰色のマット以外（毛・手・道具）を「中身」とみなし、その左右のはしが窓に入るように置く。
import cv2, numpy as np

SRC = {'L': 'src/L1.mp4', 'R': 'src/R1.mp4'}
CWS = 540
XMAX = 720 - CWS

def read_frames(path, t0, t1, speed):
    cap = cv2.VideoCapture(path)
    f0 = int(round(t0 * 30)); n_out = int(round((t1 - t0) / speed * 30))
    need = [f0 + int(round(k * speed)) for k in range(n_out)]
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0); pos = f0; frames = {}; want = set(need)
    while pos <= need[-1]:
        ok, fr = cap.read()
        if not ok: break
        if pos in want: frames[pos] = fr
        pos += 1
    return need, frames

def content_mask(fr):
    sm = cv2.resize(fr, (180, 320), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    s, v = hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    m = ((s > 55) & (v > 70)) | (v > 175)          # 毛・肌（色がある）か、白い道具
    m = m.astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    full = m.mean(1) > 0.75                          # 横いっぱいの帯（台のふち）は外す
    m[full] = 0
    return m

def track(path, t0, t1, speed, sigma_s=0.6):
    need, frames = read_frames(path, t0, t1, speed)
    lo, hi, cen = [], [], []
    for n in need:
        m = content_mask(frames[n]); col = m.sum(0).astype(float)
        if col.sum() < 50: lo.append(np.nan); hi.append(np.nan); cen.append(np.nan); continue
        c = np.cumsum(col) / col.sum()
        lo.append(np.searchsorted(c, 0.08) * 4); hi.append(np.searchsorted(c, 0.92) * 4)
        cen.append((col * np.arange(180)).sum() / col.sum() * 4)
    lo, hi, cen = (np.array(a, float) for a in (lo, hi, cen))
    good = ~np.isnan(cen); idx = np.arange(len(cen))
    for a in (lo, hi, cen):
        a[:] = np.interp(idx, idx[good], a[good]) if good.any() else 360
    # 中身の左右のはしが入るように：入りきるなら はしに合わせ、入りきらないなら まん中に
    want = np.where(hi - lo <= CWS, np.clip(cen - CWS/2, hi - CWS, lo), cen - CWS/2)
    sig = sigma_s * 30; k = np.arange(-int(3*sig), int(3*sig)+1); g = np.exp(-0.5*(k/sig)**2); g /= g.sum()
    x = np.convolve(np.pad(want, len(k)//2, mode='edge'), g, 'valid')
    return need, np.clip(x, 0, XMAX), cen, lo, hi
