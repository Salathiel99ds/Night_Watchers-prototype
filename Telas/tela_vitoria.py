import pygame

class TelaVitoria:
    def __init__(self): #iniciar e guarda no objeto 
        self.fonte_titulo = pygame.font.SysFont("Georgia", 72)
        self.fonte_texto = pygame.font.SysFont("Georgia", 26)

    def desenhar(self, tela):
        largura, altura = tela.get_size()

        # cores
        cor_fundo = (15, 18, 28)
        cor_titulo = (255, 215, 0)
        cor_texto = (235, 235, 235)
        cor_texto2 = (210, 210, 210)
        cor_detalhe = (196, 164, 96)

        tela.fill(cor_fundo)

        #margem
        margem_x = 20
        margem_y = 20
        largura_moldura = largura - 40
        altura_moldura = altura - 40

        pygame.draw.rect(
            tela,
            cor_detalhe,
            (margem_x, margem_y, largura_moldura, altura_moldura),
            2
        )

        # título
        titulo = self.fonte_titulo.render(
            "VOCÊ VENCEU!", True, cor_titulo
        )
        tela.blit(
            titulo,
            titulo.get_rect(center=(largura // 2, 180))
        )

        # linha decorativa
        pygame.draw.line(
            tela,
            cor_detalhe,
            (largura // 2 - 180, 245),
            (largura // 2 + 180, 245),
            2
        )

        # textos
        mensagem = self.fonte_texto.render(
            "Você concluiu sua missão!", True, cor_texto
        )
        reiniciar = self.fonte_texto.render(
            "Pressione R para jogar novamente.", True, cor_texto2
        )
        sair = self.fonte_texto.render(
            "Pressione ESC para sair.", True, cor_texto2
        )

        tela.blit(
            mensagem,
            mensagem.get_rect(center=(largura // 2, 300))
        )
        tela.blit(
            reiniciar,
            reiniciar.get_rect(center=(largura // 2, 380))
        )
        tela.blit(
            sair,
            sair.get_rect(center=(largura // 2, 420))
        )
    def processar_evento(self, evento):
        if evento.type == pygame.KEYDOWN: #caso o evento seja uma tecla pressionada
            if evento.key == pygame.K_r: #caso o evento seja a tecla r
                return "reiniciar"
            elif evento.key == pygame.K_ESCAPE:
                return "sair"
        return ""
