"""
Projeto Final - Gilded Rose Refactoring Kata (versão completa)

Você é responsável pela manutenção do sistema de uma loja chamada
"Gilded Rose". A loja vende todo tipo de itens, e o sistema precisa
atualizar a qualidade e validade dos itens diariamente.

O dono da loja, Allison, escreveu uma especificação (em REGRAS_DE_NEGOCIO.md)
e um código que funciona, mas é difícil de manter. Allison quer adicionar
um novo tipo de item ("Conjurado"), mas tem medo de quebrar tudo.

Sua missão completa está em INSTRUCOES_PROJETO_FINAL.md.

NÃO modifique a classe Item nem suas propriedades, Allison não tem
permissão (a classe é da empresa Goblin que fornece o pacote).
"""


class Item:
    def __init__(self, nome: str, validade: int, qualidade: int):
        self.nome = nome
        self.validade = validade
        self.qualidade = qualidade

    def __repr__(self):
        return f"{self.nome}, {self.validade}, {self.qualidade}"


class GildedRose:
    def __init__(self, itens: list[Item]):
        self.itens = itens

    def atualizar_qualidade(self):
        for item in self.itens:
            if item.nome != "Aged Brie" and item.nome != "Backstage passes":
                if item.qualidade > 0:
                    if item.nome != "Sulfuras":
                        item.qualidade = item.qualidade - 1
            else:
                if item.qualidade < 50:
                    item.qualidade = item.qualidade + 1
                    if item.nome == "Backstage passes":
                        if item.validade < 11:
                            if item.qualidade < 50:
                                item.qualidade = item.qualidade + 1
                        if item.validade < 6:
                            if item.qualidade < 50:
                                item.qualidade = item.qualidade + 1
            if item.nome != "Sulfuras":
                item.validade = item.validade - 1
            if item.validade < 0:
                if item.nome != "Aged Brie":
                    if item.nome != "Backstage passes":
                        if item.qualidade > 0:
                            if item.nome != "Sulfuras":
                                item.qualidade = item.qualidade - 1
                    else:
                        item.qualidade = 0
                else:
                    if item.qualidade < 50:
                        item.qualidade = item.qualidade + 1


if __name__ == "__main__":
    itens = [
        Item("Espada normal", validade=10, qualidade=20),
        Item("Aged Brie", validade=2, qualidade=0),
        Item("Espada vencida", validade=0, qualidade=7),
        Item("Sulfuras", validade=0, qualidade=80),
        Item("Sulfuras vencido", validade=-1, qualidade=80),
        Item("Backstage passes", validade=15, qualidade=20),
        Item("Backstage passes", validade=10, qualidade=49),
        Item("Backstage passes", validade=5, qualidade=49),
    ]
    rose = GildedRose(itens)
    print("Dia 0:")
    for item in rose.itens:
        print(f"  {item}")
    rose.atualizar_qualidade()
    print("\nDia 1:")
#for item in rose.itens:
        #print(f"  {item}")

'''
Dia 0:
  Espada normal, 10, 20
  Aged Brie, 2, 0
  Espada vencida, 0, 7
  Sulfuras, 0, 80
  Sulfuras vencido, -1, 80
  Backstage passes, 15, 20
  Backstage passes, 10, 49
  Backstage passes, 5, 49

Dia 1:
  Espada normal, 9, 19
  Aged Brie, 1, 1
  Espada vencida, -1, 5
  Sulfuras, 0, 80
  Sulfuras vencido, -2, 78
  Backstage passes, 14, 21
  Backstage passes, 9, 50
  Backstage passes, 4, 50
  '''