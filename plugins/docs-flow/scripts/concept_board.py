"""Kit do quadro de conceito: uma tela que lembra a ideia de um assunto, sem detalhe de construção.

Python 3, sem dependência. A medição e a foto usam o render_check.js desta pasta (Node + Playwright).
Modelo resolvido: exemplo_quadro_conceito.py, nesta pasta.

    import sys; sys.path.insert(0, '<caminho desta pasta>')
    from concept_board import *

    body = board(
        label='Identidade de nome',
        title='No acervo, um nome é de um item só',
        lede='Uma ou duas frases: a regra e o porquê, em linguagem de quem usa.',
        columns=[
            column(1, 'O que conta como o mesmo nome', stack(compare('Café', 'cafe', True)), 'Legenda curta.'),
            column(2, '...', ..., '...'),
            column(3, '...', ..., '...'),
        ],
        verdicts=verdicts([(True, 'O certo'), (False, 'O erro provável'), (False, 'Outro erro provável')]),
        scope=scope([('Vale aqui', 'Por quê.', ['Item A', 'Item B']), ('Não vale', 'Por quê.', ['Item C'])]),
    )
    write(body, 'conceito-identidade-de-nome', '<pasta de saída>', 'Conceito: identidade de nome')

Saída: <slug>.html (autocontido), <slug>.png (para olhar) e <slug>.dc.html (prancha do canvas Design).
Texto dos parâmetros aceita **negrito** e `código`; todo o resto é escapado.
"""
import html as _html
import json
import os
import re
import subprocess

__all__ = ['TONE', 'INK', 'MUTED', 'SOFT', 'LINE', 'PRIMARY', 'rich', 'icon', 'add_icon', 'stack', 'row', 'column', 'verdicts', 'scope', 'board',
           'tag', 'name', 'compare', 'arrow', 'button', 'buttons', 'field', 'preview', 'text', 'dialog', 'inline_confirm', 'screen',
           'item', 'record', 'toast', 'flow', 'page', 'artboard', 'write']

E = _html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
SANS = "font-family: Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;"
INK, MUTED, SOFT, LINE, BG = '#11181c', '#4b5563', '#6b7280', '#e5e7eb', '#f3f4f6'

# Uma cor, um significado, no quadro inteiro: (texto, fundo, borda).
TONE = {
    'ok': ('#178a4c', '#ecf9f0', '#86d6ba'),     # certo, livre, permitido
    'no': ('#a6393f', '#fff1f2', '#ffb0b4'),     # errado, recusado, em uso
    'warn': ('#795a00', '#fff7df', '#ffe086'),   # atenção, divergência
    'info': ('#1d4ed8', '#eef4ff', '#c7d7fe'),   # o que a pessoa vê, informação
    'out': ('#4b5563', '#f4f4f5', '#d4d4d8'),    # contexto, inativo
}
# Cores do app nos desenhos de tela (tema HeroUI do produto).
PRIMARY, DANGER, FIELD_RED = '#66cc8a', '#ff5861', '#d24950'

_ICON_PATH = {
    'warn': 'm21.73 18l-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3M12 9v4m0 4h.01',
    'info': 'M12 22a10 10 0 1 0 0-20a10 10 0 0 0 0 20m0-6v-4m0-4h.01',
    'refresh': 'M3 12a9 9 0 0 1 9-9a9.75 9.75 0 0 1 6.74 2.74L21 8m0-5v5h-5m5 4a9 9 0 0 1-9 9a9.75 9.75 0 0 1-6.74-2.74L3 16m5 0H3v5',
    'check': 'M20 6L9 17l-5-5',
    'x': 'M18 6L6 18M6 6l12 12',
}


def rich(t):
    s = E(str(t))
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong style="font-weight: 700;">\1</strong>', s)
    return re.sub(r'`(.+?)`', r'<code style="font-family: ui-monospace, Menlo, monospace; font-size: 0.92em; padding: 1px 5px; border-radius: 5px; background: #eef0f3;">\1</code>', s)


def add_icon(name, path_d):
    """Registra um ícone (o atributo d de um path 24x24, traço) para usar em icon(), dialog(), tag() e toast()."""
    _ICON_PATH[name] = path_d


def icon(name, color=SOFT, size=22):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" style="flex: none;"><path d="{_ICON_PATH[name]}" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# ─────────────────────────── composição

