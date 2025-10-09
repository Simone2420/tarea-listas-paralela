from sistema_reportes import SistemaReportesAcademico
import os
def refrescar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def presentar_en_tablas(datos: list[dict]):
    if not datos:
        print("No hay datos para mostrar.")
        return

    # Imprimir la cabecera
    cabecera = " | ".join(datos[0].keys())
    print(cabecera)
    print("-" * len(cabecera))

    # Imprimir las filas
    for fila in datos:
        print(" | ".join(str(valor).center(20) for valor in fila.values()))

def main():
    sistema = SistemaReportesAcademico()
    while True:
        print("\nMenú de opciones:")
        print("1. Agregar estudiante")
        print("2. Mostrar todos los estudiantes")
        print("3. Ordenar con algoritmo básico (código estudiantil)")
        print("4. Ordenar con algoritmo eficiente (promedio académico)")
        print("5. Buscar estudiante por código")
        print("6. Buscar estudiantes por nombre")
        print("7. Filtrar por rango de promedio")
        print("8. Filtrar por carrera")
        print("9. Mostrar estadísticas")
        print("10. Mostrar Top 5 estudiantes")
        print("11. Salir")

        opcion = input("Seleccione una opción: ")
        refrescar_pantalla()
        if opcion == '1':
            codigo = input("Ingrese el código estudiantil: ")
            nombre = input("Ingrese el nombre del estudiante: ")
            promedio = float(input("Ingrese el promedio académico: "))
            num_materias = int(input("Ingrese el número de materias aprobadas: "))
            materias_aprobadas = input("Ingrese las materias aprobadas (separadas por comas): ").split(',')
            carrera = input("Ingrese la carrera: ")
            datos = [codigo, nombre, promedio, num_materias, materias_aprobadas, carrera]
            print(sistema.registrar_datos_estudiante(datos))

        elif opcion == '2':
            presentar_en_tablas(sistema.mostrar_todos_estudiantes())

        elif opcion == '3':
            print(sistema.ordenar_por_codigo_estudiantil_burbuja())

        elif opcion == '4':
            print(sistema.ordenar_por_promedio_academico_mezcla())

        elif opcion == '5':
            codigo = input("Ingrese el código estudiantil a buscar: ")
            sistema.buscar_por_codigo_estudiantil_binaria(codigo)

        elif opcion == '6':
            nombre = input("Ingrese el nombre del estudiante a buscar: ")
            sistema.buscar_por_nombre(nombre)

        elif opcion == '7':
            min_promedio = float(input("Ingrese el promedio mínimo: "))
            max_promedio = float(input("Ingrese el promedio máximo: "))
            sistema.filtrar_por_rango_promedio(min_promedio, max_promedio)

        elif opcion == '8':
            carrera = input("Ingrese la carrera a filtrar: ")
            sistema.filtrar_por_carrera(carrera)

        elif opcion == '9':
            sistema.mostrar_estadisticas()

        elif opcion == '10':
            sistema.mostrar_top_5_estudiantes()
        elif opcion == '11':
            print("Saliendo del programa.")
            break
    input("Presione Enter para continuar...")


if __name__ == "__main__":
    main()