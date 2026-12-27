# Aula 02 · Teste de mesa

[Índice](../../README.md) · Programação do Zero · [Aula anterior](../001-o-que-e-um-algoritmo/README.md)

Duas contagens terminam em 12 lápis. Será que os valores também coincidiram depois da segunda caixa?

No **teste de mesa**, você segue as instruções com papel e lápis. Ao anotar o valor de cada passo, consegue prever o resultado e localizar a primeira linha em que uma conta saiu do esperado.

## Primeiro, faça uma previsão

São três caixas com quatro lápis cada. O nome `total` guarda a quantidade já contada. Leia a expressão à direita de `=` e só depois guarde o resultado no nome à esquerda. Assim, `total = total + 4` usa o valor anterior de `total`, soma 4 e guarda o novo valor.

Copie a tabela e preencha uma linha por vez.

| Passo | Instrução | Total |
| --- | --- | --- |
| Início | `total = 0` | 0 |
| Caixa 1 | `total = total + 4` | |
| Caixa 2 | `total = total + 4` | |
| Caixa 3 | `total = total + 4` | |

Se a segunda caixa tiver só dois lápis, qual linha da tabela será a primeira a mudar?

## Escolha onde praticar

- **Papel** · [Baixe a folha de exercícios](atividades/exercicios-e-gabarito.pdf). Imprima as páginas 1 e 2. Confira o gabarito comentado na página 3.
- **Navegador** · [Baixe a atividade interativa](atividades/01-teste-de-mesa.html) e abra o arquivo no seu navegador. Ela funciona sem internet. Digite cada previsão e pressione **Enter** ou **Conferir**. Você pode usar **Dica** ou voltar a outro exercício. Os registros duram enquanto a página estiver aberta.
- **JupyterLab** · Abra o [caderno para praticar](cadernos/02-Teste-de-mesa.ipynb). Cada bloco de código é uma célula independente. Preveja o valor final e execute apenas aquela célula com **Shift + Enter**. A última linha, `total`, mostra o valor guardado.

### Roteiro do caderno

| Célula | O que observar |
| --- | --- |
| 1 · Três caixas iguais | Sua tabela prevê o valor que aparece na tela? |
| 2 · Menos lápis no meio | Que total mudou primeiro? |
| 3 · Erro proposital | Que diferença faz guardar `4` em vez de somar `4`? |
| 4 · Mais lápis no fim | Compare o último total com o da célula 1. E o da segunda caixa? |

Se você preferir trabalhar no terminal, abra a pasta desta aula com Python 3 instalado e rode cada arquivo separadamente. No Windows, você pode usar `py` no lugar de `python`.

```sh
python python/01_caixas.py
python python/02_encontre_o_erro.py
python python/03_compare_as_caixas.py
python python/04_onibus.py
```

Os programas usam apenas o Python. A linha que mostra o resultado no terminal já está pronta. Na próxima aula, você vai aprender a escrevê-la.

## Desafio de transferência

Um ônibus sai com cinco passageiros. Na primeira parada sobem três, na segunda descem dois e na última sobem quatro. Anote o total inicial e o total após cada parada. Confira com o [programa do ônibus](python/04_onibus.py).

<details>
<summary>Conferir as respostas e o erro de lógica</summary>

| Exemplo | Início | Passo 1 | Passo 2 | Passo 3 |
| --- | ---: | ---: | ---: | ---: |
| Caixas com 4, 4 e 4 | 0 | 4 | 8 | 12 |
| Caixas com 4, 2 e 4 | 0 | 4 | 6 | 10 |
| Instrução errada na caixa 2 | 0 | 4 | 4 | 8 |
| Caixas com 4, 2 e 6 | 0 | 4 | 6 | 12 |
| Passageiros no ônibus | 5 | 8 | 6 | 10 |

Na terceira célula, a instrução `total = 4` grava o número 4 de novo. Para contar os quatro lápis da segunda caixa, troque essa linha por `total = total + 4` e execute a célula inteira. O resultado final muda de 8 para 12.

Compare a primeira contagem com a quarta. Ambas chegam a 12, mas depois da segunda caixa os totais eram 8 e 6. O teste de mesa deixa essa diferença visível.

[Veja o caderno com as quatro saídas](cadernos/02-Teste-de-mesa-resolvido.ipynb).

</details>
