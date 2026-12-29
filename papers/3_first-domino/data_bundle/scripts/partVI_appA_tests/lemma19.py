# Numerical checks of Lemmas 19.1, 19.2, 19.3 and (19.2) of erh384.pdf, exact integer/rational arithmetic.
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial
random.seed(1)

def zeros(n): return [[0]*n for _ in range(n)]
def eye(n): return [[1 if i==j else 0 for j in range(n)] for i in range(n)]
def mul(A,B):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def add(A,B,c=1): return [[A[i][j]+c*B[i][j] for j in range(len(A))] for i in range(len(A))]
def scal(c,A): return [[c*x for x in r] for r in A]
def iszero(A): return all(x==0 for r in A for x in r)

def subsets(S):
    S=sorted(S)
    for r in range(len(S)+1):
        for c in itertools.combinations(S,r): yield frozenset(c)

def series_mul(F,G,slots,J):
    H={}
    for B in subsets(slots):
        acc=zeros(J)
        for B1 in subsets(B):
            acc=add(acc,mul(F[B1],G[B-B1]))
        H[B]=acc
    return H

def polexp(letters,J):
    # E = prod_i (1+lambda_i M_i); E_B = prod_{i in B} M_i (commuting letters; use fixed increasing order)
    E={}
    for B in subsets(letters.keys()):
        P=eye(J)
        for i in sorted(B): P=mul(P,letters[i])
        E[B]=P
    return E

def interval_of(x,cuts):
    # cuts sorted ascending; intervals (-inf,c0),[c0,c1),...,[c_last,inf); index 0..len(cuts)
    k=0
    for c in cuts:
        if x>=c: k+=1
    return k

def factor(E,slots,J,t,cuts):
    nI=len(cuts)+1
    F=[{B:(eye(J) if len(B)==0 else zeros(J)) for B in subsets(slots)} for _ in range(nI)]
    order=list(range(nI-1,-1,-1)) # decreasing intervals, highest on left
    for B in sorted(subsets(slots),key=len):
        if len(B)==0: continue
        # product of factors using only coefficients on strict subsets (F[.][B] currently zero)
        P={C:(eye(J) if len(C)==0 else zeros(J)) for C in subsets(B)}
        for I in order:
            FI={C:F[I][C] for C in subsets(B)}
            P=series_mul(P,FI,B,J)
        R=add(E[B],P[B],-1)
        n=len(B)
        for D in range(J):
            for C in range(J):
                if R[D][C]!=0:
                    I=interval_of(Fr(t[D]-t[C])/n,cuts)
                    F[I][B][D][C]+=R[D][C]
    return F,order

def inverse(F,slots,J):
    W={B:(eye(J) if len(B)==0 else zeros(J)) for B in subsets(slots)}
    for B in sorted(subsets(slots),key=len):
        if len(B)==0: continue
        acc=zeros(J)
        for B1 in subsets(B):
            if len(B1)==0: continue
            acc=add(acc,mul(F[B1],W[B-B1]))
        W[B]=scal(-1,acc)
    return W

def check_support(F,cuts,I,t,J):
    for B,M in F.items():
        if len(B)==0: continue
        for D in range(J):
            for C in range(J):
                if M[D][C]!=0 and interval_of(Fr(t[D]-t[C])/len(B),cuts)!=I: return False
    return True

J=4
t=[Fr(0),Fr(1,3),Fr(1),Fr(7,4)]
def randmat(J,lo=-2,hi=2): return [[random.randint(lo,hi) for _ in range(J)] for _ in range(J)]

# ---------- Lemma 19.1 with general (noncommuting) letters ----------
slots=[0,1,2,3]
letters={i:randmat(J) for i in slots}
E=polexp(letters,J)
cuts=[Fr(0),Fr(1,4),Fr(1,2)]
F,order=factor(E,slots,J,t,cuts)
P={B:(eye(J) if len(B)==0 else zeros(J)) for B in subsets(slots)}
for I in order: P=series_mul(P,F[I],slots,J)
print("19.1 product reproduces E:", all(P[B]==E[B] for B in subsets(slots)))
print("19.1 slope support of factors:", all(check_support(F[I],cuts,I,t,J) for I in range(len(cuts)+1)))
print("19.1 slope support of inverses:", all(check_support(inverse(F[I],slots,J),cuts,I,t,J) for I in range(len(cuts)+1)))
# refinement: coarser partition cuts=[0,1/2]; factor for [0,1/2) must equal F[1]*F[2] (decreasing order: [1/4,1/2) left of [0,1/4))
F2,_=factor(E,slots,J,t,[Fr(0),Fr(1,2)])
prod=series_mul(F[2],F[1],slots,J)
print("19.1 refinement consistency:", all(prod[B]==F2[1][B] for B in subsets(slots)), "and outer factors unchanged:", all(F2[0][B]==F[0][B] and F2[2][B]==F[3][B] for B in subsets(slots)))

# ---------- Lemma 19.3 bit identity ----------
def unimod(J):
    U=eye(J)
    for _ in range(6):
        i,j=random.sample(range(J),2); c=random.randint(-2,2)
        U=[r[:] for r in U]; 
        for k in range(J): U[i][k]+=c*U[j][k]
    return U
