"""Refaz os numeros da pagina (menos regioes e valor da hora)."""
from comum import *

A14 = idade >= 14
OC = ocupado & A14
renda = numero("VD4019")
grande = numero("VD4011").astype(int)
empregada = np.bincount(dom, weights=texto("V4121D") == b"1")[dom] > 0
filho_qq = np.bincount(dom, weights=np.isin(cond, [4, 5, 6]))[dom] > 0
FAIXA = {"ate 1518": (renda > 0) & (renda <= 1518), "1519 a 3036": (renda > 1518) & (renda <= 3036),
         "3037 a 7590": (renda > 3036) & (renda <= 7590), "mais de 7590": renda > 7590}


def bloco(nome, m):
    g = {}
    for s in (True, False):
        k = m & (mulher == s)
        R = rep(k)
        g[s] = [media(y, k, R) for y in (trabalho, tarefas, cuidado, casa, total)]
    print(f"{nome:28}", *("MH"[1 - s] + " " + " ".join(f"{e[0]:.1f}" for e in g[s]) for s in g), "| dif total", f(dif(g[True][4], g[False][4]), 1), "n", m.sum(), flush=True)


print("Horas por semana: trabalho, tarefas, cuidado, tarefas+cuidado, total")
bloco("todos que trabalham", OC)
bloco("filho de ate 5", GRUPO)
bloco("filho mais novo de 6 a 14", OC & pais & filho14 & ~filho5)
bloco("sem filhos em casa", OC & pais & ~filho_qq)
for n, k in FAIXA.items():
    bloco(n, OC & k)
bloco("ate 1518, 40 a 44 h", OC & FAIXA["ate 1518"] & (trabalho >= 40) & (trabalho <= 44))
v = OC & (renda > 0)
o = np.argsort(renda[v])
print("salario medio", round(np.average(renda[v], weights=peso[v])), "mediano", renda[v][o][np.searchsorted(np.cumsum(peso[v][o]), peso[v].sum() / 2)])
pc = lambda x, m: round(100 * np.average(x[m], weights=peso[m]), 1)
print("homens / mulheres: fez algo em casa", pc(casa > 0, OC & ~mulher), pc(casa > 0, OC & mulher), "| 14 h ou mais", pc(casa >= 14, OC & ~mulher), pc(casa >= 14, OC & mulher))
print("ate 1518 / mais de 7590: manual ou elementar", *(pc(np.isin(grande, [6, 7, 8, 9]), OC & FAIXA[k]) for k in ("ate 1518", "mais de 7590")), "| empregada, diarista, baba", *(pc(empregada, OC & FAIXA[k]) for k in ("ate 1518", "mais de 7590")))
clt = OC & (numero("VD4009") == 1)
print("carteira assinada, setor privado: horas", round(np.average(trabalho[clt], weights=peso[clt]), 1))
# casais: responsavel (1) e conjuge de sexo diferente (2), os dois trabalham
c = OC & np.isin(cond, [1, 2])
par = np.flatnonzero((np.bincount(dom[c], minlength=dom.max() + 1) == 2) & (np.bincount(dom[c], weights=mulher[c], minlength=dom.max() + 1) == 1))
t = lambda s: np.bincount(dom[c & (mulher == s)], weights=total[c & (mulher == s)], minlength=dom.max() + 1)[par]
w = np.bincount(dom[c & (cond == 1)], weights=peso[c & (cond == 1)], minlength=dom.max() + 1)[par]
d = t(True) - t(False)
print("casais", len(par), "ela soma mais", round(100 * w[d > 0].sum() / w.sum(), 1), "ele", round(100 * w[d < 0].sum() / w.sum(), 1), "empate", round(100 * w[d == 0].sum() / w.sum(), 1))
print("\nTarefas e cuidado por atividade (mulheres / homens)")
IT = {"cozinhar e lavar louca": ["V4120A11"], "limpar e arrumar": ["V4120A21"], "roupa": ["V4120A31"], "compras e contas": ["V4120A41"], "animais e consertos": ["V4120A51", "V4120A61"],
      "banho, comida, brincar, dormir": ["V4117C11"], "escola, medico, parque": ["V4117C21"], "licao e atividades da escola": ["V4117C31"], "parentes de outra casa": ["V4121C1", "V4119A1"]}
for n, vs in IT.items():
    y = sum(numero(x) for x in vs)
    print(f"{n:32}", *(f"{k}: " + " / ".join(f"{np.average(y[m], weights=peso[m]):.1f}" for m in (OC & q & mulher, OC & q & ~mulher)) for k, q in FAIXA.items()), sep="  ")
