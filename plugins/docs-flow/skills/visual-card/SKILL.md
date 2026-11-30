---
name: visual-card
description: "Visual card \"Como funciona\" do DietFlow, só quando o pedido o nomeia (\"visual card\", \"card visual\", \"quadro Como funciona\"). Explica com diagramas uma regra que já vale em dev, num HTML autocontido conferido num SHA, publicado em docs/<dono>/ com ponteiro no .context. Não é doc canônica em Markdown (dev-docs), nem decisão ainda aberta, nem ajuda do nutricionista (user-docs). A porta docs-flow não encaminha para esta skill."
---

# Visual card "Como funciona"

Um visual card explica **uma regra que já vale em dev** a quem não estava na conversa, com desenhos, casos e decisões. A fonte da verdade continua no app: o pattern em `.context`, o README do owner e o código. O card é a explicação visual, fotografada num SHA, e aponta o dono sem substituí-lo.

Faça um card só quando o pedido o nomear. A porta `docs-flow` não encaminha para cá, e esta skill não é passo de nenhuma outra.

O app manda. Antes de decidir destino, leia `.claude/CLAUDE.md`, `docs/README.md` e `.context/domains/manifest.yaml` do checkout.

## Como trabalhar

1. **Pergunte antes de desenhar.** Escreva as 3 a 6 perguntas que o leitor faria. O card está pronto quando um leitor novo responde todas só com ele. Um assunto por card.
2. **Confira a fonte.** Leia o dono e o código em `origin/dev`. Anote o SHA e os arquivos lidos; eles vão para o topo e o rodapé. Divergência entre código e contrato entra em "O que falta", nunca desenhada como se já valesse. Se o funcionamento não estiver claro, siga [descoberta do módulo](../../assets/playbooks/descoberta-do-modulo.md).
3. **Monte pela [receita do visual card](../../assets/playbooks/visual-card.md):** a ordem das seções, o primitivo de cada uma, as regras de forma e o que não fazer. O porquê de cada seção está na [didática do visual card](../../assets/references/didatica-visual.md).
4. **Gere com o kit.** Copie [`scripts/exemplo_visual_card.py`](../../scripts/exemplo_visual_card.py) e troque o conteúdo; o kit é [`scripts/visual_card.py`](../../scripts/visual_card.py), em Python 3 sem dependência.
5. **Confira com os olhos.** `node scripts/render_check.js <card.html> <card.png>` (Playwright) tem de dar `boards:1`, `overflowX:0` e `external:0`. Depois abra o PNG e faça o teste do leitor com as perguntas do passo 1.
6. **Publique ao lado do dono** como manda a receita: `docs/<pasta-do-dono>/como-funciona-<assunto>.html`, a chave `quadro_como_funciona` no `.context` dono e uma linha no README ou na doc canônica da pasta.
7. **Depois do merge, republique o artifact** "Como funciona do DietFlow" com [`scripts/montar_quadros.py`](../../scripts/montar_quadros.py), no mesmo endereço (receita, seção "Montar o artifact").

## Entregar

Docs-only: sem stack, E2E nem Smoke inventado. Commit, PR e integração seguem o app (`.claude/CLAUDE.md` §8 e §9). Relate o caminho do HTML, os ponteiros acrescentados, o SHA conferido, o resultado do `render_check` e o que ficou fora do card.
