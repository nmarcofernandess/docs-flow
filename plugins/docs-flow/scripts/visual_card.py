"""Kit do visual card "Como funciona" do DietFlow: HTML autocontido, sem dependência externa.

Uso, num script do card (modelo resolvido: exemplo_visual_card.py, nesta pasta):

    import sys; sys.path.insert(0, '<caminho desta pasta>')
    from visual_card import *

    html = card(
        topic='Identidade de nome',
        title='O mesmo nome é a mesma chave, e o banco decide',
        lede='Uma frase que diz o que o leitor vai saber ao fim do card.',
        sections=[
            rule('A regra em uma frase.', 'O porquê: o princípio de onde ela nasce.', laws=['escrita-decidida-no-commit']),
            section('Preto no branco', table(['Situação', 'Antes', 'Agora'], [[...], [...]])),
            section('Como decidir num caso novo', decision_tree([...])),
        ],
        evidence='Conferido em `origin/dev` abc1234567: `src/...`, `.context/...`.',
        sha='abc1234567',
    )
    write(html, 'docs/<dono>/como-funciona-<assunto>.html')

Depois: node render_check.js <html> <png>  (nesta pasta; mede, fotografa e acusa vazamento e requisição externa).

Texto dos parâmetros aceita **negrito** e `código` (função rich). Todo o resto é escapado.
"""
import html as _html
import re

E = _html.escape
MONO = "font-family: 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace;"
SANS = "font-family: Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;"
CARD = ('background: #ffffff; border-radius: 16px; box-shadow: 0px 0px 5px 0px rgb(0 0 0 / 0.02), '
        '0px 2px 10px 0px rgb(0 0 0 / 0.06), 0px 0px 1px 0px rgb(0 0 0 / 0.3);')

# Uma cor, um significado, no card inteiro. Nunca usar cor só para enfeitar.
TONE = {
    'ok':   ('#ecf9f0', '#b6e3c4', '#306142'),   # certo, permitido, livre, entregue
    'no':   ('#fff5f5', '#ffd2d4', '#a6393f'),   # errado, recusado, proibido
    'warn': ('#fff7df', '#ffe086', '#795a00'),   # atenção, pendente, risco
    'info': ('#eef4ff', '#c7d7fe', '#1d4ed8'),   # navegador, tela, o que a pessoa vê
    'dark': ('#11181c', '#11181c', '#ffffff'),   # servidor, banco, a regra
    'out':  ('#f3f4f6', '#d1d5db', '#374151'),   # neutro, contexto
}


def rich(t):
    """Escapa o texto e aplica só **negrito** e `código`."""
    o = E(str(t))
    o = re.sub(r'\*\*(.+?)\*\*', r'<b style="font-weight: 600;">\1</b>', o)
    o = re.sub(r'`(.+?)`', lambda m: f'<code style="{MONO} font-size: 0.88em;">{m.group(1)}</code>', o)
    return o


def label(t, color='#6b7280'):
    return (f'<span style="font-size: 12px; line-height: 16px; font-weight: 600; letter-spacing: 0.08em; '
            f'text-transform: uppercase; color: {color};">{E(t)}</span>')


def pill(text, tone='out'):
    bg, bd, fg = TONE[tone]
    return (f'<span style="display: inline-flex; align-items: center; height: 24px; padding: 0 10px; border-radius: 9999px; '
            f'align-self: flex-start; background: {bg}; color: {fg}; border: 1px solid {bd}; font-size: 12px; font-weight: 600; '
            f'white-space: nowrap;">{E(text)}</span>')


def caption(t):
    return f'<span style="font-size: 14px; line-height: 21px; color: #6b7280;">{rich(t)}</span>'


def text(t):
    """Um parágrafo. Prefira tabela, fluxo ou árvore; texto corrido é o último recurso."""
    return f'<p style="margin: 0; font-size: 17px; line-height: 27px; color: #374151;">{rich(t)}</p>'


def code(t):
    return (f'<div style="{MONO} font-size: 14px; line-height: 21px; padding: 12px 14px; border-radius: 10px; '
            f'background: #11181c; color: #e5e7eb; white-space: pre-wrap; word-break: break-word;">{E(t)}</div>')


