"""Monta o artifact "Como funciona" a partir dos cards publicados no checkout do DietFlow-app.

Uso:  python3 montar_quadros.py <checkout-do-app> <saida.html>

O repositório é a fonte: os cards moram em docs/**/como-funciona-*.html (e nos HTMLs de
assunto em fatias, como docs/identidade-de-nome/identidade-de-nome.html). Este script só
junta os cards prontos numa página navegável, com abas por tema e um passo por card. Ele não
desenha nem altera card; card desatualizado se corrige no repo e a página é montada de novo.

Os temas vêm de TEMAS abaixo. Card que não estiver em nenhum tema entra em "Outros", para
nada sumir em silêncio.
"""
import glob
import html
import json
import os
import re
import subprocess
import sys

TEMAS = [
    ('texto-e-avisos', 'Texto e avisos', 'O que a pessoa lê, quando o sistema avisa e como as telas e os testes nomeiam as coisas.', [
        'docs/ui/como-funciona-texto-e-erros.html',
        'docs/ui/como-funciona-avisos.html',
        'docs/agenda/como-funciona-concluir-tarefa.html',
        'docs/ui/como-funciona-nomes-de-campo-e-testes.html',
    ]),
    ('janelas-e-dados', 'Janelas e dados', 'Sair com alterações, confirmar e o que acontece quando o dado muda por fora.', [
        'docs/ui/como-funciona-sair-com-alteracoes-e-confirmar.html',
        'docs/confianca-multissuperficie/como-funciona-dados-mudaram-por-fora.html',
    ]),
    ('importar-e-copiar', 'Importar e copiar', 'Favoritos, importação entre módulos, cópia, origem e o título do registro.', [
        'docs/modulos-clinicos/como-funciona-importar-favorito.html',
        'docs/modulos-clinicos/calculo-planejamento-dieta/como-funciona-importar-entre-modulos.html',
        'docs/modulos-clinicos/como-funciona-copia-e-origem.html',
        'docs/modulos-clinicos/como-funciona-titulo-padrao.html',
    ]),
    ('identidade-de-nome', 'Identidade de nome', 'Nome único no acervo, entregue em cinco fatias (spec 169).', [
        'docs/identidade-de-nome/identidade-de-nome.html',
    ]),
]


def _match_div(s, start):
    """Devolve o fim (exclusivo) do <div> que abre em `start`, contando a profundidade."""
    depth, i = 0, start
    tag = re.compile(r'<(/?)div\b[^>]*>', re.I)
    for m in tag.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('div sem fechamento')


def _inner(s, start):
    end = _match_div(s, start)
    open_end = s.index('>', start) + 1
    return s[open_end:end - len('</div>')]


def cards_de(path, raiz):
    """Um arquivo pode ter um card ou vários (assunto em fatias, com <h2 class="sec">)."""
    s = open(os.path.join(raiz, path), encoding='utf-8').read()
    titulo = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
    aviso = re.search(r'<div class="notice">(.*?)</div>', s, re.S)
    aviso = aviso.group(1) if aviso else ''
    starts = [m.start() for m in re.finditer(r'<div class="board">', s)]
    secs = re.findall(r'<h2 class="sec" id="[^"]*">(.*?)</h2>', s, re.S)
    out = []
    for n, st in enumerate(starts):
        nome = html.unescape(secs[n]).strip() if len(secs) == len(starts) and len(starts) > 1 else titulo
        out.append({'titulo': nome, 'arquivo': path, 'aviso': aviso, 'html': _inner(s, st)})
    return out


