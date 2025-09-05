## Operadores Aritmeticos

print(3 + 4)
print(3 - 4)
print(3 * 4)
print(3 / 4)

print(10 % 5) #això el mod igual que al Java

print(10 / 3) #ens dona un resultat amb molts decimals
print(10 // 3) #amb la // ens aproxima el resultat a un nombre enter (sense decimals)

print(2 ** 64)  #elevar

print("Hola" + "Python")  #concatenar strings

hola = "hola" + str(5) #concatenar string amb un enter, la variable sera un string

print(hola)

print(type(hola))

print("Hola " * 5)  #podem multiplicar strings per repetirles les vegades que vulgem

print(2 ** 3 + 3 - 7 / 1 // 4) #aixo dona un resultat 'float' per defecte

print("Hola "* (int(2 ** 3 + 3 - 7 / 1 // 4))) #ho pasem a 'int' per a poder multiplicar la string


## Operadores Comparativos

#retornen true o false

print(3 > 4)
print(3 < 4)
print(3 >= 4)
print(3 <= 4)

print(3 == 4)
print(3 != 4)


#Compara strings amb el codi ASCII

print("Hola" > "Mundo")
print("Hola" < "Mundo")

print("Hola" < "Bola")

print("A" < "a")        #es true perque les majuscules van "primeres" i al anar primeres es mes "petit"
print("Hola" <= "hola")  

print("aaaa" < "abaa") #es true perque la 'a' va abans que la 'b'
print("Hola" == "Hola")
print("Hola" != "Python")

print(len("aaaa") == len("abaa")) #compta la longuitud dels caracters i compara

print("adios" < "hola") #és més petit perquè la primera lletra és més 'petita', independentment de la longitud de les strings


## Operadores Logicos



print(3 > 4 and "Hola" > "Python")  #el && de java
print(6 > 4 or "Hola" > "Python")   #el || de java

"""
    false and false = false

    true and true = true

    false and true = false

    false or true = true 
    
"""
print(6 > 4 or ("Hola" > "Python" and 5 <= 10))

print(not(3 > 4)) #per negar la condició, com que era fals, ho nega i es pasa a true