from sistema.utils_game import tempo
def ativando_acao(alternativa_escolhida, inimigo, jogador):
    print("Teste")
    if alternativa_escolhida == 1:
        print ('Você atacou com um (ataque basico)')
        inimigo.vida = inimigo.vida - jogador.dano_base
        tempo(0.5)