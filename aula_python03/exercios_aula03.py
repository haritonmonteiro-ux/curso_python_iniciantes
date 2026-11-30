consumo = float(input("digite o seu consumo aqui:"))

if consumo <= 100:
    valor = consumo * 0.60
else:
    valor = (100 * 0.60) + ((consumo - 100) * 0.90)
   
    print(f"valor da conta de energia: Reais {valor: .2f}")
        

