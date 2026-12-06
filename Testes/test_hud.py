import unittest
from unittest.mock import Mock, patch
from collections import defaultdict

import pygame

from main import Jogo
from mapa import Mapa


class TestHUD(unittest.TestCase):

    def setUp(self):
        self.jogo = Jogo()
        self.addCleanup(pygame.quit)
        self.jogo.estado = "inicio"
        self.jogo.sons = Mock()
        self.jogo.jogador.sons = self.jogo.sons

    def posicionar(self, mapa):
        self.jogo.mapa = Mapa(mapa)
        self.jogo.obstaculos = self.jogo.mapa.obstaculos
        self.jogo.jogador.posicao = pygame.Vector2(400, 250)

    def executar_ciclo(self, eventos=()):
        self.jogo.rodando = True
        saida = pygame.event.Event(pygame.QUIT)

        with patch("pygame.quit"):
            with patch("pygame.event.get",
                       side_effect=[list(eventos), [saida]]):
                with patch("pygame.key.get_pressed",
                           return_value=defaultdict(bool)):
                    self.jogo.executar()

    def capturar_textos(self, fonte):
        original = getattr(self.jogo, fonte)
        simulacao = Mock(wraps=original)

        with patch.object(self.jogo, fonte, simulacao):
            self.executar_ciclo()

        return [
            chamada.args[0]
            for chamada in simulacao.render.call_args_list
        ]

    def preencher_inventario(self):
        self.jogo.tem_cracha = True
        self.jogo.tem_jornal = True
        self.jogo.smartphone_lido = True

        self.jogo.itens_coletados = [
            ("Crachá", (255, 215, 0), self.jogo.cracha),
            ("Jornal", (235, 235, 235), self.jogo.jornal),
            ("Smartphone", (35, 40, 55), self.jogo.smartphone)
        ]

    def test_resolucao(self):
        self.assertEqual(
            self.jogo.tela.get_size(), (960, 540)
        )

    def test_hud_vazio(self):
        textos = self.capturar_textos("fonte_itens")
        self.assertIn("Itens: 0/3", textos)

    def test_hud_um_item(self):
        self.jogo.tem_cracha = True
        self.jogo.itens_coletados.append(
            ("Crachá", (255, 215, 0), self.jogo.cracha)
        )
        textos = self.capturar_textos("fonte_itens")
        self.assertIn("Itens: 1/3", textos)

    def test_hud_completo(self):
        self.preencher_inventario()
        textos = self.capturar_textos("fonte_itens")
        self.assertIn("Itens: 3/3", textos)

    def test_quantidades_iniciais(self):
        textos = self.capturar_textos("fonte_itens")

        for nome in ("Crachá", "Jornal", "Smartphone"):
            self.assertIn(f"{nome}: 0/ 1", textos)

    def test_quantidades_completas(self):
        self.preencher_inventario()
        textos = self.capturar_textos("fonte_itens")

        for nome in ("Crachá", "Jornal", "Smartphone"):
            self.assertIn(f"{nome}: 1/ 1", textos)

    def test_hud_posicao_padrao(self):
        self.posicionar("exterior_cin")
        self.executar_ciclo()

        self.assertEqual(
            self.jogo.tela.get_at((20, 20))[:3],
            (30, 30, 40)
        )

    def test_hud_posicao_hall(self):
        self.posicionar("hall_cin")
        self.executar_ciclo()

        self.assertEqual(
            self.jogo.tela.get_at((736, 20))[:3],
            (30, 30, 40)
        )

    def test_aviso_inventario_incompleto(self):
        self.posicionar("corredor2_cin")
        textos = self.capturar_textos("fonte_jornal")

        self.assertIn(
            "Você precisa coletar todos os itens antes de prosseguir!",
            textos
        )

    def test_aviso_inventario_completo(self):
        self.posicionar("corredor2_cin")
        self.preencher_inventario()
        textos = self.capturar_textos("fonte_jornal")

        self.assertNotIn(
            "Você precisa coletar todos os itens antes de prosseguir!",
            textos
        )

    def test_renderizacao_jornal(self):
        self.jogo.mostrar_jornal_ate = (
            pygame.time.get_ticks() + 5000
        )

        textos = self.capturar_textos("fonte_jornal")
        self.assertIn("JORNAL ENCONTRADO", textos)

    def test_renderizacao_smartphone(self):
        self.jogo.mostrar_smartphone_ate = (
            pygame.time.get_ticks() + 7000
        )

        textos = self.capturar_textos("fonte_smartphone")
        self.assertIn("SMARTPHONE DE LVN", textos)

    def test_fechar_mensagens(self):
        self.jogo.mostrar_jornal_ate = (
            pygame.time.get_ticks() + 5000
        )
        self.jogo.mostrar_smartphone_ate = (
            pygame.time.get_ticks() + 7000
        )

        evento = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_SPACE
        )

        self.executar_ciclo([evento])

        self.assertEqual(self.jogo.mostrar_jornal_ate, 0)
        self.assertEqual(self.jogo.mostrar_smartphone_ate, 0)

    def test_hud_sem_imagens(self):
        self.jogo.imagens_itens = {}
        textos = self.capturar_textos("fonte_itens")
        self.assertIn("Itens: 0/3", textos)


if __name__ == "__main__":
    unittest.main()
