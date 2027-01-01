s=open('how.py').read()
import re
a=s.index('row=');b=s.index("P=h.split")
s=s[:a]+'''row='<tr><td style="height:54px;border:2px solid #231a17;background:#fff"></td><td style="height:54px;border:2px solid #231a17;background:#fff"></td><td style="height:54px;border:2px solid #231a17;background:#fff"></td></tr>'
assert row in h
w=lambda t:f'<td style="height:54px;border:2px solid #231a17;background:#fff;color:#1b4fb0;font-size:28px;text-align:center">{t}</td>'
f1="<tr>"+w('1/2 トイプードル（例）')+w('16mm')+w('')+"</tr>"
f2="<tr>"+w('1/2 トイプードル（例）')+w('16mm')+w('前側をもう少し浮かせる')+"</tr>"
'''+s[b:]
a=s.index("SC=[");b=s.index("from voicevox_core")
s=s[:a]+'''SC=[('',None,'1',0,0,1.0,['前肢 ストレート','<b>刈り方シート</b>'],'ぜんしのストレート、刈り方シートの、使い方です。'),
('',None,'1',0,130,1.25,['上から順に','<b>① 後ろ側 16mm</b>'],'上から順に、進めます。いちばんは、後ろ側。じゅうろくミリで、上から下へ刈ります。'),
('',None,'1',0,440,1.25,['<b>② 前側 16mm</b>','浮かせて流す'],'にばんは、前側。足先まで、浮かせて流します。足を持って、刈ってもいいです。'),
('',None,'1',0,780,1.25,['③ コーミング','<b>④ 出ているところだけ</b>'],'さんばんは、しっかりコーミング。よんばんは、ハサミで、出ているところだけを、整えます。'),
('',f1,'1',0,900,1.0,['終わったら','<b>1行書く</b>'],'終わったら、下の表に、1行書きます。日付とワンコ、使った、ミリ数です。'),
('',f2,'1',0,900,1.0,['次に気をつける所も','<b>ひとこと</b>'],'次に気をつけるところも、ひとこと書きます。'),
('',None,'1',0,0,1.0,['まずは 次の1頭で','<b>使ってみる</b>'],'まずは、次のいっとうで、使ってみてください。')]
'''+s[b:]
s=s.replace("'height':3508}","'height':1754}").replace('トイプードルの後肢 足先ふっくら 刈り方シート','トイプードルの前肢 ストレート 刈り方シート').replace('ashisaki_tsukaikata','straight_tsukaikata')
open('how3.py','w').write(s)
