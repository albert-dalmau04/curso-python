## Tuplas

#les tuples son com les llistes pero amb la gran diferencia que no es poden modificar els valors, pero si que es poden sumar

# Definición

my_tuple = tuple()
my_other_tuple = ()  

my_tuple = (20, 1.74, "Albert", "Dalmau", "Bravo")
my_other_tuple = (20, 21, 22, 30, 40, 50)
print(my_tuple)
print(type(my_tuple))

print(my_tuple[0])
print(my_tuple[-1])
#print(my_tuple[4]) IndexError
#print(my_tuple[-6]) IndexError

print(my_tuple.count("Albert"))
print(my_tuple.index("Albert"))
print(my_tuple.index("Bravo"))

#my_tuple[0] = 21 TypeError, no es poden modificar els valors

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)

print(my_sum_tuple[3:6]) #mostrem els valors entre els indexs indicats (incloent l'inicial i excloent el final)

my_tuple = list(my_tuple) #canviem de tupla a llista per poder modificar els valors
print(type(my_tuple))

my_tuple[4] = "Stucom"
my_tuple.insert(1, "Azul")
my_tuple = tuple(my_tuple) #pasem de llista a tupla

print(my_tuple)
print(type(my_tuple))

#del my_tuple[2] Error, no podem esborrar elements

del my_tuple #eliminem la variable
#print(my_tuple) Error, no es poden printar variables esborrades