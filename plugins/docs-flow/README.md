# Docs Flow

Plugin de documentação do DietFlow com uma porta de entrada e três públicos. A skill `docs-flow` lê o pedido e encaminha: `dev-docs` para a documentação técnica canônica no repositório do app (`docs/`, READMEs de owner, `.context` em YAML), `user-docs` para a ajuda do nutricionista (`content/docs`, a página que o "?" de cada tela abre no painel de ajuda) e `admin-docs` para o manual do Admin (`content/admin-docs`, `/admin-manual`). As skills investigam o módulo pelo código antes de escrever e ensinam a forma por receitas próprias; o checkout do app dá os fatos e manda quando divergir.

## Conteúdo

| Caminho | Para quê |
|---|---|
| `skills/docs-flow/` | Porta de entrada: decide o público e divide pedido misto sem misturar destinos |
| `skills/dev-docs/` | Doc técnica canônica em uma invocação: escopo, pesquisa, destino, escrita, consolidação, autorrevisão |
| `skills/user-docs/` | Ajuda do nutricionista, uma página por tópico (D-542), layout fumadocs, revisão com o medidor |
| `skills/admin-docs/` | Manual do Admin na mesma anatomia, com régua da operação, destino protegido e endereços |
| `skills/visual-card/` | Só sob demanda: visual card "Como funciona", HTML autocontido com diagramas, conferido num SHA e publicado ao lado do dono em `docs/` |
| `assets/references/axioma.md` | O axioma da página e do painel de ajuda |
| `assets/playbooks/` | Descoberta do módulo, censo e impacto, receitas técnicas, destino e consolidação, diagramas, anatomia e voz da página, layout fumadocs, revisão, ajuda contextual, manual Admin |
| `assets/references/` | Mapa de fontes do checkout, escrita EMBRAPII, origem das regras |
| `assets/playbooks/visual-card.md`, `assets/references/didatica-visual.md` | Ordem das seções, forma, publicação e atualização do card; os princípios de didática por trás de cada seção |
| `scripts/visual_card.py`, `scripts/render_check.js`, `scripts/exemplo_visual_card.py` | Kit do card (Python 3, sem dependência), conferência no Chromium (Playwright: altura, vazamento, requisição externa) e um card resolvido |
| `scripts/montar_quadros.py` | Junta os cards publicados no app numa página com abas por tema e um passo por card, para o artifact "Como funciona do DietFlow" |
| `scripts/medir_docs.py` | Mede páginas MDX contra as regras objetivas (só lê; Python 3, sem dependências) |

Medição, da raiz do checkout do DietFlow: `python3 -I <pacote>/scripts/medir_docs.py content/docs content/admin-docs --resumo` (no Claude Code, `<pacote>` é `${CLAUDE_PLUGIN_ROOT}`).

## Instalar

```text
/plugin install docs-flow --marketplace nmarcofernandess/docs-flow
```

O [README do repositório](https://github.com/nmarcofernandess/docs-flow#readme) contém os procedimentos de Claude Code, Codex e Cursor, atualização e recuperação. Preserve o pacote inteiro: as skills carregam assets e o script por caminhos relativos. O plugin não contém runtime, servidor MCP ou credenciais de acesso ao DietFlow.
