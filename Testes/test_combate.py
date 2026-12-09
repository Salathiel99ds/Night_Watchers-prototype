import unittest
from unittest.mock import Mock
import pygame

from Marco_Zero import MarcoZero


class TestCombate(unittest.TestCase):

    def setUp(self):
        pygame.init()
        self.addCleanup(pygame.quit)
        tela = pygame.display.set_mode((960, 540))
        self.combate = MarcoZero(tela, Mock())
        self.combate.cutscene.ativa = False

    def aproximar(self):
        self.combate.jogador.posicao = pygame.Vector2(
            710, 350
        )

    def preparar_ataque(self):
        self.aproximar()
        self.combate.preparando_ataque = True
        self.combate.tempo_preparacao = 0.1

    def ativar_especial(self):
        self.combate.iniciar_segunda_fase()
        self.combate.vida_flagelo = 25
        self.combate.vida_levi = 10
        self.combate.ativar_barricades()

    def test_vida_inicial_levi(self):
        self.assertEqual(self.combate.vida_levi, 100)

    def test_vida_inicial_flagelo(self):
        self.assertEqual(self.combate.vida_flagelo, 100)

    def test_sign_dano(self):
        self.aproximar()
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 92)

    def test_sign_distante(self):
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 100)

    def test_sign_recarga(self):
        self.aproximar()
        self.combate.usar_sign()
        self.assertAlmostEqual(self.combate.recarga_sign, 0.4)

    def test_sign_durante_recarga(self):
        self.aproximar()
        self.combate.usar_sign()
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 92)

    def test_sign_durante_defesa(self):
        self.aproximar()
        self.combate.defendendo = True
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 100)

    def test_sign_sem_limite_fase_humana(self):
        self.aproximar()
        self.combate.vida_flagelo = 44
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 36)

    def test_trasformacao_flagelo(self):
        self.aproximar()
        self.combate.vida_flagelo = 8
        self.combate.usar_sign()

        self.assertEqual(self.combate.fase_flagelo, 2)
        self.assertEqual(self.combate.vida_flagelo, 100)
        self.assertEqual(self.combate.vida_levi, 100)
        self.assertEqual(self.combate.dano_flagelo, 19) 
        self.assertEqual(self.combate.dano_sign, 12)
        self.assertEqual(self.combate.velocidade_flagelo, 150)

    def test_sign_dano_segunda_fase(self):
        self.aproximar()
        self.combate.iniciar_segunda_fase()
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 88)

    def test_sign_limite_segunda_Fase(self):
        self.aproximar()
        self.combate.iniciar_segunda_fase()
        self.combate.vida_flagelo = 5
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 1)

    def test_flagelo_aproximacao(self):
        distancia = self.combate.centro_jogador().distance_to(
            self.combate.centro_inimigo()
        )
        self.combate.atualizar_flagelo(0.1)
        nova_distancia = self.combate.centro_jogador().distance_to(
            self.combate.centro_inimigo()
        )
        self.assertLess(nova_distancia, distancia)

    def test_flagelo_preparacao(self):
        self.aproximar()
        self.combate.atualizar_flagelo(0.1)
        self.assertTrue(self.combate.preparando_ataque)

    def test_flagelo_dano(self):
        self.preparar_ataque()
        self.combate.atualizar_flagelo(0.2)
        self.assertEqual(self.combate.vida_levi, 85)

    def test_flagelo_recarga(self):
        self.preparar_ataque()
        self.combate.atualizar_flagelo(0.2)
        self.assertAlmostEqual(self.combate.recarga_flagelo, 1.5)

    def test_defesa_bloqueia_dano(self):
        self.preparar_ataque()
        self.combate.defendendo = True
        self.combate.atualizar_flagelo(0.2)
        self.assertEqual(self.combate.vida_levi, 100)

    def test_vida_nao_negativa(self):
        self.preparar_ataque()
        self.combate.vida_levi = 5
        self.combate.atualizar_flagelo(0.2)
        self.assertEqual(self.combate.vida_levi, 0)

    def test_barricades_vida_alta(self):
        self.combate.vida_levi = 31
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_barricades_vida_zero(self):
        self.combate.vida_levi = 0
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_barricades_ativacao(self):
        self.ativar_especial()
        self.assertTrue(self.combate.barricades_ativo)
        self.assertEqual(self.combate.tempo_barricades, 3)
        self.assertEqual(self.combate.toques_necessarios, 8)

    def test_barricades_sucesso(self):
        self.ativar_especial()
        for i in range(8):
            evento = pygame.event.Event(
                pygame.KEYDOWN, key=pygame.K_SPACE
            )
            self.combate.processar_evento(evento)
        self.combate.atualizar_barricades(0.1)
        self.assertEqual(self.combate.vida_flagelo, 0)
        self.assertFalse(self.combate.barricades_ativo)
        self.assertTrue(self.combate.barricades_usado)

    def test_barricades_fracasso(self):
        self.ativar_especial()
        self.combate.atualizar_barricades(3.1)
        self.assertEqual(self.combate.vida_levi, 0)
        self.assertFalse(self.combate.barricades_ativo)
        self.assertTrue(self.combate.barricades_usado)

    def test_barricades_sem_reutilizacao(self):
        self.combate.vida_levi = 30
        self.combate.barricades_usado = True
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_sign_apos_derrota(self):
        self.aproximar()
        self.combate.vida_flagelo = 0
        self.combate.usar_sign()
        self.assertEqual(self.combate.vida_flagelo, 0)

    def test_ataque_apos_monologo(self):
        self.aproximar()
        self.combate.vida_flagelo = 0
        self.combate.monologo_iniciado = True

        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_j
        )

        self.combate.processar_evento(evento)
        self.assertEqual(self.combate.vida_flagelo, 0)
        self.assertEqual(self.combate.recarga_sign, 0)

    def test_barricades_apos_derrota(self):
        self.combate.vida_flagelo = 0
        self.combate.vida_levi = 30

        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_l
        )

        self.combate.processar_evento(evento)
        self.assertFalse(self.combate.barricades_ativo)

    def test_barricades_bloqueado_fase_humana(self):
        self.combate.vida_flagelo = 25
        self.combate.vida_levi = 25
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_barricades_flagelo_vida_alta(self):
        self.combate.iniciar_segunda_fase()
        self.combate.vida_flagelo = 26
        self.combate.vida_levi = 25
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_barricades_levi_vida_alta(self):
        self.combate.iniciar_segunda_fase()
        self.combate.vida_flagelo = 25
        self.combate.vida_levi = 26
        self.combate.ativar_barricades()
        self.assertFalse(self.combate.barricades_ativo)

    def test_transformacao_sem_repeticao(self):
        self.combate.iniciar_segunda_fase()
        self.combate.vida_flagelo = 20
        self.combate.iniciar_segunda_fase()
        self.assertEqual(self.combate.vida_flagelo, 20)


if __name__ == "__main__":
    unittest.main()