def grid(items, cols=2, gap=20):
    return (f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: {gap}px; align-items: start;">'
            + ''.join(items) + '</div>')


# ─────────────────────────── estrutura do card

def card(topic, title, lede, sections, evidence='', sha='', status='Vale hoje em dev', width=1920):
    """O card inteiro, autocontido. `status` vira o selo do topo; use None para não ter selo."""
    badge = pill(status, 'ok') if status else ''
    meta = f'DietFlow · como funciona · {E(topic)}' + (f' · dev {E(sha)}' if sha else '')
    foot = (f'<footer style="padding-top: 16px; border-top: 1px solid #d1d5db; {MONO} font-size: 12px; line-height: 19px; '
            f'color: #6b7280;">{rich(evidence)}</footer>' if evidence else '')
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Como funciona: {E(topic)}</title>
<style>
:root {{ color-scheme: light; }}
body {{ margin: 0; background: #e5e7eb; color: #11181c; {SANS} }}
a {{ color: #306142; }}
.top {{ position: sticky; top: 0; z-index: 10; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 18px; padding: 12px 16px; background: #11181c; color: #f9fafb; font-size: 14px; }}
.top label {{ display: inline-flex; align-items: center; gap: 6px; cursor: pointer; }}
.wrap {{ overflow-x: auto; }}
.board {{ width: {width}px; margin: 24px auto; box-shadow: 0 2px 12px rgb(0 0 0 / 0.12); }}
</style>
</head>
<body>
<div class="top"><b>{meta}</b><label><input type="checkbox" id="fit" checked> Ajustar à largura</label></div>
<div class="wrap"><div class="board">
<main style="box-sizing: border-box; padding: 64px 72px; display: flex; flex-direction: column; gap: 40px; background: #f3f4f6;">
  <header style="display: flex; flex-direction: column; gap: 16px;">
    <div style="display: flex; align-items: center; gap: 12px;">{label('Como funciona · ' + topic)}{badge}</div>
    <h1 style="margin: 0; max-width: 1700px; font-size: 46px; line-height: 56px; font-weight: 700; letter-spacing: -0.015em;">{rich(title)}</h1>
    <p style="margin: 0; max-width: 1700px; font-size: 22px; line-height: 32px; color: #374151;">{rich(lede)}</p>
  </header>
  {''.join(sections)}
  {foot}
</main>
</div></div>
<script>
(function () {{
  var boards = document.querySelectorAll('.board'), fit = document.getElementById('fit');
  function apply() {{
    var avail = Math.max(320, document.documentElement.clientWidth - 32);
    var z = fit.checked ? Math.min(1, avail / {width}) : 1;
    boards.forEach(function (b) {{ b.style.zoom = z; }});
  }}
  fit.addEventListener('change', apply); window.addEventListener('resize', apply); apply();
}})();
</script>
</body>
</html>
'''


def section(title, *parts, sub=None):
    """Seção com título (h2) e um cartão branco. O título diz do que a seção trata, sem slogan."""
    s = f'<p style="margin: 0; font-size: 16px; line-height: 24px; color: #4b5563;">{rich(sub)}</p>' if sub else ''
    return f'''<section style="display: flex; flex-direction: column; gap: 14px;">
    <h2 style="margin: 0; font-size: 26px; line-height: 34px; font-weight: 700;">{rich(title)}</h2>{s}
    <div style="{CARD} padding: 32px 36px; display: flex; flex-direction: column; gap: 22px;">{''.join(parts)}</div>
  </section>'''


def rule(rule_text, why, laws=None):
    """O organizador prévio: a regra em uma frase e o porquê. Vai logo depois do cabeçalho."""
    n = (f'<code style="{MONO} font-size: 14px; color: #86d6ba;">{E(" · ".join(laws))}</code>' if laws else '')
    return f'''<div style="display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 28px; padding: 28px 32px; border-radius: 16px; background: #11181c; color: #f9fafb;">
      <div style="display: flex; flex-direction: column; gap: 10px;">{label('A regra', '#9ca3af')}{n}<span style="font-size: 26px; line-height: 36px; font-weight: 600;">{rich(rule_text)}</span></div>
      <div style="display: flex; flex-direction: column; gap: 10px;">{label('Por que existe', '#9ca3af')}<span style="font-size: 17px; line-height: 27px; color: #d1d5db;">{rich(why)}</span></div>
    </div>'''


# ─────────────────────────── conteúdo

def table(head, rows, widths=None):
    """Tabela legível: cabeçalho em versalete, linhas separadas, quebra de palavra longa."""
    cols = ''.join(f'<col style="width: {w};">' for w in widths) if widths else ''
    th = ''.join(f'<th style="padding: 8px 12px; text-align: left; font-weight: 600;">{E(h)}</th>' for h in head)
    tr = ''.join('<tr style="border-top: 1px solid #ebebec;">' + ''.join(
        f'<td style="padding: 10px 12px; vertical-align: top; overflow-wrap: anywhere;">{rich(c)}</td>' for c in r) + '</tr>'
        for r in rows)
    layout = 'table-layout: fixed;' if widths else ''
    return (f'<table style="width: 100%; {layout} border-collapse: collapse; font-size: 16px; line-height: 24px; color: #11181c;">'
            f'<colgroup>{cols}</colgroup><thead><tr style="color: #6b7280; font-size: 13px; text-transform: uppercase; '
            f'letter-spacing: 0.06em;">{th}</tr></thead><tbody>{tr}</tbody></table>')


def before_after(rows, before='Antes', after='Agora', situation='Situação'):
    """Preto no branco: a mesma situação, como era e como é. rows = [(situação, antes, agora), ...]."""
    return table([situation, before, after], rows, widths=['28%', '34%', '38%'])


def glossary(rows):
    """Pré-treino: os termos antes do conteúdo. rows = [(termo, o que é em uma frase), ...]."""
    return table(['Termo', 'O que é'], rows, widths=['24%', '76%'])


def decision_tree(steps):
    """Como decidir num caso novo. steps = [(pergunta, [(resposta, consequência), ...]), ...].
    Lida de cima para baixo; a primeira resposta que serve decide."""
    out = []
    for i, (q, branches) in enumerate(steps, 1):
        bs = ''.join(
            f'<div style="display: grid; grid-template-columns: 160px minmax(0, 1fr); gap: 12px; align-items: start; padding: 10px 14px; '
            f'border-radius: 10px; background: #f9fafb; border: 1px solid #e5e7eb;">'
            f'<span style="font-size: 14px; line-height: 22px; font-weight: 700; color: #306142;">{rich(a)}</span>'
            f'<span style="font-size: 15px; line-height: 23px; color: #374151;">{rich(c)}</span></div>'
            for a, c in branches)
        out.append(f'''<div style="display: grid; grid-template-columns: 40px minmax(0, 1fr); gap: 14px; align-items: start;">
          <span style="width: 34px; height: 34px; border-radius: 10px; background: #11181c; color: #fff; font-size: 15px; font-weight: 700; display: inline-flex; align-items: center; justify-content: center;">{i}</span>
          <div style="display: flex; flex-direction: column; gap: 8px;"><span style="font-size: 18px; line-height: 26px; font-weight: 600;">{rich(q)}</span>{bs}</div>
        </div>''')
    return '<div style="display: flex; flex-direction: column; gap: 18px;">' + ''.join(out) + '</div>'


def _box(title, sub, tone):
    bg, bd, fg = TONE[tone]
    s = f'<span style="font-size: 13px; line-height: 19px; color: {fg}; opacity: 0.85;">{rich(sub)}</span>' if sub else ''
    return (f'<div style="box-sizing: border-box; width: 100%; min-width: 0; padding: 14px 16px; border-radius: 12px; background: {bg}; '
            f'border: 2px solid {bd}; color: {fg}; display: flex; flex-direction: column; gap: 4px;">'
            f'<span style="font-size: 15px; line-height: 21px; font-weight: 600;">{rich(title)}</span>{s}</div>')


_ARROW = ('<svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true" style="flex: none; color: #9ca3af;">'
          '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
          'd="M5 12h14m-6-6l6 6l-6 6"/></svg>')


def flow(nodes, cap=None):
    """Fluxo em linha: caixas ligadas por setas. nodes = [(título, subtítulo, tom), ...]. Máximo 6 por linha;
    passou disso, quebre em duas chamadas (cada uma é uma etapa)."""
    parts = []
    for i, (t, s, tone) in enumerate(nodes):
        if i:
            parts.append(_ARROW)
        parts.append(f'<div style="flex: 1 1 0; min-width: 0; display: flex;">{_box(t, s, tone)}</div>')
    c = caption(cap) if cap else ''
    return (f'<div style="display: flex; flex-direction: column; gap: 10px;"><div style="display: flex; align-items: stretch; gap: 8px;">'
            + ''.join(parts) + f'</div>{c}</div>')


def lanes(rows, title=None):
    """Passo a passo com quem age em cada passo. rows = [(ator, texto), ...];
    ator: Pessoa, Tela, Servidor, Banco ou outro (cor fixa por ator)."""
    actor_tone = {'Pessoa': 'out', 'Tela': 'info', 'Navegador': 'info', 'Servidor': 'dark', 'Banco': 'dark', 'Outra aba': 'out'}
    t = f'<span style="font-size: 18px; line-height: 26px; font-weight: 700;">{rich(title)}</span>' if title else ''
    out = []
    for i, (who, txt) in enumerate(rows, 1):
        out.append(f'''<div style="display: grid; grid-template-columns: 30px 110px minmax(0, 1fr); gap: 10px; align-items: start; padding: 10px 0; border-top: 1px solid #ebebec;">
          <span style="width: 26px; height: 26px; border-radius: 9999px; background: #11181c; color: #fff; font-size: 13px; font-weight: 700; display: inline-flex; align-items: center; justify-content: center;">{i}</span>
          <span>{pill(who, actor_tone.get(who, 'out'))}</span>
          <span style="font-size: 16px; line-height: 24px;">{rich(txt)}</span>
        </div>''')
    return f'<div style="display: flex; flex-direction: column;">{t}<div style="margin-top: 8px;">{"".join(out)}</div></div>'


def timeline(points):
    """Antes → durante → depois, ou fases de uma migração. points = [(quando, o que acontece, tom), ...]."""
    out = []
    for i, (when, what, tone) in enumerate(points):
        bg, bd, fg = TONE[tone]
        out.append(f'''<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px;">
          <div style="display: flex; align-items: center; gap: 8px;"><span style="width: 14px; height: 14px; border-radius: 9999px; background: {fg}; flex: none;"></span>
          <span style="height: 2px; flex: 1; background: {'#d1d5db' if i < len(points) - 1 else 'transparent'};"></span></div>
          <span style="font-size: 15px; line-height: 21px; font-weight: 700; color: {fg};">{rich(when)}</span>
          <span style="font-size: 15px; line-height: 23px; color: #374151;">{rich(what)}</span>
        </div>''')
    return '<div style="display: flex; gap: 16px; align-items: flex-start;">' + ''.join(out) + '</div>'


def verdicts(items, cols=2):
    """Exemplo e não-exemplo lado a lado. items = [('ok'|'no', título, explicação, desenho_html_opcional), ...]."""
    cells = []
    for it in items:
        kind, t, body = it[0], it[1], it[2]
        mock = it[3] if len(it) > 3 else ''
        tag = pill('Certo', 'ok') if kind == 'ok' else pill('Errado', 'no')
        bd = TONE['ok' if kind == 'ok' else 'no'][1]
        cells.append(f'<div style="display: flex; flex-direction: column; gap: 10px; padding: 18px 20px; border-radius: 14px; '
                     f'border: 2px solid {bd}; background: #ffffff;">{tag}<span style="font-size: 18px; line-height: 26px; '
                     f'font-weight: 600;">{rich(t)}</span>{mock}<span style="font-size: 15px; line-height: 23px; color: #374151;">'
                     f'{rich(body)}</span></div>')
    return grid(cells, cols)


def pairs(rows):
    """Casos-limite: dois valores e se contam como o mesmo. rows = [(a, b, mesmo: bool, por quê), ...]."""
    out = []
    for a, b, same, why in rows:
        tag = pill('Mesmo', 'no') if same else pill('Diferente', 'ok')
        out.append([f'`{a}`', f'`{b}`', tag, why])
    th = ''.join(f'<th style="padding: 8px 12px; text-align: left;">{h}</th>' for h in ['A', 'B', 'Resultado', 'Por quê'])
    tr = ''.join('<tr style="border-top: 1px solid #ebebec;">'
                 + f'<td style="padding: 10px 12px;">{rich(r[0])}</td><td style="padding: 10px 12px;">{rich(r[1])}</td>'
                 + f'<td style="padding: 10px 12px;">{r[2]}</td><td style="padding: 10px 12px; color: #374151;">{rich(r[3])}</td></tr>'
                 for r in out)
    return (f'<table style="width: 100%; border-collapse: collapse; font-size: 16px; line-height: 24px;"><thead><tr style="color: #6b7280; '
            f'font-size: 13px; text-transform: uppercase; letter-spacing: 0.06em;">{th}</tr></thead><tbody>{tr}</tbody></table>')


def principles(items, cols=3):
    """Os poucos princípios que sustentam a regra. items = [(título, explicação), ...]; no máximo 6."""
    return grid([f'<div style="display: flex; flex-direction: column; gap: 8px; padding: 20px 22px; border-radius: 14px; '
                 f'background: #f9fafb; border: 1px solid #e5e7eb;"><span style="font-size: 19px; line-height: 27px; font-weight: 700;">'
                 f'{rich(t)}</span><span style="font-size: 16px; line-height: 25px; color: #374151;">{rich(b)}</span></div>'
                 for t, b in items], cols)


def callout(tone, title, body):
    """Destaque curto (sinalização). tone: ok, no, warn, info."""
    bg, bd, fg = TONE[tone]
    return (f'<div style="display: flex; flex-direction: column; gap: 6px; padding: 16px 20px; border-radius: 12px; background: {bg}; '
            f'border: 2px solid {bd};"><span style="font-size: 16px; line-height: 23px; font-weight: 700; color: {fg};">{rich(title)}</span>'
            f'<span style="font-size: 15px; line-height: 23px; color: #11181c;">{rich(body)}</span></div>')


def owners(rows):
    """Onde mora: o quadro explica; o dono decide. rows = [(o quê, arquivo/contrato dono), ...]."""
    return table(['O quê', 'Onde mora'], rows, widths=['40%', '60%'])


def holds(rows):
    """O que segura a regra: teste, tipo, lint, gate. rows = [(trava, o que ela pega), ...]."""
    return table(['O que segura a regra', 'O que pega'], rows, widths=['40%', '60%'])


def donts(items, title='Não faça'):
    """Os erros prováveis, cada um com o certo implícito ou explícito."""
    lis = ''.join(f'<li>{rich(t)}</li>' for t in items)
    bg, bd, fg = TONE['no']
    return (f'<div style="display: flex; flex-direction: column; gap: 10px; padding: 20px 24px; border-radius: 14px; background: {bg}; '
            f'border: 2px solid {bd};">{label(title, fg)}<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; '
            f'gap: 8px; font-size: 16px; line-height: 25px; color: #4b1d20;">{lis}</ul></div>')


def gaps(rows):
    """O que falta, com dono e gatilho. rows = [(item, dono, gatilho), ...]. Vazio: diga que não falta nada."""
    if not rows:
        return callout('ok', 'Nada em aberto', 'O assunto está fechado no recorte deste card.')
    return table(['Item', 'Dono', 'Gatilho'], rows, widths=['50%', '25%', '25%'])


def write(html_text, path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html_text)
    print(path, round(len(html_text.encode('utf-8')) / 1024), 'KB')
    return path
