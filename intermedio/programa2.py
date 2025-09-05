"""
    programa que suma els mesos que volem a una data indicada
"""

from datetime import datetime
from dateutil.relativedelta import relativedelta #pip install python-dateutil

tipuscorrecte = False
while not tipuscorrecte:

    dataString = input("Escriu una data (yyyy-mm-dd): ")

    try:
        data = datetime.strptime(dataString, "%Y-%m-%d")
        

        mesos = input("Cuants mesos vols sumar a la data: ")

        try:
           mesos = int(mesos)
           if mesos > 0:
                new_date = data + relativedelta(months=mesos)

                data = new_date.date()

                print("La nova data es:",data) 
                
                tipuscorrecte = True
        except ValueError:
            print("Error, enter no valid")
               
    except ValueError:
        print("Format de la data no valid")
