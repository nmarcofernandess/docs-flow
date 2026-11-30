# O manual do Admin

Complementa a anatomia, o layout e a revisão comuns com o que só o manual tem. Confira cada ponto no checkout: `docs/documentacao/README.md` é o dono do transporte e da autoria do manual.

## Destino e transporte

O manual mora em `content/admin-docs`, coleção dinâmica `adminDocs`, servida em `/admin-manual` só no servidor e só para quem tem sessão própria, conta ativa e relação administrativa atual. A busca nativa fica desligada, a coleção não entra no `.source/browser`, na busca do usuário nem no painel de ajuda. Antes de escrever, confirme que essa proteção continua no checkout (readers em `src/lib/docs/admin-source.server.ts`, ator em `src/lib/admin/admin-actor.server.ts`). Nome de pasta com "admin" ou sidebar oculta não provam proteção.

Se a proteção não estiver demonstrada, não publique: escreva rascunho na pasta da entrega (`specs/<NNN>-<slug>/`), fora de coleções compiladas e de `public/`, e declare a publicação pendente. Não mexa em rota, guard ou `source.config.ts` por causa de um pedido editorial. Arquivo fora da coleção ainda vai para o Git: nada de segredo, credencial ou dado pessoal real.

Mídia em `public/` é pública. Imagem ou vídeo reservado precisa de transporte autorizado próprio; sem ele, a página usa texto.

## Régua da operação

Cada capítulo responde, para cada operação que documenta:

| Pergunta | O que a página diz |
|---|---|
| Para que serve a área | O propósito, na abertura, antes de qualquer passo |
| Quem pode | O cargo e a permissão que a operação exige, conferidos no owner; o que só o Super Admin faz |
| O que afeta | Conta, assinatura, grupo, conteúdo: o alcance, inclusive sobre outras pessoas |
| Como confirma | A confirmação que a tela pede e o que conferir antes |
| O que fica | O efeito durável e o que outros leitores passam a ver |
| Como volta | A recuperação que existe (restaurar, desfazer, nova operação) ou que não existe |

Exemplo fictício, não política do DietFlow: "O catálogo central oferece modelos para novas propostas. Só quem mantém o catálogo pode arquivar um modelo. Arquivar impede a escolha em novas propostas e preserva as versões já enviadas. Antes de confirmar, confira qual modelo será afetado. Para disponibilizá-lo de novo, use **Restaurar**."

Personificação: o operador consulta o manual com a sessão própria; durante a personificação, volta ao contexto próprio antes. Pendência de resultado se consulta antes de repetir a operação.

## Endereços

O manual não tem `DOCS_REDIRECTS`: o redirect da coleção `docs` não vale em `/admin-manual`. Por isso:

- **Renomear o assunto** (título do frontmatter e do `meta.json`) é livre.
- **Juntar o par** (`index.mdx` + `guia-completo.mdx`) numa página só, mover ou tirar um capítulo muda endereço. Atualize na mesma entrega `ADMIN_MANUAL_PAGES` e os links do manual que o gate listar. Endereço antigo que alguém possa ter guardado só deixa de quebrar com redirect no manual: isso é capacidade do owner (`src/lib/docs/`, gate), entra como task no owner antes da página que depende dela, e a página não improvisa outro mecanismo.

## Capítulos sem conteúdo

Página cujo corpo é só "Em preparação." é placeholder, não capítulo. O medidor marca `SEM_CONTEUDO` como `FALHA`. Escreva o capítulo, ou tire-o do `meta.json` do manual e do índice (`content/admin-docs/index.mdx`) até ele ter conteúdo; o arquivo pode ficar fora da navegação ou sair. O índice lista o que existe, sem anunciar tópicos em preparação.
