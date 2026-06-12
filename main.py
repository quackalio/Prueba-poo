#Sistema de catálogo de tienda de videojuegos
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
    #Getters para obtener los atributos privados (precio, nombre, stock) cuando necesite
    def set_precio(self, nuevo_precio):
        self._precio = nuevo_precio
    #Setter para modificar el precio de los productos

    @abstractmethod 
    def mostrar_info(self):
        pass
    #Método abstracto de mostrar información de los productos que será utilizado en todas las clases (polimorfismo)
 
class Videojuego(Producto): #Cualquier videojuego de cualquier consola (Asumiendo que es en físico okei)
    def __init__(self, precio, nombre, stock, genero, plataforma, anio, estado):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "videojuego"  #Etiqueta que permite buscar los productos que sean videojuegos en el menú

        self.genero = genero
        self.plataforma = plataforma
        self.anio = anio
        self.estado = estado #Con el estado me refiero a si el cartucho está nuevo o usado

    def mostrar_info(self):
        print(f"Videojuego: {self.get_nombre()}") #con el self.get_nombre obtengo el atributo nombre que es privado
        print(f"Precio: {self.get_precio()}") #lo mismo que arriba
        print(f"Stock: {self.get_stock()}") #lo mismo que arriba
        print(f"Plataforma: {self.plataforma}")
        print(f"Género: {self.genero}")
        print(f"Año: {self.anio}")
        print(f"Estado: {self.estado}\n")

    def es_retro(self): #Método para verificar si un juego es retro o no

        if self.anio.startswith("19"): #esto valida si el atributo anio de la clase videojuego empieza por (startswith) 19,
                                        #si es así devuelve True, y sino, devuelve False. 19 es de 1900, si es de antes de los 2000 es retro.
            return True                 
        else:
            return False

class Consola(Producto): #PlayStation, Nintendo, Xbox, etc..
    def __init__(self, precio, nombre, stock, marca, estadoConsola):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "consola" #Etiqueta que permite buscar los productos que sean consolas en el menú

        self.marca = marca #Nintendo, PlayStation, Xbox, etc...
        self.estadoConsola = estadoConsola #Si la consola es nueva o refaccionada

    def mostrar_info(self):
        print(f"Consola: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")
        print(f"Marca: {self.marca}")
        print(f"Estado: {self.estadoConsola}\n")

class Accesorio(Producto): #Los accesorios pueden ser controles, audífonos, etc..
    def __init__(self, precio, nombre, stock, tipo):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "accesorio" #Etiqueta que permite buscar los productos que sean consolas en el menú

        self.tipo = tipo

    def mostrar_info(self):
        print(f"Tipo: {self.tipo}")
        print(f"Nombre: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}\n")

class Coleccionable(Producto): #Los coleccionables me refiero a figuras, llaveros o peluches, cosas así.
    def __init__(self, precio, nombre, stock, franquicia, edicion):
        super().__init__(precio, nombre, stock)
        self.tipo_producto = "coleccionable" #Etiqueta que permite buscar los productos que sean Coleccionables en el menú


        self.franquicia = franquicia
        self.edicion = edicion

    def mostrar_info(self):
        print(f"Nombre: {self.get_nombre()}")
        print(f"Precio: {self.get_precio()}")
        print(f"Stock: {self.get_stock()}")
        print(f"Franquicia: {self.franquicia}")  
        print(f"Edición: {self.edicion}\n")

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

#Todos los métodos de registrar (videojuegos, consolas, accesorios, coleccionables) funcionan pidiendo una variable con input que luego retorna a su respectivo atributo y clase