def stack(*parts, gap=14):
    return f'<div style="display: flex; flex-direction: column; gap: {gap}px; min-width: 0;">{"".join(parts)}</div>'


def row(*parts, gap=10, align='center'):
    return f'<div style="display: flex; flex-wrap: wrap; align-items: {align}; gap: {gap}px; min-width: 0;">{"".join(parts)}</div>'


def column(n, title, drawing, caption):
    """Um passo da ideia: número, título que afirma, um desenho e uma legenda de uma ou duas frases."""
    # Subgrid: título, desenho e legenda de todas as colunas ficam nas mesmas linhas, mesmo quando um título quebra.
    return (f'<div style="background: #fff; border-radius: 20px; box-shadow: 0 2px 10px rgb(0 0 0 / 0.06), 0 0 1px rgb(0 0 0 / 0.3); '
            f'padding: 28px 30px; grid-row: span 3; display: grid; grid-template-rows: subgrid; row-gap: 22px; min-width: 0;">'
            f'<div style="display: flex; align-items: flex-start; gap: 14px;">'
            f'<span style="width: 40px; height: 40px; border-radius: 12px; background: {INK}; color: #fff; font-size: 20px; font-weight: 700; '
            f'display: inline-flex; align-items: center; justify-content: center; flex: none;">{n}</span>'
            f'<span style="padding-top: 4px; font-size: 26px; line-height: 32px; font-weight: 700;">{E(title)}</span></div>'
            f'<div style="flex: 1; display: flex; flex-direction: column; gap: 14px; justify-content: center; min-width: 0;">{drawing}</div>'
            f'<p style="margin: 0; font-size: 18px; line-height: 27px; color: {MUTED};">{rich(caption)}</p></div>')


def verdicts(items):
    """O certo e os erros prováveis: [(True, texto), (False, texto), ...]. Três é o normal."""
    cells = []
    for ok, text in items:
        fg, bg, bd = TONE['ok' if ok else 'no']
        cells.append(
            f'<div style="display: flex; align-items: center; gap: 14px; padding: 18px 22px; border-radius: 16px; background: {bg}; border: 2px solid {bd};">'
            f'<span style="width: 34px; height: 34px; border-radius: 9999px; background: {fg}; display: inline-flex; align-items: center; justify-content: center; flex: none;">'
            f'{icon("check" if ok else "x", "#ffffff", 18)}</span>'
            f'<span style="font-size: 20px; line-height: 28px; font-weight: 600; color: {INK};">{rich(text)}</span></div>')
    return f'<div style="display: grid; grid-template-columns: repeat({len(items)}, minmax(0, 1fr)); gap: 24px;">{"".join(cells)}</div>'


def scope(groups, weights=None):
    """Onde a ideia vale e onde não: [(título, por quê, [itens]), ...]."""
    w = weights or [max(1, len(g[2])) ** 0.5 for g in groups]
    tpl = ' '.join(f'minmax(0, {x:.2f}fr)' for x in w)
    cells = []
    for title, rule, items in groups:
        chips = ''.join(f'<span style="display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border-radius: 9999px; '
                        f'background: #f4f4f5; font-size: 15px; font-weight: 500; white-space: nowrap;">{E(i)}</span>' for i in items)
        cells.append(
            f'<div style="display: flex; flex-direction: column; gap: 10px; padding: 20px 22px; border-radius: 16px; background: #fff; border: 1px solid {LINE};">'
            f'<div style="display: flex; flex-direction: column; gap: 2px;"><span style="font-size: 20px; line-height: 28px; font-weight: 700;">{E(title)}</span>'
            f'<span style="font-size: 16px; line-height: 24px; color: {MUTED};">{rich(rule)}</span></div>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 8px;">{chips}</div></div>')
    return f'<div style="display: grid; grid-template-columns: {tpl}; gap: 24px;">{"".join(cells)}</div>'


