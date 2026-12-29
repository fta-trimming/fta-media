import re,wave,json,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
L=["このくらい切って。","これ、新人には伝わりません。","Aさんの教えかたは、このくらい。","受け取りかたは、人それぞれ。","だから、仕上がりはバラバラ。","Bさんの教えかたは、19ミリ。","だれが聞いても、同じ長さ。","だから、仕上がりがそろいます。","ちがいは、腕ではなく、伝えかた。","感覚を、数字にするだけ。","保存して、明日のサロンで使ってください。"]
gap=[.10,.28,.08,.08,.28,.08,.08,.28,.12,.3,.9]
R=24000;t=.05;out=[np.zeros(int(.05*R))];T=[]
for l,g in zip(L,gap):
    q=s.create_audio_query(l,13);q.speed_scale=1.32;q.intonation_scale=1.25;q.pre_phoneme_length=.02;q.post_phoneme_length=.04;q.output_sampling_rate=R
    for p in q.accent_phrases:
        if p.pause_mora: p.pause_mora['vowel_length']*=.45
    open('t.wav','wb').write(s.synthesis(q,13))
    w=wave.open('t.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
    n=sum(len(p.moras) for p in q.accent_phrases);d=len(a)/R
    print(l,q.kana,round(d,2),round(n/d,1));T.append(round(t,3));out+=[a,np.zeros(int(g*R))];t+=d+g
a=np.concatenate(out).astype(np.int16);w=wave.open('voice.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes(a.tobytes());w.close()
json.dump({'T':T,'end':len(a)/R},open('t.json','w'));print(T,len(a)/R)
