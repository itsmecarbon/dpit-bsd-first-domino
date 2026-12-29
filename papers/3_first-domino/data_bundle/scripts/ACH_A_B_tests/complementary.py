# Lemma B.10 in the single-wire case: f(S) = lam*log Vol(rows S of G), f_opp(S^c) = lam*log Vol(rows S^c of G^{-T}).
# Claim: Vol(G_S) = |det G| * Vol((G^{-T})_{S^c}).
import numpy as np, itertools
rng=np.random.default_rng(0); worst=0
for D in range(1,7):
    for _ in range(50):
        G=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D))
        H=np.linalg.inv(G).T   # G^{-T} (bilinear pairing as in the paper)
        for r in range(0,D+1):
            for S in itertools.combinations(range(D),r):
                Sc=[i for i in range(D) if i not in S]
                vol=lambda M: np.sqrt(abs(np.linalg.det(M@M.conj().T))) if len(M) else 1.0
                lhs=np.log(vol(G[list(S)])); rhs=np.log(abs(np.linalg.det(G)))+np.log(vol(H[Sc]))
                worst=max(worst,abs(lhs-rhs))
print("max |log discrepancy|:",worst)
