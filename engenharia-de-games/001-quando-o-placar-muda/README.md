# Engenharia de Games · 01 · Quando o placar deve mudar?

[Índice do curso](../../README.md) · [Atividade para o navegador](atividades/01-balcao.html) · [Exemplo em Python](python/EG01.py)

A cidade tem 49 pontos de prosperidade. Você vence um duelo. O dinheiro aumenta, mas a conversa continua. A cidade já deveria ter ganhado dois pontos?

Nesta aula, você vai acompanhar uma sequência de acontecimentos e encontrar um erro que passa despercebido quando a gente olha apenas o resultado final. Basta saber contar. Você pode fazer as previsões no papel, sem instalar o jogo.

## 1. Antes de abrir o código

Desenhe três quadrinhos. Copie o primeiro número e preencha os outros dois com a sua previsão.

| Antes do duelo | Conversa depois da vitória | Conversa encerrada |
| --- | --- | --- |
| 49 | ? | ? |

<details>
<summary>Conferir a previsão com o teste do projeto</summary>

A sequência esperada é **49 → 49 → 51**. O teste descreve um encontro específico de um projeto independente de fãs de Digimon World para PC.

- Ao vencer, o dinheiro aumenta em 2.048. O recrutamento ainda está pendente.
- Enquanto aparecem as falas depois da luta, a prosperidade continua em 49.
- Depois de fechar a conversa, o teste confere se houve recrutamento e se a prosperidade chegou a 51.

Veja o [trecho do teste em Rust usado na aula](https://github.com/diegorafaellucio/digimon-cel/blob/c18f869afac1275575c3aacc448b33605d378cc5/pc/src/ensaio_continuo.rs#L11542-L11639). Procure por `prosperidade()` e `recrutou(58)`. O sinal `!` **antes da condição** inverte a pergunta. Ali, o teste verifica que o personagem ainda não entrou na cidade. O `!` de `assert!`, logo depois do nome, faz parte da chamada da verificação em Rust.

</details>

## 2. Leve a mesma pergunta para o balcão de uma feira

O balcão registra **crachás entregues**. São oito até agora. Uma visitante pede outro crachá, espera a impressão e depois o retira. Anote o total em cada etapa.

1. Quantos crachás já saíram do balcão quando ela faz o pedido?
2. Quantos já saíram quando ela retira o crachá?
3. Volte ao início e troque só a retirada por uma desistência. O que muda?

**Para praticar no navegador**, baixe a [atividade do balcão](atividades/01-balcao.html) e abra o arquivo no computador. Se baixou um ZIP, extraia-o antes. São quatro situações com dicas e comparação de resultados. A atividade funciona sem internet e conserva seu progresso enquanto a página permanecer aberta.

## 3. Rode o exemplo em Python

Com Python 3 instalado, abra o terminal na pasta desta aula, onde está este README. Execute o [arquivo da aula](python/EG01.py).

```sh
python python/EG01.py
```

No Windows, você também pode usar `py python/EG01.py`. O programa usa apenas Python. Se preferir o JupyterLab, copie o conteúdo do arquivo para uma célula Python 3 e pressione **Shift + Enter**.

Cada linha contém duas listas. Em cada lista, os três números guardam o **histórico** do balcão, na ordem em que os fatos aconteceram.

- `entregas` soma quando a pessoa retira o crachá.
- `soma antecipada` mostra uma versão com um erro proposital. Ela soma ao receber o pedido.

No fim do arquivo, cada `assert` compara o histórico produzido com o que se espera daquela versão. Se a comparação falhar, o Python interrompe a execução e exibe `AssertionError`. A segunda verificação confirma que conseguimos reproduzir o defeito de propósito.

## 4. Descubra o primeiro ponto de divergência

Compare os números do meio, depois os últimos. Em qual caso seria impossível descobrir o erro examinando apenas a última coluna?

**Desafio** · Comece agora com 12 crachás entregues. A pessoa faz o pedido e cancela. Escreva os três números de cada versão antes de ler a terceira linha do programa.

**Variação** · O balcão acabou de abrir. O primeiro visitante pede um crachá e o retira. Faça a previsão. Em uma cópia do arquivo, troque o primeiro par `(8, "retirar")` por `(0, "retirar")` e execute novamente.

<details>
<summary>Conferir as quatro situações e o raciocínio</summary>

| Ações | Somar ao retirar | Somar ao pedir |
| --- | --- | --- |
| Começar com 8, pedir, retirar | 8 → 8 → 9 | 8 → 9 → 9 |
| Começar com 8, pedir, cancelar | 8 → 8 → 8 | 8 → 9 → 9 |
| Começar com 12, pedir, cancelar | 12 → 12 → 12 | 12 → 13 → 13 |
| Começar com 0, pedir, retirar | 0 → 0 → 1 | 0 → 1 → 1 |

O primeiro valor diferente aparece logo depois do pedido. Com a retirada, o último número coincide nas duas versões. Com o cancelamento, a soma antecipada deixa uma entrega a mais até o fim.

Uma boa verificação aqui seria perguntar se, **logo depois de receber o pedido**, o balcão continua com o mesmo total de entregas. Ela encontra o problema antes mesmo de sabermos se a pessoa vai voltar.

</details>

## Para a próxima aula

Levar um programa para outro ambiente e reorganizar seu código são duas mudanças diferentes. Qual delas é uma refatoração? Guarde os históricos desta aula para discutir o que precisa continuar igual.

