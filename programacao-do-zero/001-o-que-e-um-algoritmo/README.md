# Aula 01 · O que é um algoritmo?

[Voltar ao índice](../../README.md) · Programação do Zero · 11 min 55 s

Três caixas têm quatro lápis cada. O computador respondeu **7**. Como descobrir o que aconteceu?

Ao fim da aula você vai conseguir explicar um algoritmo em palavras, identificar o que entra e o que sai de um programa e escolher um teste que revele um erro de lógica.

## Acompanhe o vídeo

| Tempo | Atividade |
| --- | --- |
| 00:18 | Desenhe três caixas, coloque quatro traços em cada uma e anote sua previsão. |
| 01:57 | Guie o robô até a bandeira. Existe outro caminho válido? |
| 04:35 | Apague dois traços da última caixa. A regra anterior ainda funciona? |
| 06:21 | Compare o resultado do desenho com a soma e a multiplicação no Python. |
| 08:10 | Teste duas, três, uma e nenhuma caixa, sempre com dois lápis por caixa. |
| 10:29 | Conte as cadeiras disponíveis em uma sala com uma única cadeira quebrada. |

## Escolha como praticar

- **No papel** — [Baixe as atividades em PDF](atividades/exercicios-e-gabarito.pdf). As páginas 1 e 2 têm os exercícios. As soluções estão nas páginas 3 e 4.
- **No navegador** — Salve os arquivos [Lápis e cadeiras](atividades/01-lapis-e-cadeiras.html) e [Robô e testes](atividades/02-robo-e-testes.html). Abra cada arquivo localmente para preencher e imprimir.
- **No JupyterLab** — Abra [Caixas de lápis](cadernos/01-caixas-de-lapis.ipynb) ou [Teste de caixas](cadernos/02-teste-de-caixas.ipynb). Execute as células em ordem com **Shift + Enter**.

## Execute os exemplos

Com Python 3, abra o terminal na pasta desta aula e execute um arquivo por vez. No Windows, você também pode usar `py` no lugar de `python`.

```sh
python python/01_caixas.py
python python/02_testes.py
python python/03_cadeiras.py
```

Os três programas usam apenas os recursos básicos do Python.

| Exemplo | O que observar |
| --- | --- |
| [Contar os lápis](python/01_caixas.py) | O primeiro erro é proposital. Qual sinal precisa mudar? |
| [Comparar as operações](python/02_testes.py) | Quando a soma e a multiplicação dão a mesma resposta? |
| [Contar as cadeiras](python/03_cadeiras.py) | Se a cadeira for consertada, qual dos dois resultados muda? |

<details>
<summary>Conferir as respostas depois de tentar</summary>

A primeira tentativa soma 3 e 4 e mostra 7. A multiplicação conta os três grupos de quatro e mostra 12. Com cinco caixas, o resultado é 20.

Com dois lápis por caixa, a soma e o produto dão 4 quando há duas caixas. Com três caixas, a soma dá 5 e o produto dá 6. Mudar uma entrada revelou o erro.

Na sala, quatro fileiras de seis dão 24 cadeiras. Descontando uma só vez a cadeira quebrada, sobram 23 lugares. Depois do conserto, os 24 lugares ficam disponíveis.

</details>
