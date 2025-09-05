## Diccionarios

#aixi creem els diccionaris
my_dict = dict()
my_other_dict = {}

print(type(my_dict))
print(type(my_other_dict))


#es com una llista, pero la principal caracteristica es que utilitza un format de: 'clau':'valor'

my_other_dict = {"Nombre": "Albert", "Apellido":"Dalmau", "Edad":20, 1:"Python"} 

my_dict = {
    "Nombre":"Albert",
    "Apellido":"Dalmau",
    "Edad":20,
    "lenguajes":{"Python","Java","php"}, #aixo es un set dintre del diccionari
    1:1.76,
    123:True 
}


print(my_dict)
print(my_other_dict)

print(len(my_other_dict))
print(len(my_dict))

print(my_dict["Nombre"]) #printem el valor de la clau

my_dict["Nombre"] = "Pepito" #canviem el valor de 'Nombre'
print(my_dict["Nombre"])

print(my_dict[1])

my_dict["Calle"] = "Calle de Albert" #afegim clau i valor al diccionari
print(my_dict)

del my_dict["Calle"], my_dict["Apellido"] #esborrem claus del diccionari juntament amb els seus valors
print(my_dict)

#retorna true o false si les claus estan al diccionari
print("Nombre" in my_dict)
print("Apellido" in my_dict)

print(my_dict.items())  #printa les claus amb els seus valors del diccionari
print(my_dict.keys())   #printa les claus del diccionari
print(my_dict.values()) #printa els valors del diccionari

my_new_dict = dict.fromkeys(("Nombre", 1, "Piso")) #creem un diccionari nou amb les claus indicades sense valors
print(my_new_dict)

my_list = ["Hola", "Buenos", "Días"]
my_new_dict = dict.fromkeys(my_list)  #tambe podem crear les claus del diccionari a partir de una llista
print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict)  #tambe podem crear les claus del diccionari a partir d'un diccionari
print(my_new_dict)

print(list(my_new_dict)) #pasem les claus de un diccionari a una llista
print(tuple(my_new_dict)) #pasem les claus de un diccionari a una tupla
print(set(my_new_dict)) #pasem les claus de un diccionari a un set