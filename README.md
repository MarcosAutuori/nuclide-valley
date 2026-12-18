# Nuclide Valley — Vale dos Nuclídeos

Projeto científico e educacional para construir uma representação topográfica tridimensional da estabilidade nuclear em função das meias-vidas dos nuclídeos.

## Objetivo

- Eixo horizontal X: número de massa (A).
- Eixo horizontal Y: número atômico (Z).
- Altura: transformação logarítmica decrescente da meia-vida nuclear.
- Nuclídeos estáveis ou com meia-vida próxima ou superior à idade do Universo: altura zero.
- Nuclídeos com as menores meias-vidas: altura máxima.
- A construção no Blender será dedicada exclusivamente ao vale das meias-vidas.

## Fluxo de desenvolvimento

1. Coletar os dados brutos e preservar sua proveniência.
2. Normalizar e validar as informações nucleares.
3. Calcular as alturas e os parâmetros geométricos.
4. Construir e testar as malhas no Blender executado via Google Colab.
5. Otimizar e documentar os resultados.

Fontes iniciais: [IAEA LiveChart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all) e [NNDC NuDat](https://www.nndc.bnl.gov/nudat3/).

## Convenções CSV

- Codificação UTF-8.
- Separador de colunas: vírgula.
- Separador decimal: ponto (padrão Inglês — EUA).
- Delimitador de texto: aspas duplas.
- Notação científica: `2.5e-12`.
- Dados ausentes: campos vazios.
- Nomes das colunas: inglês.

## Transformação da meia-vida

A nova implementação reaproveitará a função logarítmica inversa normalizada do projeto anterior, não a função simples 1/T.

Forma proposta: H = 100 × ln(Tmax/T) / ln(Tmax/Tmin), limitada ao intervalo [0, 100]. Nuclídeos estáveis recebem H = 0. T é a meia-vida em segundos. Os parâmetros provisórios são Tmax = 4.35e17 s e Tmin = 1.3e-21 s; serão validados após a coleta atualizada.

## Estado

Repositório inicial. A coleta, a validação dos dados e a implementação dos scripts ainda não foram realizadas.
