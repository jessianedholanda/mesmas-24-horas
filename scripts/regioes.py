"""Horas por regiao: tabela principal, conferencia com o SIDRA e decomposicao."""
from comum import *

print("registros", len(peso), "| ocupados 14+", (ocupado & (idade >= 14)).sum(), "| grupo", GRUPO.sum())
print("\n== Conferencia com o SIDRA (14 anos ou mais, so quem fez; homens / mulheres)")
for nome, y in (("10563 tarefas e cuidado", casa), ("10553 tarefas", tarefas), ("10545 cuidado", cuidado)):
    print(nome, *(f"{NOMES[r]} " + " / ".join(f"{media1:.1f}" for media1 in [np.average(y[m], weights=peso[m]) for s in (False, True) for m in [(idade >= 14) & (y > 0) & (mulher == s) & (regiao == r)]]) for r in NOMES), sep=" | ")

for titulo, base in (("Filho de ate 5 anos", GRUPO), ("Todos que trabalham", ocupado & (idade >= 14))):
    print("\n==", titulo)
    guarda = {}
    for r in NOMES:
        for s in (True, False):
            m = base & (regiao == r) & (mulher == s)
            R = rep(m)
            guarda[r, s] = {n: media(y, m, R) for n, y in (("trabalho", trabalho), ("tarefas", tarefas), ("cuidado", cuidado), ("total", total))}
            print(f"{NOMES[r]:13}{'M' if s else 'H'} n={m.sum():6}", *(f"{n} {f(e)}" for n, e in guarda[r, s].items()))
        print(f"{'':13}diferenca", *(f"{n} {f(dif(guarda[r, True][n], guarda[r, False][n]), 1)}" for n in guarda[r, s]))
    print("Nordeste menos Sul")
    for n in guarda[2, True]:
        a, b = dif(guarda[2, True][n], guarda[4, True][n]), dif(guarda[2, False][n], guarda[4, False][n])
        print(f"  {n:9} mulheres {f(a, 1)} homens {f(b, 1)} na diferenca {f(dif(a, b), 1)}")
