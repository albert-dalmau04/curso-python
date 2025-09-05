## Condicionales

my_condition = False

if my_condition:  #comprova si la variable es True
    print("Se ejecuta la condicion del if")

my_condition = 5 * 3

if my_condition == 10: 
    print("Se ejecuta la condicion del segundo if")

if my_condition > 10:  
    print("Es mayor que 10")
else:
    print("Es menor que 10")

print("La ejecución continua")

if my_condition > 10 and my_condition < 20:  
    print("Es un numero entre el 10 y el 20")
    if my_condition == 15:                      
        print("El numero es el 15")

elif my_condition < 5:  #else if
    print("El numero es mas pequeño que 5")
else:
    print("Es menor que 10 y mayor que 5 o es mayor o igual que 20")

print("La ejecución continua")

my_string = ""

if my_string: #dona 'False' perque la string es buida
    print("La string no esta vacia")
else:
    print("La string esta vacia")

my_other_string = "Mi cadena de texto"

if not my_other_string == "Mi cadena de t€xt0": # aixi comprovem si una condició es False
    print("La string no es igual al texto")


#aixi comprovem si una variable es d'algun tipus en concret

if type(my_condition) == int:
    print("La variable es un entero")