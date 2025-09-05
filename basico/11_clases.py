## Clases

#aixi podem crear una classe buida
class MyEmptyPerson:
    pass                


print(MyEmptyPerson)

class Person:
    def __init__(self, name, surname): #aixi creem un constructor per a la clase, aquest es el constructor per defecte

        self.Nombre = name             #aixi creem una variable privada
        self.Apellido = surname
        self.__name = name               

    def get_name (self):               #getter del Java
        return self.__name
    
    def set_name (self, name):         #setter del Java
        self.__name = name

my_person = Person("Albert", "Dalmau")

print(f"Este es mi nombre: {my_person.Nombre} y este es mi apellido: {my_person.Apellido}")  #printem les variables privades perquè ja les hem definit en crear la classe             

my_new_name = input("Escribe tu nuevo nombre: ")
my_person.set_name(my_new_name)                     #modifiquem el valor de la variable privada amb el setter

print("Tu nuevo nombre es:", my_person.get_name())     #agafem el valor de la variable privada amb el getter

class SecondPerson:

    def __init__(self, name, surname, alias = "Sin Alias"):  
        self.full_name = f"{name} {surname} ({alias})"              #formatejem per a que sigui una variable tipus string

    def walk(self):
        print(f"{self.full_name} Esta caminando")                   #cridem a la variable directament perque esta creada amb el constructor inicial


my_second_person = SecondPerson("Marc", "Dalmau")                #iniciem la clase amb aquesta variable i li pasem aquests dos valors
print("Tu nombre completo es:",my_second_person.full_name)       #cridem a un element de la clase

my_second_person.walk()                                          #cridem a un metode de la clase

my_other_person = SecondPerson("Albert", "Dalmau", "albert-dalmau04")
print(my_other_person.full_name)
my_other_person.walk()

my_other_person.full_name = "Brais Moure MoureDev"                  #podem canviar tota la string directament si volem
my_other_person.walk()

class ThirdPerson:
    def __init__(self, name, surname, alias = "Sin Alias"):
        self.name = name
        self.surname = surname
        self.alias = alias
        

    def FullNameString (self):
        self.full_name = f"{self.name} {self.surname} {self.alias}"
        return self.full_name
    
    def walk(self):
        return (f"{self.FullNameString()} esta caminando")            #cridem al metode per que ens retorni la variable
    
    def printFullName (self):
        print(f"Tu Nombre completo es: {self.name} {self.surname} Alias: {self.alias}")


           

name = input("Escribe tu nombre: ")                      
surname = input("Escribe tu apellido: ")

my_third_person = ThirdPerson(name, surname)     

alias = input("Escribe aqui tu alias nuevo: ")
my_third_person.alias = alias   #podem cambiar la variable del constructor directament si volem
my_third_person.printFullName()

print(my_third_person.walk())