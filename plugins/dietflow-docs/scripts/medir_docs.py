#!/usr/bin/env python3
"""Mede páginas MDX da ajuda do DietFlow (content/docs, content/admin-docs) contra as
regras do plugin DietFlow Docs.

Uso (da raiz do repositório do DietFlow):
    python3 -I <pacote>/scripts/medir_docs.py content/docs/modulos/calculo
    python3 -I <pacote>/scripts/medir_docs.py content/docs content/admin-docs --resumo

Aceita arquivos .mdx e pastas (recursivo). Só lê; não altera nada.
Cada achado é FALHA (viola uma regra objetiva) ou AVISO (pede leitura humana).
Sai com 1 se alguma página tem FALHA, 2 sem argumentos, 0 caso contrário.
Não substitui `npm run check:module-help-docs` nem a revisão de leitura
(assets/playbooks/revisao-docs.md).
"""
import os
import re
import sys
from collections import Counter

TITULOS_DE_FUNCAO = {"início rápido", "guia completo", "visão geral", "introdução", "overview"}
H2_PROIBIDOS = {"início rápido", "visão geral", "dicas de uso", "mais informações", "introdução"}
NAO_REGISTRADOS = ["Tabs", "Tab", "Accordion", "Accordions", "TypeTable", "Files", "File", "Banner", "ImageZoom", "InlineTOC"]
JARGAO = [r"\bmotor\b", r"\bdrawer\b", r"\bsnapshot\b", r"\breadiness\b", r"\bSYSTEM\b", r"\bS2\b",
          r"\bD-\d{3}\b", r"\bspec \d", r"\bpayload\b", r"\bguardrail\b", r"\bcomposer\b", r"\bwidgets?\b",
          r"\bslots?\b", r"\bFK\b", r"\bcache\b", r"\bfrontmatter\b", r"\bExport V2\b"]
PROPAGANDA = [r"cora[cç][aã]o d[oa]", r"\binteligente\b", r"a um clique", r"\bsimplesmente\b", r"\bbasta\b",
              r"com sucesso", r"mais completo"]
CALLOUT_VAGO = re.compile(r'<Callout[^>]*title="(Atenção|Dica|Importante|Nota|Aviso|Observação)"', re.I)
MIN_ABERTURA = 40
MIN_SECAO = 60
SECAO_MAGRA_FALHA = 35
MAX_FRASE = 40
MAX_CALLOUTS = 3


def palavras(texto):
    texto = re.sub(r"<[^>]+>", " ", texto)
    texto = re.sub(r"\]\([^)]*\)", "]", texto)
    return len(re.findall(r"\w+", texto))


