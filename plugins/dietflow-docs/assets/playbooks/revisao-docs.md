# Revisar páginas de ajuda e do manual

As regras vêm de [anatomia e voz](pagina-de-ajuda.md) e do [layout fumadocs](layout-fumadocs.md); esta receita confere. Vale para uma página, um grupo, um tópico inteiro ou uma reescrita comparada com a versão anterior.

## 1. Medição automática

O medidor é `scripts/medir_docs.py` na raiz deste pacote: no Claude Code, `${CLAUDE_PLUGIN_ROOT}/scripts/medir_docs.py`; em outro host, o caminho `../../scripts/medir_docs.py` a partir da pasta da skill. Python 3, sem dependências, só lê. Rode da raiz do checkout do DietFlow:

```bash
python3 -I <pacote>/scripts/medir_docs.py content/docs/modulos/calculo
python3 -I <pacote>/scripts/medir_docs.py content/docs content/admin-docs --resumo
npm run check:module-help-docs
```

`FALHA` é regra objetiva: título de função, página de função (`guia-completo.mdx`), página sem abertura, seção com menos de 35 palavras, pseudotítulo, componente não registrado, `/ajuda` no MDX, link sem nome, Callout "Dica", página sem conteúdo publicada. `AVISO` pede leitura: abertura curta, seção de 35 a 60 palavras, âncora entre páginas, jargão, propaganda, "abaixo", frase com mais de 40 palavras, Callouts demais. Página pronta não tem `FALHA`; cada `AVISO` que fica tem motivo no relatório.

O medidor é heurística, não certificado: ele não sabe se o rótulo existe na tela nem se a regra bate com o código.

## 2. Checklist de leitura

Leia a página inteira como no painel: sem sidebar, sem saber de onde veio.

**Identidade**
- [ ] O título nomeia o assunto como a tela mostra.
- [ ] A description diz o que a pessoa consegue fazer, em uma frase.
- [ ] O tópico é uma página só; nada de "Início rápido" ou "Guia completo" como título, H2 ou arquivo.

**Abertura**
- [ ] Antes do primeiro H2, em prosa: o que é, o que faz por você, como funciona, onde fica.
- [ ] Quem lê só a abertura sabe se está no lugar certo.

**Seções**
- [ ] Cada H2 responde uma pergunta da pessoa e tem conteúdo que a responde.
- [ ] Tarefa com verbo no infinitivo, conceito com substantivo.
- [ ] Ordem do trabalho: caminho comum, regra, casos especiais, o que fazer com o resultado, limites, consulta.
- [ ] Nenhum caso especial interrompe o caminho comum.

**Voz e precisão**
- [ ] Cada rótulo em negrito existe na tela, escrito igual (`FIELD`, `ACTION` ou o componente).
- [ ] Cada regra foi conferida no código ou no contrato; o porquê aparece uma vez.
- [ ] Sem bastidor: decreto, spec, sprint, motor, drawer, snapshot, nome de arquivo.
- [ ] Sem juridiquês e sem propaganda.
- [ ] Três ou mais casos paralelos em lista ou tabela.
- [ ] O vazio está dito: dado ausente, item fora do catálogo, ação indisponível.
- [ ] Nenhuma frase contradiz outra página (`rg -n` da afirmação principal no corpus).

**Componentes e links**
- [ ] Só componentes registrados; Callout com título que diz o fato, no máximo um por seção.
- [ ] Steps só para tarefa de três ou mais passos com resultado; Cards só para apontar outro lugar.
- [ ] Links `/docs/...` para a página com o nome da seção; nada de `/ajuda`, "abaixo", "clique aqui".
- [ ] Endereço que saiu está em `DOCS_REDIRECTS`; caminho que um "?" abriu continua abrindo.
- [ ] Nenhuma página sem conteúdo aparece na navegação.
- [ ] A página funciona aberta pelo "?" da tela: confira no app quando houver como subir.

**Um dono**
- [ ] A regra está na página dona; as outras só apontam.

## 3. Diff contra a versão anterior

Numa reescrita, compare com a versão de antes (`git diff <base> -- <página>`, ou a página antiga que saiu por redirect) e classifique cada mudança:

| Classe | Perda quando | Ganho quando |
|---|---|---|
| Identidade | o título deixa de nomear o assunto | passa a nomear |
| Estrutura | some a abertura, nasce seção magra, tutorial vira lista solta | a seção passa a ter pergunta e conteúdo |
| Ordem | caso especial entra antes do caminho comum | a ordem segue o trabalho |
| Voz | entra jargão, juridiquês, frase com vários casos | sai |
| Precisão | a regra diverge do código ou de outra página | passa a bater com o código |
| Exemplo e referência | sai um exemplo real ou uma tabela sem destino | entra |
| Um dono | a mesma regra passa a viver em dois lugares | passa a viver em um |
| Navegação | link vira "abaixo", página vazia entra na navegação | link aponta a página certa |

Ao juntar duas páginas numa, o que estava só na que saiu precisa estar na nova ou ter motivo para ter saído. Reescrita aprovada não tem perda sem motivo; toda perda que fica leva a evidência no relatório.

## 4. Relatório

Por página: resultado do medidor (`FALHA` e `AVISO`), itens do checklist que não passam com a correção proposta e o diff classificado. Por grupo: contagem de perdas e ganhos por classe e as cinco maiores perdas, cada uma com commit ou linha. Diga também o que não foi conferido na tela.
