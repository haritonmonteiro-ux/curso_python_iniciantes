valor = int(input("Digite um valor:"))
porcentagem = valor * 10 / 100

desconto = valor - porcentagem

if valor >= 100:
    print(desconto)
else:
    print(f"pagando {valor}, não tem desconto my friend")
    
idade = int(input("digite sua idade aqui:"))

if idade <=12:
    print("criança")
elif idade > 12 and idade < 17:
    print("adolescente")
elif idade > 17 and idade < 60:
    print("adulto")
else:
    print("idoso")    
    
numero1 = int(input("Digite um número:"))
numero2 = int(input("Digite um numero:"))

if numero2 % 3 == 0:
    print("O número é divisível por 3")

else:
    print("O número não é divisível por 3") 
    
if numero2 % 5 == 0 and numero2 % 10 == 0:
    print("é multiplo de 5 e multiplo de 10")
elif numero2 % 5 == 0:
    print("multiplo de 5")
elif numero2 % 10 == 0:
    print("multiplo de 10")
else:
    print("não é multiplo de nada")   
    
# idade de uma pessoa para votar 

idade_votar = int(input("Digite sua idade aqui:")) 

if idade_votar == 16 or idade_votar == 17 or idade_votar > 70:
    print("é opcional votar")
elif idade_votar >= 18:
    print("é obrigado a votar")
else:
    print("não pode votar")     

# fora do intervalo

numero = int(input("Digite um número: "))

if numero >= 1 and numero <= 100:
    print("Dentro do intervalo")

else:
    print("Fora do intervalo")