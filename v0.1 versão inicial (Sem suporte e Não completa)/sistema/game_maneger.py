from game_log.RPG import Nome, classe, dificuldade
from sistema.utils_game import numero_sorteado
from sistema.historias import historia
from sistema.eventos import evento
from Personagens.jogador import personagem
from sistema.pontos_hb import pontos_hb

jogador = personagem (Nome, classe, dificuldade)
nivel = jogador.nivel 
print (nivel)
def jogo_começou():
    
    
    # recebe o valor retornado pelo jogador.py para decidir o que vai fazer
    
    escolha = jogador.menu()
    print (escolha)

    if escolha == 1:
        historia(jogador)
    if escolha == 5:
        pontos_hb(jogador)