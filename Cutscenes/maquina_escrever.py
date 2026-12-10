import pygame


class MaquinaDeEscrever:

    def __init__(self, letras_por_segundo=50):
        self.letras_por_segundo = letras_por_segundo
        self.chave = None
        self.inicio = 0

    def revelar(self, chave, linhas):
        agora = pygame.time.get_ticks()

        if chave != self.chave:
            self.chave = chave
            self.inicio = agora

        restantes = int((agora - self.inicio) / 1000 * self.letras_por_segundo)

        visiveis = []
        for linha in linhas:
            if restantes <= 0:
                break
            visiveis.append(linha[:restantes])
            restantes -= len(linha)

        return visiveis

    def terminar(self):
        self.inicio = pygame.time.get_ticks() - 1000000

    def terminou(self, linhas):
        total = 0
        for linha in linhas:
            total += len(linha)

        restantes = int((pygame.time.get_ticks() - self.inicio) / 1000 * self.letras_por_segundo)
        return restantes >= total
