import wave,json,numpy as np
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'
ort=Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
s=Synthesizer(ort,OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
X={'0104': ['毎回、次はどこ？と、迷ってしまう。', '順番が変わると、考える時間が、増えていきます。', '順番を、ひとつに決めておきます。', 'たとえば顔は、あたまから始めて、最後は、鼻のまわり。', '新人さんには、ルーティン、つまり、毎回同じ流れで教えます。', '保存して、お店の順番を、ひとつ、書いてみてください。'], '0105': ['予約の入口、多すぎませんか。', 'たくさんあると、飼い主さんは、どれを押せばいいか、迷います。', 'うちは、LINEと電話の、2つだけにしました。', 'WEB予約や、空き情報のボタンは、はずしました。', '導線、つまり、飼い主さんが進む道すじを、1本にします。', '保存して、お店の入口を、見直してみてください。'], '0106': ['お迎えのひとこと、毎回、同じになっていませんか。', '今日の様子を、前回とくらべて、ひとつ伝えます。', '前回は乾燥。今日は、しっとりしています。', 'そこから、次に見たい時期に、つなげます。', 'お肌の、ターンオーバー、つまり生まれ変わりは、約3週間。', '保存して、今日のお迎えから、試してください。'], '0108': ['先輩によって、言うことが違う。', '新人さんは、どれが正しいのか、迷います。', 'シンプルに言える、かたを、マニュアルにします。', '次の予約のひとことも、みんな、同じ言い方にします。', 'なぜ必要かまで教えて、標準化。つまり、誰が教えても、同じに。', '保存して、1文のかたから、作ってみてください。'], '0109': ['予約を、毎回その場で、探している。', 'すると、先の予定が、見えにくくなります。', '月の初めに、2か月先まで、まとめて取ります。', 'あいだがあきすぎると、けだまになったりします。', '先行予約、つまり、先の予約を、先に取っておくこと。', '保存して、来月の月初めから、試してください。']}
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
