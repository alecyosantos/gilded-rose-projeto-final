# Decisões
As decisões tiveram como objetivo: 
- Reduzir aninhamento;
- Refatorar o código, diminuir as responsabilidades das funções;
- Realizar testes;
- Adicionar um novo item;
- Manter o código e os testes funcionando mesmo após a adição do item.
## Refatoração:
### Função "atualizar_validade"
<p style="text-align: justify;">Foi criada a função de "atualizar_validade" com o objetivo de reduzir o aninhamento e desvincular da função "atualizar_qualidade" que passou tão somente a ter a função de atualizar a qualidade dos itens. Essa função é chamada dentro da função "atualizar_qualidade". Continua atualizando a validade de todos os itens, exceto "Sulfuras" conforme regras de negócio.</p>

```python
def atualizar_validade(self, item):
    if item.nome == "Sulfuras":
        return
    item.validade -= 1
```
### Função "atualizar_qualidade_do_backstage_passes"

<p style="text-align: justify;">Essa parte do código fazia parte da função "atualizar_qualidade", havia muitos aninhamentos e tratava somente de um item específico. Foi desmembrada da função principal e criada uma função específica para tratar a qualidade desse item devido suas particularidades. Somente é chamado quando se tratar do item "Backstage Passes".</p>

```python
def atualizar_qualidade_do_backstage_passes(self, item):
    if item.validade < 11 and item.qualidade < 50:
        item.qualidade += 1
    if item.validade < 6 and item.qualidade < 50:
        item.qualidade += 1
```
### Função "atualizar_qualidades_dos_itens_com_validade_vencida"

<p style="text-align: justify;">Essa parte do código também fazia parte da função "atualizar_qualidade". Ele tratava os itens vencidos de forma diferente das regras dos itens dentro da validade. Devido sua particularidade, foi desmembrada para tornar o código mais limpo, considerando que, geralmente, serão utilizados produtos dentro da validade. Somente é chamada quando um item estiver vencido (validade < 0). </p>

```python
def atualizar_qualidades_dos_itens_com_validade_vencida(self, item):
    if item.nome == "Aged Brie":
        if item.qualidade < 50:
            item.qualidade += 1
    else:
        if item.nome == "Backstage passes":
            item.qualidade = 0
        elif item.nome == "Conjurado":
            if item.qualidade < 2:
                item.qualidade = 0
            else:
                item.qualidade -= 2
        else:
            if item.qualidade > 0 and item.nome != "Sulfuras":
                item.qualidade -= 1
```

## Item "Conjurado":
### Degradação duas vezes mais rápida

<p style="text-align: justify;">O item "Conjurado" degrada duas vezes mais rápido que os "itens normais", dessa forma, optei por adicionar uma verificação (se o item for o "Conjurado" e ainda estiver maior que 0) após a subtração da qualidade dos itens normais que, caso seja verdadeiro, subtrai -1 (além do que subtraiu nos itens normais), sem promover nenhuma alteração no código existente e mantendo a regra de que nunca será negativo, conforme trecho abaixo da função "atualizar_qualidade": </p>


```python
if item.nome != "Aged Brie" and item.nome != "Backstage passes":
    if item.qualidade > 0 and item.nome != "Sulfuras":
        item.qualidade -= 1
        if item.nome == "Conjurado" and item.qualidade > 0: # ← linha adicionada
            item.qualidade -= 1 # ← linha adicionada
```

### Degradação quatro vezes mais rápida após vencido

<p style="text-align: justify;">Devido a particularidade do item "Conjurado" degradar de forma diferente após o vencimento, decidi tratar essa degradação na função que já havia sida criada para tratar itens vencidos. Reunindo todos os tratamentos de itens vencidos em um só lugar. Na função "atualizar_qualidades_dos_itens_com_validade_vencida" foi criada um IF verificando se é o item "Conjurado" e, caso afirmativo, há duas alternativas:

- se a qualidade dele for menor que 2, vai ficar igual a zero = qualidade nunca negativa
- se for maior que dois, vai subtrair 2 (considerando que já havia subtraido dois na função que "atualizar_qualidade")

```python
def atualizar_qualidades_dos_itens_com_validade_vencida(self, item):
    if item.nome == "Aged Brie":
        if item.qualidade < 50:
            item.qualidade += 1
    else:
        if item.nome == "Backstage passes":
            item.qualidade = 0
        elif item.nome == "Conjurado": # ← linha adicionada
            if item.qualidade < 2: # ← linha adicionada
                item.qualidade = 0 # ← linha adicionada
            else: # ← linha adicionada 
                item.qualidade -= 2 # ← linha adicionada
```
## Sugestões de melhorias
- Criar exceção para entrada de valores diferentes de números inteiros na validade e qualidade;
- Tratar o item "Sulfura" para não receber valores negativos, pois, se NUNCA diminui a qualidade ou validade, não pode ser negativo.