
import pytest
from gilded_rose_completo import Item, GildedRose

def test_aged_bried_quanto_mais_velho_maior_a_qualidade():
    #ARRANGE
    itens = [Item("Aged Brie", validade=20, qualidade=10)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 19
    assert itens[0].qualidade == 11