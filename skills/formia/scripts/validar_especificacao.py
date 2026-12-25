#!/usr/bin/env python3
"""Valida uma especificacao de cena do Formia.

Uso: python3 validar_especificacao.py especificacao-cena.json

Confere os campos que, se faltarem, a IA vai chutar errado: camera,
horizonte, luz, vento, paleta, camadas e, para cada elemento, caixa,
ancora no chao, camada, primitivas e materiais. Tambem aponta
tangencias provaveis entre caixas de elementos da mesma camada e
elementos fora do canvas ou da margem segura.
"""
import json
import sys

OBRIGATORIOS = ["intencao", "canvas", "camera", "luz", "vento",
                "paleta", "camadas", "elementos"]
ELEMENTO_OBRIGATORIO = ["nome", "caixa", "ancora_chao", "camada",
                        "primitivas", "materiais"]


def main(caminho):
    with open(caminho, encoding="utf-8") as f:
        spec = json.load(f)
    erros, avisos = [], []

    for campo in OBRIGATORIOS:
        if campo not in spec:
            erros.append(f"campo obrigatorio ausente: {campo}")

    canvas = spec.get("canvas", {})
    largura = canvas.get("largura", 0)
    altura = canvas.get("altura", 0)
    margem = canvas.get("margem_segura", 0)

    camera = spec.get("camera", {})
    if "horizonte_y" not in camera:
        erros.append("camera sem horizonte_y: sem horizonte declarado, "
                     "cada objeto nasce numa perspectiva")
    elif altura and not 0 <= camera["horizonte_y"] <= altura:
        erros.append("horizonte_y fora do canvas")

    luz = spec.get("luz", {}).get("principal", {})
    for campo in ("direcao", "elevacao_graus"):
        if campo not in luz:
            erros.append(f"luz principal sem {campo}: sombra sem conta")

    camadas = {c.get("nome") for c in spec.get("camadas", [])}
    if len(camadas) < 2:
        avisos.append("menos de 2 camadas de profundidade: cena tende a achatar")

    elementos = spec.get("elementos", [])
    if not elementos:
        erros.append("nenhum elemento declarado")
    for el in elementos:
        nome = el.get("nome", "(sem nome)")
        for campo in ELEMENTO_OBRIGATORIO:
            if campo not in el:
                erros.append(f"elemento '{nome}' sem {campo}")
        caixa = el.get("caixa")
        if caixa and len(caixa) == 4:
            x, y, w, h = caixa
            if w <= 0 or h <= 0:
                erros.append(f"elemento '{nome}' com caixa de tamanho zero")
            if largura and (x < 0 or y < 0 or x + w > largura or y + h > altura):
                avisos.append(f"elemento '{nome}' sangra para fora do canvas "
                              "(ok so se for fundo de proposito)")
            elif margem and (x < margem or x + w > largura - margem):
                avisos.append(f"elemento '{nome}' invade a margem segura lateral")
        ancora = el.get("ancora_chao")
        if caixa and ancora and len(caixa) == 4 and len(ancora) == 2:
            if abs(ancora[1] - (caixa[1] + caixa[3])) > caixa[3] * 0.25:
                avisos.append(f"elemento '{nome}': ancora_chao longe da base da "
                              "caixa — risco de flutuar ou afundar")
        if el.get("camada") and camadas and el["camada"] not in camadas:
            erros.append(f"elemento '{nome}' em camada nao declarada: {el['camada']}")

    # tangencia provavel: caixas da mesma camada que apenas se tocam
    for i, a in enumerate(elementos):
        for b in elementos[i + 1:]:
            if a.get("camada") != b.get("camada"):
                continue
            ca, cb = a.get("caixa"), b.get("caixa")
            if not ca or not cb or len(ca) != 4 or len(cb) != 4:
                continue
            dx = max(cb[0] - (ca[0] + ca[2]), ca[0] - (cb[0] + cb[2]))
            dy = max(cb[1] - (ca[1] + ca[3]), ca[1] - (cb[1] + cb[3]))
            if -12 < dx < 24 and dy < 0 or -12 < dy < 24 and dx < 0:
                avisos.append(f"possivel tangencia entre '{a.get('nome')}' e "
                              f"'{b.get('nome')}': sobreponha >=12px ou afaste >=24px")

    for aviso in avisos:
        print(f"AVISO: {aviso}")
    for erro in erros:
        print(f"ERRO: {erro}")
    if erros:
        print(f"\n{len(erros)} erro(s), {len(avisos)} aviso(s). "
              "Corrija a especificacao antes de desenhar.")
        return 1
    print(f"\nEspecificacao valida ({len(avisos)} aviso(s)). Pode desenhar.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
