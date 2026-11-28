# Layout fumadocs registrado no DietFlow

Componentes, links e navegação das páginas de `content/docs` e `content/admin-docs`. As regras de texto estão em [anatomia e voz](pagina-de-ajuda.md).

## 1. Confira o checkout antes

| Pergunta | Onde olhar |
|---|---|
| Quais componentes o MDX aceita | `src/components/docs/mdx-components.tsx` (`getDocsMDXComponents`) e `defaultMdxComponents` de `fumadocs-ui/mdx`; versão em `package.json` |
| O que o painel renderiza | A página inteira dos docs, com o mesmo mapa MDX do site: mesma fonte (`createDocsSource`) e mesma página (`createDocsPage`), sem nav e sidebar |
| Contrato do painel, receitas de ligar, renomear, mover e tirar | `docs/module-help/SISTEMA-AJUDA-CONTEXTUAL-DRAWER.md` |
| Públicos, forma do texto (D-542) e transporte do manual Admin | `docs/documentacao/README.md` |
| O que o gate confere | `scripts/check-module-help-docs.ts` (`npm run check:module-help-docs`) |

## 2. Componentes registrados

Com o mapa do projeto, o MDX aceita: `Callout` (e `CalloutContainer`, `CalloutTitle`, `CalloutDescription`), `Cards` e `Card`, `Steps` e `Step`, `Video` (próprio do projeto), imagem, tabela, títulos com âncora e blocos de código. **Não registrados:** `Tabs`, `Accordion`, `TypeTable`, `Files`, `Banner`, `ImageZoom`, `InlineTOC`. A página não compila ou mostra a tag crua. Precisar de um deles é mudança no mapa (`mdx-components.tsx`), com dono e revisão, nunca na página.

### Callout

```mdx
<Callout type="warn" title="Item do DietFlow abre só para leitura">
Para ter uma versão sua, abra o item e use **Duplicar para editar**.
</Callout>
```

| `type` | Quando |
|---|---|
| `info` | Contexto que muda a leitura do parágrafo ao lado |
| `warn` | Consequência que a pessoa não espera: trava, perda do que digitou, aviso que vai aparecer |
| `error` | Ação sem volta (excluir a conta, apagar definitivamente) |
| `idea` | Atalho que poupa trabalho |
| `success` | Quase nunca; a página não comemora |

O título diz o fato ("Um item seu vale para todos os pacientes"), nunca "Atenção", "Dica", "Importante". No máximo um por seção e três por página. A regra mora no texto; o Callout destaca um efeito dela. Não use Callout para passo, lista de passos ou texto que vale tanto quanto o resto.

### Steps

```mdx
<Steps>
<Step>
### Escolha a avaliação

Em **Dados do Paciente**, abra **Importar** e escolha a avaliação. O card mostra a data clínica e as medidas que vêm.
</Step>
<Step>
### Aplique ao rascunho

Clique em **Importar**. Peso, altura e composição entram no Cálculo; idade e sexo vêm do cadastro.
</Step>
</Steps>
```

Para tarefa de três ou mais passos em que cada passo tem um resultado que a pessoa confere. Cada `Step` abre com `###` no imperativo. Até cinco passos curtos sem resultado intermediário: lista numerada. Dois passos: uma frase.

### Cards

```mdx
<Cards>
  <Card title="Cadastrados" href="/docs/conteudos/cadastrados" description="Crie a substância que não está no catálogo." />
  <Card title="Exportação" href="/docs/referencia/exportacao" description="Formatos, prévia e o que sai no PDF." />
</Cards>
```

Cards apontam outro lugar: índice de uma área, "Para onde ir depois", páginas de um grupo. Dois a seis por bloco. `title` é o título da página de destino; `description` diz o que a pessoa consegue lá, sem jargão. Card não carrega conteúdo de que a página precisa.

| Ruim (`content/docs/index.mdx`) | Bom |
|---|---|
| `description="Motor de slots, 5 tipos de evento, drawer unificado"` | `description="Consultas, compromissos e bloqueios num calendário que avisa conflito antes de confirmar."` |
| `description="Composer de blocos, widgets e templates"` | `description="Monte a anamnese com os blocos que você usa e reaproveite como modelo."` |

