import pygame

from Telas.cenario_noturno import carregar_fonte

ESCALA = 3

DOURADO = (214, 170, 80)
DOURADO_ESCURO = (120, 86, 40)
FUNDO_CIMA = (28, 26, 52)
FUNDO_BAIXO = (12, 12, 26)

BAYER = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)

caixas_prontas = {}


def fonte_pixel(tamanho):
    return carregar_fonte("VT323-Regular.ttf", tamanho)


def misturar(cor1, cor2, fator):
    return tuple(int(a + (b - a) * fator) for a, b in zip(cor1, cor2))


def criar_caixa(largura, altura, borda=DOURADO, alfa=240):
    chave = (largura, altura, borda, alfa)
    if chave in caixas_prontas:
        return caixas_prontas[chave]

    w = max(8, largura // ESCALA)
    h = max(8, altura // ESCALA)
    pequena = pygame.Surface((w, h), pygame.SRCALPHA)

    for y in range(h):
        fator = y / max(1, h - 1)
        for x in range(w):
            limite = BAYER[y % 4][x % 4] / 16
            cor = FUNDO_BAIXO if fator > limite else FUNDO_CIMA
            pequena.set_at((x, y), cor + (alfa,))

    escura = misturar(borda, (0, 0, 0), 0.45)

    pygame.draw.rect(pequena, (8, 6, 14), (0, 0, w, h), 1)
    pygame.draw.rect(pequena, borda, (1, 1, w - 2, h - 2), 1)
    pygame.draw.rect(pequena, escura, (2, 2, w - 4, h - 4), 1)
    pygame.draw.line(pequena, (60, 56, 100), (3, 3), (w - 4, 3))

    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        pequena.set_at((x, y), (0, 0, 0, 0))

    for cx, cy in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            pequena.set_at((cx + dx, cy + dy), misturar(borda, (255, 255, 255), 0.35))
        pequena.set_at((cx, cy), (255, 240, 200))

    caixa = pygame.transform.scale(pequena, (w * ESCALA, h * ESCALA))
    caixas_prontas[chave] = caixa
    return caixa


def desenhar_caixa(tela, retangulo, borda=DOURADO, alfa=240):
    retangulo = pygame.Rect(retangulo)
    caixa = criar_caixa(retangulo.width, retangulo.height, borda, alfa)
    tela.blit(caixa, retangulo.topleft)
    return pygame.Rect(retangulo.topleft, caixa.get_size())


def desenhar_tecla(tela, x, y, tecla, fonte, cor=DOURADO):
    texto = fonte.render(tecla, False, (30, 24, 20))
    largura = max(34, texto.get_width() + 18)
    corpo = pygame.Rect(x, y, largura, 34)

    pygame.draw.rect(tela, (8, 6, 14), corpo.inflate(6, 6))
    pygame.draw.rect(tela, misturar(cor, (0, 0, 0), 0.45), corpo)
    pygame.draw.rect(tela, cor, (corpo.x, corpo.y, corpo.width, corpo.height - 6))
    pygame.draw.rect(tela, misturar(cor, (255, 255, 255), 0.45), (corpo.x, corpo.y, corpo.width, 3))
    tela.blit(texto, texto.get_rect(center=(corpo.centerx, corpo.centery - 3)))
    return corpo


def desenhar_comando(tela, x, y, tecla, descricao, fonte, cor_texto=(235, 228, 210), cor=DOURADO):
    corpo = desenhar_tecla(tela, x, y, tecla, fonte, cor)
    texto = fonte.render(descricao, False, cor_texto)
    tela.blit(texto, (corpo.right + 12, corpo.centery - texto.get_height() // 2 - 2))
    return corpo.right + 12 + texto.get_width()


def largura_comando(tecla, descricao, fonte):
    return max(34, fonte.size(tecla)[0] + 18) + 12 + fonte.size(descricao)[0]


def desenhar_barra_vida(tela, x, y, nome, vida, cor, fonte, largura=240, maximo=100):
    painel = desenhar_caixa(tela, (x, y, largura + 36, 66), cor, 235)
    texto = fonte.render(nome, False, (240, 232, 215))
    tela.blit(texto, (painel.x + 18, painel.y + 8))

    barra = pygame.Rect(painel.x + 18, painel.y + 38, largura, 15)
    pygame.draw.rect(tela, (8, 6, 14), barra.inflate(4, 4))
    pygame.draw.rect(tela, (40, 34, 50), barra)
    cheio = barra.copy()
    cheio.width = int(barra.width * max(vida, 0) / maximo)
    pygame.draw.rect(tela, cor, cheio)
    pygame.draw.rect(tela, misturar(cor, (255, 255, 255), 0.4), (cheio.x, cheio.y, cheio.width, 4))
    for marca in range(1, 10):
        mx = barra.x + barra.width * marca // 10
        pygame.draw.line(tela, (8, 6, 14), (mx, barra.y), (mx, barra.bottom - 1))

    numero = fonte.render(f"{max(vida, 0)}", False, misturar(cor, (255, 255, 255), 0.5))
    tela.blit(numero, numero.get_rect(topright=(painel.right - 18, painel.y + 8)))
    return painel
