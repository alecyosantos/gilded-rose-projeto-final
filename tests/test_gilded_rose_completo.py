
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

def test_aged_bried_que_apos_o_vencimento_aumenta_a_qualidade_em_dobro():
    #ARRANGE
    itens = [Item("Aged Brie", validade=0, qualidade=10)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].qualidade == 12

def test_sulfuras_que_nunca_diminui_validade_ou_quantidade():
    #ARRANGE
    itens = [Item("Sulfuras", validade=10, qualidade=80)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 10
    assert itens[0].qualidade == 80

def test_backstage_passes_que_quando_mais_de_11_dias_aumenta_uma_qualidade_por_dia():
    #ARRANGE
    itens = [Item("Backstage passes", validade=15, qualidade=10)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 14
    assert itens[0].qualidade == 11

def test_backstage_passes_que_quando_entre_10_e_6_dias_aumenta_duas_qualidade_por_dia():
    #ARRANGE
    itens = [Item("Backstage passes", validade=9, qualidade=5)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 8
    assert itens[0].qualidade == 7

def test_backstage_passes_que_quando_entre_5_e_0_dias_aumenta_tres_qualidade_por_dia():
    #ARRANGE
    itens = [Item("Backstage passes", validade=3, qualidade=20)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 2
    assert itens[0].qualidade == 23

def test_backstage_passes_que_apos_o_fim_da_validade_zera_a_qualidade():
    #ARRANGE
    itens = [Item("Backstage passes", validade=-1, qualidade=20)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == -2
    assert itens[0].qualidade == 0

def test_a_qualidade_de_um_item_nunca_e_negativa():
    #ARRANGE
    itens = [Item("Espada normal", validade=5, qualidade=0)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 4
    assert itens[0].qualidade == 0

def test_a_qualidade_de_um_item_nunca_e_maior_que_50():
    #ARRANGE
    itens = [Item("Aged Brie", validade=-1, qualidade=50)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == -2
    assert itens[0].qualidade == 50

def test_a_qualidade_do_item_conjurado_degrada_em_dobro_antes_do_vencimento():
    #ARRANGE
    itens = [Item("Conjurado", validade=10, qualidade=5)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == 9
    assert itens[0].qualidade == 3

def test_a_qualidade_do_item_conjurado_degrada_quatro_vezes_apos_o_vencimento():
    #ARRANGE
    itens = [Item("Conjurado", validade=-1, qualidade=9)]

    #ACT
    classe_GildedRose = GildedRose(itens)
    classe_GildedRose.atualizar_qualidade()

    #ASSERT
    assert itens[0].validade == -2
    assert itens[0].qualidade == 5