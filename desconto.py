print("---💰BEM VINDO AO PYCASH💰---")

VP = float(input("🛍️Insira o valor do seu Produto: R$")) #Valor Produto
desconto = VP - VP * 0.12 #Aplicação do Desconto

print(f"🎉O seu produto ganhou um desconto de 12%🎉!!\n💸Valor de Pagamentos: R${desconto:.2f}")