# Aula 03 · Seu primeiro programa em Python com print

[Índice do curso](https://github.com/diegorafaellucio/aulas-diego-lucio) · Programação do Zero · [Aula anterior](https://github.com/diegorafaellucio/aulas-diego-lucio/tree/main/programacao-do-zero/002-teste-de-mesa)

Três caixas têm quatro lápis cada. Você quer mostrar o total na tela. Que diferença fazem duas aspas em volta da conta?

Nesta aula, você vai escrever seu primeiro comando em Python, prever a saída no papel e testar o que acontece quando troca apenas um detalhe. Se estiver chegando agora, basta saber contar grupos iguais. O teste de mesa da Aula 02 ajuda a acompanhar cada passo.

## Escolha onde praticar

Se baixou o ZIP, extraia os arquivos antes de começar.

- **Papel** · [Abra os exercícios em PDF](atividades/exercicios-e-gabarito.pdf). Preencha as duas primeiras páginas. A terceira traz o gabarito comentado.
- **Navegador** · [Baixe a atividade interativa](atividades/01-primeiro-print.html) e abra o arquivo no navegador. São sete previsões com dicas. A atividade funciona sem internet e mantém as tentativas enquanto a página estiver aberta. Ela confere as respostas dos exemplos. Para rodar código livremente, use o JupyterLab ou o terminal.
- **JupyterLab** · Abra o [caderno para praticar](cadernos/03-Primeiro-print.ipynb) no JupyterLab com Python 3. Para escrever tudo desde o começo, crie também um caderno em branco. Abaixo estão os primeiros passos.

## Escreva a primeira linha

1. Desenhe três caixas com quatro lápis em cada uma. Anote o total que espera ver.
2. No JupyterLab, clique em **+** e escolha **Python 3** na seção **Notebook**. Uma célula é o bloco onde você escreve e executa o código.
3. Digite a linha abaixo na primeira célula de código. Use letras minúsculas e o asterisco para multiplicar.

```python
print(3 * 4)
```

A função `print` mostra o valor que recebe entre parênteses. Pressione **Shift + Enter** para executar. O que apareceu abaixo da célula é a **saída**. Compare com sua previsão.

E se fossem cinco caixas? Anote o novo total. Volte à célula e troque só o `3` por `5`. Verifique a saída antes e depois de pressionar **Shift + Enter** outra vez. A edição sozinha não atualiza o resultado.

## Compare as duas linhas

Volte ao caso das três caixas. Em outra célula, digite as duas linhas abaixo. Pressione **Enter** para passar de uma linha à outra dentro da célula. Antes de usar **Shift + Enter**, escreva as duas saídas na ordem.

```python
print("3 * 4")
print(3 * 4)
```

Para acrescentar uma etiqueta ao total de cinco caixas, passe dois valores para `print`. A vírgula separa o texto da conta.

```python
print("Total de lápis:", 5 * 4)
```

**Se algo sair diferente**, confira se usou `print` em minúsculas, um par de parênteses, o asterisco `*` e aspas retas `"`. Para editar uma linha já executada, clique nela e execute novamente após a alteração.

## Desafio dos adesivos

Você recebe seis envelopes com quatro adesivos cada. Escreva uma linha que mostre a etiqueta `Adesivos:`, um espaço e o resultado da conta. Depois, teste a mesma linha com zero envelopes. Que parte da saída permanece igual?

<details>
<summary>Conferir as respostas e o caderno executado</summary>

| Etapa | Saída | O que aconteceu |
| --- | --- | --- |
| 1 · Três caixas | `12` | Somar 4 três vezes dá 12. |
| 2 · Cinco caixas | `20` | Duas caixas a mais acrescentam 8 lápis. |
| 3 · Com aspas | `3 * 4` | As aspas delimitam o texto e ficam de fora da saída. |
| 4 · Duas linhas | `3 * 4` e depois `12` | O primeiro comando mostra a conta escrita. O segundo mostra o valor calculado. |
| 5 · Etiqueta | `Total de lápis: 20` | Por padrão, `print` põe um espaço entre os valores. |
| 6 · Seis envelopes | `Adesivos: 24` | A conta é 6 vezes 4. |
| 7 · Zero envelopes | `Adesivos: 0` | A quantidade muda. O texto continua igual. |

```python
print("Adesivos:", 6 * 4)
print("Adesivos:", 0 * 4)
```

[Compare com as sete saídas do caderno resolvido](cadernos/03-Primeiro-print-resolvido.ipynb).

</details>

## Se preferir o terminal

Com o Python 3 instalado, abra o terminal na pasta desta aula. Execute um arquivo por vez. No Windows, você pode usar `py` no lugar de `python`. Os programas usam só o Python.

```sh
python python/01_caixas.py
python python/02_aspas.py
python python/03_etiqueta.py
python python/04_adesivos.py
```

**Para a Aula 04** · E se o número de caixas entrar em várias contas? Como dar um nome a essa quantidade e reutilizá-la? Vamos explorar variáveis e tipos de dados.
