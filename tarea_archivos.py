# Tarea: Trabajo con Archivos de Texto en Python
# Este programa realiza operaciones básicas de escritura y lectura en archivos de texto

def escribir_archivo():
    """
    Función para crear un archivo y escribir notas personales
    """
    print("=== ESCRITURA DE ARCHIVO ===")

    # Abrir el archivo en modo escritura ('w')
    # El modo 'w' crea el archivo si no existe, o lo sobrescribe si existe :cite[1]:cite[8]
    archivo = open('my_notes.txt', 'w')

    try:
        # Escribir al menos tres líneas de notas personales usando write()
        archivo.write("Mis notas personales:\n")  # \n indica salto de línea :cite[6]
        archivo.write("1. Recordar estudiar para el examen de matematicas el viernes.\n")
        archivo.write("2. Comprar los materiales para el proyecto de ciencias.\n")
        archivo.write("3. Llamar al medico para programar una cita.\n")

        print("Archivo 'my_notes.txt' creado exitosamente.")

    finally:
        # Cerrar el archivo después de escribir para liberar recursos :cite[1]:cite[5]
        archivo.close()
        print("Archivo cerrado después de la escritura.\n")


def leer_archivo():
    """
    Función para leer el contenido del archivo línea por línea
    """
    print("=== LECTURA DE ARCHIVO ===")

    # Abrir el archivo en modo lectura ('r') :cite[2]:cite[3]
    archivo = open('my_notes.txt', 'r')

    try:
        print("Contenido del archivo 'my_notes.txt':")
        print("-" * 40)

        # Leer la primera línea usando readline() :cite[1]:cite[2]
        linea = archivo.readline()
        numero_linea = 1

        # Continuar leyendo mientras haya líneas en el archivo
        # readline() retorna una cadena vacía cuando llega al final del archivo :cite[5]
        while linea:
            # Mostrar cada línea leída en la consola
            # strip() elimina los caracteres de salto de línea al final :cite[2]
            print(f"Línea {numero_linea}: {linea.strip()}")
            numero_linea += 1
            # Leer la siguiente línea
            linea = archivo.readline()

        print("-" * 40)
        print(f"Total de líneas leídas: {numero_linea - 1}")

    finally:
        # Cerrar el archivo después de leer :cite[1]:cite[6]
        archivo.close()
        print("Archivo cerrado después de la lectura.")


# Función principal
def main():
    """
    Función principal que ejecuta todas las operaciones
    """
    print("TAREA: TRABAJO CON ARCHIVOS DE TEXTO EN PYTHON")
    print("=" * 50)

    # 1. Escritura del archivo
    escribir_archivo()

    # 2. Lectura del archivo
    leer_archivo()

    print("\n¡Tarea completada exitosamente!")


# Ejecutar el programa
if __name__ == "__main__":
    main()