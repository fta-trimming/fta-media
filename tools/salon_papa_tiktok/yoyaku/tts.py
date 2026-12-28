import sys,json
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'0.vvm') as m:s.load_voice_model(m)
import wave
for i,t in enumerate(json.load(open('voice.json'))):
    q=s.create_audio_query(t,10); q.speed_scale=1.1; q.intonation_scale=1.2; q.pre_phoneme_length=.05; q.post_phoneme_length=.08
    print(i,''.join(m.text for a in q.accent_phrases for m in a.moras))
    open(f'v{i}.wav','wb').write(s.synthesis(q,10))
    w=wave.open(f'v{i}.wav'); print('  ',w.getnframes()/w.getframerate())
