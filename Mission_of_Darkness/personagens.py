

#Aqui esta todas as informações padroes para cada classe de personagem e as configurações de cada classe individual
class Personagem:
    #Configurações puxadas de "tela_de_configuracoes.py"
    def __init__(self, nome, classe, dificuldade):
        self.nome = nome
        self.arma_equipada = "Nenhuma"
        self.dificuldade = dificuldade
        self.pts_usuario = 0

        #Configuraçõe individuais de cada classe
        if classe == 1:
            self.classe = "Mago"
            self.vida_pts = 19
            self.ouro = 5
            self.dano_pts = 27
        elif classe == 2:
            self.classe = "Cavaleiro"
            self.vida_pts= 30
            self.ouro = 10
            self.dano_pts = 12
        elif classe == 3:
            self.classe = "Goblin"
            self.vida_pts = 20
            self.ouro = 560
            self.dano_pts = 15
        elif classe == 4:
            self.classe = "Assasino"
            self.vida_pts = 19
            self.ouro = 15
            self.dano_pts = 23
        self.vida_max = 5 * self.vida_pts
        self.vida = (5 * self.vida_pts) - 45
        self.dano = (self.dano_pts * 2) / dificuldade


            

        