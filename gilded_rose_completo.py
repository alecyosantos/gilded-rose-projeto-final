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

    def atualizar_validade(self, item):
        """Atualiza a validade de todos os itens, exceto o item "Sulfuras".

        Args: 
            item: Uma lista de itens que tem como atributos: nome, validade e qualidade (nessa ordem).

        Return: 
            retorna a validade do item atual - 1.
        """
        if item.nome == "Sulfuras":
            return
        item.validade -= 1

    def atualizar_qualidade_do_backstage_passes(self, item):
        """Atualiza a qualidade do item 'Backstage Passes', nos casos em que possui validade entre 10 e 6 dias e entre 5 e 0 dias".

        Args: 
            item: Recebe os atributos do item 'Backstage Passes': validade e qualidade (nessa ordem).

        Return: 
            se o item tiver 10 a 6 dias: ganha 2 de qualidade por dia. Se possuir 5 a 0 dias: ganha 3 de qualidade por dia.
        """
        if item.validade < 11 and item.qualidade < 50:
            item.qualidade += 1
        if item.validade < 6 and item.qualidade < 50:
            item.qualidade += 1

    def atualizar_qualidades_dos_itens_com_validade_vencida(self, item):
        """Atualiza a qualidade dos itens vencidos (validade < 0)".

        Args: 
            item: Recebe os atributos dos itens que possui validade < 0: nome, validade e qualidade (nessa ordem).

        Return: 
            a depender do nome do item, ele recebe um tratamento diferente após vencido. Por exemplo, o item "Aged Brie" ganha +1 de qualidade após vencido.
        """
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
        
    def atualizar_qualidade(self):
        """Atualiza a qualidade de todos os itens diariamente".

        Args: 
            item: Recebe os atributos de todos os itens de determinada lista: nome, validade e qualidade (nessa ordem).

        Return: 
            cada um desses item recebe tratamento que, conforme regra de negócios, alteram sua qualidade. Em regra geral, eles irão diminuir uma qualidade por dia.
        """
        for item in self.itens:
            if item.nome != "Aged Brie" and item.nome != "Backstage passes":
                if item.qualidade > 0 and item.nome != "Sulfuras":
                    item.qualidade -= 1
                    if item.nome == "Conjurado" and item.qualidade > 0:
                        item.qualidade -= 1
            else:
                if item.qualidade < 50:
                    item.qualidade += 1
                    if item.nome == "Backstage passes": 
                        self.atualizar_qualidade_do_backstage_passes(item)
            self.atualizar_validade(item)               
            if item.validade < 0:
                self.atualizar_qualidades_dos_itens_com_validade_vencida(item) 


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
        Item("Conjurado", validade=10, qualidade=-10)
    ]
    rose = GildedRose(itens)
    print("Dia 0:")
    for item in rose.itens:
        print(f"  {item}")
    rose.atualizar_qualidade()
    print("\nDia 1:")
    for item in rose.itens:
        print(f"  {item}")
