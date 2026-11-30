# Changelog

## 0.3.0 — 2026-11-30

- O plugin passa a se chamar Docs Flow: repositório `nmarcofernandess/docs-flow`, marketplace e plugin `docs-flow@docs-flow`, pacote em `plugins/docs-flow` e porta de entrada na skill `docs-flow`. As skills `dev-docs`, `user-docs` e `admin-docs` e o conteúdo não mudam. Instalações de `dietflow-docs` precisam ser refeitas com o nome novo.

## 0.2.0 — 2026-11-28

- `dietflow-docs` passa a ser a porta única: lê o pedido, decide o público e encaminha para Dev Docs, User Docs ou Admin Docs; pedido misto é dividido por público sem misturar destinos.
- Nova `dev-docs`, que substitui a antiga entrada técnica: doc canônica no repositório do app (`docs/<tema>/`, README do owner, `.context` em YAML), fluxo de uma invocação, destino e nomes conferidos no app, consolidação com reapontamento e busca zero, e diagramas Mermaid ou PlantUML com validação. Spec fica em `specs/` do app; nada vai para repositório pessoal ou pasta ignorada.
- `user-docs` reescrita: cada tópico de ajuda é uma página só (D-542), com título que nomeia o assunto; sem par Início rápido + Guia completo; Guias só para tarefas que atravessam módulos; página que sai redireciona. O painel de ajuda é tratado como os docs abertos por cima da tela.
- Novas receitas: axioma, anatomia e voz com exemplos bons e ruins das versões reais, layout fumadocs registrado no app (componentes, links, `meta.json`, `HELP_TOPICS`, `HELP_PATHS_EVER_KEPT`, `DOCS_REDIRECTS`), revisão com checklist e diff classificado, ajuda contextual do painel embutido.
- Medidor `scripts/medir_docs.py` no pacote: acusa página de função (`guia-completo.mdx`), página sem conteúdo publicada e âncora entre páginas (aviso), além das regras de título, abertura, seção, voz e componentes.
- `admin-docs` na mesma anatomia e layout, com régua da operação, destino protegido do manual, endereços sem redirect próprio e capítulos "Em preparação" fora da navegação.
- Referência EMBRAPII ampliada com as revisões de veracidade de Antropometria, Cálculo, Dieta e Exames.
- Retira a receita MDX de quick/guia, substituída pela anatomia de página única.

## 0.1.2 — 2026-11-08

- Acrescenta receita compartilhada para descobrir o funcionamento de um módulo no código e transformar os achados em documentação técnica, de usuário ou de admin.
- Incorpora padrões de how/why do Pstack: percurso concreto, responsabilidades e fronteiras, investigação proporcional de razões e separação entre evidência, inferência e desconhecido.
- Conecta descoberta às três skills e ao censo/impacto, inclusive sem docs anteriores ou delta Git.
- Reaproveita os objetivos do antigo doc-explorer sem paths legados, dependência de agente registrado ou pressuposto de que cada action equivale a um comando disponível ao usuário.

## 0.1.1 — 2026-11-08

- Corrige link do README para funcionar também no pacote isolado e no cache instalado.
- Preserva o comportamento das três skills e das receitas.

## 0.1.0 — 2026-11-08

- Três entradas para desenvolvimento, usuário e admin.
- Receitas próprias de documentação técnica, MDX, censo/impacto, ajuda contextual e Mermaid.
- Distribuição por marketplaces Codex, Claude Code e Cursor; manifest portátil.
- Admin com destino de rascunho quando faltar publicação protegida; limites de renderização e evidência explícitos.
