# Verificação da distribuição

Registro por versão do que foi efetivamente conferido. As seções mais antigas descrevem as releases anteriores e não são refeitas a cada versão.

## 0.1.1

### Fonte e pacote

- Identidade/versão coerentes nos três catálogos e quatro manifests do pacote.
- Três skills com nome/frontmatter correspondentes ao diretório; assets e links relativos resolvidos.
- Blocos Markdown conferidos; nenhum path absoluto do Mac ou credencial no conteúdo distribuído.
- `claude plugin validate` aprovou marketplace e pacote. A verificação adicional de directory submission aponta ausência de ícone; o repo não foi submetido a diretório público de fornecedor.
- Sete exemplos Mermaid renderizados sem erro com Mermaid CLI 11.12.0 e Chrome local; as sete imagens foram abertas para inspeção. Fluxo, camadas, mapa, ER, sequence, state e requisitos apresentaram conteúdo sem corte no recorte inspecionado. Isso não prova renderização no MDX/drawer.

### Limites

O formato Cursor acompanha marketplace/manifest oficiais e o layout Superflow. Não houve execução no Cursor, que não está disponível como CLI neste host. Validação Claude de manifest não é exercício de suas skills em uma sessão Claude. Instalação/discovery Codex e migração são observações locais registradas nas notas da release; não presumir que outras máquinas já instalaram o plugin.

Uma passagem editorial seguindo as instruções é distinta de comprovar um comportamento determinístico em todos os modelos e hosts. Nenhuma stack do DietFlow, banco, alteração de dados reais ou suporte Mermaid/admin de produto faz parte desta verificação.

Patch 0.1.1: link de README externo ao pacote substituído pela URL pública; referências relativas também conferidas no ZIP isolado.

## Atualização 0.1.2 — descoberta do módulo

A receita compartilhada foi confrontada por leitura com o fluxo legado doc-module/doc-explorer e com as entradas e limites das três skills atuais. As rotas de descoberta incluem casos sem docs/delta e reaproveitamento de investigação compatível. Escrita por público preserva destinos, fonte única do quick e segregação administrativa. Não houve geração de documentação de produto nem exercício independente em sessão nova nesta atualização.

As três skills passaram no quick_validate do skill-creator (PyYAML vendorizado já instalado no Superflow, sem nova instalação). Os 30 links relativos do repo foram resolvidos e os sete manifests/catálogos concordam em 0.1.2. O validador nativo Claude aprovou marketplace e pacote; permanece o aviso de ícone de directory submission, fora desta atualização.

A seção de como/por quê foi elaborada após leitura das skills Pstack how/why v0.9.133, templates de exploração/explicação e guia de evidência. A receita incorpora os padrões com redação própria e referências de elaboração, sem depender desses arquivos ou adotar sua orquestração. A revisão por leitura distinguiu mecanismo, motivo histórico e orientação prática por público; não houve exercício de investigação histórica nem execução das skills Pstack.

A release v0.1.2 foi publicada a partir do commit 71ea334609f6f7faec33414ed6a617a4bda766db com ZIP, source.tar.gz e SHA256SUMS. O ZIP baixado da release conferiu com o checksum publicado. Os 22 links relativos do pacote isolado foram resolvidos. A instalação Codex local foi substituída pelo CLI suportado, mantendo o marketplace e avançando sua tag para v0.1.2; os 15 arquivos do cache coincidiram byte a byte com o ZIP da release. O plugin existente na conta pessoal foi atualizado para 0.1.2, preservando identidade, escopo privado, apresentação e prompts. Os 15 arquivos salvos foram lidos de volta e conferidos (JSON por equivalência estrutural, Markdown por conteúdo exato). Isso verifica distribuição e conteúdo recebido; não comprova execução editorial em sessão nova nem atualização automática da conta pelo Git.

## Atualização 0.2.0 — porta única e três públicos

**Fonte e pacote.** Quatro skills (`dietflow-docs`, `dev-docs`, `user-docs`, `admin-docs`) com `name` igual ao diretório e frontmatter válido. Os três catálogos e os quatro manifests concordam em 0.2.0. Os 46 links relativos do repositório resolvem; blocos de código balanceados; nenhum caminho absoluto de máquina, referência a repositório pessoal, ref de banco ou e-mail no conteúdo distribuído. `claude plugin validate` (Claude Code 2.1.332) aprovou o marketplace na raiz, o pacote e o diretório de skills; permanece o aviso de ícone para submissão a diretório, fora desta versão.

