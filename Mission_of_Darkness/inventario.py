from Mission_of_Darkness.ultils_game import Limpa_tela
import json

def inventario():
    Limpa_tela()
    print ("-----------inventario-----------")
    carregando_inventario()

def carregando_inventario():
    with open ("banco_de_itens.json", "r", encoding="UTF-8") as banana:
        inventario = json.load(banana)

    
    quantidade = len(inventario["espadas"]["nome"])
    print(f"Total de espadas: {quantidade}")
    for i, nome in enumerate(inventario["espadas"]["nome"], start= 1):
        print (f"{i} - {nome}")
    input()