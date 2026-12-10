import os
import random
import sys
import numpy as np
from PIL import Image, ImageDraw

L, A = 320, 180
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "imagens", "cenarios")
os.makedirs(SAIDA, exist_ok=True)

PRETO = (16, 14, 20)
PAREDE = (222, 214, 200)
PAREDE_SOMBRA = (190, 180, 166)
AZULEJO = (236, 234, 228)
AZULEJO_LINHA = (196, 192, 186)
RODAPE = (120, 100, 84)
PORTA = (206, 170, 116)
PORTA_SOMBRA = (172, 138, 92)
BATENTE = (92, 56, 38)
VERMELHO_CIN = (168, 44, 44)
VERMELHO_ESCURO = (120, 28, 32)
VIDRO = (176, 214, 204)
VIDRO_ESCURO = (120, 160, 156)
EXTINTOR = (210, 40, 36)
AGUA = (90, 150, 220)
GRAMA = (58, 104, 48)
GRAMA_ESCURA = (40, 80, 36)
FOLHA = (70, 130, 52)
FOLHA_CLARA = (110, 170, 70)
FOLHA_ESCURA = (34, 74, 32)
FLOR = (210, 50, 46)
MADEIRA = (150, 86, 48)
MADEIRA_ESCURA = (104, 56, 32)


class Tela:
    def __init__(self, fundo=(0, 0, 0, 0), semente=1):
        self.img = Image.new("RGBA", (L, A), fundo)
        self.d = ImageDraw.Draw(self.img)
        self.r = random.Random(semente)

    def ret(self, x, y, w, h, cor):
        if w > 0 and h > 0:
            self.d.rectangle((x, y, x + w - 1, y + h - 1), fill=cor)

    def contorno(self, x, y, w, h, cor):
        self.d.rectangle((x, y, x + w - 1, y + h - 1), outline=cor)

    def px(self, x, y, cor):
        if 0 <= x < L and 0 <= y < A:
            self.img.putpixel((x, y), cor)

    def circulo(self, cx, cy, r, cor):
        self.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor)

    def ruido(self, x, y, w, h, cores, chance=0.18):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                if self.r.random() < chance:
                    self.px(xx, yy, self.r.choice(cores))


def variar(cor, n):
    return tuple(max(0, min(255, c + n)) for c in cor[:3])


def piso_polido(t, x, y, w, h, base=(146, 128, 108), placa=20):
    t.ret(x, y, w, h, base)
    t.ruido(x, y, w, h, [variar(base, -8), variar(base, 6), variar(base, -14)], 0.22)
    for yy in range(y, y + h, placa):
        t.d.line((x, yy, x + w - 1, yy), fill=variar(base, -18))
    for xx in range(x, x + w, placa):
        t.d.line((xx, y, xx, y + h - 1), fill=variar(base, -18))


def reflexo(t, x, y, h, cor=None):
    for yy in range(y, y + h):
        if t.r.random() < 0.12:
            continue
        for dx, n in ((-2, 4), (-1, 9), (0, 14), (1, 9), (2, 4)):
            atual = t.img.getpixel((x + dx, yy))
            t.px(x + dx, yy, variar(atual, n) + (255,))


