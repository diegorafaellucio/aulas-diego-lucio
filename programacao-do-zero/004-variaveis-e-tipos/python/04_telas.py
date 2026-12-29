# Cada trecho começa com os valores usados em uma tela da aula ou do vídeo curto.
# Rode o arquivo inteiro ou copie um trecho de cada vez para o JupyterLab.

# 01 · Três caixas de quatro lápis
caixas = 3
lapis_por_caixa = 4
print(caixas * lapis_por_caixa)

# 02 · E se forem cinco caixas?
caixas = 5
lapis_por_caixa = 4
print(caixas * lapis_por_caixa)

# 03 · Compare o texto entre aspas e o nome da variável
caixas = 5
print("caixas")
print(caixas)

# 04 · Leia os quatro campos da ficha da loja
nome = "Lápis"
quantidade = 3
preco = 2.5
disponivel = True
print(nome, quantidade, preco, disponivel)

# 05 · Confira texto e número inteiro
nome = "Lápis"
quantidade = 3
print(type(nome))
print(type(quantidade))

# 06 · Confira o tipo do preço e o da disponibilidade
preco = 2.5
disponivel = True
print(type(preco))
print(type(disponivel))

# 07 · Compare as três formas de escrever o número 3
print(type(3))
print(type("3"))
print(type(3.0))

# 08 · Calcule com a quantidade inicial
quantidade = 3
preco = 2.5
total = quantidade * preco
print(total)

# 09 · Atualize somente a quantidade
quantidade = 3
preco = 2.5
total = quantidade * preco
quantidade = 5
print(quantidade, total)

# 10 · Refaça a conta depois de mudar a quantidade
quantidade = 3
preco = 2.5
total = quantidade * preco
quantidade = 5
total = quantidade * preco
print(quantidade, total)

# 11 · A loja suspendeu a venda e o pedido está vazio
quantidade = 0
preco = 2.5
disponivel = False
print(quantidade * preco, disponivel)

# 12 · Compare multiplicação e repetição
print(4 * 3)
print("4" * 3)

# 13 · Troque a ordem e faça só duas repetições
print("4" * 2)
print(4 * 2)

# 14 · Quanto custam quatro cadernos?
quantidade = 4
preco = 1.5
total = quantidade * preco
print(total)

# 15 · Agora a compra tem apenas dois cadernos
quantidade = 2
preco = 1.5
total = quantidade * preco
print(total)

# 16 · Leia o valor atual, some uma unidade e guarde o resultado
quantidade = 4
quantidade = quantidade + 1
print(quantidade)
