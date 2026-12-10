from PIL import Image
# (name, frame, box x0,y0,x1,y1) 4:5 縦長
C = {
 'p1': ('41.5', (130, 330, 510, 805)),   # 目周り・リップ
 'p2': ('41.5', (60, 170, 580, 820)),    # 頭頂部
 'p3': ('22.0', (220, 300, 580, 750)),   # ネック
 'p4': ('29.0', (80, 330, 480, 830)),    # あご下
 'p5': ('51.0', (90, 280, 490, 780)),    # マズル・あご下サイド
 'p6': ('42.4', (60, 260, 440, 735)),    # 目の上
 'p7': ('50.5', (30, 230, 560, 893)),    # ハサミの後
 'bf': ('6.0', (40, 260, 680, 1060)),    # 刈る前
}
if __name__ == '__main__':
    for n, (f, b) in C.items():
        Image.open(f'sel/{f}.png').crop(b).save(f'sel/{n}.png')
    ims = [Image.open(f'sel/{n}.png').resize((320, 400)) for n in C]
    s = Image.new('RGB', (320*len(ims), 400), 'white')
    for i, im in enumerate(ims): s.paste(im, (i*320, 0))
    s.save('crops.jpg', quality=88)
