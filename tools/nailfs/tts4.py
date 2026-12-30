import wave,json,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
X={'1230':["仕上げたのに、あとから手直し。","出やすいのは、けが落ちる、したの部分です。","コームで引き出せていないと、けが揃いきりません。","落ちる所を意識して、コームで、しっかり引き出す。","出てきたけを、カットして、仕上げます。","保存して、次の仕上げで、試してください。"],
'1231':["1日1頭ふえると、1年で、180万円。","1頭に時間がかかると、1日の頭数が、少なくなります。","忙しそうでも、月にすると、売上が伸びていない。","時間を止めているのは、ボトルネック。つまり、詰まりどころです。","時間を短縮して、頭数を増やします。","まずは1週間、1頭ごとの時間を、書いてみてください。"],
'0101':["すぐ辞めてしまうのは、新人さんのせいとは限りません。","とりあえず採用すると、離職率が上がることもあります。","同じ人でも、環境で変わります。","だから、合う人を見きわめて、採用します。","採用の前に、大事なこと、合う人、合わない人を、3行で書く。","保存して、求人と面接で、使ってください。"],
'0102':["来月の予約表が、真っ白。","先が見えないと、休みもシフトも、決めにくい。","お帰りのときに、次はこの週、と伝えます。","カレンダーに印をつけると、先まで埋まっていきます。","間隔がそろうと、忙しさを、毎週ならせます。","保存して、次のお帰りから、試してください。"]}
R=24000
for n,L in X.items():
    t=.05;out=[np.zeros(int(.05*R))];T=[]
    for i,l in enumerate(L):
        q=s.create_audio_query(l,13);q.speed_scale=1.3;q.intonation_scale=1.25;q.pre_phoneme_length=.02;q.post_phoneme_length=.04;q.output_sampling_rate=R
        for p in q.accent_phrases:
            if p.pause_mora: p.pause_mora['vowel_length']*=.45
        open('t.wav','wb').write(s.synthesis(q,13));w=wave.open('t.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
        g=.26 if i<len(L)-1 else .9;print(n,round(t,2),round(len(a)/R,2),q.kana);T.append(round(t,3));out+=[a,np.zeros(int(g*R))];t+=len(a)/R+g
    a=np.concatenate(out).astype(np.int16);w=wave.open(n+'.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes(a.tobytes());w.close()
    json.dump({'T':T,'end':len(a)/R},open(n+'.json','w'));print(n,len(a)/R)
