"""EG02 · Etiquetas da feira. Use inteiros não negativos."""


def original(lotes, avulsas):
    return lotes * 3 + avulsas


def organizada(lotes, avulsas):
    etiquetas_por_lote = 3
    subtotal = lotes * etiquetas_por_lote
    return subtotal + avulsas


def regra_nova(lotes, avulsas, tamanho=4):
    return lotes * tamanho + avulsas


def conferir():
    casos = [(2, 4, 10, 12), (0, 4, 4, 4), (1, 0, 3, 4)]
    print("lotes  soltas    antes    depois   nova")
    for lotes, avulsas, esperado, novo in casos:
        antes = original(lotes, avulsas)
        depois = organizada(lotes, avulsas)
        nova = regra_nova(lotes, avulsas)
        assert antes == depois == esperado
        assert nova == novo
        print(f"{lotes:>3}{avulsas:>8}{antes:>10}{depois:>10}{nova:>7}")
    assert regra_nova(2, 4, 5) == 14


if __name__ == "__main__":
    conferir()
