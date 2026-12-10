import pygame
from Telas.cenario_noturno import carregar_fonte
from Telas.caixas import DOURADO, desenhar_caixa, desenhar_tecla, fonte_pixel


class TelaPausa:

    def __init__(self):
        self.fonte_titulo = carregar_fonte("CinzelDecorative-Bold.ttf", 50)
        self.fonte_texto = carregar_fonte("Cinzel.ttf", 26)
        self.fonte_controles = fonte_pixel(24)

        self.opcoes = ["Continuar", "Menu principal", "Sair do jogo"]
        self.acoes = ["continuar", "menu", "sair"]
        self.selecionada = 0

        self.botoes = []
        for i in range(len(self.opcoes)):
            self.botoes.append(pygame.Rect(355, 146 + i * 56, 250, 48))

        self.fundo = None

        self.controles = [
            ("WASD", "mover"),
            ("E", "interagir"),
            ("ESPAÇO", "avançar falas"),
            ("J", "Sign"),
            ("K / Q", "defender (FTLL)"),
            ("L", "Barricades"),
            ("ESC", "pausa"),
            ("M", "som"),
            ("F11", "tela cheia"),
            ("F12", "captura de tela"),
        ]

    def abrir(self, tela):
        self.fundo = tela.copy()
        self.selecionada = 0

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_UP, pygame.K_w):
                self.selecionada = (self.selecionada - 1) % len(self.opcoes)
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionada = (self.selecionada + 1) % len(self.opcoes)
            elif evento.key == pygame.K_RETURN:
                return self.acoes[self.selecionada]
            elif evento.key == pygame.K_ESCAPE:
                return "continuar"

        elif evento.type == pygame.MOUSEMOTION:
            for i in range(len(self.botoes)):
                if self.botoes[i].collidepoint(evento.pos):
                    self.selecionada = i

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i in range(len(self.botoes)):
                if self.botoes[i].collidepoint(evento.pos):
                    return self.acoes[i]

        return ""

    def desenhar(self, tela):
        largura, altura = tela.get_size()

        if self.fundo is not None:
            tela.blit(self.fundo, (0, 0))

        escurecer = pygame.Surface((largura, altura), pygame.SRCALPHA)
        escurecer.fill((8, 6, 14, 225))
        tela.blit(escurecer, (0, 0))

        sombra = self.fonte_titulo.render("Pausado", True, (40, 24, 6))
        titulo = self.fonte_titulo.render("Pausado", True, (245, 205, 110))
        tela.blit(sombra, sombra.get_rect(center=(largura // 2 + 3, 77)))
        tela.blit(titulo, titulo.get_rect(center=(largura // 2, 74)))

        for i in range(len(self.opcoes)):
            centro = self.botoes[i].center

            if i == self.selecionada:
                desenhar_caixa(tela, self.botoes[i])
                texto = self.fonte_texto.render(self.opcoes[i].upper(), True, (245, 205, 110))
            else:
                texto = self.fonte_texto.render(self.opcoes[i].upper(), True, (170, 165, 185))

            tela.blit(texto, texto.get_rect(center=centro))

        painel = desenhar_caixa(tela, (110, 326, 740, 196), DOURADO, 220)
        for i, (tecla, acao) in enumerate(self.controles):
            coluna, linha = i // 5, i % 5
            x = painel.x + 30 + coluna * 360
            y = painel.y + 16 + linha * 36
            corpo = desenhar_tecla(tela, x, y, tecla, self.fonte_controles)
            texto = self.fonte_controles.render(acao, False, (225, 218, 200))
            tela.blit(texto, (x + 100, corpo.centery - texto.get_height() // 2 - 2))
