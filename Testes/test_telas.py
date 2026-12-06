import unittest
import pygame

from Telas.tela_start import TelaStart
from Telas.tela_tutorial import TelaTutorial
from Telas.game_over import TelaMorte
from Telas.tela_vitoria import TelaVitoria


class TestTelas(unittest.TestCase):

    def setUp(self):
        pygame.init()
        self.tela = pygame.display.set_mode((960, 540))
        self.menu = TelaStart()
        self.tutorial = TelaTutorial()
        self.morte = TelaMorte()
        self.vitoria = TelaVitoria()

    def tearDown(self):
        pygame.quit()

    def tecla(self, codigo):
        return pygame.event.Event(
            pygame.KEYDOWN, key=codigo
        )

    def test_menu_inicial(self):
        self.assertEqual(self.menu.selecionada, 0)
        self.assertEqual(
            self.menu.opcoes,
            ["Jogar", "Tutorial", "Sair"]
        )

    def test_menu_descer(self):
        self.menu.processar_evento(self.tecla(pygame.K_DOWN))
        self.assertEqual(self.menu.selecionada, 1)

    def test_menu_subir(self):
        self.menu.selecionada = 1
        self.menu.processar_evento(self.tecla(pygame.K_UP))
        self.assertEqual(self.menu.selecionada, 0)

    def test_menu_ciclo_superior(self):
        self.menu.processar_evento(self.tecla(pygame.K_UP))
        self.assertEqual(self.menu.selecionada, 2)

    def test_menu_ciclo_inferior(self):
        self.menu.selecionada = 2
        self.menu.processar_evento(self.tecla(pygame.K_DOWN))
        self.assertEqual(self.menu.selecionada, 0)

    def test_menu_was(self):
        self.menu.processar_evento(self.tecla(pygame.K_s))
        self.assertEqual(self.menu.selecionada, 1)
        self.menu.processar_evento(self.tecla(pygame.K_w))
        self.assertEqual(self.menu.selecionada, 0)

    def test_menu_jogar(self):
        resultado = self.menu.processar_evento(
            self.tecla(pygame.K_RETURN)
        )
        self.assertEqual(resultado, "jogar")

    def test_menu_tutorial(self):
        self.menu.selecionada = 1
        resultado = self.menu.processar_evento(
            self.tecla(pygame.K_RETURN)
        )
        self.assertEqual(resultado, "tutorial")

    def test_menu_sair(self):
        self.menu.selecionada = 2
        resultado = self.menu.processar_evento(
            self.tecla(pygame.K_RETURN)
        )
        self.assertEqual(resultado, "sair")

    def test_menu_escape(self):
        resultado = self.menu.processar_evento(
            self.tecla(pygame.K_ESCAPE)
        )
        self.assertEqual(resultado, "sair")

    def test_menu_mouse(self):
        evento = pygame.event.Event(
            pygame.MOUSEMOTION,
            pos=self.menu.botoes[1].center
        )
        self.menu.processar_evento(evento)
        self.assertEqual(self.menu.selecionada, 1)

    def test_menu_clique(self):
        evento = pygame.event.Event(
            pygame.MOUSEBUTTONDOWN,
            button=1,
            pos=self.menu.botoes[0].center
        )
        self.assertEqual(
            self.menu.processar_evento(evento), "jogar"
        )

    def test_menu_desenhar(self):
        self.menu.desenhar(self.tela)
        self.assertEqual(
            self.tela.get_at((0, 0))[:3], (15, 18, 28)
        )

    def test_tutorial_inicial(self):
        self.assertEqual(self.tutorial.etapa, 0)
        self.assertEqual(self.tutorial.vida_levi, 100)
        self.assertEqual(self.tutorial.vida_inimigo, 100)
        self.assertFalse(self.tutorial.qte_ativo)

    def test_tutorial_comecar(self):
        self.tutorial.processar_evento(
            self.tecla(pygame.K_RETURN)
        )
        self.assertEqual(self.tutorial.etapa, 1)

    def test_tutorial_voltar(self):
        resultado = self.tutorial.processar_evento(
            self.tecla(pygame.K_ESCAPE)
        )
        self.assertEqual(resultado, "voltar")

    def test_tutorial_concluir(self):
        self.tutorial.etapa = 4
        resultado = self.tutorial.processar_evento(
            self.tecla(pygame.K_RETURN)
        )
        self.assertEqual(resultado, "concluido")

    def test_tutorial_reiniciar(self):
        self.tutorial.etapa = 3
        self.tutorial.vida_levi = 20
        self.tutorial.acertos = 3
        self.tutorial.bloqueios = 2
        self.tutorial.qte_ativo = True
        self.tutorial.reiniciar()
        self.assertEqual(self.tutorial.etapa, 0)
        self.assertEqual(self.tutorial.vida_levi, 100)
        self.assertEqual(self.tutorial.acertos, 0)
        self.assertEqual(self.tutorial.bloqueios, 0)
        self.assertFalse(self.tutorial.qte_ativo)

    def test_tutorial_desenhar(self):
        for etapa in range(5):
            with self.subTest(etapa=etapa):
                self.tutorial.etapa = etapa
                self.tutorial.desenhar(self.tela)
                self.assertEqual(
                    self.tela.get_at((0, 0))[:3],
                    (95, 95, 95)
                )

    def test_morte_reiniciar(self):
        resultado = self.morte.processar_evento(
            self.tecla(pygame.K_r)
        )
        self.assertEqual(resultado, "reiniciar")

    def test_morte_sair(self):
        resultado = self.morte.processar_evento(
            self.tecla(pygame.K_ESCAPE)
        )
        self.assertEqual(resultado, "sair")

    def test_morte_tecla_invalida(self):
        resultado = self.morte.processar_evento(
            self.tecla(pygame.K_a)
        )
        self.assertEqual(resultado, "")

    def test_morte_desenhar(self):
        self.morte.desenhar(self.tela)
        self.assertEqual(
            self.tela.get_at((0, 0))[:3], (12, 10, 15)
        )

    def test_vitoria_reiniciar(self):
        resultado = self.vitoria.processar_evento(
            self.tecla(pygame.K_r)
        )
        self.assertEqual(resultado, "reiniciar")

    def test_vitoria_sair(self):
        resultado = self.vitoria.processar_evento(
            self.tecla(pygame.K_ESCAPE)
        )
        self.assertEqual(resultado, "sair")

    def test_vitoria_tecla_invalida(self):
        resultado = self.vitoria.processar_evento(
            self.tecla(pygame.K_a)
        )
        self.assertEqual(resultado, "")

    def test_vitoria_desenhar(self):
        self.vitoria.desenhar(self.tela)
        self.assertEqual(
            self.tela.get_at((0, 0))[:3], (15, 18, 28)
        )


if __name__ == "__main__":
    unittest.main()
          
