import wave,json,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
C=[["トイプードルのブロー。","乾いてから、伸ばしていませんか。"],
["毛は、毛先から、乾いていきます。","根元は、まだ濡れて、束のままです。"],
["乾く寸前、毛先が、ほぐれ始めたら、","根元から、伸ばす動きをします。"],
["毛の中には、水素結合、つまり、留め具のような、つながりがあります。","濡れると外れて、形を変えられる。","乾くと、今の形で、かかります。"],
["だから、乾く瞬間の形で、","カチッと、決まります。"],
["保存して、次のブローで、試してね。"]]
R=24000
def fix(t): return t.replace('毛','け').replace('前肢','ぜんし').replace('上げた','あげた').replace('お手入れ','おていれ')
for n,S in(('c',C),):
    t=.05;out=[np.zeros(int(.05*R))];J=[]
    for si,ls in enumerate(S):
        T=[]
        for li,l in enumerate(ls):
            q=s.create_audio_query(fix(l),13);q.speed_scale=1.24;q.intonation_scale=1.2;q.pre_phoneme_length=.02;q.post_phoneme_length=.04;q.output_sampling_rate=R
            for p in q.accent_phrases:
                if p.pause_mora: p.pause_mora['vowel_length']*=.5
            open('t.wav','wb').write(s.synthesis(q,13));w=wave.open('t.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
            g=.14 if li<len(ls)-1 else (.42 if si<5 else .8)
            print(n,si,round(t,2),round(len(a)/R,2),q.kana);T.append(round(t,3));out+=[a,np.zeros(int(g*R))];t+=len(a)/R+g
        J.append(T)
    a=np.concatenate(out).astype(np.int16);w=wave.open(f'{n}.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes(a.tobytes());w.close()
    json.dump({'T':J,'end':len(a)/R},open(f'{n}.json','w'));print(n,len(a)/R)
