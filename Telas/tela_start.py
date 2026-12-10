import math
import pygame
from Telas.cenario_noturno import CenarioNoturno, carregar_fonte, misturar


class TelaStart:
    def __init__(self):
        self.fonte_titulo = carregar_fonte("CinzelDecorative-Bold.ttf", 66)
        self.fonte_texto = carregar_fonte("Cinzel.ttf", 30)
        self.fonte_subtitulo = carregar_fonte("Cinzel.ttf", 19)
        self.fonte_rodape = carregar_fonte("VT323-Regular.ttf", 21)

        self.opcoes = ["Jogar", "Tutorial", "Sair"]
        self.selecionada = 0

        self.fonte_dificuldade = carregar_fonte("Cinzel.ttf", 18)
        self.dificuldades = ["Fácil", "Normal", "Difícil"]
        self.indice_dificuldade = 1

        self.botoes = []
        for i in range(len(self.opcoes)):
            self.botoes.append(pygame.Rect(340, 268 + i * 54, 280, 46))

        self.cenario = CenarioNoturno()
        self.titulo = self.criar_titulo()
        self.subtitulo = self.criar_texto_espacado("ARCO BRASILEIRO", self.fonte_subtitulo, (215, 190, 150), 6)
        self.apresenta = self.criar_texto_espacado("EQUIPE 5 APRESENTA", self.fonte_subtitulo, (225, 215, 200), 8)
        self.painel = self.criar_painel()

        self.inicio = pygame.time.get_ticks()

    def criar_titulo(self):
        texto = "Night Watchers"
        base = self.fonte_titulo.render(texto, True, (255, 255, 255))
        largura, altura = base.get_size()

        dourado = pygame.Surface((largura, altura), pygame.SRCALPHA)
        for y in range(altura):
            if y < altura * 0.5:
                cor = misturar((255, 240, 185), (236, 186, 82), y / (altura * 0.5))
            else:
                cor = misturar((236, 186, 82), (150, 88, 32), (y - altura * 0.5) / (altura * 0.5))
            pygame.draw.line(dourado, cor, (0, y), (largura, y))
        dourado.blit(base, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

        contorno = self.fonte_titulo.render(texto, True, (14, 8, 16))
        brilho = self.fonte_titulo.render(texto, True, (210, 40, 55))

        margem = 30
        titulo = pygame.Surface((largura + margem * 2, altura + margem * 2), pygame.SRCALPHA)

        borrado = pygame.Surface(titulo.get_size(), pygame.SRCALPHA)
        borrado.blit(brilho, (margem, margem))
        for i in range(3):
            pequeno = pygame.transform.smoothscale(borrado, (borrado.get_width() // 6, borrado.get_height() // 6))
            borrado = pygame.transform.smoothscale(pequeno, titulo.get_size())
        titulo.blit(borrado, (0, 0))
        titulo.blit(borrado, (0, 0))

        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx * dx + dy * dy <= 9:
                    titulo.blit(contorno, (margem + dx, margem + dy))

        titulo.blit(dourado, (margem, margem))

        return titulo

    def criar_texto_espacado(self, texto, fonte, cor, espaco):
        letras = [fonte.render(letra, True, cor) for letra in texto]
        largura = sum(letra.get_width() for letra in letras) + espaco * (len(letras) - 1)
        altura = max(letra.get_height() for letra in letras)

        superficie = pygame.Surface((largura, altura), pygame.SRCALPHA)
        x = 0
        for letra in letras:
            superficie.blit(letra, (x, 0))
            x += letra.get_width() + espaco

        return superficie

    def criar_painel(self):
        painel = pygame.Surface((520, 300), pygame.SRCALPHA)

        for i in range(40):
            alfa = int(6 * i)
            if alfa > 170:
                alfa = 170
            retangulo = pygame.Rect(0, 0, 520 - i * 8, 300 - i * 5)
            retangulo.center = (260, 150)
            pygame.draw.ellipse(painel, (8, 6, 14, alfa), retangulo)

        return painel

    def dificuldade(self):
        return self.dificuldades[self.indice_dificuldade]

    def pular_abertura(self):
        self.inicio = pygame.time.get_ticks() - 10000

    def processar_evento(self, evento):
        if evento.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
            self.pular_abertura()

        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_UP, pygame.K_w):
                self.selecionada = (self.selecionada - 1) % len(self.opcoes)

            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionada = (self.selecionada + 1) % len(self.opcoes)

            elif evento.key in (pygame.K_LEFT, pygame.K_a):
                self.indice_dificuldade = (self.indice_dificuldade - 1) % len(self.dificuldades)

            elif evento.key in (pygame.K_RIGHT, pygame.K_d):
                self.indice_dificuldade = (self.indice_dificuldade + 1) % len(self.dificuldades)

            elif evento.key == pygame.K_RETURN:
                return self.opcoes[self.selecionada].lower()

            elif evento.key == pygame.K_ESCAPE:
                return "sair"

        elif evento.type == pygame.MOUSEMOTION:
            for i in range(len(self.botoes)):
                if self.botoes[i].collidepoint(evento.pos):
                    self.selecionada = i

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i in range(len(self.botoes)):
                if self.botoes[i].collidepoint(evento.pos):
                    return self.opcoes[i].lower()

        return ""

    def desenhar_losango(self, tela, centro, tamanho, cor):
        x, y = centro
        pygame.draw.polygon(tela, cor, [
            (x, y - tamanho), (x + tamanho, y), (x, y + tamanho), (x - tamanho, y)
        ])

    def desenhar(self, tela):
        largura, altura = tela.get_size()
        tempo = (pygame.time.get_ticks() - self.inicio) / 1000

        self.cenario.desenhar(tela, tempo)

        tela.blit(self.painel, self.painel.get_rect(center=(largura // 2, 330)))

        flutuar = math.sin(tempo * 1.3) * 3
        tela.blit(self.titulo, self.titulo.get_rect(center=(largura // 2, 112 + flutuar)))

        tela.blit(self.subtitulo, self.subtitulo.get_rect(center=(largura // 2, 182)))
        pygame.draw.line(tela, (200, 160, 90), (largura // 2 - 170, 206), (largura // 2 - 16, 206), 1)
        pygame.draw.line(tela, (200, 160, 90), (largura // 2 + 16, 206), (largura // 2 + 170, 206), 1)
        self.desenhar_losango(tela, (largura // 2, 206), 5, (230, 190, 100))

        for i in range(len(self.opcoes)):
            centro = self.botoes[i].center

            if i == self.selecionada:
                cor = (245, 205, 110)
                texto = self.fonte_texto.render(self.opcoes[i].upper(), True, cor)
                brilho = self.fonte_texto.render(self.opcoes[i].upper(), True, (200, 60, 50))
                brilho.set_alpha(90)

                for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
                    tela.blit(brilho, brilho.get_rect(center=(centro[0] + dx, centro[1] + dy)))

                afastamento = texto.get_width() // 2 + 26 + math.sin(tempo * 5) * 4
                self.desenhar_losango(tela, (centro[0] - afastamento, centro[1]), 6, cor)
                self.desenhar_losango(tela, (centro[0] + afastamento, centro[1]), 6, cor)
            else:
                texto = self.fonte_texto.render(self.opcoes[i].upper(), True, (165, 160, 180))

            tela.blit(texto, texto.get_rect(center=centro))

        cores_dificuldade = {"Fácil": (130, 220, 150), "Normal": (245, 205, 110), "Difícil": (240, 95, 95)}
        cor_dificuldade = cores_dificuldade[self.dificuldade()]
        texto_dificuldade = self.fonte_dificuldade.render(
            "DIFICULDADE: " + self.dificuldade().upper(), True, cor_dificuldade
        )
        posicao = texto_dificuldade.get_rect(center=(largura // 2, 448))
        tela.blit(texto_dificuldade, posicao)
        for lado in (-1, 1):
            x = posicao.centerx + lado * (posicao.width // 2 + 18)
            pygame.draw.polygon(tela, cor_dificuldade, [
                (x + lado * 6, posicao.centery), (x - lado * 4, posicao.centery - 7), (x - lado * 4, posicao.centery + 7)
            ])

        faixa = pygame.Surface((largura, 34), pygame.SRCALPHA)
        faixa.fill((6, 5, 10, 170))
        tela.blit(faixa, (0, altura - 34))

        ajuda = self.fonte_rodape.render(
            "W/S: escolher    ENTER: confirmar    A/D: dificuldade", True, (190, 185, 200)
        )
        tela.blit(ajuda, (16, altura - 28))

        creditos = self.fonte_rodape.render("Equipe 5  -  CIn-UFPE  -  IP 2026.2", True, (150, 140, 165))
        tela.blit(creditos, creditos.get_rect(bottomright=(largura - 16, altura - 6)))

        if tempo < 2.6:
            cobertura = pygame.Surface((largura, altura))
            cobertura.fill((15, 18, 28))

            if tempo < 1.6:
                cobertura.set_alpha(255)
            else:
                cobertura.set_alpha(int(255 * (1 - (tempo - 1.6) / 1.0)))
            tela.blit(cobertura, (0, 0))

            if tempo < 1.6:
                if tempo < 0.6:
                    alfa = max(0, (tempo - 0.2) / 0.4)
                elif tempo < 1.2:
                    alfa = 1
                else:
                    alfa = (1.6 - tempo) / 0.4
                self.apresenta.set_alpha(int(255 * alfa))
                tela.blit(self.apresenta, self.apresenta.get_rect(center=(largura // 2, altura // 2)))
