# Python---RPG-on-the-terminal
Trabalho executado para atividade avaliativa da faculdade. Onde foi criado um jogo de RPG simplificado para uma apresentação de POO e para praticar os conhecimentos obtidos em um exercicio prático e divertido.
Esse exercicio foi feito de forma simplificada afim de atender aos aspectos da apresentação do mesmo, porém os codigos tem total possibilidade de escalabilidade para um jogo mais consistente e robusto, não se limitando a um tempo ou número de turnos baixo como foi feito nos códigos usados.

FUNCIONAMENTO:
A proposta permite escolher dentre 5 classes de personagens com habilidades e status próprios, onde ao selecionar o número de jogadores, sendo de 1 até 3, os players adicionam um nome ao personagem e começam as rodadas de combate. Com base no número de jogadores é definido o número de monstros no primeiro turno(o número de monstros é igual ao de jogadores), então começa o combate na ordem jogadores (todos um seguido do outro) e depois os monstros (tambem um seguido do outro). caso os players estejam todos vivos após a rodada dos monstros um novo turno se inicia e loop de turnos recomeça.

ORDEM DE TURNOS:
TURNO DOS JOGADORES -> Jogador 1 -> Jogador 2 -> TURNO DOS MONSTROS -> Monstro 1 -> Monstro 2 -> REPETE TUDO ATÉ UM DOS LADOS GANHAR

Devido ao aspecto da apresentação de forma rápida, após a vitória dos jogadores o próximo turno é o final, onde será iniciado o comfronto com o boss, caso os jogadores vençam, o jogo termina com uma mensagem de vitória, caso contrário uma mensagem de derrota aparecerá.

OBSERVAÇÕES:
Os monstros já foram pré-definidos com status que visam garantir a vitória dos jogadores e encurtar o jogo para a apresentação, porém a estrutura de cada monstro segue um padrão definido, permitindo a adição de incontaveis novos mostros de forma rápida e prática.

Foi também adicionado um sistema de níveis para simular um RPG de evolução de personagens, contudo devido ao limite de tempo o mesmo só foi apicado, mas não tem um efeito efetivo na mudança do jogo dos turnos como o fortalecimento dos personagens. Mesmo assim a mecânica de aumento de níveis e evolução dos status dos personagens está inclusa no código para facilitar a expansão do mesmo caso seja desejado.

ESTRUTURA:
O projeto buscou separar as ações e classes em diferentes arquvos para melhorar a organização, facilitar a correção de bugs dos códigos e trabalhar as alterações de lógica necessárias para a execução correta do projeto.

Projeto
│
├── main.py
├── combate.py
├── personagem.py     
├── monstros.py        
│
├── guerreiro.py
├── arqueiro.py
├── mago.py
├── druida.py
└── espadachin.py

FLUXO DE COMBATE COMPLETO:
IníciO
↓
Escolha do número de jogadores
↓
Escolha das classes
↓
Escolher os nomes
↓
Mostrar atributos
↓
Início dos turnos
↓
Enfrentar monstro
↓
Vitória?
↓
Ganha XP
↓
Subiu de nível
↓
Novo monstro
↓
Boss
↓
Fim