def medir(caminho):
    bruto = open(caminho, encoding="utf-8").read()
    achados = []

    def add(nivel, codigo, detalhe):
        achados.append((nivel, codigo, detalhe))

    fm = re.match(r"^---\n(.*?)\n---\n?", bruto, re.S)
    meta = fm.group(1) if fm else ""
    corpo = bruto[fm.end():] if fm else bruto
    titulo = re.search(r"^title:\s*(.+)$", meta, re.M)
    titulo = titulo.group(1).strip().strip("'\"") if titulo else ""
    desc = re.search(r"^description:\s*(.+)$", meta, re.M)
    desc = desc.group(1).strip().strip("'\"") if desc else ""

    if not titulo:
        add("FALHA", "TITULO_AUSENTE", "frontmatter sem title")
    elif titulo.lower() in TITULOS_DE_FUNCAO:
        add("FALHA", "TITULO_DE_FUNCAO", f'title "{titulo}" diz a função do texto, não o assunto')
    if not desc:
        add("FALHA", "DESCRICAO_AUSENTE", "frontmatter sem description")
    elif palavras(desc) < 6 or re.match(r"(?i)primeiros passos|em prepara", desc):
        add("AVISO", "DESCRICAO_VAGA", f'description "{desc}" não diz o que a pessoa consegue fazer')

    if os.path.basename(caminho) == "guia-completo.mdx":
        add("FALHA", "PAGINA_DE_FUNCAO", "par Início rápido + Guia completo revogado: um tópico é uma página só (index.mdx); o endereço antigo redireciona")

    texto_sem_codigo = re.sub(r"```.*?```", "", corpo, flags=re.S)
    if palavras(texto_sem_codigo) < 10 or re.fullmatch(r"\s*em prepara[çc][ãa]o\.?\s*", texto_sem_codigo, re.I):
        add("FALHA", "SEM_CONTEUDO", "página sem conteúdo publicada; escreva a página ou tire-a da navegação (meta.json)")
        return titulo, achados

    blocos = re.split(r"^(## .+)$", texto_sem_codigo, flags=re.M)
    abertura = blocos[0]
    primeira = next((l for l in abertura.splitlines() if l.strip()), "")
    if re.match(r"^\s*(#|[-*] |\d+\. |\||<Steps|<Cards)", primeira) or not abertura.strip():
        add("FALHA", "SEM_ABERTURA", "a página não abre com prosa antes do primeiro H2")
    elif palavras(abertura) < MIN_ABERTURA:
        add("AVISO", "ABERTURA_CURTA", f"abertura com {palavras(abertura)} palavras (mínimo {MIN_ABERTURA})")

    for i in range(1, len(blocos), 2):
        h2 = blocos[i][3:].strip()
        n = palavras(blocos[i + 1] if i + 1 < len(blocos) else "")
        if h2.lower() in H2_PROIBIDOS:
            add("FALHA", "H2_DE_FUNCAO", f'"## {h2}"')
        if h2.endswith("."):
            add("FALHA", "TITULO_COM_PONTO", f'"## {h2}"')
        if n < SECAO_MAGRA_FALHA:
            add("FALHA", "SECAO_MAGRA", f'"## {h2}" com {n} palavras')
        elif n < MIN_SECAO:
            add("AVISO", "SECAO_CURTA", f'"## {h2}" com {n} palavras')

    for m in re.finditer(r"^\*\*[^*\n]{2,40}\.\*\*", texto_sem_codigo, re.M):
        add("FALHA", "PSEUDOTITULO", m.group(0))
    for nome in NAO_REGISTRADOS:
        if re.search(rf"<{nome}[\s/>]", texto_sem_codigo):
            add("FALHA", "COMPONENTE_NAO_REGISTRADO", f"<{nome}>")
    for m in re.finditer(r"\]\((/ajuda[^)]*)\)", texto_sem_codigo):
        add("FALHA", "LINK_AJUDA", m.group(1))
    for m in re.finditer(r"\]\((/(?:docs|admin-manual)[^)#]*#[^)]*)\)", texto_sem_codigo):
        add("AVISO", "ANCORA_ENTRE_PAGINAS", f"{m.group(1)}: o gate não confere a âncora; prefira a página e o nome da seção")
    for m in re.finditer(r"(?i)\b(abaixo|acima|nesta seção)\b", texto_sem_codigo):
        add("AVISO", "PALAVRA_DE_LUGAR", m.group(1))
    for m in re.finditer(r"\[(clique aqui|saiba mais|aqui)\]", texto_sem_codigo, re.I):
        add("FALHA", "LINK_SEM_NOME", m.group(0))
    for padrao in JARGAO:
        for m in re.finditer(padrao, texto_sem_codigo):
            add("AVISO", "JARGAO", m.group(0))
    for padrao in PROPAGANDA:
        for m in re.finditer(padrao, texto_sem_codigo, re.I):
            add("AVISO", "PROPAGANDA", m.group(0))
    for m in CALLOUT_VAGO.finditer(texto_sem_codigo):
        add("FALHA", "CALLOUT_TITULO_VAGO", m.group(1))
    n_callouts = texto_sem_codigo.count("<Callout")
    if n_callouts > MAX_CALLOUTS:
        add("AVISO", "CALLOUTS_DEMAIS", f"{n_callouts} Callouts (máximo {MAX_CALLOUTS})")

    prosa = re.sub(r"^\s*(\||#|<).*$", "", texto_sem_codigo, flags=re.M)
    trechos = re.split(r"\n\s*\n|\n\s*(?:[-*]|\d+\.)\s+", prosa)
    frases = [f for t in trechos for f in re.split(r"(?<=[.!?:])\s+", t)]
    for frase in frases:
        if palavras(frase) > MAX_FRASE:
            add("AVISO", "FRASE_LONGA", f"{palavras(frase)} palavras: {frase.strip()[:70]}…")
    return titulo, achados


def arquivos(alvos):
    for alvo in alvos:
        if os.path.isdir(alvo):
            for raiz, _, nomes in os.walk(alvo):
                for nome in sorted(nomes):
                    if nome.endswith(".mdx"):
                        yield os.path.join(raiz, nome)
        elif alvo.endswith(".mdx"):
            yield alvo


def main(argv):
    resumo = "--resumo" in argv
    alvos = [a for a in argv if a != "--resumo"]
    if not alvos:
        print(__doc__)
        return 2
    total = Counter()
    paginas = 0
    falhas = 0
    for caminho in arquivos(alvos):
        paginas += 1
        _, achados = medir(caminho)
        for nivel, codigo, _ in achados:
            total[(nivel, codigo)] += 1
        falhas += any(n == "FALHA" for n, _, _ in achados)
        if not resumo and achados:
            print(f"\n{caminho}")
            for nivel, codigo, detalhe in achados:
                print(f"  {nivel:5} {codigo:26} {detalhe}")
    print(f"\n{paginas} páginas, {falhas} com FALHA")
    for (nivel, codigo), n in sorted(total.items()):
        print(f"  {nivel:5} {codigo:26} {n}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
