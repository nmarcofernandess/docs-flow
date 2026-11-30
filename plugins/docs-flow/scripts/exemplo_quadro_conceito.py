"""Exemplo resolvido do quadro de conceito: identidade de nome no acervo do DietFlow.

Uso: python3 exemplo_quadro_conceito.py <pasta de saída>
Copie este arquivo, troque o conteúdo e mantenha a forma: título que afirma a regra, uma frase de
porquê, três passos com um desenho cada, o certo e os erros prováveis, e onde a ideia vale.
"""
import os
import sys

# Copiado para fora do plugin: defina DOCS_FLOW_KIT com a pasta scripts/ do plugin.
sys.path.insert(0, os.environ.get('DOCS_FLOW_KIT', os.path.dirname(os.path.abspath(__file__))))
from concept_board import (arrow, board, button, buttons, column, compare, dialog, field, item, preview,  # noqa: E402
                           scope, screen, stack, verdicts, write)


def etapa(preview_title, actions):
    """A etapa de nome em uso: o campo editável, o status e o resultado que a ação grava."""
    body = stack(field('Nome', 'Arroz branco', 'Esse nome já está em uso', 'no'),
                 preview(preview_title, 'Arroz branco (v2)'), gap=12)
    return dialog('Nome em uso', body, buttons(*actions))


body = board(
    label='Identidade de nome',
    title='No acervo, um nome é de um item só',
    lede='Quem escolhe um item pelo nome precisa saber qual escolheu. Se o nome já está em uso, '
         'a pessoa escolhe outro; o sistema nunca decide por ela.',
    columns=[
        column(1, 'O que conta como o mesmo nome',
               stack(compare('Café da Manhã', 'cafe da manha', True, 'mesmo nome', 'outro nome'),
                     compare('Vitamina B-12', 'Vitamina B12', True, 'mesmo nome', 'outro nome'),
                     compare('Arroz  branco', 'Arroz branco', True, 'mesmo nome', 'outro nome'),
                     compare('B 12', 'B12', False, 'mesmo nome', 'outro nome')),
               'Acento, maiúscula, hífen e espaço repetido não contam. Um espaço no meio separa: '
               '"B 12" e "B12" são nomes diferentes.'),
        column(2, 'Nome em uso: a pessoa escolhe',
               stack(screen(field('Nome', 'Arroz branco', 'Nome em uso', 'no', focused=True), buttons(button('Salvar'))),
                     arrow('Salvar'),
                     etapa('Será salvo como', [button('Continuar editando', 'light'), button('Salvar')])),
               'O aviso aparece enquanto digita, mas **não trava o Salvar**. Ao salvar, a pessoa aceita a '
               'sugestão ou escreve outro nome.'),
        column(3, 'Arquivar libera o nome',
               stack(item('Arroz branco', 'Arquivado', muted=True),
                     item('Arroz branco', 'Ativo'),
                     arrow('Restaurar o arquivado'),
                     etapa('Será restaurado como', [button('Cancelar', 'light'), button('Restaurar')])),
               'Só o item ativo ocupa o nome. Restaurar um arquivado cujo nome voltou a ser usado pede outro '
               'nome, do mesmo jeito.'),
    ],
    verdicts=verdicts([(True, 'A pessoa escolhe o nome'),
                       (False, 'O sistema troca, funde ou renomeia sozinho'),
                       (False, 'Travar o Salvar porque o nome está em uso')]),
    scope=scope([('Nome único', 'Escolhido pelo nome na busca e no importar.',
                  ['Favorito', 'Receita', 'Alimento', 'Exame', 'Substância', 'Local', 'Plano', 'Perfil da agenda']),
                 ('Acha ou cria', 'Digitar o mesmo nome é escolher o mesmo item.', ['Medida caseira']),
                 ('Nome repete', 'Quem identifica é a data, o cadastro ou o horário.',
                  ['Registro do paciente', 'Paciente', 'Atendimento'])],
                weights=[2, 1, 1.3]),
)

if __name__ == '__main__':
    write(body, 'conceito-identidade-de-nome', sys.argv[1] if len(sys.argv) > 1 else '.', 'Conceito: identidade de nome')
