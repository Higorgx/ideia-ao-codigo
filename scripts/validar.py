#!/usr/bin/env python3
"""Valida a Skill: frontmatter, caminhos citados, termos de projeto específico e painel.

Uso: python3 scripts/validar.py
Saída: 0 se tudo certo, 1 se houver problema.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "ideia-ao-codigo"
problemas = []

# Termos que pertenciam a um projeto específico e não podem vazar para a Skill.
# Fora de exemplos/ e de metodologia.md (que conta a origem do método).
PROIBIDOS = re.compile(
    r"Lancheiro|mostarda|ketchup|alface|azulejo|\bcomanda\b|\btrilho\b|Archivo|P-05|RF-23|Reverb|multi-loja",
    re.IGNORECASE,
)
ISENTOS = {"exemplos", "metodologia.md"}


def erro(msg):
    problemas.append(msg)


# 1. Frontmatter
skill_md = SKILL / "SKILL.md"
texto = skill_md.read_text(encoding="utf-8")
m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
if not m:
    erro("SKILL.md sem frontmatter")
else:
    campos = dict(
        (k.strip(), v.strip())
        for k, _, v in (l.partition(":") for l in m.group(1).splitlines() if ":" in l)
    )
    if campos.get("name") != SKILL.name:
        erro(f"frontmatter name={campos.get('name')!r} difere da pasta {SKILL.name!r}")
    desc = campos.get("description", "")
    if not desc:
        erro("frontmatter sem description")
    elif len(desc) > 1024:
        erro(f"description com {len(desc)} caracteres (máximo 1024)")

# 2. Caminhos citados em crases (com pasta de origem conhecida)
PREFIXOS = ("references/", "assets/", "exemplos/", "scripts/")
for arq in SKILL.rglob("*.md"):
    for i, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
        for citado in re.findall(r"`([^`\s]+)`", linha):
            if citado.startswith(PREFIXOS) and "<" not in citado and "*" not in citado:
                if not (SKILL / citado).exists() and not (RAIZ / citado).exists():
                    erro(f"{arq.relative_to(RAIZ)}:{i} cita `{citado}`, que não existe")

# 3. Termos de projeto específico
for arq in SKILL.rglob("*"):
    if not arq.is_file() or arq.suffix not in {".md", ".html"}:
        continue
    if any(p in ISENTOS for p in arq.relative_to(SKILL).parts):
        continue
    for i, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
        if PROIBIDOS.search(linha):
            erro(f"{arq.relative_to(RAIZ)}:{i} contém termo de projeto específico: {linha.strip()[:80]}")

# 4. Painel: JSON válido e script de renderização presente
painel = SKILL / "assets/templates/dashboard-index.html"
html = painel.read_text(encoding="utf-8")
bloco = re.search(r'<script id="dados" type="application/json">(.*?)</script>', html, re.S)
if not bloco:
    erro("painel sem bloco script#dados")
else:
    try:
        json.loads(bloco.group(1))
    except ValueError as e:
        erro(f"painel: JSON inválido ({e})")
if "getElementById(\"dados\")" not in html:
    erro("painel sem script de renderização")
if re.search(r'(src|href)="https?://', html):
    erro("painel não pode ter dependência externa")

# 5. Todo arquivo de references/ e de templates/ é citado em SKILL.md ou README
indice = texto + (RAIZ / "README.md").read_text(encoding="utf-8")
for pasta in ("references", "assets/templates"):
    for arq in (SKILL / pasta).iterdir():
        if arq.name not in indice:
            erro(f"{arq.relative_to(RAIZ)} não é mencionado em SKILL.md nem em README.md")

if problemas:
    print("\n".join(problemas))
    print(f"\n{len(problemas)} problema(s)")
    sys.exit(1)
print("ok")
