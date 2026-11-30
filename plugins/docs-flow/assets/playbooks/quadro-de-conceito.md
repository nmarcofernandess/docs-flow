# Receita do quadro de conceito

A forma do quadro, a escrita, a conferência e a publicação no canvas. O porquê de cada parte está na [didática do quadro](../references/didatica-visual.md). O exemplo resolvido é [`scripts/exemplo_quadro_conceito.py`](../../scripts/exemplo_quadro_conceito.py) (identidade de nome).

## Quando é quadro e quando não é

| Pedido | Formato |
|---|---|
| Lembrar a ideia de uma regra que já vale em dev | Quadro de conceito (esta receita) |
| Explicar como funciona por dentro: fluxo, arquitetura, arquivos, testes | Doc canônica (`dev-docs`); o quadro não carrega isso |
| Decisão ainda aberta, com opções e recomendação | Não é quadro de conceito: ele afirma o que já vale |
| Regra que muda toda semana | README do owner; um quadro envelheceria |

## Anatomia (uma tela, 1920 px de largura, até cerca de 1.450 px de altura)

| Parte | Primitivo | O que leva |
|---|---|---|
| Rótulo | `board(label=...)` | O assunto, curto: "Identidade de nome" |
| Título | `board(title=...)` | A regra afirmada em linguagem de quem usa, uma frase |
| Lede | `board(lede=...)` | O porquê em uma ou duas frases |
| Três passos | `column(n, título, desenho, legenda)` | Cada passo é um aspecto da ideia, com **um** desenho e uma legenda de até duas frases. Duas ou quatro colunas só quando a ideia pede |
| Vereditos | `verdicts([(True, ...), (False, ...), (False, ...)])` | O certo e os dois erros mais prováveis |
| Alcance | `scope([(título, por quê, [itens]), ...])` | Onde a ideia vale e onde não vale. Tire se a ideia vale em todo lugar |

Desenhos disponíveis no kit: `compare` (dois valores com = ou ≠; `tone='out'` quando a diferença é o certo), `field` (campo com rótulo e dica), `button`/`buttons` (inclusive `light-danger` e `flat-danger`), `dialog` (janela com ícone, corpo e ações), `inline_confirm` (a pergunta dentro da própria janela), `preview` (o que a ação vai gravar), `screen` (um pedaço de tela), `item` (linha de lista com estado e linha de apoio; com `check`, a tarefa com bolinha e riscado), `record` (card de registro com o bloco da data clínica e, com `selected`, a bolinha de escolha), `tag` (selo, com ícone opcional, como a origem), `toast` (com `action`, o Desfazer), `flow` (até quatro caixas em sequência), `arrow` (o gesto que leva de um estado ao outro), `tag`, `text`, `stack` e `row`. A assinatura de cada um está na docstring de [`scripts/concept_board.py`](../../scripts/concept_board.py), que exporta a API em `__all__`. Ícone novo entra por `add_icon(nome, d)` (o atributo `d` de um path 24×24), nunca editando o kit; `buttons(..., left=...)` põe a ação terciária à esquerda; `field(..., placeholder=True)` mostra o texto cinza do campo vazio; `dialog(..., icon_color=...)` pinta o ícone quando a cor tem significado. Desenho que falta entra no kit de forma genérica e é testado com o exemplo.

## Escrita

- Português com acentuação completa, frase curta, voz ativa. Só `**negrito**` e `` `código` `` são marcação, e `código` quase nunca: o quadro fala a língua de quem usa.
- **Título de passo afirma** ("Arquivar libera o nome"), não rotula ("Arquivamento").
- **Sem construção:** nenhum path, símbolo, nome de índice, lei, teste, contagem, SHA ou PR. Se a frase precisa disso para fazer sentido, ela é da doc.
- Copy das telas desenhadas é a copy real do catálogo. Exemplos de dado são fictícios e plausíveis ("Arroz branco"), sem nome de pessoa ou dado de paciente.
- A legenda diz o que olhar no desenho e o que ele significa; não repete o que o desenho já mostra.

## Forma (o kit já aplica)

- Uma cor, um significado, no quadro inteiro: verde certo ou livre, vermelho errado ou em uso, amarelo atenção, azul informação, cinza contexto. Todo selo colorido também tem texto.
- Telas no tema do app: botão primário verde, campo com rótulo fora e acima, ícone cinza na janela de confirmação.
- O `.html` é autocontido: nada externo (o `render_check` acusa). A prancha do canvas (`.dc.html`) carrega a fonte Inter como as outras pranchas.

## Conferir

```bash
DOCS_FLOW_KIT=<plugin>/scripts NODE_PATH=$(npm root -g) python3 conceito_<assunto>.py <pasta de saída>
```

`DOCS_FLOW_KIT` só é preciso quando o script foi copiado para fora da pasta `scripts/` do plugin.

O kit grava `<slug>.html`, roda o `render_check.js` e grava `<slug>.png` e `<slug>.dc.html`. Ele falha se não houver `.board`, se algo vazar para a direita ou se houver requisição externa.

**Olhe o PNG** e procure: texto cortado ou sobreposto; desenho maior que a coluna; colunas muito desiguais sem motivo; legenda que contradiz o desenho; cor fora do significado; altura acima de uma tela.

**Teste do leitor:** com o PNG só, alguém sem contexto responde "qual é a regra?", "por quê?" e "qual é o erro provável?" em 30 segundos.

## Publicar no canvas

Os quadros vivem lado a lado num canvas Design do Claude (artifact com pranchas). Para acrescentar ou trocar um quadro:

1. Copie `<slug>.dc.html` para a pasta `project/` do canvas.
2. Em `project/canvas.json`, acrescente a prancha em `boards` (`{"title": "Conceito: <assunto>", "w": 1920, "h": <altura medida>, "x": <depois da última prancha + 80>, "y": 0}`) e o nome do arquivo em `order`. Prancha que muda de altura só atualiza `h`.
3. Publique o artifact com `root` na pasta que contém `project/`, `file_path` na página principal e `files` com o `canvas.json` e as pranchas novas ou trocadas.

Sem canvas, entregue o `.html` autocontido e o PNG.

## Atualizar e retirar

O quadro só muda quando a **ideia** muda (uma regra nova, um passo que deixou de existir). Mudança de construção (arquivo, símbolo, teste) atualiza a doc e não toca o quadro. Gere de novo pelo mesmo script, no mesmo slug, para trocar a prancha no lugar. Se a regra deixou de existir, retire a prancha do canvas na mesma entrega que muda a doc.

## Não faça

- Quadro sem doc canônica por trás, ou quadro que vira a segunda fonte da verdade.
- Detalhe de construção no quadro, ou "Mudou desde o quadro" como remendo: o quadro se regenera.
- Mais de um desenho por passo, ou passo sem desenho.
- Quadro de decisão aberta, ou proposta apresentada como se já valesse.
- Quadro como página de ajuda do nutricionista: lá vale a [anatomia da página](pagina-de-ajuda.md).
