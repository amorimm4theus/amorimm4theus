"""Garante que o topo do README tem texto puro (lido por busca e recrutadores), não só imagens.

uso: python -m unittest scripts/test_readme.py
"""
import re
import unittest
from pathlib import Path

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
BLOCO = re.search(r"<!-- recrutador:inicio -->(.*?)<!-- recrutador:fim -->", README, re.S)


def texto(html: str) -> str:
    return re.sub(r"<[^>]+>", " ", html)


class TestBlocoRecrutador(unittest.TestCase):
    def test_bloco_existe_antes_do_hero(self):
        self.assertIsNotNone(BLOCO, "falta o bloco <!-- recrutador:inicio --> ... <!-- recrutador:fim -->")
        self.assertLess(BLOCO.start(), README.index("hero-dark.gif"), "o bloco deve vir antes do hero")

    def test_bloco_e_texto_puro(self):
        self.assertNotIn("<img", BLOCO.group(1))
        self.assertNotIn("<picture", BLOCO.group(1))

    def test_palavras_chave_das_vagas(self):
        t = texto(BLOCO.group(1)).lower()
        for k in ["full stack", "back-end", "tech lead", "php", "laravel", "node.js", "typescript", "react", "react native", "testes", "ia"]:
            self.assertIn(k, t, f"falta a palavra-chave {k!r}")

    def test_disponibilidade(self):
        t = texto(BLOCO.group(1)).lower()
        self.assertIn("disponível", t)
        self.assertIn("clt", t)
        self.assertIn("pj", t)

    def test_links_de_contato(self):
        b = BLOCO.group(1)
        self.assertIn("https://www.linkedin.com/in/matheus-amorim-44420a203", b)
        self.assertIn("https://amorim-co.de", b)
        self.assertIn("mailto:matheus@amorim-co.de", b)

    def test_nao_afirma_o_que_nao_e_verdade(self):
        t = texto(BLOCO.group(1)).lower()
        for proibido in ["vue", "kubernetes", "aws", "java ", "inglês fluente", "fluent english", "cto"]:
            self.assertNotIn(proibido, t, f"afirmação proibida: {proibido!r}")


if __name__ == "__main__":
    unittest.main()
