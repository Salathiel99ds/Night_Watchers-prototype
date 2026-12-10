import os
import sys
from PIL import Image

PASTA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets", "imagens", "personagens", "estudantes"
)

CONTORNO = (22, 16, 26, 255)


def tom(cor, fator):
    return tuple(max(0, min(255, int(c * fator))) for c in cor[:3]) + (255,)


def ponto(img, x, y, cor):
    if 0 <= x < img.width and 0 <= y < img.height:
        img.putpixel((x, y), cor if len(cor) == 4 else cor + (255,))


def ret(img, x, y, w, h, cor):
    for j in range(y, y + h):
        for i in range(x, x + w):
            ponto(img, i, j, cor)


def oval(img, cx, cy, rx, ry, cor, sombra=None):
    for j in range(cy - ry, cy + ry + 1):
        for i in range(cx - rx, cx + rx + 1):
            dx = (i - cx + 0.5) / (rx + 0.5)
            dy = (j - cy + 0.5) / (ry + 0.5)
            if dx * dx + dy * dy <= 1:
                c = cor
                if sombra and dx > 0.35:
                    c = sombra
                ponto(img, i, j, c)


def contornar(img):
    saida = img.copy()
    for y in range(img.height):
        for x in range(img.width):
            if img.getpixel((x, y))[3] > 0:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < img.width and 0 <= ny < img.height and img.getpixel((nx, ny))[3] > 0:
                    saida.putpixel((x, y), CONTORNO)
                    break
    return saida


