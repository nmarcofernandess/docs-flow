# Receita do visual card "Como funciona"

A forma do card, a ordem das seções, o destino no app e a atualização. O porquê de cada seção está na [didática do visual card](../references/didatica-visual.md). Os exemplos são ilustrativos; ao aplicar, use os dados e contratos reais conferidos no checkout.

## Quando é card e quando não é

| Pedido | Formato |
|---|---|
| Explicar com diagramas uma regra que já vale em dev | Visual card (esta receita) |
| Decisão ainda aberta, com opções e recomendação | Não é card "Como funciona"; o selo "Vale hoje em dev" mentiria |
| Contrato ou regra nova | `.context` e README do owner ([destino e consolidação](destino-tecnico.md)); o card aponta para eles |
| Doc canônica em Markdown | [Receitas técnicas](documentacao-tecnica.md) |
| Assunto que muda toda semana | README do owner; o card envelheceria logo |

## Ordem das seções

Tire as seções que não servem às perguntas do leitor; as que ficam seguem esta ordem.

| # | Seção | Primitivo do kit | Pergunta do leitor |
|---|---|---|---|
| 1 | Cabeçalho | `card(topic, title, lede, sha=, evidence=)` | Do que se trata e o que vou saber no fim? |
| 2 | A regra e o porquê | `rule()` | Qual é a regra e por que existe? |
| 3 | Os termos | `glossary()` | Que palavras preciso conhecer antes? |
| 4 | Casos concretos | `pairs()`, `verdicts()` | Como aparece num caso real, e o que não conta? |
| 5 | Preto no branco | `before_after()` | O que mudou em relação ao que eu conhecia? |
| 6 | Como funciona | `flow()`, `lanes()`, `timeline()` | Quem faz o quê, e em que ordem? |
| 7 | Princípios | `principles()` | Que ideias seguram a regra (3 a 6)? |
| 8 | Como decidir num caso novo | `decision_tree()` | E se o meu caso não está no card? |
| 9 | Onde mora | `owners()` | Onde está a verdade, para conferir ou mudar? |
| 10 | O que segura | `holds()` | Que teste, tipo ou gate impede de quebrar? |
| 11 | Não faça | `donts()` | Que erro é provável aqui? |
| 12 | O que falta | `gaps()` | O que não está pronto, de quem é e quando? |
| 13 | Rodapé | `evidence=` | Em que SHA e em que arquivos isto foi conferido? |

Outros primitivos: `section`, `text`, `code`, `grid`, `pill`, `caption`, `label`, `table`, `callout`, `write`. A assinatura de cada um está na docstring de [`scripts/visual_card.py`](../../scripts/visual_card.py).

## Escrita

- Português com acentuação completa, frase curta e voz ativa. Só `**negrito**` e `` `código` `` são marcação.
- **Título de seção diz do que a seção trata,** sem slogan, metáfora ou humor. O título do card pode afirmar a regra em linguagem simples.
- Todo desenho tem legenda ou título que diz o que olhar. Rótulo dentro da caixa, nunca numa legenda distante.
- Paths, símbolos e comandos exatos, conferidos no checkout.
- Exemplos fictícios, ditos fictícios. Sem nome de pessoa, dado de paciente ou dado de produção.

## Forma (o kit já aplica)

- 1920 px de largura, com "Ajustar à largura" no topo. Corpo de texto com 15 px ou mais, contraste AA.
- Uma cor, um significado, no card inteiro. Todo selo colorido também tem texto:

  | Tom | Significado |
  |---|---|
  | `ok` (verde) | certo, livre, entregue |
  | `no` (vermelho) | errado, recusado |
  | `warn` (amarelo) | atenção, pendente |
  | `info` (azul) | tela, o que a pessoa vê |
  | `dark` (escuro) | servidor, banco, a regra |
  | `out` (cinza) | contexto |

- Nada externo: nem fonte web, nem imagem remota, nem script de CDN. Imagem só embutida, e só quando um desenho não resolve.
- Limites: até 6 caixas por `flow`, até 6 princípios, 2 a 5 perguntas na árvore e até 13 seções. Passou disso, são dois cards.

## Conferir

```bash
python3 card_<assunto>.py card.html
node <pacote>/scripts/render_check.js card.html card.png
```

