## Modulos

import my_module                              #aixi importem una classe, les classes que començin per un numero no les podem importar
    
my_module.sum_of_three_values(1,2,3)

my_module.printValue("Hola Python!")


from my_module import sum_of_three_values, printValue      #així podem importar només mètodes específics d'una classe

suma = sum_of_three_values(8,12,20)

printValue(suma)

import math

print(math.pi)     #retorna el numero pi

print(math.pow(2,8))   #retorna 2 elevat a 8

from math import pi as PI_VALUE      

print(PI_VALUE)