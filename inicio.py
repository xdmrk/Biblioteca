<<<<<<< HEAD
import mysql.connector

# Conecta el codigo con MySQL
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="minibiblioteca"
    )
=======
# Lista de diccionarios
libros = [
    {
        'titulo': "La casa de los espíritus",
        'autor': "Isabel Allende",
        'fecha_publicacion': "1982",
        'isbn': "00031",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Crónica de una muerte anunciada",
        'autor': "Gabriel García Márquez",
        'fecha_publicacion': "1981",
        'isbn': "00032",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El túnel",
        'autor': "Ernesto Sabato",
        'fecha_publicacion': "1948",
        'isbn': "00033",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Cien años de soledad",
        'autor': "Gabriel García Márquez",
        'fecha_publicacion': "1967",
        'isbn': "00001",
        'estado': 'Prestado',
        'socio_prestado': '7'
    },
    {
        'titulo': "1984",
        'autor': "George Orwell",
        'fecha_publicacion': "1949",
        'isbn': "00002",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Don Quijote de la Mancha",
        'autor': "Miguel de Cervantes",
        'fecha_publicacion': "1605",
        'isbn': "00003",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Orgullo y prejuicio",
        'autor': "Jane Austen",
        'fecha_publicacion': "1813",
        'isbn': "00004",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Crimen y castigo",
        'autor': "Fiódor Dostoievski",
        'fecha_publicacion': "1866",
        'isbn': "00005",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El gran Gatsby",
        'autor': "F. Scott Fitzgerald",
        'fecha_publicacion': "1925",
        'isbn': "00006",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "En busca del tiempo perdido",
        'autor': "Marcel Proust",
        'fecha_publicacion': "1913",
        'isbn': "00007",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Ulises",
        'autor': "James Joyce",
        'fecha_publicacion': "1922",
        'isbn': "00008",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Madame Bovary",
        'autor': "Gustave Flaubert",
        'fecha_publicacion': "1857",
        'isbn': "00009",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El proceso",
        'autor': "Franz Kafka",
        'fecha_publicacion': "1925",
        'isbn': "00010",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Lolita",
        'autor': "Vladimir Nabokov",
        'fecha_publicacion': "1955",
        'isbn': "00011",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Los hermanos Karamazov",
        'autor': "Fiódor Dostoievski",
        'fecha_publicacion': "1880",
        'isbn': "00012",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Guerra y paz",
        'autor': "León Tolstói",
        'fecha_publicacion': "1869",
        'isbn': "00013",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El retrato de Dorian Gray",
        'autor': "Oscar Wilde",
        'fecha_publicacion': "1890",
        'isbn': "00014",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Ana Karenina",
        'autor': "León Tolstói",
        'fecha_publicacion': "1877",
        'isbn': "00015",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El viejo y el mar",
        'autor': "Ernest Hemingway",
        'fecha_publicacion': "1952",
        'isbn': "00016",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Fahrenheit 451",
        'autor': "Ray Bradbury",
        'fecha_publicacion': "1953",
        'isbn': "00017",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Matar a un ruiseñor",
        'autor': "Harper Lee",
        'fecha_publicacion': "1960",
        'isbn': "00018",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El señor de los anillos",
        'autor': "J. R. R. Tolkien",
        'fecha_publicacion': "1954",
        'isbn': "00019",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Cumbres borrascosas",
        'autor': "Emily Brontë",
        'fecha_publicacion': "1847",
        'isbn': "00020",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Los miserables",
        'autor': "Victor Hugo",
        'fecha_publicacion': "1862",
        'isbn': "00021",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Drácula",
        'autor': "Bram Stoker",
        'fecha_publicacion': "1897",
        'isbn': "00022",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Frankenstein",
        'autor': "Mary Shelley",
        'fecha_publicacion': "1818",
        'isbn': "00023",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Moby Dick",
        'autor': "Herman Melville",
        'fecha_publicacion': "1851",
        'isbn': "00024",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El guardián entre el centeno",
        'autor': "J. D. Salinger",
        'fecha_publicacion': "1951",
        'isbn': "00025",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Rebelión en la granja",
        'autor': "George Orwell",
        'fecha_publicacion': "1945",
        'isbn': "00026",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "El nombre de la rosa",
        'autor': "Umberto Eco",
        'fecha_publicacion': "1980",
        'isbn': "00027",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Rayuela",
        'autor': "Julio Cortázar",
        'fecha_publicacion': "1963",
        'isbn': "00028",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "La sombra del viento",
        'autor': "Carlos Ruiz Zafón",
        'fecha_publicacion': "2001",
        'isbn': "00029",
        'estado': 'Disponible ✅',
        'socio_prestado': None
    },
    {
        'titulo': "Pedro Páramo",
        'autor': "Juan Rulfo",
        'fecha_publicacion': "1955",
        'isbn': "00030",
        'estado': 'Prestado',
        'socio_prestado': "1"
    }
]

