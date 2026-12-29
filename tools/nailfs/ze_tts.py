import wave,json,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
A=[["トイプードルの前肢。","仕上げたのに、あとから手直しが、出ていませんか。"],
["手直しが出やすいのは、","毛が落ちやすい、下の部分です。"],
["コームで、うまく毛を引き出せていないと、","落ちてくる部分で、毛が揃いきりません。"],
["最後に、毛が落ち着くところ。","つまり、落ちるところがどこになるかを、意識します。","そして、コームで、しっかり引き出します。"],
["上げた毛を、しっかり落ち着かせてから、最終チェック。","仕上がりの崩れが無くなり、","再現性、つまり、何度やっても同じ仕上がりに、近づきます。"],
["保存して、次の仕上げで、試してね。"]]
B=[["トイプードルの顔まわり。","カルテに、短く、とだけ書いていませんか。"],
["どれだけ短いのか、次の人には分かりません。","書いた本人も、次の時には、忘れています。","これが、属人化。つまり、その人しか分からない状態です。"],
["基準を決めて、そこから何センチかまで書きます。","あごのラインを基準に、あごより1センチうえ、のように。"],
["もう1つ、なぜ、も書きます。","お手入れが難しくなってきたので、短く。","ボリュームがほしいので、長めに。"],
["なぜが分かると、飼い主さんの気持ちが分かり、","カットの質も、上がります。"],
["保存して、次のカルテで、試してね。"]]
R=24000
def fix(t): return t.replace('毛','け').replace('前肢','ぜんし').replace('上げた','あげた').replace('お手入れ','おていれ')
for n,S in(('a',A),('b',B)):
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
