## Strings

# Definición

my_string = "Mi String"
my_other_string = "Mi otra String"

print(len(my_string))
print(len(my_other_string))

mi_variable = 10

mi_otra_variable = 220

print(my_string + " " + my_other_string) #concatenar variables tipus string amb el '+'

print(my_string, my_other_string) #millor fer-ho així com tots els demes tipus

boolean = True

print("la resposta es:", boolean)

my_new_line_string = "esta es una string\ncon salto de línea"
print(my_new_line_string)

my_new_tab_string = "esta es una string\tcon tabulación"
print(my_new_tab_string)

my_scape_string = "\\t esta es una string \\n escapada" 
print(my_scape_string) #pot printar la \t i \n per si es necesita


## Formateo

# %s = string, %d = int, %f = float, %.'nº de digits'f = float amb el nombre de decimals indicats

name, surname, age = "Albert", "Dalmau", 20

print("Mi nombre es {} {} y tengo {} años".format(name,surname,age))

print("Mi nombre es %s %s y tengo %d años" %(name,surname,age)) #formatejem les variables segons el seu tipus

division = 10 / 3

print("El resultado es: %.2f" %(division)) #mostrem la divisió amb només dos decimals 

print("El meu nom es:",name,surname,"i tinc",age,"Anys") #Forma típica de imprimir variables

print(f"El meu nom es {name} {surname} i tinc {age} anys") #la 'f' al principi es per formatjear directament sense importar el tipus de variable

## Desempaquetando caracteres

language = "python"
a, b, c, d, e, f = language #fica cada lletra de la string a cada variable, ha de ser exactes

print(a)
print(f)

## recortacion de strings

#despres de ':' indica ho agafi tot fins a la posició indicada excloent aquesta

language_slice = language[1:3]
print(language_slice)

language_slice = language[1:]
print(language_slice)

#aqui nomes agafara el caracter a la posicio indicada, començara a contar desde la primera lletra que es el 0
language_slice = language[-2]
print(language_slice)

## Strings del revés

reversed_string = language[::-1]
print(reversed_string)

## Funciones

print(language.capitalize())        #converteix la primera lletra a majuscula
print(language.upper())             #converteix totes les lletres a majuscula
print(language.count("t"))          #retorna el nombre de vegades en què es repeteix allò que li hem indicat
print(language.isnumeric())         #retorna 'True' si es tracta d'un numero
print("1".isnumeric())              #retorna 'True' si la String esta composta nomes per numeros
print(language.lower())             #coverteix totes les lletres a minuscules
print(language.lower().isupper())   #pasa la string a minuscules i comprova si son majuscules
print(language.startswith("py"))    #retorna 'True' si la string comença amb allò que li hem indicat