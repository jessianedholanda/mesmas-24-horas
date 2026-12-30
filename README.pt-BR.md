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

### Por região

Quem trabalha e tem filho de até 5 anos:

| Região | Mulheres | Homens | Diferença |
|---|---|---|---|
| Nordeste | 68,2 | 51,3 | 17,0 ± 1,6 |
| Norte | 65,4 | 50,7 | 14,7 ± 2,4 |
| Centro-Oeste | 69,0 | 57,5 | 11,5 ± 2,3 |
| Sudeste | 70,5 | 59,9 | 10,5 ± 1,5 |
| Sul | 69,7 | 60,8 | 8,9 ± 1,3 |

Entre o Nordeste e o Sul, o total das mulheres não se distingue (1,5 ± 2,2 horas). O dos homens difere em 9,6 ± 1,6. Ainda não sabemos por quê. O que verificamos, em [resultados/testes_regioes.txt](resultados/testes_regioes.txt) e [resultados/perfil_regioes.txt](resultados/perfil_regioes.txt):

- **Quem está na amostra.** 44% dessas mulheres têm trabalho no Nordeste e 67% no Sul. A tabela só cobre quem tem. Entre casais em que os dois trabalham, a diferença é de 12,5 no Nordeste e 6,7 no Sul.
- **Perfil.** Igualando idade, filhos, área urbana ou rural, escolaridade, cor ou raça, salário e ocupação, a distância entre os homens cai de 9,6 para 5,1 horas. Não some.
- **Contagem dupla.** Se tarefas e cuidado acontecessem sempre juntos, as diferenças seriam de 8,6 e 3,2.
- **Grupos pequenos.** Em algumas faixas de salário e escolaridade, a amostra não basta para distinguir as duas regiões.

No mapa da página dá para trocar a idade dos filhos e o salário da própria pessoa: são 20 grupos em cada região. A página mostra a margem de erro de cada diferença e avisa quando há menos de 100 mulheres ou homens entrevistados (o menor recorte tem 46). Todos os valores estão em [resultados/mapa.txt](resultados/mapa.txt).

A página também compara mulheres e homens na mesma faixa de salário, atividade por atividade, e quanto cada um recebe por uma hora de trabalho.

## Dados e método

- **Fonte:** microdados públicos da [PNAD Contínua 2025](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Anual/Microdados/Visita/Visita_5/Dados/), quinta visita, IBGE. A análise é nossa, não do IBGE.
- **Uma só amostra.** Trabalho, tarefas e cuidado são da mesma pessoa e da mesma semana. Nenhuma outra pesquisa entra na conta.
- **As médias incluem os zeros.** Quem não fez tarefa ou cuidado também conta.
- **Trabalho** são as horas efetivas em todos os trabalhos, sem trajeto nem almoço.
- **Cuidado** segue a regra do IBGE: só conta a dedicação direta, não olhar a criança enquanto se faz outra coisa.
- **As margens de erro** usam os 200 pesos replicados da pesquisa.
- **O valor da hora** (R$ 83 para ela, R$ 100 para ele) vem de uma regressão que compara pessoas com idade, escolaridade, cor ou raça, estado, área urbana ou rural, ocupação, setor, tipo de vínculo e horas parecidos. Sem esse ajuste, são R$ 90. Isso não prova discriminação nem uma causa única.

## Confira você

Os [códigos](scripts) refazem os números da página a partir do arquivo bruto do IBGE, e os [resultados](resultados) mostram o que obtivemos. O passo a passo está no [README em inglês](README.md#check-it-yourself). `regioes.py` também refaz as médias regionais do próprio IBGE: os 30 valores batem com as tabelas [10563](https://sidra.ibge.gov.br/tabela/10563), [10553](https://sidra.ibge.gov.br/tabela/10553) e [10545](https://sidra.ibge.gov.br/tabela/10545) na casa decimal publicada.

O código foi escrito e executado por uma IA (Claude, Opus 5.6). Nenhuma pessoa independente refez os resultados ainda.

## Limites

- A pesquisa não mede sono nem deslocamento. Por isso a página não calcula tempo livre.
- As horas são declaradas de memória, às vezes por outro morador.
- O IBGE mudou as perguntas em 2025, então os números não se comparam aos de anos anteriores.

## Como rodar

É um único arquivo, `index.html`. Basta abrir no navegador. Não há cadastro e a página não guarda nada. A fonte vem do Google Fonts.

## Licença

[Apache 2.0](LICENSE). Os dados da pesquisa são do IBGE.
