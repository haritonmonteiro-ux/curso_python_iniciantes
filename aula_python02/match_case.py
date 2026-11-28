numero = int (input("digite um numero inteiro:"))
opção = numero

match opção:
    case 1:
        print("Domingo dia de tomar umas")
    case 2:
        print("Sabado")
    case 3:
        print("Sexta")
    case 4:
        print("Quinta")
    case 5:
        print("Quarta")
    case 6:
        print("Terça")
    case 7:
        print("Segenda")
    case _:
        print("opção invalida")                            