# Destino, nome e consolidação da doc técnica

A árvore abaixo é a convenção observada no DietFlow-app. Ela orienta a decisão; o checkout confirma. Se `docs/README.md`, o manifest ou o `CLAUDE.md` do app disserem outra coisa, o app vale e este mapa precisa de correção.

## Onde cada coisa mora

```text
Dietflow-app/
├── .claude/CLAUDE.md                    # guia de conduta; não é índice de docs
├── .context/
│   ├── leis.yaml                        # leis transversais e o porquê
│   ├── domains/manifest.yaml            # mapa: entry_points, system_map, índice de patterns
│   ├── domains/<dominio>.yaml           # contrato de um domínio
│   ├── patterns/<topico>.yaml           # mecanismo transversal: quando, onde, regras
│   └── trees/need-<coisa>.yaml          # árvore de decisão
├── docs/
│   ├── README.md                        # índice da árvore; toda pasta nova entra aqui
│   ├── <tema>/<NOME-DESCRITIVO>.md      # doc canônica do tema
│   ├── aprendendo-dietflow/             # onboarding humano e aulas HTML
│   └── atas-reunioes/ATA-<TEMA>-AAAA-MM-DD.html
├── specs/<NNN>-<slug>/                  # PRD, SPEC, PLAN, status e pesquisa de uma entrega
├── prisma/README.md                     # pipeline interno de schema e seed
├── scripts/README.md                    # "mexeu em X, rode Y"
└── src/**/README.md                     # owner de um componente ou lib
```

| A doc é sobre | Destino |
|---|---|
| Fluxo ou contrato canônico de um tema | `docs/<tema>/<NOME-DESCRITIVO>.md` (ex.: `docs/migrations-flow/FLUXO-MIGRATIONS-PRISMA-SUPABASE.md`) |
| Onboarding técnico ou padrão visto de cima | `docs/aprendendo-dietflow/` |
| Decisão de reunião | `docs/atas-reunioes/ATA-<TEMA>-AAAA-MM-DD.html` |
| Interface, props e limites de um componente ou lib | `src/<area>/README.md`, focado, apontando para a doc canônica do tema |
| Pipeline de schema ou seed | `prisma/README.md` ou o README do domínio do seed |
| Regra de uso de um mecanismo (quando, onde, proibido) | `.context/patterns/<topico>.yaml`, registrado no manifest, com `canonical_doc` apontando a doc do tema |
| Mapa ou contrato de domínio | `.context/domains/<dominio>.yaml` |
| Lei que vale em qualquer módulo | `.context/leis.yaml`, com a linha de pergunta em `manifest.yaml#entry_points` |
| Trabalho em andamento (PRD, SPEC, PLAN, pesquisa, prova pendente) | `specs/<NNN>-<slug>/`, no formato das specs vizinhas |

`docs/superpowers/`, `docs/_campanha-verdade/`, `docs/gaps/` e afins são registro histórico versionado, não contrato e não destino de trabalho novo. Antes de citar algo de lá como verdade, confira o código.

## Regras de destino

1. **`.context` é YAML.** Mapa curto e factual, sem prosa longa. MD que aparecer lá vai para o dono certo (doc canônica em `docs/`, trabalho em `specs/`) ou sai se for fóssil.
2. **Pattern novo entra no índice `patterns:` do manifest e em pelo menos um consumidor** (`system_map` de módulo ou superfície). Só no índice, ninguém chega nele.
3. **Pasta nova em `docs/` nasce com uma doc canônica de verdade** e com a linha no `docs/README.md`. Sem stub.
4. **README de owner é específico.** Explica a interface e os limites daquele pacote e aponta para a doc do tema; não duplica o canônico.
5. **Nada aponta para fora do repositório do app** em arquivo versionado: nem repositório pessoal, nem symlink local, nem caminho absoluto de máquina. Link assim quebra para quem clona.
6. **Mudou a fonte de verdade:** atualize `docs/README.md`, o manifest e todo README ou doc que apontava para a fonte anterior. Mexa no `.claude/CLAUDE.md` só se ele já citava a fonte que mudou; ele não é índice de docs.
7. **Gerado não se edita.** Arquivo que um script produz (por exemplo, índice de proofs) muda pelo gerador.

## Nomes

| Tipo | Forma |
|---|---|
| Doc canônica em pasta de tema | `CAIXA-ALTA-COM-HIFENS.md` |
| README de pasta ou owner | `README.md` |
| Ata | `ATA-<TEMA>-AAAA-MM-DD.html` |
| Pattern, domínio, árvore | `minusculo-com-hifen.yaml` |
| Spec | `specs/<NNN>-<slug>/` com os arquivos no formato das specs recentes |

HTML didático só quando houver leitor que precisa dele (aula, compartilhamento fora da equipe). A fonte de verdade continua no MD ou YAML.

## Consolidar N documentos num só

| Passo | Como |
|---|---|
| 1. Mapear referências | `rg -n "<nome-antigo-1>\|<nome-antigo-2>" --glob '!node_modules'` em MD, TS, JSON e YAML |
| 2. Auditar a cobertura | Liste os fatos de cada fonte que descrevem o funcionamento de hoje e marque onde cada um vai morar. Confira no código o que for duvidoso ou contraditório; histórico de entrega não é fato a preservar |
| 3. Escrever a doc nova | Absorve o que a auditoria marcou; o que divergir do código segue o código |
| 4. Reapontar | Cada referência passa a apontar para o novo destino |
| 5. Deduplicar | A prosa que repetia o conteúdo absorvido encolhe para um link; trocar só o link é meio serviço |
| 6. Remover | `git rm` dos absorvidos |
| 7. Busca zero | Repita o passo 1; só o histórico pode citar o nome antigo |
| 8. Índices | `docs/README.md`, manifest e READMEs intermediários |

Mensagem de commit e integração seguem o app. Um commit coerente por consolidação facilita a revisão.
