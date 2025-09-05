## Excepciones

numero1, numero2 = 5,6

numero1 = "5"

#try, except (Try, catch del Java)

try: 
    print(numero1 + numero2)
    print("No se ha producido ningun error")
except:
    #s'executa si s'ha produit una exepció (error)
    print("Se ha producido un error")


#try, except, else, finally

try:                                             
    print(numero1 + numero2)
    print("No se ha producido ningun error")

except:
    print("Se ha producido un error")

else: #opcional

    #el else s'executa si no es produeix cap excepció
    print("La ejecuccion continua correctamente")

finally: #opcional

    #el finally s'executa sempre
    print("La ejecuccion continua")


#excepcions per tipus

try: 
    print(numero1 + numero2)
    print("No se ha producido ningun error")

except ValueError:
    print("Se ha producido un error de valor")

except TypeError:
    print("Se ha producido un error de tipo")


#captura de la informació de la expeció

try: 
    
    print(numero1 + numero2)
    print("No se ha producido ningun error")

except ValueError as error:
    print(error)

except Exception as exeption:                #amb 'exeption' agafa cualsevol excepció i la pots guardar a una variable de tipus 'TypeError'
    print(exeption)
    print(type(exeption))
    

#així validem si l'usuari ha entrat un número enter pel teclat i comprovem si és positiu o negatiu

teclado = input("Escribe un numero entero: ")

try:
    teclado = int(teclado)
    if teclado > 0:
        print("tu numero es positivo")
    elif teclado < 0:
        print("tu numero es negativo")

    print("Tu numero entero es:", teclado)

except ValueError:
    print("No has puesto un numero entero")
