#Sistema de tienda de videojuegos
from abc import ABC, abstractmethod #librería para utilizar abstracción xd

class Producto(ABC):

    def __init__(self, precio, nombre, stock):
        self._precio = precio
        self._nombre = nombre
        self._stock = stock
        #Consideré que bastaba con encapsular los atributos de la clase padre abstracta ya que son los principales

    def get_precio(self):
        return self._precio
    
    def get_nombre(self):
        return self._nombre
    
    def get_stock(self):
        return self._stock
    #Métodos getters para obtener los atributos privados (precio, nombre, stock) cuando necesite
    @abstractmethod 
    def mostrar_info(self):
        pass
    
    
class Videojuego(Producto): #Cualquier videojuego de cualquier plataforma (Asumiendo que es en físico okei)
    def __init__(self, precio, nombre, stock, genero, plataforma, anio, estado):
        super().__init__(precio, nombre, stock)
        self.genero = genero
        self.plataforma = plataforma
        self.anio = anio
        self.estado = estado


class Consola(Producto): #PlayStation, Nintendo, Xbox, etc..
    def __init__(self, precio, nombre, stock, marca, estadoConsola):
        super().__init__(precio, nombre, stock)

        self.marca = marca
        self.estadoConsola = estadoConsola


class Accesorio(Producto): #Los accesorios pueden ser controles, audífonos, etc..
    def __init__(self, precio, nombre, stock, tipo):
        super().__init__(precio, nombre, stock)

        self.tipo = tipo

class Coleccionable(Producto): #Los coleccionables me refiero a figuras, llaveros o peluches, cosas así.
    def __init__(self, precio, nombre, stock, franquicia):
        super().__init__(precio, nombre, stock)

        self.franquicia = franquicia



def registrarVideojuego():
    precio = input("Precio del juego: ")
    nombre = input("Nombre del juego: ")
    stock = input("Stock del juego: ")
    genero = input("Género del juego (plataformas, rpg, simulación, etc...): ")
    plataforma = input("Plataforma del juego (pc, consola, celular): ")
    anio = input("Año de publicación del juego: ")
    estado = input("estado del juego (nuevo o usado): ")


while True:

    print("===Bienvenido/a a Psyduck's===")
    print("\n 1. Registrar productos")
    print("\n 2. Listado general de productos")
    print("\n 3. Mostrar productos usados en descuento")
    print("\n 4. Salir del programa")

    opcion = input("Seleccione una opción (del 1 al 4): ")
    registrarjuego = registrarVideojuego()


    if opcion == "1":
        print("\n==Tipo de productos a registrar==")
        print("\n 1. Videojuego")
        print("\n 2. Consola")
        print("\n 3. Accesorio")
        print("\n 4. Coleccionable")
        tipoProducto = input("Seleccione una opción (del 1 al 4): ")
    if tipoProducto == "1":
        registrarjuego

