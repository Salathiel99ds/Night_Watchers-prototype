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
            "celular": pygame.mixer.Sound(os.path.join(pasta, "celular.wav"))
        }
    def tocar(self, nome):
        if nome in self.sons:
            self.sons[nome].play()