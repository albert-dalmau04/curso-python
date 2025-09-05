## Sets

# Definición

#un set és com una llista, però amb la diferència en què als sets els valors no es guarden seguint cap ordre

my_set = set()            #aixo crea un set
my_other_set = {}         #aixo crea un diccionari

print(type(my_set))       #inicialment ens diu que es un set
print(type(my_other_set)) #inicialment ens diu que es un diccionari

my_other_set = {"Albert", "Dalmau", 20}
print(type(my_other_set)) #cuan fiquem valors ens diu que ja es un set

print(len(my_other_set))

my_other_set.add("Molle")

print(my_other_set) #un set no es una estructura ordenada, guarda els valors amb índexs atleatoris (important)

my_other_set.add("Albert") #un set no admiteix repetits (important)

print(my_other_set)

print("Albert" in my_other_set) #podem comprovar si una dada en concret es troba a dins del set
print("Alberto" in my_other_set)

my_other_set.remove("Albert") #podem esborrar elements als sets
print(my_other_set)

my_other_set.clear() #podem esborrar tots els elements del set directament
print(len(my_other_set))

del my_other_set #esborra el set
#print(my_other_set) Error my_other_set is not defined

my_set = {"Albert", "Dalmau", 20}

my_list = list(my_set) #podem pasar un set a una llista, pero no es recomanable ja que amb els sets mai sabrem l'ordre dels valors
print(my_list)
print(my_list[0])

my_other_set = {"Java", "php", "SQL", "C#", "Python"}
my_new_set = my_set.union(my_other_set) #podem unir varios sets i convertir-los a un de nou
print(my_new_set) 

print(my_new_set.union(my_new_set).union(my_set).union({"HTML", "JavaScript"})) #al printar nomes s'han unit els valors que hem ficat perque els sets no admiteixen repetits

my_new_set.difference(my_set) # treiem el set que abans haviem unit
print(my_new_set)