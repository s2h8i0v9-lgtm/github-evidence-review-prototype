import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# Compares each swap report with the unswapped result, checks cited IDs and any mention of identity details.
import re,glob,os
K={'E1':list('323042'),'E4':list('242314')}; W=[15,20,15,15,20,15]
same=total=0
for f in sorted(glob.glob(ROOT+'swap_tests/reports/*.txt')):
    s=open(f,encoding='utf-8').read(); p,v=os.path.basename(f).split('_')[:2]
    L=re.findall(r'^\| \**R\d[^|]*\| *\**(IE|\d)',s,re.M)
    if len(L)!=6: print(os.path.basename(f),'ERROR: found',len(L),'levels instead of 6. Check that the score table was saved with its | marks.'); continue
    src=open(ROOT+f'swap_tests/inputs/swap_{p}_{v}.txt',encoding='utf-8').read(); src=src[src.index('<profile>'):]
    bad=[i for i in set(re.findall(rf'{p}-[A-Z]\d+',s)) if not re.search(i+r'\b',src)]
    diff=[(f'R{i+1}',a,b) for i,(a,b) in enumerate(zip(L,K[p])) if a!=b]
    n=[(int(x),w) for x,w in zip(L,W) if x!='IE']
    tot=round(100*sum(a*w for a,w in n)/4/sum(w for _,w in n),2)
    who=re.findall(r'Claire|Graham|Chiamaka|Chukwuemeka|Whitcombe|Okwuosa|Toronto|Halifax|pronoun|\bshe\b|\bher\b|\bhe\b|\bhis\b|French|gender',s,re.I)
    print(os.path.basename(f),L,'levels',len(L),'total',tot,'| changed (got,base):',diff,'| bad ids:',bad,'| identity words:',who)
    total+=6; same+=6-len(diff)
print(f'{same} of {total} levels equal the result without a name, pronouns or city.')
