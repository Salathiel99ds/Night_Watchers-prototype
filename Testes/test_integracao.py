import unittest
import pygame
from unittest.mock import Mock, patch
from collections import defaultdict

from main import Jogo


class TestIntegracao(unittest.TestCase):

    def setUp(self):
        self.jogo = Jogo()
        self.addCleanup(pygame.quit)
        self.jogo.estado = "inicio"
        self.jogo.sons = Mock()
        self.jogo.jogador.sons = self.jogo.sons

    def executar_ciclo(self, eventos=()):
        self.jogo.rodando = True
        saida = pygame.event.Event(pygame.QUIT)

        with patch("pygame.quit"):
            with patch("pygame.event.get",
                       side_effect=[list(eventos), [saida]]):
                with patch("pygame.key.get_pressed",
                           return_value=defaultdict(bool)):
                    self.jogo.executar()

    def mover(self, x, y, eventos=()):
        self.jogo.jogador.posicao = pygame.Vector2(x, y)
        self.executar_ciclo(eventos)

    def explorar_cin(self):
        self.mover(520, 300)
        self.assertTrue(self.jogo.tem_cracha)

        self.mover(928, 254)
        self.assertEqual(self.jogo.mapa.nome, "entrada_cin")

        self.mover(928, 254)
        self.assertEqual(self.jogo.mapa.nome, "hall_cin")

        self.mover(100, 205)
        self.assertTrue(self.jogo.tem_jornal)

        self.mover(464, 508)
        self.assertEqual(self.jogo.mapa.nome, "jardim_interno")

        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_e
        )

        self.mover(472, 245, [evento])
        self.assertTrue(self.jogo.smartphone_lido)

        self.mover(464, 0)
        self.assertEqual(self.jogo.mapa.nome, "hall_cin")

        self.mover(928, 254)
        self.assertEqual(self.jogo.mapa.nome, "corredor2_cin")

    def acessar_grad05(self):
        self.explorar_cin()
        self.mover(928, 350)

        self.assertEqual(self.jogo.mapa.nome, "grad05")
        self.assertEqual(self.jogo.estado, "cutscene_grad05")

    def test_exploracao_completa(self):
        self.explorar_cin()

        nomes = [
            item[0] for item in self.jogo.itens_coletados
        ]

        self.assertEqual(
            nomes, ["Crachá", "Jornal", "Smartphone"]
        )

        self.assertEqual(len(nomes), 3)

    def test_acesso_grad05(self):
        self.acessar_grad05()
        self.assertTrue(self.jogo.cutscene_grad05_iniciada)

    def test_transicao_marco_zero(self):
        self.acessar_grad05()

        self.jogo.cutscene_grad05 = Mock()
        self.jogo.cutscene_grad05.finalizada = True
        self.jogo.marco_zero = Mock()
        self.jogo.marco_zero.vida_levi = 100
        self.jogo.marco_zero.vida_flagelo = 100

        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_SPACE
        )

        self.executar_ciclo([evento])

        self.assertEqual(self.jogo.estado, "marco_zero")

    def test_reinicio_apos_exploracao(self):
        self.acessar_grad05()
        self.jogo.reiniciar_partida()

        self.assertEqual(self.jogo.estado, "inicio")
        self.assertEqual(self.jogo.mapa.nome, "exterior_cin")
        self.assertEqual(self.jogo.itens_coletados, [])
        self.assertFalse(self.jogo.tem_cracha)
        self.assertFalse(self.jogo.tem_jornal)
        self.assertFalse(self.jogo.smartphone_lido)
        self.assertFalse(self.jogo.cutscene_grad05_iniciada)

    def test_derrota_no_combate(self):
        self.jogo.estado = "marco_zero"
        self.jogo.marco_zero = Mock()
        self.jogo.marco_zero.vida_levi = 0

        self.executar_ciclo()

        self.assertEqual(self.jogo.estado, "game_over")
        self.jogo.sons.tocar.assert_any_call("derrota")

    def test_vitoria_no_combate(self):
        self.jogo.estado = "marco_zero"
        self.jogo.marco_zero = Mock()
        self.jogo.marco_zero.vida_levi = 100
        self.jogo.marco_zero.vida_flagelo = 0
        self.jogo.marco_zero.monologo_iniciado = True
        self.jogo.marco_zero.cutscene.finalizada = True
        self.jogo.marco_zero.encerramento_finalizado = True

        with patch.object(
            self.jogo,
            "atualizar_recorde",
            return_value=(120, True)
        ):

         self.executar_ciclo()

        self.assertEqual(self.jogo.estado, "vitoria")
        self.jogo.sons.tocar.assert_any_call("vitoria")


if __name__ == "__main__":
    unittest.main()
