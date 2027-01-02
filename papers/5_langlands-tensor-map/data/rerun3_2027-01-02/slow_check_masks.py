# independent slow check on a prefix: full child lists, constants per declaration by graph walk, distances by definition
import sys,json,gzip,io
from compression import zstd
N=int(sys.argv[3]); SRC=sys.argv[4].split(","); ch=[];cn=[];nm=[""];D=[dict() for _ in range(8)];declared={}
f=zstd.ZstdFile(sys.argv[1]); 
def walk(roots):
    seen=set();st=list(roots);c=set()
    while st:
        i=st.pop()
        if i in seen: continue
        seen.add(i)
        if cn[i] is not None: c.add(cn[i])
        st.extend(ch[i])
    return c
for k,l in enumerate(io.BufferedReader(f)):
    if k>=N: break
    o=json.loads(l)
    if "ie" in o:
        v=o[next(x for x in o if x!="ie")]
        ch.append([v[x] for x in("fn","arg","type","body","value","struct","expr") if isinstance(v,dict) and x in v and isinstance(v[x],int)]); cn.append(o["const"]["name"] if "const" in o else None)
    elif "in" in o:
        q=o.get("str") or o["num"]; s=q["str"] if "str" in o else "#"+str(q["i"]); nm.append((nm[q["pre"]]+"." if q["pre"] else "")+s)
    elif "il" in o or "meta" in o: pass
    else:
        k2=next(iter(o)); v=o[k2]
        if k2=="inductive": its=v["types"]+v["ctors"]+v["recs"]; R=[x["type"] for x in its]+[r["rhs"] for q in v["recs"] for r in q.get("rules",[])]; ns=[x["name"] for x in its]
        else: R=[v["type"]]+([v["value"]] if "value" in v else []); ns=[v["name"]]
        c=walk(R)
        for g in range(8):
            b=[D[g][x] for x in c if x in D[g]]
            new={n:min(b)+1 for n in ns} if b else {}
            for n in ns:
                if nm[n]==SRC[g]: new={x:0 for x in ns}
            D[g].update(new)
        for n in ns: declared[n]=c

import numpy as np
m=np.load(sys.argv[2]); ok=sum(1 for i in range(len(m)) for g in range(8) if bool(m[i]>>g&1)!=(i in D[g]))
print("MASK CHECK declarations",len(declared),"marked per source",[len(x) for x in D],"wrong marks",ok)
miss=[0]*8; extra=[0]*8
for i in range(len(m)):
    for g in range(8):
        a=bool(m[i]>>g&1); b=i in D[g]
        miss[g]+= b and not a; extra[g]+= a and not b
print("missing per source",miss,"extra per source",extra)
