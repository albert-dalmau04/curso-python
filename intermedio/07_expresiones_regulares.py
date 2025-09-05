## Expresiones Regulares

import re

# match

my_string = "Esta es la lección número 7: Lección llamada Expresiones Regulares"
my_other_string = "Esta no es la lección numero 6: Manejo de Ficheros"

match = re.match("Esta es la lección", my_string, re.I) #mira si coincideix el començament, no tenint en compte les majuscules i minuscules
print(match)
start, end = match.span() #ens indica entre quins caracters es troba, com que es una tupla, ho guardem amb 2 valors
print(my_string[start:end]) #printem el valor coincident

match = re.match("Esta no es la lección", my_other_string)

#altres formes de comprovar-ho:

#if not match == None:
#if match is not None:

if match != None:
    print(match)
    start, end = match.span()
    print(my_other_string[start:end])


#print(re.match("Expresiones Regulares", my_string))


# search

seach = re.search("lección", my_string, re.I)   #ens retorna el primer match del valor buscat a la string
print(seach)
start, end = seach.span()
print(my_string[start:end])


# findall

findall = re.findall("lección", my_string, re.I)    #ens fica a una llista cuantes vegades surt el valor indicat a la String
print(findall)
number = len(findall)   #agafem cuantes vegades s'ha repetit el valor a la string
print(number)


# split

print(re.split(":", my_string)) #ens crea una llista separant la string amb el valor que li hem indicat


# sub

print(re.sub("Expresiones Regulares", "RegEx", my_string)) #ens retorna la string amb allò que hem volgut substituir

#altres maneres de fer-ho
print(re.sub("lección|Lección", "LECCIÓN", my_string))
print(re.sub("[l|L]ección", "LECCIÓN", my_string))
print(re.sub("lección", "LECCIÓN", my_string, flags=re.I))


# Patrones

pattern = r"[lL]ección"     #definim que ens busqui amb 'L' o 'l' la paraula 'lección'
print(re.findall(pattern, my_string))

pattern = r"[lL]ección|Expresiones"     #definim que ens busqui amb 'L' o 'l' la paraula 'lección i la paraula 'Expresiones'
print(re.findall(pattern, my_string))

pattern = r"[0-9]"      #definim que ens busqui qualsevol número (caràcter a caràcter)
print(re.findall(pattern, my_string))
print(re.search(pattern, my_string))

pattern = r"\d"         #definim que ens busqui qualsevol número i no té en compte els caràcters
print(re.findall(pattern, my_string))

pattern = r"\D"         #definim que ens busqui qualsevol caràcter i no té en compte els números
print(re.findall(pattern, my_string))

pattern = r"[l].*"      #definim que ens busqui tot a partir de cuan trobi una 'l'
print(re.findall(pattern, my_string))

#definim una expressió regular per validar un correu electrònic
pattern = r"^(?![.])(?!.*[.]{2})[A-Za-z0-9._%+-]+(?<![.])@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
teclado = input("Escribe tu correo electrónico: ")
print(re.match(pattern, teclado))   
print(re.search(pattern, teclado))
print(re.findall(pattern, teclado))