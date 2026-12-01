# カット中心の画像から緑系の地を、カット中心のイメージカラー（濃い茶色 #231a17）に置きかえる。
# 12/1 藤原さん「カット中心のストーリーズのカラーがグリーン系になっている」→ 出す前に必ず通す。
# 使い方: python3 cut_fix_green.py 入力.jpg 出力.jpg   （終わりに「緑の割合」を表示。0.5%未満ならOK）
import sys, numpy as np
from PIL import Image
BR = np.array([35, 26, 23], float)
def green_mask(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = .3 * r + .59 * g + .11 * b
    return (g > r + 5) & (g >= b - 2) & (lum < 95) & ((g - r) < 60)
def fix(src, out):
    im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(float)
    m = green_mask(a); lum = .3 * a[..., 0] + .59 * a[..., 1] + .11 * a[..., 2]
    k = (lum / 37.0)[..., None]
    a[m] = np.clip(BR * k, 0, 255)[m]
    Image.fromarray(a.astype('uint8')).save(out, quality=95, subsampling=0)
    rest = green_mask(np.asarray(Image.open(out).convert('RGB')).astype(float)).mean() * 100
    print(f'{out}: 直した割合 {m.mean()*100:.1f}% ／ 残った緑 {rest:.2f}%')
    return rest
if __name__ == '__main__':
    fix(sys.argv[1], sys.argv[2])