def cabelo(img, cx, cy, rx, ry, estilo, cor, comprido_ate, grisalho=None):
    escuro = tom(cor, 0.7)
    claro = grisalho + (255,) if grisalho else tom(cor, 1.35)

    if estilo == "raspado":
        for i in range(cx - rx, cx + rx + 1):
            ponto(img, i, cy - ry, escuro)
            if abs(i - cx) < rx:
                ponto(img, i, cy - ry - 1, escuro)
        return

    for j in range(cy - ry - 2, cy - ry // 3):
        for i in range(cx - rx - 1, cx + rx + 2):
            dx = (i - cx + 0.5) / (rx + 1.5)
            dy = (j - cy + 0.5) / (ry + 2.5)
            if dx * dx + dy * dy <= 1:
                ponto(img, i, j, cor if (i + j) % 5 else (claro if grisalho else escuro))

    for i in range(cx - rx + 1, cx + 1, 2):
        ponto(img, i, cy - ry - 1, claro)

    franja = cy - ry // 3
    for i in range(cx - rx, cx + rx + 1):
        if (i - cx) % 3 != 1:
            ponto(img, i, franja, cor)

    if estilo in ("longo", "cacheado"):
        for j in range(cy - ry // 3, comprido_ate):
            largura = 2 if estilo == "longo" else 3
            for k in range(largura):
                ponto(img, cx - rx - 1 + k, j, cor if (j + k) % 4 else escuro)
                ponto(img, cx + rx + 1 - k, j, escuro if (j + k) % 4 else cor)
        if estilo == "cacheado":
            for j in range(cy - ry - 3, comprido_ate, 2):
                ponto(img, cx - rx - 2, j, cor)
                ponto(img, cx + rx + 2, j + 1, escuro)
            for i in range(cx - rx, cx + rx + 1, 2):
                ponto(img, i, cy - ry - 3, cor)

    if estilo == "coque":
        oval(img, cx, cy - ry - 3, 3, 2, cor, escuro)
        ponto(img, cx - 1, cy - ry - 4, claro)


def rosto(img, cx, cy, p, olhos_fechados=False, pequeno=False):
    pele = p["pele"]
    sombra = tom(pele, 0.82)
    if pequeno:
        oval(img, cx, cy, 4, 5, pele, sombra)
    else:
        oval(img, cx, cy, 7, 8, pele, sombra)

    if pequeno:
        y = cy
        if olhos_fechados:
            ponto(img, cx - 2, y, CONTORNO)
            ponto(img, cx + 2, y, CONTORNO)
        else:
            ponto(img, cx - 2, y, (30, 26, 34))
            ponto(img, cx + 2, y, (30, 26, 34))
        ponto(img, cx, y + 3, tom(pele, 0.6))
        if p.get("oculos"):
            ponto(img, cx - 2, y - 1, (180, 185, 195) if p.get("oculos") == "finos" else (60, 60, 70))
            ponto(img, cx + 2, y - 1, (180, 185, 195) if p.get("oculos") == "finos" else (60, 60, 70))
        if p.get("expressao") == "sorriso":
            ponto(img, cx - 1, y + 2, (250, 248, 240))
            ponto(img, cx + 1, y + 2, (250, 248, 240))
        return

    y = cy + 1
    sobrancelha = tom(p["cabelo"], 0.8)
    for lado in (-1, 1):
        x = cx + lado * 3
        ret(img, x - 1, y - 3, 3, 1, sobrancelha)
        if olhos_fechados:
            ret(img, x - 1, y, 3, 1, (40, 30, 30))
        elif p.get("expressao") == "sorriso":
            ret(img, x - 1, y - 1, 3, 1, (40, 30, 30))
            ponto(img, x - 1, y, tom(pele, 0.75))
            ponto(img, x + 1, y, tom(pele, 0.75))
        else:
            ret(img, x - 1, y - 1, 2, 2, (250, 250, 250))
            ret(img, x if lado < 0 else x - 1, y - 1, 1, 2, p.get("olho", (40, 30, 30)))
            ponto(img, x - 1 if lado < 0 else x, y - 1, (255, 255, 255))
        if p.get("oculos") == "finos":
            for i in range(x - 2, x + 2):
                ponto(img, i, y - 2, (190, 195, 205))
            ponto(img, x - 2, y + 1, (215, 220, 230))
            ponto(img, x + 1, y + 1, (215, 220, 230))
        elif p.get("oculos"):
            for i in range(x - 2, x + 2):
                ponto(img, i, y - 2, (40, 40, 50))
                ponto(img, i, y + 1, (40, 40, 50))
            ponto(img, x - 2, y - 1, (40, 40, 50))
            ponto(img, x - 2, y, (40, 40, 50))
            ponto(img, x + 1, y - 1, (40, 40, 50))
            ponto(img, x + 1, y, (40, 40, 50))
    if p.get("oculos") == "finos":
        ponto(img, cx, y - 2, (190, 195, 205))
        ponto(img, cx - 6, y - 2, (190, 195, 205))
        ponto(img, cx + 6, y - 2, (190, 195, 205))
    elif p.get("oculos"):
        ponto(img, cx, y - 1, (40, 40, 50))

    ponto(img, cx, y + 2, sombra)
    boca = tom(pele, 0.55)
    if p.get("expressao") == "sorriso":
        ret(img, cx - 3, y + 3, 7, 1, tom(pele, 0.6))
        ret(img, cx - 2, y + 4, 5, 1, (250, 248, 240))
        ret(img, cx - 1, y + 5, 3, 1, tom(pele, 0.6))
        ponto(img, cx - 4, y + 2, tom(pele, 0.75))
        ponto(img, cx + 4, y + 2, tom(pele, 0.75))
    elif p.get("expressao") == "medo":
        ret(img, cx - 1, y + 4, 2, 2, (90, 30, 40))
    elif p.get("expressao") == "firme":
        ret(img, cx - 1, y + 4, 3, 1, boca)
    else:
        ret(img, cx - 1, y + 4, 2, 1, boca)

    ponto(img, cx - 5, y + 2, tom(pele, 1.08))
    ponto(img, cx + 5, y + 2, tom(pele, 0.9))


def retrato(p):
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    roupa = p["roupa"]
    escura = tom(roupa, 0.72)
    clara = tom(roupa, 1.2)

    for j in range(23, 32):
        meia = 8 + (j - 23)
        meia = min(meia, 14)
        for i in range(16 - meia, 16 + meia):
            c = roupa
            if i < 16 - meia + 2:
                c = clara
            elif i > 16 + meia - 4:
                c = escura
            ponto(img, i, j, c)

    ret(img, 14, 20, 4, 4, tom(p["pele"], 0.8))
    ponto(img, 15, 24, tom(p["pele"], 0.8))
    ponto(img, 16, 24, tom(p["pele"], 0.8))
    ponto(img, 13, 23, clara)
    ponto(img, 18, 23, escura)

    if p.get("listras"):
        for j in range(23, 32):
            for i in range(2, 30, 3):
                if img.getpixel((i, j))[3] > 0:
                    ponto(img, i, j, tom(roupa, 0.82))
        ret(img, 15, 25, 2, 7, tom(roupa, 0.45))
        ponto(img, 14, 24, tom(roupa, 1.15))
        ponto(img, 17, 24, tom(roupa, 1.15))
        ponto(img, 13, 23, tom(roupa, 1.15))
        ponto(img, 18, 23, tom(roupa, 1.15))

    if p.get("cracha"):
        for j in range(24, 30):
            ponto(img, 12 + (j - 24) // 3, j, (210, 40, 40))
            ponto(img, 20 - (j - 24) // 3, j, (210, 40, 40))
        ret(img, 13, 29, 6, 3, (240, 240, 235))
        ret(img, 14, 30, 2, 1, (60, 120, 200))

    if p.get("capuz"):
        for i in range(8, 24):
            if i < 13 or i > 18:
                ponto(img, i, 23, escura)
                ponto(img, i, 22, roupa)

    cabelo(img, 16, 12, 7, 8, p["estilo"], p["cabelo"], 25, p.get("grisalho"))
    rosto(img, 16, 12, p)
    cabelo_frente = p["estilo"] not in ("raspado",)
    if cabelo_frente:
        escuro = tom(p["cabelo"], 0.75)
        claro = tom(p["cabelo"], 1.3)
        for i in range(9, 24):
            fim = 7 + (1 if (i * 5) % 7 < 3 else 0)
            if i in (9, 23):
                fim += 2
            for j in range(4, fim + 1):
                cor = escuro if j == fim else p["cabelo"]
                if p.get("grisalho") and (i * 3 + j) % 4 == 0:
                    cor = p["grisalho"] + (255,)
                ponto(img, i, j, cor)
        for i in range(11, 17, 2):
            ponto(img, i, 5, claro)

    return contornar(img)


def corpo(p, olhos_fechados=False):
    img = Image.new("RGBA", (20, 46), (0, 0, 0, 0))
    roupa = p["roupa"]
    escura = tom(roupa, 0.72)
    clara = tom(roupa, 1.2)
    pele = p["pele"]
    calca = p.get("calca", (50, 60, 90))
    calca_escura = tom(calca, 0.7)

    for j in range(13, 28):
        for i in range(5, 15):
            c = roupa
            if i == 5:
                c = clara
            elif i >= 13:
                c = escura
            ponto(img, i, j, c)
    for j in range(14, 25):
        ponto(img, 3, j, clara)
        ponto(img, 4, j, roupa)
        ponto(img, 15, j, roupa)
        ponto(img, 16, j, escura)
    ret(img, 3, 25, 2, 2, pele)
    ret(img, 15, 25, 2, 2, tom(pele, 0.85))

    ponto(img, 9, 13, tom(pele, 0.8))
    ponto(img, 10, 13, tom(pele, 0.8))
    ponto(img, 9, 14, tom(pele, 0.8))

    if p.get("listras"):
        for j in range(13, 28):
            for i in range(5, 15, 2):
                ponto(img, i, j, tom(roupa, 0.85))
        ret(img, 9, 15, 2, 12, tom(roupa, 0.5))

    if p.get("cracha"):
        for j in range(14, 19):
            ponto(img, 7 + (j - 14) // 3, j, (210, 40, 40))
            ponto(img, 12 - (j - 14) // 3, j, (210, 40, 40))
        ret(img, 8, 19, 4, 3, (240, 240, 235))

    if p.get("mochila"):
        ret(img, 14, 15, 2, 8, (70, 50, 40))

    for j in range(28, 42):
        for i in range(5, 15):
            if i in (9, 10) and j > 30:
                continue
            c = calca if i < 12 else calca_escura
            ponto(img, i, j, c)

    sapato = p.get("sapato", (230, 230, 230))
    ret(img, 4, 42, 6, 3, sapato)
    ret(img, 11, 42, 6, 3, tom(sapato, 0.8))
    ret(img, 4, 44, 6, 1, tom(sapato, 0.55))
    ret(img, 11, 44, 6, 1, tom(sapato, 0.5))

    cabelo(img, 10, 6, 4, 5, p["estilo"], p["cabelo"], 15, p.get("grisalho"))
    rosto(img, 10, 6, p, olhos_fechados, pequeno=True)
    if p["estilo"] != "raspado":
        for i in range(6, 15):
            if (i - 10) % 2 == 0:
                ponto(img, i, 3, p["cabelo"])

    return contornar(img)


def retrato_professor_cin(p):
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    roupa = p["roupa"]
    pele = p["pele"]
    sombra = tom(pele, 0.85)
    escuro = (52, 52, 60)
    cinza = (160, 160, 168)
    claro = (205, 205, 212)

    for j in range(23, 32):
        meia = min(8 + (j - 23), 14)
        for i in range(16 - meia, 16 + meia):
            c = roupa
            if i < 16 - meia + 2:
                c = tom(roupa, 1.2)
            elif i > 16 + meia - 4:
                c = tom(roupa, 0.72)
            if i % 3 == 0:
                c = tom(c, 0.82)
            ponto(img, i, j, c)
    ret(img, 15, 25, 2, 7, (45, 50, 62))
    for i, j in ((13, 23), (14, 24), (18, 23), (17, 24)):
        ponto(img, i, j, tom(roupa, 1.25))

    ret(img, 14, 20, 4, 4, tom(pele, 0.8))

    oval(img, 16, 13, 7, 8, pele, sombra)
    ret(img, 8, 12, 1, 4, pele)
    ret(img, 24, 12, 1, 4, sombra)
    ponto(img, 8, 13, sombra)

    for j in range(2, 12):
        for i in range(7, 26):
            dx = (i - 16 + 0.5) / 9
            dy = (j - 10 + 0.5) / 8
            if dx * dx + dy * dy > 1:
                continue
            linha_cabelo = 7 if i < 14 else 8
            lateral = i <= 8 or i >= 24
            if j < linha_cabelo or (lateral and j < 12):
                c = escuro
                if (i * 7 + j * 3) % 5 == 0:
                    c = cinza
                if (i * 5 + j) % 11 == 0:
                    c = claro
                if lateral and j > 8:
                    c = cinza if j % 2 else claro
                ponto(img, i, j, c)
    for i in range(14, 24):
        ponto(img, i, 8, escuro if i % 3 else cinza)
    ponto(img, 13, 8, escuro)

    ret(img, 10, 11, 4, 1, (60, 52, 52))
    ret(img, 18, 11, 4, 1, (60, 52, 52))

    prata = (200, 206, 216)
    lente = (232, 238, 245)
    ret(img, 9, 12, 6, 1, prata)
    ret(img, 17, 12, 6, 1, prata)
    ret(img, 15, 13, 2, 1, prata)
    ponto(img, 8, 12, prata)
    ponto(img, 23, 12, prata)
    for x in (9, 14, 17, 22):
        ponto(img, x, 13, prata)
    for x in (10, 13):
        ponto(img, x, 15, tom(pele, 1.04))
    for x in (18, 21):
        ponto(img, x, 15, tom(pele, 1.04))

    for x, y in ((11, 14), (12, 14), (13, 13), (10, 14)):
        ponto(img, x, y, (40, 30, 30))
    for x, y in ((19, 14), (20, 14), (18, 13), (21, 14)):
        ponto(img, x, y, (40, 30, 30))

    ponto(img, 16, 15, sombra)
    ret(img, 15, 16, 2, 1, tom(pele, 0.75))

    ponto(img, 11, 17, tom(pele, 0.78))
    ponto(img, 21, 17, tom(pele, 0.78))
    labio = (130, 62, 60)
    ponto(img, 12, 17, labio)
    ponto(img, 20, 17, labio)
    ret(img, 13, 18, 7, 1, (250, 248, 240))
    ponto(img, 13, 18, labio)
    ponto(img, 19, 18, labio)
    ret(img, 14, 19, 5, 1, (235, 230, 222))
    ponto(img, 14, 19, labio)
    ponto(img, 18, 19, labio)
    ret(img, 15, 20, 3, 1, (190, 110, 100))

    return contornar(img)


PERSONAGENS = {
    "pv": {
        "pele": (170, 120, 85), "cabelo": (35, 28, 26), "estilo": "curto",
        "roupa": (120, 125, 135), "oculos": True, "capuz": True,
        "calca": (45, 50, 70), "expressao": "medo",
    },
    "mj": {
        "pele": (140, 95, 65), "cabelo": (40, 28, 24), "estilo": "cacheado",
        "roupa": (120, 80, 170), "calca": (40, 45, 75), "sapato": (240, 240, 240),
    },
    "ah": {
        "pele": (240, 200, 170), "cabelo": (140, 95, 60), "estilo": "curto",
        "roupa": (70, 120, 200), "calca": (70, 70, 80), "expressao": "medo",
    },
    "sm": {
        "pele": (175, 125, 90), "cabelo": (30, 22, 20), "estilo": "coque",
        "roupa": (60, 140, 95), "cracha": True, "calca": (40, 40, 55),
        "expressao": "firme",
    },
    "lvn": {
        "pele": (235, 195, 160), "cabelo": (25, 22, 30), "estilo": "longo",
        "roupa": (190, 55, 60), "calca": (50, 60, 95), "sapato": (40, 40, 45),
    },
    "ac": {
        "pele": (110, 72, 50), "cabelo": (20, 16, 16), "estilo": "raspado",
        "roupa": (230, 150, 50), "mochila": True, "calca": (60, 70, 85),
        "expressao": "firme",
    },
    "professor": {
        "pele": (200, 150, 115), "cabelo": (90, 60, 40), "estilo": "curto",
        "roupa": (200, 180, 140), "calca": (60, 60, 70),
        "sapato": (60, 40, 30),
    },
    "professor_cin": {
        "pele": (238, 196, 168), "cabelo": (88, 88, 94), "grisalho": (175, 175, 180),
        "estilo": "curto", "roupa": (120, 135, 160), "listras": True,
        "oculos": "finos", "calca": (55, 55, 65), "sapato": (50, 35, 28),
        "expressao": "sorriso",
    },
}


if __name__ == "__main__":
    pasta = sys.argv[1] if len(sys.argv) > 1 else PASTA
    os.makedirs(pasta, exist_ok=True)

    for nome, p in PERSONAGENS.items():
        if nome == "professor_cin":
            retrato_professor_cin(p).save(os.path.join(pasta, nome + "_retrato.png"))
        else:
            retrato(p).save(os.path.join(pasta, nome + "_retrato.png"))
        corpo(p, olhos_fechados=nome == "professor").save(os.path.join(pasta, nome + ".png"))

    print("ok")
