import math
import pygame
from Telas.cenario_noturno import CenarioNoturno, carregar_fonte
from Telas.caixas import DOURADO, desenhar_caixa, desenhar_comando, fonte_pixel, largura_comando

class TelaVitoria:
    def __init__(self): #iniciar e guarda no objeto 
        self.fonte_titulo = carregar_fonte("CinzelDecorative-Bold.ttf", 58)
        self.fonte_texto = fonte_pixel(32)

        self.fonte_opcoes = fonte_pixel(26)

        self.estatisticas = []

        self.cenario = CenarioNoturno()
        self.escurecer = pygame.Surface((960, 540), pygame.SRCALPHA)
        self.escurecer.fill((6, 4, 16, 110))

    def desenhar(self, tela):
        largura, altura = tela.get_size()
        tempo = pygame.time.get_ticks() / 1000

        # cores
        cor_titulo = (255, 215, 0)
        cor_texto = (235, 230, 215)
        cor_texto2 = (185, 178, 200)

        cor_fundo = (15, 18, 28)
        cor_detalhe = (196, 164, 96)

        self.cenario.desenhar(tela, tempo)
        tela.blit(self.escurecer, (0, 0))

        for k in range(18):
            x = (k * 97 + 40) % largura
            y = altura - ((tempo * (18 + k % 5 * 6) + k * 53) % (altura + 40))
            brilho = int(160 + 90 * math.sin(tempo * 3 + k))
            pygame.draw.rect(tela, (255, brilho, 90), (x + int(math.sin(tempo + k) * 8), y, 3, 3))

        #margem
        pygame.draw.rect(tela, cor_fundo, (0, 0, largura, altura), 14)
        pygame.draw.rect(tela, cor_detalhe, (20, 20, largura - 40, altura - 40), 2)

        altura_painel = 400 if self.estatisticas else 300
        painel = desenhar_caixa(tela, (330, 270 - altura_painel // 2, 600, altura_painel))
        centro = painel.centerx

        # título
        sombra = self.fonte_titulo.render("VOCÊ VENCEU!", True, (40, 24, 6))
        titulo = self.fonte_titulo.render("VOCÊ VENCEU!", True, cor_titulo)
        tela.blit(sombra, sombra.get_rect(center=(centro + 3, painel.y + 70)))
        tela.blit(titulo, titulo.get_rect(center=(centro, painel.y + 66)))

        # linha decorativa
        y_linha = painel.y + 112
        pygame.draw.line(tela, DOURADO, (centro - 200, y_linha), (centro - 14, y_linha), 2)
        pygame.draw.line(tela, DOURADO, (centro + 14, y_linha), (centro + 200, y_linha), 2)
        pygame.draw.polygon(tela, DOURADO, [(centro, y_linha - 7), (centro + 7, y_linha), (centro, y_linha + 7), (centro - 7, y_linha)])

        # textos
        mensagem = self.fonte_texto.render("Você concluiu sua missão!", False, cor_texto)
        tela.blit(mensagem, mensagem.get_rect(center=(centro, painel.y + 144)))

        for i, (nome, valor) in enumerate(self.estatisticas):
            coluna, linha = i % 2, i // 2
            x = centro - 250 + coluna * 270
            y = painel.y + 178 + linha * 32
            texto_nome = self.fonte_opcoes.render(f"{nome}:", False, cor_texto2)
            texto_valor = self.fonte_opcoes.render(str(valor), False, cor_titulo)
            tela.blit(texto_nome, (x, y))
            tela.blit(texto_valor, (x + texto_nome.get_width() + 10, y))

        opcoes = [("R", "Jogar novamente"), ("C", "Créditos"), ("ESC", "Sair")]
        espaco = 26
        total = sum(largura_comando(tecla, texto, self.fonte_opcoes) for tecla, texto in opcoes) + espaco * (len(opcoes) - 1)
        x = centro - total // 2
        for tecla, texto in opcoes:
            desenhar_comando(tela, x, painel.bottom - 66, tecla, texto, self.fonte_opcoes)
            x += largura_comando(tecla, texto, self.fonte_opcoes) + espaco

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN: #caso o evento seja uma tecla pressionada
            if evento.key == pygame.K_r: #caso o evento seja a tecla r
                return "reiniciar"
            elif evento.key == pygame.K_ESCAPE:
                return "sair"
            elif evento.key == pygame.K_c:
                return "creditos"
        return ""
