# Funcionamento de módulo no texto EMBRAPII

Vale para a parte que descreve como um módulo funciona nos textos EMBRAPII do DietFlow: o site fumadocs do repositório `dietflowoficial/dietflow-pdi` (`content/docs/modulos/<módulo>.md`) e o espelho em `embrapii-modulos/<módulo>/<MÓDULO>.md`. Escopo, cadência, metas, infraestrutura, inovação, patente, impacto e completude são texto de proposta, com dono próprio; atualizar o funcionamento não muda esses números.

## O que a revisão de Marco fez na Prescrição

Diff entre o rascunho `MODULO_PRESCRICAO.md` (v2.0, "pendente revisão Marco") e a versão revisada `PRESCRICAO.md`:

| Rascunho | Revisado |
|---|---|
| "Resumo executivo" de um parágrafo com números, siglas e meta | Cinco parágrafos que contam o funcionamento |
| 35 etiquetas `[CONFIRMADO_REPO]`, `[HIPOTESE_MARCO]` | Nenhuma: a evidência fica no evidence pack |
| 35 itens de lista | 8; o resto virou prosa com sujeito, verbo e consequência |
| "FK", "nutri", "snapshot policy" | "chave estrangeira", "nutricionista", "política de snapshot regulatório" |
| Nomes de pessoas e de arquivos ("`transparency-display.ts` (228 LOC)") | Perfis ("programador full-stack") e efeitos |
| Seções de bastidor (decisões, pendências, anexos) | Nenhuma |
| "matriz… renderizada para o nutri." | "…renderizada com clareza para o nutricionista. Cada célula carrega sua fonte; cada ausência declara seu motivo." |

## O que as revisões de veracidade corrigiram nos outros módulos

Os commits de revisão de veracidade do `dietflow-pdi` (Antropometria, Cálculo, Dieta e Exames, entre junho e julho de 2026, inclusive correções de Marco e da revisão clínica) mostram o mesmo padrão: o texto passa a dizer o que o produto faz hoje, com o nome que o leitor entende.

| Módulo | Rascunho | Revisado | Regra |
|---|---|---|---|
| Dieta | "na exportação, o sistema expande os ingredientes via `getDietaForExport` e recalcula micronutrientes" | "na exportação, a receita sai em seção separada com os ingredientes detalhados (a linha da refeição permanece como porção)" | O comportamento é o da tela, conferido; nome de função sai |
| Antropometria | "ajuste adaptativo bidirecional do aporte calórico"; "reduz o ritmo recomendado entre vinte e cinco…" | "o nutricionista indica a próxima consulta e define o ritmo de ganho semanal dentro de uma janela derivada da taxa da tabela IOM" | Quem faz o quê fica explícito; claim que o produto não sustenta sai |
| Antropometria | "Isolamento total de protocolos e cenários" | "Pool único de medidas, resultados isolados por protocolo: cada medida é registrada uma vez e alimenta todos os protocolos que a exigem" | A regra certa, com a consequência para quem digita |
| Antropometria | "tabela `AntropometriaOficial`" | "o campo canônico `selecaoOficial` no registro de Antropometria" | Estrutura citada tem de existir no código do dia |
| Cálculo | "engine `modulotreino`"; banco MET "coberto em 100%" | "engine de treino"; banco MET "completo" | Nome interno vira função; porcentagem decorativa vira estado nomeado |
| Exames | "Tab Evolução implementada com gráficos temporais" e, noutro trecho, "implementação da tab Evolução" | "Aprofundamento da tab Evolução (já em produção) com comparativos" | Sem contradição entre trechos; o que já existe não é apresentado como a fazer |

## Anatomia da abertura de funcionamento

Em prosa, sem H2 entre os parágrafos:

1. **O que é o módulo** e para quem: "O módulo de Prescrição é a peça do DietFlow em que o nutricionista monta o conjunto de itens prescritos durante a consulta."
2. **Os modos ou as partes**, cada um com o que o nutricionista faz nele.
3. **Como a interface responde ao gesto**: "O nutricionista digita…; o sistema filtra em tempo real…"
4. **O caso difícil, com exemplo concreto** ("bisglicinato de zinco em uma cápsula e citrato de zinco em outra") e o que o sistema faz com ele.
5. **O que acontece quando falta algo** (item fora do catálogo, fonte sem valor): o caminho e o estado declarado.
6. **O resultado**, em uma frase que diz o valor para o nutricionista.

Cada seção posterior abre com "**Pergunta que esta seção responde:**" e, quando há, "**Princípio:**". O funcionamento descrito é o do produto em `dev` no dia: confira na tela e no código, como na ajuda do nutricionista. O repositório do PDI tem dono próprio; edite-o só quando o pedido incluir o PDI.
