"""Tenta derrubar o resultado Nordeste x Sul, grupo com filho de ate 5 anos."""
from comum import *

renda = numero("VD4019", np.nan)
escola = numero("VD3004").astype(int)
urbano = texto("V1022") == b"1"
raca = numero("V2010").astype(int)
faz = (casa > 0).astype(float)
sobre = trabalho + np.maximum(tarefas, cuidado)
tudo = pais & filho5


def linha(nome, m, y=total):
    e = {(r, s): media(y, m & (regiao == r) & (mulher == s)) for r in (2, 4) for s in (True, False)}
    n = [int((m & (regiao == r) & (mulher == s)).sum()) for r in (2, 4) for s in (True, False)]
    ne, su = dif(e[2, True], e[2, False]), dif(e[4, True], e[4, False])
    print(f"{nome:36} NE M {f(e[2, True])} H {f(e[2, False])} dif {f(ne, 1)} | S M {f(e[4, True])} H {f(e[4, False])} dif {f(su, 1)} | contraste {f(dif(ne, su), 1)} | M {f(dif(e[2, True], e[4, True]), 1)} H {f(dif(e[2, False], e[4, False]), 1)} n={n}", flush=True)


linha("resultado principal", GRUPO)
linha("sem afastados (trabalho > 0)", GRUPO & (trabalho > 0))
linha("tarefas e cuidado sempre juntos", GRUPO, sobre)
linha("sem cuidado", GRUPO, trabalho + tarefas)
linha("sem totais acima de 126 h", GRUPO & (total <= 126))
linha("so quem fez algo em casa", GRUPO & (casa > 0))
linha("% que fez algo em casa", GRUPO, 100 * faz)
linha("trabalhou de 40 a 44 h", GRUPO & (trabalho >= 40) & (trabalho <= 44))
linha("so urbano", GRUPO & urbano)
linha("so rural", GRUPO & ~urbano)
linha("renda ate 1518", GRUPO & (renda > 0) & (renda <= 1518))
linha("renda 1519 a 3036", GRUPO & (renda > 1518) & (renda <= 3036))
linha("renda acima de 3036", GRUPO & (renda > 3036))
linha("superior completo", GRUPO & (escola == 7))
linha("medio completo", GRUPO & (escola == 5))
linha("ate medio incompleto", GRUPO & (escola >= 1) & (escola <= 4))
linha("brancos", GRUPO & (raca == 1))
linha("pretos e pardos", GRUPO & np.isin(raca, [2, 4]))
linha("com e sem trabalho", tudo)
linha("% que tem trabalho", tudo, 100 * ocupado.astype(float))
linha("sem trabalho: horas em casa", tudo & ~ocupado, casa)
# casais de homem e mulher em que os dois trabalham (responsavel + conjuge), filho ate 5
par = np.isin(cond, [1, 2, 3])
nh = np.bincount(dom, weights=par & ocupado & ~mulher)[dom]
nm = np.bincount(dom, weights=par & ocupado & mulher)[dom]
linha("casais em que os dois trabalham", GRUPO & (nh == 1) & (nm == 1))
linha("os demais", GRUPO & ~((nh == 1) & (nm == 1)))
