## Tipos de Error


# SyntaxError

#print "¡Hola comunidad!" # Descomentar para Error
print("¡Hola comunidad!")


# NameError

language = "Spanish" # Comentar para Error
print(language)


# IndexError

my_list = ["Python", "Swift", "Kotlin", "Dart", "JavaScript"]
print(my_list[1])
print(my_list[2])
print(my_list[4])
print(my_list[-1])
#print(my_list[5]) # Desomentar para Error


# ModuleNotFound

#import maths # Desomentar para Error
import math


# AttributeError

#print(math.PI) # Desomentar para Error
print(math.pi)


# KeyError

my_dict = {"Nombre": "Albert", "Apellido":"Dalmau", "Edad":21, 1:"Python"}
print(my_dict["Edad"])
#print(my_dict["Apelido"]) # Desomentar para Error
print(my_dict["Apellido"])


# TypeError

#print(my_list["0"]) # Desomentar para Error
print(my_list[0])
print(my_list[False+2]) #el 'False' interpreta el valor 0 i el 'True' el valor 1

# ImportError

#from math import PI # Desomentar para Error
from math import pi
print(pi)


# ValueError

#my_int = int("10 años") # Desomentar para Error
my_int = int("10")
print(type(my_int))


# ZeroDivisionErro

print(4/2)
#print(4/0) # Desomentar para Error