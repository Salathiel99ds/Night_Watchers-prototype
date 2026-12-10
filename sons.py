import pygame
import os

class Sons:
    def __init__(self):
        # Inicializa o sistema de áudio
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        # Caminho da pasta dos sons
        pasta = os.path.join(os.path.dirname(__file__), "assets", "sons")
        self.pasta = pasta
        self.musica_atual = None
        self.volume_musica = 0.35
        self.volumes_salvos = None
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
            "derrota": pygame.mixer.Sound(os.path.join(pasta, "derrota.wav")),
            "passos_1": pygame.mixer.Sound(os.path.join(pasta, "passos_1.wav")),
            "passos_2": pygame.mixer.Sound(os.path.join(pasta, "passos_2.wav")),
            "menu_navegar": pygame.mixer.Sound(os.path.join(pasta, "menu_navegar.wav")),
            "menu_confirmar": pygame.mixer.Sound(os.path.join(pasta, "menu_confirmar.wav")),
            "defesa": pygame.mixer.Sound(os.path.join(pasta, "defesa.wav")),
            "barricades": pygame.mixer.Sound(os.path.join(pasta, "barricades.wav"))
        }

        self.sons["cracha"].set_volume(0.7)
        self.sons["celular"].set_volume(0.7)

        self.sons["ataque_levi"].set_volume(0.7)
        self.sons["impacto_levi"].set_volume(0.3)

        self.sons["ataque_flagelo"].set_volume(0.8)
        self.sons["impacto_flagelo"].set_volume(0.5)

        self.sons["vitoria"].set_volume(0.1)
        self.sons["derrota"].set_volume(0.5)

        self.sons["passos_1"].set_volume(0.5)
        self.sons["passos_2"].set_volume(0.5)

        self.sons["menu_navegar"].set_volume(0.3)
        self.sons["menu_confirmar"].set_volume(0.3)

        self.sons["defesa"].set_volume(0.4)
        self.sons["barricades"].set_volume(0.4)

    def tocar(self, nome):
        if nome in self.sons:
            self.sons[nome].play()

    def parar(self, nome):
        if nome in self.sons:
            self.sons[nome].stop()

    def tocar_musica(self, nome):
        if nome == self.musica_atual:
            return
        self.musica_atual = nome

        if nome is None:
            pygame.mixer.music.fadeout(800)
            return

        caminho = os.path.join(self.pasta, f"musica_{nome}.ogg")
        try:
            pygame.mixer.music.load(caminho)
            pygame.mixer.music.set_volume(0 if self.volumes_salvos else self.volume_musica)
            pygame.mixer.music.play(-1, fade_ms=1000)
        except pygame.error:
            pass

    def alternar_mudo(self):
        if self.volumes_salvos is None:
            self.volumes_salvos = {nome: som.get_volume() for nome, som in self.sons.items()}
            for som in self.sons.values():
                som.set_volume(0)
            pygame.mixer.music.set_volume(0)
            return True

        for nome, volume in self.volumes_salvos.items():
            self.sons[nome].set_volume(volume)
        pygame.mixer.music.set_volume(self.volume_musica)
        self.volumes_salvos = None
        return False
