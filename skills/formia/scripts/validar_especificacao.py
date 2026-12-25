#!/usr/bin/env python3
"""Valida uma especificacao de cena do Formia.

Uso: python3 validar_especificacao.py especificacao-cena.json

ERRO (codigo 1): campo ausente, vazio, de tipo errado ou fora da faixa,
ou seja, decisao que a IA vai chutar errado.
AVISO (codigo 0): geometria suspeita, a conferir no desenho: elemento
fora do canvas, da margem ou dentro da caixa de texto, ancora longe da
base, tangencia provavel, primitiva desconhecida.
Codigo 2: arquivo ilegivel ou JSON invalido.

Excecoes de proposito, declaradas no elemento:
  "suspenso": true   nao toca o chao (nuvem, passaro); dispensa ancora_chao
  "sangra": true     sai do canvas ou da margem (fundo, plano fechado)
  "sob_texto": true  fica atras do texto reservado (corpo sob a legenda)
  "grupo": "parede"  peca de um conjunto (tijolos); pecas do mesmo grupo
                     podem se tocar
As caixas sao retangulos: tangencia aqui e indicio,
nao medida do contorno real.
"""
import json
import math
import re
import sys
import unicodedata

INTENCAO_DO_MODELO = "frase unica:"
PRIMITIVAS = ("caixa", "cilindro", "esfera", "cone", "capsula",
              "tubo", "prisma", "torus")
CORES = ("dominante", "secundaria", "contraste", "acento")
SOBREPOSICAO_MIN = 12
AFASTAMENTO_MIN = 24


def sem_acento(texto):
    decomposto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in decomposto if not unicodedata.combining(c))


def eh_numero(v):
    return (isinstance(v, (int, float)) and not isinstance(v, bool)
            and math.isfinite(v))


def eh_texto(v):
    return isinstance(v, str) and bool(v.strip())


def eh_cor(v):
    return isinstance(v, str) and bool(
        re.fullmatch(r"#(?:[0-9a-f]{3}|[0-9a-f]{6}|[0-9a-f]{8})", v, re.IGNORECASE))


def eh_lista_de_textos(v):
    return isinstance(v, list) and bool(v) and all(eh_texto(i) for i in v)


def eh_ponto(v):
    return isinstance(v, list) and len(v) == 2 and all(eh_numero(n) for n in v)


def eh_caixa(v):
    return (isinstance(v, list) and len(v) == 4
            and all(eh_numero(n) for n in v) and v[2] > 0 and v[3] > 0)


def entre(minimo, maximo):
    return lambda v: eh_numero(v) and minimo <= v <= maximo


def positivo(v):
    return eh_numero(v) and v > 0


TEXTO = (eh_texto, "texto preenchido")
COR = (eh_cor, "cor hexadecimal, como #FFC53D")
LISTA = (eh_lista_de_textos, "lista com ao menos um texto")
PONTO = (eh_ponto, "[x, y] em numeros")
CAIXA = (eh_caixa, "[x, y, largura, altura], com largura e altura > 0")
POSITIVO = (positivo, "numero maior que zero")

CANVAS = {"largura": POSITIVO, "altura": POSITIVO,
          "margem_segura": (entre(0, math.inf), "numero >= 0")}
CAMERA = {"altura": TEXTO, "direcao": TEXTO, "lente_mm": POSITIVO,
          "ponto_de_fuga": PONTO}
LUZ = {"direcao": TEXTO, "cor": COR,
       "elevacao_graus": (entre(-90, 90), "numero entre -90 e 90")}
VENTO = {"direcao": TEXTO, "forca": TEXTO}
CAMADA = {"nome": TEXTO, "escala": POSITIVO,
          "veu_atmosferico": (entre(0, 1), "numero entre 0 e 1")}
ELEMENTO = {"nome": TEXTO, "caixa": CAIXA, "ancora_chao": PONTO,
            "camada": TEXTO, "primitivas": LISTA, "materiais": LISTA}
EXCECOES = {
    **{campo: (lambda v: isinstance(v, bool), "true ou false")
       for campo in ("suspenso", "sangra", "sob_texto")},
    "grupo": TEXTO,
}


def conferir(objeto, regras, onde, erros):
    """Registra cada campo fora da regra; devolve so os campos validos."""
    if not isinstance(objeto, dict):
        erros.append(f"{onde}: deve ser um objeto preenchido")
        return {}
    validos = {}
    for campo, (regra, esperado) in regras.items():
        if campo not in objeto:
            erros.append(f"{onde} sem {campo}")
        elif not regra(objeto[campo]):
            erros.append(f"{onde}.{campo} invalido: esperado {esperado}")
        else:
            validos[campo] = objeto[campo]
    return validos


def conferir_lista(spec, campo, erros):
    lista = spec.get(campo)
    if not isinstance(lista, list) or not lista:
        erros.append(f"{campo}: deve ser uma lista com ao menos um item")
        return []
    return lista


def vao(a, b):
    """Distancia entre duas caixas; negativa quando se sobrepoem."""
    dx = max(b[0] - (a[0] + a[2]), a[0] - (b[0] + b[2]))
    dy = max(b[1] - (a[1] + a[3]), a[1] - (b[1] + b[3]))
    return math.hypot(dx, dy) if dx > 0 and dy > 0 else max(dx, dy)


