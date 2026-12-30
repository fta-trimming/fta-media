from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
import wave,json
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
syn=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'0.vvm') as m: syn.load_voice_model(m)
L=[("t","ワンコに見えている色。犬の見る色の世界。"),
("a1","芝生の上の、赤いボール。人には、よく見えますが、"),
("a2","ワンコには、芝生と同じような色に、見えています。"),
("a3","青と、きいろは、ワンコにも、はっきり見えます。"),
("b1","リボンも同じです。赤、ピンク、緑は、"),
("b2","ワンコには、似たような色に、見えています。"),
("c","おもちゃやリボンは、あおか、きいろを選ぶと、ワンコにも見つけやすいです。保存して、見返してね。")]
out={}
for k,t in L:
  q=syn.create_audio_query(t,2); q.speed_scale=1.25
  open(f'v_{k}.wav','wb').write(syn.synthesis(q,2))
  w=wave.open(f'v_{k}.wav'); out[k]=w.getnframes()/w.getframerate()
  print(k,round(out[k],2),''.join(m.text for a in q.accent_phrases for m in a.moras))
json.dump(out,open('dur.json','w'))
