# paso 0 : Crear mi propia clase de Excepción
class ErrorValorCompra( Exception ):
    """ Error cuando el valor de la compra es menor o igual a cero """
    def __init__(self ):
        super().__init__( "El valor de la compra debe ser mayor que cero"  )

class ErrorPlazo( Exception ):
    """ Error cuando el numero de cuotas es menor que 1 """
    def __init__(self, plazo ):
        """
        plazo : Numero de cuotas a las que se difiere la cuota
        """
        super().__init__( f"El numero de cuotas debe ser mayor que cero y menor que 60. Usted ingresó : {plazo}" )

def validar_valor_compra( compra : float ):
    if compra <= 0 :
       # Paso 4: Cuando se cumpla la condicion de error, disparar la excepcion
       raise ErrorValorCompra( )

def validar_plazo(plazo):
    if plazo <= 0 or plazo > 60  :
        raise ErrorPlazo( plazo )
    
def calcular_cuota( compra,tasa,plazo ):
    """ Calcula el valor a pagar de la cuota en una compra """
    validar_valor_compra( compra )

    validar_plazo(plazo)

    if tasa > 0 :
        return  (compra * tasa) / (1 - (1 + tasa) ** (-plazo))
    else:
        return compra / plazo
