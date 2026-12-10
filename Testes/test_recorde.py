import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from main import Jogo

class TestRecorde(unittest.TestCase):

    def setUp(self):
        pasta = TemporaryDirectory()
        self.addCleanup(pasta.cleanup)

        self.arquivo = Path(pasta.name) / "recorde.json"
        self.jogo = Jogo.__new__(Jogo)

        isolamento = patch(
            "main.__file__",
            str(Path(pasta.name) / "main.py")
        )
        isolamento.start()
        self.addCleanup(isolamento.stop)

    def test_primeiro_recorde(self):
        self.assertEqual(
            self.jogo.atualizar_recorde(120),
            (120, True)
        )

    def test_recuperar_recorde_zerado(self):
        self.arquivo.write_text('{"melhor_tempo": 0}')

        self.assertEqual(
            self.jogo.atualizar_recorde(120),
            (120, True)
        )

    def test_melhorar_recorde(self):
        self.jogo.atualizar_recorde(120)

        self.assertEqual(
            self.jogo.atualizar_recorde(90),
            (90, True)
        )

    def test_preservar_recorde(self):
        self.jogo.atualizar_recorde(90)

        self.assertEqual(
            self.jogo.atualizar_recorde(120),
            (90, False)
        )

    def test_impedir_recorde_zero(self):
        self.jogo.atualizar_recorde(0)
        self.assertFalse(self.arquivo.exists())

    def test_persistencia_recorde(self):
        self.jogo.atualizar_recorde(120)

        dados = json.loads(self.arquivo.read_text())
        self.assertEqual(dados["melhor_tempo"], 120)


if __name__ == "__main__":
    unittest.main()

