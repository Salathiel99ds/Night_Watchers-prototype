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
            ("Flagelo Fulgurante", "É admirável o quannto esta cidade mudou desde os tempos que eu conheci."),
            ("Levi", "Você desviou da minha pergunta."),
            ("Flagelo Fulgurante", "Você é um moleque atrevido demais pro meu gosto.") 
        ]

        # Memento mortem
        self.dialogo_final = [
            ("Flagelo Fulgurante", "Eu... Perdi..."),
            ("Flagelo Fulgurante", "Mesmo resistindo há 5 seculos, eu fui derrotado..."),
            ("Flagelo Fulgurante", "Eu fracassei em tudo, fui usado pelos governos dessa nação, eu os eliminei e nada adiantou..."),
            ("Fagelo Fulgurante", "A única coisa que posso dizer é...")
            
        ]

        self.dialogos = []

    def iniciar_dialogo(self):
        self.dialogos = self.dialogos_iniciais
        self.indice = 0
        self.ativa = True
        self.finalizada = False

    def iniciar_monologo(self):
        self.dialogos = self.dialogo_final
        self.indice = 0
        self.ativa = True
        self.finalizada = False

    def processar_evento(self, evento):
        if self.ativa and evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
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
