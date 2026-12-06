import pygame


class TelaMorte:
  def __init__(self):
    self.fonte_titulo = pygame.font.SysFont("Georgia", 72)
    self.fonte_texto = pygame.font.SysFont("Georgia", 26)
    self.fonte_opcoes = pygame.font.SysFont("Arial", 22)
  
  def desenhar(self, tela):
    largura, altura = tela.get_size()
    centro = largura // 2
    
    tela.fill((12,10,15))

    # Moldura
    pygame.draw.rect(
      tela,
      (100, 75, 40),
      (20, 20, largura - 40, altura - 40),
      2
    )

    # Titulo
    titulo = self.fonte_titulo.render(
      "VOCÊ PERECEU", True, (175, 35, 45)
    )

    tela.blit(
      titulo,
      titulo.get_rect(center=(centro, altura // 2 - 100))
    )

    # Linha decorativa
    pygame.draw.line(
      tela,
      (160, 120, 60),
      (centro - 250, altura // 2 - 40),
      (centro + 250, altura // 2 - 40),
      2
    )

    mensagem = self.fonte_texto.render(
    "Levi foi morto.", True, (210, 200, 185)
    )

    tela.blit(
      mensagem,
      mensagem.get_rect(center=(centro, altura // 2))
    )
    
    reiniciar = self.fonte_texto.render(
    "[ R ] para tentar mais uma vez", True, (215, 180, 200)
    )
    
    sair = self.fonte_texto.render(
    "[ ESC ] sair do jogo", True, (150, 150, 150)
    )

    tela.blit(
      reiniciar, 
      reiniciar.get_rect(center=(centro, altura // 2 + 95))
    )

    tela.blit(
      sair,
      sair.get_rect(center=(centro, altura // 2 + 135))
    )

  def processar_evento(self, evento):
    if evento.type == pygame.KEYDOWN:
      if evento.key == pygame.K_r:
        return "reiniciar"
      
      elif evento.key == pygame.K_ESCAPE:
        return "sair"
    
    return ""
    
    
    
