## Manejo de Ficheros

import os

# .txt file

#obrim el fitxer amb mode de Lectura i Escriptura. Si existeix, el sobreescriu i si no existeix, el crea. Amb format UTF-8

txt_file = open("intermedio/my_file.txt", "w+", encoding="utf-8")

txt_file.write("Mi nombre es Albert\nMi apellido es Dalmau\ntengo 21 años\ny mi lenguaje preferido es Python")

#posiciona el cursor a l'inici del fitxer
txt_file.seek(0)

#si es fa un read() o readlines() després d'un altre, aquest començarà a llegir des d'on s'ha acabat el primer

print(txt_file.read())          #llegeix tot el fitxer

txt_file.seek(0)
print(txt_file.read(10))        #llegeix els 10 primers caracters

print(txt_file.readline())      #llegeix la resta de la linea actual
print(txt_file.readline())      #llegeix la linea següent

#llegim les linies restants del fitxer
for line in txt_file.readlines():
    print(line)


txt_file.write("\nAunque tambien me gusta Java")   #escribim una nova linia al text
txt_file.seek(0)
print(txt_file.readlines()[-1]) #llegim la ultima linea del fitxer

txt_file.close()    #cuan hem acabat d'operar amb un fitxer, el tanquem

#amb aquest metode obrim un fitxer per afegir una linea i despres el tanquem automaticament
with open("intermedio/my_file.txt", "a") as my_other_file:
    my_other_file.write("\nY php")

#os.remove("intermedio/my_file.txt")     #esborrem el fitxer


# .json file

import json

json_file = open("intermedio/my_file.json", "w+")

json_test = {
    "name": "Albert", 
    "surname":"Dalmau", 
    "age":21, 
    "languages":["Python","Java","SQL"],
    "webiste":"https://albertdalmau.tech"
}

#li passem el diccionari (json_test) al fitxer (json_file) perquè el pugui escriure (amb 2 espais)
json.dump(json_test, json_file, indent=2)

json_file.close()

#printem les lines del fitxer
with open("intermedio/my_file.json") as my_other_file:
    for line in my_other_file.readlines():
        print(line)

json_dict = json.load(open("intermedio/my_file.json"))  #pasem el contingut d'un .json a una variable de tipus diccionari

print(json_dict)
print(type(json_dict))
print(json_dict["name"])


# .csv file

import csv

csv_file = open("intermedio/my_file.csv", "w+", newline='') #obrim el fitxer, sense salts de linea entremix

csv_writer = csv.writer(csv_file)   #inicialitzem la escritura del .csv

#escribim files al fitxer
csv_writer.writerow(["name", "surname", "age", "language", "website"])      
csv_writer.writerow(["Albert", "Dalmau", 21, "Python", "albertdalmau.tech"])
csv_writer.writerow(["Roswell", "", 2, "COBOL", ""])

csv_file.close()

with open("intermedio/my_file.csv") as my_other_file:
    for line in my_other_file.readlines():
        print(line)


# .xlsx file

import xlrd    #pip install xlrd

# .xml file

import xml