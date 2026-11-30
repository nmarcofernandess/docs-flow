# Didática do visual card "Como funciona"

Por que o card tem a forma que tem. Cada princípio abaixo diz de onde vem, o que muda no card e o erro que ele evita. A ordem das seções da [receita do visual card](../playbooks/visual-card.md) sai daqui.

## 1. Comece pela pergunta, não pelo assunto
**Base.** Aprendizagem orientada a problema e *backward design*: primeiro o que a pessoa precisa conseguir fazer, depois o conteúdo.

**No card.**
- Antes de desenhar, escreva as perguntas que o leitor faria. Cada seção responde uma delas. O exemplo tem um comentário por seção com a pergunta.
- O `lede` diz o que o leitor vai saber no fim ("Ao fim deste card você sabe...").

**Evita** o card-inventário, que lista tudo o que existe e não responde nada.

## 2. A regra primeiro: organizador prévio
**Base.** Ausubel: dar logo no começo uma moldura curta e geral ajuda a encaixar os detalhes que vêm depois.

**No card.**
- O bloco escuro `rule()` vem logo depois do cabeçalho: a regra em uma frase e, ao lado, o porquê.
- As leis do projeto que sustentam a regra aparecem como rótulos.

**Evita** o leitor chegar ao fim sem saber qual era a regra.

## 3. Diga o porquê de toda regra: interrogação elaborativa
**Base.** Perguntar "por que isto é assim?" fixa mais do que repetir o fato.

**No card.**
- O porquê é obrigatório na `rule()`.
- Na tabela "Não faça", o erro vem acompanhado da consequência.
- Os `principles()` são os poucos porquês que seguram a regra.

**Evita** a regra decorada que quebra no primeiro caso diferente.

## 4. Os termos antes do conteúdo: pré-treino
**Base.** Mayer: aprender os nomes dos componentes antes de ver o funcionamento reduz a carga na hora do fluxo.

**No card.**
- `glossary()` com 2 a 6 termos, uma frase cada.
- Só entra termo que aparece depois no card e que o leitor pode não conhecer.

**Evita** o fluxo cheio de palavras que o leitor ainda decifra enquanto tenta acompanhar a ordem.

## 5. Concreto antes do abstrato: *concreteness fading*
**Base.** Começar por casos concretos e só depois chegar à forma geral.

**No card.**
- `pairs()` mostra casos reais ("Café da manhã" contra "cafe da manha") antes da árvore de decisão.
- Valores e telas de verdade, mas com exemplos fictícios.

**Evita** a definição abstrata que ninguém consegue aplicar.

## 6. Exemplo e não-exemplo: contraste
**Base.** Ensino de conceitos (Tennyson, Engelmann): um conceito se aprende pelo que ele é e pelo que ele não é. O melhor par é o que difere em um traço só.

**No card.**
- `verdicts()` põe Certo e Errado lado a lado.
- `pairs()` mostra casos-limite que quase são iguais, como "B 12" contra "B12".
- `before_after()` contrasta o mesmo caso antes e agora.

**Evita** a generalização errada, quando o leitor aplica a regra onde ela não vale.

## 7. Exemplo resolvido: *worked example*
**Base.** Sweller: para quem está começando, ver um problema resolvido passo a passo ensina mais do que resolver sozinho.

**No card.**
- `lanes()` mostra o passo a passo de um caso típico.
- Cada passo diz quem age (Pessoa, Tela, Servidor ou Banco) e o que acontece.

**Evita** a carga de reconstruir o fluxo a partir da regra.

## 8. Transferência: como decidir num caso novo
**Base.** Aprender só vale se o leitor consegue usar o que aprendeu num caso que o card não mostrou.

**No card.**
- `decision_tree()` com 2 a 5 perguntas em ordem. A primeira resposta que serve decide.
- Cada resposta termina numa ação concreta ("declare a política em `NAME_POLICIES`").

**Evita** o card que só explica o passado.

## 9. Palavra e desenho juntos: codificação dupla e princípios de Mayer
**Base.** Paivio (codificação dupla) e Mayer (aprendizagem multimídia). Cinco ideias:
- **Multimídia:** palavra e imagem juntas ensinam mais do que palavra sozinha.
- **Contiguidade espacial:** o rótulo fica junto do que ele nomeia.
- **Sinalização:** destaque o que importa.
- **Coerência:** tire o que não serve à pergunta.
- **Redundância:** não repita em texto o que o desenho já diz.

**No card.**
- Cada `flow()` tem um `cap` que diz como ler o desenho.
- Os rótulos ficam dentro das caixas.
- O negrito marca só a palavra que decide.
- Nada decorativo: nem ícone sem função, nem cor sem significado.

