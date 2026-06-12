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
        self.tipo_producto = "videojuego"

        self.genero = genero
        self.plataforma = plataforma
        self.anio = anio
        self.estado = estado

    def mostrar_info(self):
        print(f"Videojuego: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")
        print(f"Plataforma: {self.plataforma}")
        print(f"Género: {self.genero}")
        print(f"Año: {self.anio}")
        print(f"\nEstado: {self.estado}")


class Consola(Producto): #PlayStation, Nintendo, Xbox, etc..
    def __init__(self, precio, nombre, stock, marca, estadoConsola):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "consola"

        self.marca = marca
        self.estadoConsola = estadoConsola

    def mostrar_info(self):
        print(f"Consola: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")
        print(f"Marca: {self.marca}")
        print(f"Estado: {self.estadoConsola}")


class Accesorio(Producto): #Los accesorios pueden ser controles, audífonos, etc..
    def __init__(self, precio, nombre, stock, tipo):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "accesorio"

        self.tipo = tipo

    def mostrar_info(self):
        print(f"Tipo: {self.tipo}")
        print(f"Nombre: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")


class Coleccionable(Producto): #Los coleccionables me refiero a figuras, llaveros o peluches, cosas así.
    def __init__(self, precio, nombre, stock, franquicia, edicion):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "coleccionable"

        self.franquicia = franquicia
        self.edicion = edicion

    def mostrar_info(self):
        print(f"Nombre: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")
        print(f"Franquicia: {self.franquicia}")  
        print(f"Edición: {self.edicion}")


def registrarVideojuego():
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    genero = input("Género (plataformas, rpg, simulación, etc...): ")
    plataforma = input("Plataforma: ")
    anio = input("Año de publicación: ")
    estado = input("estado (nuevo o usado): ")
    print("=Juego registrado exitosamente=")
    return Videojuego(precio, nombre, stock, genero, plataforma, anio, estado)

def registrarConsola():
    nombre = input("Consola (PlayStation 4, Nintendo Switch, etc...): ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    marca = input("Marca (PlayStation, Nintendo, Xbox, etc...): ")
    estadoConsola = input("Estado (nueva, refaccionada, por reparar): ")
    print("=Consola registrada exitosamente=")
    return Consola(nombre, precio, stock, marca, estadoConsola)

def registrarAccesorio():
    tipo = input("Tipo (audífonos, mando, etc...): ")
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    print("=Accesorio registrado exitosamente=")
    return tipo, nombre, stock, precio

def registrarColeccionable():
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    franquicia = input("Franquicia: ")
    edicion = input("Edición (limitada, colaboración, normal): ")
    print("=Coleccionable registrado exitosamente=")
    return nombre, precio, stock, franquicia, edicion
    

listaProductos = []
while True:

    print("===Bienvenido/a a Psyduck's===")
    print("\n 1. Registrar productos")
    print("\n 2. Listado general de productos")
    print("\n 3. Mostrar productos usados en descuento")
    print("\n 4. Salir del programa")

    opcion = input("Seleccione una opción (del 1 al 4): ")



    if opcion == "1":
        print("\n==Tipo de productos a registrar==")
        print("\n 1. Videojuego")
        print("\n 2. Consola")
        print("\n 3. Accesorio")
        print("\n 4. Coleccionable")
        tipoProducto = input("Seleccione una opción (del 1 al 4): ")
        if tipoProducto == "1":
            nuevoJuego = registrarVideojuego()
            listaProductos.append(nuevoJuego)

        if tipoProducto == "2":
            nuevaConsola = registrarConsola()
            listaProductos.append(nuevaConsola)

        if tipoProducto == "3":
            nuevoAccesorio = registrarAccesorio()
            listaProductos.append(nuevoAccesorio)
        if tipoProducto == "4":
            pass


    if opcion == "2":
        print("\n==Tipo de productos a listar==")
        print("\n 1. Videojuego")
        print("\n 2. Consola")
        print("\n 3. Accesorio")
        print("\n 4. Coleccionable")
        tipoListado = input("Seleccione una opción (del 1 al 4): ")
        
        if tipoListado == "1":
            print("\n==Listado de videojuegos==")
            for producto in listaProductos:
                if producto.tipo_producto == "videojuego":
                    producto.mostrar_info()
        if tipoListado == "2":
            print("\n==Listado de consolas")
            for producto in listaProductos:
                if producto.tipo_producto == "consola":
                    producto.mostrar_info()



