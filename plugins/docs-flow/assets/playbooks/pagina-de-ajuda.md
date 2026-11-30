# Anatomia e voz de uma página de ajuda

Vale para as páginas de `content/docs` e, com as diferenças da skill admin-docs, para `content/admin-docs`. Os exemplos "ruim" vêm de versões reais das páginas do DietFlow (commit entre parênteses no repositório do app); os "bom" vêm das versões revisadas e da escrita EMBRAPII revisada.

## 1. Antes de escrever

1. **Ache o dono do fato.** `rg -n "<rótulo>" content/docs`. Se outra página já explica a regra, escreva o necessário para seguir e aponte para ela.
2. **Confira na tela e no código.** Cada rótulo vem de `FIELD`/`ACTION` (`src/lib/constants/messages/fields.ts`) ou do componente da tela. Cada regra vem do writer, do motor ou do contrato em `.context/`.
3. **Uma página por tópico.** O que antes se dividia em "Início rápido" e "Guia completo" é uma página só. Não recrie o par nem um H2 que faça o papel de um deles.

## 2. Título e description

- `title` é o nome do assunto como a tela o mostra: `Cálculo Nutricional`, `Evolução dos Exames`, `Conta`. Nunca `Início rápido`, `Guia completo`, `Visão geral`, `Como usar X`.
- `description` é uma frase que diz o que a pessoa consegue fazer ali, com o resultado.

| Ruim | Bom |
|---|---|
| `description: Primeiros passos em Usuários.` | `description: Encontre uma conta, veja o que ela tem e aja sobre perfil, assinatura e acesso.` |
| `title: Guia completo` | `title: Cálculo Nutricional` |

## 3. Abertura (antes do primeiro H2)

Um a três parágrafos, de 40 a 150 palavras, nesta ordem: **o que é** a tela no vocabulário do nutricionista; **o que ela faz por você**; **como funciona** (o que entra, o que o DietFlow faz, o que sai e para onde vai); **onde fica**, se o menu não deixa óbvio. Nunca abra com H2, lista, tabela ou passo numerado.

> Bom (EMBRAPII, Prescrição): "O nutricionista digita o nome da substância ou do suplemento; o sistema filtra em tempo real por molécula relacionada à apresentação e à via escolhida… Quando o mesmo paciente recebe a mesma molécula em fórmulas diferentes… o sistema soma o total de zinco elementar entregue por dia… e compara o total com o limite por demografia."

> Ruim (Evolução dos Exames, `e191f0c1a7`): a página começa direto em `## Panorama`.
> Ruim (Usuários, manual Admin, `ec5255d9e9`): a página começa em "1. Abra **Usuários** e localize a pessoa…"

## 4. Seções

Um H2 entra quando há **uma pergunta própria da pessoa** e **conteúdo que a responde**: dois parágrafos, ou um parágrafo com lista, tabela ou `<Steps>`. Na prática, 60 palavras ou mais; abaixo de 35 é falha. O que não sustenta seção vira parágrafo da vizinha ou da abertura.

| Ruim | Por quê | Bom |
|---|---|---|
| `## Onde clicar primeiro` com "1. Abra a **Agenda** 2. Na barra do topo, clique em **Planejamento**" (`ba90eefe5f`) | Dois cliques não são seção | Na abertura: "Abra a **Agenda** e clique em **Planejamento**, na barra do topo." |
| `## Datas deste exame` com uma frase (`e191f0c1a7`) | Uma frase não é seção | Parágrafo dentro de "Ver um exame no tempo" |
| `## Início rápido` com duas frases e outro H2 em seguida | Diz a função do texto e não tem conteúdo | A abertura faz esse papel |

**Títulos de seção.** Tarefa com verbo no infinitivo (`Criar um cálculo`, `Importar as medidas`, `Exportar o pedido`); conceito com substantivo (`Cenários`, `A sequência da conta`, `Consulta ou Retorno`). Sem ponto final, sem "Dicas de uso", "Mais informações", "Visão geral", "Introdução". H3 só dentro de H2.

**Pseudotítulo é proibido.** Parágrafo que começa com negrito e ponto (`**Como ligar.**`) é um H3 ou um passo disfarçado.

> Ruim (Cálculo, Gestante, `b336ed3482`): seis parágrafos "**Como ligar.** …", "**A conta.** …", "**O peso.** …".
> Bom: `### Ligar a gestação` com `<Steps>`; `### A conta na gestante` com a regra e o porquê num parágrafo; o que cada aba do Importar traz numa tabela.

## 5. Ordem das seções

1. A tarefa principal (o que quase todo mundo vem fazer).
2. Como o resultado é calculado ou decidido (a regra, com o porquê).
3. Variações e casos especiais (gestante, treino sem horário, item fora do catálogo).
4. O que fazer com o resultado (salvar, importar em outro módulo, exportar, reaproveitar).
5. O que a tela não faz, quando a pessoa esperaria que fizesse.
6. Consulta: tabelas completas, glossário, "Para onde ir depois" com Cards.

> Ruim (Cálculo, `b336ed3482`): `## Gestante` entre "A sequência da conta" e "Importação de dados da Antropometria", antes das fórmulas.