socios = [
    {
        'nombre': 'Laura Martínez',
        'identificacion': '8',
        'fecha': '2024-01-15',
        'estado': 'Activo'
    },
    {
        'nombre': 'Pedro Ramírez',
        'identificacion': '9',
        'fecha': '2024-02-20',
        'estado': 'Activo'
    },
    {
        'nombre': 'Sofía Castro',
        'identificacion': '10',
        'fecha': '2024-03-10',
        'estado': 'Activo'
    },
    {
        'nombre': 'Ana López Pérez',
        'identificacion': "1",
        'fecha': '2022-11-30',
        'estado': 'Activo'
    },
    {
        'nombre': 'Carlos Gomez',
        'identificacion': '2',
        'fecha': '2023-10-05',
        'estado': 'Activo'
    },
    {
        'nombre': 'Diana Palenque',
        'identificacion': '3',
        'fecha': '2023-07-18',
        'estado': 'Activo'
    },
    {
        'nombre': 'Mina Torres',
        'identificacion': '4',
        'fecha': '2023-09-01',
        'estado': 'Eliminado 💀'
    },
    {
        'nombre': 'Elsa Rozo',
        'identificacion': '5',
        'fecha': '2023-12-24',
        'estado': 'Activo'
    },
    {
        'nombre': 'Tony Diaz',
        'identificacion': '6',
        'fecha': '2023-04-30',
        'estado': 'Activo'
    },
    {
        'nombre': 'Felipe Herrera',
        'identificacion': '7',
        'fecha': '2023-10-20',
        'estado': 'Activo'
    }
]
>>>>>>> 2d89f65e47d2373a959df7af2be9fd9b0e43e116

def verMenu(): #muestra opciones del menu
    print("\nMINIBIBLIOTECA")
    print("1. Registrar Libro")
    print("2. Registrar un Socio")
    print("3. Prestar Libro")
    print("4. Devolver Libro")
    print("5. Ver Libros Prestados")
    print("6. Ver todos los Libros")
    print("7. Ver todos los Socios")
    print("8. Buscar Libro")
    print("9. Ver Libros Disponibles")
    print("10. Eliminar Libro")
    print("11. Modificar Socio")
    print("12. Historial Socio")
    print("0. Salir") 
    
#Opciones del menu    
def registrar_libro():
    # Pide los datos y guarda un libro nuevo en la base de datos
    print("\nREGISTRO DE LIBROS\n")
    titulo = input("Titulo: ").strip()
    autor = input("Autor: ").strip()
    fecha = input("Fecha publicacion: ").strip()
    isbn = input("ISBN: ").strip()
    if not titulo or not autor or not fecha or not isbn:
        print("Todos los campos son obligatorios")
        return
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        # Inserta el libro con estado Disponible
        cursor.execute(
            "INSERT INTO libros (isbn, titulo, autor, fecha_publicacion, estado, socio_prestado) VALUES (%s, %s, %s, %s, %s, %s)",
            (isbn, titulo, autor, fecha, 'Disponible', None)
        )
        conexion.commit()
        print("Libro registrado exitosamente")
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    cursor.close()
    conexion.close()
    
