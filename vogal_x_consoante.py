print("Verificador de Letra: Consoante ou Vogal.")
letra = input("Insira a letra: ")

if letra == 'a' or letra == 'e' or letra == 'i' or letra == 'u' or letra == 'o':
    print(f"A sua letra é Vogal!\nLetra escolhida: {letra}")
else:
    print(f"A sua letra é consoante!\nLetra escolhida: {letra}")