import colorsys
import os
import sys
from PIL import Image

PASTA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "assets", "imagens", "personagens", "flagelo"
)

OLHO = (225, 20, 45, 255)
OLHO_CLARO = (255, 110, 110, 255)
PRESA = (250, 250, 245, 255)


def e_pele(cor, y, altura):
    r, g, b, a = cor
    if a < 200 or y > altura * 0.19:
        return False
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return 0.03 <= h <= 0.078 and s >= 0.40 and v >= 0.30


def valor(cor):
    return max(cor[:3]) / 255


def empalidecer(cor, minimo, maximo):
    fator = (valor(cor) - minimo) / max(maximo - minimo, 0.01)
    fator = max(0.0, min(1.0, fator)) ** 0.8
    base = (222, 212, 210)
    sombra = (112, 92, 104)
    return tuple(int(sombra[i] + (base[i] - sombra[i]) * fator) for i in range(3)) + (cor[3],)


def transformar(img):
    img = img.convert("RGBA")
    largura, altura = img.size
    saida = img.copy()

    candidatos = set()
    for y in range(altura):
        for x in range(largura):
            if e_pele(img.getpixel((x, y)), y, altura):
                candidatos.add((x, y))

    pele = set()
    for x, y in candidatos:
        vizinhos = sum((x + dx, y + dy) in candidatos for dx in (-1, 0, 1) for dy in (-1, 0, 1)) - 1
        if vizinhos >= 3:
            pele.add((x, y))

    if pele:
        valores = sorted(valor(img.getpixel(p)) for p in pele)
        minimo = valores[len(valores) // 10]
        maximo = valores[-len(valores) // 10 - 1]
        for x, y in pele:
            saida.putpixel((x, y), empalidecer(img.getpixel((x, y)), minimo, maximo))

    cabeca = [(x, y) for x, y in pele if y < altura * 0.22]
    if not cabeca:
        return saida

    topo = min(y for x, y in cabeca)
    base = max(y for x, y in cabeca)
    frente = max(x for x, y in cabeca)
    tras = min(x for x, y in cabeca)

    altura_rosto = max(1, base - topo)
    y_olho = topo + max(2, round(altura_rosto * 0.28))
    linha = [x for x, y in cabeca if y == y_olho]
    if linha:
        x_olho = max(linha) - 3
        for dx in range(0, 3):
            saida.putpixel((x_olho + dx, y_olho), OLHO)
        saida.putpixel((x_olho + 1, y_olho), OLHO_CLARO)
        for dx in range(-1, 3):
            if (x_olho + dx, y_olho - 2) in pele or img.getpixel((x_olho + dx, y_olho - 2))[3] > 0:
                saida.putpixel((x_olho + dx, y_olho - 2 + (1 if dx >= 1 else 0)), (30, 18, 24, 255))

    y_boca = topo + max(4, round(altura_rosto * 0.62))
    linha = [x for x, y in cabeca if y == y_boca]
    if linha:
        x_boca = max(linha) - 1
        saida.putpixel((x_boca - 2, y_boca), (70, 20, 30, 255))
        saida.putpixel((x_boca - 1, y_boca), (70, 20, 30, 255))
        saida.putpixel((x_boca - 1, y_boca + 1), PRESA)
        if (x_boca - 3, y_boca + 1) in pele:
            saida.putpixel((x_boca - 3, y_boca + 1), PRESA)

    return saida


if __name__ == "__main__":
    pasta = sys.argv[1] if len(sys.argv) > 1 else PASTA

    for estado in ("parado", "andando", "atacando"):
        origem = os.path.join(pasta, "humano", estado)
        if not os.path.isdir(origem):
            continue
        destino = os.path.join(pasta, "vampiro", estado)
        os.makedirs(destino, exist_ok=True)
        quadro = 0
        while os.path.exists(os.path.join(origem, f"{quadro}.png")):
            imagem = Image.open(os.path.join(origem, f"{quadro}.png"))
            transformar(imagem).save(os.path.join(destino, f"{quadro}.png"))
            quadro += 1

    print("ok")