def board(label, title, lede, columns, verdicts=None, scope=None):
    """O quadro inteiro, 1920 px de largura. Três colunas é o normal; duas ou quatro quando a ideia pede."""
    n = len(columns)
    parts = [
        f'<div style="display: flex; flex-direction: column; gap: 12px;">'
        f'<span style="font-size: 14px; line-height: 18px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: {SOFT};">Conceito · {E(label)}</span>'
        f'<h1 style="margin: 0; font-size: 56px; line-height: 64px; font-weight: 700; letter-spacing: -0.02em;">{E(title)}</h1>'
        f'<p style="margin: 0; max-width: 1500px; font-size: 24px; line-height: 34px; color: #374151;">{rich(lede)}</p></div>',
        f'<div style="display: grid; grid-template-columns: repeat({n}, minmax(0, 1fr)); grid-template-rows: auto 1fr auto; column-gap: 24px; row-gap: 0;">{"".join(columns)}</div>',
    ]
    if verdicts:
        parts.append(verdicts)
    if scope:
        parts.append(scope)
    return (f'<div class="board" style="width: 1920px; box-sizing: border-box; padding: 56px 72px; display: flex; flex-direction: column; gap: 32px; '
            f'background: {BG}; color: {INK}; {SANS}">{"".join(parts)}</div>')


# ─────────────────────────── desenhos (o mínimo de tela que mostra a ideia)

def tag(text, tone='out', icon_name=None):
    """Selo com texto; icon_name põe um ícone antes (por exemplo a origem: Sistema, Meu conteúdo)."""
    fg, bg, bd = TONE[tone]
    ic = icon(icon_name, fg, 15) if icon_name else ''
    return (f'<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 6px; height: 28px; padding: 0 12px; border-radius: 9999px; background: {bg}; '
            f'color: {fg}; border: 1.5px solid {bd}; font-size: 14px; font-weight: 600; white-space: nowrap;">{ic}{E(text)}</span>')


def name(text):
    """Um valor como a pessoa digitou (espaços preservados)."""
    return (f'<span style="display: inline-flex; align-items: center; height: 40px; padding: 0 14px; border-radius: 10px; background: #fff; '
            f'border: 1.5px solid #d1d5db; font-size: 17px; font-weight: 500; white-space: pre;">{E(text)}</span>')


def compare(a, b, same, yes='mesmo', no='diferente', tone=None):
    """Dois valores lado a lado com = ou ≠ e o veredito. Por padrão = é verde e ≠ é vermelho;
    tone='out' (ou 'info') pinta neutro quando a diferença é o comportamento certo (a cópia não segue a origem)."""
    t = tone or ('ok' if same else 'no')
    fg = TONE[t][0]
    return (f'<div style="display: grid; grid-template-columns: auto 28px auto 1fr; align-items: center; gap: 10px;">'
            f'{name(a)}<span style="font-size: 26px; font-weight: 700; color: {fg}; text-align: center;">{"=" if same else "≠"}</span>{name(b)}'
            f'<span style="justify-self: end;">{tag(yes if same else no, t)}</span></div>')


def arrow(text=None):
    """Passagem de um estado para o outro; o texto diz o gesto (Salvar, Restaurar, Abrir em outra aba)."""
    t = f'<span>{E(text)}</span>' if text else ''
    return (f'<div style="display: flex; align-items: center; gap: 10px; color: {SOFT}; font-size: 15px; font-weight: 600;">'
            f'<svg width="24" height="30" viewBox="0 0 24 30" aria-hidden="true" style="flex: none;"><path d="M12 2v22m-7-7l7 7l7-7" fill="none" '
            f'stroke="#9ca3af" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>{t}</div>')


def button(text, kind='primary', disabled=False):
    st = {
        'primary': f'background: {PRIMARY}; color: #ffffff;',
        'danger': f'background: {DANGER}; color: {INK};',
        'light': f'background: transparent; color: {INK};',
        'neutral': f'background: #f4f4f5; color: {INK};',
        'light-danger': f'background: transparent; color: {FIELD_RED};',   # Sair sem salvar
        'flat-danger': f'background: #ffeaeb; color: {FIELD_RED};',        # Descartar
    }[kind]
    op = ' opacity: 0.45;' if disabled else ''
    return (f'<span style="display: inline-flex; align-items: center; justify-content: center; height: 40px; padding: 0 16px; border-radius: 12px; '
            f'{st}{op} font-size: 14px; font-weight: 500; white-space: nowrap;">{E(text)}</span>')


