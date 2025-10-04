# Lista de diccionarios
libros = [
    {
        'titulo': "Cien años de soledad",
        'autor': "Gabriel García Márquez",
        'fecha_publicacion': "1967",
        'isbn': "00001",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "1984",
        'autor': "George Orwell",
        'fecha_publicacion': "1949",
        'isbn': "00002",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Don Quijote de la Mancha",
        'autor': "Miguel de Cervantes",
        'fecha_publicacion': "1605",
        'isbn': "00003",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Orgullo y prejuicio",
        'autor': "Jane Austen",
        'fecha_publicacion': "1813",
        'isbn': "00004",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Crimen y castigo",
        'autor': "Fiódor Dostoievski",
        'fecha_publicacion': "1866",
        'isbn': "00005",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El gran Gatsby",
        'autor': "F. Scott Fitzgerald",
        'fecha_publicacion': "1925",
        'isbn': "00006",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "En busca del tiempo perdido",
        'autor': "Marcel Proust",
        'fecha_publicacion': "1913",
        'isbn': "00007",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Ulises",
        'autor': "James Joyce",
        'fecha_publicacion': "1922",
        'isbn': "00008",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Madame Bovary",
        'autor': "Gustave Flaubert",
        'fecha_publicacion': "1857",
        'isbn': "00009",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El proceso",
        'autor': "Franz Kafka",
        'fecha_publicacion': "1925",
        'isbn': "00010",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Lolita",
        'autor': "Vladimir Nabokov",
        'fecha_publicacion': "1955",
        'isbn': "00011",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Los hermanos Karamazov",
        'autor': "Fiódor Dostoievski",
        'fecha_publicacion': "1880",
        'isbn': "00012",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Guerra y paz",
        'autor': "León Tolstói",
        'fecha_publicacion': "1869",
        'isbn': "00013",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El retrato de Dorian Gray",
        'autor': "Oscar Wilde",
        'fecha_publicacion': "1890",
        'isbn': "00014",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Ana Karenina",
        'autor': "León Tolstói",
        'fecha_publicacion': "1877",
        'isbn': "00015",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El viejo y el mar",
        'autor': "Ernest Hemingway",
        'fecha_publicacion': "1952",
        'isbn': "00016",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Fahrenheit 451",
        'autor': "Ray Bradbury",
        'fecha_publicacion': "1953",
        'isbn': "00017",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Matar a un ruiseñor",
        'autor': "Harper Lee",
        'fecha_publicacion': "1960",
        'isbn': "00018",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El señor de los anillos",
        'autor': "J. R. R. Tolkien",
        'fecha_publicacion': "1954",
        'isbn': "00019",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Cumbres borrascosas",
        'autor': "Emily Brontë",
        'fecha_publicacion': "1847",
        'isbn': "00020",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Los miserables",
        'autor': "Victor Hugo",
        'fecha_publicacion': "1862",
        'isbn': "00021",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Drácula",
        'autor': "Bram Stoker",
        'fecha_publicacion': "1897",
        'isbn': "00022",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Frankenstein",
        'autor': "Mary Shelley",
        'fecha_publicacion': "1818",
        'isbn': "00023",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Moby Dick",
        'autor': "Herman Melville",
        'fecha_publicacion': "1851",
        'isbn': "00024",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El guardián entre el centeno",
        'autor': "J. D. Salinger",
        'fecha_publicacion': "1951",
        'isbn': "00025",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Rebelión en la granja",
        'autor': "George Orwell",
        'fecha_publicacion': "1945",
        'isbn': "00026",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "El nombre de la rosa",
        'autor': "Umberto Eco",
        'fecha_publicacion': "1980",
        'isbn': "00027",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Rayuela",
        'autor': "Julio Cortázar",
        'fecha_publicacion': "1963",
        'isbn': "00028",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "La sombra del viento",
        'autor': "Carlos Ruiz Zafón",
        'fecha_publicacion': "2001",
        'isbn': "00029",
        'estado': 'Disponible ✅'
    },
    {
        'titulo': "Pedro Páramo",
        'autor': "Juan Rulfo",
        'fecha_publicacion': "1955",
        'isbn': "00030",
        'estado': 'Disponible ✅'
    }
] 

def verMenu(): #muestra opciones del menu
    print("\nMINIBIBLIOTECA")
    print("1. Registrar Libro")
    print("2. Ver todos los Libros")
    print("0. Salir") 
    
#Opciones del menu    
def registrar_libro():
    global libros #llamamos la lista libros
    print("Digite 0 si desea regresar al menu")
    print("\n---------------------- \(._.\ )")
    print("REGISTRO DE LIBROS\n")
    
    
    titulo = input("titulo del libro: ").strip().lower() #strip(): quita espacios al principio y al final, lower(): convierte en minuscula
    if titulo == "0":
        return
    if not titulo:
        print("El titulo no puede estar vacio")
        return
        
    autor = input("Autor del libro: ").strip().lower()
    if not autor:
        print("El autor no puede estar vacio")
        return
        
    isbn = input("ISBN del libro: ").strip().lower()
    if not isbn:
        print("El ISBN no puede estar vacio")
        return
    
    for l in libros: #Verifica si ya existe el libro a registrar
        if l['isbn'] == isbn:
            print(f"Ya existe un libro con el ISBN {isbn}")
            return
    
    #Creacion de nuevo libro
    nuevo_libro = { #diccionario, no una lista[] ya que los datos deben ingresarse de forma ordenada
        'titulo': titulo,
        'autor': autor,
        'isbn': isbn,
        'estado': 'Disponible ✅'     
    }
    
    libros.append(nuevo_libro) #Agrega el diccionario nuevo_libro a la lista libros
    print(f"{titulo} de {autor}, ISBN: {isbn}")
    print("Registrado exitosamente")

def ver_todos_libros():
    '''print("\n---------------------- \(._.\ )")
    print("TODOS LOS LIBROS\n")
    
    if not libros:
        print("No hay libros registrados en la MINIBIBLIOTECA")
        return
    
    for i, libro in enumerate(libros, 1):
        print(f"{i}. {libro['titulo']} del autor {libro['autor']}")
        print(f"ISBN: {libro['isbn']}     ---> {libro['estado']}\n")'''
        
    print(" ")