import sys
sys.path.append("src")

import unittest
from model import cuota

class PruebasTarjeta( unittest.TestCase ):

    def test_normal_1( self ):
        # Entradas
        compra = 200_000
        tasa = 0.031
        plazo = 36

        # Probar Proceso
        cuota_calculada = cuota.calcular_cuota( compra, tasa, plazo )

        # Verificar Salidas
        cuota_esperada = 9298

        self.assertAlmostEqual( cuota_calculada, cuota_esperada, 0 )


    def test_extraordiario_3( self ):
        # Entradas
        compra = 480_000
        tasa = 0
        plazo = 48

        # Proceso de Prueba
        cuota_calculada = cuota.calcular_cuota( compra,tasa,plazo )   

        # Verifque la Salida
        cuota_esperada = 10000
        
        self.assertAlmostEqual( cuota_calculada, cuota_esperada, 2 )

    def test_error_compra( self ):
        # Entradas
        compra = 0
        tasa = 2.4 / 100
        plazo = 60

        # Proceso
        # paso 1: Crear un bloque with, llamando a self.assertRaises
        with self.assertRaises( cuota.ErrorValorCompra ) :
            # Paso 2: LLamar a mi funcionalidad
            cuota.calcular_cuota( compra,tasa,plazo ) 

    def test_error_cuotas( self ):
        compra = 80_000
        tasa = 2.4 / 100
        plazo = 0

        with self.assertRaises( cuota.ErrorPlazo ):
            cuota.calcular_cuota( compra, tasa, plazo)


        # Verificar Salidas






# Bloque Principal
if __name__ == '__main__' :
    unittest.main()