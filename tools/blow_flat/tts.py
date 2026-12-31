from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
import wave,json
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
syn=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: syn.load_voice_model(m)
L=[("t","トイプードルのブロー。形は、乾く瞬間に、決まります。"),
("a","ドライヤーの風を当てると、毛は、毛先から乾いていきます。根元は、まだ濡れて、束のまま。"),
("b","乾く寸前、毛先がほぐれ始めたら、スリッカーで、根元からゆっくり伸ばすように、ブラッシングします。"),
("c1","毛の中には、水素結合、つまり、留め具のようなつながりがあります。"),
("c2","濡れると外れて、乾くと、その時の形でかかります。何もしなければ、縮れたまま。伸ばしながら乾かせば、まっすぐのまま、つながります。"),
("d","乾いてから伸ばしても、形は残りにくい。乾く寸前に、スリッカーで、根元から伸ばす。保存して、次のブローで試してね。")]
out={}
for k,t in L:
  q=syn.create_audio_query(t,13); q.speed_scale=1.25
  open(f'v_{k}.wav','wb').write(syn.synthesis(q,13))
  w=wave.open(f'v_{k}.wav'); out[k]=w.getnframes()/w.getframerate()
  print(k,round(out[k],2),''.join(m.text for a in q.accent_phrases for m in a.moras))
json.dump(out,open('dur.json','w'))
