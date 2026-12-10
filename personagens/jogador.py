import os
import random
import pygame


PASTA_SPRITES = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                             "assets", "imagens", "personagens", "levi", "parado")


PASTA_ANDANDO = os.path.join(os.path.dirname(PASTA_SPRITES), "andando")


DIRECOES = ("baixo", "cima", "esquerda", "direita",
            "baixo_esquerda", "baixo_direita", "cima_esquerda", "cima_direita")

PASTAS_DIRECAO = {
    "baixo": "sul", "cima": "norte", "direita": "leste", "esquerda": "oeste",
    "baixo_direita": "sudeste", "baixo_esquerda": "sudoeste",
    "cima_direita": "nordeste", "cima_esquerda": "noroeste",
}

TEMPO_QUADRO = 0.10

PASTA_CORRENDO = os.path.join(os.path.dirname(PASTA_SPRITES), "correndo")
TEMPO_QUADRO_CORRENDO = 0.07
MULTIPLICADOR_CORRIDA = 1.6
TEMPO_PARA_CORRER = 1.0
INTERVALO_DUPLO_CLIQUE = 0.3
TECLAS_MOVIMENTO = (pygame.K_w, pygame.K_UP, pygame.K_s, pygame.K_DOWN,
                    pygame.K_a, pygame.K_LEFT, pygame.K_d, pygame.K_RIGHT)

