idade = int(input("Digite sua idade: "))

if idade >= 18:
    habilitacao = input("Você possui carteira de habilitação? (sim/não): ")
    
    if habilitacao =="sim":
        carro = input("você possui carro? sim/não:")
        
        if carro == "sim":
            documento = input("A documentação esta em dia? sim/não:")
            
            if documento == "sim":
                print("você pode dirigir seu carro")
            else:
                print("você possui carro mas a documentação esta irregular")
        else:
            print("possui a habilitação, mas não tem carro")
    else:
        print("você é maior de idade mas não possui habilitação")
else:
    print("você é menor de idade não pode dirigir")    


#     

numero = int(input("digite um numero:"))

if numero > 0:
    if numero % 2 == 0:
        print("numero par")
    else:
        print("numero impa")
else:
    print("não é numero positivo") 
    
    
    
nome = input("digite o nome do usuario:")
usuario = "Hariton"
senha = input(" digite sua senha:")
password = 123456

if usuario == nome:
    if password == senha:
        print("Acesso liberado")
    else:
        print("Acesso negado")
else:
    print("Acesso invalido")            


               