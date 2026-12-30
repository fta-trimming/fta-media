import wave,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
s=Synthesizer(Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3'),OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
q=s.create_audio_query('中の血管は、切らないように、少しずつ、こまめに切ります。',13);q.speed_scale=1.15;print(''.join(m.text for a in q.accent_phrases for m in a.moras));open('nv.wav','wb').write(s.synthesis(q,13))
