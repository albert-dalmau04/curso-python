## Funciones de Orden Superior

def sum_one_to_value(value):
    return value + 1

def sum_five_to_value(value):
    return value + 5

#podem cridar a una funció dintre d'una altra funció
def sum_two_values_and_add_value(first_value, second_value, f_sum):
    return f_sum(first_value + second_value)

print(sum_two_values_and_add_value(5, 2, sum_one_to_value)) #cridem a la funció i la pasem com a parametre
print(sum_two_values_and_add_value(5, 2, sum_five_to_value))


## Clausuras

def sum_ten(original_value):
    
    def add(value):         #creem una funció dintre d'una funció
        return value + 10 + original_value
    
    return add             #la funció 'sum_ten' retorna la funció 'add'
    
add_clousure = sum_ten(1)    #guardem la funció com a variable
print(add_clousure(5))       #cridem a la funció guardada i li pasem el valor

print(sum_ten(6)(1))         #cridem a la funció 'sum_ten' i del resultat (que la funció 'add') li pasem el valor 1


## Funciones de Orden Superior Incorporadas

numbers = [2, 5, 10, 21]

# Map

def multiply_two(number):
    return number * 2

print(list(map(multiply_two, numbers)))     #amb el map li podem passar una funció a un tipus de llista
print(list(map(lambda number: number * 3, numbers)))

# Filter

def filter_even_numbers(number):
    return number % 2 == 0          #amb això retorna directament si es 'True' o 'False'
    
    """
    if number % 2 == 0:
        return True
    else:
        return False
    """

print(list(filter(filter_even_numbers, numbers)))   #filtra segons si la funció que li hem pasat els valors van donant 'True'
print(list(filter(lambda number: number % 2 == 0, numbers)))

# Reduce

from functools import reduce

def sum_two_values(first_value, second_value):
    return first_value + second_value

print(reduce(sum_two_values, numbers)) #ens retorna la suma total, sumant el primer i segon valor, aquest resultat pel tercer, i així successivament

