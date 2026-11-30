---
name: visual-card
description: "Quadro de conceito do DietFlow (o antigo visual card \"Como funciona\"), só quando o pedido o nomeia (\"visual card\", \"card visual\", \"quadro de conceito\", \"board de design\", \"board do como funciona\"). Uma tela que lembra a ideia de um assunto que já vale em dev: a regra, três passos desenhados, o certo e os erros prováveis, e onde vale. Vai para o canvas, ao lado dos outros quadros; não vai para docs/. Não substitui a doc canônica (dev-docs), não é decisão aberta nem ajuda do nutricionista (user-docs). A porta docs-flow não encaminha para esta skill."
---

# Quadro de conceito

Um assunto do DietFlow tem três camadas, cada uma com um leitor:

| Camada | Leitor | Onde mora | Quem faz |
|---|---|---|---|
| Doc canônica, com Mermaid, arquitetura e links para o código | Dev e IA | `docs/<tema>/` e o README do owner | `dev-docs` |
| Contrato | IA | `.context/*.yaml`, com `canonical_doc` apontando a doc | `dev-docs` |
| **Quadro de conceito** | Humano que quer lembrar a ideia | O canvas de quadros, um ao lado do outro | **esta skill** |

O quadro mostra **a ideia, não a construção**: o que não muda quando o código muda. Ele responde em 30 segundos "qual é a regra, por quê, como aparece e qual é o erro". Arquivo, símbolo, índice, contagem, SHA e PR ficam na doc, que tem dono e envelhece junto com o código; o quadro não aponta para eles.

Faça um quadro só quando o pedido o nomear. A porta `docs-flow` não encaminha para cá. Se o assunto ainda não tem doc canônica, faça a doc primeiro (`dev-docs`): o quadro resume a doc, nunca a substitui.

## Como trabalhar

1. **A ideia em uma frase.** Escreva a regra como quem usa o produto diria ("No acervo, um nome é de um item só"). Se não cabe numa frase, são dois quadros.
2. **Confira na fonte.** A doc canônica, o pattern e o código em `origin/dev`. A copy das telas desenhadas é a do catálogo (`src/lib/constants/messages/` e afins). Afirmação que o código não confirma não entra.
3. **Monte pela [receita do quadro de conceito](../../assets/playbooks/quadro-de-conceito.md)**: título, porquê, três passos com um desenho cada, vereditos e alcance. O porquê de cada parte está na [didática do quadro](../../assets/references/didatica-visual.md).
4. **Gere com o kit.** Copie [`scripts/exemplo_quadro_conceito.py`](../../scripts/exemplo_quadro_conceito.py), troque o conteúdo e rode. O kit é [`scripts/concept_board.py`](../../scripts/concept_board.py) (Python 3, sem dependência); a conferência é o [`scripts/render_check.js`](../../scripts/render_check.js) (Node com Playwright).
5. **Olhe o PNG** e faça o teste do leitor: alguém sem contexto diz a regra e o erro provável em 30 segundos?
6. **Publique no canvas**, como manda a receita, e diga o link.

## Entregar

O quadro não muda o repositório do app. Relate o título do quadro, o link do canvas, o resultado do `render_check` e qualquer divergência entre doc, contrato e código achada no caminho (ela vai para a doc ou para o dono, não para o quadro).
