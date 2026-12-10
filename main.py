# Bibliotecas Pygame para Night Watchers
import pygame 
import math
import os
import json
import time
from Telas.game_over import TelaMorte
from Telas.tela_vitoria import TelaVitoria 
from Telas.tela_tutorial import TelaTutorial
from Telas.tela_start import TelaStart
from Telas.tela_introducao import TelaIntroducao
from Telas.tela_pausa import TelaPausa
from Telas.tela_creditos import TelaCreditos
from personagens.jogador import Jogador 
from mapa import Mapa
from Cutscenes.Cut_scene_grad05 import CutsceneGrad05
from Marco_Zero import MarcoZero
from sons import Sons
from Telas.caixas import DOURADO, desenhar_caixa, fonte_pixel
from Telas.cenario_noturno import carregar_fonte

NOMES_SALAS = {
    "exterior_cin": "Exterior do CIn",
    "entrada_cin": "Entrada do CIn",
    "hall_cin": "Hall do CIn",
    "corredor1_cin": "Corredor 1",
    "jardim_interno": "Jardim interno",
    "corredor2_cin": "Corredor 2",
}

SAIDAS = {
    "exterior_cin": [(944, 270, "direita", "cracha")],
    "entrada_cin": [(16, 270, "esquerda", None), (944, 270, "direita", None)],
    "hall_cin": [(124, 16, "cima", None), (16, 270, "esquerda", None),
                 (944, 270, "direita", None), (464, 524, "baixo", None)],
    "corredor1_cin": [(16, 270, "esquerda", None), (944, 270, "direita", None)],
    "jardim_interno": [(464, 16, "cima", None), (944, 270, "direita", None)],
    "corredor2_cin": [(16, 270, "esquerda", None), (944, 270, "direita", "itens")],
}

POSICOES_MINIMAPA = {
    "exterior_cin": (0, 0), "entrada_cin": (1, 0), "hall_cin": (2, 1),
    "corredor1_cin": (1, 1), "corredor2_cin": (3, 1), "jardim_interno": (2, 2),
    "grad05": (4, 1),
}

LIGACOES_MINIMAPA = [
    ("exterior_cin", "entrada_cin"), ("entrada_cin", "hall_cin"), ("hall_cin", "corredor1_cin"),
    ("hall_cin", "corredor2_cin"), ("hall_cin", "jardim_interno"),
    ("corredor1_cin", "jardim_interno"), ("corredor2_cin", "grad05"),
]

