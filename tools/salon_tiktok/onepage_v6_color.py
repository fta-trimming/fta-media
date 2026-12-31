# 1枚リール v6 の色直し：冒頭の実写（iPhoneのHDR）を自然な色（bt709）にし、カードは描き直す。音は前の版をそのまま写す。
# 使い方: python3 onepage_v6_color.py <設定.json> <前の版.mp4> <出力.mp4> [saturation]
# 元の .mov が手元に無いとき用（前の版の冒頭から色を戻す）。元があるときは onepage_v6.py の hook に同じ変換を入れる。
import json, os, re, subprocess, sys, tempfile
cfgp, old, out = sys.argv[1:4]; sat = sys.argv[4] if len(sys.argv) > 4 else '0.72'
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'onepage_v6.py')).read()
tmp = tempfile.mkdtemp(); cfg = json.load(open(cfgp)); cfg['out'] = f'{tmp}/x.mp4'
json.dump(cfg, open(f'{tmp}/c.json', 'w')); sys.argv = ['x', f'{tmp}/c.json']
exec(src.split("h = CFG['hook']")[0])          # カードのコマを PNG で描く
n = int(round(HOOK * FPS)); T709 = 'setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
Z = f"zscale=t=linear:npl=130,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.06:saturation={sat},hue=h=4"
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',old,'-framerate',str(FPS),'-i',f'{TMP}/f%05d.png','-filter_complex',
 f"[0:v]trim=end_frame={n},setpts=PTS-STARTPTS,{Z},setsar=1,{T709}[a];[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,{T709}[b];[a][b]concat=n=2:v=1[v]",
 '-map','[v]','-map','0:a','-c:a','copy','-c:v','libx264','-crf','14','-preset','slow','-profile:v','high','-pix_fmt','yuv420p',
 '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+faststart',out],check=True)
shutil.rmtree(tmp)
