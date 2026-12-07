import pygame

class CutSceneMarcoZero:
    def __init__(self, tela):
        self.tela = tela

        self.fonte = pygame.font.SysFont("Arial", 22)
        self.fonte_nome = pygame.font.SysFont("Arial", 24, bold=True)

        self.cor_texto = (240, 240, 240)
        self.cor_personagem = (255, 215, 100)

        self.indice = 0
        self.ativa = False
        self.finalizada = False

        # Pré confronto definitivo
        self.dialogos_iniciais = [
            ("Levi", "Mesmo conhecendo as habilidades dele, ele ainda consegue me surpreender."),
            ("Levi", "É bom estar no seu lar mais uma vez, não é?"),
            ("Flagelo Fulgurante", "É admirável o quanto esta cidade mudou desde os tempos que eu conheci."),
            ("Levi", "Você desviou da minha pergunta."),
            ("Flagelo Fulgurante", "Você é um moleque atrevido demais pro meu gosto.") 
        ]

        # Memento mortem
        self.dialogo_final = [
            ("Flagelo Fulgurante", "Eu... perdi..."),
            ("Flagelo Fulgurante", "Mesmo resistindo há cinco séculos, eu fui derrotado..."),
            ("Flagelo Fulgurante", "Eu fracassei em tudo, fui usado pelos governos dessa nação. Mesmo eliminando aqueles bastardos, nada adiantou..."),
            ("Flagelo Fulgurante", "Perante as eras, minha fúria se confundiu com as instituições e a sociedade desta terra... contudo..."),
            ("Flagelo Fulgurante", "Os Pivôs americano, persa, turco e chinês... apesar das contradições de suas respectivas nações, conseguiram encontrar motivos para se orgulharem de suas civilizações."),
            ("Flagelo Fulgurante", "Enquanto eu criei um rastro de morticínio e devastação por crer que sua dissolução seria mais benéfica."),
            ("Flagelo Fulgurante", "Pedro...  mesmo destronado e exilado, ainda desejou paz e prosperidade a essa terra antes da morte chegar."),
            ("Flagelo Fulgurante", "Agora a catástrofe já foi consumada. Se ainda tiver uma segunda chance de viver no pós-vida, eu ainda vou querer saber das consequências resultantes desta vida que tive."),
            ("Flagelo Fulgurante", "A única coisa que posso dizer é...")
            
        ]

        self.dialogos = []

        self.monologo = False
        self.encerramento_ate = 0

        self.fonte_monologo = pygame.font.SysFont(
            "Georgia", 30, italic=True
        )

    def iniciar_dialogo(self):
        self.dialogos = self.dialogos_iniciais
        self.indice = 0
        self.ativa = True
        self.finalizada = False
        self.monologo = False

    def iniciar_monologo(self):
        self.dialogos = self.dialogo_final
        self.indice = 0
        self.ativa = True
        self.finalizada = False
        self.monologo = True

    def processar_evento(self, evento):
        if self.encerramento_ate > 0:
            return
        
        if self.ativa and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:

                if self.monologo and self.indice == len(self.dialogos) - 1:
                    self.encerramento_ate = pygame.time.get_ticks() + 1400
                    return

                self.indice += 1

                if self.indice >= len(self.dialogos):
                    self.ativa = False
                    self.finalizada = True
                   
    def quebrar_texto(self, texto, largura_maxima):
        palavras = texto.split()
        linhas = []
        linha = ""

        for palavra in palavras:
            tentativa = (linha + " " + palavra).strip()

            if self.fonte.size(tentativa)[0] > largura_maxima:
                linhas.append(linha)
                linha = palavra
            else:
                linha = tentativa

        if linha:
            linhas.append(linha)

        return linhas

    def desenhar(self):
        if self.ativa:
            largura, altura = self.tela.get_size()

            if self.encerramento_ate > 0:
                self.tela.fill((12, 10, 15))

                if pygame.time.get_ticks() >= self.encerramento_ate:
                    self.encerramento_ate = 0
                    self.ativa = False
                    self.finalizada = True

                return

            # Monologo Psicologico
            if self.monologo:
                self.tela.fill((12, 10, 15))

                fala = self.dialogos[self.indice][1]

                palavras = fala.split()
                linhas = []
                linha = ""

                for palavra in palavras:
                    teste = (linha + " " + palavra).strip()

                    if self.fonte_monologo.size(teste)[0] <= largura - 160:
                        linha = teste
                    else:
                        linhas.append(linha)
                        linha = palavra

                if linha:
                    linhas.append(linha)

                escapamento = 42
                y = altura // 2 - len(linhas) * escapamento // 2

                for linha in linhas:
                    texto = self.fonte_monologo.render(
                        linha, True, (210, 200, 185)
                    )

                    self.tela.blit(
                        texto,
                        texto.get_rect(center=(largura // 2, y))
                    )

                    y += escapamento

                aviso = self.fonte.render(
                    "Pressione ESPAÇO para continuar...",
                    True, (100, 100, 100)
                )

                self.tela.blit(
                    aviso,
                    aviso.get_rect(center=(largura // 2, altura - 40))
                )

                return

            caixa = pygame.Rect(
                20, altura - 170, largura - 40, 150
            )

            pygame.draw.rect(self.tela, (15, 15, 20), caixa)
            pygame.draw.rect(self.tela, self.cor_personagem, caixa, 2)

            nome, fala = self.dialogos[self.indice]

            texto_nome = self.fonte_nome.render(nome, True, self.cor_personagem)

            self.tela.blit(texto_nome, (40, altura - 155))
            
            linhas = self.quebrar_texto(fala, largura - 80)

            y = altura - 120

            for linha in linhas:
                texto = self.fonte.render(linha, True, self.cor_texto)
                self.tela.blit(texto, (40, y))
                y += 26

            aviso = self.fonte.render("Pressione ESPAÇO para continuar...", True, self.cor_texto)

            self.tela.blit(aviso, (largura - aviso.get_width() - 40, altura - 50))