def buttons(*items, left=None):
    """Ações à direita; left é a ação terciária à esquerda (Descartar e carregar o salvo, Substituir)."""
    lft = f'<div style="display: flex; gap: 8px; margin-right: auto;">{left}</div>' if left else ''
    return f'<div style="display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 8px;">{lft}{"".join(items)}</div>'


def field(label, value, hint=None, tone='no', focused=False, required=True, placeholder=False):
    """Campo com rótulo fora e acima e a dica sob o controle (description do HeroUI).
    placeholder=True mostra value em cinza, como o texto que aparece no campo vazio."""
    bd = PRIMARY if focused else '#e4e4e7'
    star = f' <span style="color: {FIELD_RED};">*</span>' if required else ''
    h = f'<span style="font-size: 13px; line-height: 18px; color: {TONE[tone][0]};">{E(hint)}</span>' if hint else ''
    v = E(value) if value else '&nbsp;'
    return (f'<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0;">'
            f'<span style="font-size: 13px; font-weight: 500;">{E(label)}{star}</span>'
            f'<div style="display: flex; align-items: center; height: 40px; padding: 0 12px; border-radius: 12px; border: 2px solid {bd}; background: #fff; '
            f'box-sizing: border-box; font-size: 15px; white-space: pre;{" color: #a1a1aa;" if placeholder else ""}">{v}</div>{h}</div>')


def preview(title, value):
    """O resultado que a ação vai gravar ("Será salvo como", "Fica assim")."""
    return (f'<div style="display: flex; flex-direction: column; gap: 8px;"><span style="font-size: 14px; font-weight: 600;">{E(title)}</span>'
            f'<div style="padding: 10px 14px; border-radius: 12px; background: #f4f4f5; font-size: 15px; font-weight: 600;">{E(value)}</div></div>')


def text(t, size=15, color=None):
    return f'<p style="margin: 0; font-size: {size}px; line-height: 1.5; color: {color or "#374151"};">{rich(t)}</p>'


def dialog(title, body, actions='', icon_name='warn', width=460, icon_color=None):
    """Janela (BaseModal): ícone (cinza por padrão), título, corpo e ações."""
    ic = icon(icon_name, icon_color or SOFT) if icon_name else ''
    return (f'<div style="width: {width}px; max-width: 100%; box-sizing: border-box; border-radius: 16px; background: #fff; '
            f'box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.12), 0 8px 10px -6px rgb(0 0 0 / 0.08), 0 0 1px rgb(0 0 0 / 0.3); display: flex; flex-direction: column;">'
            f'<div style="display: flex; align-items: center; gap: 12px; padding: 20px 24px 8px;">{ic}<span style="font-size: 18px; line-height: 26px; font-weight: 600;">{E(title)}</span></div>'
            f'<div style="padding: 8px 24px 16px; display: flex; flex-direction: column; gap: 12px;">{body}</div>'
            + (f'<div style="padding: 4px 24px 20px;">{actions}</div>' if actions else '') + '</div>')


def inline_confirm(window_title, question, actions, icon_name='warn', height=300):
    """O aviso dentro da própria janela (inlineConfirmation): o formulário fica apagado atrás e a pergunta ocupa a janela."""
    lines = ''.join(f'<div style="height: 12px; border-radius: 6px; background: #e5e7eb; width: {w}%;"></div>' for w in (92, 70, 84, 60, 76))
    return (f'<div style="position: relative; height: {height}px; border-radius: 16px; background: #fff; overflow: hidden; '
            f'box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.12), 0 0 1px rgb(0 0 0 / 0.3);">'
            f'<div style="padding: 20px 24px; display: flex; flex-direction: column; gap: 14px; filter: blur(1.5px);">'
            f'<span style="font-size: 18px; font-weight: 600;">{E(window_title)}</span>{lines}</div>'
            f'<div style="position: absolute; inset: 0; background: rgb(255 255 255 / 0.86); display: flex; flex-direction: column; align-items: center; '
            f'justify-content: center; gap: 14px; padding: 20px; text-align: center;">{icon(icon_name, SOFT, 36)}'
            f'<span style="font-size: 18px; line-height: 26px; font-weight: 600;">{E(question)}</span>'
            f'<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 8px;">{actions}</div></div></div>')


