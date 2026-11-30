# Docs Flow

Plugin público de documentação do DietFlow para Codex, Claude Code e Cursor. Uma porta de entrada, `docs-flow`, lê o pedido, decide o público e encaminha para a skill dele; pedido misto é dividido por público, reaproveitando a leitura sem misturar destinos. Não há servidor MCP, conexão ao banco ou código de execução do aplicativo.

| Skill | Público | Destino no app | Exemplo de pedido |
|---|---|---|---|
| docs-flow | Qualquer | Encaminha | Documente a mudança da Prescrição para quem precisar |
| dev-docs | Desenvolvimento | `docs/<tema>/`, README do owner, `.context/*.yaml` | Consolide as três docs de migration numa canônica |
| user-docs | Nutricionista | `content/docs` (site e painel de ajuda) | Atualize a página de ajuda do Cálculo depois desta mudança |
| admin-docs | Operador do Admin | `content/admin-docs` (`/admin-manual`) | Escreva o capítulo de Pagamentos do manual |
| visual-card | Quem quer lembrar a ideia de uma regra já decidida | Uma prancha no canvas de quadros, ao lado das outras (não vai para `docs/`) | Faça o quadro de conceito da identidade de nome |

`dev-docs` escreve a doc canônica no repositório do app, nunca em repositório pessoal ou pasta ignorada, e segue o `docs/README.md`, o manifest e o `CLAUDE.md` do checkout. `user-docs` e `admin-docs` aplicam a forma vigente: cada tópico é uma página só, com título que nomeia o assunto, sem par Início rápido + Guia completo; página que sai redireciona; capítulo sem conteúdo não aparece na navegação. As duas usam o layout fumadocs que o app registra e o medidor `scripts/medir_docs.py`.

## Instalação

O plugin publicado é o `main`.

### Codex

```sh
codex plugin marketplace add nmarcofernandess/docs-flow
codex plugin add docs-flow@docs-flow
codex plugin list --marketplace docs-flow --json
```

Inicie uma sessão nova para conferir a descoberta das cinco skills. A `visual-card` só roda quando o pedido a nomeia; a porta `docs-flow` não encaminha para ela. Quem tinha o plugin pelo nome anterior, `dietflow-docs`, remove essa instalação e o marketplace antigo e instala `docs-flow@docs-flow`; o GitHub redireciona o endereço antigo do repositório, mas o identificador do plugin mudou. Ao migrar de uma skill global com nome parecido (por exemplo, uma `dietflow-docs` antiga de doc técnica, hoje substituída por `dev-docs`), selecione explicitamente a entrada do plugin e só desative a antiga depois de conferir a candidata.

### Claude Code

```text
/plugin marketplace add nmarcofernandess/docs-flow
/plugin install docs-flow@docs-flow
```

Para atualizar uma instalação existente, no shell:

```sh
claude plugin marketplace update docs-flow
claude plugin update docs-flow@docs-flow
```

Reinicie a sessão para aplicar. A distribuição usa o marketplace Claude na raiz e o manifest do pacote. Confira a versão instalada pelo host; cadastro de uma origem Git não prova qual versão está em uso.

### Cursor

Em Customize, escolha **From GitHub Repository**, informe `https://github.com/nmarcofernandess/docs-flow` e instale Docs Flow. O repo contém `.cursor-plugin/marketplace.json` e o pacote contém `.cursor-plugin/plugin.json`, no mesmo layout do Superflow. Confira descoberta e versão no host; não há teste de execução Cursor implícito na existência desses arquivos.

### Outros hosts

As skills estão em `plugins/docs-flow/skills`; os assets relativos também precisam acompanhar a instalação. Um manifest portátil Agent Plugins 1.0 está em `plugins/docs-flow/plugin.json`. Não copie apenas SKILL.md: cada skill usa `../../assets/` e o medidor fica em `../../scripts/`. Compatibilidade efetiva depende do formato suportado pelo host.

## Receitas e autoridade

