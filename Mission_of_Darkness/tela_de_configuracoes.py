from Mission_of_Darkness.ultils_game import Limpa_tela, erro_104
from Mission_of_Darkness.personagens import Personagem
from Mission_of_Darkness.game_commander import iniciar_jogo

def tela_de_config():
    global classe, nome, dificuldade
    Limpa_tela()
    nome = input("Qual o nome do seu personagem:")
    Limpa_tela()
    while True:
        print ("Qual sistema de save Deseja abilitar? (Não funciona ainda)")
        save_system = int(input("1) Save Automatico 2) Save Manual 3) Nenhum\n>"))
        if save_system == 3:
            print ("Confirmação de duas etapas:\n")
            print("**Atenção se escolher nenhum irá perder o save assim que fechar o terminal**\n")
            if not input("Digite 'SIM'\n>") == "SIM":
                continue
            else:
                break
        elif save_system <= 0 or save_system >= 3:
            erro_104()
        else:
            break
        Limpa_tela()
    while True:
        print("Qual será sua classe?")
        try:
            classe = int(input("1) Mago 2) Cavaleiro 3) Goblin 4) Assasino\n>"))
            if classe > 4 or classe < 1:
                erro_104()
                continue
            else:
                break
        except ValueError:
            erro_104()
            continue
    Limpa_tela()
    while True:
            print("Qual será a dificuldade?")
            try:
                dificuldade = int(input("1) Facil 2) Normal(Recomendado) 3) dificil\n>"))
                if dificuldade > 3 or dificuldade < 1:
                    erro_104()
                    continue
                else:
                    break
            except ValueError:
                erro_104()
                continue

    usuario = Personagem(nome, classe, dificuldade)
        
    iniciar_jogo(usuario)
