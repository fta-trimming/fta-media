import subprocess as sp, wave, os, sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
from scenes import S,F
import arrows
CSS='''<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:"Noto Sans CJK JP";font-weight:900;position:relative;overflow:hidden}
.top{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:#f3ede3f5;border-radius:26px;padding:16px 44px 20px;text-align:center;white-space:nowrap;box-shadow:0 6px 24px #0006;color:#231a17}
.top b{display:block;font-size:66px;line-height:1.25}.top span{display:inline-block;margin-top:8px;background:#231a17;color:#f6d77a;border-radius:30px;padding:6px 30px;font-size:40px}
.low{position:absolute;bottom:400px;width:100%;text-align:center}.low div{margin-top:14px}.low span{display:inline-block;background:#231a17e6;color:#f6d77a;border-radius:40px;padding:12px 36px;font-size:46px;white-space:nowrap}
.sh{text-shadow:0 0 14px #000,0 4px 10px #000,0 0 40px #000a}
.rr{position:relative;display:inline-block;background:#d63434;color:#fff;font-size:58px;padding:8px 64px;text-shadow:none;z-index:1}.rr:before,.rr:after{content:'';position:absolute;top:18px;width:70px;height:100%;background:#961c1c;z-index:-1}.rr:before{left:-48px;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,28% 50%)}.rr:after{right:-48px;clip-path:polygon(0 0,100% 0,72% 50%,100% 100%,0 100%)}
.rib{position:relative;display:inline-block;background:#d4483b;color:#fff;font-size:60px;font-weight:900;padding:12px 70px;line-height:1.2;text-shadow:none;z-index:1}
.rib:before,.rib:after{content:'';position:absolute;top:22px;width:80px;height:100%;background:#a3302a;z-index:-1}
.rib:before{left:-50px;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,28% 50%)}
.rib:after{right:-50px;clip-path:polygon(0 0,100% 0,72% 50%,100% 100%,0 100%)}
.rb{display:inline-block;background:#f6d77a;color:#231a17;font-size:50px;padding:8px 50px;border-radius:12px}
</style>'''
def end(ig):
  f='''<div style="position:absolute;left:60px;top:1290px;width:960px;height:410px;background:#f6d77a;border:6px solid #231a17;border-radius:40px;box-shadow:8px 10px 0 #0003"><div style="font-size:60px;margin-top:22px">コメントに</div><div style="font-size:122px;line-height:1.3">「ストレート」</div><div style="font-size:50px;margin-top:4px">と書くと、シートがDMで届きます</div></div>''' if ig else ''
  d=os.getcwd()
  def cell(p,pos,l,y): return f'''<div style="position:relative;width:330px;height:700px;border-radius:24px;overflow:hidden;background:url(file://{d}/{p}) {pos}/cover"><div style="position:absolute;left:0;top:0;padding:8px 18px;border-radius:0 0 24px 0;font-size:30px;white-space:nowrap;{'background:#f6d77a;color:#231a17' if y else 'background:#231a17;color:#fff'}">{l}</div></div>'''
  return f'''<body style="background:#f3ede3;color:#231a17;text-align:center;padding-top:{200 if ig else 330}px"><div class="rb" style="background:#231a17;color:#f6d77a">✂ 16mm ストレートの前肢</div><div style="display:flex;gap:18px;justify-content:center;margin-top:30px">{cell('cand/2_3.3.png','35% 75%','刈る前',0)}{cell('cand/2_79.png','40% 75%','アタッチメント後',0)}{cell('cand/1_1.png','30% 75%','仕上げ',1)}</div>
  <div style="font-size:48px;margin-top:{40 if ig else 60}px">保存して、次のカットで見返してね</div>{f}</body>'''
def html():
  o={}
  for k,_,t,sub,low,src,_2 in S:
    if k=='00': o[k]='''<body><div class="sh" style="position:absolute;top:1010px;width:100%;text-align:center;color:#fff"><div class="rr">✂ 時短術</div><div style="font-size:84px;margin-top:34px">トイプードルの前肢</div><div style="font-size:134px;line-height:1.15"><span style="color:#f6d77a">ストレート</span></div><div style="font-size:60px;margin-top:14px">16mm アタッチメントカット</div></div></body>'''
    elif k[:2]=='08': o[k]=end(k=='08i')
    else: o[k]=f'<body><div class="top"><b>{t}</b><span>{sub}</span></div><div class="low">'+''.join(f'<div><span>{x}</span></div>' for x in low)+'</div></body>'
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for k,h in o.items():
      open('base_'+k+'.html','w').write('<meta charset=utf-8>'+CSS+h); open('ov.html','w').write('<meta charset=utf-8>'+CSS+h); pg.goto(f'file://{os.getcwd()}/ov.html'); pg.wait_for_timeout(150)
      pg.screenshot(path=f'ov{k}.png',omit_background=True)