- [Axioma](plugins/docs-flow/assets/references/axioma.md): a página é a tela explicada a quem está nela; o painel de ajuda é os docs abertos por cima da tela.
- [Descoberta do módulo](plugins/docs-flow/assets/playbooks/descoberta-do-modulo.md) e [censo e impacto](plugins/docs-flow/assets/playbooks/censo-e-impacto.md): investigação pelo código e seleção das páginas afetadas, para os três públicos.
- [Receitas técnicas](plugins/docs-flow/assets/playbooks/documentacao-tecnica.md) e [destino e consolidação](plugins/docs-flow/assets/playbooks/destino-tecnico.md): forma, destino, nomes e absorção de documentos na doc técnica.
- [Diagramas](plugins/docs-flow/assets/playbooks/diagramas-mermaid.md): Mermaid para diagrama novo, PlantUML onde a doc já o usa, com validação.
- [Anatomia e voz](plugins/docs-flow/assets/playbooks/pagina-de-ajuda.md), [layout fumadocs](plugins/docs-flow/assets/playbooks/layout-fumadocs.md) e [revisão](plugins/docs-flow/assets/playbooks/revisao-docs.md): a página de ajuda e do manual, com exemplos bons e ruins tirados das versões reais.
- [Ajuda contextual](plugins/docs-flow/assets/playbooks/ajuda-contextual.md) e [manual do Admin](plugins/docs-flow/assets/playbooks/manual-admin.md): o "?" e o painel; destino protegido, régua da operação e endereços do manual.
- [Quadro de conceito](plugins/docs-flow/assets/playbooks/quadro-de-conceito.md) e [didática do quadro](plugins/docs-flow/assets/references/didatica-visual.md): uma tela com a ideia de um assunto (regra, porquê, três passos desenhados, certo e errado, alcance), com o kit `scripts/concept_board.py`, a conferência `scripts/render_check.js` e um exemplo resolvido.
- [Mapa de fontes](plugins/docs-flow/assets/references/fontes-dietflow.md), [EMBRAPII](plugins/docs-flow/assets/references/embrapii.md) e [origem das regras](plugins/docs-flow/assets/references/origem-das-regras.md).

Os contratos do checkout prevalecem sobre o pacote: o dono do painel (`docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md`), `docs/documentacao/README.md`, o gate `check:module-help-docs` e os decretos registrados. Admin só publica em destino protegido comprovado; sem ele, produz rascunho fora de coleções compiladas. Autoria não implementa guard, rota, painel ou gate por consequência. O medidor é heurística: `FALHA` é regra objetiva, `AVISO` pede leitura.

## Atualização e recuperação

O host puxa o `main` de novo: `/plugin marketplace update docs-flow` no Claude Code; atualizar o marketplace no Codex.

Para substituir skills antigas, mantenha backup fora dos diretórios de descoberta, com inventário dos caminhos de origem. Depois da conferência da candidata, desative somente as substituídas. Em rollback, retire o plugin candidato antes de restaurar uma skill global homônima e confira a descoberta em sessão nova.

## Manutenção e distribuição

Versão atual 0.4.0. Os três catálogos e quatro manifests do pacote devem manter identidade/versão coerentes. Preserve links relativos e empacote assets e `scripts/` com as skills. Publicar é fazer merge no `main`. Source público e release não comprovam instalação, execução em cada host ou qualidade de todas as docs do consumidor. Resultados efetivamente observados ficam em [Verificação](VERIFICATION.md).

## Licença

MIT. Exemplos são fictícios. Não adicionar ao repo credenciais, dados pessoais, dumps ou arquivos internos sem recorte e autorização.

## Referências de formato

[Plugins Cursor](https://cursor.com/docs/plugins) e [Agent Skills Cursor](https://cursor.com/docs/skills) descrevem a importação GitHub; o formato Claude foi conferido pelo validador nativo. Catálogos e overlays seguem a organização do repositório Superflow de nmarcofernandess. Publicar este repo não equivale a cadastrar o plugin nos diretórios públicos dos fornecedores.