def screen(*parts, title=None):
    """Um pedaço de tela do app (ficha, editor, lista), em fundo claro."""
    t = f'<span style="font-size: 16px; font-weight: 600;">{E(title)}</span>' if title else ''
    return (f'<div style="display: flex; flex-direction: column; gap: 12px; padding: 18px 20px; border-radius: 14px; background: #f9fafb; '
            f'border: 1px solid {LINE};">{t}{"".join(parts)}</div>')


def item(name_text, state=None, tone='ok', muted=False, check=None, sub=None):
    """Uma linha de lista com o estado à direita (Ativo, Arquivado, Importado...).
    check=False desenha a bolinha vazia; check=True, a bolinha marcada e o nome riscado a 60% (tarefa concluída).
    sub é a linha de apoio sob o nome (data, recorrência)."""
    if check is not None:
        mark = (f'<span style="width: 22px; height: 22px; border-radius: 9999px; background: {PRIMARY}; display: inline-flex; align-items: center; justify-content: center; flex: none;">{icon("check", "#ffffff", 14)}</span>'
                if check else '<span style="width: 22px; height: 22px; border-radius: 9999px; border: 2px solid #a1a1aa; box-sizing: border-box; flex: none;"></span>')
        deco = 'text-decoration: line-through; opacity: 0.6;' if check else ''
        s = f'<span style="font-size: 14px; color: {SOFT}; {deco}">{E(sub)}</span>' if sub else ''
        st = ''
        if state:
            fg, bg, _ = TONE[tone]
            st = f'<span style="font-size: 13px; font-weight: 600; padding: 2px 10px; border-radius: 9999px; background: {bg}; color: {fg};">{E(state)}</span>'
        return (f'<div style="display: flex; align-items: center; gap: 14px; min-height: 56px; padding: 6px 18px; border-radius: 12px; background: #fff; border: 1px solid {LINE};">'
                f'{mark}<span style="flex: 1; display: flex; flex-direction: column; gap: 2px; min-width: 0;"><span style="font-size: 17px; font-weight: 600; {deco}">{E(name_text)}</span>{s}</span>{st}</div>')
    color = '#9ca3af' if muted else INK
    st = ''
    if state:
        fg, bg, _ = TONE['out' if muted else tone]
        st = f'<span style="font-size: 13px; font-weight: 600; padding: 2px 10px; border-radius: 9999px; background: {bg}; color: {fg};">{E(state)}</span>'
    s = f'<span style="font-size: 14px; color: {SOFT};">{E(sub)}</span>' if sub else ''
    return (f'<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 52px; padding: 6px 18px; '
            f'border-radius: 12px; background: #fff; border: 1px solid {LINE};"><span style="display: flex; flex-direction: column; gap: 2px; min-width: 0;">'
            f'<span style="font-size: 17px; font-weight: 600; color: {color};">{E(name_text)}</span>{s}</span>{st}</div>')


