# build_fs.py の make：字幕と重ねの画像を作り、3Dのコマ・声とつないで1本にする
import json, os, subprocess, tempfile, shutil
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:transparent;font-family:'Noto Sans CJK JP',sans-serif;overflow:hidden}
.tag{position:absolute;top:150px;left:0;right:0;text-align:center}.tag span{background:#f6d77a;color:#231a17;font-weight:900;font-size:38px;padding:8px 26px;border-radius:999px;letter-spacing:2px}
.st{position:absolute;top:222px;left:0;right:0;text-align:center;color:#f3ede3;font-size:30px;font-weight:700;text-shadow:0 2px 8px rgba(0,0,0,.8)}
.cap{position:absolute;top:300px;left:30px;right:30px;text-align:center;color:#fff;font-size:86px;font-weight:900;line-height:1.28;text-shadow:0 4px 16px rgba(0,0,0,.85),0 0 4px rgba(0,0,0,.9)}
.cap .y{color:#f6d77a}.br{position:absolute;bottom:110px;left:0;right:0;text-align:center;color:#d8c8b4;font-size:30px;text-shadow:0 2px 6px rgba(0,0,0,.8)}
.mk{position:absolute;bottom:60px;right:40px;color:#bfae9c;font-size:24px}"""

def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def sh(a): subprocess.run(a, check=True)

def run_all(V, TITLE, only, HERE, FPS, wav):
    pass

def run(V, TITLE, only, HERE, FPS, wav):
    tmp = tempfile.mkdtemp(prefix='fs_'); os.makedirs(f'{HERE}/video', exist_ok=True)
    def OVS(s):
        o = s['ov']
        if not o: return []
        if isinstance(o, list): return [dict(svg=x[0], at=x[1], end=(x[2] if len(x) > 2 else None)) for x in o]
        return [dict(svg=o, at=s['at'], end=None)]
    # 1) 3Dの点を取る（重ねの位置）
    req = []
    for d in only:
        for i, s in enumerate(V[d][1]):
            for k, o in enumerate(OVS(s)):
                if '${A.' in o['svg']: req.append({'key': f'{d}_{i}_{k}', 'spec': s['spec'], 't': max(o['at'], 0.0) if not s['spec'].get('still') else 0.0})
    json.dump(req, open(f'{tmp}/req.json', 'w'), ensure_ascii=False)
    subprocess.run(['node', f'{HERE}/anchors.js', f'{tmp}/req.json', f'{tmp}/anc.json'], check=True)
    anc = json.load(open(f'{tmp}/anc.json'))
    # 2) 字幕・重ねの画像（HTML → PNG）
    pages = []
    for d in only:
        tag, sc = V[d]
        for i, s in enumerate(sc):
            cap = f"<div class='tag'><span>{tag}</span></div><div class='st'>{TITLE[d]}</div><div class='cap'>{s['a']}<br><span class='y'>{s['b']}</span></div><div class='br'>@naohide_fujiwara</div><div class='mk'>模式図</div>"
            pages.append((f'{tmp}/c_{d}_{i}.png', f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{cap}</body></html>", None))
            for k, o in enumerate(OVS(s)):
                pages.append((f'{tmp}/o_{d}_{i}_{k}.png', o['svg'], anc.get(f'{d}_{i}_{k}', {})))
    js = ["const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});const p=await b.newPage({viewport:{width:1080,height:1920}});"]
    for k, (png, html, A) in enumerate(pages):
        if A is None:
            hp = f'{tmp}/p{k}.html'; open(hp, 'w').write(html)
            js.append(f"await p.goto('file://{hp}');await p.screenshot({{path:'{png}',omitBackground:true}});")
        else:
            body = json.dumps(html); a = json.dumps(A)
            js.append(f"await p.setContent('<html><head><meta charset=\"utf-8\"><style>body{{margin:0;width:1080px;height:1920px;background:transparent;font-family:Noto Sans CJK JP}}</style></head><body><svg id=\"o\" width=\"1080\" height=\"1920\" viewBox=\"0 0 1080 1920\" style=\"font-family:Noto Sans CJK JP\"></svg></body></html>');"
                      f"await p.evaluate(([h,A])=>{{const f=new Function('A','return `'+h+'`;');document.getElementById('o').innerHTML=f(A);}},[{body},{a}]);await p.screenshot({{path:'{png}',omitBackground:true}});")
    js.append("await b.close();})();")
    open(f'{tmp}/pg.js', 'w').write('\n'.join(js)); sh(['node', f'{tmp}/pg.js'])
    # 3) 場面ごとにつなぐ
    for d in only:
        segs = []
        for i, s in enumerate(V[d][1]):
            w = wav(d, i); D = max(s['min'], dur(w) + 0.5)
            if s['spec'].get('still'):
                fr = f"{HERE}/frames/still_{s['spec']['view']}_{s['spec']['from'].get('nailLen')}/f0000.jpg"; vin = ['-loop', '1', '-framerate', '30', '-i', fr]; vf0 = '[0:v]fps=30'
            else:
                vin = ['-framerate', str(FPS), '-i', f'{HERE}/frames/{d}_{i}/f%04d.jpg']; vf0 = '[0:v]framerate=fps=30:interp_start=0:interp_end=255:scene=100,tpad=stop_mode=clone:stop_duration=1'
            ins = vin + ['-loop', '1', '-i', f'{tmp}/c_{d}_{i}.png']; fc = f"{vf0},scale=1080:1920[b];[b][1:v]overlay=0:0[v1]"; last = 'v1'; n = 2
            for k, o in enumerate(OVS(s)):
                ins += ['-loop', '1', '-i', f'{tmp}/o_{d}_{i}_{k}.png']; st = o['at'] * D
                fo = f",fade=out:st={o['end']*D:.2f}:d=0.3:alpha=1" if o['end'] else ''
                fc += f";[{n}:v]format=rgba,fade=in:st={st:.2f}:d=0.3:alpha=1{fo}[ov{k}];[{last}][ov{k}]overlay=0:0[w{k}]"; last = f'w{k}'; n += 1
            fd = 0.2; fin = '' if i == 0 else f'fade=in:0:{int(fd*30)},'
            fc += f";[{last}]{fin}fade=out:st={D-fd:.3f}:d={fd},trim=duration={D:.3f}[o];[{n}:a]apad,atrim=0:{D:.3f}[a]"
            seg = f'{tmp}/s_{d}_{i}.mp4'
            sh(['ffmpeg', '-v', 'error', '-y'] + ins + ['-i', w, '-filter_complex', fc, '-map', '[o]', '-map', '[a]', '-t', f'{D:.3f}', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-pix_fmt', 'yuv444p', '-c:a', 'pcm_s16le', '-ar', '44100', seg])
            segs.append(seg)
        lst = f'{tmp}/l_{d}.txt'; open(lst, 'w').write(''.join(f"file '{x}'\n" for x in segs)); out = f'{HERE}/video/{d}.mp4'
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-profile:v', 'high', '-tune', 'film', '-x264-params', 'keyint=60', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
        print('done', out, round(dur(out), 2), flush=True)
    shutil.rmtree(tmp)
