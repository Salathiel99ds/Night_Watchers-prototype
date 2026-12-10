import math
import random
import pygame
from Telas.cenario_noturno import carregar_fonte, carregar_sprite
from Telas.caixas import desenhar_comando, fonte_pixel, largura_comando


DICAS = [
    "Dica: segure K para defender; cada defesa gasta uma carga de FTLL.",
    "Dica: quando o Flagelo para na sua frente, o martelo está vindo.",
    "Dica: o Sign (J) só acerta quando o Levi está colado no Flagelo.",
    "Dica: ao zerar a forma humana, o Flagelo desperta na fase vampírica.",
    "Dica: na fase vampírica, só o Barricades (L) termina a luta.",
    "Dica: Levi com até 10 de vida e Flagelo até 25? Aperte L e martele o ESPAÇO.",
    "Dica: defendendo, o Levi anda mais devagar.",
    "Dica: defenda bem na hora do golpe para atordoar o Flagelo e contra-atacar.",
]


class TelaMorte:
  def __init__(self):
    self.fonte_titulo = carregar_fonte("CinzelDecorative-Bold.ttf", 66)
    self.fonte_texto = fonte_pixel(32)
    self.fonte_opcoes = fonte_pixel(26)

    self.pode_continuar = False

    self.fonte_dica = fonte_pixel(24)
    self.dica = random.choice(DICAS)

    self.levi = carregar_sprite(("personagens", "levi", "parado", "leste", "0.png"), 3)
    if self.levi:
      self.levi = self.levi.subsurface(self.levi.get_bounding_rect()).copy()
      self.levi = pygame.transform.rotate(self.levi, 90)

    self.brilho = pygame.Surface((640, 360), pygame.SRCALPHA)
    for raio in range(300, 0, -15):
      alfa = int(28 * (1 - raio / 300)) + 2
      pygame.draw.ellipse(self.brilho, (120, 10, 20, alfa), (320 - raio, 180 - raio * 3 // 5, raio * 2, raio * 6 // 5))

  def nova_dica(self):
    self.dica = random.choice(DICAS)

  def desenhar(self, tela):
    largura, altura = tela.get_size()
    centro = largura // 2
    tempo = pygame.time.get_ticks() / 1000
    
    tela.fill((12,10,15))
    tela.blit(self.brilho, self.brilho.get_rect(center=(centro, 250)))

    for k in range(40):
      x = 30 + (k * 131) % (largura - 60)
      y = 30 + (tempo * (14 + k % 4 * 5) + k * 41) % (altura - 60)
      x += int(math.sin(tempo * 1.5 + k) * 10)
      cor = (90, 70, 75) if k % 3 else (170, 60, 50)
      pygame.draw.rect(tela, cor, (x, y, 3, 3))

    chao = pygame.Rect(0, 0, 300, 40)
    chao.center = (centro, 268)
    pygame.draw.ellipse(tela, (34, 16, 22), chao)
    pygame.draw.ellipse(tela, (58, 22, 30), chao.inflate(-80, -16))
    if self.levi:
      tela.blit(self.levi, self.levi.get_rect(midbottom=(centro, chao.centery + 10)))

    # Titulo
    pulso = int(25 * math.sin(tempo * 2))
    sombra = self.fonte_titulo.render("VOCÊ PERECEU", True, (40, 6, 10))
    titulo = self.fonte_titulo.render("VOCÊ PERECEU", True, (175 + pulso, 35, 45))
    tela.blit(sombra, sombra.get_rect(center=(centro + 4, 100)))
    tela.blit(titulo, titulo.get_rect(center=(centro, 96)))

    # Linha decorativa
    pygame.draw.line(tela, (160, 120, 60), (centro - 250, 146), (centro - 16, 146), 2)
    pygame.draw.line(tela, (160, 120, 60), (centro + 16, 146), (centro + 250, 146), 2)
    pygame.draw.polygon(tela, (175, 35, 45), [(centro, 139), (centro + 7, 146), (centro, 153), (centro - 7, 146)])

    mensagem = self.fonte_texto.render("Levi foi morto.", False, (210, 200, 185))
    tela.blit(mensagem, mensagem.get_rect(center=(centro, 318)))

    dica = self.fonte_dica.render(self.dica, False, (170, 150, 135))
    tela.blit(dica, dica.get_rect(center=(centro, 356)))

    opcoes = [("R", "Tentar mais uma vez"), ("ESC", "Sair do jogo")]
    if self.pode_continuar:
      opcoes.insert(0, ("C", "Recomeçar a luta"))

    espaco = 28
    total = sum(largura_comando(tecla, texto, self.fonte_opcoes) for tecla, texto in opcoes) + espaco * (len(opcoes) - 1)
    x = centro - total // 2
    for tecla, texto in opcoes:
      desenhar_comando(tela, x, 400, tecla, texto, self.fonte_opcoes, (225, 215, 200), (200, 160, 110))
      x += largura_comando(tecla, texto, self.fonte_opcoes) + espaco

  def processar_evento(self, evento):
    if evento.type == pygame.KEYDOWN:
      if evento.key == pygame.K_r:
        return "reiniciar"

      elif evento.key == pygame.K_c and self.pode_continuar:
        return "checkpoint"

      elif evento.key == pygame.K_ESCAPE:
        return "sair"
    
    return ""
    
    