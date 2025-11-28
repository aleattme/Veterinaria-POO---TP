from Modulos.mascota import Mascota 
class Registroclientes:
    def __init__(self,nombre,telefono,direccion):
        self.__nombre=nombre
        self.__telefono=telefono
        self.__direccion=direccion
        self.__mascotas=[]

    def obtener_nombre(self):
        return self.__nombre
    def obtener_telefono(self):
        return self.__telefono
    def obtener_direccion(self):
        return self.__direccion
    def obtener_mascotas(self):
        return self.__mascotas
    def set_nombre(self,nuevo_nombre):
        self.__nombre=nuevo_nombre
    def set_telefono(self,nuevo_telefono):
        self.__telefono=nuevo_telefono
    def set_direccion(self,nuevo_direccion):
        self.__direccion=nuevo_direccion
    def agregar_mascota(self,mascota):
        self.__mascotas.append(mascota)
    def __str__(self):
        return f"cliente: {self.__nombre} - telefono: {self.__telefono} - direccion: {self.__direccion}"