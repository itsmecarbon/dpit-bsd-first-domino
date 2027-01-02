# second check of every chain step, from source text: is the next theorem's name written in the proof of this one?
import json,subprocess,sys,re
R=sys.argv[1]; C=json.load(open("chains.json",encoding="utf-8")); L=json.load(open("locations.json",encoding="utf-8"))
L["GaussianFoundations.instFirstChargedBitModelsExist"]="GaussianModel/Foundations/Assembly/RiemannHypothesis.lean:14"
L["RamanujanBound.HardFields.not_crossingBuilt"]="GaussianModel/Ramanujan/HardFields/WireCrossingDiagonalArgument/Main.lean:79"
json.dump(L,open("locations.json","w",encoding="utf-8"),indent=1); T={}
H={(a[2],b[2]) for c in C.values() for a,b in zip(c,c[1:])}; ok=0
for a,b in sorted(H):
    f,l=L[a].rsplit(":",1)
    if f not in T: T[f]=subprocess.run(["git","-C",R,"show","HEAD:"+f],capture_output=True,text=True,encoding="utf-8").stdout.split("\n")
    x=T[f][int(l)-1:]; e=next((i for i,s in enumerate(x[1:],1) if re.match(r"(@\[|theorem|lemma|def|end\b|instance|noncomputable|variable|private|section|namespace|open|omit)",s)),len(x))
    if re.search(r"(?<![\w])"+re.escape(b.split(".")[-1])+r"(?![\w])","\n".join(x[:e])): ok+=1
    else: print("not written by name:",a,"->",b)
print("named in the proof text:",ok,"of",len(H),"distinct steps")
