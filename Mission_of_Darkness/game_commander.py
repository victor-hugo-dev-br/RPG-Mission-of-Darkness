def iniciar_jogo(usuario):
    print (f"---------------{usuario.nome}---------------")
    print (f"Vida: {usuario.vida}/{usuario.vida_max}")
    print (f"Sua classe: {usuario.classe}")
    print (f"Seu ouro: {usuario.ouro}")
    print (f"Arma atual: {usuario.arma_equipada}")
    print ()
    print ('------------Atividades------------')
    print ('1) Sair para caçar')
    print ('2) Procurar local seguro')
    print ('3) Melhorias de atributos')
    print ('4) Inventario')
    print ('5) Sair')
    