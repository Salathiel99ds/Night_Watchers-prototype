# Bibliotecas Pygame para Night Watchers
import pygame 
import os
from Telas.game_over import TelaMorte
from Telas.tela_vitoria import TelaVitoria 
from Telas.tela_tutorial import TelaTutorial
from Telas.tela_start import TelaStart
from personagens.jogador import Jogador 
from mapa import Mapa
from Cutscenes.Cut_scene_grad05 import CutsceneGrad05
from Marco_Zero import MarcoZero
from sons import Sons

class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((960,540))
        pygame.display.set_caption("Night Watchers")


        self.sons = Sons()


        self.relogio = pygame.time.Clock()
        self.fps = 144
        self.mostrar_fps = False
        self.rodando = True
        self.estado = "menu"

        # inicialização das funções
        self.fonte = pygame.font.SysFont("Arial", 36)
        self.tela_morte = TelaMorte()
        self.tela_vitoria = TelaVitoria() 
        self.tela_tutorial = TelaTutorial()
        self.tela_start = TelaStart()

        # Cutscenes
        self.cutscene_grad05 = CutsceneGrad05()
        self.cutscene_grad05_iniciada = False

        # Batalha do Marco Zero
        self.marco_zero = MarcoZero(self.tela, self.sons)

        self.jogador = Jogador(464, 254, self.sons)
        self.mapa = Mapa()
        self.obstaculos = self.mapa.obstaculos

        # Funcionamento da Catraca do CIn
        self.catraca_bloqueada = False

        # coleta do crachá
        self.tem_cracha = False
        self.cracha = pygame.Rect(520, 300, 24, 16)

        # coleta do jornal
        self.tem_jornal = False
        self.jornal = pygame.Rect(100, 205, 28, 18)
        self.mostrar_jornal_ate = 0
        self.fonte_jornal = pygame.font.SysFont("Arial", 24)

        # coleta do smartphone
        self.smartphone_lido = False
        self.smartphone = pygame.Rect(472, 245, 16, 28)
        self.mostrar_smartphone_ate = 0
        self.fonte_smartphone = pygame.font.SysFont("Arial", 22)

        # contador de itens
        self.itens_coletados = []
        self.total_itens = 3
        self.fonte_itens = pygame.font.SysFont("Arial", 18)

        self.imagens_itens = {}
        for nome, arquivo in (("Crachá", "cracha"), ("Jornal", "jornal"), ("Smartphone", "smartphone")):
            caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "assets", "imagens", "coletaveis", f"{arquivo}.png")
            if os.path.exists(caminho):
                self.imagens_itens[nome] = pygame.image.load(caminho).convert_alpha()


    def reiniciar_partida(self):
        
        self.sons.parar("vitoria")
        self.sons.parar("derrota")

        self.jogador = Jogador(464, 254, self.sons)
        self.mapa = Mapa()
        self.obstaculos = self.mapa.obstaculos

        self.tem_cracha = False
        self.tem_jornal = False
        self.smartphone_lido = False

        self.itens_coletados = []
        self.mostrar_jornal_ate = 0
        self.mostrar_smartphone_ate = 0

        self.cutscene_grad05 = CutsceneGrad05()
        self.cutscene_grad05_iniciada = False

        self.marco_zero = MarcoZero(self.tela, self.sons)

        self.estado = "inicio"

        self.catraca_bloqueada = False

    def executar(self):
        while self.rodando:
            dt = self.relogio.tick(self.fps)/1000

            if self.mostrar_fps:
                pygame.display.set_caption(
                    f"Night Watchers | FPS: {self.relogio.get_fps():.1f}"
               )

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.rodando = False

                elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F3:
                    self.mostrar_fps = not self.mostrar_fps

                    if not self.mostrar_fps:
                        pygame.display.set_caption("Night Watchers")

                elif self.estado == "menu":
                    selecao_anterior = self.tela_start.selecionada

                    acao = self.tela_start.processar_evento(evento)

                    if self.tela_start.selecionada != selecao_anterior:
                        self.sons.tocar("menu_navegar")

                    if acao in ("jogar", "tutorial", "sair"):
                        self.sons.tocar("menu_confirmar")

                    if acao == "jogar":
                        self.estado = "inicio"
                    elif acao == "tutorial":
                        self.tela_tutorial.reiniciar()
                        self.estado = "tutorial"
                    elif acao == "sair":
                        self.rodando = False

                elif self.estado == "marco_zero":
                    self.marco_zero.processar_evento(evento)

                elif self.estado == "cutscene_grad05":
                    self.cutscene_grad05.processar_evento(evento)

                    if self.cutscene_grad05.finalizada:
                        self.estado = "marco_zero"

                elif evento.type == pygame.KEYDOWN:
                    if self.estado == "tutorial":
                        acao = self.tela_tutorial.processar_evento(evento)

                        if acao == "concluido" or acao == "voltar":
                            self.estado = "menu"

                    elif self.estado == "game_over":
                        acao = self.tela_morte.processar_evento(evento)

                        if acao == "reiniciar":
                            self.reiniciar_partida()
                        elif acao == "sair":
                            self.rodando = False

                    elif self.estado == "vitoria":
                        acao = self.tela_vitoria.processar_evento(evento)

                        if acao == "reiniciar":
                            self.reiniciar_partida()
                        elif acao == "sair":
                            self.rodando = False

                    elif evento.key == pygame.K_SPACE and self.estado == "inicio":
                        self.mostrar_jornal_ate = 0
                        self.mostrar_smartphone_ate = 0

                    elif evento.key == pygame.K_g:
                        self.estado = "game_over"

                    elif evento.key == pygame.K_ESCAPE:
                        self.rodando = False

                    elif evento.key == pygame.K_e:
                        if self.mapa.nome == "jardim_interno" and not self.smartphone_lido:

                            jogador_rect = pygame.Rect(
                                self.jogador.posicao.x,
                                self.jogador.posicao.y,
                                32, 32
                            )

                            area_interacao = self.smartphone.inflate(180, 140)

                            if jogador_rect.colliderect(area_interacao):
                                self.smartphone_lido = True
                                self.itens_coletados.append(("Smartphone", (35, 40, 55), self.smartphone))
                                self.mostrar_smartphone_ate = pygame.time.get_ticks() + 7000
                                self.sons.tocar("celular")

            if self.estado == "menu":
                self.tela_start.desenhar(self.tela)

            elif self.estado == "tutorial":
                self.tela_tutorial.atualizar(pygame.key.get_pressed(), dt)
                self.tela_tutorial.desenhar(self.tela)

            elif self.estado == "game_over":
                self.tela_morte.desenhar(self.tela)

            elif self.estado == "vitoria":
                self.tela_vitoria.desenhar(self.tela)

            elif self.estado =="cutscene_grad05":
                self.cutscene_grad05.desenhar(self.tela)

            elif self.estado == "marco_zero":
                self.marco_zero.atualizar(dt)
                self.marco_zero.desenhar()
                
                if self.marco_zero.vida_levi <= 0:
                    self.estado = "game_over"
                    self.sons.tocar("derrota")
                elif (self.marco_zero.vida_flagelo <= 0
                    and self.marco_zero.monologo_iniciado
                    and self.marco_zero.cutscene.finalizada
                    and self.marco_zero.encerramento_finalizado
                ):  
                    self.estado = "vitoria"
                    self.sons.tocar("vitoria")

            else:
                teclas = pygame.key.get_pressed()
                self.jogador.atualizar(teclas, dt, self.obstaculos)
                self.jogador.limitar_na_tela(*self.tela.get_size())

                self.jogador.atualizar_passos(dt)

                jogador_rect = pygame.Rect(
                    self.jogador.posicao.x,
                    self.jogador.posicao.y,
                    32, 32
                )

                # personagem coleta crachá
                if self.mapa.nome == "exterior_cin" and not self.tem_cracha:

                   if jogador_rect.colliderect(self.cracha):
                        self.tem_cracha = True
                        self.itens_coletados.append(("Crachá", (255, 215, 0), self.cracha))
                        self.sons.tocar("cracha")

                # personagem coleta jornal
                if self.mapa.nome == "hall_cin" and not self.tem_jornal:
                    if jogador_rect.colliderect(self.jornal):
                        self.tem_jornal = True
                        self.itens_coletados.append(("Jornal", (235, 235, 235), self.jornal))
                        self.mostrar_jornal_ate = pygame.time.get_ticks() + 5000
                        self.sons.tocar("jornal")

                if self.jogador.posicao.x < 850:
                    self.catraca_bloqueada = False

                # transição de mapas
                if self.mapa.nome == "exterior_cin":
                    # Exterior -> Entrada
                    if self.jogador.posicao.x >= 928 and self.tem_cracha:
                        self.mapa = Mapa("entrada_cin")
                        self.obstaculos = self.mapa.obstaculos

                        self.jogador.posicao.x = 16
                        self.jogador.posicao.y = 254

                elif self.mapa.nome == "entrada_cin":
                    # Entrada -> Exterior
                    if self.jogador.posicao.x <= 0:
                        self.mapa = Mapa("exterior_cin")
                        self.obstaculos = self.mapa.obstaculos

                        self.jogador.posicao.x = 880
                        self.jogador.posicao.y = 254

                 # Entrada -> Hall
                    elif self.jogador.posicao.x >= 928:
                        self.mapa = Mapa("hall_cin")
                        self.obstaculos = self.mapa.obstaculos

                        self.jogador.posicao.x = 124
                        self.jogador.posicao.y = 40
                        self.jogador.direcao = "baixo"

                        self.catraca_bloqueada = True

                elif self.mapa.nome == "hall_cin":

                    # Hall -> Entrada pela catraca
                    if self.jogador.posicao.y <= 0 and 80 <= self.jogador.posicao.x <= 168:
                        self.mapa = Mapa("entrada_cin")
                        self.jogador.posicao.x = 880
                        self.jogador.posicao.y = 254
                        self.catraca_bloqueada = True
                    
                    # Hall -> Corredor 1
                    elif self.jogador.posicao.x <= 0:
                        self.mapa = Mapa("corredor1_cin")
                        self.jogador.posicao.x = 880
                        self.jogador.posicao.y = 254

                        
                    # Hall -> Corredor 2
                    elif self.jogador.posicao.x >= 928:
                        self.mapa = Mapa("corredor2_cin")
                        self.jogador.posicao.x = 16
                        self.jogador.posicao.y = 254

                    # Hall -> Jardim interno
                    elif self.jogador.posicao.y >= 508 and 420 <= self.jogador.posicao.x <= 508:
                        self.mapa = Mapa("jardim_interno")
                        self.jogador.posicao.x = 464
                        self.jogador.posicao.y = 110

                    self.obstaculos = self.mapa.obstaculos
                
                elif self.mapa.nome == "corredor1_cin":
                   
                   if self.jogador.posicao.x >= 928:
                       self.mapa = Mapa("hall_cin")
                       self.obstaculos = self.mapa.obstaculos
                       
                       self.jogador.posicao.x = 16
                       self.jogador.posicao.y = 254

                   # corredor 1 -> Jardim interno
                   elif self.jogador.posicao.x <= 0:
                       self.mapa = Mapa("jardim_interno")
                       self.obstaculos = self.mapa.obstaculos
                       
                       self.jogador.posicao.x = 880
                       self.jogador.posicao.y = 350

                # jardim interno -> corredor 1
                elif self.mapa.nome == "jardim_interno":
                    if self.jogador.posicao.y <= 0 and 420 <= self.jogador.posicao.x <= 508:
                        self.mapa = Mapa("hall_cin")
                        self.obstaculos = self.mapa.obstaculos

                        self.jogador.posicao.x = 464
                        self.jogador.posicao.y = 400

                    # jardim interno -> corredor 1
                    elif self.jogador.posicao.x >= 928:
                        self.mapa = Mapa("corredor1_cin")
                        self.obstaculos = self.mapa.obstaculos

                        self.jogador.posicao.x = 16
                        self.jogador.posicao.y = 350
                        
                elif self.mapa.nome == "corredor2_cin":
                    # Corredor 2 -> Hall
                    if self.jogador.posicao.x <= 0:
                        self.mapa = Mapa("hall_cin")
                        self.obstaculos = self.mapa.obstaculos
                        
                        self.jogador.posicao.x = 880
                        self.jogador.posicao.y = 254

                    # corredor 2 -> grad05    
                    elif self.jogador.posicao.x >= 928 and len(self.itens_coletados) == self.total_itens:
                        self.mapa = Mapa("grad05")
                        self.obstaculos = self.mapa.obstaculos
                        
                        self.jogador.posicao.x = 16
                        self.jogador.posicao.y = 350

                        if not self.cutscene_grad05_iniciada:
                            self.cutscene_grad05_iniciada = True
                            self.estado = "cutscene_grad05"

                
                self.tela.fill((15, 18, 28))

                self.mapa.desenhar(self.tela)

                # Desenho do coletável
                if self.mapa.nome == "exterior_cin" and not self.tem_cracha:
                    if "Crachá" in self.imagens_itens:
                        imagem = self.imagens_itens["Crachá"]
                        self.tela.blit(imagem, imagem.get_rect(center=self.cracha.center))
                    else:
                        pygame.draw.rect(
                            self.tela,
                            (255, 215, 0),
                            self.cracha
                        )

                if self.mapa.nome == "hall_cin" and not self.tem_jornal:
                    if "Jornal" in self.imagens_itens:
                        imagem = self.imagens_itens["Jornal"]
                        self.tela.blit(imagem, imagem.get_rect(center=self.jornal.center))
                    else:
                        pygame.draw.rect(
                            self.tela,
                            (235, 235, 235),
                            self.jornal
                        )

                if self.mapa.nome == "jardim_interno" and not self.smartphone_lido:
                    if "Smartphone" in self.imagens_itens:
                        imagem = self.imagens_itens["Smartphone"]
                        self.tela.blit(imagem, imagem.get_rect(center=self.smartphone.center))
                    else:
                        pygame.draw.rect(
                            self.tela, (35, 40, 55),
                            self.smartphone,
                            border_radius=4
                        )

                # Renderização do Levi in-game
                self.jogador.desenhar(self.tela)
                self.mapa.desenhar_frente(self.tela)

                # contador de itens coletados
                deslocamento_hud = 0

                if self.mapa.nome == "hall_cin":
                    deslocamento_hud = 716
                
                pygame.draw.rect(
                    self.tela,
                    (30, 30, 40),
                    (12 + deslocamento_hud, 10, 220, 146),
                    border_radius=10
                )
                
                contador = self.fonte_itens.render(
                    f"Itens: {len(self.itens_coletados)}/{self.total_itens}", 
                    True, (255, 215, 0)
                )
                self.tela.blit(contador, (26 + deslocamento_hud, 20))

                itens_hud = [
                    ("Crachá", (255, 215, 0), self.cracha, self.tem_cracha),
                    ("Jornal", (235, 235, 235), self.jornal, self.tem_jornal),
                    ("Smartphone", (35, 40, 55), self.smartphone, self.smartphone_lido)
                ]
                
                for i in range(len(itens_hud)):
                    nome, cor, item, coletado = itens_hud[i]
                
                    icone = pygame.Rect(0, 0, item.width, item.height)
                    icone.center = (42 + deslocamento_hud, 64 + i * 34)


                    if nome in self.imagens_itens:
                        imagem = self.imagens_itens[nome].copy()

                        if not coletado:
                            imagem.set_alpha(80)

                        self.tela.blit(imagem, imagem.get_rect(center=icone.center))

                    else:
                        pygame.draw.rect(self.tela, cor, icone, border_radius=3)
                        pygame.draw.rect(self.tela, (235, 235, 235), icone, 1, border_radius=3)

                    quantidade = int(coletado)

                    if coletado:
                        cor_texto = (255, 215, 0)
                    else:
                        cor_texto = (150, 150, 150)
                
                    texto = self.fonte_itens.render(
                        f"{nome}: {quantidade}/ 1", True, cor_texto
                    )
                    self.tela.blit(texto, (66 + deslocamento_hud, 64 + i * 34 - texto.get_height() // 2))

                # Mensagem de bloqueio se o jogador tentar entrar no grad05 sem coletar todos os itens
                if self.mapa.nome == "corredor2_cin" and len(self.itens_coletados) < self.total_itens:

                    pygame.draw.rect(
                        self.tela,
                        (30, 30, 40),
                        (180, 465, 600, 45),
                        border_radius=10
                    )

                    # Renderização do aviso de bloqueio
                    aviso = self.fonte_jornal.render(
                        "Você precisa coletar todos os itens antes de prosseguir!", True, (255, 0, 0)
                    )

                    self.tela.blit(aviso, aviso.get_rect(center=(480, 487)))


                # textos do jornal
                if pygame.time.get_ticks() < self.mostrar_jornal_ate:
                
                    pygame.draw.rect(
                        self.tela,
                        (30, 30, 40),
                        (50, 320, 860, 170),
                        border_radius=10
                    )
                
                    linha1 = self.fonte_jornal.render(
                    "JORNAL ENCONTRADO", True, (255, 255, 255)
                    )

                    linha2 = self.fonte_jornal.render(
                    "CRISE INSTITUCIONAL EM TODO O BRASIL", True, (255, 255, 255)
                    )

                    linha3 = self.fonte_jornal.render(
                    "APÓS O MASSACRE DOS TRÊS PODERES", True, (255, 255, 255)
                    )

                    # Desenho das três linhas
                    self.tela.blit(linha1, (480 - linha1.get_width() // 2, 340))
                    self.tela.blit(linha2, (480 - linha2.get_width() // 2, 382))
                    self.tela.blit(linha3, (480 - linha3.get_width() // 2, 424))

                    aviso_espaco = self.fonte_itens.render(
                        "Pressione ESPAÇO para continuar...",
                        True, (180, 180, 180)
                    )

                    self.tela.blit(
                        aviso_espaco,
                        aviso_espaco.get_rect(center=(480, 470))
                    )

                # Exibição da mensagem na tela de bloqueio do smartphone
                if pygame.time.get_ticks() < self.mostrar_smartphone_ate:

                    pygame.draw.rect(
                        self.tela,
                        (25, 30, 45),
                        (120, 160, 720, 300),
                        border_radius=12
                    )

                    mensagens = [
                        "SMARTPHONE DE LVN",
                        "Nova mensagem de AC:",
                        "Relaxa, vamos terminar o projeto ainda hoje.",
                        "Estou chegando na Grad05",
                        "em poucos minutos."
                    ]

                    for i in range(len(mensagens)):
                        texto = self.fonte_smartphone.render(
                            mensagens[i], True, (240, 240, 240)
                        )

                        x = 480 - texto.get_width() // 2
                        y = 195 + i * 48

                        self.tela.blit(texto, (x, y))

                    aviso_espaco = self.fonte_itens.render(
                        "Pressione ESPAÇO para continuar...",
                        True, (180, 180, 180)
                    )

                    self.tela.blit(
                        aviso_espaco,
                        aviso_espaco.get_rect(center=(480, 438))
                    )
                    

                
            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
  jogo = Jogo()
  jogo.executar() 
  
