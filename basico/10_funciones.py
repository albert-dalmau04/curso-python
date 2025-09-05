## Funciones


def my_function ():      #així creem funcions (mètodes) amb python

    print("Esto es una funcion")
    

my_function ()           #aixi cridem a les funcions
my_function ()
my_function ()

#les funcions s'executen en ordre, per tant no podem cridar a una funció que no hagi estat creada previament

def sum_of_two_values (first_value, second_value):

    print("El resultat de la suma es:" , first_value + second_value)

sum_of_two_values(5,7)
sum_of_two_values(531,5849)
sum_of_two_values("5","7")
sum_of_two_values(1.4,2.35)


def sum_of_two_values_with_return (first_value, second_value):  #aquesta funció retorna un valor, no podem triar el tipus de valor que volem que ens retorni
    
    suma = first_value + second_value
    return suma
    
my_result = sum_of_two_values_with_return(10,5)
print(my_result)


name = input("Escriu el teu nom: ")
surname = input("Escriu el teu cognom: ")

def print_name (nom,cognom):
    print(f"El teu nom es: {nom} i el teu cognom es: {cognom}")

print_name(name,surname)

print_name(cognom="Dalmau", nom="Albert")  #podem definir els valors dels parametres directament

def print_name_with_default (nom, cognom, alias = "Sin Alias"):  #podem definir parametres per defecte
    print(f"{nom} {cognom} {alias}")

print_name_with_default("Albert", "Dalmau")

def print_upper_texts (*texts):            #definim que el paràmetre serà una tupla, per tant, podem ficar més d'un alhora

    for text in texts:
        print(text.upper())


print_upper_texts("Hola", "Python", "3")
print_upper_texts("Hola")