class Jogador:
    def __init__(self, x, y, sons = None):
        self.sons = sons
        self.tempo_passo = 0.0
        self.proximo_passo = 1

        self.posicao = pygame.Vector2(x, y)
        self.velocidade = 240
        self.tamanho = 32
        self.cor = (70, 160, 240)

        self.direcao = "baixo"
        self.sprites = {}
        for direcao in DIRECOES:
            caminho = os.path.join(PASTA_SPRITES, PASTAS_DIRECAO[direcao], "0.png")
            if os.path.exists(caminho):
                self.sprites[direcao] = pygame.image.load(caminho).convert_alpha()

        self.sprites_andando = {}
        for direcao in DIRECOES:
            quadros = []
            while True:
                caminho = os.path.join(PASTA_ANDANDO, PASTAS_DIRECAO[direcao], f"{len(quadros)}.png")
                if not os.path.exists(caminho):
                    break
                quadros.append(pygame.image.load(caminho).convert_alpha())
            if quadros:
                self.sprites_andando[direcao] = quadros

        self.andando = False
        self.tempo_andando = 0.0

        self.sprites_correndo = {}
        for direcao in DIRECOES:
            quadros = []
            while True:
                caminho = os.path.join(PASTA_CORRENDO, PASTAS_DIRECAO[direcao], f"{len(quadros)}.png")
                if not os.path.exists(caminho):
                    break
                quadros.append(pygame.image.load(caminho).convert_alpha())
            if quadros:
                self.sprites_correndo[direcao] = quadros

        self.correndo = False
        self.relogio_interno = 0.0
        self.ultimo_toque = {}
        self.teclas_anteriores = set()

        self.poeira = []
        self.tempo_poeira = 0.0

        self.sombra = pygame.Surface((30, 10), pygame.SRCALPHA)
        pygame.draw.ellipse(self.sombra, (0, 0, 0, 70), self.sombra.get_rect())

    def atualizar(self, teclas, dt, obstaculos):
        self.posicao_anterior = self.posicao.copy()

        movimento = pygame.Vector2(0, 0)

        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            movimento.y -= 1

        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            movimento.y += 1

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            movimento.x -= 1

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            movimento.x += 1

        vertical = "cima" if movimento.y < 0 else "baixo" if movimento.y > 0 else ""
        horizontal = "esquerda" if movimento.x < 0 else "direita" if movimento.x > 0 else ""

        if vertical and horizontal and f"{vertical}_{horizontal}" in self.sprites:
            self.direcao = f"{vertical}_{horizontal}"
        elif horizontal:
            self.direcao = horizontal
        elif vertical:
            self.direcao = vertical

        self.andando = movimento.length_squared() > 0
        if self.andando:
            self.tempo_andando += dt
        else:
            self.tempo_andando = 0.0

        self.relogio_interno += dt
        teclas_apertadas = {tecla for tecla in TECLAS_MOVIMENTO if teclas[tecla]}

        for tecla in teclas_apertadas - self.teclas_anteriores:
            if self.relogio_interno - self.ultimo_toque.get(tecla, -10) <= INTERVALO_DUPLO_CLIQUE:
                self.correndo = True
            self.ultimo_toque[tecla] = self.relogio_interno

        if not self.andando:
            self.correndo = False
        elif self.tempo_andando >= TEMPO_PARA_CORRER:
            self.correndo = True

        self.teclas_anteriores = teclas_apertadas

        if movimento.length_squared() > 0:
            movimento = movimento.normalize()

        deslocamento = movimento * self.velocidade * dt
        if self.correndo:
            deslocamento *= MULTIPLICADOR_CORRIDA

        retangulo = pygame.Rect(
            round(self.posicao.x),
            round(self.posicao.y),
            self.tamanho,
            self.tamanho
        )

        self.posicao.x += deslocamento.x
        retangulo.x = round(self.posicao.x)

        for parede in obstaculos:
            if retangulo.colliderect(parede):
                if deslocamento.x > 0:
                    self.posicao.x = parede.left - self.tamanho
                elif deslocamento.x < 0:
                    self.posicao.x = parede.right

                retangulo.x = round(self.posicao.x)

        self.posicao.y += deslocamento.y
        retangulo.y = round(self.posicao.y)

        for parede in obstaculos:
            if retangulo.colliderect(parede):
                if deslocamento.y > 0:
                    self.posicao.y = parede.top - self.tamanho
                elif deslocamento.y < 0:
                    self.posicao.y = parede.bottom

                retangulo.y = round(self.posicao.y)

        self.atualizar_poeira(dt)

    def atualizar_poeira(self, dt):
        if self.correndo and self.andando:
            self.tempo_poeira -= dt
            if self.tempo_poeira <= 0:
                self.tempo_poeira = 0.04
                atras = {"direita": (-12, 0), "esquerda": (12, 0), "cima": (0, 8), "baixo": (0, -4)}
                dx = sum(atras[parte][0] for parte in self.direcao.split("_"))
                dy = sum(atras[parte][1] for parte in self.direcao.split("_"))
                self.poeira.append({
                    "posicao": self.posicao + pygame.Vector2(16 + dx + random.uniform(-6, 6), 30 + dy + random.uniform(-4, 3)),
                    "velocidade": pygame.Vector2(dx * 1.5 + random.uniform(-18, 18), random.uniform(-34, -6)),
                    "vida": 0.5,
                })

        for nuvem in self.poeira:
            nuvem["vida"] -= dt
            nuvem["posicao"] += nuvem["velocidade"] * dt
        self.poeira = [nuvem for nuvem in self.poeira if nuvem["vida"] > 0]

    def atualizar_passos(self, dt):
        if self.sons is None:
            return

        self.tempo_passo = max(self.tempo_passo - dt, 0)

        if self.andando and self.posicao != self.posicao_anterior:
            if self.tempo_passo <= 0:

                if self.proximo_passo == 1:
                    self.sons.tocar("passos_1")
                    self.proximo_passo = 2
                else:
                    self.sons.tocar("passos_2")
                    self.proximo_passo = 1

                if self.correndo:
                    self.tempo_passo = 0.28
                else:
                    self.tempo_passo = 0.4

    def limitar_na_tela(self, largura, altura):
        self.posicao.x = max(0, min(self.posicao.x, largura - self.tamanho)
        )

        self.posicao.y = max(0, min(self.posicao.y, altura - self.tamanho)
        )


    def desenhar(self, tela):
        retangulo = pygame.Rect(
            round(self.posicao.x),
            round(self.posicao.y),
            self.tamanho,
            self.tamanho
        )

        imagem = self.sprites.get(self.direcao)
        deslocamento_y = 0

        if self.andando:
            quadros = self.sprites_andando.get(self.direcao)
            numero_quadro = int(self.tempo_andando / TEMPO_QUADRO)

            if self.correndo and self.direcao in self.sprites_correndo:
                quadros = self.sprites_correndo[self.direcao]
                numero_quadro = int(self.tempo_andando / TEMPO_QUADRO_CORRENDO)

            if quadros:
                imagem = quadros[numero_quadro % len(quadros)]
            else:
                deslocamento_y = (0, -1, -2, -1)[numero_quadro % 4]

        for nuvem in self.poeira:
            tamanho = 3 * (1 + int((0.5 - nuvem["vida"]) * 6))
            pixel = pygame.Surface((tamanho, tamanho), pygame.SRCALPHA)
            pixel.fill((240, 234, 218, int(220 * nuvem["vida"] / 0.5)))
            tela.blit(pixel, pixel.get_rect(center=(round(nuvem["posicao"].x), round(nuvem["posicao"].y))))

        if imagem:
            tela.blit(self.sombra, self.sombra.get_rect(center=(retangulo.centerx, retangulo.bottom - 2)))

            destino = imagem.get_rect(midbottom=retangulo.midbottom)
            destino.y += deslocamento_y
            tela.blit(imagem, destino)
        else:
            pygame.draw.rect(tela, self.cor, retangulo)
