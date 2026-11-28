# Encontrar a verdade no checkout consumidor

O plugin contém a receita editorial; o projeto contém seus contratos e comportamento. Resolva os caminhos abaixo no checkout do DietFlow em que está trabalhando. Não os resolva contra o diretório instalado do plugin. Leia AGENTS.md antes de editar. Use docs/README.md e .context/domains/manifest.yaml para localizar o owner pertinente e siga só as dependências que mudam a resposta.

| Pergunta | Entradas relativas ao checkout |
|---|---|
| Doc técnica e localização de owners | docs/README.md, .context/domains/manifest.yaml e README do módulo/lib |
| Organização de docs por público e forma do texto (D-542) | docs/documentacao/README.md |
| Coleções compiladas e geração | source.config.ts, package.json, src/lib/docs/source.ts |
| Site, navegação e componentes MDX | src/app/(docs)/, content/docs/meta.json, metas ancestrais, src/components/docs/ |
| Painel de ajuda (o "?" e o embed) | docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md, src/lib/docs/README.md, src/components/features/module-help/ |
| Tópicos, telas com "?" e endereços guardados | src/lib/docs/help-topics.ts, help-screens.ts, redirects.ts; `helpTopic` em src/lib/constants/modules-config.ts |
| Estrutura executável da ajuda | scripts/check-module-help-docs.ts (`npm run check:module-help-docs`) |
| Manual Admin e permissões | src/lib/docs/admin-source.server.ts, src/lib/admin/admin-actor.server.ts, ADMIN_MANUAL_PAGES em src/lib/docs/shared.ts; src/lib/auth/, src/lib/policy/README.md e owner da operação, sem confundir leitura com escrita |
| SPEC/PLAN e entrega | specs/<NNN>-<slug>/ no método do app (.claude/CLAUDE.md §0); nunca pasta ignorada ou repositório externo |
| Publicação e integração | Instruções e owners CI atuais do consumidor; não embutir uma receita paralela de push/deploy |

Para MDX, conferir coleção, loader, navegação, links, gramática e autorização reais. O painel de ajuda renderiza a mesma página do site, com o mesmo mapa MDX; o manual Admin usa a mesma composição com transporte próprio. Ler a configuração efetiva antes de afirmar que admin tem destino protegido ou Mermaid renderiza. Censo histórico, nome de pasta, sidebar oculta e dependência instalada não demonstram essas capacidades.

Os paths são entradas de descoberta, não garantia de presença eterna. Se uma referência faltar, procure o owner pelo índice/manifest do projeto e siga seus consumidores pertinentes. Registre a divergência e corrija este mapa quando a manutenção do pacote estiver no pedido. Não recrie um componente nem escolha destino de publicação inseguro por fallback silencioso. Pare a leitura quando souber contrato, consumidores e verificação da mudança.

O repositório do plugin é público. Inclua somente receitas e exemplos fictícios, sem dados pessoais, credenciais, configuração privada, dumps ou arquivos internos copiados por rotina. Artefatos técnicos do consumidor conservam seus próprios destinos e regras de acesso.
