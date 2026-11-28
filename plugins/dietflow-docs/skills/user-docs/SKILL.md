---
name: user-docs
description: "Escreve, reescreve, atualiza e revisa a ajuda do nutricionista no DietFlow: as páginas fumadocs de content/docs, inclusive a que o \"?\" de cada tela abre no painel de ajuda. Cada tópico é uma página só, com título que nomeia o assunto. Use quando uma tela mudou, quando uma página precisa ser criada, movida ou tirada, ou para medir e revisar páginas antes de integrar. Não serve para docs/ do app (dev-docs) nem para o manual do Admin (admin-docs)."
---

# Ajuda do nutricionista

O leitor é o nutricionista no meio do atendimento. Ele abre o "?" e precisa saber em segundos se está no lugar certo e o que fazer. Não pergunte pelo público.

Leia antes o [axioma](../../assets/references/axioma.md). Ele resume as duas regras de que todas as outras decorrem: a página é a tela explicada a quem está nela, e o painel de ajuda é os docs abertos por cima da tela.

## A forma vigente

Cada tópico de ajuda é **uma página só** (`index.mdx` da pasta do tópico): o título nomeia o assunto, a abertura conta como a tela funciona, as seções cobrem as tarefas e as regras com o porquê, e cada fato mora num lugar. A seção Guias (`content/docs/guias/`) só traz tarefas que atravessam módulos; a Referência guarda fatos de consulta de mais de um módulo, sem passo a passo. Não existe par de páginas, nem "Início rápido", nem "Guia completo". Página que sai redireciona.

Essa forma é decreto (D-542) e está espelhada no app em `docs/documentacao/README.md` e no dono do painel, `docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md`. Mudar a forma é decisão nova pedida a quem registra os decretos, não escolha de quem escreve. Se a forma impedir o axioma numa página, aponte a divergência.

## Como trabalhar

1. **Descubra antes de escrever.** Rótulos vêm da tela ou de `FIELD`/`ACTION` (`src/lib/constants/messages/fields.ts`); regras vêm do writer, do motor ou do contrato em `.context/`. Se o funcionamento não estiver claro, siga [descoberta do módulo](../../assets/playbooks/descoberta-do-modulo.md). Não escreva comportamento que não viu.
2. **Ache o dono do fato.** `rg -n "<rótulo ou regra>" content/docs`. Se outra página já explica a regra, escreva o necessário para seguir e aponte para ela. Com delta de código, use [censo e impacto](../../assets/playbooks/censo-e-impacto.md).
3. **Escreva** pela [anatomia e voz da página](../../assets/playbooks/pagina-de-ajuda.md): título, description, abertura, seções que respondem uma pergunta, ordem do trabalho, rótulos exatos em negrito, o vazio dito.
4. **Monte** com o [layout fumadocs registrado no app](../../assets/playbooks/layout-fumadocs.md): só os componentes do mapa MDX, links `/docs/...` que apontam a página e nomeiam a seção, `meta.json`, `HELP_TOPICS`, `HELP_PATHS_EVER_KEPT` e `DOCS_REDIRECTS` ao criar, mover ou tirar página.
5. **Revise** com a [revisão e o medidor](../../assets/playbooks/revisao-docs.md): `scripts/medir_docs.py` sem `FALHA`, `npm run check:module-help-docs` verde, checklist e, numa reescrita, o diff classificado contra a versão anterior.

Para ligar a ajuda de uma tela ou diagnosticar o painel, veja [ajuda contextual](../../assets/playbooks/ajuda-contextual.md). Escrever a página não autoriza mexer no painel, no embed ou no gate.

## Entregar

A aparência se confere abrindo a página em `/docs` e pelo "?" da tela, em desktop e celular, quando houver como subir o app; sem isso, declare o limite. Integração segue as regras do app. Relate páginas criadas, alteradas, movidas (com o redirect), o resultado do medidor e do gate, e o que ficou sem conferência na tela.

Na escrita EMBRAPII, a parte que conta como o módulo funciona segue as mesmas regras de voz e precisão, na anatomia da [referência EMBRAPII](../../assets/references/embrapii.md).
