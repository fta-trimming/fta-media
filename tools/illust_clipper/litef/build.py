import subprocess as sp,wave,os,glob
from playwright.sync_api import sync_playwright
CSS=open('/tmp/cr_css.txt').read()
def H(b): return '<meta charset=utf-8>'+CSS+b
top='<div class="top"><b>後ろ側</b><span>肘と 手根球の間は 浮かせる</span></div>'
ttl='<div class="sh" style="position:absolute;top:1010px;width:100%;text-align:center;color:#fff"><div class="rr">✂ アタッチメントカット</div><div style="font-size:84px;margin-top:34px">トイプードルの前肢</div><div style="font-size:134px;line-height:1.15">後ろ側が <span style="color:#f6d77a">抉れる</span></div><div style="font-size:60px;margin-top:14px">その理由と 当て方</div></div>'
cta='<div style="position:absolute;left:60px;top:1290px;width:960px;height:410px;background:#f6d77a;border:6px solid #231a17;border-radius:40px;box-shadow:8px 10px 0 #0003;color:#231a17;text-align:center"><div style="font-size:60px;margin-top:22px">コメントに</div><div style="font-size:132px;line-height:1.3">「前肢」</div><div style="font-size:50px;margin-top:4px">と書くと、シートがDMで届きます</div></div>'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for k,h in dict(ov0=top+ttl,cta=cta).items():
        open(k+'.html','w').write(H(h)); g.goto(f'file://{os.getcwd()}/{k}.html'); g.wait_for_timeout(300); g.screenshot(path=k+'.png',omit_background=True)
wl=lambda k:(lambda w:w.getnframes()/w.getframerate())(wave.open(f'v{k}.wav'))
def run(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
X=['-c:v','libx264','-qp','6','-preset','veryfast','-pix_fmt','yuv420p','-r','30']
SC='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1'
D=[wl(0)+.15,wl(1)+.55,wl(2)+.75,None,None]
n=[round(d*30) for d in D[:3]]
Z='zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.12:saturation=0.95'
run('-ss',17.3,'-t',n[0]/30+.2,'-i','/mnt/user-data/uploads/E4E72729-0FEB-4C2A-AE03-B3CAD64F7F6C.mp4','-i','ov0.png','-filter_complex',f'[0:v]{Z},fps=30[a];[a][1:v]overlay=0:0,format=yuv420p,setsar=1','-frames:v',n[0],'-an',*X,'s0.mp4')
# 場面1：骨格→抉れる（44秒版のコマ）
T={x['k']:x for x in __import__('json').load(open('../ac/tf.json'))}
def seq(name,F,src):
    os.makedirs('sq',exist_ok=True)
    for f in glob.glob('sq/*'): os.remove(f)
    for i,f in enumerate(F): os.symlink(os.path.abspath(f'{src}/f{f:04d}.jpg'),f'sq/{i:04d}.jpg')
    run('-framerate',30,'-i','sq/%04d.jpg','-vf',SC,*X,name)
f0=lambda k:round(T[k]['t0']*30); fn=lambda k:round(T[k]['d']*30)
a=round(2.5*30); A=[f0('s')+int(6+i*(62)/a) for i in range(a)]
m=n[1]-a; B=[f0('x')+min(fn('x')-1,int(40+i*(fn('x')-41)/(m-24))) for i in range(m)]
seq('s1.mp4',A+B,'../ac/ff')
L='../ac/fl2'
seq('s2.mp4',[min(125,int(4+i*121/(n[2]-8))) for i in range(n[2])],L)
n3=round((wl(3)+.25)*30); n4=round((wl(4)+1.4)*30)
E=[126+min(179,i) for i in range(n3+n4)]
seq('s3a.mp4',E,L)
t=n3/30
run('-i','s3a.mp4','-loop',1,'-i','cta.png','-filter_complex',f"[1:v]format=rgba,fade=t=in:st={t}:d=0.25:alpha=1[c];[0:v][c]overlay=0:0:enable='gte(t,{t})':shortest=1,format=yuv420p",*X,'s3.mp4')
starts=[0,n[0],n[0]+n[1],sum(n),sum(n)+n3]; tot=sum(n)+n3+n4
open('l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(4)))
au=[];fc=''
for i in range(5): au+=['-i',f'v{i}.wav']; fc+=f'[{i+1}:a]adelay={round(starts[i]/30*1000+60)}:all=1,apad[a{i}];'
fc+=''.join(f'[a{i}]' for i in range(5))+f'amix=5:normalize=0,atrim=0:{tot/30},loudnorm=I=-16:TP=-1.5[a]'
run('-f','concat','-i','l.txt',*au,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-level','4.2','-pix_fmt','yuv420p','-x264-params','keyint=60:min-keyint=30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-ar',48000,'-c:a','aac','-b:a','192k','-movflags','+faststart','前肢_リール用.mp4')
print(tot/30,[s/30 for s in starts])
