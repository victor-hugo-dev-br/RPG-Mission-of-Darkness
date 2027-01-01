from Mission_of_Darkness.melhorias import atributos
from Mission_of_Darkness.local_seguro import iniciar_local_seguro
from Mission_of_Darkness.ultils_game import Limpa_tela
from Mission_of_Darkness.inventario import inventario
def iniciar_jogo(usuario):

    formatacao = 2

    while True:
        Limpa_tela()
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

        if escolha == "2":
            iniciar_local_seguro(usuario)
        elif escolha == "3":
            atributos(usuario)
        elif escolha == "4":
            inventario()
        
        
