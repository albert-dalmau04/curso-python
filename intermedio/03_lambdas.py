## Lambdas

#les lambdas son petites funcions anonimes que podem guardar en una variable

sum_two_values = lambda first_value, second_value: first_value + second_value
print(sum_two_values(2, 4))

multiply_values = lambda first_value, second_value: first_value * second_value
print(multiply_values(2, 4))

#podem ficar una lambda dintre d'una funció
def sum_value_to_values(value):
    return lambda first_value, second_value: first_value + second_value + value

print(sum_value_to_values(5)(2, 4)) #el primer parentesis es el correspont al valor de la funció, i els altres dos als valors de la lambda