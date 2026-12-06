import os
import unittest
from unittest.mock import Mock

os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
from sons import Sons


class TestSons(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.audio = Sons()

    def test_inicializacao(self):
        self.assertTrue(pygame.mixer.get_init())

    def test_quantidade_sons(self):
        self.assertEqual(len(self.audio.sons), 15)

    def test_sons_esperados(self):
        esperados = [
            "cracha", "jornal", "celular",
            "ataque_levi", "impacto_levi",
            "ataque_flagelo", "impacto_flagelo",
            "vitoria", "derrota",
            "passos_1", "passos_2",
            "menu_navegar", "menu_confirmar",
            "defesa", "barricades"
        ]
        self.assertCountEqual(self.audio.sons, esperados)

    def test_tipos_sonoros(self):
        for som in self.audio.sons.values():
            self.assertIsInstance(som, pygame.mixer.Sound)

    def test_duracao_sons(self):
        for nome, som in self.audio.sons.items():
            with self.subTest(som=nome):
                self.assertGreater(som.get_length(), 0)

    def test_volume_cracha(self):
        self.verificar_volume("cracha", 0.7)

    def test_volume_celular(self):
        self.verificar_volume("celular", 0.7)

    def test_volume_ataque_levi(self):
        self.verificar_volume("ataque_levi", 0.7)

    def test_volume_impacto_levi(self):
        self.verificar_volume("impacto_levi", 0.3)

    def test_volume_ataque_flagelo(self):
        self.verificar_volume("ataque_flagelo", 0.8)

    def test_volume_impacto_flagelo(self):
        self.verificar_volume("impacto_flagelo", 0.5)

    def test_volume_vitoria(self):
        self.verificar_volume("vitoria", 0.1)

    def test_volume_derrota(self):
        self.verificar_volume("derrota", 0.5)

    def test_volume_passos_1(self):
        self.verificar_volume("passos_1", 0.5)

    def test_volume_passos_2(self):
        self.verificar_volume("passos_2", 0.5)

    def test_volume_menu_navegar(self):
        self.verificar_volume("menu_navegar", 0.3)

    def test_volume_menu_confirmar(self):
        self.verificar_volume("menu_confirmar", 0.3)

    def test_volume_defesa(self):
        self.verificar_volume("defesa", 0.4)

    def test_volume_barricades(self):
        self.verificar_volume("barricades", 0.4)

    def test_volume_jornal(self):
        self.verificar_volume("jornal", 1.0)

    def verificar_volume(self, nome, esperado):
        self.assertAlmostEqual(
            self.audio.sons[nome].get_volume(),
            esperado,
            delta=0.01
        )

    def test_tocar(self):
        audio = Sons.__new__(Sons)
        efeito = Mock()
        audio.sons = {"cracha": efeito}

        audio.tocar("cracha")
        efeito.play.assert_called_once_with()

    def test_parar(self):
        audio = Sons.__new__(Sons)
        efeito = Mock()
        audio.sons = {"cracha": efeito}

        audio.parar("cracha")
        efeito.stop.assert_called_once_with()

    def test_tocar_inexistente(self):
        audio = Sons.__new__(Sons)
        efeito = Mock()
        audio.sons = {"cracha": efeito}

        audio.tocar("inexistente")
        efeito.play.assert_not_called()

    def test_parar_inexistente(self):
        audio = Sons.__new__(Sons)
        efeito = Mock()
        audio.sons = {"cracha": efeito}

        audio.parar("inexistente")
        efeito.stop.assert_not_called()


if __name__ == "__main__":
    unittest.main()
