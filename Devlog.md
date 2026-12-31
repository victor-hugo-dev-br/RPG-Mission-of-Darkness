Mission of Darkness — Devlog

«Diário de desenvolvimento do Mission of Darkness. Aqui registro o progresso do projeto, novas funcionalidades, dificuldades encontradas e decisões tomadas durante o desenvolvimento.»

---

Informações do projeto

- Versão atual: 3.0.1
- Linguagem: Python
- Ambiente: Linux
- Status: Em desenvolvimento

---

Planejamento de versões

### Versão 1.0.1 — Primeira versão

Status: Disponibilizada no GitHub.

- [x] Sistema de configurações.
- [x] Implementação das quatro classes de personagens.
- [x] Menu principal.
- [x] Definição dos atributos dos personagens.

###  — Versão 2.1.0 — Segunda versão

Status: Disponibilizada no GitHub em 29/12/26.

Melhorias de atributos

- [x] Mostrar os atributos atuais.
- [x] Permitir escolher um atributo.
- [x] Aumentar o atributo escolhido.
- [x] somente evoluir atribultos somente se tiver pontos

Observações:

Procurar local seguro ficou para a proxima atualização pois a versão atual melhorias de atributos está concluida sem bugs aparente. Então resolvi que vou fazer um merge para atualizar a versão antiga e começar a nova.

### — Versão 3.0.1 — Terceira versão

Status: Disponibilizada no GitHub em 30/12/26.

Procurar local seguro

- [x] Mostrar a vida atual.
- [x] Recuperar uma quantidade de vida.
- [x] Impedir que a vida ultrapasse o valor máximo.
- [x] Chance de dar errado
---

— Proxima atualização:

- [ ] Adicionar inventario
- [ ] Adicionar alguns itens basicos
- [ ] Ter um banco de dados que poderá ser expandido no futuro
---


## Diário de desenvolvimento

### 23/12/2026 — Dia 01

Objetivo: Desenvolver o sistema de inicialização do jogo.

Infelizmente, não foi possível concluir tudo em apenas um dia. Vou continuar atualizando este documento com as novidades e o progresso do desenvolvimento.

---

### 26/12/2026 — Dia 02

Objetivo: Desenvolver a primeira interface do personagem.

Depois de me deparar com vários bugs que levaram horas para resolver, pois me forcei a não recorrer à ajuda de IA, finalmente consegui desenvolver uma interface básica para o meu jogo.

Resultado:

Nome: Victor
Classe: Cavaleiro
Vida: 120/120

Ainda pretendo adicionar algumas informações. Estamos finalmente um passo mais perto de disponibilizar a primeira versão!

---

### 27/12/2026 — Dia 03

Objetivo: Desenvolver o menu principal e implementar os atributos básicos dos personagens.

Eu queria ter concluído essas tarefas ontem, porém me deparei com um bug no código e fiquei aproximadamente 30 minutos tentando resolvê-lo, pois me recuso a recorrer à IA para solucionar os problemas.

Implementação dos atributos

Consegui terminar a implementação dos atributos básicos de cada classe.

As informações podem ser encontradas no arquivo "personagens.py", localizado na pasta principal do projeto.

Por enquanto, esses são apenas os atributos básicos dos personagens.

Resultado — Menu principal:
```
Menu principal
---------------Victor---------------
Vida: 105/105
Sua classe: Assassino
Seu ouro: 15
Arma atual: Nenhuma

------------Atividades------------
1) Sair para caçar
2) Procurar local seguro
3) Melhorias de atributos
4) Inventário
5) Sair
```

Conclusão

Todos os objetivos planejados foram concluídos! Até o momento, não foram identificados bugs.

O desenvolvimento foi realizado em ambiente Linux.

Entretanto, ainda não há muito conteúdo disponível para testar. Preciso implementar novas funcionalidades e adicionar mais conteúdo ao jogo, o que exigirá bastante tempo de desenvolvimento.

---

### 28/12/2026 — Dia 04

Objetivo: Adicionar o menu com um sistema de evoluir atributos.

Eu consigui fazer um sistema que consegue evoluir seus atributos conforme você os sobe

Porem não está completo ainda pois como disse estou tendo que estudar e desenvolver esse projeto ao mesmo tempo

Esse sistema ele usa uma formula matematica simples que eu mesmo pensei:
`Dano = (Pontos de Dano × 2) ÷ Dificuldade` ou `self.dano = (self.dano_pts * 2) / dificuldade` 

Graças a essa formula eu perdi muito tempo pois precisei ajustar todos os parametros para funcionarem corretamente basicamente refazer o sistema do zero

Conclusão:

Apenas quase nenhum dos objetivos foram concluidos ainda.

