import unittest
import pygame
from collections import defaultdict
from personagens.jogador import Jogador


class TestJogador(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        pygame.display.init()
        pygame.display.set_mode((1, 1))

    @classmethod
    def tearDownClass(cls):
        pygame.display.quit()

    def setUp(self):
        self.jogador = Jogador(100, 100)

    def mover(self, dt, *teclas, obstaculos=()):
        estado = defaultdict(bool)
        for tecla in teclas:
            estado[tecla] = True
        self.jogador.atualizar(estado, dt, obstaculos)

    def test_inicializacao(self):
        self.assertEqual(self.jogador.posicao, pygame.Vector2(100, 100))
        self.assertEqual(self.jogador.velocidade, 240)
        self.assertEqual(self.jogador.tamanho, 32)

    def test_parado(self):
        self.mover(0.1)
        self.assertEqual(self.jogador.posicao, pygame.Vector2(100, 100))
        self.assertFalse(self.jogador.andando)

    def test_direita(self):
        self.mover(0.1, pygame.K_d)
        self.assertAlmostEqual(self.jogador.posicao.x, 124)
        self.assertEqual(self.jogador.direcao, "direita")

    def test_esquerda(self):
        self.mover(0.1, pygame.K_a)
        self.assertAlmostEqual(self.jogador.posicao.x, 76)

    def test_cima(self):
        self.mover(0.1, pygame.K_w)
        self.assertAlmostEqual(self.jogador.posicao.y, 76)

    def test_baixo(self):
        self.mover(0.1, pygame.K_s)
        self.assertAlmostEqual(self.jogador.posicao.y, 124)

    def test_setas(self):
        self.mover(0.1, pygame.K_RIGHT)
        self.assertAlmostEqual(self.jogador.posicao.x, 124)

    def test_diagonal(self):
        inicio = self.jogador.posicao.copy()
        self.mover(0.1, pygame.K_w, pygame.K_d)
        distancia = self.jogador.posicao.distance_to(inicio)
        self.assertAlmostEqual(distancia, 24)

    def test_corrida_continua(self):
        for _ in range(4):
            self.mover(0.25, pygame.K_d)
        self.assertTrue(self.jogador.correndo)

    def test_corrida_duplo_toque(self):
        self.mover(0.1, pygame.K_d)
        self.mover(0.05)
        self.mover(0.1, pygame.K_d)
        self.assertTrue(self.jogador.correndo)

    def test_velocidade_corrida(self):
        for _ in range(4):
            self.mover(0.25, pygame.K_d)
        inicio = self.jogador.posicao.x
        self.mover(0.1, pygame.K_d)
        self.assertAlmostEqual(self.jogador.posicao.x - inicio, 38.4)

    def test_parar_corrida(self):
        for _ in range(4):
            self.mover(0.25, pygame.K_d)
        self.mover(0.1)
        self.assertFalse(self.jogador.correndo)

    def test_colisao_horizontal(self):
        parede = pygame.Rect(140, 0, 40, 540)
        self.mover(0.1, pygame.K_d, obstaculos=[parede])
        self.assertEqual(self.jogador.posicao.x, 108)

    def test_colisao_vertical(self):
        parede = pygame.Rect(0, 140, 960, 40)
        self.mover(0.1, pygame.K_s, obstaculos=[parede])
        self.assertEqual(self.jogador.posicao.y, 108)

    def test_limite_minimo(self):
        self.jogador.posicao = pygame.Vector2(-10, -10)
        self.jogador.limitar_na_tela(960, 540)
        self.assertEqual(self.jogador.posicao, pygame.Vector2(0, 0))

    def test_limite_maximo(self):
        self.jogador.posicao = pygame.Vector2(1000, 600)
        self.jogador.limitar_na_tela(960, 540)
        self.assertEqual(self.jogador.posicao, pygame.Vector2(928, 508))


if __name__ == "__main__":
    unittest.main()
