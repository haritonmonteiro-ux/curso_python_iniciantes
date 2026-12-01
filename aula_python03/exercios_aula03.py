consumo = float(input("digite o seu consumo aqui:"))

if consumo <= 100:
    valor = consumo * 0.60
else:
    valor = (100 * 0.60) + ((consumo - 100) * 0.90)
   
    print(f"valor da conta de energia: Reais {valor: .2f}")
    
    
    
    
tempo = int(input("Digite o tempo de serviço (em anos): "))
salario = float(input("Digite o salário atual: R$ "))

if tempo < 5:
    reajuste = salario * 0.05
elif tempo <= 10:
    reajuste = salario * 0.10
else:
    reajuste = salario * 0.15

novo_salario = salario + reajuste

print(f"Reajuste: R$ {reajuste:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")    
        

