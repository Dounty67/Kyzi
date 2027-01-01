# Comparativo de navegadores no Windows 11

Em 31 de dezembro de 2026, observamos sete navegadores abrindo a mesma página local no Windows 11. Este relatório usa uma rodada concluída por navegador e os arquivos gerados pelo **Comparador de Navegadores 2.1**, em modo observador.

[Comparativo de navegadores no site](https://dounty67.github.io/Kyzi/comparativo/) · [Ver o gráfico](../midia/comparativo-navegadores.png)

## Resultados publicados

| Navegador | RAM privada no WebGL2 (MiB) | CPU total no WebGL2 (%) | Carga local (ms) |
|:---|---:|---:|---:|
| Brave | 147,80 | 0,805 | 64,6 |
| Firefox | 469,62 | 0,716 | 143,0 |
| **Kyzi** | **149,17** | **1,104** | **50,3** |
| Lys | 137,93 | 0,790 | 64,2 |
| Opera One | 366,05 | — | 80,9 |
| Opera GX | 481,21 | — | 55,6 |
| Vivaldi | 315,29 | 0,727 | 55,1 |

- [Resultados em CSV](resultados.csv) com os valores antes do arredondamento.
- [70 amostras de recursos](amostras.csv), dez por navegador. As colunas registram o instante relativo à fase, a duração da amostra, a RAM física privada em bytes e o uso de CPU em porcentagem da capacidade total da máquina.
- [As sete rodadas](rodadas.csv) com horário UTC, área útil em pixels CSS, proporção de pixels (`devicePixelRatio`), tempo de carga, ID da coleta e SHA-256 dos dois arquivos originais. O CSV publica os campos usados na análise.

## Como foi medido

1. O operador abriu uma página local com 120 itens no navegador indicado e declarou uma aba de teste. O coletor observou os processos atribuídos ao navegador com o perfil já em uso. Tamanho da área útil e proporção de pixels variaram entre rodadas e estão registrados no CSV.
2. Após cerca de seis segundos de repouso, a página executou a mesma cena WebGL2 em um canvas de 800 × 400. A cena fez 600 desenhos em aproximadamente 20 segundos. A assinatura da carga registrada nas sete rodadas foi `5ebb14a04f2aa6d708323d9a6fb2e01d1611bb44afa294e3c178100c262ea4d2`.
3. A RAM do gráfico é a média aritmética de dez amostras WebGL2 dividida por 1.048.576, em MiB. A CPU é a média das dez leituras percentuais. A carga local é o `loadEventEnd` da API Navigation Timing, em milissegundos desde o início da navegação.

A CPU do Opera One e do Opera GX ficou com nove leituras disponíveis em cada rodada. As lacunas aparecem vazias nas amostras e essas duas médias ficaram fora do gráfico. A GPU não teve calibração confirmada. A rodada do Chrome foi descartada após aparecer um processo de atualização que a coleta não conseguiu atribuir.

Cada valor descreve aquela execução. Os perfis existentes, a área útil variável e uma única rodada por navegador limitam o que se pode concluir sobre outros sites ou máquinas.

## Conferir os números

Com Python 3, execute na raiz do repositório.

```sh
python benchmark/processar.py
```

O script recalcula os resultados a partir dos dois CSVs de medição. No Windows, com Pillow instalado, também é possível reproduzir a imagem publicada.

```sh
python benchmark/processar.py --grafico comparativo.png
```

## English summary

This is a Windows 11 observation of one valid run per browser on the same local page. It reports private physical memory and total machine CPU share during a roughly 20-second WebGL2 scene, plus local page load time. The CSV files provide the samples and run metadata. Browser profiles, viewport sizes and pixel ratios varied. GPU data and incomplete CPU series were excluded from the chart.
