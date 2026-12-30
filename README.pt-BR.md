# Todos têm as mesmas 24 horas?

Entre quem trabalha e tem filho de até 5 anos, as mulheres somam **69,3 horas por semana** de trabalho, tarefas domésticas e cuidado. Os homens somam **57,0**.

A página mostra para onde vão essas horas, com mulheres e homens lado a lado.

[Abrir a página](https://jessianedholanda.github.io/mesmas-24-horas/) · [Read in English](README.md)

## O que ela mostra

| Quem trabalha, horas por semana | Mulheres | Homens | Diferença |
|---|---|---|---|
| Filho de até 5 anos | 69,3 | 57,0 | 12,4 ± 0,8 |
| Filho mais novo de 6 a 14 anos | 62,8 | 53,7 | 9,2 ± 0,6 |
| Sem filhos em casa | 56,5 | 53,3 | 3,2 ± 0,6 |
| Todos que trabalham | 57,2 | 50,1 | 7,2 ± 0,3 |

As três primeiras linhas são de responsáveis pelo domicílio e cônjuges de 25 a 49 anos. Margens com 95% de confiança. As diferenças usam os números sem arredondar.

A página também compara mulheres e homens na mesma faixa de salário, atividade por atividade, e quanto cada um recebe por uma hora de trabalho.

## Dados e método

- **Fonte:** microdados públicos da [PNAD Contínua 2025](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Visita/Visita_5/Dados/), quinta visita, IBGE. A análise é nossa, não do IBGE.
- **Uma só amostra.** Trabalho, tarefas e cuidado são da mesma pessoa e da mesma semana. Nenhuma outra pesquisa entra na conta.
- **As médias incluem os zeros.** Quem não fez tarefa ou cuidado também conta.
- **Trabalho** são as horas efetivas em todos os trabalhos, sem trajeto nem almoço.
- **Cuidado** segue a regra do IBGE: só conta a dedicação direta, não olhar a criança enquanto se faz outra coisa.
- **As margens de erro** usam os 200 pesos replicados da pesquisa.
- **O valor da hora** (R$ 83 para ela, R$ 100 para ele) vem de uma regressão que compara pessoas com idade, escolaridade, cor ou raça, estado, área urbana ou rural, ocupação, setor, tipo de vínculo e horas parecidos. Sem esse ajuste, são R$ 90. Isso não prova discriminação nem uma causa única.

## Limites

- A pesquisa não mede sono nem deslocamento. Por isso a página não calcula tempo livre.
- As horas são declaradas de memória, às vezes por outro morador.
- O IBGE mudou as perguntas em 2025, então os números não se comparam aos de anos anteriores.

## Como rodar

É um único arquivo, `index.html`. Basta abrir no navegador. Não há cadastro e a página não guarda nada. A fonte vem do Google Fonts.

## Licença

[Apache 2.0](LICENSE). Os dados da pesquisa são do IBGE.