def piso_intertravado(t, x, y, w, h, base=(150, 112, 92)):
    t.ret(x, y, w, h, base)
    for yy in range(y, y + h, 4):
        deslocamento = (yy // 4) % 2 * 4
        for xx in range(x - 8 + deslocamento, x + w, 8):
            cor = variar(base, t.r.randint(-14, 10))
            t.ret(max(xx, x), yy, min(7, x + w - max(xx, x)), 3, cor)
    for i in range(w * h // 160):
        fx, fy = t.r.randint(x, x + w - 2), t.r.randint(y, y + h - 2)
        t.px(fx, fy, (214, 150, 40))
        t.px(fx + 1, fy, (190, 120, 30))


def piso_quadrado(t, x, y, w, h, base=(92, 70, 84)):
    t.ret(x, y, w, h, base)
    for yy in range(y, y + h, 6):
        for xx in range(x, x + w, 6):
            t.ret(xx, yy, 5, 5, variar(base, t.r.randint(-10, 10)))


def grama(t, x, y, w, h):
    t.ret(x, y, w, h, GRAMA)
    t.ruido(x, y, w, h, [GRAMA_ESCURA, (72, 122, 56), (50, 96, 42)], 0.35)


def arbusto(t, x, y, w, h, flores=True):
    t.ret(x, y, w, h, FOLHA_ESCURA)
    for i in range(w * h // 6):
        cx, cy = t.r.randint(x, x + w - 1), t.r.randint(y, y + h - 1)
        t.circulo(cx, cy, t.r.randint(1, 2), t.r.choice([FOLHA, FOLHA_CLARA, FOLHA_ESCURA, FOLHA]))
    if flores:
        for i in range(w * h // 30):
            t.px(t.r.randint(x, x + w - 1), t.r.randint(y, y + h - 1), FLOR)


def copa(t, cx, cy, r):
    t.circulo(cx + 3, cy + 4, r, (0, 0, 0, 70))
    t.circulo(cx, cy, r, FOLHA_ESCURA)
    for i in range(r * r // 2):
        ang = t.r.uniform(0, 6.28)
        dist = t.r.uniform(0, r - 2)
        px = int(cx + dist * np.cos(ang))
        py = int(cy + dist * np.sin(ang))
        cor = FOLHA_CLARA if py < cy - r // 3 and t.r.random() < 0.6 else t.r.choice([FOLHA, FOLHA_ESCURA, FOLHA])
        t.circulo(px, py, t.r.randint(1, 3), cor)


def poste(t, x, y):
    t.ret(x, y, 3, 3, (40, 40, 46))
    t.px(x + 1, y + 1, (255, 220, 150))


def parede_frente(t, x, y, w, h, azulejo=True):
    t.ret(x, y, w, h, PAREDE)
    t.ret(x, y, w, 2, PAREDE_SOMBRA)
    if azulejo:
        topo = y + h - 11
        t.ret(x, topo, w, 10, AZULEJO)
        for yy in range(topo, y + h - 1, 3):
            t.d.line((x, yy, x + w - 1, yy), fill=AZULEJO_LINHA)
        for xx in range(x, x + w, 3):
            t.d.line((xx, topo, xx, y + h - 2), fill=AZULEJO_LINHA)
    t.ret(x, y + h - 1, w, 1, RODAPE)


def porta(t, x, y, h=24, placa=VERMELHO_CIN):
    t.ret(x - 1, y - 1, 14, h + 1, BATENTE)
    t.ret(x, y, 12, h, PORTA)
    t.ret(x + 10, y, 2, h, PORTA_SOMBRA)
    t.px(x + 9, y + h // 2, (60, 60, 60))
    t.ret(x + 2, y + 3, 4, 2, placa)


def quadro_vidro(t, x, y, w=16, h=9):
    t.ret(x, y, w, h, VIDRO)
    t.ret(x, y, w, 1, (220, 240, 234))
    t.ret(x + w - 2, y, 2, h, VIDRO_ESCURO)


def quadro(t, x, y, w=10, h=8):
    t.ret(x, y, w, h, (40, 36, 34))
    t.ret(x + 1, y + 1, w - 2, h - 2, t.r.choice([(200, 190, 160), (150, 170, 190), (190, 150, 140)]))


def extintor(t, x, y):
    t.ret(x, y, 3, 7, EXTINTOR)
    t.px(x + 1, y - 1, (40, 40, 40))
    t.px(x, y, (240, 90, 80))


def bebedouro(t, x, y):
    t.ret(x, y + 5, 6, 8, (230, 230, 232))
    t.ret(x + 1, y, 4, 5, AGUA)
    t.px(x + 1, y, (170, 210, 250))


def faixa_vermelha(t, x, y, w, h):
    t.contorno(x, y, w, h, (210, 40, 36))


def parede_baixo(t, x, y, w, h):
    t.ret(x, y, w, h, (58, 52, 60))
    t.ret(x, y, w, 2, (96, 88, 96))
    t.ruido(x, y + 2, w, h - 2, [(50, 46, 54), (66, 60, 68)], 0.2)


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], dtype=np.float32) / 16


def luz(img, pontos, ambiente, raio_base=40):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    fator = np.full((h, w), ambiente, dtype=np.float32)
    calor = np.zeros((h, w), dtype=np.float32)
    for px, py, r, forca in pontos:
        d = np.sqrt((xx - px) ** 2 + (yy - py) ** 2)
        contrib = np.clip(1 - d / r, 0, 1) ** 1.6 * forca
        fator += contrib
        calor += contrib
    limiar = BAYER[yy % 4, xx % 4]
    degraus = 7
    fator = np.floor(fator * degraus + limiar) / degraus
    fator = np.clip(fator, 0, 1.15)[..., None]
    calor = np.clip(np.floor(calor * degraus + limiar) / degraus, 0, 1)[..., None]
    saida = a * fator
    saida[..., 0] += calor[..., 0] * 18
    saida[..., 1] += calor[..., 0] * 8
    saida[..., 2] += (1 - fator[..., 0]) * 22
    return Image.fromarray(np.clip(saida, 0, 255).astype(np.uint8))


def contornar(img, alfa=None, forca=0.62, limiar=46):
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    lum = a @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    borda = np.zeros(lum.shape, dtype=bool)
    for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        vizinho = np.roll(np.roll(lum, dy, 0), dx, 1)
        borda |= (vizinho - lum) > limiar
    if alfa is not None:
        opaco = alfa > 0
        for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            vizinho = np.roll(np.roll(alfa, dy, 0), dx, 1)
            borda |= opaco & (vizinho == 0)
    a[borda] *= forca
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def paleta(img, cores=72):
    return img.quantize(cores, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")


def salvar(nome, fundo, frente, luzes, ambiente):
    fundo = contornar(fundo)
    fundo = paleta(luz(fundo, luzes, ambiente))
    fundo.save(os.path.join(SAIDA, f"{nome}.png"), optimize=True)
    if frente is not None:
        f = frente.img
        alfa = np.asarray(f.getchannel("A"))
        rgb = luz(contornar(f, alfa), luzes, ambiente)
        rgb.putalpha(f.getchannel("A"))
        rgb.save(os.path.join(SAIDA, f"{nome}_frente.png"), optimize=True)


LETRAS = {
    "A": ["111", "101", "111", "101", "101"], "C": ["111", "100", "100", "100", "111"],
    "D": ["110", "101", "101", "101", "110"], "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"], "G": ["111", "100", "101", "101", "111"],
    "I": ["111", "010", "010", "010", "111"], "L": ["100", "100", "100", "100", "111"],
    "N": ["101", "111", "111", "101", "101"], "O": ["111", "101", "101", "101", "111"],
    "P": ["111", "101", "111", "100", "100"], "R": ["110", "101", "110", "101", "101"],
    "S": ["111", "100", "111", "001", "111"], "U": ["101", "101", "101", "101", "111"],
    "V": ["101", "101", "101", "101", "010"], "0": ["111", "101", "101", "101", "111"],
    "5": ["111", "100", "111", "001", "111"], " ": ["000", "000", "000", "000", "000"],
    "B": ["110", "101", "110", "101", "110"], "M": ["101", "111", "111", "101", "101"],
}


def escrever(t, x, y, texto, cor, escala=1):
    for letra in texto:
        desenho = LETRAS.get(letra, LETRAS[" "])
        for linha, bits in enumerate(desenho):
            for coluna, bit in enumerate(bits):
                if bit == "1":
                    t.ret(x + coluna * escala, y + linha * escala, escala, escala, cor)
        x += 4 * escala


def lixeira(t, x, y, cor=(40, 120, 60)):
    t.ret(x, y, 6, 6, cor)
    t.ret(x + 1, y + 1, 4, 4, variar(cor, -30))
    t.ret(x, y, 6, 1, variar(cor, 40))


def banco(t, x, y, w=20):
    t.ret(x, y, w, 7, (110, 70, 44))
    for xx in range(x + 1, x + w, 4):
        t.d.line((xx, y + 1, xx, y + 5), fill=(150, 98, 60))
    t.ret(x, y + 7, w, 1, (40, 30, 26))


def placa_porta(t, x, y, livre=False):
    t.ret(x + 1, y - 4, 10, 3, VERMELHO_CIN)
    if livre:
        t.ret(x + 2, y + 8, 8, 2, (60, 160, 80))


def cartaz(t, x, y):
    t.ret(x, y, 12, 16, (240, 240, 236))
    t.ret(x, y, 12, 4, (30, 130, 130))
    for yy in range(y + 6, y + 15, 2):
        t.d.line((x + 2, yy, x + 2 + t.r.randint(4, 8), yy), fill=(120, 120, 130))
    t.ret(x + 5, y + 16, 2, 6, (40, 40, 44))


def calha(t, y):
    t.ret(0, y, 320, 3, (70, 68, 72))
    for xx in range(0, 320, 4):
        t.px(xx, y + 1, (40, 38, 42))


def fachada_vermelha(t, x, y, w, h, vidro=None):
    t.ret(x, y, w, h, VERMELHO_CIN)
    t.ruido(x, y, w, h, [variar(VERMELHO_CIN, -12), variar(VERMELHO_CIN, 8)], 0.25)
    t.ret(x, y, w, 2, VERMELHO_ESCURO)
    for xx in range(x + 8, x + w - 12, 26):
        if vidro and vidro[0] - 14 < xx < vidro[0] + vidro[1] + 2:
            continue
        t.ret(xx, y + 5, 10, h - 12, (70, 64, 60))
        for yy in range(y + 6, y + h - 8, 2):
            t.d.line((xx + 1, yy, xx + 8, yy), fill=(236, 214, 170))
    t.ret(x, y + h - 3, w, 3, VERMELHO_ESCURO)
    if vidro:
        vx, vw = vidro
        t.ret(vx, y + 6, vw, h - 9, (230, 220, 190))
        t.ret(vx + 1, y + 7, vw - 2, h - 11, (150, 200, 190))
        for i in range(0, vw, 9):
            t.d.line((vx + i, y + h - 5, vx + i + 8, y + 8), fill=(220, 236, 230))
        for i in range(vx + 12, vx + vw, 12):
            t.d.line((i, y + 7, i, y + h - 4), fill=(110, 110, 110))


def exterior():
    t = Tela((0, 0, 0, 255), 11)
    f = Tela(semente=12)
    fachada_vermelha(t, 0, 0, 320, 36)
    t.ret(0, 36, 320, 7, (176, 170, 160))
    for xx in range(0, 320, 8):
        t.d.line((xx, 36, xx, 42), fill=(150, 144, 136))
    grama(t, 0, 43, 320, 10)
    for x in range(10, 320, 40):
        arbusto(t, x, 44, 14, 7)
    piso_intertravado(t, 0, 53, 320, 72)
    t.ret(0, 52, 320, 1, (200, 196, 186))
    t.ret(0, 125, 320, 1, (200, 196, 186))
    grama(t, 0, 126, 320, 54)
    arbusto(t, 0, 140, 70, 16)
    arbusto(t, 120, 146, 90, 14)
    arbusto(t, 248, 138, 72, 18)
    t.ret(14, 156, 46, 18, (236, 232, 226))
    t.ret(14, 156, 46, 5, VERMELHO_CIN)
    t.ret(17, 163, 10, 8, VERMELHO_CIN)
    escrever(t, 30, 164, "CIN", VERMELHO_CIN)
    t.ret(14, 174, 46, 2, (90, 86, 80))
    for x in range(150, 200, 6):
        t.ret(x, 128, 2, 8, (150, 150, 160))
    t.ret(148, 131, 54, 1, (120, 120, 130))
    for x, cor in ((160, (200, 40, 40)), (172, (40, 80, 160)), (184, (30, 30, 30))):
        t.ret(x, 129, 3, 7, cor)
    banco(t, 60, 128)
    banco(t, 250, 128)
    lixeira(t, 236, 128)
    for x in (100, 230, 300):
        poste(t, x, 132)
    t.ret(91, 120, 12, 17, (86, 60, 40))
    t.ret(230, 43, 12, 17, (86, 60, 40))
    copa(f, 97, 112, 19)
    copa(f, 236, 50, 18)
    luzes = [(101, 133, 46, 0.9), (231, 133, 46, 0.9), (301, 133, 40, 0.8), (160, 40, 60, 0.45)]
    salvar("exterior_cin", t.img, f, luzes, 0.52)


def entrada():
    t = Tela((0, 0, 0, 255), 21)
    f = Tela(semente=22)
    fachada_vermelha(t, 0, 0, 320, 33, vidro=(190, 110))
    t.ret(268, 8, 24, 9, (236, 232, 226))
    escrever(t, 270, 10, "CIN", VERMELHO_CIN)
    t.ret(0, 33, 320, 4, (176, 170, 160))
    piso_intertravado(t, 0, 37, 320, 106)
    t.ret(225, 37, 40, 8, (70, 50, 46))
    t.contorno(225, 37, 40, 8, (100, 70, 64))
    for x in (182, 302):
        t.ret(x, 36, 10, 10, (186, 182, 176))
        arbusto(t, x + 1, 35, 8, 8, flores=False)
    arbusto(t, 0, 143, 320, 37)
    for x in (30, 120, 210, 300):
        t.ret(x, 140, 4, 4, (200, 196, 186))
        t.px(x + 1, 141, (255, 230, 170))
    t.ret(77, 117, 23, 27, (190, 186, 178))
    arbusto(t, 79, 119, 19, 23)
    lixeira(t, 150, 136, (50, 50, 56))
    t.ret(230, 37, 12, 17, (86, 60, 40))
    copa(f, 236, 44, 18)
    luzes = [(32, 141, 30, 0.8), (122, 141, 30, 0.8), (212, 141, 30, 0.8), (302, 141, 30, 0.8),
             (245, 20, 70, 0.75), (88, 130, 26, 0.3)]
    salvar("entrada_cin", t.img, f, luzes, 0.54)


def hall():
    t = Tela((0, 0, 0, 255), 31)
    f = Tela(semente=32)
    piso_polido(t, 0, 30, 320, 150)
    for x in (40, 90, 150, 210, 270):
        reflexo(t, x, 40, 100)
    parede_frente(t, 0, 0, 27, 30)
    parede_frente(t, 67, 0, 253, 30)
    t.ret(27, 0, 40, 30, (120, 140, 140))
    t.ret(28, 1, 38, 24, VIDRO)
    for i in range(28, 66, 7):
        t.d.line((i, 24, i + 6, 2), fill=(214, 236, 228))
    for x in (27, 63):
        t.ret(x, 13, 4, 13, (44, 44, 50))
        t.ret(x - 3, 19, 10, 2, (150, 150, 158))
    porta(t, 4, 5)
    for x in (110, 190, 255):
        porta(t, x, 5)
        placa_porta(t, x, 5, x == 190)
    quadro_vidro(t, 80, 7)
    quadro_vidro(t, 140, 7)
    quadro_vidro(t, 220, 7)
    extintor(t, 290, 17)
    t.ret(298, 2, 20, 26, (190, 196, 200))
    for yy in range(4, 28, 4):
        t.d.line((298, yy, 317, yy - 2), fill=(150, 156, 160))
    t.ret(57, 37, 60, 22, (34, 30, 34))
    t.ret(59, 39, 56, 4, (70, 64, 70))
    t.ret(60, 45, 54, 12, (24, 22, 26))
    t.ret(84, 47, 6, 5, (90, 160, 200))
    t.ret(68, 48, 8, 5, (200, 200, 204))
    t.ret(207, 105, 17, 25, (186, 182, 176))
    t.ret(208, 106, 15, 23, (170, 166, 160))
    arbusto(f, 205, 96, 21, 18, flores=False)
    parede_baixo(t, 0, 150, 140, 30)
    parede_baixo(t, 180, 150, 140, 30)
    for x in range(6, 130, 14):
        t.ret(x, 152, 12, 9, (28, 26, 32))
        t.ret(x, 152, 12, 2, (60, 56, 64))
    t.ret(190, 152, 40, 12, MADEIRA)
    t.ret(190, 152, 40, 2, variar(MADEIRA, 30))
    t.ret(250, 152, 40, 12, MADEIRA)
    t.ret(250, 152, 40, 2, variar(MADEIRA, 30))
    t.ret(300, 151, 16, 16, (186, 182, 176))
    arbusto(t, 301, 150, 14, 12, flores=False)
    t.ret(146, 160, 28, 12, (60, 40, 44))
    t.contorno(146, 160, 28, 12, (90, 60, 64))
    luzes = [(40, 70, 50, 0.6), (130, 90, 60, 0.6), (220, 70, 60, 0.6), (290, 110, 50, 0.5), (160, 150, 30, 0.3)]
    salvar("hall_cin", t.img, f, luzes, 0.8)


def corredor(nome, semente, obstaculos_extra):
    t = Tela((0, 0, 0, 255), semente)
    f = Tela(semente=semente + 1)
    piso_polido(t, 0, 30, 320, 120, base=(138, 120, 104), placa=15)
    for x in range(30, 320, 60):
        reflexo(t, x, 34, 110)
    parede_frente(t, 0, 0, 320, 30)
    calha(t, 3)
    for x in range(10, 320, 50):
        t.ret(x, 0, 20, 2, (255, 236, 190))
    parede_baixo(t, 0, 150, 320, 30)
    for x in range(0, 320, 64):
        t.ret(x, 151, 2, 29, (44, 40, 48))
    t.ret(0, 0, 4, 30, VERMELHO_CIN)
    t.ret(316, 0, 4, 30, VERMELHO_CIN)
    return t, f


def corredor1():
    t, f = corredor("corredor1_cin", 41, [])
    for x in (20, 160, 240):
        porta(t, x, 5)
        placa_porta(t, x, 5, x == 160)
    quadro(t, 50, 9)
    quadro(t, 66, 9)
    cartaz(t, 82, 8)
    quadro_vidro(t, 190, 8)
    quadro(t, 270, 9)
    extintor(t, 140, 20)
    faixa_vermelha(t, 135, 30, 12, 8)
    bebedouro(t, 290, 16)
    bebedouro(t, 298, 16)
    lixeira(t, 210, 31, (30, 30, 34))
    lixeira(t, 60, 31, (40, 120, 60))
    for y in range(30, 150):
        for x in range(100, 120):
            listra = ((x + y) // 5) % 2 == 0
            t.px(x, y, (206, 44, 40) if listra else (236, 230, 220))
    for x in (100, 119):
        t.d.line((x, 30, x, 149), fill=(90, 24, 26))
    for y in (34, 140):
        t.ret(97, y, 26, 4, (40, 14, 16))
    for y in (52, 96, 122):
        t.ret(103, y, 14, 10, (250, 120, 30))
        t.ret(105, y + 3, 10, 3, (255, 255, 255))
        t.ret(103, y + 9, 14, 1, (150, 60, 20))
    luzes = [(60, 80, 55, 0.6), (180, 80, 55, 0.6), (280, 80, 55, 0.6)]
    salvar("corredor1_cin", t.img, f, luzes, 0.72)


def corredor2():
    t, f = corredor("corredor2_cin", 51, [])
    for x in (30, 100, 250):
        porta(t, x, 5)
        placa_porta(t, x, 5, x == 100)
    quadro(t, 60, 9)
    cartaz(t, 80, 8)
    quadro_vidro(t, 120, 7, 18, 10)
    quadro(t, 200, 9)
    quadro(t, 225, 9)
    lixeira(t, 180, 31, (40, 120, 60))
    t.ret(143, 30, 23, 33, (150, 98, 58))
    t.ret(143, 30, 23, 3, variar((150, 98, 58), 30))
    t.ret(147, 36, 10, 6, (30, 30, 36))
    t.ret(148, 37, 8, 4, (90, 170, 220))
    t.ret(146, 44, 12, 3, (50, 50, 56))
    t.ret(150, 50, 8, 8, (40, 50, 110))
    t.ret(210, 117, 23, 33, (226, 226, 228))
    bebedouro(t, 213, 120)
    bebedouro(t, 222, 120)
    extintor(t, 215, 137)
    extintor(t, 223, 137)
    faixa_vermelha(t, 208, 115, 27, 36)
    t.ret(312, 58, 8, 54, BATENTE)
    t.ret(313, 60, 7, 50, PORTA)
    t.ret(304, 68, 7, 34, (60, 40, 44))
    t.ret(291, 50, 21, 7, (236, 232, 226))
    escrever(t, 292, 51, "G05", VERMELHO_CIN)
    luzes = [(60, 80, 55, 0.6), (180, 80, 55, 0.6), (290, 85, 50, 0.75)]
    salvar("corredor2_cin", t.img, f, luzes, 0.7)


def jardim():
    t = Tela((0, 0, 0, 255), 61)
    f = Tela(semente=62)
    piso_quadrado(t, 0, 30, 320, 120)
    fachada_vermelha(t, 0, 0, 140, 30)
    fachada_vermelha(t, 180, 0, 140, 30)
    t.ret(140, 0, 40, 30, (190, 186, 178))
    t.ret(144, 2, 32, 26, (150, 200, 190))
    t.d.line((160, 2, 160, 27), fill=(110, 110, 110))
    for x in (60, 250):
        t.ret(x, 8, 12, 10, (200, 200, 204))
        t.circulo(x + 6, 13, 3, (120, 120, 126))
    for x0 in (0, 180):
        arbusto(t, x0 + 4, 30, 132, 10)
    for x, y in ((20, 22), (120, 22), (200, 22), (300, 22), (60, 158), (260, 158)):
        copa(f, x, y, 16)
    t.ret(140, 77, 40, 20, MADEIRA)
    t.ret(140, 77, 40, 2, variar(MADEIRA, 30))
    for x in range(141, 180, 5):
        t.d.line((x, 79, x, 96), fill=MADEIRA_ESCURA)
    t.ret(140, 71, 40, 4, MADEIRA_ESCURA)
    t.ret(140, 99, 40, 4, MADEIRA_ESCURA)
    piso_quadrado(t, 140, 150, 40, 30)
    arbusto(t, 0, 150, 140, 30)
    arbusto(t, 180, 150, 140, 30)
    for x in (108, 210):
        poste(t, x, 150)
    for x in (20, 290):
        banco(t, x, 42)
    lixeira(t, 6, 42, (40, 90, 180))
    luzes = [(110, 147, 46, 0.9), (212, 147, 46, 0.9), (160, 20, 50, 0.5), (60, 30, 40, 0.3), (260, 30, 40, 0.3)]
    salvar("jardim_interno", t.img, f, luzes, 0.54)


def ceu_noturno(t, altura):
    for y in range(altura):
        cor = (14 + y, 18 + y, 40 + y * 2)
        t.d.line((0, y, L - 1, y), fill=cor)
    for i in range(40):
        t.px(t.r.randint(0, L - 1), t.r.randint(0, altura - 2), (220, 220, 240))
    t.circulo(300, 6, 4, (236, 232, 210))
    t.px(299, 5, (210, 204, 184))


def janela_arco(t, x, y, w, h, acesa=True):
    cor = (246, 200, 112) if acesa else (60, 54, 70)
    t.ret(x, y + 1, w, h - 1, cor)
    t.ret(x + 1, y, w - 2, 1, cor)
    t.ret(x, y + h - 1, w, 1, variar(cor, -60))


def cupula(t, cx, base, r, cor):
    t.d.pieslice((cx - r, base - r, cx + r, base + r), 180, 360, fill=cor)
    t.d.arc((cx - r, base - r, cx + r, base + r), 180, 360, fill=variar(cor, -50))
    t.ret(cx, base - r - 3, 1, 3, (60, 60, 60))
    t.ret(cx - r - 1, base, 2 * r + 3, 1, variar(cor, -40))


def marco_zero():
    t = Tela((0, 0, 0, 255), 71)
    f = Tela(semente=72)
    ceu_noturno(t, 30)

    t.ret(9, 18, 48, 31, (30, 52, 66))
    t.d.pieslice((9, 12, 56, 26), 180, 360, fill=(40, 64, 80))
    for y in range(20, 48, 3):
        t.d.line((11, y, 54, y), fill=(84, 120, 136))
    for x in range(12, 54, 4):
        for y in range(21, 47, 3):
            if t.r.random() < 0.45:
                t.ret(x, y, 2, 2, (250, 214, 140))
    t.ret(9, 46, 48, 3, (120, 126, 130))

    t.ret(73, 22, 61, 27, (186, 158, 108))
    t.ret(71, 21, 65, 2, (220, 196, 150))
    for x in (73, 128):
        t.ret(x, 12, 7, 37, (170, 142, 96))
        cupula(t, x + 3, 12, 4, (90, 120, 110))
    for andar, y in enumerate((25, 36)):
        for x in range(83, 126, 7):
            janela_arco(t, x, y, 4, 7, t.r.random() < 0.7)
    for x in range(80, 128, 7):
        t.ret(x, 22, 1, 26, (160, 132, 90))
    t.ret(73, 34, 61, 1, (220, 196, 150))
    t.ret(100, 41, 7, 8, (80, 50, 36))

    t.ret(137, 24, 93, 25, (214, 196, 160))
    t.ret(135, 23, 97, 2, (236, 222, 190))
    cupula(t, 183, 23, 9, (110, 150, 150))
    cupula(t, 145, 23, 5, (110, 150, 150))
    cupula(t, 222, 23, 5, (110, 150, 150))
    for y in (27, 35, 43):
        for x in range(141, 228, 6):
            janela_arco(t, x, y, 3, 5, t.r.random() < 0.65)
        t.ret(137, y + 6, 93, 1, (188, 168, 128))
    for x in range(176, 192, 3):
        t.ret(x, 36, 1, 4, (50, 50, 56))
    t.ret(175, 40, 17, 1, (50, 50, 56))

    cores = [(214, 104, 128), (64, 156, 160), (236, 196, 84), (226, 128, 60)]
    for i, x in enumerate(range(238, 318, 20)):
        cor = cores[i % 4]
        altura = 26 - (i % 2) * 3
        topo = 49 - altura
        t.ret(x, topo, 19, altura, cor)
        t.ret(x - 1, topo, 21, 2, variar(cor, 40))
        t.d.polygon([(x + 2, topo), (x + 9, topo - 5), (x + 16, topo)], fill=variar(cor, 20))
        t.ret(x, topo + 2, 1, altura - 2, variar(cor, 30))
        for y in range(topo + 5, 44, 8):
            for xx in (x + 3, x + 9, x + 14):
                janela_arco(t, xx, y, 3, 5, t.r.random() < 0.6)
            t.ret(x + 2, y + 5, 15, 1, (40, 36, 40))
        t.ret(x + 8, 43, 4, 6, (60, 40, 30))

    t.ret(0, 49, 320, 4, (170, 164, 156))
    for x in range(0, 320, 6):
        t.px(x, 50, (140, 134, 128))
    t.ret(0, 53, 320, 10, (44, 44, 52))
    t.ruido(0, 53, 320, 10, [(50, 50, 58), (38, 38, 46)], 0.3)
    for x in range(4, 320, 16):
        t.ret(x, 57, 8, 1, (220, 210, 150))
    t.ret(0, 63, 320, 2, (186, 180, 170))

    t.ret(0, 65, 320, 115, (150, 84, 66))
    for y in range(65, 180, 8):
        deslocamento = ((y - 65) // 8) % 2 * 8
        for x in range(-16 + deslocamento, 320, 16):
            t.ret(x, y, 15, 7, variar((150, 84, 66), t.r.randint(-10, 8)))

    cx, cy, r = 160, 119, 48
    t.circulo(cx, cy, r + 2, (120, 70, 56))
    t.circulo(cx, cy, r, (196, 180, 150))
    t.circulo(cx, cy, r - 3, (52, 70, 110))
    t.circulo(cx, cy, r - 6, (222, 208, 178))
    for k in range(16):
        ang = k * np.pi / 8
        x1 = cx + (r - 1.5) * np.cos(ang)
        y1 = cy + (r - 1.5) * np.sin(ang)
        t.px(int(x1), int(y1), (236, 200, 90))
    pontas = []
    for k in range(8):
        ang = k * np.pi / 4 - np.pi / 2
        comprimento = r - 8 if k % 2 == 0 else (r - 8) * 0.62
        largura = 7 if k % 2 == 0 else 5
        ponta = (cx + comprimento * np.cos(ang), cy + comprimento * np.sin(ang))
        lado1 = (cx + largura * np.cos(ang + np.pi / 2), cy + largura * np.sin(ang + np.pi / 2))
        lado2 = (cx + largura * np.cos(ang - np.pi / 2), cy + largura * np.sin(ang - np.pi / 2))
        cor_a = (226, 168, 58) if k % 2 == 0 else (176, 70, 54)
        cor_b = variar(cor_a, -50)
        t.d.polygon([ponta, lado1, (cx, cy)], fill=cor_a)
        t.d.polygon([ponta, lado2, (cx, cy)], fill=cor_b)
    t.circulo(cx, cy, 5, (52, 70, 110))
    t.circulo(cx, cy, 2, (236, 200, 90))

    letras = [("R", (230, 60, 60)), ("E", (250, 170, 40)), ("C", (60, 170, 90)),
              ("I", (60, 120, 220)), ("F", (200, 70, 170)), ("E", (250, 210, 60))]
    x = 250
    for letra, cor in letras:
        t.ret(x, 167, 9, 12, (30, 24, 30))
        escrever(t, x + 1, 168, letra, cor, 2)
        x += 11

    for px in (32, 288):
        t.d.ellipse((px - 12, 126, px + 12, 132), fill=(110, 62, 50))
        for i in range(36):
            y = 128 - i
            x = px - int(i * i / 120)
            t.ret(x - 1, y, 3, 1, (122, 92, 60) if i % 4 else (90, 66, 44))
        topo = (px - 11, 92)
        for ang in (-170, -140, -110, -70, -40, -10, 15, 165, 40, 140):
            comprimento = 22 + (abs(ang) % 50) // 10
            a = np.radians(ang)
            for k in range(comprimento):
                fx = topo[0] + k * np.cos(a)
                fy = topo[1] + k * np.sin(a) * 0.6 + (k * k) / 60
                espessura = 3 if k < comprimento * 0.6 else 2
                f.ret(int(fx) - 1, int(fy), espessura + 1, 3, FOLHA_ESCURA)
                f.px(int(fx), int(fy), FOLHA_CLARA if k % 2 else FOLHA)
                if k % 3 == 0:
                    f.px(int(fx + 1), int(fy + 2), FOLHA)
        f.circulo(topo[0], topo[1], 4, (110, 80, 40))
        f.circulo(topo[0] - 1, topo[1] + 1, 2, (150, 110, 50))

    for x in (25, 115, 205, 294):
        t.ret(x - 2, 61, 5, 2, (40, 40, 46))
        t.ret(x, 40, 1, 21, (40, 40, 46))
        t.ret(x - 3, 40, 7, 1, (40, 40, 46))
        for lx in (x - 3, x + 3):
            t.circulo(lx, 38, 2, (255, 236, 180))

    luzes = [(22, 38, 50, 0.9), (28, 38, 30, 0.6), (112, 38, 50, 0.9), (118, 38, 30, 0.6),
             (202, 38, 50, 0.9), (208, 38, 30, 0.6), (291, 38, 50, 0.9), (297, 38, 30, 0.6),
             (160, 119, 70, 0.35), (183, 20, 40, 0.4)]
    salvar("marco_zero", t.img, f, luzes, 0.6)


exterior()
entrada()
hall()
corredor1()
corredor2()
jardim()
marco_zero()
print("ok")
