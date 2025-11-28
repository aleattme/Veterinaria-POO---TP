from Modulos.producto import Productos
from Modulos.cliente  import Registroclientes
from datetime import datetime

class Ventas :
    def __init__(self,cliente:Registroclientes,producto:Productos,cantidad:int):
        self.__cliente= cliente
        self.__producto=producto
        self.__cantidad=cantidad
        self.__total=producto.obtener_precio() * cantidad
        self.__fecha=datetime.now().strftime("%d/%m/%Y %H:%M")
    
    def obtener_cliente_v (self):
        return self.__cliente
    
    def obtener_producto_v (self):
        return self.__producto
    
    def obtener_cantidad_v (self):
        return self.__cantidad
    
    def obtener_total_v (self):
        return self.__total
    
    def obtener_fecha_v (self):
        return self.__fecha
    
    def __str__(self):
        return (f"Venta - Cliente: {self.__cliente.obtener_nombre()} | "
                f"Producto: {self.__producto.obtener_nombre()} | "
                f"Cantidad: {self.__cantidad} | "
                f"Total: ${self.__total} | "
                f"Fecha: {self.__fecha}")
        