# Quantos lápis há em três caixas com quatro lápis em cada uma?
# Antes de executar, desenhe as caixas e conte os lápis.

# Tentativa 1. O erro é intencional. A soma dá 7.
# O 3 conta caixas. O 4 conta os lápis dentro de cada caixa.
caixas = 3
lapis_por_caixa = 4
total = caixas + lapis_por_caixa
print(total)

# Tentativa 2. Troque só o sinal. Três grupos de quatro são 4 + 4 + 4.
caixas = 3
lapis_por_caixa = 4
total = caixas * lapis_por_caixa
print(total)  # 12 lápis

# Tentativa 3. E se chegarem mais duas caixas iguais?
caixas = 5
lapis_por_caixa = 4
total = caixas * lapis_por_caixa
print(total)  # 20 lápis
