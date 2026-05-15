#!/usr/bin/env python3
"""Autocorreção — M3: CSS Grid | APW 2026 — 2T"""
import re, sys
from pathlib import Path

GREEN="\033[92m"; RED="\033[91m"; YELLOW="\033[93m"; BLUE="\033[94m"; BOLD="\033[1m"; RESET="\033[0m"
OK=f"{GREEN}✔{RESET}"; FAIL=f"{RED}✘{RESET}"
score=0; total=0; results={}

def read(p): return Path(p).read_text(encoding="utf-8", errors="ignore") if Path(p).exists() else None
def rl(p): return (read(p) or "").lower()
def c(text, pat, f=re.IGNORECASE|re.DOTALL): return bool(re.search(pat, text or "", f))
def n(text, pat, f=re.IGNORECASE|re.DOTALL): return len(re.findall(pat, text or "", f))
def check(ex, label, cond, pts=1):
    global score, total; total+=pts; results.setdefault(ex,[]).append((cond,label))
    if cond: score+=pts

# Ex01: grid-template-columns com fr
print(f"\n{BLUE}{BOLD}─── Ex01: grid-template-columns ───{RESET}")
EX="ex01"; h=rl("exercicios/ex01/index.html"); css=rl("exercicios/ex01/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+stylesheet'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"fr usado",c(css,r'\d+\.?\d*fr'))
check(EX,"gap definido",c(css,r'gap\s*:'))
check(EX,"3+ colunas",c(css,r'grid-template-columns\s*:[^;]*(fr[^;]+fr|repeat)'))
check(EX,"3+ itens no grid",n(h,r'<(div|article|section)[^>]*class')>=3)
check(EX,"HTML semântico",c(h,r'<(header|main|section|article|footer)'))
check(EX,"variável CSS ou cor",c(css,r'(var\s*\(--|color|background)\s*:'))

# Ex02: auto-fit + minmax
print(f"\n{BLUE}{BOLD}─── Ex02: auto-fit e minmax ───{RESET}")
EX="ex02"; h=rl("exercicios/ex02/index.html"); css=rl("exercicios/ex02/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"auto-fit",c(css,r'auto-fit'))
check(EX,"minmax()",c(css,r'minmax\s*\('))
check(EX,"gap",c(css,r'gap\s*:'))
check(EX,"sem media query (responsivo nativo)",not c(css,r'@media'))
check(EX,"4+ itens",n(h,r'<(div|article|li)[^>]*class')>=4)
check(EX,"border-radius ou sombra",c(css,r'(border-radius|box-shadow)\s*:'))
check(EX,"padding nos itens",c(css,r'padding\s*:'))

# Ex03: grid-template-areas
print(f"\n{BLUE}{BOLD}─── Ex03: grid-template-areas ───{RESET}")
EX="ex03"; h=rl("exercicios/ex03/index.html"); css=rl("exercicios/ex03/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-areas",c(css,r'grid-template-areas\s*:'))
check(EX,"grid-area nos filhos",c(css,r'grid-area\s*:'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"grid-template-rows",c(css,r'grid-template-rows\s*:'))
check(EX,"header area",c(css,r'grid-area\s*:\s*(header|cabecalho)'))
check(EX,"main/content area",c(css,r'grid-area\s*:\s*(main|conteudo|content)'))
check(EX,"footer area",c(css,r'grid-area\s*:\s*(footer|rodape)'))
check(EX,"min-height ou height",c(css,r'(min-height|height)\s*:'))

# Ex04: grid-column e grid-row com span
print(f"\n{BLUE}{BOLD}─── Ex04: grid-column e grid-row ───{RESET}")
EX="ex04"; h=rl("exercicios/ex04/index.html"); css=rl("exercicios/ex04/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-column",c(css,r'grid-column\s*:'))
check(EX,"grid-row",c(css,r'grid-row\s*:'))
check(EX,"span usado",c(css,r'span\s+\d'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"4+ itens no grid",n(h,r'<(div|article)[^>]*class')>=4)
check(EX,"gap",c(css,r'gap\s*:'))
check(EX,"elemento destaque (span >1)",c(css,r'grid-column\s*:[^;]*span\s+[2-9]|grid-column\s*:\s*1\s*/\s*[3-9]'))
check(EX,"background-color",c(css,r'background-color\s*:'))

# Ex05: Layout página completo
print(f"\n{BLUE}{BOLD}─── Ex05: Layout Página Completo ───{RESET}")
EX="ex05"; h=rl("exercicios/ex05/index.html"); css=rl("exercicios/ex05/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-areas",c(css,r'grid-template-areas\s*:'))
check(EX,"header semântico",c(h,r'<header'))
check(EX,"nav semântico",c(h,r'<nav'))
check(EX,"main semântico",c(h,r'<main'))
check(EX,"aside semântico",c(h,r'<aside'))
check(EX,"footer semântico",c(h,r'<footer'))
check(EX,"min-height: 100vh",c(css,r'min-height\s*:\s*100vh'))
check(EX,"@media responsivo",c(css,r'@media'))

# Ex06: Galeria estilo revista
print(f"\n{BLUE}{BOLD}─── Ex06: Galeria Estilo Revista ───{RESET}")
EX="ex06"; h=rl("exercicios/ex06/index.html"); css=rl("exercicios/ex06/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-columns com fr",c(css,r'grid-template-columns\s*:[^;]*fr'))
check(EX,"grid-column span",c(css,r'grid-column\s*:[^;]*span|grid-column\s*:\s*1\s*/\s*[3-9]'))
check(EX,"grid-row span",c(css,r'grid-row\s*:[^;]*span'))
check(EX,"5+ itens na galeria",n(h,r'<(div|article|figure)[^>]*class')>=5 or n(h,r'<figure')>=3)
check(EX,"overflow: hidden",c(css,r'overflow\s*:\s*hidden'))
check(EX,"aspect-ratio ou height",c(css,r'(aspect-ratio|height)\s*:'))
check(EX,"gap",c(css,r'gap\s*:'))
check(EX,"objeto-fit ou background-size",c(css,r'(object-fit|background-size)\s*:'))

# Ex07: Design System no :root
print(f"\n{BLUE}{BOLD}─── Ex07: Design System ───{RESET}")
EX="ex07"; h=rl("exercicios/ex07/index.html"); css=rl("exercicios/ex07/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,":root definido",c(css,r':root\s*\{'))
check(EX,"5+ variáveis CSS",n(css,r'--[\w-]+\s*:')>=5)
check(EX,"variáveis de cor",n(css,r'--[\w-]*(cor|color|bg|background)[\w-]*\s*:')>=2 or n(css,r'--[\w-]+\s*:\s*(#|rgb|hsl)')>=3)
check(EX,"variáveis de espaçamento",c(css,r'--[\w-]*(espaco|space|gap|padding|margin)[\w-]*\s*:|--[\w-]+\s*:\s*\d+rem'))
check(EX,"var() usado 5+ vezes",n(css,r'var\s*\(--')>=5)
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"tipografia definida",c(css,r'font-family\s*:'))
check(EX,"border-radius padronizado",c(css,r'--[\w-]*(radius|borda)[\w-]*\s*:|border-radius\s*:\s*var\('))

# Ex08: Grid + Flexbox
print(f"\n{BLUE}{BOLD}─── Ex08: Grid + Flexbox ───{RESET}")
EX="ex08"; h=rl("exercicios/ex08/index.html"); css=rl("exercicios/ex08/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"display: flex",c(css,r'display\s*:\s*flex'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"justify-content flexbox",c(css,r'justify-content\s*:'))
check(EX,"align-items",c(css,r'align-items\s*:'))
check(EX,"gap em ambos",n(css,r'gap\s*:')>=1)
check(EX,"flex-wrap",c(css,r'flex-wrap\s*:'))
check(EX,"header ou nav com flex",c(css,r'(header|nav)[^{]*\{[^}]*display\s*:\s*flex') or c(css,r'display\s*:\s*flex'))
check(EX,"HTML semântico",c(h,r'<(header|main|aside|footer)'))

# Ex09: Media queries com Grid
print(f"\n{BLUE}{BOLD}─── Ex09: Grid Responsivo ───{RESET}")
EX="ex09"; h=rl("exercicios/ex09/index.html"); css=rl("exercicios/ex09/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-columns",c(css,r'grid-template-columns\s*:'))
check(EX,"@media com min-width",c(css,r'@media[^{]+min-width'))
check(EX,"2+ breakpoints",n(css,r'@media[^{]+min-width')>=2)
check(EX,"grid muda no @media",c(css,r'@media[^{]+\{[^}]*grid-template-columns'))
check(EX,"gap",c(css,r'gap\s*:'))
check(EX,"auto-fit ou fr",c(css,r'(auto-fit|auto-fill|\d+fr)'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"mobile: 1 coluna",c(css,r'grid-template-columns\s*:\s*(1fr|100%|repeat\s*\(\s*1)'))

# Ex10: Portfólio com Grid
print(f"\n{BLUE}{BOLD}─── Ex10: Portfólio Responsivo ───{RESET}")
EX="ex10"; h=rl("exercicios/ex10/index.html"); css=rl("exercicios/ex10/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"lang=pt-BR",c(h,r'lang=["\']pt-br["\']'))
check(EX,"display: grid",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-areas ou columns",c(css,r'(grid-template-areas|grid-template-columns)\s*:'))
check(EX,"display: flex",c(css,r'display\s*:\s*flex'))
check(EX,":root com variáveis",c(css,r':root\s*\{'))
check(EX,"@media responsivo",c(css,r'@media'))
check(EX,"header/main/footer",c(h,r'<header') and c(h,r'<main') and c(h,r'<footer'))
check(EX,"seção projetos",c(h,r'(projeto|work|portfolio|galeria)'))
check(EX,"hover interativo",c(css,r':hover\s*\{'))

# Projeto BPL: Portal IFES Aracruz
print(f"\n{BLUE}{BOLD}─── Projeto BPL: Portal IFES Aracruz ───{RESET}")
EX="projeto"; h=rl("index.html"); css=rl("estilo.css")
check(EX,"index.html existe",Path("index.html").exists())
check(EX,"estilo.css existe",Path("estilo.css").exists())
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"lang=pt-BR",c(h,r'lang=["\']pt-br["\']'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"IFES ou instituto",c(h,r'(ifes|instituto|campus|aracruz)'))
check(EX,"display: grid layout principal",c(css,r'display\s*:\s*grid'))
check(EX,"grid-template-areas",c(css,r'grid-template-areas\s*:'))
check(EX,"sidebar de cursos",c(h,r'(sidebar|aside|cursos|curso)'))
check(EX,"cards de disciplinas",n(h,r'<(div|article)[^>]*(card|disciplina|materia)')>=2 or n(h,r'<(div|article)[^>]*class')>=4)
check(EX,"seção notícias",c(h,r'(noticia|news|novidade)'))
check(EX,":root com 5+ variáveis",n(css,r'--[\w-]+\s*:')>=5)
check(EX,"display: flex nos componentes",c(css,r'display\s*:\s*flex'))
check(EX,"@media responsivo",c(css,r'@media'))
check(EX,"mobile: 1 coluna",c(css,r'grid-template-columns\s*:\s*(1fr|100%|repeat\s*\(\s*1)') or c(css,r'grid-template-areas\s*:[^;]*header'))
check(EX,"gap",c(css,r'gap\s*:'))
check(EX,"hover interativo",c(css,r':hover\s*\{'))
check(EX,"sem CSS inline",not c(h,r'\bstyle\s*='))
check(EX,"footer presente",c(h,r'<footer'))
check(EX,"HTML semântico",c(h,r'<header') and c(h,r'<main') and c(h,r'<aside'))

# Relatório
print(f"\n{'='*60}\n{BOLD}RELATÓRIO — M3: CSS Grid{RESET}\n{'='*60}")
for ex, checks in results.items():
    passed=sum(1 for ok,_ in checks if ok); tot=len(checks)
    bar="█"*passed+"░"*(tot-passed)
    status=OK if passed==tot else (YELLOW+"~"+RESET if passed>=tot*0.7 else FAIL)
    print(f"  {status} {ex.upper().ljust(8)} [{bar}] {passed}/{tot}")
pct=round(score/total*100) if total else 0
print(f"\n{'='*60}\n  TOTAL: {score}/{total} ({pct}%)")
if pct>=70: print(f"  {GREEN}{BOLD}✔ APROVADO{RESET}"); sys.exit(0)
else: print(f"  {RED}{BOLD}✘ REPROVADO — mínimo 70%{RESET}"); sys.exit(1)
