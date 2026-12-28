from sistema.utils_game import limpa_tela
from game_log import RPG

#comando limpa tela abreviado para 
#evitar poluição vizual
limpa_tela()

print ('============================================')
print ('             Mission of Darkness')
print ('============================================')
print ('Bem vindo ao Mission of Darkness ')
input ('\n Precione (Enter para começar)')
while True:
    limpa_tela()
    print ("=============================================")
    print ('ATENÇÃO - este jogo é um prototipo e pode conter falhas.\n Não é um jogo polido, e não pretende ser é um retrato do meu primeiro RPG feito no vizualg.\n Cada solução aqui veio de tentativa, erro, e muita pesquisa')
    print ('\n==============================')
    print ("Aqui são umas regras basicas:")
    print ()
    print ("- Leia atentamente os enunciados")
    print ("- Responda de acordo com as opcões dadas pelo game (SOMENTE NUMEROS)")
    print ("- Leia os termo de uso para saber mais")

    print ("\n1) Termos de uso       2) Começar      3)Carregar Progresso")

    escolha =input('\n>')
    if escolha == "1":
        limpa_tela()
        print ("- Caso o seu pc não tanque os graficos hiper realistas,\nnão nos resposnsabilizamos é por sua conta em risco")
        print ('\n- Não vamos instalar um minerador de bit-coin')
        input ("Precione Enter para voltar")
    elif escolha == "2":
        limpa_tela()
        print ("Começando...")
        RPG.start()
        break
    else:
        print ("Em breve")


input()




