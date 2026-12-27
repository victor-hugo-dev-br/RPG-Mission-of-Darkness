

#Aqui esta todas as informações padroes para cada classe de personagem e as configurações de cada classe individual
class Personagem:
    #Configurações puxadas de "tela_de_configuracoes.py"
    def __init__(self, nome, classe, dificuldade):
        self.nome = nome
        self.arma_equipada = "Nenhuma"

        #Configuraçõe individuais de cada classe
        if classe == 1:
            self.classe = "Mago"
            self.vida = 95
            self.vida_max = 95
            self.ouro = 5
            self.dano = 27
        elif classe == 2:
            self.classe = "Cavaleiro"
            self.vida = 150
            self.vida_max = 150
            self.ouro = 10
            self.dano = 12
        elif classe == 3:
            self.classe = "Goblin"
            self.vida = 110
            self.vida_max = 110
            self.ouro = 560
            self.dano = 15
        elif classe == 4:
            self.classe = "Assasino"
            self.vida = 105
            self.vida_max = 105
            self.ouro = 15
            self.dano = 23


            

        