
from sistema.utils_game import limpa_tela, tempo



class personagem:
        def __init__(self, Nome, classe, dificudade):
            self.nome = Nome
            self.classe = classe
            self.dificuldade = dificudade
            self.equipamento = "espada"
            self.xp = 0
            self.xp_max = 50
            self.pontos_up = 0

            if self.classe == "Mago":
                self.vida_pontos = 17
                self.vida = self.vida_pontos * 5
                self.dano_base = 25
                self.dano_bonus = 15
                self.resistencia = 0
                self.ataque_especiais = 2
                self.nivel = 1
                self.ouro = 0
            elif  self.classe == "Cavaleiro":
                self.vida_pontos = 27
                self.vida = self.vida_pontos * 5
                self.vida_max = self.vida
                self.dano_base = 15
                self.dano_bonus = 8
                self.resistencia = 20
                self.ataque_especiais = 1
                self.nivel = 1
                self.ouro = 0
                
            elif  self.classe == "Goblin":
                self.vida = 100
                self.vida_max = 100
                self.dano_base = 12
                self.dano_bonus = 0
                self.resistencia = 2
                self.ataque_especiais = 1
                self.nivel = 1
                self.ouro = 340
            #vantagem do arqueiro vai ser que seus equipamentos vao ser bem baratos
            elif  self.classe == "Arqueiro":
                self.vida = 95
                self.vida_max = 95
                self.dano_base = 15
                self.dano_bonus = 13
                self.resistencia = 2
                self.ataque_especiais = 1
                self.nivel = 1
                self.ouro = 0
            elif  self.classe == "Assasino":
                self.vida = 100
                self.vida_max = 100
                self.dano_base = 15
                self.dano_bonus = 17
                self.resistencia = 5
                self.ataque_especiais = 1
                self.nivel = 1
                self.ouro = 0
    
        def menu(self):
            
            while True:
                limpa_tela()
                print (f"-------------{self.nome}-------------")
                print (f"Vida: {self.vida}/{self.vida_max}")
                print (f"Classe: {self.classe}")
                print (f"Nivel: {self.nivel}")
                print (f"Xp: {self.xp}/{self.xp_max}")
                print (f"Ouro: {self.ouro}")
                print ("------------Escolhas------------")
                print ("1) Sair para caçar")
                print ("2) Exeplorar masmosras")
                print ("3) Procurar uma vila")
                print ("4) Abir inventario")
                print ("5) Ver habilidades")
                print ("6) Descansar")
                print ("7) Sair do jogo")
                try:
                    escolha = int(input("\n>"))
                    
                    if escolha > 7:
                        limpa_tela()
                        print ('Digite apenas as opções propostas')
                        tempo(3)
                        continue
                    #envia o valor da escolha para o game_maneger.py
                    return escolha
                    
                except ValueError:
                    limpa_tela()
                    print ("Digite apenas numeros")
                    tempo(3)
                    continue