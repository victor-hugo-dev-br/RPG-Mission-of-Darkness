from sistema.utils_game import numero_sorteado
from game_log.RPG import dificuldade


class inimigos:
    def __init__(self, nome, nivel_jogador, dificuldade):
        self.nome = nome
        aleatorio = numero_sorteado(20, 50)

        # Valores básicos para todos os inimigos
        if self.nome == "Rato de Esgoto":
            self.vida = 75
            self.vida_max = 75
            self.drop = None
            self.xp = ((30 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((5 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Goblin Trapaceiro":
            self.vida = 90
            self.vida_max = 90
            self.drop = None
            self.xp = ((30 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((7 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Lobo Cinzento":
            self.vida = 110
            self.vida_max = 110
            self.drop = None
            self.xp = ((30 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((9 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )


        elif self.nome == "Aranha de Pedra":
            self.vida = 125
            self.vida_max = 125
            self.drop = None
            self.xp = ((35 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((10 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Esqueleto Errante":
            self.vida = 140
            self.vida_max = 140
            self.drop = None
            self.xp = ((40 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((12 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Lodo Acido":
            self.vida = 160
            self.vida_max = 160
            self.drop = None
            self.xp = ((45 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((13 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Bandido da Estrada":
            self.vida = 180
            self.vida_max = 180
            self.drop = None
            self.xp = ((50 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((15 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )

        elif self.nome == "Javali Furioso":
            self.vida = 220
            self.vida_max = 220
            self.drop = None
            self.xp = ((60 * nivel_jogador) + aleatorio) / dificuldade
            self.dano = (((18 * nivel_jogador) + aleatorio) / 3) * (dificuldade / 2 )


       


def criar_inimigo(nivel_jogador):
    nomes = [
        "Rato de Esgoto",
        "Goblin Trapaceiro",
        "Lobo Cinzento",
        "Aranha de Pedra",
        "Esqueleto Errante",
        "Lodo Acido",
        "Bandido da Estrada",
        "Javali Furioso",
    ]

    numero = numero_sorteado(1, len(nomes))
    nome = nomes[numero - 1]

    return inimigos(nome, nivel_jogador, dificuldade)