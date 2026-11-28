# questões de 237 a 250

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
numero3 = int(input("Digite o terceiro número: "))

if numero1 <= numero2 and numero1 <= numero3:
    if numero2 <= numero3:
        print(numero1, numero2, numero3)
    else:
        print(numero1, numero3, numero2)

elif numero2 <= numero1 and numero2 <= numero3:
    if numero1 <= numero3:
        print(numero2, numero1, numero3)
    else:
        print(numero2, numero3, numero1)

else:
    if numero1 <= numero2:
        print(numero3, numero1, numero2)
    else:
        print(numero3, numero2, numero1)
        
#lados 

lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

if lado1 > 0 and lado2 > 0 and lado3 > 0 and lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:

    print("Os lados formam um triângulo!")

    if lado1 == lado2 and lado2 == lado3:
        print("Triângulo equilátero.")

    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triângulo isósceles.")

    else:
        print("Triângulo escaleno.")

else:
    print("Os lados não formam um triângulo.")   
    
    
         