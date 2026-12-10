import math
import os
import random
import pygame
from mapa import carregar_fundo
from Cutscenes.maquina_escrever import MaquinaDeEscrever
from Telas.caixas import DOURADO, desenhar_caixa, fonte_pixel
from Cutscenes.caixa_dialogo import (
    PASTA_PERSONAGENS, carregar_imagem, carregar_retratos, desenhar_nome, desenhar_retrato,
    desenhar_seta, escrever_linhas, quebrar_linhas
)

class CutsceneGrad05:
    def __init__(self):
        # texto
        self.quadros = [
                "Levi se aproxima da Grad05.",

    "Estudantes e monitores estão assustados. "
    "O professor permanece desacordado.",

    "LVN, AC e MJ estão entre os presentes.",

    "Uma figura de trajes imperiais segura um enorme martelo. "
    "É o Flagelo Fulgurante.",

    "O Flagelo está recuperando suas forças, "
    "mas sua regeneração ainda está incompleta.",

    "Flagelo Fulgurante: Que lastimável, "
    "ninguém corajoso o bastante para tentar me deter em vão?",

    "Os monitores imploram ao Flagelo que poupe o professor, "
    "mas ele ignora os pedidos.",

    "Flagelo Fulgurante: Pois bem... "
    "chegou a hora do cortejo fúnebre.",

    "Um disparo interrompe a cena. ",
    "O Flagelo volta sua atenção para Levi, ",
    "que está com a pistola apontada em sua direção."

    "O Flagelo toca a testa e percebe que foi ferido. "
    "Enfurecido, encara Levi.",

    "Flagelo Fulgurante: COMO OUSA ME FERIR SUA ANTA QUADRADA! "
    "VOCÊ ACHA QUE CONSEGUE ME MATAR COM ISSO!?",

    "Levi: Eu sei muito bem que armas de fogo não conseguem te matar, "
    "seu cretino. Saiba que fiz isso pra chamar a sua atenção.",

    "Levi revela que já enfrentou seres similares ao Flagelo "
    "em diferentes países.",

    "Levi: Mesmo depois de termos lutado em tantos "
    "estados brasileiros, eu ainda não sei o que "
    "realmente é você...",

    "Levi: Flagelo Fulgurante.",

    "Lutar dentro da Grad05 colocaria a vida dos estudantes, "
    "monitores e professor em perigo. Levi precisava afastar o Pivô daquela área.",

    "Levi: O que acha de lutarmos em um local afastado? "
    "Se você me derrotar, você pode continuar o seu "
    "showzinho quando voltar.",

    "O Flagelo acredita que pode derrotar Levi, mesmo "
    "que ele esteja debilitado, e depois retornar ao CIn para "
    "completar sua regeneração. ",

    "O Flagelo ergue seu martelo e desfere um golpe "
    "de força sobrenatural contra Levi.",

    "Levi é arremessado fisicamente da Grad05 "
    "em direção ao Marco Zero, no Recife.",

    "Flagelo Fulgurante: Assim que esse fedelho "
    "finalmente for exterminado, farei de vocês "
    "o meu lanchinho. ",

    "O Flagelo solta uma pequena risada e parte "
    "para o campo de batalha usando seu martelo. ",

    "O Flagelo deixou a Grad05, mas os estudantes "
    "e monitores continuam profundamente abalados.",

    "PV: Eu queria estar sonhando... "
    "mas isso está vívido até demais.",

    "MJ: Ele parecia uma figura divina, "
    "só que, ao mesmo tempo, assustadoramente diabólica.",

    "AH: Eu não quero morrer.",

    "SM: TODOS AQUI PRESENTES!",

    "SM: PRECISAMOS LEVAR O PROFESSOR E AS DEMAIS "
    "PESSOAS AFETADAS PRA FORA DAQUI, "
    "ELES PRECISAM DE NOSSA AJUDA.",

    "Os demais conseguem se recompor e retirar os estudantes "
    "e monitores, incluindo LVN e AC, em segurança. "
    "O professor também recebe assistência."
    
    ]

        self.indice = 0
        self.finalizada = False
        self.mostrando_sala = True

        self.fundo = carregar_fundo("grad05")

        self.fonte_intro = fonte_pixel(30)
        self.fonte = fonte_pixel(32)
        self.fonte_nome = fonte_pixel(30)
        self.fonte_avanco = fonte_pixel(22)

        self.retratos = carregar_retratos()
        self.maquina = MaquinaDeEscrever(55)

        self.cores_seta = {
            "LEVI": (150, 200, 255),
            "FLAGELO FULGURANTE": (255, 155, 115),
            "PV": (190, 160, 255),
            "AH": (255, 170, 200),
            "SM": (150, 230, 170),
            "MJ": (230, 150, 230),
        }

        pasta = os.path.join(PASTA_PERSONAGENS, "estudantes")
        self.elenco = [
            ("LVN", carregar_imagem(os.path.join(pasta, "lvn.png"), 2.2), (690, 338)),
            ("AC", carregar_imagem(os.path.join(pasta, "ac.png"), 2.2), (770, 338)),
            ("PV", carregar_imagem(os.path.join(pasta, "pv.png"), 2.2), (850, 338)),
            ("FLAGELO FULGURANTE", carregar_imagem(
                os.path.join(PASTA_PERSONAGENS, "flagelo", "humano", "parado", "0.png"), 1), (470, 366)),
            ("LEVI", carregar_imagem(
                os.path.join(PASTA_PERSONAGENS, "levi", "parado", "leste", "0.png"), 2), (150, 366)),
            ("PROFESSOR DO CIN", carregar_imagem(os.path.join(pasta, "professor_cin.png"), 2.7), (660, 376)),
            ("MJ", carregar_imagem(os.path.join(pasta, "mj.png"), 2.6), (735, 370)),
            ("AH", carregar_imagem(os.path.join(pasta, "ah.png"), 2.6), (820, 370)),
            ("SM", carregar_imagem(os.path.join(pasta, "sm.png"), 2.6), (905, 370)),
        ]

        flagelo = self.elenco[3][1]
        if flagelo:
            self.elenco[3] = ("FLAGELO FULGURANTE", pygame.transform.flip(flagelo, True, False), (470, 366))

        self.professor = carregar_imagem(os.path.join(pasta, "professor.png"), 2.4)
        if self.professor:
            self.professor = pygame.transform.rotate(self.professor, 90)

        self.apagados = {}
        for nome, imagem, posicao in self.elenco:
            if imagem:
                apagado = imagem.copy()
                apagado.fill((120, 115, 130), special_flags=pygame.BLEND_RGB_MULT)
                self.apagados[nome] = apagado

        self.saidas = {}
        for i, quadro in enumerate(self.quadros):
            if quadro.startswith("Levi é arremessado"):
                self.saidas["LEVI"] = i
            if quadro.startswith("O Flagelo deixou a Grad05"):
                self.saidas["FLAGELO FULGURANTE"] = i

        self.efeitos = {
            "Um disparo": "clarao",
            "O Flagelo ergue seu martelo": "tremor",
            "Levi é arremessado": "tremor",
        }

        self.efeito = None
        self.efeito_inicio = 0
        self.ultimo_indice = None

        self.camada = pygame.Surface((960, 540))
        self.escurecer = pygame.Surface((960, 540), pygame.SRCALPHA)
        self.escurecer.fill((6, 4, 14, 80))

    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:

                # Encerra a apresentação inicial da sala
                if self.mostrando_sala:
                    self.mostrando_sala = False

                # Avança os quadros narrativos
                elif self.indice < len(self.quadros) - 1:
                    self.indice += 1

                # Encerra a cutscene
                else:
                    self.finalizada = True 

    def desenhar_sala(self, tela):
        # Limpa a tela
        tela.fill((15, 15, 25))

        # Parede frontal da Grad05
        pygame.draw.rect(
            tela,
            (210, 212, 208),
            (0, 0, 960, 195)
        )

        # Porta do lado esquerdo
        pygame.draw.rect(
            tela,
            (205, 190, 160),
            (25, 15, 115, 175),
        )

        # Moldura da porta
        pygame.draw.rect(
            tela,
            (115, 110, 100),
            (25, 15, 115, 175),
            3
        )

        # Visor da porta
        pygame.draw.rect(
            tela,
            (135, 155, 165),
            (60, 45, 25, 90)
        )

        # Macaneta 
        pygame.draw.circle(
            tela,
            (110, 105, 95),
            (120, 115),
            5
        )

        # Piso do Grad05
        pygame.draw.rect(
            tela,
            (65, 65, 70),
            (0, 195, 960, 345)
        )

        # linhas de perspectiva do piso
        for x in range(0, 1200, 160):
            pygame.draw.line(
                tela,
                (80, 80, 85),
                (480, 195),
                (x, 540),
                1
            )

        # Divisões horizontais do piso
        for y in (280, 350, 430, 520):
            pygame.draw.line(
                tela,
                (85, 85, 90),
                (0, y),
                (960, y),
                1
            )

        # Primeiro quadro branco
        pygame.draw.rect(
            tela,
            (225, 235, 240),
            (160, 40, 215, 125),
        )

        pygame.draw.rect(
            tela,
            (155, 165, 175),
            (160, 40, 215, 125),
            3
        )

        # Televisão entre os dois quadros
        pygame.draw.rect(
            tela,
            (20, 23, 28),
            (390, 25, 235, 145),
        )

        # Moldura da TV
        pygame.draw.rect(
            tela,
            (85, 90, 95),
            (390, 25, 235, 145),
            3
        )

        # Segundo quadro branco
        pygame.draw.rect(
            tela,
            (225, 235, 240),
            (640, 40, 250, 125)
        )

        pygame.draw.rect(
            tela,
            (155, 165, 175),
            (640, 40, 250, 125),
            3
        )

        # Mesa do professor - Grad05

        # Tampo da mesa
        pygame.draw.rect(
            tela,
            (205, 180, 145),
            (740, 235, 155, 12),
            border_radius=3
        )

        # Sustentação esquerda
        pygame.draw.rect(
            tela,
            (155, 125, 95),
            (750, 247, 10, 32)
        )

        # Gabinete lateral da mesa
        pygame.draw.rect(
            tela,
            (190, 165, 130),
            (850, 247, 40, 32),
            border_radius=2
        )

        # Contorno do gabinete
        pygame.draw.rect(
            tela,
            (120, 95, 70),
            (850, 247, 40, 32),
            2,
            border_radius=2
        )

        # Monitor do professor (moldura, tela, base do monitor, teclado e mouse)
        pygame.draw.rect(
            tela,
            (25, 25, 30),
            (785, 202, 75, 32),
            border_radius=3
        )

        pygame.draw.rect(
            tela,
            (45, 60, 70),
            (790, 207, 65, 22)
        )

        pygame.draw.rect(
            tela,
            (55, 55, 60),
            (818, 231, 10, 7)
        )

        pygame.draw.rect(
            tela,
            (35, 35, 40),
            (760, 240, 48, 6),
            border_radius=2
        )

        for x in range(764, 804, 6):
            pygame.draw.line(
                tela,
                (100, 100, 105),
                (x, 242),
                (x + 3, 242)
            )
        pygame.draw.ellipse(
            tela,
            (40, 40, 45),
            (818, 240, 9, 7)
        )

        # Cadeira giratória (encosto, contorno, assento, haste, base)
        pygame.draw.rect(
            tela,
            (40, 42, 48),
            (695, 215, 34, 48),
            border_radius=12
        )

        pygame.draw.rect(
            tela,
            (105, 105, 115),
            (695, 215, 34, 48),
            border_radius=12
        )

        pygame.draw.ellipse(
            tela,
            (50, 50, 55),
            (687, 260, 50, 13)
        )

        pygame.draw.rect(
            tela,
            (90, 90, 95),
            (709, 271, 6, 20)
        )

        pygame.draw.line(
            tela,
            (75, 75, 80),
            (694, 291),
            (731, 291),
            4
        )

        # primeira fileira de computadores

        for x in(120, 300, 480):

            # Tampo da mesa
            pygame.draw.rect(
                tela,
                (205, 205, 205),
                (x, 248, 140, 10)
            )

            # Pés da mesa
            pygame.draw.rect(
                tela,
                (125, 125, 130),
                (x + 8, 258, 7, 22)
            )

            pygame.draw.rect(
                tela,
                (25, 25, 30),
                (x + 42, 215, 56, 30),
                border_radius=2
            )

            # Moldura do monitor
            pygame.draw.rect(
                tela,
                (25, 25, 30),
                (x + 42, 215, 56, 30),
                border_radius=2
            )

            # tela do monitor
            pygame.draw.rect(
                tela,
                (45, 55, 65),
                (x + 46, 219, 48, 22)
            )

            pygame.draw.rect(
                tela,
                (65, 65, 70),
                (x + 66, 245, 10, 3)
            )

        # Cadeiras dos estudantes
        for x in (120, 300, 480):

            pygame.draw.rect(
                tela,
                (38, 40, 45),
                (x + 50, 257, 40, 42),
                2,
                border_radius=2
            )

            pygame.draw.rect(
                tela,
                (95, 100, 105),
                (x + 50, 257, 40, 42),
                2,
                border_radius=8
            )

            pygame.draw.ellipse(
                tela,
                (48, 50, 55),
                (x + 45, 291, 50, 12)
            )


        # Aparelhos de ar-condicionado
        for x in (200, 690):
            # corpo do aparelho
            pygame.draw.rect(
                tela,
                (235, 238, 240),
                (x, 5, 145, 29),
                border_radius=5
           )

            # Contorno
            pygame.draw.rect(
                tela,
                (145, 150, 155),
                (x, 5, 145, 29),
                2,
                border_radius=5
           )

            # Saída de ar
            pygame.draw.line(
                tela,
                (110, 115, 120),
                (x + 12, 26),
                (x + 133, 26),
                2
            )

        # Segunda fileira de computadores - mais próxima sustentações, molduras, telas, bases dos monitores, teclados e encostos)

        for x in (100, 355, 610):
            # Mesa
            pygame.draw.rect(
                tela,
                (205, 205, 205),
                (x, 345, 175, 14),
                border_radius=2
            )

            # Sustentações
            pygame.draw.rect(
                tela,
                (125, 125, 130),
                (x + 12, 359, 9, 35)
            )

            pygame.draw.rect(
                tela,
                (125, 125, 130),
                (x + 154, 359, 9, 35)
            )

            # Molduras dos monitores
            pygame.draw.rect(
                tela,
                (25, 25, 30),
                (x + 48, 299, 78, 43),
                border_radius=3
            )

            # Tela
            pygame.draw.rect(
                tela,
                (45, 55, 65),
                (x + 53, 304, 68, 33)
            )

            # Base do monitor
            pygame.draw.rect(
                tela,
                (65, 65, 70),
                (x + 83, 342, 12, 4)
            )

            # Teclados 
            pygame.draw.rect(
                tela,
                (40, 40, 45),
                (x + 58, 348, 55, 6)
            )

            # Encosto da cadeira
            pygame.draw.rect(
                tela,
                (38, 40, 45),
                (x + 64, 378, 48, 47),
                border_radius=9
            )

        # terceira fileira de computadores - primeiro plano 
        for x in (50, 355, 660):

            # Tampo da mesa
            pygame.draw.rect(
                tela,
                (210, 210, 210),
                (x, 418, 240, 14),
                border_radius=2
            )

            # Sustentações 
            pygame.draw.rect(
                tela,
                (135, 135, 140),
                (x + 15, 432, 10, 45)
            )

            pygame.draw.rect(
                tela,
                (135, 135, 140),
                (x + 215, 432, 10, 45)
            )

            # Moldura do Monitor
            pygame.draw.rect(
                tela,
                (25, 25, 30),
                (x + 81, 360, 78, 45)
            )

            # Tela do monitor
            pygame.draw.rect(
                tela,
                (45, 55, 65),
                (x + 81, 360, 78, 45)
            )

            # Suporte do monitor
            pygame.draw.rect(
                tela,
                (65, 65, 70),
                (x + 116, 410, 10, 8)
            )

            # Teclado
            pygame.draw.rect(
                tela,
                (40, 40, 45),
                (x + 90, 422, 65, 6),
                border_radius=2
            )

            # Encosto da cadeira
            pygame.draw.rect(
                tela,
                (38, 40, 45),
                (x + 88, 448, 65, 48),
                border_radius=9
            )

            # Contorno da cadeira
            pygame.draw.rect(
                tela,
                (95, 100, 105), 
                (x + 88, 448, 65, 48),
                2,
                border_radius=9
            )

    def presente(self, nome):
        saida = self.saidas.get(nome)
        if saida is None or self.mostrando_sala:
            return True
        return self.indice < saida

    def desenhar_palco(self, falando):
        if self.fundo:
            self.camada.blit(self.fundo, (0, 0))
        else:
            self.desenhar_sala(self.camada)

        self.camada.blit(self.escurecer, (0, 0))

        agora = pygame.time.get_ticks()
        alguem_fala = any(nome == falando for nome, imagem, posicao in self.elenco)

        if self.professor and not (self.indice == len(self.quadros) - 1 and not self.mostrando_sala):
            caido = self.professor.get_rect(midbottom=(565, 372))
            pygame.draw.ellipse(self.camada, (10, 8, 14), caido.inflate(10, -caido.height + 14).move(0, caido.height // 2 - 4))
            self.camada.blit(self.professor, caido)

        for nome, imagem, posicao in self.elenco:
            if not imagem or not self.presente(nome):
                continue

            x, y = posicao
            sombra = pygame.Rect(0, 0, imagem.get_width() + 10, 14)
            sombra.center = (x, y - 2)
            pygame.draw.ellipse(self.camada, (10, 8, 14), sombra)

            if alguem_fala and nome != falando:
                imagem = self.apagados[nome]

            salto = 0
            if nome == falando:
                salto = int(abs(math.sin(agora / 220)) * 4)

            corpo = imagem.get_rect(midbottom=(x, y - salto))
            self.camada.blit(imagem, corpo)

            if nome == falando:
                desenhar_seta(self.camada, x, corpo.top - 22, self.cores_seta.get(nome, DOURADO))


    def falante(self):
        texto_atual = self.quadros[self.indice]
    
        nome = "NARRADOR"

        personagens = [
            "Levi",
            "Flagelo Fulgurante",
            "PV",
            "AH",
            "SM",
            "MJ"
        ]

        for personagem in personagens:
            if texto_atual.startswith(personagem + ":"):
                nome = personagem.upper()
                texto_atual = texto_atual[len(personagem) + 1:].strip()

        return nome, texto_atual

    def desenhar(self, tela):
        agora = pygame.time.get_ticks()

        if self.ultimo_indice != self.indice and not self.mostrando_sala:
            self.ultimo_indice = self.indice
            self.efeito = None
            for inicio, efeito in self.efeitos.items():
                if self.quadros[self.indice].startswith(inicio):
                    self.efeito = efeito
                    self.efeito_inicio = agora

        nome, texto_atual = self.falante()
        self.desenhar_palco(None if self.mostrando_sala else nome)

        dx, dy = 0, 0
        passado = agora - self.efeito_inicio
        if self.efeito == "tremor" and passado < 450:
            forca = int(10 * (1 - passado / 450))
            dx = random.randint(-forca, forca)
            dy = random.randint(-forca, forca)

        tela.fill((0, 0, 0))
        tela.blit(self.camada, (dx, dy))

        if self.efeito == "clarao" and passado < 400:
            clarao = pygame.Surface((960, 540), pygame.SRCALPHA)
            clarao.fill((255, 250, 235, int(230 * (1 - passado / 400))))
            tela.blit(clarao, (0, 0))

        # Apresentação inicial do grad05
        if self.mostrando_sala:
            placa = desenhar_caixa(tela, (180, 396, 600, 108))
            titulo = self.fonte_nome.render("GRAD 05  -  CIn / UFPE", False, DOURADO)
            tela.blit(titulo, titulo.get_rect(center=(placa.centerx, placa.top + 36)))

            if (agora // 500) % 2 == 0:
                aviso = self.fonte_intro.render(
                    "APERTE ESPAÇO PARA INICIAR A NARRATIVA", False, (235, 225, 205)
                )
                tela.blit(aviso, aviso.get_rect(center=(placa.centerx, placa.top + 72)))

            return

        cores_nomes = {
            "NARRADOR":(200, 200, 210),
            "LEVI":(150, 200, 255),
            "FLAGELO FULGURANTE":(255, 155, 115),
            "PV":(190, 160, 255),
            "AH":(255, 170, 200),
            "SM":(150, 230, 170),
            "MJ":(230, 150, 230)
        }

        cor_nome = cores_nomes.get(nome, (230, 200, 130))
        retrato = self.retratos.get(nome)

        if nome == "NARRADOR":
            caixa = desenhar_caixa(tela, (24, 384, 912, 144), (150, 140, 190))
            x_texto = caixa.x + 30
            cor_texto = (205, 200, 225)
        else:
            x = 24
            if retrato:
                desenhar_retrato(tela, (24, 384, 144, 144), retrato, cor_nome)
                x = 176
            caixa = desenhar_caixa(tela, (x, 384, 936 - x, 144), cor_nome)
            desenhar_nome(tela, caixa.x + 18, caixa.y - 24, nome, cor_nome, self.fonte_nome)
            x_texto = caixa.x + 28
            cor_texto = (250, 240, 220)

        linhas = quebrar_linhas(texto_atual, self.fonte, caixa.right - x_texto - 34)
        visiveis = self.maquina.revelar(self.indice, linhas)
        escrever_linhas(tela, visiveis, x_texto, caixa.y + 22, self.fonte, cor_texto, 28)

        if self.maquina.terminou(linhas):
            desenhar_seta(tela, caixa.right - 30, caixa.bottom - 30, cor_nome)

        # Avanço da cutscene
        texto_avanco = self.fonte_avanco.render("APERTE A TECLA ESPAÇO PARA PROSSEGUIR", False, (200, 195, 215))
        fundo_avanco = texto_avanco.get_rect(topright=(944, 12)).inflate(16, 6)
        faixa = pygame.Surface(fundo_avanco.size, pygame.SRCALPHA)
        faixa.fill((8, 6, 16, 170))
        tela.blit(faixa, fundo_avanco)
        tela.blit(texto_avanco, texto_avanco.get_rect(center=fundo_avanco.center))

if __name__ == "__main__":
    pygame.init()

    tela = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Cutscene - Grad05")

    relogio = pygame.time.Clock()
    cutscene = CutsceneGrad05()

    executando = True

    while executando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                executando = False
            else:
                cutscene.processar_evento(evento)

        if cutscene.finalizada:
            executando = False
        else:
            cutscene.desenhar(tela)

        pygame.display.flip()
        relogio.tick(60)

    pygame.quit()
