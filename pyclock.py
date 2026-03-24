print("⏰Bem Vindo ao PYCLOCK⏰")


VI = int(input("Insira um tempo em segundos: ")) #Valor inteiro

H = VI // 3600 #Calculo
M = (VI % 3600) // 60 #Calculo minutos
S = VI % 60 #Calculo Segundos
print(f"O horário inserido foi concedido com sucess (Horário Inserido ⏳{VI}⏳)\n⌚Resultado: {H} Horas {M} Minutos - {S} Segundos⌚")
