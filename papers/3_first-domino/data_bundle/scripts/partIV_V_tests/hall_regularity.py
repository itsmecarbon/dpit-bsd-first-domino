import itertools, numpy as np
def rank_mod(M,q):
    M=[[int(x) for x in r] for r in M]; r=0; rows=len(M); cols=len(M[0])
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]%q: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],q-2,q)
        M[r]=[x*inv%q for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]%q:
                f=M[i][c]; M[i]=[(x-f*y)%q for x,y in zip(M[i],M[r])]
        r+=1
    return r
def test(q,d,L,v):
    mats=[]
    for ent in itertools.product(range(q),repeat=d*L):
        A=np.array(ent).reshape(d,L)
        if rank_mod(A,q)==d: mats.append(A)
    target=np.outer(v,v)%q
    deg=[sum(1 for B in mats if ((A@B.T)%q==target).all()) for A in mats]
    degB=[sum(1 for A in mats if ((A@B.T)%q==target).all()) for B in mats]
    return len(mats),set(deg),set(degB)
for q,d,L,v in [(2,1,2,[0]),(2,1,2,[1]),(3,1,2,[2]),(2,1,3,[1]),(2,2,4,[1,1]),(2,2,4,[0,0]),(3,1,3,[1])]:
    print(q,d,L,v,test(q,d,L,np.array(v)))
