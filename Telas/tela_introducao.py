import math
import pygame
from Cutscenes.maquina_escrever import MaquinaDeEscrever
from Telas.cenario_noturno import CenarioNoturno, carregar_fonte, carregar_sprite, misturar


class TelaIntroducao:
    def __init__(self):
        self.fonte_texto = carregar_fonte("Cinzel.ttf", 24)
        self.fonte_aviso = carregar_fonte("VT323-Regular.ttf", 22)

        self.cenario = CenarioNoturno()
        self.levi = carregar_sprite(("personagens", "levi", "parado", "norte", "0.png"), 3)
        self.cracha = carregar_sprite(("coletaveis", "cracha.png"), 5)
        self.flagelo = self.criar_silhueta_flagelo()

        self.fundo_escuro = pygame.Surface((960, 540))
        for y in range(540):
            cor = misturar((10, 8, 18), (40, 12, 24), y / 540)
            pygame.draw.line(self.fundo_escuro, cor, (0, y), (960, y))

        self.faixa = pygame.Surface((960, 150), pygame.SRCALPHA)
        for y in range(150):
            alfa = int(230 * min(1, y / 60))
            pygame.draw.line(self.faixa, (6, 5, 10, alfa), (0, y), (960, y))

        self.cin = self.criar_cin()

        self.falas = [
            ("recife", "Recife. Uma noite quente, como tantas outras."),
            ("pivos", "No universo de Night Watchers, onze Pivôs representam as grandes potências do mundo contemporâneo."),
            ("flagelo", "Um deles é o Flagelo Fulgurante, o Pivô brasileiro."),
            ("cin", "Naquela noite, Levi chega ao Centro de Informática da UFPE."),
            ("cracha", "Mas, para entrar, ele precisa encontrar o seu crachá."),
        ]

        self.maquina = MaquinaDeEscrever(40)
        self.reiniciar()

    def criar_silhueta_flagelo(self):
        imagem = carregar_sprite(("personagens", "flagelo", "humano", "parado", "0.png"), 1)

        if imagem is None:
            return None

        proporcao = 300 / imagem.get_height()
        imagem = pygame.transform.smoothscale(imagem, (int(imagem.get_width() * proporcao), 300))

        mascara = pygame.mask.from_surface(imagem)
        sombra = mascara.to_surface(setcolor=(12, 6, 12, 255), unsetcolor=(0, 0, 0, 0))
        contorno = mascara.to_surface(setcolor=(220, 40, 50, 255), unsetcolor=(0, 0, 0, 0))

        silhueta = pygame.Surface((imagem.get_width() + 40, 340), pygame.SRCALPHA)
        borrado = pygame.Surface(silhueta.get_size(), pygame.SRCALPHA)
        borrado.blit(contorno, (20, 20))
        for i in range(2):
            pequeno = pygame.transform.smoothscale(borrado, (borrado.get_width() // 5, borrado.get_height() // 5))
            borrado = pygame.transform.smoothscale(pequeno, silhueta.get_size())

        silhueta.blit(borrado, (0, 0))
        silhueta.blit(borrado, (0, 0))
        silhueta.blit(sombra, (20, 20))

        return silhueta

    def criar_cin(self):
        cin = pygame.Surface((960, 540), pygame.SRCALPHA)

        pygame.draw.rect(cin, (24, 22, 36), (120, 170, 720, 230))
        pygame.draw.rect(cin, (34, 30, 48), (100, 160, 760, 14))

        for linha in range(4):
            for coluna in range(16):
                x = 140 + coluna * 43
                y = 190 + linha * 48
                if (linha * 7 + coluna * 3) % 5 < 2:
                    cor = (240, 200, 120)
                else:
                    cor = (40, 44, 64)
                pygame.draw.rect(cin, cor, (x, y, 30, 34))

        pygame.draw.rect(cin, (60, 70, 90), (430, 330, 100, 70))
        pygame.draw.rect(cin, (200, 225, 240), (436, 336, 88, 64))
        pygame.draw.rect(cin, (30, 30, 40), (0, 400, 960, 140))
        pygame.draw.line(cin, (70, 70, 85), (0, 400), (960, 400), 2)

        return cin

    def reiniciar(self):
        self.indice = 0
        self.finalizada = False
        self.inicio_fala = pygame.time.get_ticks()

    def linhas_atuais(self):
        palavras = self.falas[self.indice][1].split()
        linhas = []
        linha = ""

        for palavra in palavras:
            teste = palavra if linha == "" else linha + " " + palavra
            if self.fonte_texto.size(teste)[0] <= 820:
                linha = teste
            else:
                linhas.append(linha)
                linha = palavra

        if linha:
            linhas.append(linha)

        return linhas

    def avancar(self):
        linhas = self.linhas_atuais()

        if not self.maquina.terminou(linhas):
            self.maquina.terminar()
            return

        self.indice += 1
        self.inicio_fala = pygame.time.get_ticks()

        if self.indice >= len(self.falas):
            self.indice = len(self.falas) - 1
            self.finalizada = True

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_SPACE, pygame.K_RETURN):
                self.avancar()
            elif evento.key in (pygame.K_TAB, pygame.K_ESCAPE):
                self.finalizada = True

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            self.avancar()

    def desenhar_pivos(self, tela, tempo):
        tela.blit(self.fundo_escuro, (0, 0))

        for i in range(11):
            angulo = math.pi + math.pi * i / 10
            x = 480 + math.cos(angulo) * 300
            y = 330 + math.sin(angulo) * 220
            pulso = math.sin(tempo * 2 + i) * 0.5 + 0.5

            if i == 5:
                cor = (230, 50, 60)
                raio = 15
            else:
                cor = (240, 210, 150)
                raio = 9

            for r in range(raio * 3, raio, -3):
                alfa = int(70 * (1 - r / (raio * 3)) * (0.6 + pulso * 0.4))
                brilho = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
                pygame.draw.circle(brilho, (*cor, alfa), (r, r), r)
                tela.blit(brilho, (x - r, y - r))

            pygame.draw.circle(tela, cor, (int(x), int(y)), raio)

    def desenhar_flagelo(self, tela, tempo):
        tela.blit(self.fundo_escuro, (0, 0))

        if self.flagelo:
            subida = min(1, (pygame.time.get_ticks() - self.inicio_fala) / 1200)
            y = 410 + int((1 - subida) * 40)
            self.flagelo.set_alpha(int(255 * subida))
            tela.blit(self.flagelo, self.flagelo.get_rect(midbottom=(480, y)))

    def desenhar_cin(self, tela, tempo):
        tela.blit(self.cenario.ceu, (0, 0))
        tela.blit(self.cin, (0, 0))

        luz = pygame.Surface((300, 160), pygame.SRCALPHA)
        pygame.draw.ellipse(luz, (255, 220, 160, 40), luz.get_rect())
        tela.blit(luz, (330, 360))

        if self.levi:
            tela.blit(self.levi, self.levi.get_rect(midbottom=(480, 470)))

    def desenhar_cracha(self, tela, tempo):
        tela.blit(self.fundo_escuro, (0, 0))

        for r in range(120, 10, -6):
            alfa = int(60 * (1 - r / 120))
            brilho = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
            pygame.draw.circle(brilho, (255, 215, 120, alfa), (r, r), r)
            tela.blit(brilho, (480 - r, 250 - r))

        if self.cracha:
            flutuar = math.sin(tempo * 2.5) * 8
            imagem = pygame.transform.rotate(self.cracha, math.sin(tempo * 1.5) * 8)
            tela.blit(imagem, imagem.get_rect(center=(480, 250 + flutuar)))

    def desenhar(self, tela):
        largura, altura = tela.get_size()
        tempo = pygame.time.get_ticks() / 1000
        cena = self.falas[self.indice][0]

        if cena == "recife":
            self.cenario.desenhar(tela, tempo)
        elif cena == "pivos":
            self.desenhar_pivos(tela, tempo)
        elif cena == "flagelo":
            self.desenhar_flagelo(tela, tempo)
        elif cena == "cin":
            self.desenhar_cin(tela, tempo)
        else:
            self.desenhar_cracha(tela, tempo)

        tela.blit(self.faixa, (0, altura - 150))

        linhas = self.linhas_atuais()
        visiveis = self.maquina.revelar(self.indice, linhas)

        y = altura - 95 - (len(linhas) - 1) * 16
        for linha in visiveis:
            texto = self.fonte_texto.render(linha, True, (235, 225, 205))
            tela.blit(texto, texto.get_rect(center=(largura // 2, y)))
            y += 32

        aviso = self.fonte_aviso.render("ESPAÇO: continuar    TAB: pular", True, (140, 135, 155))
        tela.blit(aviso, aviso.get_rect(bottomright=(largura - 16, altura - 8)))

        for i in range(len(self.falas)):
            cor = (245, 205, 110) if i == self.indice else (80, 75, 95)
            pygame.draw.circle(tela, cor, (24 + i * 16, altura - 18), 4)

        passou = pygame.time.get_ticks() - self.inicio_fala
        if passou < 400:
            escuro = pygame.Surface((largura, altura))
            escuro.fill((0, 0, 0))
            escuro.set_alpha(int(255 * (1 - passou / 400)))
            tela.blit(escuro, (0, 0))