O desenvolvimento foi realizado em ambiente Linux.

Entretanto, ainda não há muito conteúdo disponível para testar. Preciso implementar novas funcionalidades e adicionar mais conteúdo ao jogo, o que exigirá bastante tempo de desenvolvimento.

---

### 29/12/2026 — Dia 05

Objetivo: Terminar e adicionar sistema de segurança basico em melhorar atributos

Terminei entre "aspas" o sistema de melhoria de atributos por que não tem muitos atributos para evoluir pois preciso pensar melhor em meus proximos passos.

tambem adicionei detalhes pequenos como leve ajuste no visual e pequenas formatações de texto 

Conclusão:

Alguns objetivos foram concluidos porem não 100% deles
 
O desenvolvimento foi realizado em ambiente Linux.

Entretanto, ainda não há muito conteúdo disponível para testar. Preciso implementar novas funcionalidades e adicionar mais conteúdo ao jogo, o que exigirá bastante tempo de desenvolvimento.

---

### 30/12/2026 — Dia 06

Objetivo: Começar e terminar sistema de recuperar vida (Local seguro)

Cara hoje estou imprecionado pensei que iria demorar horas para terminar esse novo sistema e que teria varios bugs diferentes, mas pela primeira vez funcionou praticamente tudo de primeira.

o que foi adicionado foi o seguinte:

agora o jogador consegue recuperar a vida em 30 pontos 

porem existe uma chance dele encontrar um lobo e perder entre 1 e 35 de vida ou apenas não consegui fazer nada.

adicionado versão [3.0.1]

eu tinha me esquecido de retirar o - 45 pontos de vida do codigo: "self.vida = (5 * self.vida_pts) - 45"

que tinha usado para testar se estava funcionando mas ja foi corrigido.




---

## Decisões e aprendizados

Esse aqui é um espaço reservado para registrar decisões importantes durante o desenvolvimento.

27/12/2026 — Usando ferramentas para formatar texto

Depois que aprendi a utilizar Markdown e GitHub, sempre fiz questão de criar e escrever meus próprios arquivos .md. Porém, corrigir todos os erros ortográficos e organizar a formatação manualmente acabava tomando bastante tempo.
Agora encontrei uma maneira de facilitar esse processo: continuo escrevendo meus próprios documentos, mas utilizo a inteligência artificial para corrigir os erros ortográficos e melhorar a formatação.
Isso está me ajudando bastante, pois consigo manter a autoria dos meus documentos e, ao mesmo tempo, economizar tempo durante o desenvolvimento.

---

## Problemas conhecidos

Lista de problemas que ainda precisam ser investigados ou corrigidos.

um bug peculiar acontece quando você recupera a vida que mostra você recuperou -15 de vida ao inves de 15.

trecho do codico:

```
if usuario.vida + 30 > usuario.vida_max:
    ajuste_de_vida = usuario.vida - usuario.vida_max
    usuario.vida = usuario.vida - ajuste_de_vida

    print (f"Você recuperou: {ajuste_de_vida}")
    print(f"Vida atual: {usuario.vida}")
    tempo(4)
```

você pode conferir o codigo completo na pasta `Mission of Darkness` arquivo `local_seguro.py`

## Esse bug foi corrigido na versão [3.0.2]

o que eu fiz foi alterar a ordem na hora de calcular `ajuste_de_escolha` trocando de `ajuste_de_vida = usuario.vida - usuario.vida_max`  para 
`ajuste_de_vida = usuario.vida_max - usuario.vida` o que fudou que antes como usuario_vida_max erá maior que a vida atual e eu estava colocando ele como negativo acontece que ele continuava negativo e ao inves de adicionar a vida ele retirava.

codigo atual:
```
if usuario.vida + 30 > usuario.vida_max:
    ajuste_de_vida = usuario.vida_max - usuario.vida
    usuario.vida += ajuste_de_vida

    print (f"Você recuperou: {ajuste_de_vida}")
    print(f"Vida atual: {usuario.vida}")
    tempo(4)
```

- Nenhum problema registrado até o momento.

---

## Próximos objetivos

- [x] Implementar o sistema de melhorias de atributos.
- [x] Implementar a recuperação de vida.
- [ ] Desenvolver o inventário.
- [ ] Adicionar novas atividades.
- [ ] Expandir o conteúdo jogável.

---

Este documento será atualizado conforme o desenvolvimento do Mission of Darkness.

## Ate o momento estou muito feliz porque não encontrei um problema grande suficiente para que eu precisa-se de ajuda da IA para resolver todo o codigo feito até o momento foi feito totalmemte por mim. OBRIGADO PROFESSOR (Gustavo Guanabara)
