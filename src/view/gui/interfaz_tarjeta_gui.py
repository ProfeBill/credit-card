from kivy.app import App

from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup

import sys
sys.path.append("src")
from model import cuota 

class CalculadoraCuota( App ):

    def build( self ):
        contenedor = GridLayout( cols=2, padding=20, spacing=30 )

        etiqueta_valor = Label(text="Valor Compra", font_size=15)
        contenedor.add_widget( etiqueta_valor )

        self.valor_compra = TextInput()
        contenedor.add_widget( self.valor_compra )

        etiqueta_cuotas = Label(text="Número Cuotas")
        contenedor.add_widget(etiqueta_cuotas)

        self.numero_cuotas = TextInput()
        contenedor.add_widget( self.numero_cuotas )

        etiqueta_tasa = Label(text="Tasa mensual")
        contenedor.add_widget( etiqueta_tasa )

        self.tasa_mensual = TextInput()
        contenedor.add_widget( self.tasa_mensual )

        boton_calcular = Button( text="Calcular cuota")
        boton_calcular.bind( on_press = self.calcular_cuota )
        contenedor.add_widget(boton_calcular)

        self.resultado = Label(text="Cuota calculada: ")
        contenedor.add_widget( self.resultado )

        return contenedor
    
    def calcular_cuota( self, sender  ):
        try:
            compra = float(self.valor_compra.text)
            tasa = float( self.tasa_mensual.text) / 100
            plazo = int( self.numero_cuotas.text )

            cuota_calculada = cuota.calcular_cuota( compra, tasa, plazo )
            self.resultado.text = f"La cuota es : {cuota_calculada}" 
        except Exception as e :
            self.resultado.text = "No se puede calcular la cuota: " + str(e) 
            self.mostrar_error( e )



    def mostrar_error( self, err ):
        """ 
        Abre una ventana emergente, con un texto y un botón para cerrar 
        Parámetros: 
        err: Mensaje de error que queremos mostrar en la ventana        
        """

        # contenido es el contenedor donde vamos a agregar los widgets de la ventana
        contenido = GridLayout(cols=1)
        # Creamos el Label que contiene el mensaje de error
        contenido.add_widget( Label(text= str(err) ) )
        # Creamos el botón para cerrar la ventana
        cerrar = Button(text="Cerrar" )
        contenido.add_widget( cerrar )
        # Creamos la ventana emergente con el widget Popup de Kivy
        popup = Popup(title="Error",content=contenido)
        # Conectamos el evento del botón con el método dismiss que cierra el popup
        cerrar.bind( on_press=popup.dismiss)
        # Mostramos la ventana emergente
        popup.open()


if __name__ == "__main__":
    app = CalculadoraCuota()        
    app.run()

