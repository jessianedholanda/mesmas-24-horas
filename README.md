# Todos têm as mesmas 24 horas?

"We all have the same 24 hours." Among working Brazilians with a child aged up to 5, women add up **69.3 hours a week** of paid work, housework and care. Men add up **57.0**.

This page shows where those hours go, for women and men side by side.

[Open the page](https://jessianedholanda.github.io/mesmas-24-horas/) (in Brazilian Portuguese) · [Leia em português](README.pt-BR.md)

![Weekly hours of work, housework and care, women and men](docs/capa.png)

## What it shows

| Working people, hours per week | Women | Men | Gap |
|---|---|---|---|
| Child aged up to 5 | 69.3 | 57.0 | 12.4 ± 0.8 |
| Youngest child aged 6 to 14 | 62.8 | 53.7 | 9.2 ± 0.6 |
| No children at home | 56.5 | 53.3 | 3.2 ± 0.6 |
| Everyone who works | 57.2 | 50.1 | 7.2 ± 0.3 |

The first three rows cover heads of household and their partners aged 25 to 49. Margins are at 95% confidence. Gaps use unrounded numbers.

### Region by region

Working people with a child aged up to 5:

| Region | Women | Men | Gap |
|---|---|---|---|
| Northeast | 68.2 | 51.3 | 17.0 ± 1.6 |
| North | 65.4 | 50.7 | 14.7 ± 2.4 |
| Center-West | 69.0 | 57.5 | 11.5 ± 2.3 |
| Southeast | 70.5 | 59.9 | 10.5 ± 1.5 |
| South | 69.7 | 60.8 | 8.9 ± 1.3 |

Between the Northeast and the South, women's totals cannot be told apart (1.5 ± 2.2 hours). Men's differ by 9.6 ± 1.6. We do not know why yet. What we checked, in [resultados/testes_regioes.txt](resultados/testes_regioes.txt) and [resultados/perfil_regioes.txt](resultados/perfil_regioes.txt):

- **Who is in the sample.** 44% of these women have a job in the Northeast and 67% in the South. The table only covers those who do. Among couples where both work, the gap is 12.5 in the Northeast and 6.7 in the South.
- **Profile.** With age, children, urban or rural area, schooling, race, pay and occupation held equal, the distance between men falls from 9.6 to 5.1 hours. It does not disappear.
- **Double counting.** If housework and care always happened at the same time, the gaps would be 8.6 and 3.2.
- **Small groups.** Within some pay and schooling groups the samples are too small to tell the two regions apart.

The map on the page lets you change the children's age and the person's own monthly pay, for 20 groups in each region. The page shows the margin of error of each gap and warns when fewer than 100 women or men were interviewed (the smallest cell has 46). All values are in [resultados/mapa.txt](resultados/mapa.txt).

The page also compares women and men in the same salary range, activity by activity, and what each earns for one hour of work.

## Data and method

- **Source:** public microdata from [PNAD Contínua 2025](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Visita/Visita_5/Dados/), fifth visit, by IBGE, Brazil's statistics office. The analysis is ours, not IBGE's.
- **One sample.** Paid work, housework and care come from the same person and the same week. No other survey is mixed in.
- **Averages include zeros.** People who did no housework or care count.
- **Paid work** is hours actually worked in all jobs, without commuting or lunch.
- **Care** follows IBGE's rule: only direct dedication counts, not watching a child while doing something else.
- **Margins of error** use the survey's 200 replicate weights.
- **Pay per hour** (R$ 83 for her, R$ 100 for him) comes from a regression that compares people with similar age, schooling, race, state, urban or rural area, occupation, sector, type of job and hours. Without that adjustment the figure is R$ 90. It does not prove discrimination or a single cause.

## Check it yourself

1. Download `PNADC_2025_visita5_20261216.zip` from the link above and the SAS input file from IBGE's documentation folder.
2. Install `numpy` and `scipy`.
3. Run each script in [scripts](scripts):

```
export PNADC=/path/PNADC_2025_visita5.txt LAYOUT=/path/input.txt
python3 scripts/pagina.py            # averages, salary ranges, activities, couples
python3 scripts/regioes.py           # regions, and the check against IBGE's tables
python3 scripts/mapa.py              # the map: region by children and pay
python3 scripts/testes_regioes.py    # tries to break the regional result
python3 scripts/perfil_regioes.py    # Northeast and South with the same profile
python3 scripts/valor_da_hora.py     # pay per hour
```

What we got is in [resultados](resultados). `regioes.py` also rebuilds IBGE's own regional averages: all 30 values match tables [10563](https://sidra.ibge.gov.br/tabela/10563), [10553](https://sidra.ibge.gov.br/tabela/10553) and [10545](https://sidra.ibge.gov.br/tabela/10545) to the published decimal.

The code was written and run by an AI (Claude, Opus 5.6). No independent person has reproduced the results yet. If you do, please open an issue, above all if yours differ.

## Limits

- The survey does not measure sleep or commuting, so the page does not estimate free time.
- Hours are self-reported, sometimes by another resident.
- IBGE changed these questions in 2025, so the numbers cannot be compared with earlier years.

## Running it

It is one file, `index.html`, with no build step. Open it in a browser. There is no sign-up and the page stores nothing. It loads its font from Google Fonts.

## License

[Apache 2.0](LICENSE). The survey data belongs to IBGE.
