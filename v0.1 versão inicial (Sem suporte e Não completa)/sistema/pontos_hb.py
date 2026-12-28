from sistema.utils_game import tempo, limpa_tela

def pontos_insuficiente():
    limpa_tela()
    print ("Você não possui pontos suficiente!")
    tempo(3)

def pontos_hb(jogador):
    limpa_tela()
    print ("----------------Seus-Pontos----------------")
    print(f"Você tem {jogador.pontos_up}")
    print ("-------------------------------------------")
    print ("\nOpções para melhorar:")
    print (f'1) vida: {jogador.vida_pontos}')
    melhoria = int(input("\n>"))

    if melhoria == 1 and jogador.pontos_up >=1:
        jogador.vida_pontos += 1
        jogador.vida = jogador.vida_pontos * 5
        jogador.vida_max = jogador.vida_pontos * 5
    else:
        pontos_insuficiente()

    