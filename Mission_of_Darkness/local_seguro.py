from Mission_of_Darkness.ultils_game import Limpa_tela, aleatorio, tempo #Importa a função limpa tela, aleatorio e tempo

def iniciar_local_seguro(usuario):
    Limpa_tela()
    o_que_vai_acontecer = aleatorio(1,5) #Sorteia um numero aleatorio que define o evento
    print ("Você saiu para procurar um local seguro")

    if o_que_vai_acontecer < 3:
        print ("Você encontrou uma um local ideal para passar a noite")
        escolha = input('\nDeseja dormir? [S/n]').lower()

        if escolha == "s":
            print ("Você está dormindo...")
            if usuario.vida + 30 > usuario.vida_max:
                ajuste_de_vida = usuario.vida - usuario.vida_max
                usuario.vida = usuario.vida - ajuste_de_vida

                print (f"Você recuperou: {ajuste_de_vida}")
                print(f"Vida atual: {usuario.vida}")
                tempo(4)
            else:
                usuario.vida = usuario.vida + 30
                print (f"Você recuperou: 30")
                print(f"Vida atual: {usuario.vida}")
                tempo(4)
    elif o_que_vai_acontecer > 2 and o_que_vai_acontecer < 5:
        print ("Uau! parece que você achou um lugar perfeito para dormir.") 
        print ("\nQuando estava preste a dormir um lobo pulou em cima de você mordendo seu braço!")
        dano_tomado = aleatorio(1, 35)
        usuario.vida = usuario.vida - dano_tomado
        print (f"Você perdeu: {dano_tomado}")
        print(f"Vida atual: {usuario.vida}")
        tempo(4)
    else:
        print ("você não encontrou um local seguro!")
        tempo(3)

            

