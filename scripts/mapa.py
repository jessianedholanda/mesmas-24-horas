"""Horas por regiao, sexo, idade dos filhos e salario: numeros do mapa interativo.

Se SAIDA estiver definida, grava nela um JSON com os valores usados na pagina.
"""
import json
from comum import *

renda = numero("VD4019")
filho_qq = np.bincount(dom, weights=np.isin(cond, [4, 5, 6]))[dom] > 0
OC = ocupado & (idade >= 14)
FILHOS = {"todos": OC, "zero": OC & pais & ~filho_qq, "k14": OC & pais & filho14 & ~filho5, "k5": GRUPO}
SALARIO = {"s0": np.ones(len(peso), bool), "s1": (renda > 0) & (renda <= 1518), "s2": (renda > 1518) & (renda <= 3036),
           "s3": (renda > 3036) & (renda <= 7590), "s4": renda > 7590}  # s4 tem poucas pessoas em alguns grupos: a pagina avisa
saida = {}
print("total de horas por semana ± margem de 95% (n = pessoas entrevistadas)")
for g, a in FILHOS.items():
    idx = {(r, s): a & (regiao == r) & (mulher == s) for r in NOMES for s in (True, False)}
    pesos = {k: rep(m) for k, m in idx.items()}
    for sal, b in SALARIO.items():
        print(f"{g:6}{sal:4}{'Brasil':13}", *(f"{'M' if s else 'H'} {np.average(total[a & b & (mulher == s)], weights=peso[a & b & (mulher == s)]):.1f}" for s in (True, False)))
        for r in NOMES:
            t = {}
            for s in (True, False):
                k = idx[r, s] & b
                R = pesos[r, s][b[idx[r, s]]]
                t[s] = media(total, k, R)
                saida[f"{g}|{sal}|{r}|{'M' if s else 'H'}"] = dict(v=[round(float(np.average(y[k], weights=peso[k])), 3) for y in (trabalho, tarefas, cuidado, total)], moe=round(float(moe(t[s])), 2), n=int(k.sum()), dom=int(len(np.unique(dom[k]))))
            d = dif(t[True], t[False])
            saida[f"{g}|{sal}|{r}|d"] = [round(float(d[0]), 3), round(float(moe(d)), 2)]
            x, y = (saida[f"{g}|{sal}|{r}|{c}"] for c in "MH")
            print(f"{g:6}{sal:4}{NOMES[r]:13} M {f(t[True]):>10} n={x['n']:<6} H {f(t[False]):>10} n={y['n']:<6} dif {f(d, 1)}", flush=True)
if os.environ.get("SAIDA"):
    json.dump(saida, open(os.environ["SAIDA"], "w"))
