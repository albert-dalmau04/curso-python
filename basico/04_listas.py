## Listas

#son com els 'Arrays' del java, i permeten guardar diferents tipus de valors

# Definición

my_list = list()
my_other_list = []  

print(len(my_list))

my_list = [1,2,3,4,5,6,7,8,1031,2034,3035]  #afegim valors directament

print(my_list)
print(len(my_list))

my_other_list = [12, 1.78, "albert", "dalmau"]

print(type(my_other_list))

print(my_other_list[0]) #printem el primer element de la llista
print(my_other_list[1])
print(my_other_list[-1]) #printem l'ultim element de la llista
print(my_other_list[-4])

print(my_list.count(3)) #printa cuantes vegades es troba el valor indicat a la llista

count = sum(str(num).count('3') for num in my_list) #amb això podem saber quantes vegades es repeteix el '3' entre els valors de la llista

print(count)

age, height, name, surname = my_other_list #per ficar els valors de la llista a variables directament així, és necessari assignar tots els elements

variable1 = my_other_list[0] #també podem assignar a una variable els índexs de la llista

print(age)

name, surname, age, height = my_other_list[2], my_other_list[3], my_other_list[0], my_other_list[1]

print(name)
print(height)

print(my_list + my_other_list) #concatenar llistes

my_other_list.append("Stucom") #afegir elements al final de la llista
print(my_other_list)

my_other_list.insert(0, "Hola") #afegir elements al index indicat. Suma als altres valors un índex si el índex indicat ja te un valor
print(my_other_list)

print(my_other_list.index("dalmau")) #mostra la posicio del index de la llista del valor que li hem donat

my_other_list[0] = "Adeu" #substitueix el valor del index
print(my_other_list)


# eliminar l'element indicat
my_other_list.remove("Adeu") 
print(my_other_list)

my_list.remove(3) 
print(my_list)


#esborra l'element del índex indicat i el printem. (sinó li fiquem res per defecte serà el últim)
my_popped_element = my_list.pop(2) 
print(my_popped_element)

print(my_list.pop())
print(my_list)

#esborra directament l'element del index sense guardarlo o mostrar-lo
del my_list[2]
print(my_list)

my_list.pop(1)

my_new_list = my_list.copy() #copia els valors de la llista d'una altra

my_new_list.reverse() #inverteix la posició dels valors de la llista


print("Mi lista:",my_list)
print("Mi nueva lista:",my_new_list)

my_new_list.sort() #ordena els nombres de la llista de mes petit a mes gran
print("Mi nueva lista ascendente:",my_new_list)

print("es esto", my_new_list[1:3]) #printa els elements de la llista entre els índexs indicats incloent l'inicial i excloent el final

print(my_new_list[1:3+1]) #per incloure ambdós índexs, afegim un +1 al índex final

my_list.clear() #buida la llista

language = "Python"

nueva_lista = []
nueva_lista = list(language)    #fica els caracters d'una string directament a una llista

print(nueva_lista[2])           #printem el valor de la llista amb el index indicat