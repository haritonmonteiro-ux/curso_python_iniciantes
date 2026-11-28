ano_atual = 2026
nome = input("digite seu nome:")
ano_nascimento = int(input(f"ola,{nome}, digite o ano que você nasceu:"))
#print(type(ano_nascimento))

idade = ano_atual - ano_nascimento

maior_idade = True if idade >=18 else False 
can_vote = True if idade >=16 else False
can_drive = True if maior_idade else False

print ("maior de idade" if idade >=18 else "menor de idade")
print (f"Olá {"sim" if can_drive else "não"} pode dirigir")

print(f"Olá,{nome}, você tem {idade} anos de vida")

# aula de "if" and "else"

#if idade >= 18:
#    print("você é maior de idade.")
#else:
#    print("você é menor de idade.")