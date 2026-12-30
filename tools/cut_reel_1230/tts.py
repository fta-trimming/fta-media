from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
from scenes import S
import wave
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
syn=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'0.vvm') as m: syn.load_voice_model(m)
t=0
for s in S:
  q=syn.create_audio_query(s[1],2); q.speed_scale=1.25
  open(f'v{s[0]}.wav','wb').write(syn.synthesis(q,2))
  w=wave.open(f'v{s[0]}.wav'); d=w.getnframes()/w.getframerate(); t+=d
  src=sum(b-a for _,a,b in s[5]) if s[5] else 0
  print(s[0],round(d,2),'src',round(src,1),''.join(m.text for a in q.accent_phrases for m in a.moras))
print(t)
