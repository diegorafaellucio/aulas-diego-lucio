# Aula 04 · Variáveis e tipos em Python

[Índice do curso](https://github.com/diegorafaellucio/aulas-diego-lucio) · [Aula 03 no YouTube](https://youtu.be/mE4zFvp1cZw) · [Material da aula anterior](https://github.com/diegorafaellucio/aulas-diego-lucio/tree/main/programacao-do-zero/003-primeiro-print)

Você calculou o valor de três lápis. O cliente mudou o pedido para cinco. Por que o programa ainda mostra o total de três?

Nesta prática, você vai dar nomes aos valores, consultar os tipos com `type` e descobrir quando uma conta precisa ser refeita. Use papel e lápis para anotar sua previsão antes de cada teste.

## Escolha como praticar

Depois de baixar o ZIP, extraia os arquivos. Se estiver no GitHub, baixe o HTML e abra o arquivo no navegador para usar a atividade.

- **No navegador** · [O total mudou?](atividades/01-ficha.html) traz oito previsões com dicas. Abra a ficha da papelaria, acrescente dois lápis e compare o valor guardado com a conta atual. Depois, clique em **Recalcular o total**. A atividade funciona offline e simula os exemplos da aula.
- **No papel** · [Exercícios e gabarito](atividades/exercicios-e-gabarito.pdf) tem duas páginas para praticar. Confira o raciocínio na terceira página.
- **No JupyterLab** · Abra o [caderno para praticar](cadernos/04-variaveis-e-tipos.ipynb) e escolha Python 3. Execute os blocos de cima para baixo com **Shift + Enter**. Um bloco pode usar nomes definidos no anterior. Para tentar outra vez desde o começo, reinicie o kernel, o processo que executa o Python, e volte à primeira célula de código.
- **No terminal** · Abra a pasta desta aula e siga os [comandos abaixo](#pratique-no-terminal).

## Das caixas aos nomes

Desenhe três caixas com quatro lápis em cada uma. Depois, acrescente duas caixas iguais. Quanto você espera contar em cada desenho?

```python
caixas = 3
lapis_por_caixa = 4
print(caixas * lapis_por_caixa)
caixas = 5
print(caixas * lapis_por_caixa)
```

Uma variável é um nome associado a um valor. Em `caixas = 3`, o sinal `=` atribui o valor da direita ao nome da esquerda. O sublinhado mantém as palavras de `lapis_por_caixa` juntas. O asterisco multiplica os números. Na última linha, o Python consulta os valores que esses nomes têm naquele instante.

Agora compare `print("caixas")` com `print(caixas)`. Qual deles mostra uma palavra? Qual consulta a variável?

## Monte a ficha de uma compra

Agora contamos lápis avulsos. O cliente quer três unidades a R$ 2,50 cada. A loja informa se o produto está disponível. No código, use ponto para escrever `2.5` e aspas retas para o texto. Os preços deste exercício são fictícios.

```python
nome = "Lápis"
quantidade = 3
preco = 2.5
disponivel = True
print(nome, quantidade, preco, disponivel)
```

Para descobrir o tipo de um valor, leia os parênteses de dentro para fora. Em `print(type(nome))`, o Python consulta o tipo do valor de `nome` e mostra a resposta.

```python
print(type(nome))
print(type(quantidade))
print(type(preco))
print(type(disponivel))
```

| O que procurar na saída | Significado | Exemplo |
| --- | --- | --- |
| `str` | Texto | `"Lápis"` |
| `int` | Número inteiro | `3` |
| `float` | Número de ponto flutuante | `2.5` |
| `bool` | Valor lógico | `True` para verdadeiro ou `False` para falso |

Os valores lógicos começam com maiúscula e ficam sem aspas. Confira também `type(3)`, `type("3")` e `type(3.0)` com `print`. Que diferença fazem as aspas e o ponto?

## Qual foi a última conta?

Mantenha a ficha acima. Copie uma tabela com as colunas **linha**, **quantidade** e **total**. A cada atribuição, atualize só a coluna do nome à esquerda de `=`. Em cada `print`, registre o que você espera ler.

```python
total = quantidade * preco
print(total)
quantidade = 5
print(quantidade, total)
total = quantidade * preco
print(quantidade, total)
```

No caderno de prática, você acompanha apenas a coluna `total` nos três momentos. Na aula, dois comandos mostram também a quantidade para facilitar a comparação.

Agora retire todos os itens do pedido e recalcule. O produto ainda pode estar à venda? Descubra qual campo muda se a loja suspender as vendas.

```python
quantidade = 0
total = quantidade * preco
print(total, disponivel)
disponivel = False
print(total, disponivel)
```

## O desafio do vídeo curto

```python
print(4 * 3)
print("4" * 3)
```

Preveja as duas saídas. Depois, teste `print("4" * 2)` e `print(4 * 2)`, nessa ordem.

## Tente com cadernos

Quatro cadernos custam R$ 1,50 cada. O cliente leva só dois. Escreva um programa que mostre o total inicial, o valor guardado logo após a mudança de quantidade e o valor recalculado. Em qual linha o preço total muda?

<details>
<summary>Conferir os resultados e o caderno resolvido</summary>

| Experimento | Saída na ordem de execução | Por que acontece? |
| --- | --- | --- |
| Caixas | `12` e `20` | A segunda conta usa cinco caixas de quatro lápis. |
| Palavra e variável | `caixas` e `5` | O texto entre aspas mostra a palavra. O nome sem aspas traz o valor atual. |
| Ficha | `Lápis 3 2.5 True` | A vírgula separa os argumentos de `print`. Eles aparecem na mesma linha, separados por espaços. |
| Três formas de escrever 3 | `int`, `str`, `float` | A saída de `type` mostra o nome do tipo, como em `<class 'int'>`. |
| Lápis | `7.5`, `5 7.5`, `5 12.5` | `total` conserva o valor calculado com três unidades até a nova atribuição. |
| Pedido vazio | `0.0 True` e `0.0 False` | A loja informa a disponibilidade separadamente. |
| Asterisco | `12` e `444`. Depois, `44` e `8`. | O inteiro é multiplicado e o texto é repetido. |
| Cadernos | `6.0`, `6.0`, `3.0` | A nova quantidade entra no cálculo quando a multiplicação é feita outra vez. |

[Veja as células já executadas](cadernos/04-variaveis-e-tipos-resolvido.ipynb) ou [compare seu programa de cadernos com uma solução](python/04_cadernos.py).

</details>

## Pratique no terminal

Com o Python 3 instalado, execute um arquivo por vez. No Windows, você pode usar `py` no lugar de `python`. Os scripts usam apenas os recursos do próprio Python.

```sh
python python/04_variaveis.py
python python/04_aspas.py
python python/04_cadernos.py
python python/04_telas.py
```

O primeiro arquivo acompanha a ficha. Os dois seguintes retomam as aspas e os cadernos. O último reúne os exemplos das telas da aula e do vídeo curto.

**Se aparecer `NameError`**, confira se você executou a linha que dá valor ao nome e se escreveu o mesmo nome nas duas linhas. `preco` e `Preco` são diferentes. Se o resultado parecer antigo, verifique se a atribuição a `total` foi executada depois da última mudança em `quantidade`.

**Para a Aula 05** · Como deixar a pessoa digitar a quantidade? Vamos ler a resposta com `input` e converter o texto em um inteiro com `int`.
