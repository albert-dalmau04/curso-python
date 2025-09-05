## Fechas

from datetime import datetime #importem només l'objecte datetime del modul datetime

now = datetime.now() #creem una variable i la inicialitzem amb el metode now

def print_date(date):
    
    print("Año:",date.year)
    print("Mes:",date.month)
    print("Día:",date.day)
    print("Hora:",date.hour)
    print("Minuto:",date.minute)
    print("Segundo:",date.second)
    print("Timestamp:",date.timestamp())

print_date(now)

date = now.date() #obtenim la data del datetime del dia d'avui
print(date)

timestamp = now.timestamp() #obtenim el timestamp del datetime (format UNIX)
print(timestamp)

year_2026 = datetime(2026, 1, 1)
print_date(year_2026)

from datetime import time

my_time = time(22, 23, 46) #obtenim una hora

print(my_time.hour)
print(my_time.minute)
print(my_time.second)

print(my_time)

current_time = now.time().replace(microsecond=0) #obtenim l'hora actual (sense microsegons)
print(current_time)

from datetime import date

current_date = date.today() #obtenim la data del dia d'avui

print(current_date)

my_date = date(2038, 1, 19)

print(my_date.day)
print(my_date.month)
print(my_date.year)


#operaciones con fechas

current_date = date(current_date.year+1, current_date.month+2, current_date.day+3) #sumem valors a la data d'avui, només podrem sumar valors que estiguin a dins dels rangs corresponents
print(current_date)

diferencia = year_2026.date() - now.date()  #podem saber cuan temps hi ha entre dues dates
print("diferencia:",diferencia)


#diferencia = my_time - current_time  'TypeError' No podem restar directament les hores, per fer-ho, les haurem de pasar a datetime


my_time = datetime.combine(datetime.today(), my_time)   #combinem les hores al dia d'avui per aixi poder restarles
current_time = datetime.combine(datetime.today(), current_time)

diferencia = my_time - current_time
print(diferencia)


from datetime import timedelta

#els timedelta son espais de temps definits, que utilitzem per fer operacions

start_timedelta = timedelta(200, 10, 100, weeks=4)  #fiquem 'weeks=' perque no seguim el patró inicial del constructor
end_timedelta = timedelta(300, 100, milliseconds=2000, weeks=10)

print(end_timedelta - start_timedelta)
print(end_timedelta + start_timedelta)

day_timedelta = timedelta(1)    
print(now.date() + day_timedelta)   #sumem dies concrets a una data