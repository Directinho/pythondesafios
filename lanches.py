print("🍔Bem vindo ao Lanches.py🍔")
print("O que você deseja?\n🍔1 - Lanche\n🧃2 - Bebida\n🧁3 - Sobremesa\n❌4 - Sair")

valor = int(input("Insira o valor: "))
firstValor = int(0)
secondValor = int(0)
thirdValor = int(0)
match valor:
    case 1:
        print("Lanches Prontos:\n🌭1 - Cachorro Quente: R$10.00 \n🍔2 - Hamburguer: R$15.00")
        firstValor = int(input("Insira o valor: "))
        if firstValor == 1:
            print("Seu Pedido é um 🌭Cachorro quente🌭\nValor: R$10.00")
        else:
            firstValor == 2
            print("Seu pedido é um 🍔Hamburguer🍔\nValor: R$15.00")

    case 2:
        print("Bebidas:\n1 - 🥤Refrigerante: R$6.00\n2 - 🧃Suco: 8.00")
        if secondValor == int(input("Insira o valor:")):
            if secondValor == 1:
                print("Seu Pedido é um 🥤refrigerante🥤\nValor: R$6.00")
        else:
            secondValor == 2
            print("Seu Pedido é um 🧃Suco🧃\nValor: R$8.00")
    case 3:
        print("Sobremesas:\n1 - 🍦Sorvete: R$3.00\n2 - 🍰Bolo: R$12.00")
        thirdValor = int(input("Insira o valor: "))
        if thirdValor == 1:
            print("Seu Pedido é um 🍦Sorvete🍦\nValor: R$3.00")
        else:
            thirdValor == 2
            print("Seu Pedido é um 🍰Bolo🍰\nValor: R$12.00")
    case 4:
        print("😀Obrigado. Volte sempre")
    case _:
        print("Valor Invalido")
