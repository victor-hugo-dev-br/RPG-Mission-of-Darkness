from sistema.utils_game import limpa_tela
from Personagens.jogador import personagem

def start():
    global classe, Nome, dificuldade, jogo_começou
    print ("==========================================================")
    print ("                Configure seu jogo")
    Nome = input("\nQual o nome do seu personagem?\n>")
    print ('\nDeseja abilitar qual sistema de save?\n')
    print ("               (Recomendado)")
    save = input("1) Sem Save   2) Save Manual  3) Save automatico\n>")
    print ("\n-------------Selecione-a-dificuldade-------------")
    dificuldade = int(input("\n 1) Facil  2) Normal  3) Dificil  4) Impossivel\n>"))
    

    print ('\nQual vai ser a classe do seu personagem?')

    classe = input ("1) Mago  2) Cavaleiro  3) Goblin  4)  Arqueiro  5) Assasino")

    if classe == "1":
        classe = 'Mago'
    elif classe == "2":
        classe = "Cavaleiro"
    elif classe == "3":
        classe = "Goblin"
    elif classe == "4":
        classe = "Arqueiro"
    elif classe == "5":
        classe ="Assasino" 
    else:
        print ("Escolha não identificada")
    limpa_tela()
    print ("")
    limpa_tela()

    #Aqui o RPG INICIA o jogo e fala pro game_maneger (painel de controle) começar a assumir o comando 
    from sistema.game_maneger import jogo_começou
    while True:
        jogo_começou()
        





    
            
            


