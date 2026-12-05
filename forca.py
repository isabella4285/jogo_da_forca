import random
import os 

score = 0

def main():
    global score
    print("========================================================================================")
    print("=====================================JOGO DA FORCA======================================")
    print("========================================================================================")
    while True:
        nome = input("Digite o seu nome: ")
        score = 0
        trocar_jogador = jogar()
        salvar_pontuacao(nome, score)
        if not trocar_jogador:
            break

def salvar_pontuacao(nome, pontos):
    caminho = os.path.join(os.path.dirname(__file__), "scores", "forca_pontuacoes.txt")
    with open(caminho, "r", encoding="utf-8") as f:
        linhas = f.readlines()

    novas_linhas = []
    jogador_encontrado = False
    for linha in linhas:
        nome_salvo, separador, pontos_salvos = linha.rstrip("\r\n").partition(":")
        if separador and nome_salvo.strip() == nome and not jogador_encontrado:
            total = int(pontos_salvos.strip()) + pontos
            novas_linhas.append(f"{nome}: {total}\n")
            jogador_encontrado = True
        else:
            novas_linhas.append(linha)

    if not jogador_encontrado:
        novas_linhas.append(f"{nome}: {pontos}\n")

    with open(caminho, "w", encoding="utf-8") as f:
        f.writelines(novas_linhas)

def jogar():
    while True:
        temas = ["países", "frutas", "animais", "profissões", "objetos", "cores", "esportes", "filmes", "músicas", "tecnologia"]
        escrita = False
        modo = int(input("Qual modo você deseja jogar?\n1 - Escolher um tema\n2 - Digitar uma palavra para o amigo adivinhar\n|"))
        if(modo == 1):
            print("Escolha um tema:")
            for i, tema in enumerate(temas):
                print(f"{i + 1} - {tema}")
            tema_escolhido = int(input("|")) - 1
            if tema_escolhido < 0 or tema_escolhido >= len(temas):
                print("Tema inválido. Escolhendo um tema aleatório.")
                tema = random.choice(temas)
            else:
                tema = temas[tema_escolhido]
        elif(modo == 2):
            escrita = True
            word = input("Digite a palavra para o amigo adivinhar: ").lower()

        jogo_da_forca(tema if not escrita else None, escrita, word if escrita else None)
        print("Jogar novamente ou trocar de jogador? (s/n/trocar)")
        resposta = input().lower()
        if resposta == "s":
            continue
        elif resposta == "trocar":
            return True
        elif resposta == "n":
            print("Obrigado por jogar!")
            return False
        else:
            print("Opção inválida. Escolha novamente.")
            print("Jogar novamente ou trocar de jogador? (s/n/trocar)")
            continue
        

def jogo_da_forca(tema, escrita, word):
    #temas = ["países", "frutas", "animais", "profissões", "objetos", "cores", "esportes", "filmes", "músicas", "tecnologia"]
    if escrita:
        palavra = word
    else:
        palavra = escolher_palavra(tema) #depois colocar a opcao de escolher o tema ou voce mesmo digitar a palavra pro amigo adivinhar
    palavra_secreta = palavra.lower()
    letras_corretas = []
    letras_tentadas = []
    tentativas = 6

    print("Você tem", tentativas, "tentativas para adivinhar a palavra.")
    
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        desenha_boneco(tentativas)
        palavra_oculta = ""
        for letra in palavra_secreta:
            if letra in letras_corretas:
                palavra_oculta += letra
            else:
                if letra == " ":
                    palavra_oculta += " "
                else:
                    palavra_oculta += "_ "
        print(palavra_oculta)
        
        if palavra_oculta == palavra_secreta:
            print("Parabéns! Você ganhou!")
            pontuacao(tentativas)
            break
        
        if tentativas == 0:
            print(f"Você perdeu! A palavra era: {palavra_secreta}")
            break
        
        palpite = input("Digite uma letra: ").lower()
        
        if palpite in letras_tentadas:
            print("Você já tentou essa letra.")
        elif palpite in palavra_secreta:
            letras_corretas.append(palpite)
            print("Letra correta!")
            letras_tentadas.append(palpite)
        else:
            tentativas -= 1
            print(f"Letra errada! Tentativas restantes: {tentativas}")
            letras_tentadas.append(palpite)
        

def escolher_palavra(tema):
    match tema:
        case "países":
            arquivo = "temas/paises.txt"
        case "frutas":
            arquivo = "temas/frutas.txt"
        case "animais":
            arquivo = "temas/animais.txt"
        case "profissões":
            arquivo = "temas/profissoes.txt"
        case "objetos":
            arquivo = "temas/objetos.txt"
        case "cores":
            arquivo = "temas/cores.txt"
        case "esportes":
            arquivo = "temas/esportes.txt"
        case "filmes":
            arquivo = "temas/filmes.txt"
        case "músicas":
            arquivo = "temas/musicas.txt"
        case "tecnologia":
            arquivo = "temas/tecnologia.txt"

    with open(arquivo, 'r', encoding='utf-8') as f:
        palavra = f.read().splitlines()
    palavra = [p.strip() for p in palavra if p.strip()]
    
    return random.choice(palavra)

def desenha_boneco(tentativas):
    n = 6 - tentativas
    bonecos = [
        '''
        -----
        |   |
        |   
        |  
        |  
        _
        ''',
        '''
        -----
        |   |
        |   o
        |  
        |  
        _
        ''',
        '''
        -----
        |   |
        |   o
        |   |
        |   
        _
        ''',
        '''
        -----
        |   |
        |   o
        |  /|
        |   
        _
        ''',
        '''
        -----
        |   |
        |   o
        |  /|\\
        |  
        _
        ''',
        '''
        -----
        |   |
        |   o
        |  /|\\
        |  /
        _
        ''',
        '''
        -----
        |   |
        |   o
        |  /|\\
        |  / \\
        _
        '''
    ]
    print(bonecos[n])

def pontuacao(tentativas_restantes):
    global score
    score += 10*tentativas_restantes
    print(f"Pontuação: {score}")

if __name__ == "__main__":
    main()
