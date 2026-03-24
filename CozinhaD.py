print("🧊Calculadora de Dimensões🧊")

Comprimento = float(input("📏Insira o Comprimento da Cozinha(Em Metros): "))
Largura = float(input("📏Insira a Largura da Cozinha (Em Metros): "))
Altura = float(input("📏Insira a altura da Cozinha(Em Metros): "))

P1 = Altura * Comprimento * 2
P2 = Altura * Largura * 2

Parede = P1 + P2

Caixas = Parede // 1.5 + 1

print(f"📦A quantidade de caixas necessárias é de {Caixas}📦🍴para sua Cozinha🍴\n Para cobrir a cozinho que contém {Parede:.0f} M²")
