# Historias de Usuario - MINIBIBLIOTECA

## Historia 1: Búsqueda de libros
Como socio de la biblioteca, quiero buscar un libro ingresando su título o autor, para encontrar rápidamente el material que necesito sin revisar toda la lista.
- El sistema debe pedir una palabra clave (título o autor).
- Debe mostrar todos los libros que coincidan, sin importar mayúsculas o minúsculas.
- Si no hay coincidencias, debe mostrar un mensaje indicando que no se encontró el libro.

## Historia 2: Ver libros disponibles
Como socio, quiero tener una opción en el menú para ver únicamente los libros con estado "Disponible", para saber de inmediato cuáles puedo solicitar en préstamo.
- Se debe agregar una nueva opción en el menú principal.
- El sistema debe mostrar solo los libros disponibles.
- Debe incluir título, autor e ISBN de cada libro.

## Historia 3: Eliminar un libro del catálogo
Como bibliotecario, quiero poder eliminar un libro ingresando su ISBN, para mantener el catálogo actualizado si el libro se pierde o se daña.
- El sistema debe solicitar el ISBN del libro a eliminar.
- Debe verificar que el libro no esté prestado (si lo está, mostrar error).
- Si el libro existe y está disponible, debe eliminarse y mostrar confirmación.

## Historia 4: Modificar datos de un socio
Como bibliotecario, quiero poder editar el nombre o la fecha de un socio existente buscándolo por su número de identificación, para corregir errores de registro.
- El sistema debe solicitar la identificación del socio.
- Si el socio existe, debe permitir modificar nombre o fecha.
- Debe guardar los cambios y mostrar confirmación.

## Historia 5: Historial de préstamos por socio
Como bibliotecario, quiero ingresar la identificación de un socio y ver los libros que tiene en su poder, para gestionar mejor las devoluciones.
- El sistema debe solicitar la identificación del socio.
- Debe buscar los libros cuyo socio prestado coincida con esa identificación.
- Debe mostrar título e ISBN de cada libro. Si no tiene ninguno, indicarlo.