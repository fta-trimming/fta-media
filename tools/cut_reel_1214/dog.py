# チワワの横向きの図（どこを刈っているかを黄色で光らせる）。cairo で 600x600 に描く
import cairocffi as cairo, math

BASE = (0.80, 0.76, 0.72); LINE = (0.137, 0.102, 0.09); HL = (0.965, 0.843, 0.478); BG = (1, 1, 1)

def shapes():
    # 名前 -> 描く関数（パスを作るだけ）
    def ell(cx, cy, rx, ry, rot=0):
        def f(c):
            c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
        return f
    def poly(pts):
        def f(c):
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.close_path()
        return f
    def rrect(x, y, w, h, r):
        def f(c):
            c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
            c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
        return f
    return {
        'tail': poly([(440, 255), (470, 215), (505, 190), (520, 200), (485, 230), (455, 268)]),
        'hind_far': rrect(388, 330, 28, 160, 13),
        'front_far': rrect(222, 345, 26, 150, 12),
        'body': ell(318, 305, 138, 72),
        'belly': poly([(215, 350), (300, 378), (400, 362), (395, 380), (300, 395), (220, 372)]),
        'neck': poly([(128, 196), (182, 186), (222, 236), (240, 300), (214, 340), (178, 322), (150, 272)]),
        'armpit': ell(222, 352, 26, 22),
        'front': rrect(196, 340, 32, 160, 14),
        'hind': ell(412, 330, 52, 66, 0.15),
        'hind_low': poly([(402, 380), (436, 380), (444, 436), (432, 500), (404, 500), (412, 440)]),
        'hock': ell(441, 440, 14, 22),
        'ear1': poly([(105, 120), (95, 55), (140, 100)]),
        'ear2': poly([(150, 100), (185, 45), (190, 115)]),
        'head': ell(140, 160, 62, 56),
        'muzzle': ell(88, 182, 30, 22),
    }

ORDER = ['tail', 'hind_far', 'front_far', 'body', 'belly', 'neck', 'armpit', 'front', 'hind', 'hind_low', 'hock', 'ear1', 'ear2', 'head', 'muzzle']
GROUP = {'neck': ['neck'], 'body': ['body'], 'armpit': ['armpit'], 'front': ['front', 'front_far'], 'hind': ['hind', 'hind_low', 'hind_far'],
         'hock': ['hock'], 'belly': ['belly'], 'all': ['neck', 'body', 'armpit', 'front', 'front_far', 'hind', 'hind_low', 'hind_far', 'hock', 'belly']}
# 目立たせない（光らせるときだけ描く）部分
HIDDEN = {'armpit', 'belly', 'hock'}

def draw(path, key=None, S=600):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf)
    c.scale(S/600, S/600)
    c.set_source_rgb(*BG); c.paint()
    c.translate(15, 40)
    sh = shapes(); on = set(GROUP.get(key, []))
    for n in ORDER:
        if n in HIDDEN and n not in on: continue
        sh[n](c)
        col = HL if n in on else BASE
        if n.endswith('_far') and n not in on: col = tuple(v*0.88 for v in BASE)
        c.set_source_rgb(*col); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(4); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    # 目と鼻
    c.set_source_rgb(*LINE); c.arc(128, 150, 7, 0, 2*math.pi); c.fill(); c.arc(62, 178, 8, 0, 2*math.pi); c.fill()
    sf.write_to_png(path)

if __name__ == '__main__':
    import sys
    for k in ['neck', 'body', 'armpit', 'front', 'hind', 'hock', 'belly', 'all']:
        draw(f'dog_{k}.png', k)
