"""Valor da hora: mulheres em relacao aos homens, sem e com perfil igualado. Precisa de scipy."""
import scipy.sparse as sp
from comum import *

renda, hab = numero("VD4016"), numero("V4039")
raca, esc = numero("V2010").astype(int), numero("VD3004").astype(int)
m = ocupado & (idade >= 14) & (renda > 0) & (hab > 0)
hora = np.where(m, renda / np.maximum(hab * 30.4375 / 7, 1e-9), 1)
md = lambda y, k: np.average(y[k], weights=peso[k])
print("por mes", round(100 * md(renda, m & mulher) / md(renda, m & ~mulher)), "| por hora", round(100 * md(hora, m & mulher) / md(hora, m & ~mulher)))
dire = numero("VD4011") == 1
oc = ocupado & (idade >= 14)
print("mulheres entre quem trabalha", round(100 * md(mulher, oc), 1), "| entre diretores e gerentes", round(100 * md(mulher, oc & dire), 1), "| hora delas nesses cargos", round(100 * md(hora, m & dire & mulher) / md(hora, m & dire & ~mulher)))
print("superior completo: mulheres", round(100 * md(esc == 7, oc & mulher), 1), "homens", round(100 * md(esc == 7, oc & ~mulher), 1))
m &= (raca >= 1) & (raca <= 5) & (esc > 0)
blocos = [np.clip(idade // 5, 2, 14), esc, raca, uf, texto("V1022"), texto("V4010"), texto("VD4010"), texto("VD4009"), np.clip(hab, 1, 80)]
X = [np.ones((m.sum(), 1)), mulher[m][:, None].astype(float)]
for b in blocos:
    u, j = np.unique(b[m], return_inverse=True)
    X.append(sp.csr_matrix((np.ones(len(j)), (np.arange(len(j)), j.ravel())), shape=(len(j), len(u)))[:, 1:])
X = sp.hstack(X).tocsr()
y = np.log(hora[m])


def ajuste(w):
    Xw = sp.diags(w) @ X
    G = (Xw.T @ X).toarray()
    G[np.diag_indices(len(G))] += 1e-6
    return np.linalg.solve(G, Xw.T @ y)[1]


b = ajuste(peso[m])
R = rep(m)[:, ::5]                     # 40 dos 200 pesos replicados, pelo tempo de calculo
r = np.array([ajuste(R[:, j]) for j in range(R.shape[1])])
print(f"com perfil igualado: {100 * np.exp(b):.1f} para cada 100 dele; margem em pontos de log {196 * np.sqrt(((r - b) ** 2).mean()):.1f}; n={m.sum()}")
