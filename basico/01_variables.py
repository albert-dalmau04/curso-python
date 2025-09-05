## Variables

my_string_variable = "mi string"  #les variables que tinguin dues o més paraules les ajuntarem amb '_' i estaran totes amb minuscula
print(my_string_variable)

my_int_variable = 1
print(my_int_variable)

my_bool_variable = True
print(my_bool_variable)

variable_int_to_string = str(my_int_variable) #pasar de int a string

print(type(variable_int_to_string)) #ens dona un valor 'str'

print(my_string_variable , variable_int_to_string , my_bool_variable)   #per printar varies variables amb un print() es separaden amb ','

print("el valor de la variable entera es de:", my_int_variable) #no cal ficar un espai al final del text cuan volem printar una variable perque ja ho fa sol

print("La longitud de la variable string es de:", len(my_string_variable), "caracters") #len es el 'lenght' de java

name, surname, age, alias = "albert", "dalmau", 20, "albert04" #podem crear varies variables alhora de diferents tipus

print("el meu nom es:", name, "El meu cognom es:", surname, "El meu alias es:", alias, "i tinc", age, "anys") 

first_name = input("Escriu el teu nom: ") #així demanem dades pel teclat a l'usuari, es guarda directament a una variable tipus string

age = input("Escriu la teva edat: ")  #la variable age canvia el valor

print("el teu nom es:", first_name)

print("la teva edat es:", age)

print(type(first_name))


#podem canviar el tipus de les variables directament guardant nous tipus de valors diferents, s'ha de vigilar amb això

age = "albert"
first_name = 10000

print(first_name)
print(age)

#recordar que a la funció print() no cal ficar espai al final del text, pero a la funció input() sí