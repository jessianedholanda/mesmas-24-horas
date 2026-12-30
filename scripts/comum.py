"""Leitura do arquivo bruto da PNAD Continua 2025 (visita 5) e funcoes de estimativa. So usa numpy.

Uso: PNADC=/caminho/PNADC_2025_visita5.txt LAYOUT=/caminho/input.txt python3 <script>.py
"""
import os, re
import numpy as np

ARQ = os.environ["PNADC"]
LAY = os.environ["LAYOUT"]
pos = {}
for linha in open(LAY, encoding="latin1"):
    m = re.match(r"\s*@0*(\d+)\s+(\S+)\s+\$?\s*(\d+)\.", linha)
    if m:
        pos[m[2]] = (int(m[1]) - 1, int(m[3]))
with open(ARQ, "rb") as f:
    TAM = len(f.readline())
bruto = np.memmap(ARQ, dtype="u1", mode="r")
bruto = bruto[: len(bruto) // TAM * TAM].reshape(-1, TAM)


def texto(v):
    i, k = pos[v]
    return np.char.strip(np.ascontiguousarray(bruto[:, i:i + k]).view(f"S{k}").ravel())


def numero(v, vazio=0.0):
    t = texto(v)
    x = np.full(len(t), vazio)
    ok = t != b""
    x[ok] = t[ok].astype(float)
    return x


peso = numero("V1032")
idade = numero("V2009")
mulher = texto("V2007") == b"2"
cond = numero("V2005").astype(int)            # condicao no domicilio
ocupado = texto("VD4002") == b"1"
uf = numero("UF").astype(int)
regiao = uf // 10                              # 1 Norte 2 Nordeste 3 Sudeste 4 Sul 5 Centro-Oeste
NOMES = {1: "Norte", 2: "Nordeste", 3: "Sudeste", 4: "Sul", 5: "Centro-Oeste"}
_, dom = np.unique(np.char.add(np.char.add(texto("UPA"), texto("V1008")), texto("V1014")), return_inverse=True)

trabalho = numero("VD4035")                    # horas efetivas em todos os trabalhos
TAREFAS = ["V4120A11", "V4120A21", "V4120A31", "V4120A41", "V4120A51", "V4120A61", "V4121C1"]
CUIDADO = ["V4117C11", "V4117C21", "V4117C31", "V4119A1"]
tarefas = sum(numero(v) for v in TAREFAS)      # quem nao fez entra com zero
cuidado = sum(numero(v) for v in CUIDADO)
casa = tarefas + cuidado
total = trabalho + casa

filho5 = np.bincount(dom, weights=(np.isin(cond, [4, 5, 6]) & (idade <= 5))) [dom] > 0
filho14 = np.bincount(dom, weights=(np.isin(cond, [4, 5, 6]) & (idade <= 14)))[dom] > 0
pais = np.isin(cond, [1, 2, 3]) & (idade >= 25) & (idade <= 49)
GRUPO = ocupado & pais & filho5                # o grupo da tabela por regiao

_i, _k = pos["V1032001"]


def rep(m):
    "200 pesos replicados das pessoas em m"
    b = np.ascontiguousarray(bruto[np.flatnonzero(m), _i:_i + 200 * _k])
    return b.view(f"S{_k}").reshape(-1, 200).astype(float)


def media(y, m, R=None):
    R = rep(m) if R is None else R
    return (peso[m] * y[m]).sum() / peso[m].sum(), (y[m].astype(float) @ R) / R.sum(0)


def dif(a, b):
    return a[0] - b[0], a[1] - b[1]


def moe(e):
    return 1.96 * np.sqrt(((e[1] - e[0]) ** 2).mean())


def f(e, sinal=False):
    return f"{e[0]:{'+' if sinal else ''}.1f}±{moe(e):.1f}"