**Evita** o desenho bonito que ninguém sabe ler e o texto que repete o desenho.

## 10. Carga cognitiva: um assunto, poucos elementos
**Base.** Sweller (carga cognitiva) e Miller e Cowan (memória de trabalho): o leitor segura poucas coisas novas de uma vez.

**No card.**
- Um assunto por card.
- Até 6 caixas por `flow()`, até 6 princípios e de 2 a 5 perguntas na árvore.
- Seções curtas, cada uma com uma tarefa (segmentação).

**Evita** o card-muralha que o leitor abandona na metade.

## 11. Hierarquia visual e leitura em F: divulgação progressiva
**Base.** Nielsen (leitura em F e em camadas): quem lê na tela passa os olhos pelos títulos e começos de linha e só aprofunda onde interessa.

**No card.**
- A ordem é título, lede, regra, seções e rodapé.
- Os títulos de seção dizem do que a seção trata ("Quem decide", "O que falta").
- A primeira coluna das tabelas é o que o leitor procura.

**Evita** a resposta enterrada no meio de um parágrafo.

## 12. Cor com significado fixo
**Base.** Gestalt (semelhança) e acessibilidade: cor consistente vira linguagem. A cor nunca é o único sinal.

**No card.**
- O mapa `TONE` do kit: verde é certo, vermelho é errado, amarelo é atenção, azul é tela, escuro é servidor ou regra, cinza é contexto.
- Todo selo colorido também tem texto ("Certo", "Mesmo", "Diferente").

**Evita** o leitor daltônico ou com o card impresso em P&B ficar sem a informação.

## 13. Erros prováveis: *misconceptions*
**Base.** Ensino orientado a concepções erradas: dizer em voz alta o erro mais comum desarma o erro.

**No card.**
- `donts()` com 2 a 5 erros reais. Os melhores são os que já aconteceram no projeto (ILIKE como curinga, renomear sozinho, toast no lugar da etapa).

**Evita** a repetição do mesmo bug por quem não viu o primeiro.

## 14. Âncora na verdade: onde mora e o que segura
**Base.** Aprendizagem situada: saber onde a regra vive, e o que a protege, é parte de saber a regra.

**No card.**
- `owners()` aponta o arquivo dono de cada parte.
- `holds()` lista o teste, tipo ou gate que pega a quebra.
- O card nunca é o dono.

**Evita** a segunda fonte da verdade, que envelhece em silêncio.

## 15. Honestidade sobre o que falta
**Base.** Calibração da confiança: o leitor confia mais num material que diz o que ainda não sabe.

**No card.**
- `gaps()` com item, dono e gatilho. Sem pendência, diga isso.

**Evita** o "está tudo pronto" que não está.

## 16. Proveniência: o card é uma foto
**Base.** Rastreabilidade: uma explicação sem data e sem fonte não pode ser conferida.

**No card.**
- O `sha=` aparece no topo.
- O rodapé lista os arquivos conferidos.
- Quem lê depois sabe de quando é a foto e onde conferir se ainda vale.

**Evita** o card velho lido como atual.

## 17. Recuperação: o teste do leitor
**Base.** Efeito de teste (Roediger e Karpicke): tentar lembrar, ou responder, mostra o que de fato ficou.

**No card.**
- Depois de pronto, responda as perguntas do passo 1 olhando só o PNG.
- No DietFlow, um chat novo sem contexto deve responder em segundos.

**Evita** o card que o autor entende e o leitor não.

## 18. Linguagem: clara e profissional
**Base.** Linguagem simples (*plain language*) e Strunk: palavra concreta, frase curta, voz ativa.

**No card.**
- Português com acento.
- Sem humor, gíria, metáfora dramática ou título-slogan.
- Paths, comandos e nomes de função exatos, em `código`.

**Evita** o card que envelhece com a piada do dia e o termo que só a conversa entendia.

## Checklist rápido antes de publicar
- [ ] As 3 a 6 perguntas do leitor têm resposta no card, cada uma numa seção.
- [ ] A regra está em uma frase, com o porquê.
- [ ] Há pelo menos um exemplo e um não-exemplo.
- [ ] Há uma árvore ou um passo a passo para o caso novo.
- [ ] Toda afirmação saiu de arquivo lido no SHA do rodapé.
- [ ] O `render_check` deu `boards:1`, `overflowX:0` e `external:0`, e o PNG foi olhado.
- [ ] As cores seguem o mapa e todo selo colorido tem texto.
- [ ] O card aponta o dono e não o substitui.
