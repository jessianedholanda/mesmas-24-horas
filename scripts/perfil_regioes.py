"""Nordeste x Sul com perfil igualado: regressao ponderada separada por sexo."""
from comum import *

renda = numero("VD4019")
esc = numero("VD3004").astype(int)
raca = numero("V2010").astype(int)
grupo_oc = numero("VD4011").astype(int)
posicao = numero("VD4009").astype(int)
nf5 = np.minimum(np.bincount(dom, weights=np.isin(cond, [4, 5, 6]) & (idade <= 5))[dom], 3)
nf14 = np.minimum(np.bincount(dom, weights=np.isin(cond, [4, 5, 6]) & (idade <= 14))[dom], 5)
urb = texto("V1022") == b"1"
faixa = np.digitize(renda, [1, 1519, 3037, 7591])
hr = np.digitize(trabalho, [1, 20, 35, 40, 45, 55])
D = lambda *v: [(x == k).astype(float) for x in v for k in np.unique(x[GRUPO])[1:]]
A = D(np.digitize(idade, [30, 35, 40, 45]), nf5, nf14, urb)
B = A + D(esc, raca)
C = B + D(faixa)
E_ = C + D(grupo_oc, posicao)
F = E_ + D(hr)
for nome, ctrl in (("sem ajuste", []), ("idade, filhos, urbano", A), ("+ escolaridade e cor", B), ("+ salario", C), ("+ ocupacao e vinculo", E_), ("+ jornada (so para casa)", F)):
    for y, ny in ((total, "total"), (casa, "casa")):
        if ctrl is F and y is total:
            continue
        o = {}
        for s in (True, False):
            m = GRUPO & (mulher == s)
            X = np.column_stack([np.ones(m.sum())] + [(regiao[m] == r).astype(float) for r in (2, 1, 3, 5)] + [c[m] for c in ctrl])
            X = X[:, np.ptp(X, axis=0) + (np.arange(X.shape[1]) == 0) > 0]
            G = lambda w: np.linalg.lstsq((X * w[:, None]).T @ X, (X * w[:, None]).T @ y[m], rcond=None)[0][1]
            R = rep(m)
            o[s] = G(peso[m]), np.array([G(R[:, j]) for j in range(200)])
        print(f"{nome:28}{ny:6} Nordeste menos Sul: mulheres {f(o[True], 1)} homens {f(o[False], 1)} contraste {f(dif(o[True], o[False]), 1)}", flush=True)
