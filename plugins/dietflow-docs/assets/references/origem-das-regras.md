# De onde vêm as regras

## Ajuda do nutricionista e manual do Admin

**Diffs dos docs do DietFlow.** Amostra de oito grupos (Cálculo, Prescrição, Agenda, Planejamento, Cadastrados, Exames com Evolução e Resultados, Conta, manual Admin), da versão revisada em junho de 2026 (`9f22a90884`) até `dev` em 28/11/2026 (`5a333ee98b`): 24 perdas e 18 ganhos. Os ganhos são de conteúdo (9 de 18 são regra conferida contra o código); as perdas são de forma (20 de 24 são título, estrutura, ordem, voz, navegação ou duplicação). Detalhe e commits em `specs/168-reescrita-docs-usuario/research/DIFFS-DOCS.md` do repositório do app.

**Página única.** No par Início rápido + Guia completo, 22,2% das frases do primeiro se repetiam no segundo; numa página por tópico, a repetição interna caiu de 14,8% para 6,7%. A forma de página única por tópico é o D-542 vigente, espelhado em `docs/documentacao/README.md` e no dono do painel.

**Escrita EMBRAPII.** O diff do rascunho para a versão revisada da Prescrição e as revisões de veracidade de Antropometria, Cálculo, Dieta e Exames no `dietflow-pdi`: ver [EMBRAPII](embrapii.md).

**Mercado.**

- Diátaxis, how-to e explanation: https://diataxis.fr/how-to-guides/ e https://diataxis.fr/explanation/
- Google developer documentation style guide, procedures e headings: https://developers.google.com/style/procedures e https://developers.google.com/style/headings
- Microsoft Writing Style Guide: https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice
- Intercom, help articles: https://www.intercom.com/help/en/articles/56645-write-effective-help-articles
- Linear docs: https://linear.app/docs/creating-issues
- Notion help: https://www.notion.com/help/create-a-database
- Stripe docs: https://docs.stripe.com/invoicing/dashboard

## Documentação técnica

As receitas técnicas, a descoberta do módulo e o censo vêm das versões anteriores deste pacote. O fluxo de uma invocação, as regras de destino e nome e a consolidação de documentos vêm da prática de docs canônicas do app, conferida contra o `docs/README.md`, o manifest e o `CLAUDE.md` do DietFlow-app. Onde a prática antiga divergia do app (destino fora do repositório, spec em pasta de registro histórico), o app prevaleceu.

## Contratos do repositório do app

- `docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md`: o painel de ajuda, o axioma e as receitas de página.
- `docs/documentacao/README.md`: públicos, forma do texto (D-542), transporte do manual Admin.
- `src/components/docs/mdx-components.tsx`: o mapa MDX.
- `scripts/check-module-help-docs.ts`: o gate.
- `docs/README.md` e `.context/domains/manifest.yaml`: a árvore técnica e o mapa.
