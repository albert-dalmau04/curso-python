## Bucles

# While

my_condition = 0

while my_condition <= 10:
    print(my_condition)
    my_condition += 1
else:                                            #podem ficar un else dintre del while
    print("El numero es mayor que 10") 

print("La ejecucion continua")

print("Valor de la variable:",my_condition)

while my_condition < 20:
    my_condition += 2
    if my_condition == 15:
        print("Se detiene la ejecuccion")
        break                                    #el break s'utilitza per sortir del bucle

    print(my_condition)


print("La ejecuccion continua")


#així podem crear un bucle infinit, normalment això no interessa

"""
while True:
    print(my_condition)
    my_condition += 1
"""

# For

my_list = [1,2,3,4,5,3,6,7,8]

for element in my_list:    # aixo seria com un 'ForEach' del Java
    print(element)


my_tuple = (20, 1.74, "Albert", "Dalmau", "Bravo")

for element in my_tuple:    
    print(element)

my_set = {"Albert", "Dalmau", 20}

for element in my_set:    
    print(element)

my_dict = {"Nombre": "Albert", "Apellido":"Dalmau", "Edad":20, 1:"Python"} 

for element in my_dict:  #imprimim les claus del diccionari
    print(element)

for element in my_dict.values():  #imprimim els valors del diccionari
    print(element)
else:                             #podem ficar un else dintre d'un bucle for
    print("El bucle for del diccionario ha terminado")

for element in my_dict:
    print(element)
    if element == "Edad":

        print("Has encontrado la edad")

        continue                       #aquesta funció fa que continuï el bucle, però surt del if i continua des del for 

    print("El bucle continua")
else:
    print("El bucle ha terminado")



language = 'Python'                    #amb un for podem desgloçar les lletres

for letter in language:
    print(letter)
    

for i in range (4):          #aixi fem el fori del java

    print("Hola")


nueva_lista = []

for i in range (len(language)):
   nueva_lista.append(language[i])      #així podem separar els caràcters d'una string a una llista


print(nueva_lista)