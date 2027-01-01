"""Confere os números publicados e pode renderizar a imagem com Pillow."""

import argparse
import csv
from collections import defaultdict
from math import isclose, isfinite
from pathlib import Path
from statistics import fmean

PASTA = Path(__file__).resolve().parent
METRICAS = (
    ("ram_webgl_mib", "RAM privada no WebGL2",
     "Média de 10 amostras durante a cena", " MiB", 2, 500),
    ("cpu_webgl_pct", "CPU no WebGL2",
     "Média de 10 amostras, em % da capacidade total", "%", 3, 1.25),
    ("carga_local_ms", "Carregamento da página local",
     "Tempo da navegação até o fim do evento de carregamento", " ms", 1, 150),
)


def ler_csv(arquivo):
    with (PASTA / arquivo).open(encoding="utf-8", newline="") as arquivo_csv:
        return list(csv.DictReader(arquivo_csv))


def calcular_resultados():
    amostras = defaultdict(list)
    for amostra in ler_csv("amostras.csv"):
        amostras[amostra["navegador"]].append(amostra)

    resultados = {}
    for rodada in ler_csv("rodadas.csv"):
        nome = rodada["navegador"]
        linhas = amostras.pop(nome)
        if [int(linha["indice"]) for linha in linhas] != list(range(1, 11)):
            raise ValueError(f"WebGL2 incompleto para {nome}")
        ram = [int(linha["ram_privada_bytes"]) for linha in linhas]
        cpu = [float(linha["cpu_pct"]) for linha in linhas if linha["cpu_pct"]]
        carga = float(rodada["carga_local_ms"])
        if min(ram) <= 0 or not all(0 <= valor <= 100 for valor in cpu):
            raise ValueError(f"Amostra fora do intervalo para {nome}")
        if not isfinite(carga) or carga <= 0:
            raise ValueError(f"Tempo de carga inválido para {nome}")
        resultados[nome] = {
            "ram_webgl_mib": fmean(ram) / 2**20,
            "cpu_webgl_pct": fmean(cpu) if len(cpu) == len(linhas) else None,
            "carga_local_ms": carga,
            "amostras_cpu": len(cpu),
        }
    if amostras:
        raise ValueError("Há amostras sem rodada correspondente")
    return resultados


def conferir_resultados(resultados):
    publicados = {}
    for linha in ler_csv("resultados.csv"):
        navegador = linha.pop("navegador")
        if navegador in publicados:
            raise ValueError(f"Resultado repetido para {navegador}")
        publicados[navegador] = linha
    if publicados.keys() != resultados.keys():
        raise ValueError("As rodadas e o resumo contêm navegadores diferentes")

    for nome, medidas in resultados.items():
        for campo, valor in medidas.items():
            texto = publicados[nome][campo]
            if valor is None:
                coincide = texto == ""
            else:
                coincide = bool(texto) and isclose(valor, float(texto))
            if not coincide:
                raise ValueError(f"Resumo divergente: {nome}, {campo}")


def desenhar_grafico(resultados, destino):
    from PIL import Image, ImageDraw, ImageFont

    fonte = Path("C:/Windows/Fonts")
    def normal(tamanho):
        return ImageFont.truetype(str(fonte / "segoeui.ttf"), tamanho)

    def destaque(tamanho):
        return ImageFont.truetype(str(fonte / "segoeuib.ttf"), tamanho)

    largura = 1120
    grupos = [sorted((medidas[chave], nome) for nome, medidas in resultados.items()
                    if medidas[chave] is not None) for chave, *_ in METRICAS]
    alturas = [92 + len(grupo) * 34 + 16 for grupo in grupos]
    altura = 151 + sum(alturas) + 16 * (len(grupos) - 1) + 101
    imagem = Image.new("RGB", (largura, altura), "#13121c")
    desenho = ImageDraw.Draw(imagem)

    texto = "#f7f4ff"
    secundario = "#c0bbd0"
    cor_kyzi = "#68e1cb"
    desenho.text((48, 38), "Comparativo de navegadores", font=destaque(48), fill=texto)
    desenho.text((50, 105), "Windows 11  ·  31 dez 2026  ·  Uma rodada válida por navegador",
                 font=normal(24), fill=secundario)

    topo = 151
    nome_fonte = normal(23)
    nome_kyzi_fonte = destaque(23)
    valor_fonte = destaque(22)
    for metrica, grupo, caixa in zip(METRICAS, grupos, alturas):
        _, titulo, detalhe, unidade, precisao, escala = metrica
        x_barra = 238
        fim_barra = 900
        largura_barra = fim_barra - x_barra
        maximo = max(escala, grupo[-1][0])

        desenho.rounded_rectangle((48, topo, 1072, topo + caixa),
                                  radius=21, fill="#211f30", outline="#353147", width=2)
        desenho.text((72, topo + 15), titulo, font=destaque(30), fill=texto)
        desenho.text((72, topo + 53), detalhe, font=normal(20), fill=secundario)
        for indice, (valor, nome) in enumerate(grupo):
            y = topo + 105 + indice * 34
            e_kyzi = nome == "Kyzi"
            desenho.text((72, y), nome, font=nome_kyzi_fonte if e_kyzi else nome_fonte,
                         fill=cor_kyzi if e_kyzi else texto, anchor="lm")
            desenho.rounded_rectangle((x_barra, y - 7, fim_barra, y + 7),
                                      radius=7, fill="#38344b")
            comprimento = round(valor / maximo * largura_barra)
            desenho.rounded_rectangle((x_barra, y - 7, x_barra + comprimento, y + 7),
                                      radius=7, fill=cor_kyzi if e_kyzi else "#b4a7e8")
            rotulo = f"{valor:.{precisao}f}".replace(".", ",") + unidade
            desenho.text((1048, y), rotulo, font=valor_fonte,
                         fill=cor_kyzi if e_kyzi else texto, anchor="rm")
        topo += caixa + 16

    desenho.text((50, topo + 5), "Comparador 2.1  ·  Perfis em uso  ·  Área útil e escala variaram",
                 font=normal(22), fill=secundario)
    desenho.text((50, topo + 40), "Dados em github.com/Dounty67/Kyzi/tree/main/benchmark",
                 font=normal(22), fill=cor_kyzi)
    imagem.save(destino, optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grafico", type=Path, help="Caminho do PNG a gerar no Windows com Pillow")
    argumentos = parser.parse_args()

    resultados = calcular_resultados()
    conferir_resultados(resultados)
    print(f"{len(resultados)} rodadas conferidas com as amostras publicadas.")
    if argumentos.grafico:
        desenhar_grafico(resultados, argumentos.grafico)


if __name__ == "__main__":
    main()
