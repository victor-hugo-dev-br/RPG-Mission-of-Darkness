from Mission_of_Darkness.melhorias import atributos
def iniciar_jogo(usuario):
    if usuario.dano < 10:
        formatacao = 2
    elif usuario.dano >= 10 and usuario.dano < 100:
        formatacao = 4
    else:
        formatacao = 6

    while True:
        print (f"---------------{usuario.nome}---------------")
        print (f"Vida: {usuario.vida}/{usuario.vida_max}")
        print (f"Sua classe: {usuario.classe}")
        print (f"Seu ouro: {usuario.ouro}")
        print (f"Arma atual: {usuario.arma_equipada}")
        print (f"Dano: {usuario.dano:.{formatacao}f}")
        print ()
        print ('------------Atividades------------')
        print ('1) Sair para caçar')
        print ('2) Procurar local seguro')
        print ('3) Melhorias de atributos')
        print ('4) Inventario')
        print ('5) Sair')

        escolha = input('>')

        if escolha == "3":
            atributos(usuario)
        
