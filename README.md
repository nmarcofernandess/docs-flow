# DietFlow Docs

Plugin público de documentação do DietFlow para Codex, Claude Code e Cursor. Uma porta de entrada, `dietflow-docs`, lê o pedido, decide o público e encaminha para a skill dele; pedido misto é dividido por público, reaproveitando a leitura sem misturar destinos. Não há servidor MCP, conexão ao banco ou código de execução do aplicativo.

| Skill | Público | Destino no app | Exemplo de pedido |
|---|---|---|---|
| dietflow-docs | Qualquer | Encaminha | Documente a mudança da Prescrição para quem precisar |
| dev-docs | Desenvolvimento | `docs/<tema>/`, README do owner, `.context/*.yaml` | Consolide as três docs de migration numa canônica |
| user-docs | Nutricionista | `content/docs` (site e painel de ajuda) | Atualize a página de ajuda do Cálculo depois desta mudança |
| admin-docs | Operador do Admin | `content/admin-docs` (`/admin-manual`) | Escreva o capítulo de Pagamentos do manual |

`dev-docs` escreve a doc canônica no repositório do app, nunca em repositório pessoal ou pasta ignorada, e segue o `docs/README.md`, o manifest e o `CLAUDE.md` do checkout. `user-docs` e `admin-docs` aplicam a forma vigente: cada tópico é uma página só, com título que nomeia o assunto, sem par Início rápido + Guia completo; página que sai redireciona; capítulo sem conteúdo não aparece na navegação. As duas usam o layout fumadocs que o app registra e o medidor `scripts/medir_docs.py`.

## Instalação

A instalação acompanha o `main`: a versão publicada é a do `main` (hoje 0.2.0). Não há tag para escolher.

### Codex

```sh
codex plugin marketplace add nmarcofernandess/dietflow-docs
codex plugin add dietflow-docs@dietflow-docs
codex plugin list --marketplace dietflow-docs --json
```

Inicie uma sessão nova para conferir a descoberta das quatro skills. Ao migrar de uma skill global com o mesmo nome (por exemplo, uma `dietflow-docs` antiga de doc técnica, hoje substituída por `dev-docs`), selecione explicitamente a entrada do plugin e só desative a antiga depois de conferir a candidata.

### Claude Code

```text
/plugin marketplace add nmarcofernandess/dietflow-docs
/plugin install dietflow-docs@dietflow-docs
```

Para atualizar uma instalação existente, no shell:

```sh
claude plugin marketplace update dietflow-docs
claude plugin update dietflow-docs@dietflow-docs
```

Reinicie a sessão para aplicar. A distribuição usa o marketplace Claude na raiz e o manifest do pacote. Confira a versão instalada pelo host; cadastro de uma origem Git não prova qual versão está em uso.

### Cursor

Em Customize, escolha **From GitHub Repository**, informe `https://github.com/nmarcofernandess/dietflow-docs` e instale DietFlow Docs. O repo contém `.cursor-plugin/marketplace.json` e o pacote contém `.cursor-plugin/plugin.json`, no mesmo layout do Superflow. Confira descoberta e versão no host; não há teste de execução Cursor implícito na existência desses arquivos.

### Outros hosts

As skills estão em `plugins/dietflow-docs/skills`; os assets relativos também precisam acompanhar a instalação. Um manifest portátil Agent Plugins 1.0 está em `plugins/dietflow-docs/plugin.json`. Não copie apenas SKILL.md: cada skill usa `../../assets/` e o medidor fica em `../../scripts/`. Compatibilidade efetiva depende do formato suportado pelo host.

## Receitas e autoridade

- [Axioma](plugins/dietflow-docs/assets/references/axioma.md): a página é a tela explicada a quem está nela; o painel de ajuda é os docs abertos por cima da tela.
- [Descoberta do módulo](plugins/dietflow-docs/assets/playbooks/descoberta-do-modulo.md) e [censo e impacto](plugins/dietflow-docs/assets/playbooks/censo-e-impacto.md): investigação pelo código e seleção das páginas afetadas, para os três públicos.
- [Receitas técnicas](plugins/dietflow-docs/assets/playbooks/documentacao-tecnica.md) e [destino e consolidação](plugins/dietflow-docs/assets/playbooks/destino-tecnico.md): forma, destino, nomes e absorção de documentos na doc técnica.
- [Diagramas](plugins/dietflow-docs/assets/playbooks/diagramas-mermaid.md): Mermaid para diagrama novo, PlantUML onde a doc já o usa, com validação.
- [Anatomia e voz](plugins/dietflow-docs/assets/playbooks/pagina-de-ajuda.md), [layout fumadocs](plugins/dietflow-docs/assets/playbooks/layout-fumadocs.md) e [revisão](plugins/dietflow-docs/assets/playbooks/revisao-docs.md): a página de ajuda e do manual, com exemplos bons e ruins tirados das versões reais.
- [Ajuda contextual](plugins/dietflow-docs/assets/playbooks/ajuda-contextual.md) e [manual do Admin](plugins/dietflow-docs/assets/playbooks/manual-admin.md): o "?" e o painel; destino protegido, régua da operação e endereços do manual.
- [Mapa de fontes](plugins/dietflow-docs/assets/references/fontes-dietflow.md), [EMBRAPII](plugins/dietflow-docs/assets/references/embrapii.md) e [origem das regras](plugins/dietflow-docs/assets/references/origem-das-regras.md).

Os contratos do checkout prevalecem sobre o pacote: o dono do painel (`docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md`), `docs/documentacao/README.md`, o gate `check:module-help-docs` e os decretos registrados. Admin só publica em destino protegido comprovado; sem ele, produz rascunho fora de coleções compiladas. Autoria não implementa guard, rota, painel ou gate por consequência. O medidor é heurística: `FALHA` é regra objetiva, `AVISO` pede leitura.

## Atualização e recuperação

Atualizar é buscar o `main` de novo: no Claude Code, `/plugin marketplace update dietflow-docs`; no Codex, atualize o marketplace `dietflow-docs` e reinstale `dietflow-docs@dietflow-docs`. Quem cadastrou antes com `--ref v0.1.x` remove o cadastro e cadastra de novo sem `--ref`. Preserve outros plugins.

Para substituir skills antigas, mantenha backup fora dos diretórios de descoberta, com inventário dos caminhos de origem. Depois da conferência da candidata, desative somente as substituídas. Em rollback, retire o plugin candidato antes de restaurar uma skill global homônima e confira a descoberta em sessão nova.

## Manutenção e distribuição

Versão atual 0.2.0. Os três catálogos e quatro manifests do pacote devem manter identidade/versão coerentes. Preserve links relativos e empacote assets e `scripts/` com as skills. Publicar é enviar ao `main` depois de conferir o conteúdo e subir a versão nos manifests; tag não faz parte do fluxo. Source público e release não comprovam instalação, execução em cada host ou qualidade de todas as docs do consumidor. Resultados efetivamente observados ficam em [Verificação](VERIFICATION.md).

## Licença

MIT. Exemplos são fictícios. Não adicionar ao repo credenciais, dados pessoais, dumps ou arquivos internos sem recorte e autorização.

## Referências de formato

[Plugins Cursor](https://cursor.com/docs/plugins) e [Agent Skills Cursor](https://cursor.com/docs/skills) descrevem a importação GitHub; o formato Claude foi conferido pelo validador nativo. Catálogos e overlays seguem a organização do repositório Superflow de nmarcofernandess. Publicar este repo não equivale a cadastrar o plugin nos diretórios públicos dos fornecedores.
