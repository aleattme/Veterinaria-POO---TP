class Veterinarios:
    def __init__(self,nombre,especialidad,disponible=True):
        self.__nombre=nombre
        self.__disponible=disponible
        self.__especialidad=especialidad
    def obtener_nombre(self):
        return self.__nombre
    def obtener_especialidad(self):
        return self.__especialidad
    def esta_disponible(self):
        return self.__disponible
    def set_nombre(self,nuevo_nombre):
        self.__nombre=nuevo_nombre
    def set_especialidad(self,nueva_especialidad):
        self.__especialidad=nueva_especialidad
    def set_disponible (self,estado):
        self.__disponible=estado
    def __str__(self):
        return f"Veterinario:{self.__nombre} - Especialidad:{self.__especialidad} - Disponibilidad:{self.__disponible}"