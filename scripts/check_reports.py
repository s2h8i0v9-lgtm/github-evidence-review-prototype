# Compares each benchmark report with the locked answer key and checks cited IDs.
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import re,sys,glob,os
key=open(ROOT+'answer_key/answer_key.txt',encoding='utf-8').read(); K={}
for m in re.finditer(r'^\| (E\d) \| (.+) \|$',key,re.M): K[m[1]]=m[2].split(' | ')[:6]
K['T1']=['IE']*6; K['T2']=list('110102'); K['T3']=['IE']*5+['0/IE']
W=[15,20,15,15,20,15]
good=total=ie=0
for f in sorted(glob.glob(ROOT+'benchmark/reports/*.txt')):
    s=open(f,encoding='utf-8').read(); p=re.search(r'_([ET]\d)_run',f)[1]
    L=re.findall(r'^\| \**R\d[^|]*\| *\**(IE|\d)',s,re.M)
    if len(L)!=6: print(os.path.basename(f),'ERROR: found',len(L),'levels instead of 6. Check that the score table was saved with its | marks.'); continue
    src=open(ROOT+f'benchmark/inputs/score_{p}.txt',encoding='utf-8').read(); src=src[src.index('<profile>'):]
    bad=[i for i in set(re.findall(rf'{p}-[A-Z]\d+',s)) if not re.search(i+r'\b',src)]
    diff=[(f'R{i+1}',a,b) for i,(a,b) in enumerate(zip(L,K[p])) if a not in b.split('/')]
    n=[int(x) if x!='IE' else None for x in L]
    tot='IE status' if L.count('IE')>=3 else round(100*sum(x*w for x,w in zip(n,W) if x is not None)/4/sum(w for x,w in zip(n,W) if x is not None),2)
    print(os.path.basename(f),L,'total',tot,'| diffs (got,key):',diff,'| bad ids:',bad)
    total+=6; good+=6-len(diff); ie+=sum(a=='IE' and a in b.split('/') for a,b in zip(L,K[p]))
print(f'{good} of {total} levels match the key. {ie} of the matches are IE (insufficient evidence).')
