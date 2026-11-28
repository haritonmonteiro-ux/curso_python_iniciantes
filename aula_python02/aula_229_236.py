quantidade = int(input("Quantas maçãs você comprou? "))

if quantidade < 12:
    total = quantidade * 1.30
else:
    total = quantidade * 1.00

print(f"você comprou {quantidade}, então O valor total da compra é: R$", total)


# resultados correspondentes

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

operacao = input("Digite a operação (+, -, * ou /): ")

if operacao == "+":
    resultado = numero1 + numero2
    print("Resultado:", resultado)

elif operacao == "-":
    resultado = numero1 - numero2
    print("Resultado:", resultado)

elif operacao == "*":
    resultado = numero1 * numero2
    print("Resultado:", resultado)

elif operacao == "/":
    if numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("Não é possível dividir por zero!")

else:
    print("Operação inválida!")
    
 #   media do aluno
 
 
media = float(input("Digite a media do aluno aqui:"))

if media >=9 and media <=10:
    print("Nota A")
elif media >=7 and media <=8.9:
    print("Nota B")
elif media >=5 and media <=6.9:
    print("Nota C")
elif media < 5:
    print("Nota D")
else:
    print("reprovado")  
    
# ano bissexto

ano = int(input("Digite seu ano de nascimento: "))

if ano % 400 == 0:
    print("Você nasceu em um ano bissexto!")

elif ano % 4 == 0 and ano % 100 != 0:
    print("Você nasceu em um ano bissexto!")

else:
    print("Você nasceu em um ano não bissexto!")      
    
    # numero maior
    
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
numero3 = int(input("Digite o terceiro número: "))

if numero1 > numero2 and numero1 > numero3:
    print("O maior número é:", numero1)

elif numero2 > numero1 and numero2 > numero3:
    print("O maior número é:", numero2)

elif numero3 > numero1 and numero3 > numero2:
    print("O maior número é:", numero3)

else:
    print("Existem números iguais.")  
    
# numero menor


numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
numero3 = int(input("Digite o terceiro número: "))

if numero1 < numero2 and numero1 < numero3:
    print("O menor número é:", numero1)

elif numero2 < numero1 and numero2 < numero3:
    print("O menor número é:", numero2)

elif numero3 < numero1 and numero3 < numero2:
    print("O menor número é:", numero3)

else:
    print("Existem números iguais.")
    
# 235      

hora = int(input("Digite a hora do dia (0 a 23): "))

if hora >= 6 and hora < 12:
    print("Bom dia!")

elif hora >= 12 and hora < 18:
    print("Boa tarde!")

elif hora >= 18 and hora <= 23 or hora >= 0 and hora < 6:
    print("Boa noite!")

else:
    print("Hora inválida!")  
    
# mostre se é maiúscula ou menuscula

letra = input("Digite uma letra: ")

if letra.isupper():
    print("A letra é maiúscula.")
elif letra.islower():
    print("A letra é minúscula.")
else:
    print("Você não digitou uma letra válida.")    
    
    
   