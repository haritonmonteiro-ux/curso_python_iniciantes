peso = float(input("digite o seu peso:"))
altura = float(input("digite sua altura:"))

imc = peso / (altura **2)

classe = ""

if imc <18.5:
    classe = "abaixo do peso"
elif imc >= 18.5 and imc < 25:
    classe = "peso normal"
elif imc >= 25 and imc < 30:
    classe = "sobrepeso"
elif imc >= 30 and imc < 35:
    classe = "obesidade grau 1"
elif imc >= 35 and imc < 40:
    classe = "obesidadde grau 2"
elif imc >= 40:
    classe = "obesidade grau 3"
else:
    classe = "erro"
    
if classe != "erro":
    print (f"0 seu IMC é {imc:.2f} e você está em {classe}")
else:
    print("IMC incorreto.")