class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((960,540), pygame.SCALED)
        pygame.display.set_caption("Night Watchers")


        self.sons = Sons()


        self.relogio = pygame.time.Clock()
        self.fps = 144
        self.mostrar_fps = False
        self.tela_cheia = False
        self.aviso_texto = ""
        self.aviso_ate = 0
        self.rodando = True
        self.estado = "menu"
        self.inicio_partida = pygame.time.get_ticks()

        # inicialização das funções
        self.fonte = pygame.font.SysFont("Arial", 36)
        self.tela_morte = TelaMorte()
        self.tela_vitoria = TelaVitoria() 
        self.tela_tutorial = TelaTutorial()
        self.tela_start = TelaStart()
        self.tela_introducao = TelaIntroducao()
        self.tela_pausa = TelaPausa()
        self.tela_creditos = TelaCreditos()
        self.estado_antes_pausa = None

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

        self.sala_anterior = None
        self.salas_visitadas = set()
        self.fade_ate = 0
        self.banner_ate = 0
        self.fonte_banner = carregar_fonte("Cinzel.ttf", 34)

        self.escuridao = pygame.Surface((1920, 1080), pygame.SRCALPHA)
        self.escuridao.fill((5, 8, 20, 175))
        for raio in range(150, 0, -3):
            alfa = int(175 * (raio / 150) ** 1.6)
            pygame.draw.circle(self.escuridao, (5, 8, 20, alfa), (960, 540), raio)

        # coleta do crachá
        self.tem_cracha = False
        self.cracha = pygame.Rect(520, 300, 24, 16)

        # coleta do jornal
        self.tem_jornal = False
        self.jornal = pygame.Rect(100, 205, 28, 18)
        self.mostrar_jornal_ate = 0
        self.fonte_jornal = fonte_pixel(30)

        # coleta do smartphone
        self.smartphone_lido = False
        self.smartphone = pygame.Rect(472, 245, 16, 28)
        self.mostrar_smartphone_ate = 0
        self.fonte_smartphone = fonte_pixel(26)
        self.fonte_relogio = fonte_pixel(64)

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

        brilho_pequeno = pygame.Surface((20, 20), pygame.SRCALPHA)
        for raio in range(10, 0, -1):
            pygame.draw.circle(brilho_pequeno, (255, 215, 110, int(150 * (1 - raio / 10))), (10, 10), raio)
        self.brilho_item = pygame.transform.scale(brilho_pequeno, (60, 60))


    def reiniciar_partida(self):
        
        self.tela_morte.pode_continuar = False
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

        self.marco_zero = MarcoZero(self.tela, self.sons, self.tela_start.dificuldade())

        self.estado = "inicio"
        self.inicio_partida = pygame.time.get_ticks()

        self.catraca_bloqueada = False
        self.sala_anterior = None
        self.salas_visitadas = set()

    def recomecar_batalha(self):
        self.sons.parar("derrota")
        self.marco_zero = MarcoZero(self.tela, self.sons, self.tela_start.dificuldade())
        self.marco_zero.cutscene.ativa = False
        self.tela_morte.pode_continuar = False
        self.estado = "marco_zero"

    def preparar_estatisticas(self):
        segundos = int((pygame.time.get_ticks() - self.inicio_partida) / 1000)
        recorde, novo_recorde = self.atualizar_recorde(segundos)
        luta = self.marco_zero
        self.tela_vitoria.estatisticas = [
            ("Tempo", f"{segundos // 60:02d}:{segundos % 60:02d}"),
            ("Itens", f"{len(self.itens_coletados)}/{self.total_itens}"),
            ("Golpes", luta.golpes_acertados),
            ("Dano sofrido", luta.dano_recebido),
            ("Bloqueios", luta.bloqueios),
            ("Recorde", f"{recorde // 60:02d}:{recorde % 60:02d}" + (" NOVO!" if novo_recorde else "")),
        ]

    def atualizar_recorde(self, segundos):
        caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recorde.json")

        melhor = None
        try:
            with open(caminho, encoding="utf-8") as arquivo:
                melhor = json.load(arquivo).get("melhor_tempo")
        except (OSError, ValueError):
            pass

        if type(melhor) is not int or melhor <= 0:
            melhor = None

        if segundos <= 0:
            return(melhor if melhor is not None else 0), False

        if melhor is None or segundos < melhor:
            try:
                with open(caminho, "w", encoding="utf-8") as arquivo:
                    json.dump({"melhor_tempo": segundos}, arquivo)
            except OSError:
                return(melhor if melhor is not None else segundos), False
            
            return segundos, True

        return melhor, False

    def mostrar_aviso(self, texto, duracao):
        self.aviso_texto = texto
        self.aviso_ate = pygame.time.get_ticks() + duracao

    def desenhar_aviso(self):
        if pygame.time.get_ticks() >= self.aviso_ate:
            return

        texto = self.fonte_jornal.render(self.aviso_texto, False, (255, 230, 160))
        caixa = texto.get_rect(center=(self.tela.get_width() // 2, 30)).inflate(36, 16)
        caixa = desenhar_caixa(self.tela, caixa)
        self.tela.blit(texto, texto.get_rect(center=caixa.center))

    def alternar_tela_cheia(self):
        self.tela_cheia = not self.tela_cheia
        tentativas = [pygame.FULLSCREEN | pygame.SCALED] if self.tela_cheia else [pygame.SCALED]

        for flags in tentativas:
            try:
                nova_tela = pygame.display.set_mode((960, 540), flags)
                break
            except pygame.error:
                continue
        else:
            self.tela_cheia = not self.tela_cheia
            return

        self.tela = nova_tela
        self.marco_zero.tela = nova_tela
        self.marco_zero.cutscene.tela = nova_tela

    def salvar_captura(self):
        pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capturas")
        os.makedirs(pasta, exist_ok=True)
        nome = time.strftime("captura_%Y%m%d_%H%M%S.png")
        pygame.image.save(self.tela, os.path.join(pasta, nome))
        self.mostrar_aviso("Captura salva na pasta capturas", 2000)

    def musica_do_estado(self):
        if self.estado in ("menu", "tutorial", "introducao", "inicio"):
            return "exploracao"
        if self.estado == "marco_zero":
            if self.marco_zero.monologo_iniciado:
                return None
            return "chefe"
        if self.estado == "pausa":
            return self.sons.musica_atual
        return None

    def desenhar_coletavel(self, nome, item):
        tempo = pygame.time.get_ticks() / 1000
        flutuar = round(math.sin(tempo * 3) * 3)

        sombra = pygame.Rect(0, 0, 22 - flutuar * 2, 6)
        sombra.center = (item.centerx, item.bottom + 6)
        pygame.draw.ellipse(self.tela, (10, 8, 14), sombra)

        self.brilho_item.set_alpha(int(170 + 80 * math.sin(tempo * 4)))
        self.tela.blit(self.brilho_item, self.brilho_item.get_rect(center=item.center))

        imagem = self.imagens_itens[nome]
        self.tela.blit(imagem, imagem.get_rect(center=(item.centerx, item.centery - 4 + flutuar)))

        for k in range(3):
            fase = (tempo * 0.9 + k / 3) % 1
            if fase > 0.5:
                continue
            x = item.centerx + (-14, 15, 2)[k]
            y = item.centery - 10 - (-2, 6, 14)[k] - int(fase * 12)
            tamanho = 3 if fase < 0.25 else 2
            cor = (255, 245, 200)
            pygame.draw.rect(self.tela, cor, (x - tamanho // 2, y - tamanho * 3 // 2, tamanho, tamanho * 3))
            pygame.draw.rect(self.tela, cor, (x - tamanho * 3 // 2, y - tamanho // 2, tamanho * 3, tamanho))

    def desenhar_prompt_interacao(self):
        if self.mapa.nome != "jardim_interno" or self.smartphone_lido:
            return
        if pygame.time.get_ticks() < self.mostrar_smartphone_ate:
            return

        jogador_rect = pygame.Rect(self.jogador.posicao.x, self.jogador.posicao.y, 32, 32)
        if not jogador_rect.colliderect(self.smartphone.inflate(180, 140)):
            return

        texto = self.fonte_jornal.render("[E] Ler smartphone", False, (255, 215, 0))
        caixa = texto.get_rect(midbottom=(self.smartphone.centerx, self.smartphone.top - 14)).inflate(30, 18)
        caixa = desenhar_caixa(self.tela, caixa)
        self.tela.blit(texto, texto.get_rect(center=caixa.center))

    def desenhar_setas_saida(self):
        pulso = abs(1 - 2 * ((pygame.time.get_ticks() % 1200) / 1200))
        pontas = {
            "direita": ((8, 0), (-6, -9), (-6, 9)),
            "esquerda": ((-8, 0), (6, -9), (6, 9)),
            "cima": ((0, -8), (-9, 6), (9, 6)),
            "baixo": ((0, 8), (-9, -6), (9, -6)),
        }

        for x, y, direcao, condicao in SAIDAS.get(self.mapa.nome, []):
            liberada = True
            if condicao == "cracha":
                liberada = self.tem_cracha
            elif condicao == "itens":
                liberada = len(self.itens_coletados) == self.total_itens

            cor = (255, 215, 0) if liberada else (220, 60, 60)
            seta = pygame.Surface((24, 24), pygame.SRCALPHA)
            pontos = [(12 + dx, 12 + dy) for dx, dy in pontas[direcao]]
            pygame.draw.polygon(seta, (*cor, int(110 + 140 * pulso)), pontos)
            self.tela.blit(seta, seta.get_rect(center=(x, y)))

    def desenhar_minimapa(self):
        largura_sala, altura_sala, espaco = 24, 14, 10
        painel = pygame.Rect(0, 0, 5 * (largura_sala + espaco) - espaco + 36, 3 * (altura_sala + espaco) - espaco + 36)
        if self.mapa.nome == "hall_cin":
            painel.bottomleft = (12, self.tela.get_height() - 10)
        else:
            painel.topright = (self.tela.get_width() - 12, 10)
        painel = desenhar_caixa(self.tela, painel, DOURADO, 215)

        def retangulo(nome):
            coluna, linha = POSICOES_MINIMAPA[nome]
            return pygame.Rect(painel.x + 18 + coluna * (largura_sala + espaco),
                               painel.y + 18 + linha * (altura_sala + espaco),
                               largura_sala, altura_sala)

        for a, b in LIGACOES_MINIMAPA:
            if a in self.salas_visitadas and b in self.salas_visitadas:
                pygame.draw.line(self.tela, (150, 140, 120), retangulo(a).center, retangulo(b).center, 3)

        piscar = (pygame.time.get_ticks() // 400) % 2 == 0
        for nome in POSICOES_MINIMAPA:
            sala = retangulo(nome)
            if nome == self.mapa.nome:
                pygame.draw.rect(self.tela, (8, 6, 14), sala.inflate(4, 4))
                pygame.draw.rect(self.tela, (255, 215, 0) if piscar else (200, 150, 40), sala)
            elif nome in self.salas_visitadas:
                pygame.draw.rect(self.tela, (8, 6, 14), sala.inflate(4, 4))
                pygame.draw.rect(self.tela, (120, 125, 150), sala)
            else:
                pygame.draw.rect(self.tela, (70, 66, 90), sala, 2)

    def desenhar_banner(self):
        restante = self.banner_ate - pygame.time.get_ticks()
        if restante <= 0:
            return

        nome = NOMES_SALAS.get(self.mapa.nome, self.mapa.nome)
        alfa = 255 if restante > 600 else int(255 * restante / 600)

        texto = self.fonte_banner.render(nome, True, (240, 230, 200))
        sombra = self.fonte_banner.render(nome, True, (0, 0, 0))
        texto.set_alpha(alfa)
        sombra.set_alpha(alfa)

        centro = (self.tela.get_width() // 2, 120)
        self.tela.blit(sombra, sombra.get_rect(center=(centro[0] + 2, centro[1] + 2)))
        self.tela.blit(texto, texto.get_rect(center=centro))

    def desenhar_jornal(self):
        escurecer = pygame.Surface(self.tela.get_size(), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 150))
        self.tela.blit(escurecer, (0, 0))

        titulo = self.fonte_jornal.render("JORNAL ENCONTRADO", False, (255, 215, 0))
        placa = desenhar_caixa(self.tela, titulo.get_rect(center=(480, 92)).inflate(48, 24))
        self.tela.blit(titulo, titulo.get_rect(center=placa.center))

        papel = pygame.Rect(170, 120, 620, 330)
        pygame.draw.rect(self.tela, (20, 16, 12), papel.move(6, 6))
        pygame.draw.rect(self.tela, (232, 224, 200), papel)
        pygame.draw.rect(self.tela, (40, 32, 26), papel, 3)
        
        cabecalho = self.fonte_jornal.render("GAZETA NOTURNA  -  RECIFE", False, (40, 32, 26))
        self.tela.blit(cabecalho, cabecalho.get_rect(center=(papel.centerx, papel.top + 26)))
        pygame.draw.line(self.tela, (40, 32, 26), (papel.left + 20, papel.top + 46), (papel.right - 20, papel.top + 46), 3)
        pygame.draw.line(self.tela, (40, 32, 26), (papel.left + 20, papel.top + 52), (papel.right - 20, papel.top + 52), 1)

        linha2 = self.fonte_jornal.render("CRISE INSTITUCIONAL EM TODO O BRASIL", False, (30, 24, 20))
        linha3 = self.fonte_jornal.render("APÓS O MASSACRE DOS TRÊS PODERES", False, (150, 30, 30))
        linha2 = pygame.transform.scale(linha2, (int(linha2.get_width() * 1.25), int(linha2.get_height() * 1.25)))
        linha3 = pygame.transform.scale(linha3, (int(linha3.get_width() * 1.25), int(linha3.get_height() * 1.25)))
        self.tela.blit(linha2, linha2.get_rect(center=(papel.centerx, papel.top + 86)))
        self.tela.blit(linha3, linha3.get_rect(center=(papel.centerx, papel.top + 124)))

        pygame.draw.line(self.tela, (205, 196, 170), (papel.centerx, papel.top + 150), (papel.centerx, papel.bottom - 4), 3)

        foto = pygame.Rect(papel.left + 24, papel.top + 156, 270, 150)
        pygame.draw.rect(self.tela, (70, 64, 58), foto)
        pygame.draw.polygon(self.tela, (110, 102, 92), [
            (foto.left, foto.bottom), (foto.left + 60, foto.top + 60), (foto.left + 110, foto.top + 95),
            (foto.left + 160, foto.top + 40), (foto.right, foto.bottom)
        ])
        pygame.draw.rect(self.tela, (40, 32, 26), foto, 2)

        for k in range(9):
            y = papel.top + 162 + k * 16
            fim = papel.right - 24 - (60 if k == 8 else (k * 23) % 40)
            pygame.draw.line(self.tela, (150, 142, 124), (papel.centerx + 20, y), (fim, y), 4)

        aviso_espaco = self.fonte_smartphone.render(
            "ESPAÇO para continuar",
            False, (200, 200, 210)
        )

        self.tela.blit(
            aviso_espaco,
            aviso_espaco.get_rect(center=(480, 478))
        )

    def desenhar_smartphone(self):
        escurecer = pygame.Surface(self.tela.get_size(), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 150))
        self.tela.blit(escurecer, (0, 0))

        celular = pygame.Rect(330, 30, 300, 470)
        pygame.draw.rect(self.tela, (12, 12, 18), celular.inflate(12, 12), border_radius=36)
        pygame.draw.rect(self.tela, (70, 70, 85), celular.inflate(12, 12), 3, border_radius=36)

        tela_celular = celular.inflate(-16, -16)
        for y in range(tela_celular.top, tela_celular.bottom, 6):
            fator = (y - tela_celular.top) / tela_celular.height
            cor = (int(40 + 40 * fator), int(30 + 20 * fator), int(80 - 20 * fator))
            pygame.draw.rect(self.tela, cor, (tela_celular.left, y, tela_celular.width, 6))
        pygame.draw.rect(self.tela, (12, 12, 18), (celular.centerx - 40, tela_celular.top, 80, 14), border_radius=7)

        mensagens = [
            "SMARTPHONE DE LVN",
            "Nova mensagem de AC:",
            "Relaxa, vamos terminar",
            "o projeto ainda hoje.",
            "Estou chegando na Grad05",
            "em poucos minutos."
        ]

        dono = self.fonte_smartphone.render(mensagens[0], False, (220, 215, 235))
        self.tela.blit(dono, dono.get_rect(center=(celular.centerx, tela_celular.top + 34)))

        relogio = self.fonte_relogio.render("23:47", False, (250, 250, 255))
        self.tela.blit(relogio, relogio.get_rect(center=(celular.centerx, tela_celular.top + 92)))

        data = self.fonte_smartphone.render("Tela de bloqueio", False, (200, 195, 220))
        self.tela.blit(data, data.get_rect(center=(celular.centerx, tela_celular.top + 136)))

        cartao = pygame.Rect(tela_celular.left + 12, tela_celular.top + 170, tela_celular.width - 24, 150)
        fundo_cartao = pygame.Surface(cartao.size, pygame.SRCALPHA)
        fundo_cartao.fill((245, 245, 250, 225))
        self.tela.blit(fundo_cartao, cartao)

        pygame.draw.rect(self.tela, (60, 170, 90), (cartao.left + 12, cartao.top + 12, 22, 22), border_radius=6)
        remetente = self.fonte_smartphone.render(mensagens[1], False, (30, 30, 40))
        self.tela.blit(remetente, (cartao.left + 42, cartao.top + 10))

        y = cartao.top + 46
        for linha in mensagens[2:]:
            texto = self.fonte_smartphone.render(linha, False, (50, 50, 60))
            self.tela.blit(texto, (cartao.left + 14, y))
            y += 24

        aviso_espaco = self.fonte_smartphone.render(
            "ESPAÇO para continuar",
            False, (200, 200, 210)
        )

        self.tela.blit(
            aviso_espaco,
            aviso_espaco.get_rect(center=(celular.centerx, tela_celular.bottom - 30))
        )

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

                elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_m:
                    mudo = self.sons.alternar_mudo()
                    self.mostrar_aviso("Som desligado" if mudo else "Som ligado", 1500)

                elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F11:
                    self.alternar_tela_cheia()

                elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F12:
                    self.salvar_captura()

                elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F3:
                    self.mostrar_fps = not self.mostrar_fps

                    if not self.mostrar_fps:
                        pygame.display.set_caption("Night Watchers")

                elif self.estado == "introducao":
                    self.tela_introducao.processar_evento(evento)

                    if self.tela_introducao.finalizada:
                        self.estado = "inicio"
                        self.inicio_partida = pygame.time.get_ticks()

                elif self.estado == "menu":
                    selecao_anterior = self.tela_start.selecionada
                    dificuldade_anterior = self.tela_start.indice_dificuldade

                    acao = self.tela_start.processar_evento(evento)

                    if (self.tela_start.selecionada != selecao_anterior
                            or self.tela_start.indice_dificuldade != dificuldade_anterior):
                        self.sons.tocar("menu_navegar")

                    if acao in ("jogar", "tutorial", "sair"):
                        self.sons.tocar("menu_confirmar")

                    if acao == "jogar":
                        self.marco_zero = MarcoZero(self.tela, self.sons, self.tela_start.dificuldade())
                        self.tela_introducao.reiniciar()
                        self.estado = "introducao"
                    elif acao == "tutorial":
                        self.tela_tutorial.reiniciar()
                        self.estado = "tutorial"
                    elif acao == "sair":
                        self.rodando = False

                elif (evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE
                      and self.estado in ("inicio", "marco_zero")):
                    self.tela_pausa.abrir(self.tela)
                    self.estado_antes_pausa = self.estado
                    self.estado = "pausa"

                elif self.estado == "pausa":
                    acao = self.tela_pausa.processar_evento(evento)

                    if acao == "continuar":
                        self.estado = self.estado_antes_pausa
                    elif acao == "menu":
                        self.reiniciar_partida()
                        self.estado = "menu"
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
                        elif acao == "checkpoint":
                            self.recomecar_batalha()
                        elif acao == "sair":
                            self.rodando = False

                    elif self.estado == "creditos":
                        if self.tela_creditos.processar_evento(evento) == "voltar":
                            self.estado = "vitoria"

                    elif self.estado == "vitoria":
                        acao = self.tela_vitoria.processar_evento(evento)

                        if acao == "creditos":
                            self.tela_creditos.reiniciar()
                            self.estado = "creditos"
                        elif acao == "reiniciar":
                            self.reiniciar_partida()
                        elif acao == "sair":
                            self.rodando = False

                    elif evento.key == pygame.K_SPACE and self.estado == "inicio":
                        self.mostrar_jornal_ate = 0
                        self.mostrar_smartphone_ate = 0

                    elif evento.key == pygame.K_g:
                        self.estado = "game_over"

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

            elif self.estado == "introducao":
                self.tela_introducao.desenhar(self.tela)

            elif self.estado == "tutorial":
                self.tela_tutorial.atualizar(pygame.key.get_pressed(), dt)
                self.tela_tutorial.desenhar(self.tela)

            elif self.estado == "pausa":
                self.tela_pausa.desenhar(self.tela)

            elif self.estado == "game_over":
                self.tela_morte.desenhar(self.tela)

            elif self.estado == "vitoria":
                self.tela_vitoria.desenhar(self.tela)

            elif self.estado == "creditos":
                self.tela_creditos.desenhar(self.tela)

            elif self.estado =="cutscene_grad05":
                self.cutscene_grad05.desenhar(self.tela)

            elif self.estado == "marco_zero":
                self.marco_zero.atualizar(dt)
                self.marco_zero.desenhar()
                
                if self.marco_zero.vida_levi <= 0:
                    self.estado = "game_over"
                    self.tela_morte.pode_continuar = True
                    self.tela_morte.nova_dica()
                    self.sons.tocar("derrota")
                elif (self.marco_zero.vida_flagelo <= 0
                    and self.marco_zero.monologo_iniciado
                    and self.marco_zero.cutscene.finalizada
                    and self.marco_zero.encerramento_finalizado
                ):  
                    self.estado = "vitoria"
                    self.sons.tocar("vitoria")
                    self.preparar_estatisticas()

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
                        self.desenhar_coletavel("Crachá", self.cracha)
                    else:
                        pygame.draw.rect(
                            self.tela,
                            (255, 215, 0),
                            self.cracha
                        )

                if self.mapa.nome == "hall_cin" and not self.tem_jornal:
                    if "Jornal" in self.imagens_itens:
                        self.desenhar_coletavel("Jornal", self.jornal)
                    else:
                        pygame.draw.rect(
                            self.tela,
                            (235, 235, 235),
                            self.jornal
                        )

                if self.mapa.nome == "jardim_interno" and not self.smartphone_lido:
                    if "Smartphone" in self.imagens_itens:
                        self.desenhar_coletavel("Smartphone", self.smartphone)
                    else:
                        pygame.draw.rect(
                            self.tela, (35, 40, 55),
                            self.smartphone,
                            border_radius=4
                        )

                # Renderização do Levi in-game
                self.jogador.desenhar(self.tela)
                self.mapa.desenhar_frente(self.tela)

                if self.mapa.nome in ("exterior_cin", "entrada_cin"):
                    centro_levi = (round(self.jogador.posicao.x) + 16, round(self.jogador.posicao.y) + 8)
                    self.tela.blit(self.escuridao, (centro_levi[0] - 960, centro_levi[1] - 540))

                if self.mapa.nome != self.sala_anterior:
                    self.sala_anterior = self.mapa.nome
                    self.salas_visitadas.add(self.mapa.nome)
                    self.fade_ate = pygame.time.get_ticks() + 350
                    self.banner_ate = pygame.time.get_ticks() + 2200

                restante = self.fade_ate - pygame.time.get_ticks()
                if restante > 0:
                    escuro = pygame.Surface(self.tela.get_size())
                    escuro.fill((0, 0, 0))
                    escuro.set_alpha(int(255 * restante / 350))
                    self.tela.blit(escuro, (0, 0))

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

                    # Renderização do aviso de bloqueio
                    aviso = self.fonte_jornal.render(
                        "Você precisa coletar todos os itens antes de prosseguir!", False, (255, 110, 100)
                    )

                    caixa = aviso.get_rect(center=(480, 487)).inflate(48, 24)
                    caixa = desenhar_caixa(self.tela, caixa, (220, 70, 60))
                    self.tela.blit(aviso, aviso.get_rect(center=caixa.center))


                self.desenhar_setas_saida()
                self.desenhar_minimapa()
                self.desenhar_prompt_interacao()
                self.desenhar_banner()

                # textos do jornal
                if pygame.time.get_ticks() < self.mostrar_jornal_ate:
                
                    self.desenhar_jornal()

                # Exibição da mensagem na tela de bloqueio do smartphone
                if pygame.time.get_ticks() < self.mostrar_smartphone_ate:

                    self.desenhar_smartphone()

            self.desenhar_aviso()
            self.sons.tocar_musica(self.musica_do_estado())

            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
  jogo = Jogo()
  jogo.executar() 
  
