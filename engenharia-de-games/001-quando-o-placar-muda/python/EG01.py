"""Quando contar a entrega de um crachá? Um único pedido por vez."""


def historico(inicial, acoes, adiantar=False):
    saldo = inicial
    valores = [saldo]
    pendente = False
    for acao in acoes:
        if acao == "pedir" and not pendente:
            pendente = True
            if adiantar:  # Erro deliberado para comparação
                saldo += 1
        elif acao == "retirar" and pendente:
            pendente = False
            if not adiantar:
                saldo += 1
        elif acao == "cancelar":
            pendente = False
        valores.append(saldo)
    return valores


def adiantada(inicial, acoes):
    return historico(inicial, acoes, adiantar=True)


for inicio, fim in [(8, "retirar"), (8, "cancelar"), (12, "cancelar")]:
    passos = ["pedir", fim]
    certo = historico(inicio, passos)
    cedo = adiantada(inicio, passos)
    print(inicio, passos, "entregas", certo, "soma antecipada", cedo)
    assert certo == [inicio, inicio, inicio + int(fim == "retirar")]
    assert cedo == [inicio, inicio + 1, inicio + 1]