def record(day, month, title, sub=None, state=None, tone='ok', selected=None):
    """Card de registro do paciente: o bloco da data clínica, o título e a linha de apoio.
    selected=False/True desenha a bolinha de escolha (janela de importar); state é o selo à direita."""
    radio = ''
    if selected is not None:
        radio = (f'<span style="width: 20px; height: 20px; border-radius: 9999px; box-sizing: border-box; flex: none; '
                 + (f'border: 6px solid {PRIMARY};' if selected else 'border: 2px solid #a1a1aa;') + '"></span>')
    st = ''
    if state:
        fg, bg, _ = TONE[tone]
        st = f'<span style="font-size: 13px; font-weight: 600; padding: 2px 10px; border-radius: 9999px; background: {bg}; color: {fg}; white-space: nowrap;">{E(state)}</span>'
    s = f'<span style="font-size: 14px; color: {SOFT};">{E(sub)}</span>' if sub else ''
    bd = f'2px solid {PRIMARY}' if selected else f'1px solid {LINE}'
    return (f'<div style="display: flex; align-items: center; gap: 14px; padding: 10px 16px; border-radius: 12px; background: #fff; border: {bd};">{radio}'
            f'<span style="display: inline-flex; flex-direction: column; align-items: center; justify-content: center; min-width: 52px; height: 48px; padding: 0 8px; box-sizing: border-box; border-radius: 10px; white-space: nowrap; '
            f'background: #f4f4f5; flex: none;"><span style="font-size: 20px; line-height: 22px; font-weight: 700;">{E(day)}</span>'
            f'<span style="font-size: 11px; line-height: 14px; color: {SOFT}; text-transform: uppercase;">{E(month)}</span></span>'
            f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px; min-width: 0;"><span style="font-size: 17px; font-weight: 600;">{E(title)}</span>{s}</span>{st}</div>')


def toast(tone, title, desc=None, action=None):
    """Aviso (toast) no tom do resultado: ok, no, warn ou info. action é o rótulo do botão do aviso (Desfazer)."""
    fg, bg, bd = TONE[tone]
    ic = {'ok': 'check', 'no': 'x', 'warn': 'warn', 'info': 'info', 'out': 'info'}[tone]
    d = f'<span style="font-size: 14px; line-height: 20px; color: {fg}; opacity: 0.85;">{E(desc)}</span>' if desc else ''
    return (f'<div style="display: flex; align-items: flex-start; gap: 12px; padding: 14px 16px; border-radius: 12px; background: {bg}; border: 1px solid {bd}; '
            f'color: {fg}; box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.08);">{icon(ic, fg, 20)}'
            f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px; min-width: 0;"><span style="font-size: 15px; line-height: 21px; font-weight: 600;">{E(title)}</span>{d}</span>'
            + (f'<span style="align-self: center; padding: 6px 12px; border-radius: 10px; border: 1.5px solid {bd}; background: #ffffff; font-size: 14px; font-weight: 600; white-space: nowrap;">{E(action)}</span>' if action else '')
            + '</div>')


def flow(*steps):
    """Sequência curta de caixas (até 4), da esquerda para a direita: [(título, detalhe, tom), ...]."""
    boxes = []
    for i, (t, d, tone) in enumerate(steps):
        fg, bg, bd = TONE[tone]
        boxes.append(f'<div style="flex: 1; min-width: 0; padding: 12px 14px; border-radius: 12px; background: {bg}; border: 1.5px solid {bd};">'
                     f'<div style="font-size: 15px; font-weight: 700; color: {fg};">{E(t)}</div>'
                     + (f'<div style="font-size: 14px; line-height: 20px; color: {MUTED};">{rich(d)}</div>' if d else '') + '</div>')
        if i < len(steps) - 1:
            boxes.append('<span style="align-self: center; color: #9ca3af; font-size: 22px; font-weight: 700;">→</span>')
    return f'<div style="display: flex; align-items: stretch; gap: 8px;">{"".join(boxes)}</div>'


# ─────────────────────────── saída

def page(body, title):
    """Documento autocontido: sem fonte web, imagem remota nem script."""
    return (f'<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<title>{E(title)}</title>\n'
            f'<style>body{{margin:0;background:{BG}}}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n')


def artboard(body, title, height):
    """Prancha do canvas Design do Claude (.dc.html), com a altura medida."""
    inner = body.replace('<div class="board" style="width: 1920px;', f'<div class="board" style="width: 1920px; height: {height}px;', 1)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{E(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap">
<style>body{{margin:0}}</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1920,"height":{height}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''


def write(body, slug, out_dir, title, make_artboard=True):
    """Grava <slug>.html, confere com o render_check (mede, fotografa, acusa vazamento e requisição externa)
    e grava <slug>.dc.html com a altura medida. Devolve o resultado do render_check."""
    os.makedirs(out_dir, exist_ok=True)
    html_path = os.path.join(out_dir, f'{slug}.html')
    png_path = os.path.join(out_dir, f'{slug}.png')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(page(body, title))
    out = subprocess.run(['node', os.path.join(HERE, 'render_check.js'), html_path, png_path, '1920'], capture_output=True, text=True)
    lines = [ln for ln in out.stdout.strip().splitlines() if ln.startswith('{')]
    if not lines:
        raise RuntimeError(f'render_check falhou: {out.stderr.strip()[-400:]}')
    info = json.loads(lines[-1])
    if out.returncode != 0:
        raise RuntimeError(f'render_check reprovou {html_path}: {info}')
    if make_artboard:
        with open(os.path.join(out_dir, f'{slug}.dc.html'), 'w', encoding='utf-8') as f:
            f.write(artboard(body, title, info['height']))
    print(f'{slug}: {info} -> {html_path}, {png_path}')
    return info
