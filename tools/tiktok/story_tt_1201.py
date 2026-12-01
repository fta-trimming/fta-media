# インスタのストーリーズ（2160×3840）を TikTok 用にする（12/1 分）。
# 決まり：司令室 sns/settings の tiktokStory1120。インスタだけの帯を背景の色でぬり、代わりの帯と @アカウントを入れる。
# 使い方: python3 -I story_tt_1201.py <cut|fta> <元の画像> <出力.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont

kind, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
im = Image.open(src).convert('RGB')
W, H = im.size
d = ImageDraw.Draw(im)
bg = im.getpixel((50, H - 140))

if kind == 'cut':
    # 元の「保存して、次のカットの前に見返してね」の枠（y 2924〜3139）を背景の色でぬる
    d.rectangle([0, 2910, W, 3155], fill=bg)
    box = (120, 2930, 2040, 3130); band, fg = '#2a1b14', '#f2d06b'
    text, handle, hcol = '保存して、次のカットで見返してね', '@fujiwara_trimming', '#ffffff'
else:
    # 生産性：インスタだけの帯は無い。緑の箱の下に帯を足す
    box = (192, 2960, 1968, 3160); band, fg = '#f6d77a', '#24402f'
    text, handle, hcol = '保存して、見返してね', '@fta_trimming', '#24402f'  # 背景が白っぽいので白は読めない→緑

d.rounded_rectangle(box, radius=44, fill=band)
f = ImageFont.truetype(FONT, 92)
cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
d.text((cx, cy), text, font=f, fill=fg, anchor='mm')
fh = ImageFont.truetype(FONT, 76)
d.text((cx, box[3] + 110), handle, font=fh, fill=hcol, anchor='mm')
assert box[3] + 160 < H - 400, '大事な文字が下から400pxに入っている'
im.save(out, quality=95, subsampling=0)
im.resize((540, 960), Image.LANCZOS).save(out.rsplit('.', 1)[0] + '_check.png')
print(out, im.size)
