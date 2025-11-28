class Productos :
    def __init__(self,nombre,precio,categoria):
        if precio <= 0 :
            raise ValueError("Precio Invalido")
        self.__nombre=nombre
        self.__precio=precio
        self.__categoria=categoria
        
    def obtener_nombre(self):
        return self.__nombre
    def obtener_precio(self):
        return self.__precio
    def obtener_categoria(self):
        return self.__categoria
    def set_precio(self,nuevo_precio):
        if nuevo_precio <= "0" :
            raise ValueError("Precio Invalido")
        self.__precio=nuevo_precio
    def __str__(self):
        return f"Producto:{self.__nombre} - Precio :${self.__precio} - Categoria:{self.__categoria}"