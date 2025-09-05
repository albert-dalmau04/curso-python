## Comprensión de Listas

my_original_list = [1, 2, 3, 4, 5, 6, 7] #creem una llista ficant els valors manualment
print(my_original_list)

my_range = range(5)
my_list = list(my_range) #creem una llista amb un rang de nombres directament
print(my_list)

my_list = [i + 1 for i in range(10)] #creem una altra llista amb valors del 1 al 10 amb un fori
print(my_list)

my_list = [i * 2 for i in range(10)] 
print(my_list)

my_list = [i * i for i in range(11)] #guardem les multiplicacions dels indexs per el seu nombre
print(my_list)

#així creem llistes amb 50 zeros per defecte
my_other_list = [0] * 50
my_other_list = [0 for i in range(50)]
print(my_other_list)