import math
import os
import sys
from PIL import Image

PASTA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets", "imagens", "efeitos"
)

ESCALA = 3
CONTORNO = (14, 12, 26, 255)


def ponto(img, x, y, cor):
    if 0 <= x < img.width and 0 <= y < img.height:
        img.putpixel((x, y), cor if len(cor) == 4 else cor + (255,))


def contornar(img, cor=CONTORNO):
    saida = img.copy()
    for y in range(img.height):
        for x in range(img.width):
            if img.getpixel((x, y))[3] > 0:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < img.width and 0 <= ny < img.height and img.getpixel((nx, ny))[3] > 120:
                    saida.putpixel((x, y), cor)
                    break
    return saida


def ampliar(img, escala=ESCALA):
    return img.resize((img.width * escala, img.height * escala), Image.NEAREST)


def espada():
    img = Image.new("RGBA", (31, 11), (0, 0, 0, 0))
    meio = 5

    ouro = (232, 184, 64)
    ouro_claro = (255, 232, 140)
    ouro_escuro = (150, 100, 30)

    for x, y, c in ((1, 4, ouro_escuro), (1, 5, ouro), (1, 6, ouro_escuro), (2, 4, ouro), (2, 5, ouro_claro),
                    (2, 6, ouro), (3, 5, ouro_escuro), (0, 5, ouro_escuro)):
        ponto(img, x, y, c)
    ponto(img, 2, 5, (90, 170, 255))

    for x in range(4, 9):
        for y in (4, 5, 6):
            escuro = (x + y) % 2 == 0
            ponto(img, x, y, (28, 34, 70) if escuro else (54, 66, 120))
        ponto(img, x, 4, (70, 84, 140) if x % 2 else (54, 66, 120))

    for y in range(1, 10):
        ponto(img, 9, y, ouro if 2 < y < 8 else ouro_escuro)
    for y in range(0, 11):
        cor = ouro_claro if y in (0, 10) else ouro
        if y in (4, 5, 6):
            cor = ouro_escuro
        ponto(img, 10, y, cor)
    ponto(img, 11, 0, ouro_claro)
    ponto(img, 11, 10, ouro_claro)
    ponto(img, 9, 5, (90, 170, 255))

    for x in range(11, 28):
        ponto(img, x, 4, (236, 242, 250))
        ponto(img, x, 5, (176, 186, 204))
        ponto(img, x, 6, (130, 205, 255))
        if 13 <= x <= 24:
            ponto(img, x, 5, (120, 130, 152))
    for x in range(12, 17):
        ponto(img, x, 5, (40, 100, 200) if x % 2 else (240, 246, 255))

    ponto(img, 28, 4, (236, 242, 250))
    ponto(img, 28, 5, (190, 225, 255))
    ponto(img, 29, 5, (240, 250, 255))
    ponto(img, 28, 6, (130, 205, 255))

    return ampliar(contornar(img), 2)


def rastro(quadro, total=4):
    tamanho = 36
    img = Image.new("RGBA", (tamanho, tamanho), (0, 0, 0, 0))
    centro = tamanho / 2 - 0.5
    fim = -70 + 140 * min(1, (quadro + 1) / (total - 1))
    sumir = max(0, quadro - (total - 2)) * 0.55

    for y in range(tamanho):
        for x in range(tamanho):
            dx, dy = x - centro, y - centro
            distancia = math.hypot(dx, dy)
            angulo = math.degrees(math.atan2(dy, dx))
            if not (-70 <= angulo <= fim):
                continue
            perto_fim = 1 - (fim - angulo) / 140
            if 12 <= distancia <= 16.5:
                if 14 <= distancia <= 15.5:
                    cor = (255, 255, 255)
                    alfa = 235
                else:
                    cor = (130, 205, 255)
                    alfa = 170
                alfa = int(alfa * (0.35 + 0.65 * perto_fim) * (1 - sumir))
                if alfa > 10:
                    ponto(img, x, y, cor + (alfa,))
    return ampliar(img)


if __name__ == "__main__":
    pasta = sys.argv[1] if len(sys.argv) > 1 else PASTA
    os.makedirs(os.path.join(pasta, "rastro"), exist_ok=True)

    espada().save(os.path.join(pasta, "espada.png"))
    for quadro in range(4):
        rastro(quadro).save(os.path.join(pasta, "rastro", f"{quadro}.png"))

    print("ok")
