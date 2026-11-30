# Ligar ou diagnosticar a ajuda contextual

O "?" de uma tela abre um painel que mostra a página dos docs por cima da tela (a rota embutida `/ajuda/<caminho>`, a mesma página de `/docs` sem nav e sidebar). O dono do contrato é `docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md` no checkout; leia-o antes de mexer. Escrever a página não autoriza alterar painel, embed, middleware ou gate; quando o pedido incluir isso, siga o método do app.

## Ligar a ajuda de uma tela

Nesta ordem, o gate trabalha a seu favor:

1. **Página.** `content/docs/<seção>/<assunto>/index.mdx`, com a pasta no `pages` do `meta.json` da mãe. O título nomeia o assunto.
2. **Caminho.** O tópico em `HELP_TOPICS` (`src/lib/docs/help-topics.ts`), só `{ path }`; o caminho no fim de `HELP_PATHS_EVER_KEPT` (`src/lib/docs/redirects.ts`).
3. **Tela.** No editor, `helpTopic` na config do módulo, da aba, do standalone ou do favorito. Fora do editor, a entrada em `HELP_SCREENS` (`src/lib/docs/help-screens.ts`) e `helpScreen="<id>"` em quem monta a tela. Casca compartilhada só repassa. Tela desligada por decreto só liga com decisão nova.

Rode `npm run check:module-help-docs`; cada erro diz o que fazer e em qual arquivo.

A tela guarda só um caminho. Título, rótulo e botão do painel não existem no app: o painel deriva tudo da página. Não crie cópia da página em TypeScript, wrapper do painel, conteúdo no corpo do drawer ou fonte paralela.

Exemplo fictício: uma tela de Propostas ganha ajuda. A página `content/docs/gestao/propostas/index.mdx` nasce com título "Propostas", o tópico `propostas: { path: 'gestao/propostas' }` entra no registro e no fim dos caminhos guardados, e a tela passa o tópico pela config. O "?" abre a página inteira; um link `/docs/...` dentro dela navega no painel e o voltar retorna. Isso não declara que Propostas existe no DietFlow.

## Diagnosticar

Identifique ambiente, checkout e caminho antes de editar. Separe as causas:

| Sinal | Onde olhar |
|---|---|
| Estado vazio "página não encontrada" | O caminho do tópico abre página? Saiu sem redirect? (`DOCS_REDIRECTS`, gate) |
| Página abre no site e não no painel | Erro de render do MDX (componente não registrado) ou falha de carregamento do embed |
| Painel avisa indisponível | Sessão, bloqueio ou plano: o middleware responde 401/403 e o painel oferece abrir em `/docs` |
| Link sai do painel | Link escrito como rota do app ou externo; link de docs se escreve `/docs/...` |

Leia o ponto que falhou e o consumidor real. O gate estrutural não prova conteúdo, navegação inteira ou aparência; a aparência exige abrir pelo "?" em desktop e celular. Não crie telemetria, harness ou fallback novo por rotina.

O manual do Admin não é ajuda de tela: o painel mostra só `content/docs`. O botão que leva a um capítulo do manual navega a aba para o endereço de `ADMIN_MANUAL_PAGES` (`src/lib/docs/shared.ts`).
