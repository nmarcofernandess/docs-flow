# Didática do quadro de conceito

Por que o quadro tem a forma que tem. Cada princípio diz de onde vem, o que muda no quadro e o erro que evita. A anatomia da [receita do quadro de conceito](../playbooks/quadro-de-conceito.md) sai daqui.

## 1. Os 5% da ideia: o que não envelhece
**Base.** Separação entre conceito e implementação; o *gist* (Brainerd e Reyna): a memória de longo prazo guarda o sentido, não o detalhe literal.

**No quadro.** Só entra o que continuaria verdade depois de um refactor: a regra, o porquê, como a pessoa vê, o erro. Arquivo, símbolo, índice, teste, contagem, SHA e PR são da doc.

**Evita** o quadro que mente em silêncio na primeira mudança de código, e o quadro-muralha que ninguém lê.

## 2. A regra primeiro: organizador prévio
**Base.** Ausubel: uma moldura curta e geral no começo ajuda a encaixar o resto.

**No quadro.** O título afirma a regra. Quem lê só o título já levou o principal.

**Evita** o leitor chegar ao fim sem saber qual era a regra.

## 3. O porquê junto da regra: interrogação elaborativa
**Base.** Perguntar "por que isto é assim?" fixa mais do que repetir o fato.

**No quadro.** O lede é o porquê, em uma ou duas frases, na língua de quem usa.

**Evita** a regra decorada que quebra no primeiro caso diferente.

## 4. Concreto antes do abstrato: *concreteness fading*
**Base.** Começar por casos concretos e chegar à forma geral.

**No quadro.** Cada passo tem um desenho de tela ou de caso real ("Café da Manhã" contra "cafe da manha"), com dado fictício e copy verdadeira.

**Evita** a definição abstrata que ninguém consegue aplicar.

## 5. Exemplo e não-exemplo: contraste
**Base.** Ensino de conceitos (Tennyson, Engelmann): o conceito se aprende pelo que é e pelo que não é; o melhor par difere em um traço só.

**No quadro.** `compare` põe casos-limite lado a lado ("B 12" contra "B12"); os vereditos põem o certo ao lado dos erros prováveis; o alcance diz onde a regra não vale.

**Evita** a generalização errada, quando o leitor aplica a regra onde ela não vale.

## 6. Poucos passos resolvidos: *worked example* e carga cognitiva
**Base.** Sweller e Cowan: quem começa aprende vendo o caso resolvido, e a memória de trabalho segura poucas coisas novas de uma vez.

**No quadro.** Três passos, um desenho cada, numerados na ordem em que a pessoa os vive.

**Evita** o fluxo completo que o leitor abandona na metade. O fluxo completo é da doc, em Mermaid.

## 7. Palavra e desenho juntos: Mayer
**Base.** Paivio e Mayer: palavra e imagem juntas ensinam mais; o rótulo fica junto do que nomeia; destaque só o que decide; tire o que não serve; não repita em texto o que o desenho diz.

**No quadro.** Rótulo dentro do desenho, legenda curta embaixo, negrito só na palavra que decide, nada decorativo.

**Evita** o desenho que ninguém sabe ler e o texto que repete o desenho.

## 8. Erros prováveis: *misconceptions*
**Base.** Dizer em voz alta o erro mais comum desarma o erro.

**No quadro.** Dois vereditos vermelhos com os erros que já aconteceram ou que a intuição sugere ("travar o Salvar", "renomear sozinho").

**Evita** a repetição do mesmo bug por quem não viu o primeiro.

## 9. Cor com significado fixo
**Base.** Gestalt (semelhança) e acessibilidade: cor consistente vira linguagem; a cor nunca é o único sinal.

**No quadro.** Verde certo, vermelho errado ou em uso, amarelo atenção, azul informação, cinza contexto, em todos os quadros. Todo selo colorido tem texto.

**Evita** o leitor daltônico, ou o quadro impresso em preto e branco, ficar sem a informação.

## 10. Lado a lado: comparação entre quadros
**Base.** Aprendizagem por comparação (Gentner): ver estruturas parecidas juntas revela o padrão.

**No quadro.** Todos os quadros têm a mesma anatomia e ficam lado a lado no canvas. O leitor reconhece a forma e vai direto à regra.

**Evita** cada quadro com uma gramática própria que precisa ser reaprendida.

## 11. Recuperação: o teste do leitor
**Base.** Efeito de teste (Roediger e Karpicke): tentar responder mostra o que ficou.

**No quadro.** Com o PNG só, um leitor sem contexto diz a regra, o porquê e o erro provável em 30 segundos.

**Evita** o quadro que o autor entende e o leitor não.

## 12. Linguagem clara e profissional
**Base.** Linguagem simples (*plain language*): palavra concreta, frase curta, voz ativa.

**No quadro.** Português com acento, sem humor, gíria, metáfora ou título-slogan. Título de passo afirma o que acontece.

**Evita** o quadro que envelhece com a piada do dia e o termo que só a conversa entendia.

## Checklist antes de publicar

- [ ] O título afirma a regra e o lede diz o porquê.
- [ ] Três passos (ou dois, ou quatro, com motivo), cada um com um desenho e uma legenda curta.
- [ ] Há exemplo e não-exemplo: os vereditos e, se couber, um `compare` ou o alcance.
- [ ] Nenhum path, símbolo, teste, contagem, SHA ou PR.
- [ ] A copy das telas é a do catálogo, e a afirmação foi conferida na doc e no código.
- [ ] O `render_check` passou, o PNG foi olhado e cabe numa tela.
- [ ] As cores seguem o mapa e todo selo colorido tem texto.
