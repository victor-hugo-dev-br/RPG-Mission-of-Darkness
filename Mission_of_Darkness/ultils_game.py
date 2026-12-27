#esse arquivo é encarregado de levar configuraçĩoes pre protas para todo o sistema
import os
import time
import random

def Limpa_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def aleatorio(n1, n2):
    numero = random.randint(n1, n2)
    return (numero)

def tempo(tem):
    time.sleep(tem)

def erro_104():
    print ("Deve digitar apenas numeros, e escolher apenas as opções de numeros")
    tempo(2)
    Limpa_tela()