html()
def run(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
wl=lambda k:(lambda w:w.getnframes()/w.getframerate())(wave.open(f'v{k}.wav'))
N={}
X=['-c:v','libx264','-qp','8','-preset','veryfast','-pix_fmt','yuv420p','-r','30']
def live(src,k,sec,mx,out):
  L=sum(b-a for _,a,b in src); sp_=min(max(L/sec,1.0),mx); n=round(sec*30); inp=[]; fc=''
  for i,(v,a,b) in enumerate(src): inp+=['-ss',a,'-t',round(b-a,3),'-i',f'../sdr/v{v}.mp4']; fc+=f'[{i}:v]setpts=(PTS-STARTPTS)/{sp_:.5f},fps=30,setsar=1[x{i}];'
  fc+=''.join(f'[x{i}]' for i in range(len(src)))+f'concat=n={len(src)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=8[c];[c][{len(src)}:v]overlay=0:0,format=yuv420p'
  run(*inp,'-i',f'ov{k}.png','-filter_complex',fc,'-frames:v',n,*X,out); print(k,'live',round(sec,2),'speed',round(sp_,2),'src',round(L,2)); return n
def anim():
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for k in F:
      base=open('base_'+k+'.html').read()
      for i in range(31):
        open('x.html','w').write(base.replace('<body>',f'<body style="background:url(file://{os.getcwd()}/{arrows.still(k)})">'+arrows.svg(k,i/30))); pg.goto(f'file://{os.getcwd()}/x.html'); pg.wait_for_timeout(30); pg.screenshot(path=f'fz_{k}_{i:02d}.png')
def freeze(k,sec,out):
  n=round(sec*30); run('-framerate','30','-i',f'fz_{k}_%02d.png','-vf','tpad=stop_mode=clone:stop_duration=6,setsar=1,format=yuv420p','-frames:v',n,*X,out); return n
def scene(s):
  k,_,_,_,_,src,mx=s; d=wl(k)+0.12+({'08i':1.6,'08t':1.0}.get(k,0))
  if k in F:
    f=F[k]; fs=f[1]; d=max(d,fs+sum(y-x for _,x,y in f[2])/3.0)
    parts=[]; n=freeze(k,fs,f'p{k}f.mp4')
    if f[0]=='b': r2=(d-fs)/2; n+=live(f[2],k,r2,1.25,f'p{k}1.mp4')+live(f[3],k,r2,1.25,f'p{k}2.mp4'); parts=['1','f','2']
    else: n+=live(f[2],k,d-fs,3.0,f'p{k}1.mp4'); parts=['f','1'] if f[0]=='a' else ['1','f']
    a=[]; [a.extend(['-i',f'p{k}{q}.mp4']) for q in parts]
    run(*a,'-filter_complex',''.join(f'[{i}:v]settb=1/30[y{i}];' for i in range(len(parts)))+''.join(f'[y{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=0,fps=30',*X,f'c{k}.mp4')
  elif src: n=live(src,k,max(d,sum(b-a for _,a,b in src)/mx),mx,f'c{k}.mp4')
  else:
    n=round(d*30); run('-loop','1','-framerate','30','-i',f'ov{k}.png','-vf','format=yuv420p','-frames:v',n,*X,f'c{k}.mp4')
  run('-i',f'v{k}.wav','-af',f'adelay=60,apad,atrim=0:{n/30:.4f}','-ar','48000','-ac','2',f'a{k}.wav')
  N[k]=n
anim()
with ThreadPoolExecutor(2) as e: list(e.map(scene,S))
t=0
for s in S: print(s[0],round(t,2),round(N[s[0]]/30,2)); t+=N[s[0]]/30
print('total',t)

for z in 'it':
  L=[x[0] for x in S if x[0]!=('08t' if z=='i' else '08i')]
  open(f'la{z}.txt','w').write(''.join(f"file 'a{k}.wav'\n" for k in L)); run('-f','concat','-i',f'la{z}.txt','-af','loudnorm=I=-16:TP=-1.5','-ar','48000',f'aud{z}.wav')
