# prints the shortest chains from the two reciprocity theorems; counts for comparison with taint_pass_v3
import gzip,sys,json
D={};ix={}
for l in gzip.open("paths.next.tsv.gz","rt",encoding="utf-8"):
    p=l.rstrip("\n").split("\t"); D[int(p[0])]=p[1:]; ix.setdefault(p[2],int(p[0]))
print("declarations reaching each source",[sum(v[2+g]!="-" for v in D.values()) for g in range(3)])
out={}
for t in ("Results.galois_to_automorphic","Results.automorphic_to_galois"):
    for g,n in enumerate(("G5","G6","G7")):
        i=ix[t]; c=[]
        while True:
            k,f=D[i][0],D[i][1]; d,x=map(int,D[i][2+g].split(":")); c.append([d,k,f])
            if d==0: break
            i=x
        out[t+" -> "+n]=c; print("\n##",t,"->",n,"steps",len(c)-1); [print("  ",*z) for z in c]
json.dump(out,open("chains.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
