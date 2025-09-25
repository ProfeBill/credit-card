import sys
sys.path.append("src")

from model import cuota 

try:
    # Leer entradas
    compra = float( input("Ingrese el valor de la compra: ") )
    plazo = int( input("Ingrese el numero de cuotas: ") )
    tasa = float( input("Ingrese la tasa de interes mensual: ") ) 

    # Realizar el Proceso
    cuota_calculada = cuota.calcular_cuota( compra,tasa/100,plazo )
    # Mostrar salidas
    print( cuota_calculada )

except ValueError as error_valores:
    print("Los datos ingresados no son válidos: " + str(error_valores) )
except Exception as e :
    print("No se puede calcular la cuota: " +  str(e) )


