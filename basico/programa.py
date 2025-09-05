"""
Programa que demana dos números pel teclat i que, si no es fiquen nombres enters o decimals, 
els torna a demanar fins que es fiquen i al final els suma i si són decimals ho mostra amb decimals.

"""

tipuscorrecte = False

while not tipuscorrecte:
        
    teclado1 = input("Escriu el primer numero: ")
    teclado2 = input("Escriu el segon numero: ")

    try:

        numero1 = float(teclado1)
        numero2 = float(teclado2)

        tipuscorrecte = True

        suma = numero1 + numero2

        if suma.is_integer():
            print("El resultat de la suma es:",int(suma))
        else:
            print("El resultat de la suma es:",suma)

        """
        valorsuma = str(suma)

        puntoDecimal = False

        esDecimal = False

        for digit in valorsuma:
            if digit == '.':
                puntoDecimal = True
                continue
            if puntoDecimal and digit != "0":
                esDecimal = True
                break

        if esDecimal:
            print("El resultat de la suma es:",suma)
        else:
            print("El resultat de la suma es:",int(suma))
        """
    except ValueError:
        
        print("Error! Torna-ho a provar")