def conferir_posicao(nome, el, canvas, caixa_texto, avisos):
    caixa = el.get("caixa")
    if not caixa:
        return
    x, y, w, h = caixa
    if len(canvas) == len(CANVAS) and not el.get("sangra"):
        largura, altura = canvas["largura"], canvas["altura"]
        # a margem e declarada sobre a largura; na vertical vale a mesma fracao
        mx = canvas["margem_segura"]
        my = mx * altura / largura
        if x < 0 or y < 0 or x + w > largura or y + h > altura:
            avisos.append(f"elemento '{nome}' sangra para fora do canvas "
                          "(se for de proposito, declare \"sangra\": true)")
        elif x < mx or y < my or x + w > largura - mx or y + h > altura - my:
            avisos.append(f"elemento '{nome}' invade a margem segura "
                          f"({mx:g} px nas laterais, {my:g} px em cima e embaixo)")
    if caixa_texto and not el.get("sob_texto") and vao(caixa, caixa_texto) < 0:
        avisos.append(f"elemento '{nome}' entra na caixa de texto reservada "
                      "(se for de proposito, declare \"sob_texto\": true)")
    ancora = el.get("ancora_chao")
    if ancora:
        if abs(ancora[1] - (y + h)) > h * 0.25:
            avisos.append(f"elemento '{nome}': ancora_chao longe da base da "
                          "caixa — risco de flutuar ou afundar")
        if not x - w * 0.25 <= ancora[0] <= x + w * 1.25:
            avisos.append(f"elemento '{nome}': ancora_chao fora da caixa na "
                          "horizontal — o apoio nao esta sob o elemento")


def validar(spec):
    erros, avisos = [], []
    if not isinstance(spec, dict):
        return ["a especificacao deve ser um objeto JSON"], avisos

    intencao = spec.get("intencao")
    if not eh_texto(intencao):
        erros.append("intencao ausente ou vazia")
    elif sem_acento(intencao).startswith(INTENCAO_DO_MODELO):
        erros.append("intencao ainda tem o texto do modelo: descreva a cena")

    canvas = conferir(spec.get("canvas"), CANVAS, "canvas", erros)
    altura = canvas.get("altura", math.inf)
    conferir(spec.get("camera"), {
        **CAMERA, "horizonte_y": (entre(0, altura), "numero dentro do canvas"),
    }, "camera", erros)
    luz = spec.get("luz")
    conferir(luz.get("principal") if isinstance(luz, dict) else None,
             LUZ, "luz.principal", erros)
    conferir(spec.get("vento"), VENTO, "vento", erros)
    conferir(spec.get("paleta"), {c: COR for c in CORES}, "paleta", erros)

    camadas = {conferir(c, CAMADA, f"camadas[{i}]", erros).get("nome")
               for i, c in enumerate(conferir_lista(spec, "camadas", erros))}
    if len(camadas) == 1:
        avisos.append("menos de 2 camadas de profundidade: cena tende a achatar")

    caixa_texto = None
    if spec.get("texto") is not None:
        caixa_texto = conferir(spec["texto"], {"caixa_reservada": CAIXA},
                               "texto", erros).get("caixa_reservada")

    elementos = []
    for i, bruto in enumerate(conferir_lista(spec, "elementos", erros)):
        regras = dict(ELEMENTO)
        if isinstance(bruto, dict):
            regras.update({c: r for c, r in EXCECOES.items() if c in bruto})
            if bruto.get("suspenso") is True:
                del regras["ancora_chao"]
        el = conferir(bruto, regras, f"elementos[{i}]", erros)
        nome = el.get("nome", f"elementos[{i}]")
        if "camada" in el and el["camada"] not in camadas:
            erros.append(f"elemento '{nome}' em camada nao declarada: {el['camada']}")
        for primitiva in el.get("primitivas", []):
            if not any(p in sem_acento(primitiva) for p in PRIMITIVAS):
                avisos.append(f"elemento '{nome}': primitiva desconhecida "
                              f"'{primitiva}' (use {', '.join(PRIMITIVAS)})")
        conferir_posicao(nome, el, canvas, caixa_texto, avisos)
        if "caixa" in el:
            elementos.append((nome, el["caixa"], el.get("grupo")))

    # contornos que apenas se tocam leem ambiguo em qualquer camada
    for i, (nome_a, a, grupo_a) in enumerate(elementos):
        for nome_b, b, grupo_b in elementos[i + 1:]:
            if grupo_a and grupo_a == grupo_b:
                continue
            if -SOBREPOSICAO_MIN < vao(a, b) < AFASTAMENTO_MIN:
                avisos.append(f"possivel tangencia entre '{nome_a}' e '{nome_b}': "
                              f"sobreponha >={SOBREPOSICAO_MIN}px ou "
                              f"afaste >={AFASTAMENTO_MIN}px")
    return erros, avisos


def main(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            spec = json.load(f)
    except (OSError, ValueError) as erro:
        print(f"ERRO: nao foi possivel ler {caminho}: {erro}", file=sys.stderr)
        return 2

    erros, avisos = validar(spec)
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
