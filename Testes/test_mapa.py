import unittest
import pygame
from mapa import Mapa


class TestMapa(unittest.TestCase):
    def setUp(self):
        self.cenarios = {
            "exterior_cin": 4,
            "entrada_cin": 4,
            "hall_cin": 6,
            "corredor1_cin": 3,
            "jardim_interno": 4,
            "corredor2_cin": 4,
            "grad05": 3
        }

    def test_mapa_padrao(self):
        self.assertEqual(Mapa().nome, "exterior_cin")

    def test_inicializacao(self):
        for nome in self.cenarios:
            self.assertEqual(Mapa(nome).nome, nome)

    def test_quantidade(self):
        for nome, total in self.cenarios.items():
            self.assertEqual(len(Mapa(nome).obstaculos), total)

    def test_tipos(self):
        for nome in self.cenarios:
            for obs in Mapa(nome).obstaculos:
                self.assertIsInstance(obs, pygame.Rect)

    def test_dimensoes(self):
        for nome in self.cenarios:
            for obs in Mapa(nome).obstaculos:
                self.assertGreater(obs.width, 0)
                self.assertGreater(obs.height, 0)

    def test_limites(self):
        limites = pygame.Rect(0, 0, 960, 540)
        for nome in self.cenarios:
            for obs in Mapa(nome).obstaculos:
                self.assertTrue(limites.contains(obs))

    def test_bloqueio(self):
        mapa = Mapa("corredor1_cin")
        self.assertIn(pygame.Rect(300, 90, 60, 360), mapa.obstaculos)

    def test_desenhar(self):
        tela = pygame.Surface((960, 540))
        for nome in self.cenarios:
            Mapa(nome).desenhar(tela)


if __name__ == "__main__":
    unittest.main()      