def registrar_socio():
    # Pide los datos y guarda un socio nuevo en la base de datos
    print("\nREGISTRO DE SOCIOS\n")
    nombre = input("Nombre completo: ").strip()
    ident = input("Identificacion: ").strip()
    fecha = input("Fecha de nacimiento: ").strip()
    if not nombre or not ident or not fecha:
        print("Todos los campos son obligatorios")
        return
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        # Inserta el socio con estado Activo
        cursor.execute(
            "INSERT INTO socios (identificacion, nombre, fecha, estado) VALUES (%s, %s, %s, %s)",
            (ident, nombre, fecha, 'Activo')
        )
        conexion.commit()
        print("Socio registrado exitosamente")
    except mysql.connector.Error as e:
        print(f"Error: {e}")
    cursor.close()
    conexion.close()
    
def prestar_libro():
    # Cambia el estado del libro a Prestado y le asigna un socio
    print("\nPRESTAMO DE LIBROS\n")
    isbn = input("ISBN del libro: ").strip()
    socio = input("Identificacion del socio: ").strip()
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT estado FROM libros WHERE isbn = %s", (isbn,))
    libro = cursor.fetchone()
    if not libro:
        print("El libro no existe")
        cursor.close(); conexion.close(); return
    if libro[0] == 'Prestado':
        print("El libro ya esta prestado")
        cursor.close(); conexion.close(); return
    cursor.execute("UPDATE libros SET estado = 'Prestado', socio_prestado = %s WHERE isbn = %s", (socio, isbn))
    conexion.commit()
    print("Prestamo realizado")
    cursor.close()
    conexion.close()
    
def devolver_libro():
    # Cambia el estado del libro a Disponible y quita el socio
    print("\nDEVOLUCION DE LIBROS\n")
    isbn = input("ISBN del libro: ").strip()
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT estado FROM libros WHERE isbn = %s", (isbn,))
    libro = cursor.fetchone()
    if not libro:
        print("El libro no existe")
        cursor.close(); conexion.close(); return
    if libro[0] == 'Disponible':
        print("El libro no esta prestado")
        cursor.close(); conexion.close(); return
    cursor.execute("UPDATE libros SET estado = 'Disponible', socio_prestado = NULL WHERE isbn = %s", (isbn,))
    conexion.commit()
    print("Devolucion realizada")
    cursor.close()
    conexion.close()

def libros_prestados():
    # Muestra todos los libros que están prestados
    print("\nLIBROS PRESTADOS\n")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT titulo, autor, isbn FROM libros WHERE estado = 'Prestado'")
    resultados = cursor.fetchall()
    if not resultados:
        print("No hay libros prestados")
    else:
        for libro in resultados:
            print(f"{libro[0]} - {libro[1]} - ISBN {libro[2]}")
    cursor.close()
    conexion.close()

def ver_todos_libros():
    # Muestra todos los libros registrados
    print("\nTODOS LOS LIBROS\n")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT titulo, autor, isbn, estado FROM libros")
    resultados = cursor.fetchall()
    if not resultados:
        print("No hay libros registrados")
    else:
        for i, libro in enumerate(resultados, 1):
            print(f"{i}. {libro[0]} del autor {libro[1]}")
            print(f"ISBN: {libro[2]}     ---> {libro[3]}\n")
    cursor.close()
    conexion.close()
    
def ver_todos_socios():
    # Muestra todos los socios registrados
    print("\nTODOS LOS SOCIOS\n")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, identificacion, estado FROM socios")
    resultados = cursor.fetchall()
    if not resultados:
        print("No hay socios registrados")
    else:
        for i, socio in enumerate(resultados, 1):
            print(f"{i}. {socio[0]}, identificacion: {socio[1]}")
            print(f"estado: {socio[2]}\n")
    cursor.close()
    conexion.close()

