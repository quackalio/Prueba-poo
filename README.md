**#Sistema de catálogo de tienda de videojuegos**

Integrantes: Alessandro Scott y Cristo rey 
Asignatura: Programación Orientada a Objetos
Profesor: Brandon Baxter
Curso: 4°E
Fecha: 12/06/2026


- Este es un sistema organizador de los productos de una tienda de videojuegos que permite modificar los precios, categorizar y listar los productos. Está diridigo a administradores de las bases de datos de una tienda de videojuegos y también para usuarios comunes (clientes) que quieran buscar las listas de productos con sus detalles por categorías. Fue diseñado para registrar productos por categorías (Videojuegos, Consolas, Accesorios y Coleccionables), permite filtrarlos por categorías y listar todos los juegos retro (antes de los 2000).


Encapsulamiento: Los atributos de la clase padre abstracta (nombre, precio, stock) los hice privados ya que consideré que eran los principales
Herencia: La clase padre Producto hereda Videojuego, Consola, Accesorio y Coleccionable
Abstracción: La clase padre Producto es abstracta
Polimorfismo: La clase padre Producto tiene el método mostrar_info que es utilizado por todas las clases hijas pero con funcionalidades distintas ya que cada tipo de producto muestra la información base del producto (nombre, precio, stock) y además la información específica de ese tipo de producto.

Criterios de aceptación:
1. El usuario debe poder registrar productos
2. El usuario debe poder consultar el listado de productos por su categoría
3. El usuario debe poder modificar los precios de un producto en específico
4. El usuario debe poder listar los juegos que sean únicamente de antes de los 2000 (juegos retro)
5. El usuario debe poder finalizar el sistema mediante una opción del menú
6. El sistema debe indicar siempre que un producto sea registrado exitosamente


Apoyos externos: Consulté en internet algunas cosas que no sabía como hacer, por ejemplo, el startswith en el método de es_retro de la clase videojuego.
Reutilicé código de la última guía de poo en la que también había que crear un mini-sistema escolar. Especialmente el método de mostrar_info. También me guíe de las guías  con ejemplos  y ejercicios de poo para recordar bien como encapsular atributos correctamente y crear un método abstracto. Busqué en algunos ejercicios pasados como hacer menús interactivos y consulté en internet como hacer una "Etiqueta para las clases" y poder buscarlas en el menú de manera categorizada.
