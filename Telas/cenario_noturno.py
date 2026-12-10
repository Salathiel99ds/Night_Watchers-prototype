import math
import os
import random
import pygame


PASTA_ASSETS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"
)

HORIZONTE = 405


def carregar_fonte(nome, tamanho):
    caminho = os.path.join(PASTA_ASSETS, "fontes", nome)

    if os.path.exists(caminho):
        return pygame.font.Font(caminho, tamanho)

    return pygame.font.SysFont("Georgia", tamanho)


def carregar_sprite(partes, escala):
    caminho = os.path.join(PASTA_ASSETS, "imagens", *partes)

    if not os.path.exists(caminho):
        return None

    imagem = pygame.image.load(caminho)
    largura = imagem.get_width() * escala
    altura = imagem.get_height() * escala

    return pygame.transform.scale(imagem, (largura, altura))


def misturar(cor1, cor2, fator):
    return (
        int(cor1[0] + (cor2[0] - cor1[0]) * fator),
        int(cor1[1] + (cor2[1] - cor1[1]) * fator),
        int(cor1[2] + (cor2[2] - cor1[2]) * fator),
    )


class CenarioNoturno:
    def __init__(self, largura=960, altura=540, mostrar_levi=True):
        self.largura = largura
        self.altura = altura
        self.gerador = random.Random(12)

        self.ceu = self.criar_ceu()
        self.lua = self.criar_lua()
        self.nuvens = self.criar_nuvens()
        self.estrelas = self.criar_estrelas()

        self.luzes_aviao = []
        self.cidade_longe = self.criar_cidade_longe()

        self.janelas = []
        self.cidade_perto = self.criar_cidade_perto()

        self.rio = self.criar_rio()
        self.reflexos = pygame.Surface((largura, altura - HORIZONTE), pygame.SRCALPHA)

        self.cais = self.criar_cais()
        self.luz_poste = self.criar_brilho(90, (255, 200, 120), 70)

        self.levi = None
        if mostrar_levi:
            self.levi = carregar_sprite(("personagens", "levi", "parado", "norte", "0.png"), 2)

        self.brasas = []
        for i in range(28):
            self.brasas.append([
                self.gerador.uniform(40, largura),
                self.gerador.uniform(0, altura),
                self.gerador.uniform(12, 30),
                self.gerador.uniform(0, 6.28),
            ])

        self.morcegos = []
        for i in range(3):
            self.morcegos.append([
                self.gerador.uniform(60, 120),
                self.gerador.uniform(90, 230),
                self.gerador.uniform(0, 1000),
            ])

    def criar_ceu(self):
        ceu = pygame.Surface((self.largura, self.altura))

        for y in range(self.altura):
            if y < 250:
                cor = misturar((15, 18, 28), (34, 28, 58), y / 250)
            elif y < HORIZONTE:
                cor = misturar((34, 28, 58), (82, 44, 72), (y - 250) / (HORIZONTE - 250))
            else:
                cor = (82, 44, 72)

            pygame.draw.line(ceu, cor, (0, y), (self.largura, y))

        return ceu

    def criar_brilho(self, raio, cor, forca):
        brilho = pygame.Surface((raio * 2, raio * 2), pygame.SRCALPHA)

        for r in range(raio, 0, -2):
            alfa = int(forca * (1 - r / raio) ** 2)
            pygame.draw.circle(brilho, (*cor, alfa), (raio, raio), r)

        return brilho

    def criar_lua(self):
        lua = self.criar_brilho(140, (230, 220, 190), 90)
        centro = (140, 140)

        pygame.draw.circle(lua, (236, 230, 208), centro, 44)
        pygame.draw.circle(lua, (222, 214, 190), (128, 128), 9)
        pygame.draw.circle(lua, (222, 214, 190), (156, 150), 6)
        pygame.draw.circle(lua, (226, 219, 196), (140, 158), 5)
        pygame.draw.circle(lua, (226, 219, 196), (158, 126), 4)
        pygame.draw.circle(lua, (218, 210, 186), (122, 150), 3)

        return lua

    def criar_nuvens(self):
        nuvens = []

        for i in range(4):
            nuvem = pygame.Surface((260, 70), pygame.SRCALPHA)

            for j in range(7):
                x = self.gerador.randint(10, 170)
                y = self.gerador.randint(15, 35)
                largura = self.gerador.randint(60, 90)
                altura = self.gerador.randint(22, 34)
                pygame.draw.ellipse(nuvem, (70, 58, 96, 55), (x, y, largura, altura))

            nuvens.append([
                nuvem,
                self.gerador.uniform(0, self.largura),
                self.gerador.randint(60, 200),
                self.gerador.uniform(5, 12),
            ])

        return nuvens

    def criar_estrelas(self):
        estrelas = []

        while len(estrelas) < 110:
            x = self.gerador.randint(0, self.largura - 2)
            y = self.gerador.randint(0, 260)

            if x < 50 and y < 50:
                continue

            estrelas.append((x, y, self.gerador.uniform(0, 6.28)))

        return estrelas

    def criar_cidade_longe(self):
        cidade = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
        x = -10

        while x < self.largura:
            largura = self.gerador.randint(22, 58)
            altura = self.gerador.randint(60, 190)
            topo = HORIZONTE - altura

            pygame.draw.rect(cidade, (44, 36, 70), (x, topo, largura, altura))

            for y in range(topo + 8, HORIZONTE - 6, 12):
                for xj in range(x + 5, x + largura - 5, 9):
                    if self.gerador.random() < 0.12:
                        pygame.draw.rect(cidade, (150, 120, 110), (xj, y, 3, 4))

            if altura > 150:
                self.luzes_aviao.append((x + largura // 2, topo - 3))

            x += largura + self.gerador.randint(0, 12)

        return cidade

    def criar_cidade_perto(self):
        cidade = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
        cor = (20, 17, 34)
        x = 330

        while x < self.largura:
            if 560 <= x <= 640:
                self.desenhar_igreja(cidade, x, cor)
                x += 140
                continue

            largura = self.gerador.randint(48, 76)
            altura = self.gerador.randint(55, 100)
            topo = HORIZONTE - altura

            pygame.draw.rect(cidade, cor, (x, topo, largura, altura))
            pygame.draw.rect(cidade, cor, (x - 2, topo - 4, largura + 4, 6))

            if self.gerador.random() < 0.5:
                pygame.draw.polygon(cidade, cor, [
                    (x + 6, topo - 4),
                    (x + largura // 2, topo - 18),
                    (x + largura - 6, topo - 4),
                ])

            for y in range(topo + 12, HORIZONTE - 14, 22):
                for xj in range(x + 8, x + largura - 10, 16):
                    if self.gerador.random() < 0.45:
                        cor_janela = (245, 190, 105) if self.gerador.random() < 0.8 else (180, 210, 240)
                        pygame.draw.rect(cidade, cor_janela, (xj, y + 3, 7, 10))
                        pygame.draw.circle(cidade, cor_janela, (xj + 3, y + 3), 3)
                        self.janelas.append((xj + 3, cor_janela))

            x += largura + self.gerador.randint(0, 4)

        return cidade

    def desenhar_igreja(self, superficie, x, cor):
        pygame.draw.rect(superficie, cor, (x, HORIZONTE - 110, 120, 110))
        pygame.draw.polygon(superficie, cor, [
            (x, HORIZONTE - 110), (x + 60, HORIZONTE - 140), (x + 120, HORIZONTE - 110)
        ])

        for torre in (x - 6, x + 100):
            pygame.draw.rect(superficie, cor, (torre, HORIZONTE - 175, 26, 175))
            pygame.draw.polygon(superficie, cor, [
                (torre - 2, HORIZONTE - 175), (torre + 13, HORIZONTE - 205), (torre + 28, HORIZONTE - 175)
            ])
            pygame.draw.line(superficie, cor, (torre + 13, HORIZONTE - 205), (torre + 13, HORIZONTE - 222), 3)
            pygame.draw.line(superficie, cor, (torre + 7, HORIZONTE - 215), (torre + 19, HORIZONTE - 215), 3)
            pygame.draw.rect(superficie, (245, 190, 105), (torre + 9, HORIZONTE - 150, 8, 14))
            pygame.draw.circle(superficie, (245, 190, 105), (torre + 13, HORIZONTE - 150), 4)

        pygame.draw.circle(superficie, (245, 190, 105), (x + 60, HORIZONTE - 85), 9)
        pygame.draw.rect(superficie, (245, 190, 105), (x + 52, HORIZONTE - 40, 16, 40))
        self.janelas.append((x + 60, (245, 190, 105)))

    def criar_rio(self):
        rio = pygame.Surface((self.largura, self.altura - HORIZONTE))

        for y in range(self.altura - HORIZONTE):
            cor = misturar((30, 22, 44), (8, 8, 18), y / (self.altura - HORIZONTE))
            pygame.draw.line(rio, cor, (0, y), (self.largura, y))

        return rio

    def criar_cais(self):
        cais = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)

        pygame.draw.polygon(cais, (26, 22, 32), [
            (0, 425), (300, 425), (345, self.altura), (0, self.altura)
        ])
        pygame.draw.line(cais, (70, 60, 80), (0, 425), (300, 425), 3)

        for x in range(10, 300, 34):
            pygame.draw.line(cais, (60, 52, 70), (x, 425), (x + 4, self.altura), 1)

        for x in range(20, 290, 46):
            pygame.draw.rect(cais, (16, 14, 22), (x, 400, 5, 26))
        pygame.draw.line(cais, (16, 14, 22), (18, 404), (292, 404), 3)

        pygame.draw.rect(cais, (16, 14, 22), (276, 300, 6, 126))
        pygame.draw.rect(cais, (16, 14, 22), (268, 296, 22, 8))
        pygame.draw.rect(cais, (255, 214, 150), (271, 304, 16, 10))

        return cais

    def desenhar_reflexos(self, tela, tempo):
        self.reflexos.fill((0, 0, 0, 0))

        for x, cor in self.janelas:
            for k in range(8):
                balanco = math.sin(tempo * 2 + x * 0.13 + k * 0.9) * 4
                tamanho = 10 - k + math.sin(tempo * 3 + k + x) * 3
                alfa = 150 - k * 17
                y = 4 + k * 7

                pygame.draw.line(
                    self.reflexos,
                    (*cor, max(alfa, 0)),
                    (x - tamanho / 2 + balanco, y),
                    (x + tamanho / 2 + balanco, y),
                    2
                )

        tela.blit(self.reflexos, (0, HORIZONTE))

    def desenhar_morcego(self, tela, x, y, tempo):
        asa = 7 if int(tempo * 8) % 2 == 0 else -4

        pygame.draw.polygon(tela, (10, 8, 16), [
            (x - 12, y - asa), (x - 4, y - 1), (x, y + 3), (x + 4, y - 1), (x + 12, y - asa), (x, y - 2)
        ])

    def desenhar(self, tela, tempo):
        if not hasattr(self, "rascunho"):
            self.rascunho = pygame.Surface((self.largura, self.altura))
            self.pequeno = pygame.Surface((self.largura // 3, self.altura // 3))

        self.desenhar_cena(self.rascunho, tempo)
        pygame.transform.scale(self.rascunho, self.pequeno.get_size(), self.pequeno)
        pygame.transform.scale(self.pequeno, (self.largura, self.altura), tela)

    def desenhar_cena(self, tela, tempo):
        tela.blit(self.ceu, (0, 0))

        for x, y, fase in self.estrelas:
            brilho = int(150 + 100 * math.sin(tempo * 1.7 + fase))
            tela.set_at((x, y), (brilho, brilho, min(255, brilho + 20)))

        tela.blit(self.lua, (735, -58))

        for nuvem in self.nuvens:
            imagem, x, y, velocidade = nuvem
            posicao = (x + tempo * velocidade) % (self.largura + 260) - 260
            tela.blit(imagem, (posicao, y))

        for x, y, inicio in self.morcegos:
            posicao = (inicio + tempo * x) % (self.largura + 200) - 100
            altura = y + math.sin(tempo * 2 + inicio) * 14
            self.desenhar_morcego(tela, posicao, altura, tempo + inicio)

        tela.blit(self.cidade_longe, (0, 0))

        if int(tempo * 1.2) % 2 == 0:
            for x, y in self.luzes_aviao:
                pygame.draw.circle(tela, (230, 50, 50), (x, y), 2)

        tela.blit(self.cidade_perto, (0, 0))
        tela.blit(self.rio, (0, HORIZONTE))
        self.desenhar_reflexos(tela, tempo)

        tela.blit(self.cais, (0, 0))

        tremor = 1 if math.sin(tempo * 13) > 0.92 else 0
        self.luz_poste.set_alpha(220 - tremor * 80)
        tela.blit(self.luz_poste, (279 - 90, 309 - 90))

        if self.levi:
            tela.blit(self.levi, self.levi.get_rect(midbottom=(180, 432)))

        for brasa in self.brasas:
            x, y, velocidade, fase = brasa
            y_atual = (y - tempo * velocidade) % self.altura
            x_atual = x + math.sin(tempo + fase) * 10
            alfa = int(120 + 100 * math.sin(tempo * 3 + fase))
            cor = (255, 170, 80) if fase > 3 else (230, 70, 60)

            ponto = pygame.Surface((4, 4), pygame.SRCALPHA)
            pygame.draw.circle(ponto, (*cor, max(alfa, 0)), (2, 2), 2)
            tela.blit(ponto, (x_atual, y_atual))
