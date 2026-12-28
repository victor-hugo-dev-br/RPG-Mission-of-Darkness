from sistema.utils_game import numero_sorteado

def Inimigo_atacar():
    return ("Inimigo_ataque")

def moedas():
    return("Inimigo_ataque")

def suprimento():
    return (True)

def nada():
    return True




def evento():
    numero = numero_sorteado(1,2)
    if numero == 1:
        return (Inimigo_atacar)
    elif numero == 2:
        return (moedas)
    elif numero == 3:
        return (suprimento)
    else: 
        return(nada)
        