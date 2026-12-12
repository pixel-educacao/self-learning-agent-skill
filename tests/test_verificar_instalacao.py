#!/usr/bin/env python3
"""Testes do verificador, montados a partir dos blocos do próprio SKILL.md.

Uma instalação correta precisa passar; cada defeito plantado precisa falhar.
Rodar: python3 tests/test_verificar_instalacao.py
"""
from __future__ import annotations

import io
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import verificar_instalacao as v  # noqa: E402

SKILL = (RAIZ / "SKILL.md").read_text(encoding="utf-8")
ORIGINAL = (RAIZ / "tests" / "fixtures" / "AGENTS-antes.md").read_text(encoding="utf-8")


def bloco(passo: int) -> str:
    trecho = SKILL[SKILL.index(f"## Passo {passo}:"):]
    return re.search(r"```markdown\n(.*?)\n```", trecho, re.S).group(1)


LICAO = """### L-001 · Resumo com números sem fonte
- Data: 2026-12-12
- O que aconteceu: mandei o resumo sem dizer de onde vieram os números
- Por que aconteceu: não tinha passo de fonte
- O que impede de voltar: cada número sai com a origem ao lado
- Estado: anotada
- Vezes que aconteceu: {vezes}
- Prova:

"""


def registro() -> str:
    return bloco(1).rstrip() + "\n\n" + bloco(4) + "\n"


def com_licao(texto: str, licao: str) -> str:
    return re.sub(r"^## Lições herdadas$", lambda m: licao + m.group(0), texto, count=1, flags=re.M)


class Verificador(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.casa = self.tmp / "casa"
        (self.casa / "licoes").mkdir(parents=True)
        (self.casa / "skills" / "aprender-com-erro").mkdir(parents=True)
        (self.casa / "arquivo" / "_teste-2026-12-12").mkdir(parents=True)
        self.orig = self.tmp / "AGENTS-antes.md"
        self.orig.write_text(ORIGINAL, encoding="utf-8")
        (self.casa / "AGENTS.md").write_text(ORIGINAL.rstrip() + "\n\n" + bloco(2) + "\n", encoding="utf-8")
        (self.casa / "licoes" / "REGISTRO.md").write_text(registro(), encoding="utf-8")
        (self.casa / "skills" / "aprender-com-erro" / "SKILL.md").write_text(bloco(3) + "\n", encoding="utf-8")
        (self.casa / "licoes" / "REFERENCIAS.md").write_text(bloco(5) + "\n", encoding="utf-8")
        self.teste = self.casa / "arquivo" / "_teste-2026-12-12" / "REGISTRO.md"
        self.teste.write_text(com_licao(registro(), LICAO.format(vezes=2)), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def rodar(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = v.main([str(self.casa), "--original", str(self.orig), "--nova"])
        return code, out.getvalue()

    def falha_em(self, trecho):
        code, out = self.rodar()
        self.assertEqual(code, 1, out)
        self.assertRegex(out, rf"FALHOU  .*{trecho}")

    def test_instalacao_correta_passa(self):
        code, out = self.rodar()
        self.assertEqual(code, 0, out)

    def test_duplicata_no_teste_3_falha(self):
        s = self.teste.read_text(encoding="utf-8")
        self.teste.write_text(com_licao(s, LICAO.format(vezes=1).replace("L-001", "L-002")), encoding="utf-8")
        self.falha_em("não duplicou")

    def test_contagem_nao_subiu_falha(self):
        self.teste.write_text(com_licao(registro(), LICAO.format(vezes=1)), encoding="utf-8")
        self.falha_em("contou 2 vezes")

    def test_agents_antigo_alterado_falha(self):
        p = self.casa / "AGENTS.md"
        p.write_text(p.read_text(encoding="utf-8").replace("Peço antes", "Faço sem pedir", 1), encoding="utf-8")
        self.falha_em("antigo intacto")

    def test_bloco_duplicado_falha(self):
        p = self.casa / "AGENTS.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n" + bloco(2) + "\n", encoding="utf-8")
        self.falha_em("uma vez só")

    def test_sem_fechamento_falha(self):
        p = self.casa / "AGENTS.md"
        p.write_text(p.read_text(encoding="utf-8").replace(v.FECHA, ""), encoding="utf-8")
        self.falha_em("bloco fechado")

    def test_herdada_faltando_falha(self):
        p = self.casa / "licoes" / "REGISTRO.md"
        s = p.read_text(encoding="utf-8")
        p.write_text(s[: s.index("### H-10")], encoding="utf-8")
        self.falha_em("10 lições herdadas")

    def test_licao_de_teste_no_registro_real_falha(self):
        p = self.casa / "licoes" / "REGISTRO.md"
        p.write_text(com_licao(p.read_text(encoding="utf-8"), LICAO.format(vezes=1)), encoding="utf-8")
        self.falha_em("sem lição própria")

    def test_licao_no_lugar_errado_falha(self):
        self.teste.write_text(registro() + "\n" + LICAO.format(vezes=2), encoding="utf-8")
        self.falha_em("acima das herdadas")

    def test_copia_de_teste_esquecida_falha(self):
        (self.casa / "licoes" / "_teste").mkdir()
        self.falha_em("cópia de teste arquivada")

    def test_modelo_copiado_como_licao_falha(self):
        self.teste.write_text(com_licao(self.teste.read_text(encoding="utf-8"), "### L-NNN · título curto do erro\n\n"), encoding="utf-8")
        self.falha_em("modelo não virou lição")

    def test_referencias_faltando_falha(self):
        (self.casa / "licoes" / "REFERENCIAS.md").unlink()
        self.falha_em("referências instaladas")

    def test_link_inventado_falha(self):
        p = self.casa / "licoes" / "REFERENCIAS.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n- Fonte: https://exemplo-inventado.com/video\n", encoding="utf-8")
        self.falha_em("links só das fontes")

    def test_portas_sem_volta_cortadas_falha(self):
        p = self.casa / "AGENTS.md"
        s = p.read_text(encoding="utf-8")
        s = re.sub(r"(Minhas portas sem volta:\n)(?:[ \t]+- .+\n){3}", r"\1", s, count=1)
        p.write_text(s, encoding="utf-8")
        self.falha_em("portas sem volta")

    def test_skill_faltando_falha(self):
        (self.casa / "skills" / "aprender-com-erro" / "SKILL.md").unlink()
        self.falha_em("aprender-com-erro instalada")


if __name__ == "__main__":
    unittest.main(verbosity=1)
