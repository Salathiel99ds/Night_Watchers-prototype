import pygame
import os

class Sons:
    def __init__(self):
        # Inicializa o sistema de áudio
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        # Caminho da pasta dos sons
        pasta = os.path.join(os.path.dirname(__file__), "assets", "sons")
        # Carregamento dos efeitos sonoros
        self.sons = {
            "cracha": pygame.mixer.Sound(os.path.join(pasta, "cracha.wav")),
            "jornal": pygame.mixer.Sound(os.path.join(pasta, "jornal.wav")),
            "celular": pygame.mixer.Sound(os.path.join(pasta, "celular.wav")),
            "ataque_levi": pygame.mixer.Sound(os.path.join(pasta, "ataque_levi.wav")),
            "impacto_levi": pygame.mixer.Sound(os.path.join(pasta, "impacto_levi.wav")),
            "ataque_flagelo": pygame.mixer.Sound(os.path.join(pasta, "ataque_flagelo.wav")),
            "impacto_flagelo": pygame.mixer.Sound(os.path.join(pasta, "impacto_flagelo.wav")),
            "vitoria": pygame.mixer.Sound(os.path.join(pasta, "vitoria.wav")),
            "derrota": pygame.mixer.Sound(os.path.join(pasta, "derrota.wav"))
        }

        self.sons["cracha"].set_volume(0.7)
        self.sons["celular"].set_volume(0.7)

        self.sons["ataque_levi"].set_volume(0.7)
        self.sons["impacto_levi"].set_volume(0.3)

        self.sons["ataque_flagelo"].set_volume(0.8)
        self.sons["impacto_flagelo"].set_volume(0.5)

        self.sons["vitoria"].set_volume(0.1)
        self.sons["derrota"].set_volume(0.5)

    def tocar(self, nome):
        if nome in self.sons:
            self.sons[nome].play()

    def parar(self, nome):
        if nome in self.sons:
            self.sons[nome].stop()