**Conferência contra o app.** As regras de destino técnico, forma da página, layout e painel foram conferidas por leitura contra `origin/dev` do DietFlow-app em 28/11/2026 (`e94cc1fd1f`): `.claude/CLAUDE.md`, `docs/README.md`, `.context/domains/manifest.yaml`, `docs/documentacao/README.md`, `docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md`, `src/components/docs/mdx-components.tsx`, `src/lib/docs/redirects.ts`, `src/lib/docs/shared.ts`, `scripts/check-module-help-docs.ts`, a rota `/admin-manual` e a spec 168. Constatado nessa leitura: `content/docs` já está em página única com os `guia-completo` em `DOCS_REDIRECTS`; o manual Admin ainda tem pares e oito capítulos "Em preparação."; `/admin-manual` não tem redirect próprio; o gate confere que o link abre página, não que a âncora existe. Os exemplos de revisão EMBRAPII vêm do histórico do `dietflow-pdi` (leitura, sem edição).

**Medidor.** `scripts/medir_docs.py` rodou sobre `content/` exportado de `origin/dev`: 66 páginas, 45 com `FALHA` (38 de `content/docs` com 18; 28 de `content/admin-docs` com 27), incluindo 9 `PAGINA_DE_FUNCAO` e 8 `SEM_CONTEUDO` no manual. Uma página fictícia escrita pela anatomia passou sem achado; sem argumentos o script sai com 2 e imprime o uso. É medição heurística, não certificado do texto.

**Limites.** Não houve exercício das skills em sessão nova, instalação Codex (CLI ausente neste host) nem execução no Cursor. Nenhuma página do app foi reescrita nem o gate do app foi rodado nesta versão.

## Atualização 0.5.0 — quadro de conceito e auditoria de cobertura

**Fonte e pacote.** Continuam cinco skills; a `visual-card` mantém o nome e passa a fazer o quadro de conceito de uma tela. A porta `docs-flow` não mudou. Os três catálogos e os quatro manifests concordam em 0.5.0, e `claude plugin validate` aprovou o marketplace na raiz e o pacote. Os links relativos novos resolvem; os dois links que não resolvem em `layout-fumadocs.md` são caminhos do app citados como exemplo e já existiam. A busca não acha mais `visual_card.py`, `exemplo_visual_card.py`, `montar_quadros.py` nem a receita antiga fora do histórico.

**Kit.** `scripts/exemplo_quadro_conceito.py` gerou o quadro de identidade de nome. O `render_check.js` (Playwright Chromium) devolveu `boards:1`, `height:1350`, `overflowX:0` e `external:0`, e o PNG foi aberto: reproduz o quadro aprovado no canvas do DietFlow em 30/11/2026. A prancha `.dc.html` sai com a altura medida.

## Atualização 0.4.0 — visual card sob demanda

**Fonte e pacote.** São cinco skills. A nova `visual-card` tem `name` igual ao diretório e só roda quando o pedido a nomeia; a porta `docs-flow` não foi alterada. Os três catálogos e os quatro manifests concordam em 0.4.0. `claude plugin validate` aprovou o marketplace na raiz e o pacote. Os links relativos novos resolvem. Não há caminho absoluto de máquina, ref de banco ou e-mail no conteúdo novo.

**Kit.** `scripts/exemplo_visual_card.py` gerou o card de exemplo. `scripts/render_check.js` (Playwright Chromium) devolveu `boards:1`, `overflowX:0` e `external:0`, e o PNG foi aberto para inspeção. O formato de destino e a chave `quadro_como_funciona` são os dos quadros publicados no DietFlow-app em 30/11/2026: `docs/identidade-de-nome/` e os `docs/**/como-funciona-*.html`, conferidos em `origin/dev` `b49fdcb689`.

**Limites.** Não houve exercício da skill em sessão nova, instalação Codex nem execução no Cursor.

## Atualização 0.4.1 — montagem do artifact

`scripts/montar_quadros.py` rodou sobre o DietFlow-app em `b5ea985a31` e montou 15 cards em 4 temas, com 1,5 MB. No Chromium, a 1440 e a 400 px de largura, o início, um card de tema e o quinto card da identidade de nome deram 0 rolagem lateral e 0 erro de script, e as capturas foram abertas para inspeção. A página foi publicada como artifact privado. `claude plugin validate` aprovou o marketplace e o pacote em 0.4.1.
