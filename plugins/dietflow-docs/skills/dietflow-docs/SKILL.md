---
name: dietflow-docs
description: "Porta de entrada da documentação do DietFlow. Use para qualquer pedido de documentar, atualizar, consolidar, revisar ou recensear docs do DietFlow: lê o pedido, decide o público e encaminha para dev-docs (docs/ do app, READMEs de owner, .context), user-docs (ajuda do nutricionista em content/docs) ou admin-docs (manual do Admin em content/admin-docs). Pedido misto é dividido por público, sem misturar destinos."
---

# DietFlow Docs: porta de entrada

Decida o público pelo leitor do texto, não pela pessoa que pede. Depois carregue a skill do público e siga só ela. Não pergunte o público quando o pedido ou o destino já o determinam.

| Sinal no pedido | Público | Skill | Destino no app |
|---|---|---|---|
| Arquitetura, contrato, fluxo interno, migration, pattern, README, `docs/`, `.context`, "doc canônica", consolidar MDs técnicos | Desenvolvedor | `dev-docs` | `docs/<tema>/`, README do owner, `.context/*.yaml` |
| Página de ajuda, "?" de uma tela, como o nutricionista usa, `content/docs`, `/docs`, mudança de tela que a ajuda precisa refletir | Nutricionista | `user-docs` | `content/docs` |
| Operação do Admin, permissão administrativa, `content/admin-docs`, `/admin-manual` | Operador do Admin | `admin-docs` | `content/admin-docs` |

## Pedido misto

Uma mudança de comportamento costuma afetar mais de um público. Divida o trabalho por público e aplique a skill de cada um ao seu destino. A descoberta do módulo pode ser feita uma vez e reaproveitada; a escrita, não. Exemplo: "a Prescrição passou a travar item que mudou no catálogo" gera o contrato em `docs/` (dev-docs) e a regra na página da Prescrição (user-docs); só gera texto no manual se houver operação administrativa real (admin-docs).

| Mesmo fato | Como cada público o lê |
|---|---|
| Desenvolvedor | O writer autentica, valida a revisão e grava; o reader do histórico não recalcula a versão gravada |
| Nutricionista | Confira os dados e salve; o registro guarda o que estava no catálogo no dia em que você salvou |
| Operador do Admin | Alterar o catálogo vale para novos usos; registros já salvos conservam o conteúdo |

Nunca copie procedimento administrativo reservado para `content/docs`, nem prosa de usuário para `docs/` como se fosse contrato. Cada fato mora no dono do seu público; os outros apontam.

## Fora do escopo

Comentário de código e edição de uma ou duas linhas se fazem direto no arquivo. Textos EMBRAPII e de proposta usam a referência [EMBRAPII](../../assets/references/embrapii.md) só para a parte que descreve o funcionamento do módulo; escopo, metas e orçamento têm dono próprio.
