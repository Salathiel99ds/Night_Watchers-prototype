import unittest
import pygame
from unittest.mock import patch

from Cutscenes.Cut_scene_grad05 import CutsceneGrad05
from Cutscenes.Cut_scene_mz import CutSceneMarcoZero


class TestCutscenes(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        pygame.init()

    def setUp(self):
        self.tela = pygame.Surface((960, 540))
        self.grad = CutsceneGrad05()
        self.mz = CutSceneMarcoZero(self.tela)

        self.espaco = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_SPACE
        )

        self.invalida = pygame.event.Event(
            pygame.KEYDOWN, key=pygame.K_a
        )

    def test_grad_inicializacao(self):
        self.assertEqual(self.grad.indice, 0)
        self.assertFalse(self.grad.finalizada)
        self.assertTrue(self.grad.mostrando_sala)

    def test_grad_quadros(self):
        self.assertGreater(len(self.grad.quadros), 0)
        for quadro in self.grad.quadros:
            self.assertIsInstance(quadro, str)
            self.assertTrue(quadro.strip())

    def test_grad_iniciar_narrativa(self):
        self.grad.processar_evento(self.espaco)
        self.assertFalse(self.grad.mostrando_sala)
        self.assertEqual(self.grad.indice, 0)

    def test_grad_avancar(self):
        self.grad.processar_evento(self.espaco)
        self.grad.processar_evento(self.espaco)
        self.assertEqual(self.grad.indice, 1)

    def test_grad_tecla_invalida(self):
        self.grad.processar_evento(self.invalida)
        self.assertEqual(self.grad.indice, 0)
        self.assertTrue(self.grad.mostrando_sala)

    def test_grad_finalizar(self):
        self.grad.processar_evento(self.espaco)
        for _ in self.grad.quadros:
            self.grad.processar_evento(self.espaco)
        self.assertTrue(self.grad.finalizada)

    def test_grad_desenhar_sala(self):
        self.grad.desenhar(self.tela)
        self.assertTrue(self.grad.mostrando_sala)

    def test_grad_desenhar_quadros(self):
        self.grad.mostrando_sala = False
        for i in range(len(self.grad.quadros)):
            self.grad.indice = i
            self.grad.desenhar(self.tela)

    def test_grad_fala_mj(self):
        self.assertTrue(any(
            quadro.startswith("MJ:")
            for quadro in self.grad.quadros
        ))

    def test_mz_inicializacao(self):
        self.assertEqual(self.mz.indice, 0)
        self.assertFalse(self.mz.ativa)
        self.assertFalse(self.mz.finalizada)

    def test_mz_iniciar_dialogo(self):
        self.mz.iniciar_dialogo()
        self.assertTrue(self.mz.ativa)
        self.assertFalse(self.mz.monologo)
        self.assertEqual(
            self.mz.dialogos,
            self.mz.dialogos_iniciais
        )

    def test_mz_avancar_dialogo(self):
        self.mz.iniciar_dialogo()
        self.mz.processar_evento(self.espaco)
        self.assertEqual(self.mz.indice, 1)

    def test_mz_tecla_invalida(self):
        self.mz.iniciar_dialogo()
        self.mz.processar_evento(self.invalida)
        self.assertEqual(self.mz.indice, 0)

    def test_mz_dialogo_inativo(self):
        self.mz.processar_evento(self.espaco)
        self.assertEqual(self.mz.indice, 0)

    def test_mz_finalizar_dialogo(self):
        self.mz.iniciar_dialogo()
        for _ in self.mz.dialogos:
            self.mz.processar_evento(self.espaco)
        self.assertFalse(self.mz.ativa)
        self.assertTrue(self.mz.finalizada)

    def test_mz_iniciar_monologo(self):
        self.mz.iniciar_monologo()
        self.assertTrue(self.mz.ativa)
        self.assertTrue(self.mz.monologo)
        self.assertEqual(self.mz.indice, 0)
        self.assertEqual(
            self.mz.dialogos,
            self.mz.dialogo_final
        )

    def test_mz_avancar_monologo(self):
        self.mz.iniciar_monologo()
        self.mz.processar_evento(self.espaco)
        self.assertEqual(self.mz.indice, 1)

    def test_mz_encerramento_temporizado(self):
        self.mz.iniciar_monologo()
        self.mz.indice = len(self.mz.dialogos) - 1

        with patch(
            "pygame.time.get_ticks",
            return_value=1000
        ):
            self.mz.processar_evento(self.espaco)

        self.assertEqual(self.mz.encerramento_ate, 2400)
        self.assertFalse(self.mz.finalizada)

        with patch(
            "pygame.time.get_ticks",
            return_value=2400
        ):
            self.mz.desenhar()

        self.assertTrue(self.mz.finalizada)
        self.assertFalse(self.mz.ativa)

    def test_mz_bloqueio_encerramento(self):
        self.mz.iniciar_monologo()
        self.mz.encerramento_ate = 2400
        self.mz.processar_evento(self.espaco)
        self.assertEqual(self.mz.indice, 0)

    def test_mz_quebrar_texto(self):
        texto = "Night Watchers O Flagelo Fulgurante"
        linhas = self.mz.quebrar_texto(texto, 150)

        self.assertGreater(len(linhas), 1)
        self.assertEqual(" ".join(linhas), texto)

        for linha in linhas:
            self.assertLessEqual(
                self.mz.fonte.size(linha)[0], 150
            )

    def test_mz_desenhar_dialogos(self):
        self.mz.iniciar_dialogo()
        for i in range(len(self.mz.dialogos)):
            self.mz.indice = i
            self.mz.desenhar()

    def test_mz_desenhar_monologo(self):
        self.mz.iniciar_monologo()
        for i in range(len(self.mz.dialogos)):
            self.mz.indice = i
            self.mz.desenhar()


if __name__ == "__main__":
    unittest.main()
