import mysql.connector

# Conecta el codigo con MySQL
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="minibiblioteca"
    )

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