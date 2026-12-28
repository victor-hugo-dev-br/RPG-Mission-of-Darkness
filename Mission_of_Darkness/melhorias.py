from Mission_of_Darkness.ultils_game import Limpa_tela
def atributos(usuario):
    Limpa_tela()

    print ("-----------Bem-Vindo-----------")
    print (f"1) Vida level: {usuario.vida_pts}")
    print (f"2) Seu dano: {usuario.dano_pts}")

    escolha = input("\n>")

    if escolha == "1":
        usuario.vida_pts += 1
        usuario.vida_max = 5 * usuario.vida_pts
        usuario.vida = 5 * usuario.vida_pts
    elif escolha == "2":
        usuario.dano_pts += 1
        usuario.dano = (usuario.dano_pts * 2) / usuario.dificuldade
        
