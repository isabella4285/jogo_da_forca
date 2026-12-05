import random

def jogo_da_forca():
    palavras = ["uganda", "brasil", "liechtenstein", "servia", "lesoto", "guiana", "nicaragua", "tunisia", "marrocos", "suazilandia"]
    palavra_secreta = random.choice(palavras)
    letras_corretas = []
    tentativas = 6
    
    print("Jogo da Forca!")
    print("Tema: Países")
    print("A palavra tem", len(palavra_secreta), "letras.")
    print("Você tem", tentativas, "tentativas para adivinhar a palavra.")
    
    
    while True:
        palavra_oculta = ""
        for letra in palavra_secreta:
            if letra in letras_corretas:
                palavra_oculta += letra
            else:
                palavra_oculta += "_"
        print(palavra_oculta)
        
        if palavra_oculta == palavra_secreta:
            print("Parabéns! Você ganhou!")
            break
        
        if tentativas == 0:
            print(f"Você perdeu! A palavra era: {palavra_secreta}")
            break
        
        palpite = input("Digite uma letra: ").lower()
        
        if palpite in letras_corretas:
            print("Você já tentou essa letra.")
        elif palpite in palavra_secreta:
            letras_corretas.append(palpite)
            print("Letra correta!")
        else:
            tentativas -= 1
            print(f"Letra errada! Tentativas restantes: {tentativas}")

jogo_da_forca()