def sha(raiz):
    try:
        return subprocess.run(['git', '-C', raiz, 'rev-parse', '--short=10', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ''


def montar(raiz):
    achados = sorted(set(os.path.relpath(p, raiz) for p in glob.glob(os.path.join(raiz, 'docs/**/como-funciona-*.html'), recursive=True)))
    listados = [p for _, _, _, ps in TEMAS for p in ps]
    temas = []
    for slug, nome, resumo, paths in TEMAS:
        cards = [c for p in paths if os.path.exists(os.path.join(raiz, p)) for c in cards_de(p, raiz)]
        if cards:
            temas.append({'slug': slug, 'nome': nome, 'resumo': resumo, 'cards': cards})
    outros = [p for p in achados if p not in listados]
    if outros:
        temas.append({'slug': 'outros', 'nome': 'Outros', 'resumo': 'Cards ainda sem tema.', 'cards': [c for p in outros for c in cards_de(p, raiz)]})
    return temas


def pagina(temas, ref):
    E = html.escape
    nav = []
    corpo = []
    for t in temas:
        for i, c in enumerate(t['cards'], 1):
            cid = f"{t['slug']}-{i}"
            aviso = f'<p class="aviso"><b>Mudou desde o quadro.</b> {c["aviso"].replace("<b>Mudou desde o quadro.</b>", "").strip()}</p>' if c['aviso'] else ''
            corpo.append(f'<article class="card" id="v-{cid}" hidden><header class="card-head"><h2>{E(c["titulo"])}</h2>'
                         f'<p class="src">Fonte no repositório: <code>{E(c["arquivo"])}</code></p>{aviso}<button class="zoom" type="button">Ver em tamanho real</button></header>'
                         f'<div class="frame"><div class="board">{c["html"]}</div></div></article>')
    dados = [{'slug': t['slug'], 'nome': t['nome'], 'resumo': t['resumo'],
              'cards': [{'id': f"{t['slug']}-{i}", 'titulo': c['titulo'], 'aviso': bool(c['aviso'])} for i, c in enumerate(t['cards'], 1)]}
             for t in temas]
    total = sum(len(t['cards']) for t in temas)
    return TEMPLATE.replace('__DADOS__', json.dumps(dados, ensure_ascii=False)).replace('__CARDS__', ''.join(corpo)) \
        .replace('__TOTAL__', str(total)).replace('__REF__', E(ref))


TEMPLATE = r'''<title>Como funciona do DietFlow</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Fira+Code:wght@400;500&display=swap">
<style>
/* VOICE work: leitor de referência, sóbrio
   IDEA o mesmo leitor da revisão de registros: abas por tema, um passo por card
   PICTURE o card em si, em largura cheia, ajustado ao espaço
   COLOUR fundo cinza-claro, tinta escura, verde do DietFlow para o ativo, amarelo para aviso
   TYPE Inter + Fira Code
   LAYOUT barra fixa com abas e passos; abaixo o card; no celular as abas e os passos rolam de lado */
:root{color-scheme:light dark;--bg:light-dark(#f3f4f6,#0f1115);--panel:light-dark(#ffffff,#181b21);--ink:light-dark(#11181c,#eef0f3);--muted:light-dark(#4b5563,#a1a7b3);--line:light-dark(#e5e7eb,#2a2f38);--accent:light-dark(#306142,#9cdeb3);--accent-bg:light-dark(#ecf9f0,#1f3d29);--warn-bg:light-dark(#fff7df,#3a2f0b);--warn-line:light-dark(#ffe086,#795a00);--warn-ink:light-dark(#4a3800,#ffe8a6)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
body::before{content:"";position:fixed;top:0;left:0;right:0;height:env(safe-area-inset-top,0px);background:var(--panel);z-index:20}
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:10;background:var(--panel);border-bottom:1px solid var(--line);padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
.row{display:flex;align-items:center;gap:8px;overflow-x:auto;scrollbar-width:none;padding-block:10px}
.row::-webkit-scrollbar{display:none}
.row>*{flex:none}
.brand{font-weight:700;font-size:16px;white-space:nowrap;margin-right:12px}
.tab,.pill{font:inherit;border:0;cursor:pointer;white-space:nowrap;text-decoration:none}
.tab{padding:7px 12px;border-radius:9px;background:transparent;color:var(--muted);font-weight:500}
.tab:hover{color:var(--ink)}
.tab[aria-current=page]{background:var(--accent-bg);color:var(--accent);font-weight:600}
.steps{border-top:1px solid var(--line)}
.steps:empty{display:none}
.pill{padding:5px 12px;border-radius:9999px;background:transparent;border:1px solid var(--line);color:var(--ink);font-size:14px;display:inline-flex;align-items:center;gap:6px}
.pill[aria-current=step]{background:var(--ink);color:var(--panel);border-color:var(--ink)}
.dot{width:7px;height:7px;border-radius:9999px;background:var(--warn-line)}
main{padding-block:24px 48px;padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto}
h1{font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.02em;margin:8px 0 10px}
.lede{font-size:17px;color:var(--muted);max-width:68ch;margin:0 0 28px}
.temas{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:16px}
.tema{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.tema h3{margin:0;font-size:18px}
.tema p{margin:0;color:var(--muted);font-size:14px}
.tema ol{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:4px}
.tema a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line)}
.tema a:hover{border-color:var(--accent)}
.later{margin-top:24px;color:var(--muted);font-size:14px;max-width:80ch}
.card-head{max-width:1240px;margin:0 auto 14px}
.card-head h2{margin:0 0 4px;font-size:clamp(20px,2.6vw,26px);letter-spacing:-.01em}
.src{margin:0;color:var(--muted);font-size:13px;overflow-wrap:anywhere}
code{font-family:"Fira Code",ui-monospace,monospace;font-size:.92em}
.aviso{margin:10px 0 0;padding:10px 14px;border-radius:10px;background:var(--warn-bg);border:1px solid var(--warn-line);color:var(--warn-ink);font-size:14px;line-height:1.5}
.frame{overflow:hidden;position:relative;border-radius:12px;box-shadow:0 2px 12px rgb(0 0 0 / .12);background:#f3f4f6;max-width:1920px;margin:0 auto}
.board{width:1920px;transform-origin:0 0;color:#11181c;color-scheme:light}
.frame.real{overflow-x:auto}
.zoom{font:inherit;font-size:13px;margin-top:10px;padding:6px 12px;border-radius:9px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.nextprev{max-width:1240px;margin:20px auto 0;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.nextprev button{font:inherit;padding:9px 14px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.nextprev button[hidden]{display:none}
.foot{max-width:1240px;margin:28px auto 0;color:var(--muted);font-size:13px}
</style>
<div class="bar">
  <nav class="row" id="tabs" aria-label="Temas"></nav>
  <nav class="row steps" id="steps" aria-label="Cards do tema"></nav>
</div>
<main>
  <section id="v-inicio" class="wrap">
    <h1>Como funciona do DietFlow</h1>
    <p class="lede">__TOTAL__ cards que explicam com diagramas regras que já valem em dev. Cada card é uma foto conferida num SHA; a verdade mora no dono indicado em cada um.</p>
    <div class="temas" id="temas"></div>
    <p class="later">Próximos cards: Publicação no app, Perfil do paciente e Registro indisponível entram quando a revisão de registros (162/05) fechar, com a atualização de "Os dados mudaram por fora" e de "Avisos".</p>
  </section>
  __CARDS__
  <div class="nextprev" id="np" hidden><button id="prev" type="button"></button><button id="next" type="button"></button></div>
  <p class="foot">Montado de <code>dietflowoficial/Dietflow-app</code> em <code>__REF__</code>. Para corrigir um card, mude o repositório e monte esta página de novo.</p>
</main>
<script>
{
const DATA = __DADOS__;
const order = DATA.flatMap(t => t.cards.map(c => ({ ...c, tema: t.slug })));
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
$('temas').innerHTML = DATA.map(t => `<div class="tema"><h3>${esc(t.nome)}</h3><p>${esc(t.resumo)}</p><ol>${t.cards.map(c => `<li><a href="#${c.id}">${esc(c.titulo)}</a></li>`).join('')}</ol></div>`).join('');
function fit() {
  document.querySelectorAll('.card:not([hidden]) .frame').forEach(f => {
    const b = f.firstElementChild, z = f.classList.contains('real') ? 1 : Math.min(1, f.clientWidth / 1920);
    b.style.transform = `scale(${z})`;
    f.style.height = Math.ceil(b.scrollHeight * z) + 'px';
  });
}
function show(route) {
  const card = order.find(c => c.id === route);
  const tema = card ? card.tema : (DATA.find(t => t.slug === route) ? route : '');
  const target = card ? card.id : (tema ? DATA.find(t => t.slug === tema).cards[0].id : '');
  document.querySelectorAll('.card').forEach(a => a.hidden = a.id !== 'v-' + target);
  $('v-inicio').hidden = !!target;
  $('tabs').innerHTML = `<span class="brand">Como funciona</span><a class="tab" href="#inicio"${target ? '' : ' aria-current="page"'}>Início</a>` +
    DATA.map(t => `<a class="tab" href="#${t.slug}"${t.slug === tema ? ' aria-current="page"' : ''}>${esc(t.nome)}</a>`).join('');
  const t = DATA.find(x => x.slug === tema);
  $('steps').innerHTML = t ? t.cards.map((c, i) => `<a class="pill" href="#${c.id}"${c.id === target ? ' aria-current="step"' : ''}>${c.aviso ? '<span class="dot" title="Mudou desde o quadro"></span>' : ''}${i + 1}. ${esc(c.titulo)}</a>`).join('') : '';
  const k = order.findIndex(c => c.id === target);
  $('np').hidden = k < 0;
  if (k >= 0) {
    const p = order[k - 1], n = order[k + 1];
    $('prev').hidden = !p; $('next').hidden = !n;
    if (p) { $('prev').textContent = '← ' + p.titulo; $('prev').onclick = () => location.hash = p.id; }
    if (n) { $('next').textContent = n.titulo + ' →'; $('next').onclick = () => location.hash = n.id; }
  }
  const cur = $('steps').querySelector('[aria-current]'); if (cur) cur.scrollIntoView({ block: 'nearest', inline: 'center' });
  window.scrollTo(0, 0);
  requestAnimationFrame(fit);
}
document.querySelectorAll('.zoom').forEach(btn => btn.addEventListener('click', () => {
  const f = btn.closest('.card').querySelector('.frame'); const real = f.classList.toggle('real');
  btn.textContent = real ? 'Ajustar à largura' : 'Ver em tamanho real'; fit();
}));
const route = () => show(decodeURIComponent(location.hash.slice(1)));
window.addEventListener('hashchange', route);
const ro = new ResizeObserver(fit); ro.observe(document.querySelector('main'));
route();
}
</script>
'''

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    raiz, saida = sys.argv[1], sys.argv[2]
    temas = montar(raiz)
    out = pagina(temas, sha(raiz))
    open(saida, 'w', encoding='utf-8').write(out)
    print(saida, round(len(out.encode('utf-8')) / 1024), 'KB ·', sum(len(t['cards']) for t in temas), 'cards ·', len(temas), 'temas')
