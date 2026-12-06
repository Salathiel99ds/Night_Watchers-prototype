import unittest
import pygame
from unittest.mock import patch, Mock
from collections import defaultdict
from main import Jogo
from mapa import Mapa


class TestColetaveis(unittest.TestCase):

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

    def executar_ciclo(self, eventos=()):
        self.jogo.rodando = True

        saida = pygame.event.Event(pygame.QUIT)

      with patch("pygame.quit"):
        with patch("pygame.event.get",
                   side_effect=[list(eventos), [saida]]):
            with patch("pygame.key.get_pressed",
                       return_value=defaultdict(bool)):
                self.jogo.executar()

        pygame.init()
        self.jogo.tela = pygame.display.set_mode((960, 540))

    def coletar_cracha(self):
        self.posicionar("exterior_cin", 520, 300)
        self.executar_ciclo()

    def coletar_jornal(self):
        self.posicionar("hall_cin", 100, 205)
        self.executar_ciclo()

    def coletar_smartphone(self):
        self.posicionar("jardim_interno", 472, 245)
        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_e
        )
        self.executar_ciclo([evento])

    def test_inventario_inicial(self):
        self.assertEqual(self.jogo.itens_coletados, [])
        self.assertEqual(self.jogo.total_itens, 3)
        self.assertFalse(self.jogo.tem_cracha)
        self.assertFalse(self.jogo.tem_jornal)
        self.assertFalse(self.jogo.smartphone_lido)

    def test_coleta_cracha(self):
        self.coletar_cracha()
        self.assertTrue(self.jogo.tem_cracha)
        self.assertEqual(len(self.jogo.itens_coletados), 1)
        self.assertEqual(
            self.jogo.itens_coletados[0][0], "Crachá"
        )

    def test_coleta_jornal(self):
        self.coletar_jornal()
        self.assertTrue(self.jogo.tem_jornal)
        self.assertEqual(len(self.jogo.itens_coletados), 1)
        self.assertEqual(
            self.jogo.itens_coletados[0][0], "Jornal"
        )

    def test_coleta_smartphone(self):
        self.coletar_smartphone()
        self.assertTrue(self.jogo.smartphone_lido)
        self.assertEqual(len(self.jogo.itens_coletados), 1)
        self.assertEqual(
            self.jogo.itens_coletados[0][0], "Smartphone"
        )

    def test_cracha_sem_duplicacao(self):
        self.coletar_cracha()
        self.coletar_cracha()
        self.assertEqual(len(self.jogo.itens_coletados), 1)

    def test_jornal_sem_duplicacao(self):
        self.coletar_jornal()
        self.coletar_jornal()
        self.assertEqual(len(self.jogo.itens_coletados), 1)

    def test_smartphone_sem_duplicacao(self):
        self.coletar_smartphone()
        self.coletar_smartphone()
        self.assertEqual(len(self.jogo.itens_coletados), 1)

    def test_smartphone_sem_interacao(self):
        self.posicionar("jardim_interno", 472, 245)
        self.executar_ciclo()
        self.assertFalse(self.jogo.smartphone_lido)

    def test_smartphone_distante(self):
        self.posicionar("jardim_interno", 100, 100)
        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_e
        )
        self.executar_ciclo([evento])
        self.assertFalse(self.jogo.smartphone_lido)

    def test_cracha_mapa_incorreto(self):
        self.posicionar("hall_cin", 520, 300)
        self.executar_ciclo()
        self.assertFalse(self.jogo.tem_cracha)

    def test_jornal_mapa_incorreto(self):
        self.posicionar("exterior_cin", 100, 205)
        self.executar_ciclo()
        self.assertFalse(self.jogo.tem_jornal)

    def test_inventario_completo(self):
        self.coletar_cracha()
        self.coletar_jornal()
        self.coletar_smartphone()

        nomes = [
            item[0] for item in self.jogo.itens_coletados
        ]

        self.assertEqual(len(nomes), 3)
        self.assertCountEqual(
            nomes, ["Crachá", "Jornal", "Smartphone"]
        )

    def test_reiniciar_inventario(self):
        self.coletar_cracha()
        self.coletar_jornal()
        self.coletar_smartphone()

        self.jogo.reiniciar_partida()

        self.assertEqual(self.jogo.itens_coletados, [])
        self.assertFalse(self.jogo.tem_cracha)
        self.assertFalse(self.jogo.tem_jornal)
        self.assertFalse(self.jogo.smartphone_lido)


if __name__ == "__main__":
    unittest.main()
  
