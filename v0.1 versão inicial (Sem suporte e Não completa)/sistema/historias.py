from sistema.utils_game import limpa_tela, numero_sorteado, tempo
from sistema.eventos import evento
from sistema.combate import ativando_acao
Introducao = [
    {
        "texto": "Você encontra uma trilha\ncoberta por folhas. Há pegadas pequenas marcadas na lama e elas parecem\nrecentes. Um ruído vem de trás das árvores. ",
        "opções": [
            {
                "texto": "1) Seguir as pegadas.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Examinar o chão.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Voltar pelo caminho.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma fina coluna de fumaça sobe entre as árvores.\nParece vir de uma pequena clareira.",
        "opções": [
            {
                "texto": "1. Aproximar-se.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2. Observar de longe.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3. Continuar pela trilha.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma árvore enorme está caída no caminho.\nO tronco está partido e há marcas de garras na madeira.",
        "opções": [
            {
                "texto": "1. Examinar as marcas.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2. Procurar entre os galhos.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3. Contornar a árvore.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Perto de uma pedra, você encontra uma mochila velha.\nEla está suja, mas parece intacta.",
        "opções": [
            {
                "texto": "1. Abrir a mochila.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2. Procurar o dono.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3. Deixar a mochila.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "O som de água corrente ecoa à frente.\nEntre os arbustos, surge a margem de um riacho estreito.",
        "opções": [
            {
                "texto": "1) Atravessar o riacho.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Acompanhar a margem.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Parar e ouvir ao redor.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma névoa baixa começa a se espalhar pelo chão.\nA visibilidade cai rápido e os sons parecem abafados.",
        "opções": [
            {
                "texto": "1) Avançar devagar.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Esperar a névoa passar.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Mudar de direção.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Você vê uma abertura escura na base de um paredão de pedra.\nUm vento frio sai de dentro dela.",
        "opções": [
            {
                "texto": "1) Entrar na abertura.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Olhar o que há na entrada.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Seguir pelo paredão.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Restos de uma fogueira antiga marcam o centro do caminho.\nAs cinzas estão frias, mas há objetos espalhados por perto.",
        "opções": [
            {
                "texto": "1) Vasculhar os arredores.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Investigar as cinzas.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Seguir em frente.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma estátua de pedra coberta de musgo surge no meio do mato.\nEla aponta o braço para uma direção específica.",
        "opções": [
            {
                "texto": "1) Seguir para onde aponta.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Inspecionar a estátua.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Ignorar e prosseguir.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Um brilho fraco chama atenção no meio de um arbusto fechado.\nAlgo parece refletir a luz ali dentro.",
        "opções": [
            {
                "texto": "1) Estender a mão e pegar.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Afastar os ramos com cautela.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Deixar quieto e avançar.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "O chão sob seus pés fica fofo e irregular.\nParece haver algo enterrado ou uma passagem oculta logo abaixo.",
        "opções": [
            {
                "texto": "1) Cavar ou testar o chão.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Pisando leve, passar por cima.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Dar a volta na área.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma placa de madeira rachada está fincada na beira da trilha.\nAs letras estão gastas, mas ainda dá pra notar sinais.",
        "opções": [
            {
                "texto": "1) Tentar decifrar os sinais.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Olhar o que há atrás da placa.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Continuar sem parar.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Vários pássaros levantam voo de repente à sua frente.\nO silêncio volta logo em seguida no trecho do caminho.",
        "opções": [
            {
                "texto": "1) Avançar com atenção.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Observar de onde saíram.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Recuar alguns passos.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Você encontra uma ponte de madeira velha sobre um barranco.\nAlgumas tábuas parecem soltas ou estaladas.",
        "opções": [
            {
                "texto": "1) Cruzar a ponte com cuidado.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Testar as tábuas antes.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Procurar outro caminho.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma pilha de caixas e barris abandonados encosta num muro antigo.\nO lugar parece esquecido há bastante tempo.",
        "opções": [
            {
                "texto": "1) Mexer nas caixas e barris.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Olhar ao redor do muro.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Passar direto pelo canto.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Um cheiro forte de terra molhada e resina toma o ar.\nÀ frente, o caminho se divide em duas direções.",
        "opções": [
            {
                "texto": "1) Ir pela esquerda.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Ir pela direita.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Parar e avaliar o terreno.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Uma corda pendurada desce de um galho alto até o chão.\nNão há ninguém visível por perto.",
        "opções": [
            {
                "texto": "1) Puxar ou testar a corda.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Olhar para cima nos galhos.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Seguir adiante sem tocar.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Pequenos cristais opacos crescem ao redor de uma rocha.\nEles emitem um estalo leve quando o vento passa.",
        "opções": [
            {
                "texto": "1) Tocar ou examinar um cristal.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Observar à distância.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Contornar a rocha.",
                "Ação": "evento_aleatorio"
            }
        ]
    },
    {
        "texto": "Você ouve um estalo seco e um arrastar rápido na mata.\nAlgo se moveu fora do seu campo de visão.",
        "opções": [
            {
                "texto": "1) Ir na direção do som.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "2) Ficar imóvel e esperar.",
                "Ação": "evento_aleatorio"
            },
            {
                "texto": "3) Afastar-se devagar.",
                "Ação": "evento_aleatorio"
            }
        ]
    }
]

historia_em_espera = []

def historia(jogador):
    
    limpa_tela()
    if len(historia_em_espera) >= 12:
        historia_em_espera.pop()
    while True:
        numero = numero_sorteado(1,19)
        numero = numero - 1
        if historia_em_espera.count(numero) >= 1:
            continue
        else:
            historia_em_espera.insert(0,numero)
            break


    
    while True:
        print (Introducao[numero]["texto"],"\n")

        for opcao in Introducao[numero]["opções"]:
            print (opcao["texto"])

        print (historia_em_espera)    
        try:
            escolha = 0
            escolha = int(input(">"))
        except ValueError:
            limpa_tela()
            print ("Digite apenas as opções")
            tempo(2)
            continue
        if escolha <= 0:
            limpa_tela()
            print ("Escolha apenas as opções abaixo")
            tempo(2)
            continue
        else:
            break
    escolha = escolha - 1

    acao = Introducao[numero]["opções"][escolha]["Ação"]

    if acao == "evento_aleatorio":
        resultado = evento()()  # escolhe e executa o evento

        if jogador.equipamento == "Nenhuma":
            bonus_ataque = 0
        elif jogador.equipamento == "espada":
            bonus_ataque = jogador.dano_bonus
            ataque = jogador.dano_base + bonus_ataque
        else: 
            bonus_ataque = 0
        if resultado == "Inimigo_ataque":
            from Personagens.inimigos import criar_inimigo

            inimigo = criar_inimigo(jogador.nivel)
            while True:
                limpa_tela()
                print(f"Um {inimigo.nome} apareceu!")
                print(f"Vida: {inimigo.vida}")
                print(f"Dano: {inimigo.dano:.1f}")
                print(f"------------ {jogador.nome} ------------")
                print (f"Vida: {jogador.vida}")
                print (f"Dano: {jogador.dano_base}(+{bonus_ataque})")
                print ("-------------Escolhas-------------")
                print ("1) Ataque basico")
                print ("2) defender")
                try:
                    alternativa_escolhida = 0
                    alternativa_escolhida = int(input("\n>"))
                    if alternativa_escolhida > 2 or alternativa_escolhida < 1 :
                        print("Escolha apenas as opções")
                except ValueError:
                    print ("Digite apenas numeros")
                ativando_acao(alternativa_escolhida, inimigo, jogador)
                if jogador.vida <= 0 and inimigo.vida <= 0:
                     continue
                elif jogador.vida >= 0 and inimigo.vida <= 0:
                    print (f"{jogador.nome} parabens você venceu!")
                    jogador.xp += inimigo.xp
                    while jogador.xp >= jogador.xp_max:
                        jogador.xp_max += 50 + 15 * (jogador.nivel - 1) + jogador.dificuldade * (jogador.nivel - 1) **2
                        jogador.nivel = jogador.nivel + 1
                        jogador.xp = 0
                        jogador.pontos_up = jogador.pontos_up + 5
                        limpa_tela()
                        print (f"Parabens você subiu para o nivel {jogador.nivel}")
                        tempo(3)
                        break
                        
                    break
                elif jogador.vida <= 0 and inimigo.vida >= 0:
                    print ('Você morreu!')
                    break
                    


