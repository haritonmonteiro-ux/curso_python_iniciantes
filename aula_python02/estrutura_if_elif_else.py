#exercicios 217 a

numero = int(input("digite o numero:"))

if numero > 0:
    print("positivo")
elif numero < 0:
    print("negativo")
else:
    print("zero")
      
# exercicio de senha

senha_fixa = 13012012
senha = int(input("digite sua senha:"))

senha == senha_fixa

print("acesso liberado" if senha == senha_fixa else "acesso negado")

# temperatura

temperatura = int(input("digite a sua temperatura:"))

if temperatura <=15:
    print("frio")
elif temperatura <=25:
    print("agradavel")
else:
    print("calor")       
    
# vogal pu consoante

letra = input("digite sua letra em minúscula:")

if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
    print("vogal")
else:
    print("consoante")    
    
    
dias = int(input("digite um numero de 1 a 7:"))
    
if dias == 1:
        print("segunda-feira")
elif dias == 2:
        print("terça-feira")
elif dias == 3:
        print("quarta-feira")
elif dias == 4:
        print("quinta-feira")
elif dias == 5:
        print("sexta-feira")
elif dias == 6:
        print("sabado")                        
elif dias == 7:
        print("domingo")
else:
        print("numero errado tente novamente")  
        
        
    
nome = input("digite o nome do usuario:")
if nome == "Hariton" or nome == "Henderson":
        print("hello! what's up my friend")
else:
        print("quem é você")    
   