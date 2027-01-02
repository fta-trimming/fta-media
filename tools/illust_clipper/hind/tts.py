from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
from scenes import S
import wave
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
syn=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'0.vvm') as m: syn.load_voice_model(m)
t=0;D={}
for s in S:
  q=syn.create_audio_query(s[1],2); q.speed_scale=1.25
  open(f'v{s[0]}.wav','wb').write(syn.synthesis(q,2))
  w=wave.open(f'v{s[0]}.wav'); d=w.getnframes()/w.getframerate(); t+=d
  D[s[0]]=d; print(s[0],round(d,2),''.join(m.text for a in q.accent_phrases for m in a.moras))
print(t)

import json
T=[];x=0
for k,pad in (('a',.9),('k',.9),('s',.9),('x',1.7),('b',.8),('c',.8),('d',1.4),('g',.8),('h',1.0),('f',1.4),('e',1.9)):
  d=round((D[k]+pad)*30)/30; T.append(dict(k=k,t0=round(x,4),d=round(d,4))); x+=d
json.dump(T,open('../th.json','w')); print(x,round(x*30)); print(T)
