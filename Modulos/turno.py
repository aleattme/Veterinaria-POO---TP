from Modulos.cliente import Registroclientes
from Modulos.mascota import Mascota
from Modulos.veterinario import Veterinarios

class Turnos :
    def __init__(self,cliente,mascota,veterinario,fecha,hora):
        self.__cliente=cliente
        self.__mascota=mascota
        self.__veterinario=veterinario
        self.__fecha=fecha
        self.__hora=hora
        self.__estado="Pendiente"
    
    def obtener_cliente_t (self):
        return self.__cliente
    def obtener_mascota_t (self):
        return self.__mascota
    def obtener_veterinario_t (self):
        return self.__veterinario
    def obtener_fecha_t (self):
        return self.__fecha
    def obtener_hora_t (self):
        return self.__hora
    def obtener_estado(self):
        return self.__estado
    
    def set_fecha(self,nueva_fecha):
        self.__fecha=nueva_fecha
    def set_hora(self,nueva_hora):
        self.__hora=nueva_hora
    def set_estado(self,nuevo_estado):
        self.__estado=nuevo_estado
    
    def __str__(self):
        return f"- Fecha:{self.__fecha} - Hora:{self.__hora} - Cliente:{self.__cliente.obtener_nombre()} - Mascota:{self.__mascota.obtener_nombre()} - Veterinario:{self.__veterinario.obtener_nombre()}- Estado:{self.__estado} "
    