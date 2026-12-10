import math
import os
import pygame


class EfeitosCombate:
    def carregar_efeito(self, nome):
        caminho = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "assets", "imagens", "efeitos", nome
        )

        if not os.path.exists(caminho):
            return None

        imagem = pygame.image.load(caminho)
        if pygame.display.get_surface() is not None:
            imagem = imagem.convert_alpha()

        return imagem

    def carregar_efeitos(self):
        self.espada = self.carregar_efeito("espada.png")
        if self.espada is None:
            self.espada = self.criar_espada()

        self.rastros = []
        while True:
            quadro = self.carregar_efeito(os.path.join("rastro", f"{len(self.rastros)}.png"))
            if quadro is None:
                break
            self.rastros.append(quadro)

    def criar_espada(self):
        pequena = pygame.Surface((22, 7), pygame.SRCALPHA)

        pygame.draw.rect(pequena, (120, 80, 40), (0, 2, 4, 3))
        pygame.draw.rect(pequena, (230, 180, 60), (4, 0, 2, 7))
        pygame.draw.rect(pequena, (200, 210, 225), (6, 2, 14, 3))
        pygame.draw.rect(pequena, (245, 250, 255), (6, 2, 14, 1))
        pygame.draw.rect(pequena, (120, 200, 255), (6, 4, 14, 1))
        pygame.draw.rect(pequena, (245, 250, 255), (20, 3, 2, 1))

        return pygame.transform.scale(pequena, (66, 21))

    def desenhar_espada(self, agora):
        duracao = max(self.mostrar_golpe_ate - self.inicio_golpe, 1)
        progresso = min(1, (agora - self.inicio_golpe) / duracao)

        base = self.direcao_inimigo()
        angulo_base = -base.as_polar()[1]
        angulo = angulo_base + self.lado_golpe * (70 - 140 * progresso)

        centro = self.centro_jogador()

        if self.rastros:
            quadro = self.rastros[min(int(progresso * len(self.rastros)), len(self.rastros) - 1)]
            if self.lado_golpe < 0:
                quadro = pygame.transform.flip(quadro, False, True)
            quadro = pygame.transform.rotate(quadro, angulo_base)
            self.tela.blit(quadro, quadro.get_rect(center=(round(centro.x), round(centro.y))))
        else:
            rastro = pygame.Surface((54, 54), pygame.SRCALPHA)
            inicio = angulo_base + self.lado_golpe * 70
            a1 = min(inicio, angulo)
            a2 = max(inicio, angulo)

            if a2 - a1 > 4:
                caixa = pygame.Rect(5, 5, 44, 44)
                pygame.draw.arc(rastro, (120, 200, 255, 120), caixa, math.radians(a1), math.radians(a2), 4)
                caixa = pygame.Rect(7, 7, 40, 40)
                pygame.draw.arc(rastro, (255, 255, 255, 220), caixa, math.radians(a1), math.radians(a2), 2)

            rastro = pygame.transform.scale(rastro, (108, 108))
            self.tela.blit(rastro, rastro.get_rect(center=(round(centro.x), round(centro.y))))

        espada = pygame.transform.rotate(self.espada, angulo)
        vetor = pygame.Vector2(1, 0).rotate(-angulo)
        meio = centro + vetor * (self.espada.get_width() / 2 + 6)
        self.tela.blit(espada, espada.get_rect(center=(round(meio.x), round(meio.y))))

    def desenhar_escudo(self, agora):
        base = self.direcao_inimigo()
        angulo_base = -base.as_polar()[1]
        angulo = angulo_base + 72 if base.x >= 0 else angulo_base - 72

        espada = self.espada.copy()
        perfeito = agora < getattr(self, "perfeito_ate", 0)

        if perfeito:
            espada.fill((150, 110, 0, 0), special_flags=pygame.BLEND_RGB_ADD)
        elif agora < self.bloqueio_ate:
            espada.fill((140, 140, 140, 0), special_flags=pygame.BLEND_RGB_ADD)
        elif getattr(self, "tempo_defendendo", 1) <= 0.2:
            espada.fill((90, 70, 0, 0), special_flags=pygame.BLEND_RGB_ADD)

        espada = pygame.transform.rotate(espada, angulo)
        lateral = pygame.Vector2(1, 0).rotate(-angulo)
        mao = self.centro_jogador() + base * 12 + pygame.Vector2(0, 6)
        centro = mao + lateral * (self.espada.get_width() / 2 - 10)
        self.tela.blit(espada, espada.get_rect(center=(round(centro.x), round(centro.y))))

        if perfeito or agora < self.bloqueio_ate:
            cor = (255, 220, 90) if perfeito else (220, 240, 255)
            impacto = mao + lateral * (self.espada.get_width() * 0.55) + base * 6
            for k in range(8 if perfeito else 5):
                raio = pygame.Vector2(1, 0).rotate(-angulo_base + 180 + (k - 3) * 22)
                inicio = impacto - raio * 6
                fim = impacto - raio * (16 if perfeito else 11)
                pygame.draw.line(self.tela, cor, inicio, fim, 2)
