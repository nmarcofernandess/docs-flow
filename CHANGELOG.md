# Changelog

## 0.5.2 — 2026-11-30

Retorno das cinco frentes que migraram dez assuntos do DietFlow para doc canônica, `.context` e quadro de conceito.

- Kit do quadro:
  - API pública em `__all__`, com `add_icon` para registrar ícone sem editar o kit;
  - `record` (card de registro com bloco da data e bolinha de escolha);
  - `tag` com ícone (origem);
  - `compare(tone=...)` neutro quando a diferença é o certo;
  - `item(sub=...)` também sem `check`;
  - `buttons(left=...)` para a ação terciária;
  - `field(placeholder=True)`;
  - `dialog(icon_color=...)`.
- `dev-docs`:
  - os links partem da pasta da skill;
  - assunto que é seção de uma doc de vários assuntos (doc própria ou seção);
  - contrato denso ganha seção numerada;
  - nome sem homônimo no app;
  - texto ratificado se preserva;
  - o que ainda não segue a regra mora na doc com dono;
  - "dono único" se confere pelos chamadores;
  - README sem acento.
- `diagramas-mermaid.md`: armadilhas de sintaxe (`;` e `#` em mensagem de sequência, aspas e parênteses em rótulo, título de subgraph cortado, `<br/>`) e o comando de conferência com `mmdc`.

## 0.5.1 — 2026-11-30

- Kit do quadro, a partir do uso nos primeiros quadros:
  - as colunas usam subgrid: título, desenho e legenda ficam alinhados entre colunas mesmo quando um título quebra;
  - `item(check=..., sub=...)` desenha a linha com bolinha vazia ou marcada e o nome riscado (tarefa concluída);
  - `toast(action=...)` mostra o botão do aviso (Desfazer);
  - `button` ganha `light-danger` (Sair sem salvar) e `flat-danger` (Descartar);
  - novo `inline_confirm`, a pergunta dentro da própria janela, com o formulário apagado atrás.
- O exemplo aceita `DOCS_FLOW_KIT` para achar o kit quando copiado para fora do plugin.

## 0.5.0 — 2026-11-30

- `visual-card` vira o **quadro de conceito**: uma tela com a ideia de um assunto que já vale em dev (título que afirma a regra, o porquê, três passos com um desenho cada, o certo e os erros prováveis, e onde vale). Mostra a ideia, não a construção: sem path, símbolo, teste, SHA ou PR. Vai para o canvas de quadros, lado a lado; não vai mais para `docs/` nem ganha ponteiro no `.context`.
- Nova receita `assets/playbooks/quadro-de-conceito.md` (anatomia, escrita, forma, conferência, publicação no canvas, atualizar e retirar). A didática (`assets/references/didatica-visual.md`) é reescrita em 12 princípios para o quadro de uma tela.
- Novo kit `scripts/concept_board.py`: composição (`board`, `column`, `verdicts`, `scope`), desenhos de tela no tema do app (`field`, `dialog`, `button`, `preview`, `item`, `toast`, `compare`, `flow`, `arrow`) e saída em HTML autocontido, PNG e prancha `.dc.html` com a altura medida. Exemplo resolvido: `scripts/exemplo_quadro_conceito.py` (identidade de nome).
- Saem `scripts/visual_card.py`, `scripts/exemplo_visual_card.py`, `scripts/montar_quadros.py` e a receita do card de 13 seções; o conteúdo técnico que os cards carregavam passa às docs canônicas.
- `dev-docs`: auditoria de cobertura antes de apagar uma fonte absorvida (cada fato que descreve o hoje tem destino; contradição segue o código); uma fonte por assunto (a doc explica, o README do owner guarda interface e assinaturas, o `.context` aponta com `canonical_doc`); Mermaid conferido renderizando com `mmdc`. A consolidação em `destino-tecnico.md` ganha o passo de auditoria.

## 0.4.1 — 2026-11-30

- Novo `scripts/montar_quadros.py`: lê os cards em `docs/**/como-funciona-*.html` do checkout do app e monta a página do artifact "Como funciona do DietFlow". A página tem abas por tema, um passo por card, o aviso "Mudou desde o quadro", o botão de tamanho real e o SHA de origem. Card sem tema cai em "Outros".
- A receita do visual card e a skill ganham o passo de republicar o artifact depois do merge, sempre no mesmo endereço. O repositório é a fonte e o artifact é o espelho.

## 0.4.0 — 2026-11-30

- Nova `visual-card`, só sob demanda; a porta `docs-flow` não encaminha para ela. Explica com diagramas uma regra que já vale em dev, num HTML autocontido conferido num SHA. O card vai para `docs/<dono>/como-funciona-<assunto>.html`, com a chave `quadro_como_funciona` no `.context` dono e uma linha no README da pasta.
- Nova receita `assets/playbooks/visual-card.md`:
  - quando é card e quando não é;
  - a ordem das 13 seções, com o primitivo e a pergunta do leitor de cada uma;
  - escrita, forma e cor com significado fixo;
  - conferência, publicação e atualização (com o aviso "Mudou desde o quadro");
  - o que não fazer.
- Nova referência `assets/references/didatica-visual.md`, com 18 princípios: a base de cada um, o efeito no card e o erro que evita.
- Kit `scripts/visual_card.py` (Python 3 sem dependência) e `scripts/render_check.js`, que mede o card, fotografa e acusa vazamento lateral e requisição externa. Um card resolvido de exemplo está em `scripts/exemplo_visual_card.py`.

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
