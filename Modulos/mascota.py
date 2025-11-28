class Mascota:
    def __init__(self,nombre,especie,edad,raza):
        if edad <0:
            raise ValueError("Edad Erronea, debe ser mayor a 0")
        self.__nombre=nombre
        self.__raza=raza
        self.__edad=edad
        self.__especie=especie
    
    def obtener_nombre(self):
        return self.__nombre
    def obtener_raza(self):
        return self.__raza
    def obtener_edad(self):
        return self.__edad
    def obtener_especie(self):
        return self.__especie
    def set_edad(self,nueva_edad):
        if nueva_edad < "0":
            raise ValueError("Edad Erronea, debe ser mayor a 0")
        self.__edad=nueva_edad
    def __str__(self):
        return f"Mascota:{self.__nombre} - Especie :{self.__especie} - Edad:{self.__edad} - Raza:{self.__raza}"