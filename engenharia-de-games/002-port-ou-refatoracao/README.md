# EG02 · Levar Digimon World para o PC é refatorar?

[Engenharia de Games](https://www.youtube.com/playlist?list=PLPmvHB29k4Mc) · [Episódio anterior](https://youtu.be/pL2A0W5rzXY) · [Projeto de fãs](https://github.com/diegorafaellucio/digimon-cel)

Imagine uma partida em que a cidade tem 49 pontos. Você vence um duelo e só recebe mais dois pontos no fim da conversa. Outra versão acrescenta os pontos na vitória. Ambas acabam em 51. **Qual valor cada uma mostra durante a conversa?**

## Experimente em uma feira

Abra [o laboratório de etiquetas](atividades/etiquetas.html) no navegador depois de baixar e extrair a pasta. Funciona localmente. Se estiver lendo pelo GitHub, use o botão para baixar o arquivo HTML antes de abri-lo. O jogo e seus recursos não são necessários.

1. Dois lotes trazem três etiquetas cada. Há mais quatro etiquetas avulsas. Anote o total.
2. Refaça a conta em duas linhas. Calcule primeiro o subtotal dos lotes e depois some as avulsas.
3. Agora troque a quantidade por lote de três para quatro. Qual resultado você espera?
4. Selecione **Só avulsas**. Por que esse caso não detecta a troca?
5. Encontre a menor compra que detecta a troca. Depois tente o desafio dos pacotes de cinco.

## Confira em Python

Use Python 3.8 ou mais recente. O programa usa apenas a biblioteca padrão. Na pasta que contém este arquivo, execute no terminal do Windows

```powershell
py -3 python/EG02.py
```

No Linux ou macOS, use `python3 python/EG02.py`. Se já usa o JupyterLab com Python, abra [Etiquetas.ipynb](python/Etiquetas.ipynb) e execute as células em ordem com **Shift + Enter**. Mantenha [EG02.py](python/EG02.py) na mesma pasta do caderno.

## Gabarito comentado

| Lotes | Avulsas | Original | Reorganizada | Regra de 4 |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 10 | 10 | 12 |
| 0 | 4 | 4 | 4 | 4 |
| 1 | 0 | 3 | 3 | 4 |

Com zero lotes, qualquer tamanho multiplicado por zero produz zero. Um lote sem avulsas já expõe a diferença. No desafio, dois lotes de cinco mais quatro avulsas dão **14**.

Substitua `subtotal` por `lotes * 3` na última linha da versão reorganizada. As duas expressões são iguais para quaisquer quantidades inteiras não negativas de lotes e avulsas. Os três testes ajudam a localizar problemas e a explicação algébrica cobre inclusive casos que não executamos.

## Três perguntas para revisar código

- **Onde roda?** Adaptar um jogo do PlayStation para o PC é um *port*. Veja a [revisão do README usada na aula](https://github.com/diegorafaellucio/digimon-cel/blob/c18f869afac1275575c3aacc448b33605d378cc5/README.md). Para compilar essa prévia, são necessários recursos locais.
- **Como foi escrito?** Reorganizar a conta preservando o comportamento combinado é uma [refatoração](https://refactoring.com/). Um port pode incluir refatorações.
- **Quando muda?** Durante a conversa, o placar mostra 49 na primeira versão e 51 na segunda. Antecipar os pontos muda uma regra que o jogador observa. Confira o [teste em Rust de EG01](https://github.com/diegorafaellucio/digimon-cel/blob/c18f869afac1275575c3aacc448b33605d378cc5/pc/src/ensaio_continuo.rs#L11542-L11639).

Para praticar uma revisão, separe dois pedidos. No primeiro, justifique por que a conta reorganizada preserva os resultados. No segundo, atualize os valores esperados para os lotes maiores e explique que caso falharia com a regra anterior.

