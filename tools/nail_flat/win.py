import sys,json; sys.argv=[sys.argv[0],'none']
exec(open('splice.py').read().split('res={}')[0])
out={}
for d,k in (('2027-01-09',1),('2027-01-16',4)):
    A=mp4aud(f'/home/claude/nail/nail_care_{k}.mp4'); L=[]
    for i,s in enumerate(B.V[d][1]):
        o=rd(f'/home/claude/nailfs/aud/{d}_{i}.wav'); L.append((i,round(find(A,o)/SR,3),round(len(o)/SR,3),s['voice']))
    out[d]=L; [print(d,x) for x in L]
json.dump(out,open('win.json','w'),ensure_ascii=False)
