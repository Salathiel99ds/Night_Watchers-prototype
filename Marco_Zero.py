import math
import pygame
from efeitos_combate import EfeitosCombate
from mapa import carregar_fundo
from Telas.caixas import desenhar_caixa, fonte_pixel
import os
from personagens.jogador import Jogador
from Cutscenes.Cut_scene_mz import CutSceneMarcoZero

DIFICULDADES = {
    "Fácil": {"dano": -5, "velocidade": -15, "toques": 6, "tempo_barricades": 4},
    "Normal": {"dano": 0, "velocidade": 0, "toques": 8, "tempo_barricades": 3},
    "Difícil": {"dano": 5, "velocidade": 20, "toques": 10, "tempo_barricades": 2.5},
}

class MarcoZero(EfeitosCombate):
    def __init__(self, tela, sons, dificuldade="Normal"):
        ajustes = DIFICULDADES.get(dificuldade, DIFICULDADES["Normal"])
        self.dificuldade = dificuldade
        self.ajuste_dano = ajustes["dano"]
        self.ajuste_velocidade = ajustes["velocidade"]
        self.tempo_limite_barricades = ajustes["tempo_barricades"]

        self.tela = tela
        self.sons = sons
        self.fonte = pygame.font.Font(None, 48)
        self.cutscene = CutSceneMarcoZero(self.tela)
        self.cutscene.iniciar_dialogo()
        self.monologo_iniciado = False

        # Levi
        self.jogador = Jogador(200, 350, self.sons)
        self.jogador.direcao = "direita"
        self.obstaculos = []

        # Flagelo Fulgurante
        self.flagelo = pygame.Rect(730, 350, 40, 40)
        self.cor_flagelo = (150, 30, 40)

        caminho_flagelo = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), 
             "assets", "imagens", "personagens",
             "flagelo","humano", "parado", "0.png"
        )

        self.sprite_flagelo = pygame.image.load(caminho_flagelo).convert_alpha()

        altura_sprite = 85
        proporcao = altura_sprite / self.sprite_flagelo.get_height()
        largura_sprite = int(self.sprite_flagelo.get_width() * proporcao)

        self.sprite_flagelo = pygame.transform.smoothscale(
            self.sprite_flagelo, (largura_sprite, altura_sprite)
        )

        # Animações do flagelo
        self.sprites_flagelo_andando = []

        pasta_andando = os.path.join(

            os.path.dirname(os.path.dirname(caminho_flagelo)),
            "andando"
        )

        for i in range(6):
            caminho = os.path.join(pasta_andando, f"{i}.png")
            imagem = pygame.image.load(caminho).convert_alpha()
            proporcao = 85 / imagem.get_height()
            largura = int(imagem.get_width() * proporcao)

            imagem = pygame.transform.smoothscale(
                imagem, (largura, 85)
            )

            self.sprites_flagelo_andando.append(imagem)

        # Sprites da segunda fase do Flagelo
        self.sprite_flagelo_vampiro = self.sprite_flagelo
        self.sprites_flagelo_vampiro_andando = (
            self.sprites_flagelo_andando
        )

        pasta_vampiro = os.path.join(
            os.path.dirname(os.path.dirname(
                os.path.dirname(caminho_flagelo)
            )),
            "vampiro"
        )

        caminho_vampiro = os.path.join(
            pasta_vampiro, "parado", "0.png"
        )

        if os.path.isfile(caminho_vampiro):
            imagem = pygame.image.load(
                caminho_vampiro
            ).convert_alpha()

            proporcao = 85 / imagem.get_height()
            largura = int(imagem.get_width() * proporcao)

            self.sprite_flagelo_vampiro = (
                pygame.transform.smoothscale(
                    imagem, (largura, 85)
                )
            )

        pasta_vampiro_andando = os.path.join(
            pasta_vampiro, "andando"
        )

        if all(
            os.path.isfile(os.path.join(
                pasta_vampiro_andando, f"{i}.png"
            ))
            for i in range(6)
        ):
            self.sprites_flagelo_vampiro_andando = []

            for i in range(6):
                caminho = os.path.join(
                    pasta_vampiro_andando, f"{i}.png"
                )

                imagem = pygame.image.load(
                    caminho
                ).convert_alpha()

                proporcao = 85 / imagem.get_height()
                largura = int(imagem.get_width() * proporcao)

                imagem = pygame.transform.smoothscale(
                    imagem, (largura, 85)
                )

                self.sprites_flagelo_vampiro_andando.append(
                    imagem
                )

        self.flagelo_andando = False
        self.quadro_flagelo = 0
        self.tempo_animacao_flagelo = 0

        # Martelo do Pivô
        caminho_martelo = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "assets", "imagens", "personagens",
            "flagelo", "martelo", "0.png"
        )

        self.sprite_martelo = pygame.image.load(
            caminho_martelo
        ).convert_alpha() 

        # Remove margens transparentes
        self.sprite_martelo = self.sprite_martelo.subsurface(
            self.sprite_martelo.get_bounding_rect()
        ).copy()

        altura_martelo = 95
        proporcao_martelo = altura_martelo / self.sprite_martelo.get_height()

        largura_martelo = int(self.sprite_martelo.get_width() * proporcao_martelo)

        self.sprite_martelo = pygame.transform.smoothscale(
            self.sprite_martelo,
            (largura_martelo, altura_martelo)
        )


        self.posicao_flagelo = pygame.Vector2(730, 350)
        self.velocidade_flagelo = 110 + self.ajuste_velocidade
        self.alcance_flagelo = 60
        self.dano_flagelo = 15 + self.ajuste_dano

        self.recarga_flagelo = 0
        self.preparando_ataque = False
        self.tempo_preparacao = 0

        # Status
        self.vida_flagelo = 100
        self.vida_levi = 100

        self.golpes_acertados = 0
        self.dano_recebido = 0
        self.bloqueios = 0

        self.cenario = None
        self.cenario_frente = None
        self.levi_atigindo_ate = 0

        # Fase dos combate
        self.fase_flagelo = 1
        self.dano_sign = 8

        self.fonte_hud = pygame.font.Font(None, 26)
        self.fonte_painel = fonte_pixel(26)

        # Sistema de combate
        self.defendendo = False
        self.cargas_ftll = 2
        self.recarga_sign = 0
        self.mostrar_golpe_ate = 0
        self.angulo_golpe = 0
        self.inicio_golpe = 0
        self.lado_golpe = 1
        self.bloqueio_ate = 0
        self.carregar_efeitos()
        self.levi_atigindo_ate = 0
        self.levi_piscando_ate = 0
        self.flagelo_atingido_ate = 0

        self.tempo_defendendo = 0
        self.atordoado_ate = 0
        self.contra_ataque_ate = 0
        self.defesa_perfeita_ate = 0
        self.texto_contra_ataque_ate = 0

        # Barricades
        self.barricades_ativo = False
        self.barricades_usado = False
        self.tempo_barricades = 0
        self.toques_barricades = 0
        self.toques_necessarios = ajustes["toques"]

        # Encerramento fisíco do Flagelo
        self.encerramento_iniciado = False
        self.encerramento_finalizado = False
        self.tempo_encerramento = 0
        
    def atualizar(self, dt):

        self.flagelo_andando = False
        
        if self.cutscene.ativa:
            return
        
        if self.vida_flagelo <= 0:
            if not self.monologo_iniciado:
                self.cutscene.iniciar_monologo()
                self.monologo_iniciado = True

            elif self.cutscene.finalizada:
                if not self.encerramento_iniciado:
                    self.encerramento_iniciado = True
                    self.tempo_encerramento = 3.0

                self.tempo_encerramento -= dt

                if self.tempo_encerramento <= 0:
                    self.encerramento_finalizado = True

            return
        
        teclas = pygame.key.get_pressed()
        self.recarga_sign = max(self.recarga_sign - dt, 0)
        self.defendendo = (
            (teclas[pygame.K_k] or teclas[pygame.K_q])
            and self.cargas_ftll > 0
        )
        self.tempo_defendendo = self.tempo_defendendo + dt if self.defendendo else 0

        if self.defendendo:
            self.jogador.velocidade = 120
        else:
            self.jogador.velocidade = 240

        self.jogador.atualizar(teclas, dt, self.obstaculos)
        self.jogador.limitar_na_tela(*self.tela.get_size())

        self.jogador.posicao.y = max(
            self.tela.get_height() * 0.36,
            self.jogador.posicao.y
        )

        self.jogador.atualizar_passos(dt)

        if self.barricades_ativo:
            self.atualizar_barricades(dt)
        elif self.vida_flagelo > 0:
            self.atualizar_flagelo(dt)

    def processar_evento(self, evento):
        if self.cutscene.ativa:
            self.cutscene.processar_evento(evento)
            return

        if self.vida_flagelo <= 0 or self.monologo_iniciado:
            return
        
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_j:
                self.usar_sign()
            elif evento.key == pygame.K_l:
                self.ativar_barricades()
            elif evento.key == pygame.K_SPACE:
                if self.barricades_ativo:
                    self.toques_barricades += 1

    def centro_jogador(self):
        return self.jogador.posicao + pygame.Vector2(16, 16)

    def centro_inimigo(self):
        return pygame.Vector2(self.flagelo.center)
    
    def direcao_inimigo(self):
        direcao = self.centro_inimigo() - self.centro_jogador()

        if direcao.length_squared() == 0:
            return pygame.Vector2(1, 0)

        return direcao.normalize()

    def atualizar_flagelo(self, dt):
        distancia = self.centro_jogador().distance_to(self.centro_inimigo())


        self.recarga_flagelo = max(self.recarga_flagelo - dt, 0)

        if pygame.time.get_ticks() < self.atordoado_ate:
            self.preparando_ataque = False
            return

        if self.preparando_ataque:
            self.tempo_preparacao -= dt

            if self.tempo_preparacao <= 0:
                self.preparando_ataque = False
                self.recarga_flagelo = (
                    1.5 if self.fase_flagelo == 1 else 0.9
                )

                self.sons.tocar("ataque_flagelo")


                if distancia <= self.alcance_flagelo:
                    if not self.defendendo or self.cargas_ftll <= 0:
                        self.dano_recebido += min(self.dano_flagelo, self.vida_levi)
                        self.vida_levi = max(self.vida_levi - self.dano_flagelo, 0)
                        self.levi_atigindo_ate = pygame.time.get_ticks() + 200
                        self.levi_piscando_ate = pygame.time.get_ticks() + 600
                        
                        self.sons.tocar("impacto_flagelo")
                    else:
                        self.cargas_ftll -= 1
                        self.bloqueios += 1
                        self.bloqueio_ate = pygame.time.get_ticks() + 150
                        self.sons.tocar("defesa")

                        if self.tempo_defendendo <= 0.25:
                            agora = pygame.time.get_ticks()
                            self.atordoado_ate = agora + 1000
                            self.contra_ataque_ate = agora + 1200
                            self.defesa_perfeita_ate = agora + 700

                        if self.cargas_ftll == 0:
                            self.defendendo = False
            return

        if distancia > self.alcance_flagelo:
           direcao = self.direcao_inimigo()
           
           deslocamento = min(
               self.velocidade_flagelo * dt,
               distancia - self.alcance_flagelo
           )

           self.posicao_flagelo -= direcao * deslocamento
           if deslocamento > 0:
               self.flagelo_andando = True
               self.tempo_animacao_flagelo += dt

               if self.tempo_animacao_flagelo >= 0.12:
                   self.tempo_animacao_flagelo -= 0.12

                   self.quadro_flagelo = (
                       self.quadro_flagelo + 1
                   ) % len(self.sprites_flagelo_andando)

           self.flagelo.topleft = (
                round(self.posicao_flagelo.x),
                round(self.posicao_flagelo.y)
           )

        elif self.recarga_flagelo <= 0:
            self.preparando_ataque = True
            self.tempo_preparacao = (
                0.6 if self.fase_flagelo == 1 else 0.4
            )

    def iniciar_segunda_fase(self):
        if self.fase_flagelo == 1:
            self.fase_flagelo = 2
            self.vida_flagelo = 100
            self.dano_flagelo = 19 + self.ajuste_dano
            self.dano_sign = 12
            self.velocidade_flagelo = 150 + self.ajuste_velocidade
            self.cargas_ftll = 1
            self.defendendo = False

            self.preparando_ataque = False
            self.tempo_preparacao = 0
            self.recarga_flagelo = 0 

    def pode_usar_barricades(self):
        return (
            self.fase_flagelo == 2
            and 0 < self.vida_flagelo <= 25
            and 0 < self.vida_levi <= 10
            and not self.barricades_ativo
            and not self.barricades_usado
        )      

    def ativar_barricades(self):
        if self.pode_usar_barricades():
         self.barricades_ativo = True
         self.tempo_barricades = self.tempo_limite_barricades
         self.toques_barricades = 0
         self.sons.tocar("barricades")

    def atualizar_barricades(self, dt):
        if self.barricades_ativo:
            self.tempo_barricades -= dt

            if self.toques_barricades >= self.toques_necessarios:
                self.barricades_ativo = False
                self.barricades_usado = True
                self.vida_flagelo = 0

                self.sons.parar("barricades")

            elif self.tempo_barricades <= 0:
                self.barricades_ativo = False
                self.toques_barricades = 0
                self.barricades_usado = True
                self.vida_levi = 0

                self.sons.parar("barricades")

    
    def usar_sign(self):
        if self.vida_flagelo <= 0 or self.monologo_iniciado:
            return

        if self.recarga_sign > 0 or self.defendendo:
            return

        self.recarga_sign = 0.4
        self.angulo_golpe = 0
        self.lado_golpe = -self.lado_golpe
        self.inicio_golpe = pygame.time.get_ticks()
        self.mostrar_golpe_ate = self.inicio_golpe + 180

        self.sons.tocar("ataque_levi")

        if self.centro_jogador().distance_to(self.centro_inimigo()) <= 70:
            self.golpes_acertados += 1

            dano = self.dano_sign
            if pygame.time.get_ticks() < self.contra_ataque_ate:
                dano = self.dano_sign * 2
                self.contra_ataque_ate = 0
                self.texto_contra_ataque_ate = pygame.time.get_ticks() + 700

            if self.fase_flagelo == 1:
                self.vida_flagelo = max(
                    self.vida_flagelo - dano, 0
                )

                if self.vida_flagelo == 0:
                    self.iniciar_segunda_fase()

            else:
                self.vida_flagelo = max(
                  self.vida_flagelo - dano, 1
                )

            self.flagelo_atingido_ate = pygame.time.get_ticks() + 150


            self.sons.tocar("impacto_levi")

    def desenhar_cenario(self):
        largura, altura = self.tela.get_size()

        self.tela.fill((12, 20, 33))

        # estuario do capibaribe pro atlântico
        pygame.draw.rect(
            self.tela,
            (12, 20, 33),
            (0, altura * 0.30, largura, 15)
        )

        # Piso do MZ
        pygame.draw.rect(
            self.tela,
            (152, 88, 74),
            (0, altura * 0.30 + 15, largura, altura * 0.70)
        )

        # Pavimentação do MZ
        inicio_piso = int(altura * 0.36)
        cor_pavimento = (115, 80, 65)

        # Linhas horizontais
        for y in range(inicio_piso, altura, 32):
            pygame.draw.line(
                self.tela,
                cor_pavimento,
                (0, y),
                (largura, y),
                1
            )

        # Linhas verticais
        for y in range(inicio_piso, altura, 32):
            deslocamento = 0
            if ((y - inicio_piso) // 32) % 2 ==1:
                deslocamento = 32

            for x in range(deslocamento, largura, 64):
                pygame.draw.line(
                self.tela,
                cor_pavimento,
                (x, y),
                (x, min(y + 32, altura)),
                1
            )

        # Rua em frente aos edificios
        rua_y = int(altura * 0.27)
        rua_h = int(altura * 0.09)

        pygame.draw.rect(
            self.tela,
            (42, 43, 49),
            (0, rua_y, largura, rua_h)
        )

        # calcada dos edificios
        pygame.draw.rect(
            self.tela,
            (112, 106, 96),
            (0, rua_y, largura, 12)
        )

        # Calcada do MZ
        pygame.draw.rect(
            self.tela,
            (145, 130, 112),
            (0, rua_y + rua_h - 8, largura, 8)
        )

        # Edificio circular
        ex = int(largura * 0.03)
        ey = int(altura * 0.08)
        el = int(largura * 0.15)
        eh = int(altura * 0.22)

        # Estrutura principal
        pygame.draw.rect(
            self.tela,
            (38, 55, 70),
            (ex, ey, el, eh),
            border_radius=15
        )

        # Fachada de vidro
        pygame.draw.rect(
            self.tela,
            (25, 44,61),
            (ex + 8, ey + 8, el - 16, eh - 12),
            border_radius=10
        )

        # Divisões horizontais dos edificio
        for i in range(1, 7):
            x = ey + int(eh * i/7)

            pygame.draw.line(
                self.tela,
                (155, 165, 175),
                (ex + 4, y),
                (ex + el - 4, y),
                3
            )

            # Divisões verticais dos vidros
            for i in range(1, 6):
                x = ex + int(el * i/6)

                pygame.draw.line(
                    self.tela,
                    (83, 102, 117),
                    (x, ey + 8),
                    (x, ey + eh - 4),
                    2
                )

        # cobertura arredondada
        pygame.draw.ellipse(
            self.tela,
            (119, 122, 128),
            (ex, ey - 6, el, 18)
        )

        pygame.draw.ellipse(
            self.tela,
            (69, 77, 88),
            (ex + 5, ey - 4, el - 10, 12)           
        )

        # Divisões horizontais do edificio
        for andar in range(1, 9):
            y = ey + int(eh * andar / 9)

            pygame.draw.line(
                self.tela,
                (115, 135, 145),
                (ex + 4, y),
                (ex + el - 4, y),
                2
            )

        # Associação Comercial de Pernambuco
        ax = int(largura * 0.43)
        ay = int(altura * 0.12)
        al = int(largura * 0.29)
        ah = int(altura * 0.18)

        # Fachada principal
        pygame.draw.rect(
            self.tela,
            (161, 139, 96),
            (ax, ay, al, ah)
        )

        # Divisões dos pavimentos
        for i in range(1, 3):
            y = ay + int(ah * i / 3)

            pygame.draw.line(
                self.tela,
                (208, 183, 138),
                (ax, y),
                (ax + al, y),
                3
            )

        # Janelas
        for andar in range(3):
            for coluna in range(7):
                x = ax + int(al * (coluna + 0.5) / 7)
                y = ay + int(ah * andar / 3) + 5

                pygame.draw.rect(
                    self.tela,
                    (85, 65, 110),
                    (x - 7, y, 14, int(ah / 3) - 10),
                    border_radius=4
                )

            # Cornija superior
            pygame.draw.rect(
                self.tela,
                (208, 183, 138),
                (ax - 3, ay - 4, al + 6, 6)
            )

        # Cupulas
        for proporcao in (0.15, 0.85):
            x = ax + int(al * proporcao)

            pygame.draw.ellipse(
                self.tela,
                (65, 67, 75),
                (x - 17, ay - 25, 34, 30)
            )

            pygame.draw.line(
                self.tela,
                (145, 130, 100),
                (x, ay - 25),
                (x, ay - 35),
                2
            )

        # Caixa Ecônomica cultural
        bx = int(largura * 0.23)
        by = int(altura * 0.10)
        bl = int(largura * 0.19)
        bh = int(altura * 0.18)

        # Fachada
        pygame.draw.rect(
            self.tela,
            (145, 132, 105),
            (bx, by, bl, bh)
        )

        # Cornija superior 
        pygame.draw.rect(
            self.tela,
            (192, 174, 135),
            (bx - 3, by, bl + 6, 5)
        )

        # Janelas
        for andar in range(2):
            for coluna in range(5):
                x = bx + int(bl * (coluna + 0.5) / 5)
                y = by + 10 + andar * int(bh / 2)

                pygame.draw.rect(
                    self.tela,
                    (65, 48, 100),
                    (x - 6, y, 12, 18),
                    border_radius=3
                )

        # Ornamentos verticais da fachada
        for i in range(6):
            px = bx + int(bl * i / 5)

            pygame.draw.line(
                self.tela,
                (192, 174, 135),
                (px, by + 5),
                (px, by + bh),
                3
            )

        # Torres e cupulas
        for proporcao in (0.15, 0.85):
            tx = bx + int(bl * proporcao)
            ty = by - 8

            pygame.draw.rect(
                self.tela,
                (145, 132, 105),
                (tx - 10, ty, 20, 12)
            )
            pygame.draw.ellipse(
                self.tela,
                (65, 70, 82),
                (tx - 12, ty - 15, 24, 24)
            )

            pygame.draw.line(
                self.tela,
                (177, 165, 140),
                (tx, ty - 22),
                (tx, ty - 14),
                2
            )

        # Divisão dos pavimentos
        pygame.draw.line(
            self.tela,
            (192, 174, 135),
            (bx, by + bh // 2),
            (bx + bl, by + bh // 2),
            3
        )

        # Edificios à direita
        cores_fachadas = [
            (125, 83, 88),
            (79, 111, 119),
            (146, 132, 108)
        ]

        for i in range(3):
            fx = int(largura * 0.75) + i * int(largura * 0.075)
            fy = int(altura * 0.12)
            fl = int(largura * 0.07)
            fh = int(altura * 0.17)

            pygame.draw.rect(
                self.tela,
                cores_fachadas[i],
                (fx, fy, fl, fh)
            )

            #  Cornija superior
            pygame.draw.rect(
                self.tela,
                (170, 155, 130),
                (fx, fy, fl, 4)
            )

            # Janelas dos três
            for andar in range(3):
                for coluna in range(2):
                    jx = fx + int(fl * (coluna + 1) / 3)
                    jy = fy + 9 + andar * (fh // 3)

                    pygame.draw.rect(
                        self.tela,
                        (42, 39, 58),
                        (jx - 5, jy, 10, 13),
                        border_radius=2
                    )

        # iluminacao das fachadas
        luz_fachada = pygame.Surface(
            (largura, altura),
            pygame.SRCALPHA
        )

        for i in range(7):
            lx = int(largura * (0.48 + 0.04 * i))
            ly = int(altura * 0.23)

            for raio_luz in range(20, 2, -1):
                intensidade = (20 - raio_luz) * 6

                pygame.draw.circle(
                    luz_fachada,
                    (155, 65, 230, intensidade),
                    (lx, ly),
                    raio_luz
                )

        self.tela.blit(luz_fachada, (0, 0))

        # postes de iluminação
        poste_y = rua_y + rua_h - 4

        for proporcao in (0.08, 0.36, 0.64, 0.92):
            poste_x = int(largura * proporcao)

            # Base do poste
            pygame.draw.rect(
                self.tela,
                (48, 48, 53),
                (poste_x - 6, poste_y - 5, 12, 5),
                4
            )

            # Haste 
            pygame.draw.line(
                self.tela,
                (48, 48, 53),
                (poste_x, poste_y),
                (poste_x, poste_y - 65),
                4
            )
            # Halo de iluminação
            halo = pygame.Surface(
                (100, 100),
                pygame.SRCALPHA
            )

            for raio_luz in range(45, 5, -1):
                intensidade = int((45 - raio_luz) * 2
                )

                pygame.draw.circle(
                  halo,
                  (255, 215, 130, intensidade),
                  (50, 50),
                  raio_luz
               )

            self.tela.blit(
                halo,
                (poste_x - 50, poste_y - 115)
            )

            # Lampada
            pygame.draw.circle(
                self.tela,
                (245, 220, 155),
                (poste_x, poste_y - 65),
                6
            )

        # Palmeiras
        for proporcao in (0.10, 0.90):
            px = int(largura * proporcao)
            py = int(altura * 0.72)

            # sombra
            pygame.draw.ellipse(
                self.tela,
                (100, 85, 75),
                (px - 25, py - 5, 50, 12)
            )

            # Tronco
            pygame.draw.line(
                self.tela,
                (105, 78, 53),
                (px, py),
                (px - 12, py - 105),
                12
            )

            pygame.draw.line(
                self.tela,
                (145, 112, 75),
                (px + 2, py),
                (px - 10, py - 105),
                4
            )

            # Folhas das palmeiras
            fx = px - 12
            fy = py - 105

            folhas = [
                [(-65, 18), (-45, -12), (-20, -18)],
                [(-48, -30), (-25, -38), (-10, -15)],
                [(-10, -55), (5, -35), (12, -12)],
                [(45, -35), (30, -40), (15, -15)],
                [(65, 12), (48, -15), (25, -18)],
                [(42, 40), (35, 10), (15, 2)],
                [(-40, 38), (-35, 10), (-15, 2)]
            ]

            for folha in folhas:
                pygame.draw.polygon(
                    self.tela,
                    (40, 85, 55),
                    [(fx, fy)] + [
                        (fx + x, fy + y)
                        for x,y in folha
                    ]
                )

            # Centro da copa
            pygame.draw.circle(
                self.tela,
                (55, 100, 60),
                (fx, fy),
                8
            )
        
        # Rosa dos ventos
        cx = largura // 2
        cy = int(altura * 0.66)
        raio = int(altura * 0.27)

        pygame.draw.circle(
            self.tela, (144, 139, 121),
            (cx, cy), raio
        )

        pygame.draw.circle(
            self.tela, (185, 164, 135),
            (cx, cy), raio, 3
        )

        pygame.draw.circle(
            self.tela, (89, 127, 144),
            (cx, cy), int(raio * 0.83), 2
        )

        # Pontas diagonais
        d = int(raio * 0.56)
        p = int(raio * 0.20)

        pygame.draw.polygon(
            self.tela, (158, 104, 87),
            [
                (cx-d, cy-d),
                (cx, cy-p),
                (cx+d, cy-d),
                (cx+p, cy),
                (cx+d, cy+d),
                (cx, cy+p),
                (cx-d, cy+d),
                (cx-p, cy)
            ]
        )

        # Pontas pricipais
        r = int(raio * 0.90)

        pygame.draw.polygon(
            self.tela, (186, 160, 99),
            [
                (cx, cy-r),
                (cx+p, cy-p),
                (cx+r, cy),
                (cx+p, cy+p),
                (cx, cy+r),
                (cx-p, cy+p),
                (cx-r, cy),
                (cx-p, cy-p)
            ]
        )

        pygame.draw.circle(
            self.tela, (179, 151, 80),
            (cx, cy), 8
        )

        titulo = self.fonte.render(
            "Marco Zero - Recife",
            True,
            (230, 210, 160)
        )

        posicao = titulo.get_rect(
            midtop=(largura // 2, 15)
        )

        self.tela.blit(titulo, posicao)

    def desenhar_texto_combate(self, texto, centro, cor):
        sombra = self.fonte_painel.render(texto, False, (8, 6, 14))
        imagem = self.fonte_painel.render(texto, False, cor)
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            self.tela.blit(sombra, sombra.get_rect(center=(centro[0] + dx, centro[1] + dy)))
        self.tela.blit(imagem, imagem.get_rect(center=centro))

    def desenhar_contra_ataque(self, posicao_sprite):
        agora = pygame.time.get_ticks()

        if agora < self.atordoado_ate:
            for k in range(3):
                angulo = agora / 180 + k * 2.1
                x = posicao_sprite.centerx + math.cos(angulo) * 20
                y = posicao_sprite.top - 6 + math.sin(angulo) * 6
                cor = (255, 230, 120) if k % 2 == 0 else (255, 255, 255)
                pygame.draw.rect(self.tela, cor, (round(x) - 1, round(y) - 4, 3, 9))
                pygame.draw.rect(self.tela, cor, (round(x) - 4, round(y) - 1, 9, 3))

        if agora < self.defesa_perfeita_ate:
            subida = (self.defesa_perfeita_ate - agora) / 700
            centro = self.centro_jogador()
            raio = int(22 + 30 * (1 - subida))
            pygame.draw.circle(self.tela, (140, 210, 255), (round(centro.x), round(centro.y)), raio, 3)
            self.desenhar_texto_combate("DEFESA PERFEITA!", (round(centro.x), round(centro.y) - 52 - int(14 * (1 - subida))), (140, 210, 255))

        if agora < self.texto_contra_ataque_ate:
            subida = (self.texto_contra_ataque_ate - agora) / 700
            self.desenhar_texto_combate("CONTRA-ATAQUE!", (posicao_sprite.centerx, posicao_sprite.top - 26 - int(14 * (1 - subida))), (255, 200, 80))

    def desenhar_aviso_martelo(self):
        duracao = 0.6 if self.fase_flagelo == 1 else 0.4
        progresso = 1 - max(self.tempo_preparacao, 0) / duracao

        raio = self.alcance_flagelo // 3
        zona = pygame.Surface((raio * 2 + 4, raio * 2 + 4), pygame.SRCALPHA)
        meio = (raio + 2, raio + 2)
        pygame.draw.circle(zona, (255, 40, 40, int(50 + 80 * progresso)), meio, max(2, round(raio * progresso)))
        for k in range(16):
            if k % 2 == 0:
                inicio = pygame.Vector2(raio, 0).rotate(k * 22.5)
                fim = pygame.Vector2(raio, 0).rotate(k * 22.5 + 22.5)
                pygame.draw.line(zona, (255, 90, 80, 235), meio + inicio, meio + fim, 1)

        zona = pygame.transform.scale(zona, (zona.get_width() * 3, zona.get_height() * 3))
        centro = self.centro_inimigo()
        self.tela.blit(zona, zona.get_rect(center=(round(centro.x), round(centro.y))))

    def desenhar_painel_vida(self, x, y, nome, vida, cor, direita=False):
        texto = self.fonte_painel.render(nome, False, (240, 232, 215))
        largura_painel = max(288, texto.get_width() + 90)
        if direita:
            x -= largura_painel

        painel = desenhar_caixa(self.tela, (x, y, largura_painel, 66), cor, 235)

        self.tela.blit(texto, (painel.x + 18, painel.y + 8))
        numero = self.fonte_painel.render(str(max(vida, 0)), False, (255, 240, 200))
        self.tela.blit(numero, numero.get_rect(topright=(painel.right - 18, painel.y + 8)))

        barra = pygame.Rect(painel.x + (painel.width - 240) // 2, painel.y + 36, 240, 14)
        pygame.draw.rect(self.tela, (8, 6, 14), barra.inflate(4, 4))
        pygame.draw.rect(self.tela, (40, 34, 50), barra)
        pygame.draw.rect(self.tela, cor, (barra.x, barra.y, int(240 * max(vida, 0) / 100), 14))
        pygame.draw.rect(self.tela, (255, 255, 255), (barra.x, barra.y, int(240 * max(vida, 0) / 100), 3))
        for marca in range(1, 10):
            pygame.draw.line(self.tela, (8, 6, 14), (barra.x + 24 * marca, barra.y), (barra.x + 24 * marca, barra.bottom - 1))

        return painel

    def desenhar(self):
        largura, altura = self.tela.get_size()

        if self.cenario is None:
            self.cenario = carregar_fundo("marco_zero")
            self.cenario_frente = carregar_fundo("marco_zero_frente", True)

        if self.cenario:
            self.tela.blit(self.cenario, (0, 0))
        else:
            self.desenhar_cenario()

        if self.preparando_ataque and self.vida_flagelo > 0:
            self.desenhar_aviso_martelo()

        agora = pygame.time.get_ticks()
        if agora >= self.levi_piscando_ate or (agora // 70) % 2 == 0:
            self.jogador.desenhar(self.tela)

        if self.fase_flagelo == 2:
            sprite_parado = self.sprite_flagelo_vampiro
            sprites_andando = self.sprites_flagelo_vampiro_andando

        else:
            sprite_parado = self.sprite_flagelo
            sprites_andando = self.sprites_flagelo_vampiro_andando

        if self.flagelo_andando:
            imagem_flagelo = sprites_andando[
                self.quadro_flagelo
            ]

        else:
            imagem_flagelo = sprite_parado

        if self.centro_jogador().x < self.flagelo.centerx:
            imagem_flagelo = pygame.transform.flip(
                imagem_flagelo, True, False
            )

        posicao_sprite = imagem_flagelo.get_rect(
            midbottom=self.flagelo.midbottom
        )

        pygame.draw.ellipse(
            self.tela,
            (105, 75, 65),
            (
                self.flagelo.centerx - 22,
                self.flagelo.bottom - 5,
                44,
                10
            )
        )

        # Efeito de dano ao Flagelo
        if pygame.time.get_ticks() < self.flagelo_atingido_ate:
            imagem_flagelo = imagem_flagelo.copy()

            imagem_flagelo.fill(
                (120, 0, 0),
                special_flags=pygame.BLEND_RGB_ADD
            )

        if self.preparando_ataque and self.vida_flagelo > 0:
            duracao = 0.6 if self.fase_flagelo == 1 else 0.4
            progresso = 1 - max(self.tempo_preparacao, 0) / duracao
            brilho = int(110 * progresso * (0.6 + 0.4 * math.sin(pygame.time.get_ticks() / 40)))
            imagem_flagelo = imagem_flagelo.copy()
            imagem_flagelo.fill((brilho, brilho // 4, brilho // 5), special_flags=pygame.BLEND_RGB_ADD)

        self.tela.blit(imagem_flagelo, posicao_sprite)

        # Posicionamento do Martelo do Pivô
        if self.centro_jogador().x < self.flagelo.centerx:
            lado_martelo = -1
        else:
            lado_martelo = 1

        posicao_martelo = self.sprite_martelo.get_rect()
            
        posicao_martelo.midbottom=(
            posicao_sprite.centerx + lado_martelo * 18,
            posicao_sprite.bottom - 10
        )

        angulo_martelo = 0

        if self.vida_flagelo > 0:
            if self.preparando_ataque:
                tempo = self.tempo_preparacao

                if tempo > 0.15:
                    progresso = (0.6 - tempo)  / 0.45
                    angulo_martelo = lado_martelo * 55 * progresso

                else: 
                    progresso = 1 - max(tempo, 0) / 0.15
                    angulo_martelo = lado_martelo * (55 - 135 * progresso)

            elif self.recarga_flagelo > 1.15:
                progresso = (self.recarga_flagelo - 1.15) / 0.35
                angulo_martelo = -lado_martelo * 80 * progresso

        imagem_martelo = pygame.transform.rotate(
            self.sprite_martelo, angulo_martelo
        )

        pivo = pygame.Vector2(
            posicao_martelo.centerx,
            posicao_martelo.top + posicao_martelo.height * 0.6
        )

        deslocamento = pygame.Vector2(
            posicao_martelo.center
        ) - pivo

        centro_martelo = pivo + deslocamento.rotate(
            -angulo_martelo
        )

        retangulo_martelo = imagem_martelo.get_rect(
            center=(round(centro_martelo.x),
            round(centro_martelo.y))
        )

        self.tela.blit(imagem_martelo, retangulo_martelo)


        if self.preparando_ataque:
            pygame.draw.ellipse(
                self.tela,
                (255, 70, 70),
                (
                self.flagelo.centerx - 30,
                self.flagelo.bottom - 12,
                60,
                24
            ),
            2
        )

        if self.defendendo:
            self.desenhar_escudo(pygame.time.get_ticks())

        if pygame.time.get_ticks() < self.levi_atigindo_ate:
            pygame.draw.circle(
                self.tela,
                (255, 50, 50),
                self.centro_jogador(),
                26,
                3
            )

        if self.cenario_frente:
            self.tela.blit(self.cenario_frente, (0, 0))

        self.desenhar_contra_ataque(posicao_sprite)

        # Contador de FTLL
        limite_ftll = 2 if self.fase_flagelo == 1 else 1

        cor_ftll = (
            (70, 160, 255)
            if self.cargas_ftll > 0
            else (150, 150, 150)
        )

        if self.fase_flagelo == 1:
            nome_flagelo = "Flagelo - Fase Humana"
            cor_flagelo = (200, 50, 60)
        else:
            nome_flagelo = "Flagelo - Fase vampirica"
            cor_flagelo = (230, 30, 60)

        painel_levi = self.desenhar_painel_vida(12, 10, "Levi", self.vida_levi, (90, 190, 110))
        self.desenhar_painel_vida(largura - 12, 10, nome_flagelo, self.vida_flagelo, cor_flagelo, True)

        texto_ftll = self.fonte_painel.render(
            f"FTLL: {self.cargas_ftll}/{limite_ftll}",
            False,
            (30, 24, 20)
        )
        chip = texto_ftll.get_rect(topleft=(painel_levi.x + 6, painel_levi.bottom + 6)).inflate(14, 4)
        pygame.draw.rect(self.tela, cor_ftll, chip)
        self.tela.blit(texto_ftll, texto_ftll.get_rect(center=chip.center))

        # Efeito visual (sign)
        agora = pygame.time.get_ticks()

        if agora < self.mostrar_golpe_ate:
            self.desenhar_espada(agora)


        # Disponibilidade de Barricades
        if not self.barricades_ativo:
            if self.barricades_usado:

             mensagem = "BARRICADES USADO!"
             cor = (150, 150, 150)

            elif self.pode_usar_barricades():
                mensagem = "BARRICADES DISPONÍVEL! Pressione L"
                cor = (255, 255, 0)

            elif self.fase_flagelo == 1:
                mensagem = "BARRICADES [L] - Bloquado na fase humana"
                cor = (150, 150, 150)

            else:
                mensagem = (
                    "BARRICADES [L] - "
                    "Levi: HP <= 10 | Flagelo: HP <= 25"
                )
                cor = (220, 220, 220)

            aviso = self.fonte_painel.render(
                mensagem, False, cor
            )

            caixa = desenhar_caixa(self.tela, aviso.get_rect(center=(largura // 2, self.tela.get_height() - 34)).inflate(44, 22))
            self.tela.blit(aviso, aviso.get_rect(center=caixa.center))

        # Interface do QTE
        if self.barricades_ativo:
            centro_x = largura // 2

            desenhar_caixa(self.tela, (centro_x - 210, 170, 420, 186))

            mensagem = [
                "BARRICADES",
                "Pressione ESPAÇO repetidamente!",
                f"{self.toques_barricades}/{self.toques_necessarios}",
                f"Tempo: {max(0, self.tempo_barricades):.1f}s"
            ]

            for i, mensagem in enumerate(mensagem):
                texto = self.fonte_painel.render(
                    mensagem, False, (255, 215, 0)
                )

                self.tela.blit(
                    texto,
                    (centro_x - texto.get_width() // 2, 
                    195 + i * 32)
                )

        self.cutscene.desenhar()

                
        