- `boards:1`, `overflowX:0` e `external:0`; o script sai com 1 se algo falhar.
- **Olhe o PNG.** Num card alto, corte em fatias de cerca de 1.800 px. Procure:
  - texto cortado ou sobreposto;
  - caixas desiguais sem motivo;
  - legenda longe do desenho;
  - título que contradiz o conteúdo ("duas etapas" com três passos desenhados);
  - cor fora do significado.
- **Teste do leitor:** responda as perguntas do passo 1 só com o PNG. Um chat novo, sem contexto, deve conseguir o mesmo.

## Publicar

1. **Dono.** O `entry_points` e o índice de patterns do manifest dão o pattern ou o domínio; a tabela "Mapa por assunto" do `.claude/CLAUDE.md` dá o atalho.
2. **Arquivo.** Grave em `docs/<pasta-do-assunto>/como-funciona-<assunto>.html`, em kebab-case e português, na pasta de docs que o pattern cita ou que o `docs/README.md` lista. Se o assunto tem uma doc canônica numa pasta grande, o card fica ao lado dela. Pasta nova só nasce com doc canônica ([destino e consolidação](destino-tecnico.md)).
3. **Dois ponteiros:**
   - **No `.context` dono:** `quadro_como_funciona: docs/<pasta>/como-funciona-<assunto>.html`, no topo do arquivo ou na seção do pattern que o card explica. Se o arquivo já tem uma chave de referências (`see_also`, `canonical_doc`, `docs:`), use a que existe.
   - **No README ou na doc canônica da pasta:** `Quadro visual: [como-funciona-<assunto>.html](como-funciona-<assunto>.html) (diagramas; o contrato é o pattern).`
4. **`docs/README.md`:** uma linha só quando o índice já lista a pasta.

Não ligue o card ao `.claude/CLAUDE.md` nem ao `manifest#entry_points`: quem chega pelo manifest cai no pattern, e o pattern aponta o card. Um assunto entregue em fatias pode reunir os cards num HTML só, com uma seção por fatia, quando são do mesmo dono e lidos em sequência.

## Montar o artifact "Como funciona do DietFlow"

Os cards também são lidos num artifact privado do claude.ai, "Como funciona do DietFlow" (https://claude.ai/artifact/AgnMDUTxYysy8hxMNU6Ta3). Ele tem abas por tema e um passo por card. **O repositório é a fonte e o artifact é um espelho:** ninguém edita o artifact à mão.

1. Depois de entrar em `dev` um card novo ou alterado, atualize o checkout e rode `python3 <pacote>/scripts/montar_quadros.py <checkout-do-app> como-funciona.html`. O script junta os cards prontos, sem desenhar nada.
2. Card novo entra num tema da lista `TEMAS` do script. Card fora da lista aparece em "Outros", para nada sumir em silêncio.
3. Republique no mesmo endereço do artifact. Nunca crie um artifact novo para isso.
4. Comentário de quem lê o artifact vira mudança no repositório (no dono e no card); depois monte e republique.

## Atualizar

O card é uma foto num SHA. Quando a regra mudar:

1. Mude primeiro o dono (pattern, README, código).
2. Gere o card de novo com o SHA novo, no mesmo caminho, para os ponteiros continuarem valendo. Depois do merge, monte e republique o artifact.
3. Sem o script de origem, recomece pelo exemplo. O HTML antigo serve de roteiro do conteúdo, nunca de fonte da verdade.

Se não der para regerar agora, não reescreva o conteúdo à mão. Ponha no topo do HTML um aviso "Mudou desde o quadro" com o que mudou e o contrato vigente, e deixe a data e o SHA do quadro visíveis. Se a regra deixou de existir, apague o card e os dois ponteiros na mesma entrega.

## Não faça

- Card de decisão aberta, ou proposta apresentada como se já valesse.
- Copiar o contrato inteiro para o card. O card tem o essencial e os casos; o resto fica no dono.
- Parágrafo onde cabe tabela, fluxo ou árvore. Texto corrido é o último recurso.
- Rodapé sem SHA nem arquivos conferidos, ou topo que mostra o SHA da exportação como se fosse o da conferência.
- Editar o kit para um card só. Primitivo que falta entra no kit de forma genérica e é testado com o exemplo.
- Card como página de ajuda do nutricionista: lá vale a [anatomia da página](pagina-de-ajuda.md).
