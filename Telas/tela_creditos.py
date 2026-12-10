import math
import pygame
from Telas.cenario_noturno import CenarioNoturno, carregar_fonte
from Telas.caixas import DOURADO, desenhar_caixa, fonte_pixel


class TelaCreditos:

    EQUIPE = [
        ("José Salathiel", "Idealização, narrativa e estrutura do código"),
        ("João Marcelo", "Código, tela de derrota e documentação"),
        ("Francisco Gabriel", "Sprites, recursos gráficos e interfaces"),
        ("João Moinhos", "Menu inicial, tutorial e sprites"),
        ("Rafael Ferreira", "Sons, tela de vitória e apresentação"),
    ]

    def __init__(self):
        self.fonte_titulo = carregar_fonte("CinzelDecorative-Bold.ttf", 40)
        self.fonte_nome = carregar_fonte("Cinzel.ttf", 26)
        self.fonte_cargo = fonte_pixel(24)
        self.fonte_rodape = fonte_pixel(24)

        self.cenario = CenarioNoturno()
        self.escurecer = pygame.Surface((960, 540), pygame.SRCALPHA)
        self.escurecer.fill((6, 4, 16, 150))

        self.reiniciar()

    def reiniciar(self):
        self.inicio = pygame.time.get_ticks()

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN and evento.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
            return "voltar"
        return ""

    def desenhar(self, tela):
        largura, altura = tela.get_size()
        tempo = (pygame.time.get_ticks() - self.inicio) / 1000
        centro = largura // 2

        self.cenario.desenhar(tela, tempo)
        tela.blit(self.escurecer, (0, 0))

        painel = desenhar_caixa(tela, (150, 24, 660, 492))

        sombra = self.fonte_titulo.render("Night Watchers", True, (40, 24, 6))
        titulo = self.fonte_titulo.render("Night Watchers", True, (255, 215, 0))
        tela.blit(sombra, sombra.get_rect(center=(centro + 3, painel.y + 52)))
        tela.blit(titulo, titulo.get_rect(center=(centro, painel.y + 49)))

        subtitulo = self.fonte_cargo.render("EQUIPE 5  -  ARCO BRASILEIRO", False, DOURADO)
        tela.blit(subtitulo, subtitulo.get_rect(center=(centro, painel.y + 88)))
        pygame.draw.line(tela, DOURADO, (centro - 200, painel.y + 108), (centro + 200, painel.y + 108), 2)

        for i, (nome, cargo) in enumerate(self.EQUIPE):
            alfa = max(0, min(255, int((tempo - i * 0.25) * 600)))
            y = painel.y + 134 + i * 58

            texto_nome = self.fonte_nome.render(nome, True, (240, 232, 215))
            texto_cargo = self.fonte_cargo.render(cargo, False, (175, 168, 195))
            texto_nome.set_alpha(alfa)
            texto_cargo.set_alpha(alfa)
            tela.blit(texto_nome, texto_nome.get_rect(center=(centro, y)))
            tela.blit(texto_cargo, texto_cargo.get_rect(center=(centro, y + 26)))

        rodape = self.fonte_cargo.render("Introdução à Programação 2026.2  -  CIn / UFPE", False, (214, 170, 80))
        tela.blit(rodape, rodape.get_rect(center=(centro, painel.bottom - 48)))

        pulso = int(40 * math.sin(tempo * 3))
        aviso = self.fonte_rodape.render("ESC: voltar", False, (170 + pulso, 165 + pulso, 185 + pulso // 2))
        tela.blit(aviso, aviso.get_rect(center=(centro, painel.bottom - 20)))