def registrarConsola():
    nombre = input("Consola (PlayStation 4, Nintendo Switch, etc...): ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    marca = input("Marca (PlayStation, Nintendo, Xbox, etc...): ")
    estadoConsola = input("Estado (nueva, refaccionada, por reparar): ")
    print("=Consola registrada exitosamente=")
    return Consola(precio, nombre, stock, marca, estadoConsola)

def registrarAccesorio():
    tipo = input("Tipo (audífonos, mando, etc...): ")
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    print("=Accesorio registrado exitosamente=")
    return Accesorio(precio, nombre, stock, tipo)

def registrarColeccionable():
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    franquicia = input("Franquicia: ")
    edicion = input("Edición (limitada, colaboración, normal): ")
    print("=Coleccionable registrado exitosamente=")
    return Coleccionable(precio, nombre, stock, franquicia, edicion)

def modificarPrecioProducto(): #Método para modificar el precio de cualquier producto
    nombre_buscar = input("Nombre del producto a modificar: ") #Buscar el producto a modificarle el precio
    encontrado = False #Variable en False por si no se encuentra ningún producto
    
    for producto in listaProductos: 
        if producto.get_nombre().lower() == nombre_buscar.lower(): #Vuelve a obtener el atributo nombre y lo compara con el nombre ingresado por el usuario (todo se transforma a minúsculas por el .lower)
            nuevo_precio = input("Ingrese el nuevo precio: ") #Se asigna un precio al atributo nuevo_precio
            
            producto.set_precio(nuevo_precio) #se elimina el anterior precio y se asigna el nuevo
            
            print(f"= Precio de {producto.get_nombre()} actualizado a {nuevo_precio} =")
            encontrado = True #transforma la variable en true para que no se cumpla la otra condicional de abajo
            break
            
    if not encontrado: #Si encontrado se mantiene en False
        print("Producto no encontrado.") 
    

listaProductos = [] #Lista donde se guardan toodos los productos de la tienda
while True: #Menú de la tienda, se ejecuta hasta que el usuario presione la tecla 5 y se detenga el programa mediante un break.

    print("===Bienvenido/a a Psyduck's===")
    print("1. Registrar productos")
    print("2. Listado general de productos")
    print("3. Mostrar catálogo de juegos retro")
    print("4. Modificar precio de un producto")
    print("5. Salir del programa")

    opcion = input("Seleccione una opción (del 1 al 5): ")


#Submenú de la opción 1, permite indicar si el producto a registrar será un juego, consola, accesorio o coleccionable
    if opcion == "1":
        print("==Tipo de productos a registrar==")
        print("1. Videojuego")
        print("2. Consola")
        print("3. Accesorio")
        print("4. Coleccionable")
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
            nuevoColeccionable = registrarColeccionable()
            listaProductos.append(nuevoColeccionable)
#Submenú de la opción 2, permite mostrar listados generales de cualquier tipo de producto dependiendo de la opción que elija el usuario
    if opcion == "2":
        print("==Tipo de productos a listar==")
        print("1. Videojuego")
        print("2. Consola")
        print("3. Accesorio")
        print("4. Coleccionable")
        tipoListado = input("Seleccione una opción (del 1 al 4): ")
        
        if tipoListado == "1":
            print("\n==Listado de videojuegos==")
            for producto in listaProductos:
                if producto.tipo_producto == "videojuego": #Busca mediante un bucle for por la variable tipo_producto que sea igual a videojuego, lo mismo aplica para las respectivas clases de abajo
                    producto.mostrar_info() #Muestra toda la información de todos los juegos registrados, lo mismo aplica abajo para las otras clases
        if tipoListado == "2":
            print("\n==Listado de consolas")
            for producto in listaProductos:
                if producto.tipo_producto == "consola":
                    producto.mostrar_info()
        if tipoListado == "3":
            print("\n==Listado de Accesorios")
            for producto in listaProductos:
                if producto.tipo_producto == "accesorio":
                    producto.mostrar_info()
        if tipoListado == "4":
            print("\n=Listado de Coleccionables==")
            for producto in listaProductos:
                if producto.tipo_producto == "coleccionable":
                    producto.mostrar_info()

    if opcion == "3": 
        print("\n=Catálogo de juegos retro=")
        hay_retro = False 
        for producto in listaProductos:
            if producto.tipo_producto == "videojuego": #Busca específicamente a los productos que tenga una variable definida como videojuego (o sea la clase Videojuego)
                if producto.es_retro():  #si se cumple la validación del método es_retro de la clase videojuego, mostrará la información de los juegos correspondientes (que sean retro)
                    producto.mostrar_info()
                    hay_retro = True 
    
        if not hay_retro:
            print("No hay juegos retro en el catálogo") 

    if opcion == "4":
        modificarPrecios = modificarPrecioProducto() ##llamada al método para modificar precios de los productos

    if opcion == "5":
        print("=Tienda Psyduck's cerrada=")
        break #Cerrar el código del programa si el usuario elige 5
        



