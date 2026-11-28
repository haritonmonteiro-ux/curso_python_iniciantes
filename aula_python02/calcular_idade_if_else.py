ano_atual = 2026
nome = input("digite seu nome:")
ano_nascimento = int(input(f"ola,{nome}, digite o ano que você nacceu:"))
#print(type(ano_nascimento))

idade = ano_atual - ano_nascimento

print(f"Olá,{nome}, você tem {idade} anos de vida")

# aula de "if" and "else"

if idade >= 18:
    print("você é maior de idade.")
else:
    print("você é menor de idade.")