Submódulo pequeno (uma aba como Evolução ou Resultados) é página curta: abertura e duas ou três seções que se justificam. Nunca cinco H2 de uma frase para parecer completa.

## 6. Voz

- **Você, presente, voz ativa.** "Você escolhe a fórmula e o DietFlow calcula." Passos no imperativo: "Clique em **Salvar**."
- **Rótulo exato, em negrito, e o lugar antes da ação:** "Em **Dados do Paciente**, abra **Importar**." Caminho de menu com seta: **Meus Conteúdos → Cadastrados**.
- **Objetivo antes do clique:** "Para usar os cenários na Dieta, clique em **Calcular Dieta**…"
- **Uma ideia por frase,** até cerca de 30 palavras. Três ou mais casos paralelos viram lista ou tabela.

> Ruim (Cálculo, `dd075d6f01`): "Um treino às 7h fica em **Treino 5h - 9h**, com o pré-treino às 5h; às 10h, em **Treino 9h - 12h**…; às 17h…; às 21h…"
> Bom: uma tabela "Horário do treino | Cenário | Pré-treino".

- **O porquê uma vez, junto da regra, pelo efeito no paciente ou no registro.**

> Bom (Agenda, `b201e314f8`): "Por isso 'Consulta' não quer dizer 'a primeira': é o atendimento que reinicia o relógio do acompanhamento."
> Bom (EMBRAPII revisado): "Cada célula carrega sua fonte; cada ausência declara seu motivo."

- **Sem bastidor.** Fora: entrega ou sprint (S2, M4), decreto (D-542), spec, PR, nome de arquivo, de motor ou de componente ("motor de disponibilidade", "drawer", "snapshot", "readiness", "SYSTEM"). Troque pelo efeito: "o registro guarda o que estava no catálogo no dia em que você salvou".

> Ruim (Prescrição, `e32c7dccd9`): "Hoje o fluxo ativo de S2 usa cards de manipulado e texto."
> Bom: "Hoje você monta fórmulas manipuladas e orientações em texto. Suplemento comercial ainda não pode ser adicionado."
> Ruim (EMBRAPII, Cálculo, rascunho): "engine `modulotreino`". Bom (revisado): "engine de treino".

- **O que a tela faz hoje, conferido; não o que se esperava que fizesse.** A revisão dos textos EMBRAPII corrigiu claims que soavam bem e não eram o produto.

> Ruim (EMBRAPII, Dieta, rascunho): "na exportação, o sistema expande os ingredientes e recalcula micronutrientes."
> Bom (revisado): "na exportação, a receita sai em seção separada com os ingredientes detalhados (a linha da refeição permanece como porção)."
> Ruim (EMBRAPII, Antropometria, rascunho): "ajuste adaptativo bidirecional do aporte calórico".
> Bom (revisado): "o nutricionista indica a próxima consulta e define o ritmo de ganho semanal dentro de uma janela derivada da referência IOM".

- **Estado nomeado, não porcentagem decorativa.** "Completo", "Não implementado", "Em produção" dizem o que a pessoa pode usar; "100%" não diz.
- **Sem juridiquês.** A política mora na página de política; a ajuda diz o efeito em uma frase e aponta.

> Ruim (Conta, `9c757d54de`): "Obrigações financeiras em andamento continuam sendo acompanhadas."

- **Sem propaganda:** "coração do DietFlow", "inteligente", "a um clique", "simplesmente", "basta", "com sucesso".
- **Sem palavra de lugar:** não escreva "abaixo", "acima", "nesta seção"; dê o nome da seção ou o link.
- **Número e exemplo reais.** Um exemplo com números que a tela mostraria vale mais que três frases genéricas.

> Bom (Cálculo, `51cb2cdbec`): "Uma paciente de 62 kg, com TMB de 1.335 kcal, faz musculação 3 vezes por semana, 50 minutos, às 18:00."

- **O vazio e o limite.** Diga o que acontece quando falta o dado e o que a tela não faz.

> Bom (Prescrição): "O que não dá pra avaliar (sem vínculo, sem dose, sem UL) fica marcado como não avaliado."

- **Sem contradição.** Antes de afirmar o que o sistema faz, procure a mesma afirmação no corpus.

> Ruim (Cálculo): o Callout "O sistema sugere automaticamente a fórmula mais adequada" (`dc55289c84`) e "Não escolhe a fórmula por você" (`ba90eefe5f`) no mesmo tópico.

## 7. Quando a tela muda

1. Comece pelo delta de comportamento: o que a pessoa vê ou faz de diferente.
2. Encontre todas as páginas que citam o rótulo ou a regra (`rg -n` em `content/docs` e `content/admin-docs`).
3. Atualize a página dona. Nas outras, ajuste só o que ficou falso e mantenha o link.
4. Recoloque a seção inteira na ordem da página; não acrescente um parágrafo solto no meio de outro assunto. Caso novo entra em casos especiais.
5. Troque a captura de tela que mostra o que mudou.
6. Rode o medidor e o gate ([revisão](revisao-docs.md)).
