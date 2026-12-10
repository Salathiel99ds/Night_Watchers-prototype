import math
import os
import pygame

from Telas.caixas import DOURADO, ESCALA, desenhar_caixa, misturar

PASTA_PERSONAGENS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets", "imagens", "personagens"
)

def desenhar_nome(tela, x, y, nome, cor, fonte):
    texto = fonte.render(nome, False, cor)
    largura = texto.get_width() + 48
    altura = 36

    placa = desenhar_caixa(tela, (x, y, largura, altura), cor, 250)
    pygame.draw.rect(tela, cor, (placa.x + 12, placa.centery - 3, 6, 6))

    sombra = fonte.render(nome, False, (0, 0, 0))
    tela.blit(sombra, (placa.x + 25, placa.centery - texto.get_height() // 2 + 2))
    tela.blit(texto, (placa.x + 24, placa.centery - texto.get_height() // 2))
    return placa


def desenhar_seta(tela, x, y, cor=DOURADO):
    deslocamento = int(abs(math.sin(pygame.time.get_ticks() / 180)) * 4)
    for linha in range(3):
        largura = (3 - linha) * 2 - 1
        pygame.draw.rect(
            tela, cor,
            (x - largura * ESCALA // 2, y + deslocamento + linha * ESCALA, largura * ESCALA, ESCALA)
        )


def desenhar_retrato(tela, retangulo, retrato, cor):
    moldura = desenhar_caixa(tela, retangulo, cor, 255)
    dentro = moldura.inflate(-18, -18)
    pygame.draw.rect(tela, misturar(cor, (10, 10, 20), 0.78), dentro)

    for y in range(dentro.top, dentro.bottom, 6):
        pygame.draw.line(tela, misturar(cor, (10, 10, 20), 0.7), (dentro.left, y), (dentro.right - 1, y))

    if retrato:
        tela.set_clip(dentro)
        tela.blit(retrato, retrato.get_rect(midbottom=(dentro.centerx, dentro.bottom + 2)))
        tela.set_clip(None)

    return moldura


def quebrar_linhas(texto, fonte, largura_maxima):
    palavras = texto.split()
    linhas = []
    linha = ""

    for palavra in palavras:
        tentativa = (linha + " " + palavra).strip()

        if fonte.size(tentativa)[0] > largura_maxima and linha:
            linhas.append(linha)
            linha = palavra
        else:
            linha = tentativa

    if linha:
        linhas.append(linha)

    return linhas


def escrever_linhas(tela, linhas, x, y, fonte, cor, espaco):
    for linha in linhas:
        sombra = fonte.render(linha, False, (0, 0, 0))
        tela.blit(sombra, (x + 2, y + 2))
        texto = fonte.render(linha, False, cor)
        tela.blit(texto, (x, y))
        y += espaco


def retrato_do_sprite(caminho, lado_cabeca, tamanho=96):
    if not os.path.exists(caminho):
        return None

    imagem = pygame.image.load(caminho)
    if pygame.display.get_surface() is not None:
        imagem = imagem.convert_alpha()

    corpo = imagem.get_bounding_rect()
    soma = 0
    total = 0
    for y in range(corpo.top, corpo.top + lado_cabeca // 2):
        for x in range(corpo.left, corpo.right):
            if imagem.get_at((x, y))[3] > 0:
                soma += x
                total += 1
    centro = soma // total if total else corpo.centerx

    cabeca = pygame.Rect(0, 0, lado_cabeca, lado_cabeca)
    cabeca.midtop = (centro, corpo.top)
    cabeca = cabeca.clip(imagem.get_rect())
    recorte = imagem.subsurface(cabeca).copy()

    escala = tamanho / lado_cabeca
    return pygame.transform.scale(
        recorte, (int(recorte.get_width() * escala), int(recorte.get_height() * escala))
    )


def carregar_imagem(caminho, escala=ESCALA):
    if not os.path.exists(caminho):
        return None

    imagem = pygame.image.load(caminho)
    if pygame.display.get_surface() is not None:
        imagem = imagem.convert_alpha()

    imagem = imagem.subsurface(imagem.get_bounding_rect()).copy()
    return pygame.transform.scale(
        imagem, (int(imagem.get_width() * escala), int(imagem.get_height() * escala))
    )


def carregar_retratos(tamanho=108):
    retratos = {
        "LEVI": retrato_do_sprite(
            os.path.join(PASTA_PERSONAGENS, "levi", "parado", "sul", "0.png"), 32, tamanho),
        "FLAGELO FULGURANTE": retrato_do_sprite(
            os.path.join(PASTA_PERSONAGENS, "flagelo", "humano", "parado", "0.png"), 48, tamanho),
    }

    pasta = os.path.join(PASTA_PERSONAGENS, "estudantes")
    for nome in ("PV", "MJ", "AH", "SM", "LVN", "AC"):
        retratos[nome] = carregar_imagem(
            os.path.join(pasta, nome.lower() + "_retrato.png"), max(1, tamanho // 32)
        )

    return retratos
