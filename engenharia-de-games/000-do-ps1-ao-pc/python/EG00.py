"""Compare as posições de dois robôs de papel. Use Python 3.8 ou posterior."""

REFERENCIA = """
A1 B1 C1 D1 E1 F1 G1
G2 F2 E2 D2 C2 B2 A2
A3 B3 C3 C4 D4 D3 E3 F3 G3 G4
G5 F5 E5 D5 C5 B5
""".split()


def comparar(outra_rota):
    """Numere as posições a partir de 1 e guarde só o que mudou."""
    if len(outra_rota) != len(REFERENCIA):
        raise ValueError("As duas rotas precisam ter o mesmo número de pontos.")
    diferencas = []
    for ponto, casa in enumerate(REFERENCIA, start=1):
        nova = outra_rota[ponto - 1]
        if casa != nova:
            diferencas.append((ponto, casa, nova))
    return diferencas


def mostrar(outra_rota):
    diferencas = comparar(outra_rota)
    for ponto, casa, nova in diferencas:
        print(f"Ponto {ponto} = {casa} na referência e {nova} na nova rota")
    total = len(REFERENCIA)
    print(f"{total - len(diferencas)}/{total} posições iguais")
    print(f"Destino das duas rotas = {REFERENCIA[-1]} e {outra_rota[-1]}")


if __name__ == "__main__":
    rota = REFERENCIA.copy()
    assert len(rota) == 30
    assert comparar(rota) == []
    mostrar(rota)
    print()

    # O ponto 17 ocupa o índice 16, pois Python começa pelo índice zero.
    rota[16] = "B4"
    assert comparar(rota) == [(17, "C3", "B4")]
    mostrar(rota)