def invint(U):
    # exact inverse via fractions (unimodular -> integer)
    n=len(U); A=[[Fr(x) for x in r]+[Fr(1 if i==j else 0) for j in range(n)] for i,r in enumerate(U)]
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return [[int(x) for x in r[n:]] for r in A]
def Pcoeffs(k):
    # P(X)=sum_{u=k}^{2k-1} C(2k-1,u) X^u (1-X)^{2k-1-u}
    a=[0]*(2*k)
    for u in range(k,2*k):
        for w in range(2*k-1-u+1):
            a[u+w]+=comb(2*k-1,u)*comb(2*k-1-u,w)*(-1)**w
    return a
for k in [2,3]:
    U=unimod(J); Ui=invint(U)
    Dg=[[1 if (i==j and i<2) else 0 for j in range(J)] for i in range(J)]
    M=mul(mul(U,Dg),Ui)
    assert mul(M,M)==M
    n=2*k-1; sl=list(range(n))
    E=polexp({i:M for i in sl},J)
    v0=Fr(1,5)
    F,order=factor(E,sl,J,t,[v0])  # index0 slow (-inf,v0), index1 fast
    S=F[0]; Wfast=inverse(F[1],sl,J)
    a=Pcoeffs(k)
    def coef(series,i): return series[frozenset(range(i))]
    rhs=zeros(J)
    for nn in range(1,n+1): rhs=add(rhs,scal(a[nn],coef(S,nn)))
    for i in range(k,n+1):
        c=-a[i]; d=(1+(-1)**i)*a[i]
        rhs=add(rhs,mul(coef(Wfast,i),add(scal(c,eye(J)),scal(d,M))))
    print(f"19.3 bit identity k={k}:", rhs==M, " P coeffs:",a, " max|coef|<=2*3^(2k-1):", max(abs(x)*2 for x in a)<=2*3**(2*k-1))
    # symmetry of coefficients in slots
    sym=all(S[frozenset(c)]==coef(S,len(c)) for r in range(n+1) for c in itertools.combinations(sl,r))
    print("   slot symmetry of S:",sym)
    # (19.2): split fast range into windows [v0,2v0),[2v0,4v0),[4v0,inf)
    cuts=[v0,2*v0,4*v0]
    Fw,_=factor(E,sl,J,t,cuts)
    Wwin=[inverse(Fw[I],sl,J) for I in range(4)]
    ok=True
    for i in range(1,n+1):
        acc=zeros(J)
        for comp in itertools.product(range(i+1),repeat=3):
            if sum(comp)!=i: continue
            mult=factorial(i)//(factorial(comp[0])*factorial(comp[1])*factorial(comp[2]))
            term=eye(J)
            for I,nI in zip([1,2,3],comp): term=mul(term,coef(Wwin[I],nI))  # increasing intervals, left to right
            acc=add(acc,scal(mult,term))
        ok&= acc==coef(Wfast,i)
    print("   (19.2) window decomposition of W_i:",ok)

# ---------- Lemma 19.2 with commuting letters (polynomials in the cell shift) ----------
Sh=[[1 if i==j+1 else 0 for j in range(J)] for i in range(J)]
def poly(cs):
    A=zeros(J); Pw=eye(J)
    for c in cs: A=add(A,scal(c,Pw)); Pw=mul(Pw,Sh)
    return A
tt=[Fr(0),Fr(1,2),Fr(3,2),Fr(2)]  # shift displacements 1/2,1,1/2
res=[]
for trial in range(30):
    sl=[0,1,2,3]
    let={i:poly([random.randint(-2,2) for _ in range(3)]) for i in sl}
    # window I=[3/4,3/2); slot 0 letter: only displacement-0 blocks (below I) -> coefficient on slots containing 0 should vanish
    let[0]=scal(random.randint(1,3),eye(J))
    E=polexp(let,J)
    F,_=factor(E,sl,J,tt,[Fr(3,4),Fr(3,2)])
    W=inverse(F[1],sl,J)
    res.append(all(iszero(W[B]) for B in subsets(sl) if 0 in B))
print("19.2 lower side vanishing (30 trials):",all(res))
res=[]
for trial in range(30):
    sl=[0,1,2,3]
    let={i:poly([random.randint(-2,2) for _ in range(3)]) for i in sl}
    let[0]=scal(random.choice([1,2,-1]),mul(Sh,mul(Sh,Sh)))  # displacement 2 only: above I=[1/4,1/2)? choose I=[1/4,1)
    E=polexp(let,J)
    F,_=factor(E,sl,J,tt,[Fr(1,4),Fr(1)])
    W=inverse(F[1],sl,J)
    res.append(all(iszero(W[B]) for B in subsets(sl) if 0 in B))
print("19.2 upper side vanishing (30 trials):",all(res))
# negative control: letter at slot 0 with a block inside I -> generally nonzero
let={i:poly([1,1,1]) for i in [0,1,2,3]}
E=polexp(let,J); F,_=factor(E,[0,1,2,3],J,tt,[Fr(3,4),Fr(3,2)]); W=inverse(F[1],[0,1,2,3],J)
print("19.2 control (should be some nonzero):",any(not iszero(W[B]) for B in subsets([0,1,2,3]) if 0 in B))
