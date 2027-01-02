# file:line of every chain step: reads all .lean files once (git cat-file --batch), tracks namespaces, matches full names
import json,subprocess,sys,re,threading
R=sys.argv[1]; part,n=int(sys.argv[2]),int(sys.argv[3]); C=json.load(open("chains.json",encoding="utf-8")); extra=sys.argv[4:]
names={x[2] for c in C.values() for x in c}|set(extra); last={n_.split(".")[-1] for n_ in names}
fs=[l.split("\t") for l in subprocess.run(["git","-C",R,"ls-tree","-r","HEAD"],capture_output=True,text=True,encoding="utf-8").stdout.split("\n") if l.endswith(".lean")]
fs=[(a.split()[2],b) for a,b in fs if b!="Challenge.lean"][part::n]
p=subprocess.Popen(["git","-C",R,"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
threading.Thread(target=lambda:(p.stdin.write("".join(a+"\n" for a,_ in fs).encode()),p.stdin.close()),daemon=True).start()
dec=re.compile(r"\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec)\s+)*(?:theorem|lemma|instance)\s+(?:\(priority[^)]*\)\s*)?([^\s:({\[]+)"); ns=re.compile(r"\s*(?:noncomputable )?(namespace|section|end|mutual)\b\s*(\S*)")
L={}
for _,f in fs:
    h=p.stdout.readline().split(); b=p.stdout.read(int(h[2])); p.stdout.read(1); st=[]
    for i,l in enumerate(b.decode("utf-8","replace").split("\n"),1):
        m=ns.match(l)
        if m:
            if m[1]!="end": st.append(m[2] if m[1]=="namespace" else "")
            elif st: st.pop()
            continue
        m=dec.match(l)
        if m and m[1].split(".")[-1] in last:
            q=m[1][7:] if m[1].startswith("_root_.") else ".".join([x for x in st if x]+[m[1]])
            if q in names: L.setdefault(q,f"{f}:{i}")
json.dump(L,open(f"loc_{part}.json","w",encoding="utf-8"),indent=1)
