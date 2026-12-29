from Mission_of_Darkness.ultils_game import Limpa_tela, tempo
def atributos(usuario):
    Limpa_tela()

    #parte grafica
    print ("-----------Bem-Vindo-----------")
    print (f"Seus pontos: {usuario.pts_usuario}") #Pontos do usuario
    print (f"1) Vida level: {usuario.vida_pts}")
    print (f"2) Seu dano: {usuario.dano_pts}")
    

    escolha = input("\n>") # escolha 

    #essa função retorna se usuarios tem pontos para evoluir seus atribultos
    def Verificacao_de_pontos_user(): 
            if usuario.pts_usuario > 1:
                usuario.pts_usuario -= 1
                return(True)
            
            else:
                Limpa_tela()
                print ("Você precisa ter pontos para upar seus atributos!\nSuba de nivel depois volte aqui.")
                tempo(5)
                return(False)

    tem_pontos = Verificacao_de_pontos_user() # Aciona uma função que confere se usuarios tem pontos se tiver retorna true caso não retorna false

    if tem_pontos == True: #verifica se usuario tem pontos 
        #sistema de decisão
        if escolha == "1":
            usuario.vida_pts += 1
            usuario.vida_max = 5 * usuario.vida_pts
            usuario.vida = 5 * usuario.vida_pts
        elif escolha == "2":
            usuario.dano_pts += 1
            usuario.dano = (usuario.dano_pts * 2) / usuario.dificuldade

    
        
        
