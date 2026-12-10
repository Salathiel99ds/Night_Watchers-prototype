import random
import pygame
from personagens.jogador import Jogador
from efeitos_combate import EfeitosCombate
from Telas.cenario_noturno import carregar_fonte
from Telas.caixas import (
    DOURADO, desenhar_barra_vida, desenhar_caixa, desenhar_comando, fonte_pixel, largura_comando
)
from Cutscenes.caixa_dialogo import quebrar_linhas


class TelaTutorial(EfeitosCombate):
    def __init__(self):
        self.fonte_titulo = carregar_fonte("Cinzel.ttf", 34)
        self.fonte_texto = fonte_pixel(30)
        self.fonte_pequena = fonte_pixel(24)

        self.carregar_efeitos()

        self.arena = self.criar_arena()

        self.obstaculos = [
            pygame.Rect(0, 0, 960, 90),
            pygame.Rect(0, 450, 960, 90)
        ]

        self.reiniciar()

    def reiniciar(self):
        self.etapa = 0
        self.jogador = Jogador(200, 254)
        self.vida_levi = 100
        self.defendendo = False
        self.recarga_sign = 0
        self.mostrar_golpe_ate = 0
        self.angulo_golpe = 0
        self.levi_atingido_ate = 0
        self.inicio_golpe = 0
        self.lado_golpe = 1
        self.inicio_defesa = 0
        self.bloqueio_ate = 0

        # stickman
        self.inimigo = pygame.Vector2(700, 240)
        self.vida_inimigo = 100
        self.estado_inimigo = "andando"
        self.tempo_inimigo = 1.5
        self.inimigo_atingido_ate = 0

        self.acertos = 0
        self.bloqueios = 0
        self.aviso = ""
        self.mostrar_aviso_ate = 0

        # quick time event do barricades
        self.qte_ativo = False
        self.qte_cliques = 0
        self.qte_tempo = 0
        self.qte_meta = 8
        self.qte_limite = 3

        # sequência de golpes do barricades
        self.combo_restante = 0
        self.combo_tempo = 0

    def processar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return ""

        if evento.key == pygame.K_ESCAPE:
            return "voltar"

        if self.combo_restante > 0:
            return ""

        if self.qte_ativo:
            if evento.key == pygame.K_SPACE:
                self.qte_cliques += 1
            return ""

        if self.etapa == 0 and evento.key == pygame.K_RETURN:
            self.etapa = 1

        elif self.etapa == 4 and evento.key == pygame.K_RETURN:
            return "concluido"

        elif evento.key == pygame.K_j and self.etapa in (1, 2, 3):
            self.usar_sign()

        elif evento.key == pygame.K_l and self.etapa == 3:
            self.usar_barricades()

        return ""

    def atualizar(self, teclas, dt):
        if self.etapa in (0, 4):
            return

        if self.qte_ativo:
            self.qte_tempo -= dt

            if self.qte_cliques >= self.qte_meta:
                self.qte_ativo = False
                self.combo_restante = 6
                self.combo_tempo = 0

            elif self.qte_tempo <= 0:
                self.qte_ativo = False
                self.mostrar_aviso("Falhou! Aperte L para tentar de novo.")
            return

        if self.combo_restante > 0:
            self.atualizar_combo(dt)
            return

        self.recarga_sign = max(self.recarga_sign - dt, 0)
        quer_defender = teclas[pygame.K_k]
        if quer_defender and not self.defendendo:
            self.inicio_defesa = pygame.time.get_ticks()
        self.defendendo = quer_defender

        if self.defendendo:
            self.jogador.velocidade = 120
        else:
            self.jogador.velocidade = 240

        self.jogador.atualizar(teclas, dt, self.obstaculos)
        self.jogador.limitar_na_tela(960, 540)

        if self.etapa >= 2:
            self.atualizar_inimigo(dt)

    def atualizar_combo(self, dt):
        self.combo_tempo -= dt
        if self.combo_tempo > 0:
            return

        self.vida_inimigo -= -(-self.vida_inimigo // self.combo_restante)
        self.combo_restante -= 1
        self.combo_tempo = 0.12

        if self.combo_restante % 2 == 0:
            self.angulo_golpe = 30
        else:
            self.angulo_golpe = -30

        self.inicio_golpe = pygame.time.get_ticks()
        self.lado_golpe = -self.lado_golpe
        self.mostrar_golpe_ate = self.inicio_golpe + 100
        self.inimigo_atingido_ate = pygame.time.get_ticks() + 100

        if self.combo_restante == 0:
            self.etapa = 4

    def atualizar_inimigo(self, dt):
        alvo = self.centro_jogador()
        centro = self.centro_inimigo()
        distancia = alvo.distance_to(centro)

        if self.estado_inimigo == "andando":
            if distancia > 50:
                direcao = (alvo - centro).normalize()
                self.inimigo += direcao * 110 * dt
                self.inimigo.y = max(90, min(self.inimigo.y, 450 - 60))

            self.tempo_inimigo -= dt

            if self.tempo_inimigo <= 0 and distancia <= 90:
                self.estado_inimigo = "preparando"
                self.tempo_inimigo = 0.6

        elif self.estado_inimigo == "preparando":
            self.tempo_inimigo -= dt

            if self.tempo_inimigo <= 0:
                self.golpe_inimigo(distancia)
                self.estado_inimigo = "andando"
                self.tempo_inimigo = 1.5

    def golpe_inimigo(self, distancia):
        if distancia > 80:
            return

        if self.defendendo:
            self.mostrar_aviso("Bloqueado!")
            self.bloqueio_ate = pygame.time.get_ticks() + 150

            if self.etapa == 2:
                self.bloqueios += 1
                if self.bloqueios >= 2:
                    self.etapa = 3
                    self.vida_levi = 10
                    self.vida_inimigo = 25
        else:
            self.vida_levi = max(self.vida_levi - 15, 10)
            self.levi_atingido_ate = pygame.time.get_ticks() + 150

    def usar_sign(self):
        if self.recarga_sign > 0 or self.defendendo:
            return

        self.recarga_sign = 0.4
        self.angulo_golpe = 0
        self.lado_golpe = -self.lado_golpe
        self.inicio_golpe = pygame.time.get_ticks()
        self.mostrar_golpe_ate = self.inicio_golpe + 180

        if self.centro_jogador().distance_to(self.centro_inimigo()) <= 70:
            if self.etapa == 3:
                self.vida_inimigo = max(self.vida_inimigo -8, 1)
            else:
                self.vida_inimigo = max(self.vida_inimigo - 8, 40)

            self.inimigo_atingido_ate = pygame.time.get_ticks() + 150

            if self.etapa == 1:
                self.acertos += 1
                if self.acertos >= 3:
                    self.etapa = 2

    def usar_barricades(self):
        if not (0 < self.vida_levi <= 10):
            self.mostrar_aviso("Barricades indisponível: Levi precisa estar com 10 HP de vida ou menos.")
            return

        if not (0 < self.vida_inimigo <= 25):
            self.mostrar_aviso(
                "O inimigo precisa estar com 25 HP ou menos"
            )
            return

        self.qte_ativo = True
        self.qte_cliques = 0
        self.qte_tempo = self.qte_limite

    def mostrar_aviso(self, texto):
        self.aviso = texto
        self.mostrar_aviso_ate = pygame.time.get_ticks() + 2000

    def centro_jogador(self):
        return self.jogador.posicao + pygame.Vector2(16, 16)

    def centro_inimigo(self):
        return self.inimigo + pygame.Vector2(15, 30)

    def direcao_inimigo(self):
        direcao = self.centro_inimigo() - self.centro_jogador()
        if direcao.length_squared() == 0:
            return pygame.Vector2(1, 0)
        return direcao.normalize()

    def criar_arena(self):
        pequena = pygame.Surface((320, 180))
        sorteio = random.Random(5)

        pequena.fill((185, 180, 169))
        for y in range(30, 150, 8):
            deslocamento = 8 if (y // 8) % 2 else 0
            pygame.draw.line(pequena, (170, 165, 154), (0, y), (319, y))
            for x in range(deslocamento, 320, 16):
                pygame.draw.line(pequena, (170, 165, 154), (x, y), (x, y + 7))
        for _ in range(260):
            x = sorteio.randrange(320)
            y = sorteio.randrange(30, 150)
            pequena.set_at((x, y), (176, 171, 160) if sorteio.random() < 0.5 else (194, 189, 178))

        pygame.draw.rect(pequena, (225, 222, 212), (20, 36, 280, 108), 1)
        pygame.draw.line(pequena, (225, 222, 212), (160, 36), (160, 143))
        pygame.draw.circle(pequena, (225, 222, 212), (160, 90), 18, 1)
        pygame.draw.circle(pequena, (210, 150, 70), (238, 90), 14, 1)
        pygame.draw.circle(pequena, (150, 190, 230), (72, 90), 10, 1)
        for x in range(24, 300, 6):
            pequena.set_at((x, 146), (160, 155, 145))

        pequena.fill((95, 95, 95), (0, 0, 320, 30))
        for y in range(5, 26, 6):
            pygame.draw.line(pequena, (78, 78, 82), (1, y), (319, y))
            deslocamento = 7 if (y // 6) % 2 else 0
            for x in range(deslocamento + 7, 320, 14):
                pygame.draw.line(pequena, (78, 78, 82), (x, y - 5), (x, y - 1))
        pygame.draw.rect(pequena, (130, 130, 136), (0, 26, 320, 4))
        pygame.draw.line(pequena, (60, 60, 66), (0, 29), (319, 29))

        for x in (40, 96, 224, 280):
            pygame.draw.rect(pequena, (60, 60, 66), (x - 3, 10, 7, 4))
            pygame.draw.rect(pequena, (255, 220, 140), (x - 2, 14, 5, 2))

        pequena.fill((44, 78, 52), (0, 150, 320, 30))
        pygame.draw.line(pequena, (72, 116, 70), (0, 150), (319, 150))
        for _ in range(240):
            x = sorteio.randrange(320)
            y = sorteio.randrange(151, 180)
            pequena.set_at((x, y), (32, 60, 40) if sorteio.random() < 0.6 else (84, 130, 76))
        for x in range(10, 320, 52):
            pygame.draw.circle(pequena, (36, 70, 46), (x, 162), 9)
            pygame.draw.circle(pequena, (58, 100, 62), (x - 2, 159), 4)

        arena = pygame.transform.scale(pequena, (960, 540))

        luz = pygame.Surface((240, 120), pygame.SRCALPHA)
        for raio in range(120, 0, -12):
            pygame.draw.ellipse(luz, (255, 230, 170, 4), (120 - raio, 60 - raio // 2, raio * 2, raio))
        for x in (120, 288, 672, 840):
            arena.blit(luz, luz.get_rect(center=(x, 140)))

        return arena

    def desenhar(self, tela):
        agora = pygame.time.get_ticks()
        self.tela = tela

        # arena
        tela.blit(self.arena, (0, 0))

        sombra = pygame.Surface((40, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(sombra, (0, 0, 0, 70), (0, 0, 40, 12))

        if self.vida_inimigo > 0:
            tela.blit(sombra, sombra.get_rect(center=(round(self.inimigo.x) + 15, round(self.inimigo.y) + 60)))
            self.desenhar_stickman(tela, agora)

        if self.defendendo:
            self.desenhar_escudo(agora)

        if agora < self.levi_atingido_ate:
            self.jogador.desenhar(tela)
            vermelho = pygame.Surface((40, 54), pygame.SRCALPHA)
            vermelho.fill((255, 60, 60, 90))
            tela.blit(vermelho, vermelho.get_rect(center=self.centro_jogador()))
        else:
            self.jogador.desenhar(tela)

        if agora < self.mostrar_golpe_ate:
            self.desenhar_espada(agora)

        desenhar_barra_vida(tela, 16, 10, "Levi", self.vida_levi,
                            (255, 215, 0) if self.vida_levi <= 30 else (90, 190, 110), self.fonte_pequena)
        desenhar_barra_vida(tela, 668, 10, "Stickman", self.vida_inimigo, (220, 80, 80), self.fonte_pequena)

        if agora < self.mostrar_aviso_ate:
            aviso = self.fonte_pequena.render(self.aviso, False, (255, 215, 0))
            caixa = desenhar_caixa(tela, aviso.get_rect(center=(480, 112)).inflate(40, 20))
            tela.blit(aviso, aviso.get_rect(center=caixa.center))

        self.desenhar_instrucoes(tela)

        if self.etapa == 0:
            self.desenhar_caixa(tela, "TUTORIAL", [
                ("WASD", "Mova Levi com WASD ou as setas (toque duplo: correr)."),
                ("J", "Sign (ataque normal)"),
                ("K", "FTLL (defesa; na hora exata atordoa o chefe)"),
                ("L", "Barricades (sequência de golpes)"),
                ("SHIFT", "Esquiva (na luta contra o Flagelo)"),
                ("ENTER", "Pressione ENTER para começar")
            ])

        elif self.etapa == 4:
            self.desenhar_caixa(tela, "TUTORIAL CONCLUÍDO", [
                ("", "O stickman foi derrotado!"),
                ("", "Mas o Flagelo Fulgurante não irá poupá-lo."),
                ("", "Na segunda fase, Sign não o finaliza."),
                ("", "Apenas Barricades consegue o matar definitivamente."),
                ("ENTER", "Pressione ENTER para voltar ao menu..."),
                ("", "e saiba o que fazer na hora do combate.")
            ])

        if self.qte_ativo:
            self.desenhar_qte(tela)

    def desenhar_stickman(self, tela, agora):
        x = round(self.inimigo.x)
        y = round(self.inimigo.y)

        if agora < self.inimigo_atingido_ate:
            cor = (255, 255, 255)
        elif self.estado_inimigo == "preparando" and self.etapa >= 2:
            cor = (220, 65, 65)
        else:
            cor = (20, 20, 20)

        pequeno = pygame.Surface((12, 22), pygame.SRCALPHA)
        pygame.draw.circle(pequeno, cor, (6, 3), 3, 1)
        pygame.draw.line(pequeno, cor, (6, 7), (6, 14))
        pygame.draw.line(pequeno, cor, (6, 14), (2, 20))
        pygame.draw.line(pequeno, cor, (6, 14), (10, 20))

        if self.estado_inimigo == "preparando" and self.etapa >= 2:
            pygame.draw.line(pequeno, cor, (6, 9), (1, 3))
            pygame.draw.line(pequeno, cor, (6, 9), (11, 3))
        else:
            pygame.draw.line(pequeno, cor, (6, 9), (1, 12))
            pygame.draw.line(pequeno, cor, (6, 9), (11, 12))

        boneco = pygame.transform.scale(pequeno, (36, 66))
        tela.blit(boneco, (x - 3, y - 4))

    def desenhar_instrucoes(self, tela):
        if self.etapa == 1:
            titulo = "ATAQUE NORMAL (SIGN)"
            texto = f"Chegue perto do stickman e aperte J para atacar. Acertos: {self.acertos}/3"
            progresso = (self.acertos, 3)
        elif self.etapa == 2:
            titulo = "DEFESA (FTLL)"
            texto = f"Segure K quando o stickman ficar vermelho. Bloqueios: {self.bloqueios}/2"
            progresso = (self.bloqueios, 2)
        elif self.etapa == 3:
            titulo = "ATAQUE ESPECIAL (BARRICADES)"
            texto = "Com Levi em 10 de HP ou menos, e o seu adversário em até 25 de HP, aperte L e depois ESPAÇO repetidamente."
            progresso = None
        else:
            return

        painel = desenhar_caixa(tela, (60, 440, 840, 92))

        etiqueta = self.fonte_pequena.render(f"ETAPA {self.etapa}/3", False, (30, 24, 20))
        chip = etiqueta.get_rect(topleft=(painel.x + 22, painel.y + 12)).inflate(16, 4)
        pygame.draw.rect(tela, DOURADO, chip)
        tela.blit(etiqueta, etiqueta.get_rect(center=chip.center))

        linha1 = self.fonte_texto.render(titulo, False, (255, 215, 0))
        tela.blit(linha1, (chip.right + 16, chip.centery - linha1.get_height() // 2 - 1))

        for i, linha in enumerate(quebrar_linhas(texto, self.fonte_pequena, painel.width - 60)):
            linha2 = self.fonte_pequena.render(linha, False, (235, 230, 215))
            tela.blit(linha2, (painel.x + 22, painel.y + 42 + i * 22))

        if progresso:
            feitos, total = progresso
            for k in range(total):
                quadrado = pygame.Rect(painel.right - 30 - (total - k) * 26, painel.y + 16, 18, 18)
                pygame.draw.rect(tela, (8, 6, 14), quadrado.inflate(4, 4))
                pygame.draw.rect(tela, DOURADO if k < feitos else (50, 44, 66), quadrado)

    def desenhar_caixa(self, tela, titulo, linhas):
        altura = 110 + len(linhas) * 44
        painel = desenhar_caixa(tela, pygame.Rect(0, 0, 640, altura).move(160, 270 - altura // 2))

        texto_titulo = self.fonte_titulo.render(titulo, True, (255, 215, 0))
        tela.blit(texto_titulo, texto_titulo.get_rect(center=(480, painel.y + 42)))
        pygame.draw.line(tela, DOURADO, (painel.centerx - 150, painel.y + 70), (painel.centerx + 150, painel.y + 70), 2)

        maior = max(largura_comando(tecla or " ", descricao, self.fonte_pequena) for tecla, descricao in linhas)
        x = painel.centerx - maior // 2

        for i in range(len(linhas)):
            tecla, descricao = linhas[i]
            y = painel.y + 88 + i * 44
            if tecla:
                desenhar_comando(tela, x, y, tecla, descricao, self.fonte_pequena)
            else:
                texto = self.fonte_texto.render(descricao, False, (240, 232, 215))
                tela.blit(texto, texto.get_rect(center=(480, y + 15)))

    def desenhar_qte(self, tela):
        painel = desenhar_caixa(tela, (230, 160, 500, 210), (120, 190, 255))

        titulo = self.fonte_titulo.render("APERTE ESPAÇO!", True, (255, 215, 0))
        tela.blit(titulo, titulo.get_rect(center=(480, painel.y + 46)))

        progresso = min(self.qte_cliques / self.qte_meta, 1)
        barra = pygame.Rect(280, painel.y + 92, 400, 26)
        pygame.draw.rect(tela, (8, 6, 14), barra.inflate(6, 6))
        pygame.draw.rect(tela, (40, 34, 50), barra)
        pygame.draw.rect(tela, (70, 160, 240), (barra.x, barra.y, int(400 * progresso), 26))
        pygame.draw.rect(tela, (150, 210, 255), (barra.x, barra.y, int(400 * progresso), 5))
        for k in range(1, self.qte_meta):
            mx = barra.x + barra.width * k // self.qte_meta
            pygame.draw.line(tela, (8, 6, 14), (mx, barra.y), (mx, barra.bottom - 1), 2)

        texto = self.fonte_texto.render(
            f"{self.qte_cliques}/{self.qte_meta}   Tempo: {max(self.qte_tempo, 0):.1f}s", False, (240, 240, 240)
        )
        tela.blit(texto, texto.get_rect(center=(480, painel.y + 160)))
