# Quantas pessoas podem se sentar em quatro fileiras de seis cadeiras
# se uma única cadeira da sala estiver quebrada?

fileiras = 4
cadeiras_por_fileira = 6
quebradas = 1

# Primeiro conte todas as cadeiras, inclusive a quebrada.
total = fileiras * cadeiras_por_fileira
print(total)  # 24 cadeiras

# Desconte a cadeira quebrada uma única vez, depois de calcular o total.
lugares_disponiveis = total - quebradas
print(lugares_disponiveis)  # 23 pessoas podem se sentar

# Experimente trocar 1 por 0. Qual das duas respostas muda?
