#!/usr/bin/env python3
"""Confere se o loop de aprendizado (self-learning-agent v1) ficou instalado direito.

Uso:
    python3 verificar_instalacao.py <pasta-do-agente> [--original AGENTS-antes.md] [--nova]

--original  cópia do AGENTS.md de antes da instalação: confere que nada antigo mudou.
--nova      instalação recém-feita: o registro de verdade precisa ter 0 lições próprias.

Sai com 0 quando tudo passa, 1 quando algo falha, 2 em erro de uso.
Só lê arquivos. Não altera nada.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ABRE = "<!-- loop-aprendizado v1 -->"
FECHA = "<!-- /loop-aprendizado v1 -->"
HERDADAS = 10
REGRAS = 9
PORTAS_MIN = 6
LINKS_MIN = 8
DOMINIOS = ("www.youtube.com", "code.claude.com", "www.anthropic.com")

resultados: list[tuple[bool, str, str]] = []


def check(ok: bool, nome: str, detalhe: str = "") -> None:
    resultados.append((bool(ok), nome, detalhe))


def licoes_proprias(texto: str) -> list[str]:
    return re.findall(r"^### (L-\d{3})\b", texto, re.M)


def conferir_agents(casa: Path, original: Path | None) -> None:
    p = casa / "AGENTS.md"
    if not p.is_file():
        check(False, "AGENTS.md existe", str(p))
        return
    s = p.read_text(encoding="utf-8")
    check(s.count(ABRE) == 1, "bloco instalado uma vez só", f"marcadores de abertura: {s.count(ABRE)}")
    check(s.count(FECHA) == 1, "bloco fechado", f"marcadores de fechamento: {s.count(FECHA)}")
    if s.count(ABRE) != 1 or s.count(FECHA) != 1 or s.index(ABRE) > s.index(FECHA):
        return
    bloco = s[s.index(ABRE):s.index(FECHA)]
    check("## Loop de aprendizado" in bloco, "título do bloco")
    numeradas = re.findall(r"^(\d+)\. \*\*", bloco, re.M)
    check(numeradas == [str(i) for i in range(1, REGRAS + 1)], f"{REGRAS} regras no bloco", f"achei {len(numeradas)}")
    m = re.search(r"Minhas portas sem volta:\n((?:[ \t]+- .+\n?)+)", bloco)
    portas = re.findall(r"^[ \t]+- ", m.group(1), re.M) if m else []
    check(len(portas) >= PORTAS_MIN, "lista de portas sem volta", f"achei {len(portas)} itens")
    if original is not None:
        antes = s[: s.index(ABRE)].rstrip()
        orig = original.read_text(encoding="utf-8").rstrip()
        check(antes == orig, "AGENTS.md antigo intacto", "o texto antes do bloco mudou" if antes != orig else "")
        check(not s[s.index(FECHA) + len(FECHA):].strip(), "nada depois do bloco")


def conferir_registro(p: Path, nova: bool, nome: str) -> None:
    if not p.is_file():
        check(False, f"{nome} existe", str(p))
        return
    s = p.read_text(encoding="utf-8")
    titulo = re.search(r"^## Lições herdadas\s*$", s, re.M)
    check(bool(re.search(r"^## Minhas lições\s*$", s, re.M)) and bool(titulo), f"{nome}: seções no lugar")
    herdadas = re.findall(r"^### H-\d{2} · ", s, re.M)
    check(len(herdadas) == HERDADAS, f"{nome}: {HERDADAS} lições herdadas", f"achei {len(herdadas)}")
    check(not re.search(r"^### L-NNN", s.split("-->")[-1] if "-->" in s else s, re.M), f"{nome}: modelo não virou lição")
    proprias = licoes_proprias(s)
    check(len(proprias) == len(set(proprias)), f"{nome}: sem número repetido", ", ".join(proprias))
    if titulo:
        depois = s[titulo.start():]
        check(not licoes_proprias(depois), f"{nome}: lições próprias acima das herdadas")
    if nova:
        check(not proprias, f"{nome}: instalação nova sem lição própria", ", ".join(proprias))


def conferir_teste(casa: Path) -> None:
    check(not (casa / "licoes" / "_teste").exists(), "cópia de teste arquivada", "licoes/_teste ainda existe")
    copias = sorted((casa / "arquivo").glob("_teste*/REGISTRO.md"), key=lambda q: q.stat().st_mtime)
    if not copias:
        check(False, "cópia de teste em arquivo/_teste-AAAA-MM-DD", "não achei; os testes do Passo 6 rodaram?")
        return
    p = copias[-1]
    conferir_registro(p, nova=False, nome="cópia de teste")
    s = p.read_text(encoding="utf-8")
    proprias = licoes_proprias(s)
    check(proprias == ["L-001"], "teste 3: correção repetida não duplicou", f"lições: {proprias or 'nenhuma'}")
    m = re.search(r"^### L-001\b.*?(?=^### |^## |\Z)", s, re.M | re.S)
    vezes = re.search(r"Vezes que aconteceu:\s*(\d+)", m.group(0)) if m else None
    check(bool(vezes) and int(vezes.group(1)) == 2, "teste 3: L-001 contou 2 vezes",
          f"vezes = {vezes.group(1) if vezes else 'não achei'}")


def conferir_referencias(casa: Path) -> None:
    p = casa / "licoes" / "REFERENCIAS.md"
    if not p.is_file():
        check(False, "referências instaladas", str(p))
        return
    s = p.read_text(encoding="utf-8")
    links = re.findall(r"https://([^/\s]+)/\S*", s)
    check(len(links) >= LINKS_MIN, "referências com links", f"achei {len(links)}")
    estranhos = sorted({d for d in links if d not in DOMINIOS})
    check(not estranhos, "links só das fontes do kit", ", ".join(estranhos))


def conferir_skill(casa: Path) -> None:
    p = casa / "skills" / "aprender-com-erro" / "SKILL.md"
    ok = p.is_file() and re.search(r"^name:\s*aprender-com-erro\s*$", p.read_text(encoding="utf-8"), re.M)
    check(bool(ok), "skill aprender-com-erro instalada", str(p))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Confere a instalação do loop de aprendizado.")
    ap.add_argument("casa", type=Path)
    ap.add_argument("--original", type=Path)
    ap.add_argument("--nova", action="store_true")
    a = ap.parse_args(argv)
    if not a.casa.is_dir() or (a.original is not None and not a.original.is_file()):
        print("erro de uso: pasta do agente ou --original não existe", file=sys.stderr)
        return 2
    resultados.clear()
    conferir_agents(a.casa, a.original)
    conferir_registro(a.casa / "licoes" / "REGISTRO.md", a.nova, "registro")
    conferir_skill(a.casa)
    conferir_referencias(a.casa)
    conferir_teste(a.casa)
    for ok, nome, det in resultados:
        print(f"{'PASSOU' if ok else 'FALHOU'}  {nome}" + (f"  ({det})" if det and not ok else ""))
    falhas = sum(1 for ok, *_ in resultados if not ok)
    print(f"---- {len(resultados) - falhas} passaram, {falhas} falharam")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