### Tabela, imagem e Video

- Tabela para comparar itens nas mesmas colunas ou para três ou mais casos paralelos. A primeira coluna é o nome que a tela mostra.
- Imagem: `![O editor da Prescrição com uma fórmula e a tabela de substâncias](/screenshots/<módulo>/<nome>.png)`, arquivo em `public/screenshots/`. O alt descreve o que a imagem mostra.
- `Video`: `<Video src="/videos/<nome>.mp4" caption="…" />` para um gesto que a imagem não mostra. Toca sem som e em loop; a página continua legível sem ele.
- Tudo em `public/` é público. Mídia reservada do manual Admin não vai para lá; exige transporte autorizado próprio.

## 3. Links

- **Entre páginas dos docs:** caminho absoluto `/docs/<seção>/<assunto>`. No painel navega dentro do painel; no site, na página. Nunca escreva `/ajuda/...` (o gate recusa).
- **Prefira a página e o nome da seção** a uma âncora entre páginas: "em **Cenários**, no [Cálculo Nutricional](/docs/modulos/calculo)". O gate confere que a página abre, não que a âncora existe; a âncora quebra calada quando o título muda.
- **Dentro da mesma página**, a âncora (`[Glossário](#glossário)`) rola sem sujar o histórico. Nunca "abaixo" ou "acima".
- **Manual Admin:** `/admin-manual/...`, só dentro do manual. A página do usuário não aponta para o manual.
- **Rota do app** (`/configuracoes/...`) abre numa aba nova quando lida no painel. Prefira o caminho de menu em negrito (**Configurações → Conta**).
- Texto do link é o nome do destino, nunca "clique aqui" ou "saiba mais".

## 4. Navegação e registro

```json
{ "title": "Exames", "pages": ["index", "resultados", "evolucao"] }
```

- `title` do `meta.json` nomeia a pasta na sidebar; `pages` dá a ordem. `---Rótulo---` cria separador no `meta.json` raiz. Toda pasta nova entra no `pages` da mãe, ou some.
- Profundidade máxima `seção/módulo/submódulo` (`modulos/exames/resultados`). Aba ou tela com cabeçalho próprio é submódulo.
- **Criar a página de ajuda de uma tela:** pasta com `index.mdx` e `meta.json`; a pasta no `meta.json` da mãe; o tópico em `HELP_TOPICS` (`src/lib/docs/help-topics.ts`, só `{ path }`); o caminho no fim de `HELP_PATHS_EVER_KEPT` (`src/lib/docs/redirects.ts`). A tela liga o "?" pela config do módulo (`helpTopic`) ou por `HELP_SCREENS`. Tela desligada por decreto só liga com decisão nova.
- **Renomear o assunto:** `title` do frontmatter e do `meta.json`. Caminho, tópico e app não mudam.
- **Mover ou renomear a pasta:** mova, ajuste os `meta.json`, aponte o tópico para o caminho novo, acrescente-o a `HELP_PATHS_EVER_KEPT`, registre o antigo em `DOCS_REDIRECTS`, reaponte redirects que tinham o antigo como destino e corrija os links que o gate listar.
- **Tirar uma página:** apague o MDX, tire-o do `meta.json` e registre o endereço em `DOCS_REDIRECTS` com a página que o substitui. Caminho que um "?" já abriu nunca quebra.
- **Página sem conteúdo não entra na navegação.** Não publique "Em preparação" como se fosse capítulo; escreva a página ou deixe-a fora do `meta.json` até ter conteúdo.
- `DOCS_REDIRECTS` vale para a coleção `docs` (`/docs` e `/ajuda`). O manual Admin tem regras próprias de endereço: ver a skill admin-docs.

## 5. Verificar

```bash
npm run check:module-help-docs
```

Confere tópicos, caminhos guardados, redirects, cobertura de módulos e abas, links internos que abrem página, `/ajuda` no MDX, links do app para o manual Admin e as telas com "?". Não confere o texto nem a forma da página: para isso, [revisão](revisao-docs.md). A aparência exige abrir a página em `/docs` e pelo "?" da tela, em desktop e celular.