def buscar_libro():
    # Busca libros por título o autor usando LIKE
    print("\nBUSQUEDA DE LIBROS\n")
    termino = input("Ingrese el titulo o autor a buscar: ").strip()
    if not termino:
        print("El termino no puede estar vacio")
        return
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT titulo, autor, isbn, estado FROM libros WHERE titulo LIKE %s OR autor LIKE %s",
        ('%' + termino + '%', '%' + termino + '%')
    )
    resultados = cursor.fetchall()
    if not resultados:
        print("No se encontraron libros.")
    else:
        for libro in resultados:
            print(f"{libro[0]} - {libro[1]} - ISBN {libro[2]} - {libro[3]}")
    cursor.close()
    conexion.close()

def ver_disponibles():
    # Muestra solo los libros que están disponibles
    print("\nLIBROS DISPONIBLES\n")
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT titulo, autor, isbn FROM libros WHERE estado = 'Disponible'")
    resultados = cursor.fetchall()
    if not resultados:
        print("No hay libros disponibles")
    else:
        for libro in resultados:
            print(f"{libro[0]} - {libro[1]} - ISBN {libro[2]}")
    cursor.close()
    conexion.close()

def eliminar_libro():
    # Elimina un libro si no está prestado
    print("\nELIMINAR LIBRO\n")
    isbn = input("ISBN del libro a eliminar: ").strip()
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT estado FROM libros WHERE isbn = %s", (isbn,))
    libro = cursor.fetchone()
    if not libro:
        print("El libro no existe")
        cursor.close(); conexion.close(); return
    if libro[0] == 'Prestado':
        print("No se puede eliminar, esta prestado")
        cursor.close(); conexion.close(); return
    cursor.execute("DELETE FROM libros WHERE isbn = %s", (isbn,))
    conexion.commit()
    print("Libro eliminado")
    cursor.close()
    conexion.close()

def modificar_socio():
    # Permite cambiar el nombre o la fecha de un socio
    print("\nMODIFICAR SOCIO\n")
    ident = input("Identificacion del socio: ").strip()
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre, fecha FROM socios WHERE identificacion = %s", (ident,))
    socio = cursor.fetchone()
    if not socio:
        print("El socio no existe")
        cursor.close(); conexion.close(); return
    nuevo_nombre = input(f"Nuevo nombre (actual: {socio[0]}): ").strip()
    nueva_fecha = input(f"Nueva fecha (actual: {socio[1]}): ").strip()
    if nuevo_nombre:
        cursor.execute("UPDATE socios SET nombre = %s WHERE identificacion = %s", (nuevo_nombre, ident))
    if nueva_fecha:
        cursor.execute("UPDATE socios SET fecha = %s WHERE identificacion = %s", (nueva_fecha, ident))
    conexion.commit()
    print("Socio actualizado")
    cursor.close()
    conexion.close()

def historial_socio():
    # Muestra los libros prestados a un socio específico
    print("\nHISTORIAL DE PRESTAMOS\n")
    ident = input("Identificacion del socio: ").strip()
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT titulo, isbn FROM libros WHERE socio_prestado = %s", (ident,))
    resultados = cursor.fetchall()
    if not resultados:
        print("Este socio no tiene libros prestados")
    else:
        for libro in resultados:
            print(f"{libro[0]} - ISBN {libro[1]}")
    cursor.close()
    conexion.close()

def main(): #funcion principal, estructura
    while True:
        verMenu()
        opcion = input("Digite la opcion (0 - 12): ").strip()
        #.strip() para quitar espacios y devolver un String
        
        match opcion:
            case '1':    
                registrar_libro()
            case '2':    
                registrar_socio()
            case '3':    
                prestar_libro()
            case '4':    
                devolver_libro()
            case '5':    
                libros_prestados()
            case '6':    
                ver_todos_libros()
            case '7':    
                ver_todos_socios()
            case '8': 
                buscar_libro()
            case '9': 
                ver_disponibles()
            case '10':    
                eliminar_libro()
            case '11':    
                modificar_socio()
            case '12':    
                historial_socio()
                
            case '0':    
                print("Gracias por usar MINIBIBLIOTECA")
                print("Hasta pronto 🧑🏼‍🏫")
            case _:    
                print("Opccion invalida, digite una opcion valida (0 - 12)")
        
main()