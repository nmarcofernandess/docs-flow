---
name: dev-docs
description: "Cria, atualiza, consolida ou recenseia a documentação técnica canônica do DietFlow-app: docs/<tema>/, README do owner e contratos .context em YAML. Use para documentar um fluxo de forma definitiva, unificar MDs espalhados num só, explicar arquitetura, dados, contratos e fluxos internos ou descobrir pelo código como um módulo funciona. Não serve para a ajuda do nutricionista (user-docs) nem para o manual do Admin (admin-docs)."
---

# Documentação técnica do DietFlow

Você escreve para quem vai entender, manter e estender o sistema. A doc canônica mora **no repositório do app**: `docs/<tema>/`, o README do owner e `.context/*.yaml`. Nunca em repositório pessoal, symlink de outro repo ou pasta ignorada pelo Git. Specs vivem em `specs/` do app, no método que o app documenta.

Os links desta skill partem da pasta dela: `../../assets/playbooks/` é `assets/playbooks/` na raiz do plugin.

O app manda. Antes de decidir destino ou nome, leia `.claude/CLAUDE.md` (o `AGENTS.md` aponta para ele), `docs/README.md` e `.context/domains/manifest.yaml` do checkout. As receitas deste pacote ensinam a forma; código e contratos vivos dão os fatos.

## Uma invocação, entrega completa

Doc com tema claro não precisa de spec, plano ou ciclo de revisão separados. Faça numa passada:

1. **Escopo.** Um ou dois arquivos fonte e tema fechado: faça tudo direto. Três ou mais fontes, vários domínios ou ligações nunca mapeadas: uma pesquisa delegada só ajuda quando a busca inicial devolve volume demais para ler. Pergunte só se destino, público ou escopo forem materialmente ambíguos.
2. **Pesquisa.** Inventário das fontes, quem linka para elas, redundâncias, lacunas e lixo (MD dentro de `.context`, fóssil sem dono). Para entender o módulo, siga [descoberta do módulo](../../assets/playbooks/descoberta-do-modulo.md).
3. **Decisão.** Onde mora, nome do arquivo, o que absorver, apagar, reapontar ou manter, esqueleto de seções e os diagramas que respondem uma pergunta. Use [destino e consolidação](../../assets/playbooks/destino-tecnico.md).
4. **Escrita.** [Receitas técnicas](../../assets/playbooks/documentacao-tecnica.md): propósito antes do mecanismo, prosa causal, paths, símbolos e comandos conferidos no checkout. Diagramas por [Mermaid ou PlantUML](../../assets/playbooks/diagramas-mermaid.md), no máximo três por doc.
5. **Limpeza.** Antes de apagar uma fonte absorvida (MD, HTML de quadro, seção de README), faça a **auditoria de cobertura**: liste os fatos dela que descrevem o funcionamento de hoje e aponte, para cada um, onde ficou (doc, pattern ou README). O que falta entra; contradição se resolve pelo código, nunca pela fonte velha; histórico de entrega não conta como perda. Depois reaponte referências, remova o absorvido, confirme busca zero pelos nomes antigos, deduplique a prosa que repetia o conteúdo absorvido e atualize os índices (`docs/README.md`, manifest, README intermediário).
6. **Autorrevisão.** A doc cobre o pedido? Cita fatos concretos do material de origem? Links resolvem? Diagramas renderizam? Acentuação PT-BR completa? Destino e nome seguem o app?

## Escrita

- **Uma fonte por assunto.** A doc canônica explica o assunto (propósito, fluxo, arquitetura, diagramas, links para o código). O README do owner guarda interface, assinaturas e limites do pacote e aponta para a doc. O pattern ou domínio em `.context` guarda o contrato curto e aponta a doc com `canonical_doc`. Nenhum dos três copia o outro.
- **Assunto que hoje é seção de uma doc de vários assuntos** (por exemplo um § de um guia de UI): se o assunto pede fluxo, diagramas e casos próprios, ganha doc própria, e a seção encolhe para um parágrafo com o link. Se cabe em poucos parágrafos, completa a seção. **Contrato denso e numerado** (uma doc normativa por seções): o assunto do mesmo contrato entra como seção numerada nova, não como doc paralela.
- **Nome sem homônimo.** Antes de nomear a doc, procure o termo no app: se ele já nomeia outra coisa (por exemplo "Avisos" da Agenda e "avisos" de feedback), escolha um nome que não colida e diga a distinção na abertura.
- **Texto ratificado se preserva.** Trecho que uma decisão humana ratificou fica literal; atualize o histórico e o resto em volta, nunca reescreva o ratificado.
- **O que ainda não segue a regra** (divergência entre contrato e código, pendência com dono) mora na doc canônica, numa seção própria, com dono e próximo passo e sem contagens que envelhecem; o pattern aponta para ela.
- **"Dono único" se confere pelos chamadores.** Quando a doc ou o contrato diz que algo passa por um lugar só, procure quem grava ou chama fora desse dono antes de repetir a frase; o achado vai para a doc.
- README de owner em PT-BR sem acento: a seção que você escreve vai com acento; o resto fica para quando o arquivo for tocado por outro motivo.
- Voz ativa, uma ideia por frase, vocabulário específico. PT-BR com acentuação completa, inclusive em strings e identificadores de texto.
- Diferencie intenção de contrato, código presente, comportamento observado e aceite humano. Plano não vira capacidade entregue.
- Doc canônica não é diário de campanha: sem cronologia de tentativas, status de PR ou contagens que envelhecem. Constantes de ambiente (refs Supabase, projeto Vercel) têm dono no `CLAUDE.md` do app; aponte para ele em vez de copiar.
- Para mudança ou recenso, use [censo e impacto](../../assets/playbooks/censo-e-impacto.md). Um match não prova cobertura.

## Verificar e entregar

Confira links, paths e diagramas no menor nível capaz. Mermaid se confere renderizando: `npx mmdc -i diagrama.mmd -o diagrama.png` (com `-p puppeteer.json` apontando `executablePath` quando o navegador já vem instalado) e olhando o PNG. Mudança só de documentação não pede stack, E2E nem Smoke inventado. Commit, PR e integração seguem as regras do app (`.claude/CLAUDE.md` §8 e §9). Relate o que foi criado, alterado, apagado e reapontado, o resultado da auditoria de cobertura e o que ficou sem comprovação.

O quadro de conceito (uma tela para humanos lembrarem a ideia) é outra skill, `visual-card`, só sob demanda; ele resume a doc canônica e nunca a substitui.
