import unittest
import pygame
from unittest.mock import patch, Mock
from collections import defaultdict
from main import Jogo
from mapa import Mapa


class TestTransicoes(unittest.TestCase):

    def setUp(self):
        self.jogo = Jogo()
        self.jogo.estado = "inicio"
        self.jogo.sons = Mock()
        self.jogo.jogador.sons = self.jogo.sons

    def tearDown(self):
        pygame.quit()

    def posicionar(self, mapa, x, y):
        self.jogo.mapa = Mapa(mapa)
        self.jogo.obstaculos = self.jogo.mapa.obstaculos
        self.jogo.jogador.posicao = pygame.Vector2(x, y)

    def executar_ciclo(self):
        self.jogo.rodando = True
        saida = pygame.event.Event(pygame.QUIT)

        with patch("pygame.quit"):
            with patch("pygame.event.get",
                       side_effect=[[], [saida]]):
                with patch("pygame.key.get_pressed",
                           return_value=defaultdict(bool)):
                    self.jogo.executar()

    def verificar_transicao(self, origem, x, y,
                            destino, novo_x, novo_y):
        self.posicionar(origem, x, y)
        self.executar_ciclo()

        self.assertEqual(self.jogo.mapa.nome, destino)
        self.assertEqual(
            self.jogo.jogador.posicao,
            pygame.Vector2(novo_x, novo_y)
        )
        self.assertIs(
            self.jogo.obstaculos,
            self.jogo.mapa.obstaculos
        )

    def test_exterior_sem_cracha(self):
        self.posicionar("exterior_cin", 928, 254)
        self.executar_ciclo()
        self.assertEqual(
            self.jogo.mapa.nome, "exterior_cin"
        )

    def test_exterior_entrada(self):
        self.jogo.tem_cracha = True
        self.verificar_transicao(
            "exterior_cin", 928, 254,
            "entrada_cin", 16, 254
        )

    def test_entrada_exterior(self):
        self.verificar_transicao(
            "entrada_cin", 0, 254,
            "exterior_cin", 880, 254
        )

    def test_entrada_hall(self):
        self.verificar_transicao(
            "entrada_cin", 928, 254,
            "hall_cin", 124, 40
        )
        self.assertEqual(
            self.jogo.jogador.direcao, "baixo"
        )

    def test_hall_entrada(self):
        self.verificar_transicao(
            "hall_cin", 124, 0,
            "entrada_cin", 880, 254
        )

    def test_hall_corredor1(self):
        self.verificar_transicao(
            "hall_cin", 0, 254,
            "corredor1_cin", 880, 254
        )

    def test_corredor1_hall(self):
        self.verificar_transicao(
            "corredor1_cin", 928, 254,
            "hall_cin", 16, 254
        )

    def test_hall_corredor2(self):
        self.verificar_transicao(
            "hall_cin", 928, 254,
            "corredor2_cin", 16, 254
        )

    def test_corredor2_hall(self):
        self.verificar_transicao(
            "corredor2_cin", 0, 254,
            "hall_cin", 880, 254
        )

    def test_hall_jardim(self):
        self.verificar_transicao(
            "hall_cin", 464, 508,
            "jardim_interno", 464, 110
        )

    def test_jardim_hall(self):
        self.verificar_transicao(
            "jardim_interno", 464, 0,
            "hall_cin", 464, 400
        )

    def test_corredor1_jardim(self):
        self.verificar_transicao(
            "corredor1_cin", 0, 350,
            "jardim_interno", 880, 350
        )

    def test_jardim_corredor1(self):
        self.verificar_transicao(
            "jardim_interno", 928, 350,
            "corredor1_cin", 16, 350
        )

    def test_grad05_sem_itens(self):
        self.posicionar("corredor2_cin", 928, 350)
        self.executar_ciclo()
        self.assertEqual(
            self.jogo.mapa.nome, "corredor2_cin"
        )
        self.assertFalse(
            self.jogo.cutscene_grad05_iniciada
        )

    def test_grad05_inventario_incompleto(self):
        self.jogo.tem_cracha = True
        self.jogo.tem_jornal = True

        self.jogo.itens_coletados = [
            ("Crachá", (255, 215, 0), self.jogo.cracha),
            ("Jornal", (235, 235, 235), self.jogo.jornal)
        ]

        self.posicionar("corredor2_cin", 928, 350)
        self.executar_ciclo()
        self.assertEqual(
            self.jogo.mapa.nome, "corredor2_cin"
        )

    def test_grad05_inventario_completo(self):
        self.jogo.tem_cracha = True
        self.jogo.tem_jornal = True
        self.jogo.smartphone_lido = True

        self.jogo.itens_coletados = [
            ("Crachá", (255, 215, 0), self.jogo.cracha),
            ("Jornal", (235, 235, 235), self.jogo.jornal),
            ("Smartphone", (35, 40, 55), self.jogo.smartphone)
        ]

        self.verificar_transicao(
            "corredor2_cin", 928, 350,
            "grad05", 16, 350
        )

        self.assertTrue(
            self.jogo.cutscene_grad05_iniciada
        )
        self.assertEqual(
            self.jogo.estado, "cutscene_grad05"
        )


if __name__ == "__main__":
    unittest.main()
