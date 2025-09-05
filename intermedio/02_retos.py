## Resolución de Retos

"""
    Escribe un programa que muestre por consola (con un print) los
    números de 1 a 100 (ambos incluidos y con un salto de línea entre
    cada impresión), sustituyendo los siguientes:
    - Múltiplos de 3 por la palabra "fizz".
    - Múltiplos de 5 por la palabra "buzz".
    - Múltiplos de 3 y de 5 a la vez por la palabra "fizzbuzz".
"""

def fizzbuzz():

    my_list = [i + 1 for i in range(100)]

    for i in range(len(my_list)):

        if my_list[i] % 3 == 0 and my_list[i] % 5 == 0:
            my_list[i] = "FizzBuzz"
        elif my_list[i] % 3 == 0:
            my_list[i] = "Fizz"
        elif my_list[i] % 5 == 0:
            my_list[i] = "Buzz"
        
    print(my_list)


"""
    Escribe una función que reciba dos palabras (String) y retorne
    verdadero o falso (Bool) según sean o no anagramas.
    - Un Anagrama consiste en formar una palabra reordenando TODAS las letras de otra palabra inicial.
    - NO hace falta comprobar que ambas palabras existan.
    - Dos palabras exactamente iguales no son anagrama.
"""

def isAnagram():

    string1 = input("Escribe la primera palabra: ")
    string2 = input("Escribe la segunda palabra: ")
    

    if string1.lower() == string2.lower():
        return False
    
    #amb el return compara directament i retorna True o False
    return sorted(string1.lower()) == sorted(string2.lower())   #amb el sorted retorna una llista amb els elements ordenats ascendentment

"""
    Escribe un programa que imprima los 50 primeros números de la sucesión
    de Fibonacci empezando en 0.
    - La serie Fibonacci se compone por una sucesión de números en la que el siguiente siempre es la suma de los dos anteriores.
    (0, 1, 1, 2, 3, 5, 8, 13...)
"""

def fibonacci():

    my_list = list(i for i in range(50))


    for i in range(len(my_list)):
        if i == 0 or i == 1:
            continue

        my_list[i] = my_list[i-1] + my_list[i-2]

    print(my_list)

"""
    Escribe un programa que se encargue de comprobar si un número es o no primo.
    Hecho esto, imprime los números primos entre 1 y 100.
"""

def NumerosPrimos():

    my_list = [i + 1 for i in range(100)]

    my_primes_list = []

    for i in range(len(my_list)):

        if my_list[i] != 1:

            VegadesDivisible = 0
            
            for j in range(1, my_list[i] + 1): #el rang ha de ser d'1 fins al número inclòs
                if my_list[i] % j == 0:
                    VegadesDivisible += 1
                    
        
            if VegadesDivisible<=2:
                my_primes_list.append(my_list[i])

    print("100 primeros numeros primos:")
    print(my_primes_list)

"""
    
    Crea un programa que invierta el orden de una cadena de texto
    sin usar funciones propias del lenguaje que lo hagan de forma automática.
    - Si le pasamos "Hola mundo" nos retornaría "odnum aloH"

"""

def ReverseString():

    

    texto = input("Escribe el texto a invertir: ")

    listString = []

    for i in reversed(texto):  #fem un for each invers
        listString.append(i)

    new_text = "".join(listString) #pasem la llista a una string

    print(new_text)

    """
    #MoureDev:

    texto = input("Escribe el texto a invertir: ")

    reversed_text = ""

    len_text = len(texto)

    for i in range(0, len_text): #si la paraula té 4 caràcters, el for va del 0 al 3
        reversed_text += texto[len_text - i - 1]

    print(reversed_text)
    
    """
    

fizzbuzz()
print(isAnagram())
fibonacci()
NumerosPrimos()
ReverseString()