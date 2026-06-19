# Projeto do sistema da loja Gilded Rose
Esse projeto faz o controle de validade e qualidade de diversos itens da loja GILDED ROSE diariamente.

## Instalação
```bash
pip install pytest, pytest-cov
```

## Uso
```python
# Um exemplo de código que funciona
from gilded_rose_completo import Item, GildedRose

itens = [Item("Aged Brie", validade=20, qualidade=10)]
classe_GildedRose = GildedRose(itens)
classe_GildedRose.atualizar_qualidade()
print(itens[0])
```

## Funcionalidades
- Atualiza a qualidade dos itens diaramente, conforme regras preestabelecidas;
- Suporta os itens existentes e a adição de novos itens;
- Coberto por testes automatizados

## Como rodar
```bash
pytest -v
```