---
name: admin-docs
description: "Escreve, reescreve, atualiza e revisa o manual do Admin do DietFlow (content/admin-docs, rota /admin-manual): conceito da área, alcance, permissão, confirmação, efeito e recuperação de cada operação administrativa, em página única por capítulo e no layout fumadocs do app. Investiga permissões e efeitos reais antes de escrever. Não serve para a ajuda do nutricionista (user-docs) nem para docs/ do app (dev-docs)."
---

# Manual do Admin

O leitor é o operador administrativo (Admin ou Super Admin ativo), não o desenvolvedor nem o nutricionista na rotina clínica. Não pergunte pelo público. Ler o manual não concede permissão de executar o que ele descreve.

A página segue o mesmo [axioma](../../assets/references/axioma.md), a mesma [anatomia e voz](../../assets/playbooks/pagina-de-ajuda.md), o mesmo [layout fumadocs](../../assets/playbooks/layout-fumadocs.md) e a mesma [revisão com o medidor](../../assets/playbooks/revisao-docs.md) da ajuda do nutricionista. O que muda no Admin está no [playbook do manual](../../assets/playbooks/manual-admin.md): a régua da operação, o destino protegido, endereços e capítulos sem conteúdo.

## Regras que só o Admin tem

1. **Capítulo é uma página só.** O título nomeia a área (`Usuários`, `Pagamentos`, `Planos`), nunca "Início rápido" ou "Guia completo". Juntar um par existente exige cuidar do endereço antigo, porque o manual não tem redirect próprio hoje: ver o playbook.
2. **A prosa começa pelo propósito da área** e descreve entrada, condição, ação, confirmação, efeito durável e continuidade. Confira cada claim no owner da operação e da autorização; leitura e escrita são permissões distintas. Grupo, Beta, admissão, cargo, cortesia, crédito e contrato são conceitos distintos.
3. **Capítulo sem conteúdo não aparece na navegação.** "Em preparação." listado na sidebar como se fosse capítulo é perda registrada na revisão dos docs. Escreva o capítulo ou tire-o do `meta.json` (e do índice do manual) até ter conteúdo.
4. **Procedimento reservado fica no manual.** Nunca em `content/docs`, mesmo com link escondido, nem em `public/`. A página do usuário não aponta para o manual.
5. **O manual não é ajuda de tela.** O painel do "?" mostra só `content/docs`; um botão do Admin que leva a um capítulo usa `ADMIN_MANUAL_PAGES` (`src/lib/docs/shared.ts`), que o gate confere.

## Como trabalhar

Descubra a operação pelo código antes de escrever ([descoberta do módulo](../../assets/playbooks/descoberta-do-modulo.md)): entrada, permissão real (`src/lib/auth/`, `src/lib/policy/`, owner da operação), alcance sobre contas e registros, confirmação, efeito e recuperação que existe de fato. Com delta de código, use [censo e impacto](../../assets/playbooks/censo-e-impacto.md). Sem fato conferido, a página diz menos, não inventa.

Rode o medidor e `npm run check:module-help-docs` (que também confere os links do manual). A aparência se confere em `/admin-manual`, com sessão administrativa própria, em desktop e celular. Relate capítulos criados, juntados ou tirados da navegação, endereços afetados e o que ficou sem conferência.
