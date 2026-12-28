# Engenharia de Games · 00 · Do PS1 ao PC

[Atividade no navegador](atividades/01-robo.html) · [Programa em Python](python/EG00.py) · [Caderno do JupyterLab](python/Robo.ipynb)

**Dois robôs de papel terminaram em B5. Será que fizeram o mesmo caminho?**

Imagine que você está levando um programa para outro computador. Você quer preservar o comportamento que já conhece. Que dados ajudariam a perceber uma mudança que dura só um instante?

Neste exercício, o estado observado é a **casa que o robô ocupa**. A letra indica a coluna e o número indica a linha, de cima para baixo. O primeiro passo é colocar o robô em A1. Depois, ele muda de casa 29 vezes. Ao todo, registramos **30 posições**. Cada registro é um ponto de comparação.

## 1. Faça uma previsão

Desenhe um quadrado com quatro casas, como este.

| Linha | Coluna B | Coluna C |
| --- | --- | --- |
| 3 | B3 | C3 |
| 4 | B4 | C4 |

Ponha duas moedas em B3, no ponto 16. Mova a primeira para a direita e depois para baixo. Mova a segunda para baixo e depois para a direita. Antes de experimentar no navegador, anote a posição de cada moeda nos pontos 17 e 18.

**Se você tirasse uma foto apenas no ponto 18, o que ficaria de fora?**

## 2. Confira no navegador

Extraia o ZIP e abra [01-robo.html](atividades/01-robo.html) no navegador. A atividade funciona sem internet.

1. Em **Mesmo caminho**, veja o placar final. Clique em **Reiniciar** para observar o percurso desde A1.
2. Clique em **Inverter a curva**. A tela para no ponto 16. Confira a posição das moedas.
3. Clique em **Próximo** uma vez. Qual é a primeira diferença? Clique mais uma vez. O que acontece com o placar?
4. Clique em **30** para ir ao fim. Depois, escolha **Mesmo caminho** e compare os resultados.

O placar mostra quantas posições coincidem entre as que já foram observadas. Você também pode selecionar a barra e usar as setas do teclado.

<details>
<summary>Conferir as posições e explicar o placar</summary>

| Ponto | Referência | Curva invertida | Posições iguais até aqui |
| --- | --- | --- | --- |
| 16 | B3 | B3 | 16/16 |
| 17 | C3 | B4 | 16/17 |
| 18 | C4 | C4 | 17/18 |
| 30 | B5 | B5 | 29/30 |

Uma foto no ponto 18 mostraria as duas moedas em C4. O histórico preserva a diferença que apareceu um ponto antes. Ao desfazer a troca, os 30 registros coincidem.

**O limite do teste** é o que escolhemos registrar. As 30 posições iguais dizem que as casas coincidiram nos pontos conferidos. Para comparar a velocidade, por exemplo, também precisaríamos anotar quando cada robô passou por cada casa.

</details>

## 3. Confira com Python

Com Python 3.8 ou posterior, abra o terminal na pasta deste arquivo e execute o comando abaixo. O programa usa apenas recursos do Python.

```sh
python python/EG00.py
```

Se o comando do seu sistema for `python3` ou `py`, use-o no lugar de `python`. A primeira execução de `mostrar` usa uma cópia da rota original. A segunda troca uma casa. Cada `assert` verifica se o resultado foi o previsto. Se a verificação falhar, o Python avisa com `AssertionError`.

Se já usa JupyterLab, abra [Robo.ipynb](python/Robo.ipynb) ao lado de `EG00.py` e execute as células de cima para baixo com **Shift + Enter**. As listas do Python começam no índice zero. Por isso, o ponto 17 fica em `rota[16]`.

## 4. Desafio de outra curva

Mantenha a troca no ponto 17. Observe os pontos 19, 20 e 21 da referência. O trajeto é D4 → D3 → E3. Como chegar de D4 a E3 mudando só a casa do meio? Faça uma previsão para o placar e a casa final.

<details>
<summary>Testar a segunda curva</summary>

No fim de uma cópia de `EG00.py`, acrescente estas linhas e execute o arquivo novamente.

```python
rota[19] = "E4"
mostrar(rota)
assert comparar(rota) == [(17, "C3", "B4"), (20, "D3", "E4")]
```

O trecho vira D4 → E4 → E3. O placar fica em **28/30** e os dois robôs ainda terminam em B5.

</details>

## Do exercício para a série

O robô de papel é um exemplo independente para praticar a comparação de estados. Os placares desta atividade se referem às rotas do exercício. Veja também o [projeto independente de fãs apresentado na série](https://github.com/diegorafaellucio/digimon-cel).

Na próxima aula, troque a casa de um robô pelos pontos de uma cidade. Se o placar final está certo, como descobrir se ele aumentou cedo demais?
