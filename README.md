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

The page also compares women and men in the same salary range, activity by activity, and what each earns for one hour of work.

## Data and method

- **Source:** public microdata from [PNAD Contínua 2025](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Visita/Visita_5/Dados/), fifth visit, by IBGE, Brazil's statistics office. The analysis is ours, not IBGE's.
- **One sample.** Paid work, housework and care come from the same person and the same week. No other survey is mixed in.
- **Averages include zeros.** People who did no housework or care count.
- **Paid work** is hours actually worked in all jobs, without commuting or lunch.
- **Care** follows IBGE's rule: only direct dedication counts, not watching a child while doing something else.
- **Margins of error** use the survey's 200 replicate weights.
- **Pay per hour** (R$ 83 for her, R$ 100 for him) comes from a regression that compares people with similar age, schooling, race, state, urban or rural area, occupation, sector, type of job and hours. Without that adjustment the figure is R$ 90. It does not prove discrimination or a single cause.

## Limits

- The survey does not measure sleep or commuting, so the page does not estimate free time.
- Hours are self-reported, sometimes by another resident.
- IBGE changed these questions in 2025, so the numbers cannot be compared with earlier years.

## Running it

It is one file, `index.html`, with no build step. Open it in a browser. There is no sign-up and the page stores nothing. It loads its font from Google Fonts.

## License

[Apache 2.0](LICENSE). The survey data belongs to IBGE.
