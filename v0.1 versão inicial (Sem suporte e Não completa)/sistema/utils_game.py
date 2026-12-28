# aqui e encarregado de armazenars as funções para enviar ao resto do game evitando bugs de repetição
import os
import time
import random

# limpa a tela de todo o sistema
def limpa_tela():
    os.system('cls' if os.name == 'nt' else 'clear') 
limpa_tela()
def tempo(segundos):
    time.sleep(segundos)

#sorteia o numero para todo o sistema
def numero_sorteado(n1, n2):
    numero = random.randint(n1,n2)
    return (numero)




