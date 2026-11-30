# Axioma da página e do painel de ajuda

**Uma página dos docs é a tela explicada a quem está nela.** O título nomeia a tela, a abertura conta como ela funciona, cada seção responde uma pergunta que a pessoa tem com o que a responde, e cada fato mora num lugar só.

**O painel de ajuda é os docs abertos por cima da tela: abre no caminho que a tela guarda e se comporta como os docs, sem nunca tirar a pessoa da tela.**

As duas frases valem para qualquer página, no site do usuário e no manual do Admin. Não existe regra por tópico, por slug ou por módulo. Se uma página parece pedir uma, a página está errada, não a regra.

## O que decorre

1. **A página se lê sozinha.** Ela abre pelo "?", pela sidebar, pela busca ou por um link. Sem breadcrumb e com o cabeçalho do painel fixo ("Ajuda"), o título é o único lugar que diz do que ela fala. Por isso o título é o nome do assunto, nunca a função do texto ("Início rápido", "Guia completo", "Visão geral").
2. **Um tópico, uma página.** O que é a tela, as tarefas e as regras com o porquê ficam juntos. Duas páginas por tópico obrigavam a repetir e deixavam uma delas sem nome próprio.
3. **A abertura conta o funcionamento.** Antes do primeiro H2: o que a tela é, o que ela faz por você, como funciona (o que entra, o que o DietFlow faz, o que sai) e onde fica. Quem lê só a abertura sabe se está no lugar certo.
4. **A seção existe porque há uma pergunta.** Um H2 responde uma pergunta da pessoa ("como crio", "de onde vem esse número", "o que acontece se") e tem conteúdo que a responde. Uma frase não é seção.
5. **A ordem é a do trabalho.** Caminho comum, regra, casos especiais, o que fazer com o resultado, limites, consulta.
6. **A tela dá os nomes.** Rótulos, botões e mensagens aparecem como a tela os escreve, em negrito. Nome de código, decreto ou entrega nunca aparece.
7. **Um fato, um dono.** A regra é escrita na página dona, com o porquê, uma vez. As outras dizem o necessário para seguir e apontam.
8. **O link funciona nos dois lugares.** Link `/docs/...` navega dentro do painel; link para rota do app abre numa aba nova. A página não sabe se está no painel e não precisa saber.
9. **O vazio é dito.** Falta de dado, item fora do catálogo, ação indisponível: a página diz o que acontece, como a tela diz.
10. **Endereço que existiu não quebra.** Página que sai ou muda de pasta deixa redirect; um "?" pode ter guardado o caminho antigo.
11. **Navegação só mostra conteúdo.** Página sem conteúdo ("Em preparação") não entra na sidebar como se fosse capítulo.
