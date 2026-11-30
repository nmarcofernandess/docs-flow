"""Exemplo resolvido de visual card: identidade de nome (spec 169), resumida em um card.

Rodar:  python3 exemplo_visual_card.py exemplo.html && node render_check.js exemplo.html exemplo.png
Cada seção tem um comentário com a pergunta do leitor que ela responde.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from visual_card import *  # noqa: E402,F403

out = sys.argv[1] if len(sys.argv) > 1 else 'exemplo.html'

html = card(
    topic='Identidade de nome',
    title='Dois itens do acervo têm o mesmo nome quando têm a mesma chave, e quem decide é o banco',
    lede='Ao fim deste card você sabe o que conta como o mesmo nome, quem recusa, o que a pessoa vê e '
         'como acrescentar um cadastro novo à regra.',
    sha='155574fe45',
    sections=[
        # "Qual é a regra e por que ela existe?"  (organizador prévio)
        rule('Um item ativo do acervo tem nome único no seu universo pela chave `nameKey`; o índice único do banco recusa o repetido.',
             'O nome é o jeito de a pessoa escolher o item numa lista. Se duas linhas iguais aparecem, ela não sabe qual escolher. '
             'A conferência na tela ajuda, mas só a transação e o índice decidem.',
             laws=['escrita-decidida-no-commit', 'entrada-invalida-volta-estruturada']),

        # "Que palavras eu preciso saber antes?"  (pré-treino)
        section('Os termos', glossary([
            ['Acervo', 'O que a pessoa cadastra para reutilizar: Favorito, Receita, Alimento, Exame, Substância, Local, Plano.'],
            ['`nameKey`', 'O nome sem acento, em minúsculas, sem hífen nem caractere invisível, com espaços colapsados.'],
            ['Universo', 'Onde o nome precisa ser único: o dono, e às vezes o módulo.'],
        ])),

        # "O que conta como o mesmo nome?"  (exemplos e não-exemplos, casos-limite)
        section('O que conta como o mesmo nome', pairs([
            ['Café da manhã', 'cafe da manha', True, 'acento e maiúsculas não contam'],
            ['Vitamina B-12', 'Vitamina B12', True, 'o hífen sai da chave'],
            ['B 12', 'B12', False, 'o espaço separa'],
            ['Dieta 50%', 'Dieta 500', False, '`%` é texto, não curinga'],
        ])),

        # "O que mudou?"  (contraste antes × agora)
        section('Preto no branco', before_after([
            ['Criar um Exame com o nome de um arquivado', 'Recusava com `DUPLICATE_EXAM_ARCHIVED`.', '**Passa.** Arquivar libera o nome; o conflito aparece no Restaurar.'],
            ['Substância própria com o mesmo nome em outra categoria', 'Coexistia.', '**Conflita** (D-545): a categoria saiu da chave.'],
        ])),

        # "Por que a tela não basta?"  (fluxo + princípios)
        section('Quem decide', flow([
            ['Dica na tela', 'ajuda, nunca bloqueia', 'info'],
            ['`checkName` na transação', 'devolve `NAME_CONFLICT`', 'dark'],
            ['Índice único', 'recusa a corrida', 'dark'],
            ['Etapa de nome em uso', 'a pessoa escolhe', 'ok'],
        ], cap='Da esquerda para a direita, cada camada é mais forte que a anterior; só as duas escuras decidem.'),
            principles([
                ['A tela orienta', 'A dica pode estar desatualizada; por isso ela nunca bloqueia o Salvar.'],
                ['O commit decide', 'A conferência e a gravação acontecem na mesma transação.'],
                ['Nada some sozinho', 'Em conflito, a pessoa vê a sugestão e escolhe.'],
            ])),

        # "Como fica na tela?"  (exemplo e não-exemplo)
        section('Certo e errado', verdicts([
            ['ok', 'Etapa dentro da ficha', 'O campo com o nome tentado e "Será salvo como (v2)"; Salvar grava a escolha.'],
            ['no', 'Toast "Nome em uso"', 'Some sozinho e não deixa a pessoa resolver; saiu na fatia 4.'],
        ])),

        # "Em que ordem a migration entra?"  (linha do tempo)
        section('A migration em três passos', timeline([
            ['Expandir', 'Coluna anulável, backfill e índices novos ao lado dos antigos.', 'info'],
            ['Migrar', 'Todo writer passa a gravar a chave.', 'warn'],
            ['Contrair', '`NOT NULL`, e saem os índices antigos.', 'ok'],
        ])),

        # "O que acontece quando eu salvo?"  (passo a passo com quem age)
        section('O caminho de um Salvar', lanes([
            ['Pessoa', 'Digita o nome. A dica "Nome em uso" aparece, mas não bloqueia o Salvar.'],
            ['Servidor', 'Na transação, `checkName` lê os ativos do universo pela chave.'],
            ['Tela', 'Se o nome está em uso, abre a etapa com o campo e "Será salvo como (v2)".'],
            ['Banco', 'Se dois salvarem juntos, o índice recusa o segundo; a tela pede nova confirmação.'],
        ])),

        # "Como eu decido num caso novo?"  (transferência)
        section('Como decidir num cadastro novo', decision_tree([
            ['A pessoa escolhe esse item pelo nome numa lista?', [
                ['Não', 'Fica fora da regra (registro, paciente, evento).'],
                ['Sim', 'É acervo: siga para a próxima pergunta.'],
            ]],
            ['Digitar o mesmo nome deve escolher o item existente?', [
                ['Sim', 'É vocabulário: uma porta de acha-ou-cria, sem (vN).'],
                ['Não', 'Declare a política em `NAME_POLICIES` e crie o índice parcial sobre `nameKey`.'],
            ]],
        ])),

        # "Onde está a verdade?" "O que impede de quebrar?" "O que eu não devo fazer?"  (ancoragem)
        section('Onde mora e o que segura',
                owners([
                    ['A regra e a tabela por cadastro', '`.context/patterns/identidade-de-nome.yaml`'],
                    ['A chave, as políticas e o reconhecedor', '`src/lib/naming/README.md`'],
                ]),
                holds([
                    ['`policies.test.ts`', 'aviso, conferência, sugestão e índice concordam por cadastro'],
                    ['`npm run check:name-key`', 'a chave do TS igual à gravada, linha a linha'],
                ]),
                donts([
                    'Comparar nome com `ILIKE` ou `mode: insensitive`: `%` e `_` viram curinga.',
                    'Renomear sozinho quando o nome colide: a pessoa decide na etapa.',
                ])),

        # "O que ainda falta?"  (honestidade)
        section('O que falta', gaps([
            ['Censo e data-fix em PROD', 'spec 115', 'promoção dev → stage'],
        ])),
    ],
    evidence='Exemplo do kit; nomes e casos ilustrativos. Afirmações conferidas em `origin/dev` 155574fe45: `.context/patterns/identidade-de-nome.yaml`, '
             '`src/lib/naming/README.md`, `src/lib/naming/__tests__/policies.test.ts`.',
)
write(html, out)
