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
        try:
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
                try:
                    while True:
                        try:
                            codigo = input("Ingrese el código estudiantil: ")
                            sistema.validar_codigo_estudiantil(codigo)
                            break
                        except Exception as e:
                            print(f"Error en la entrada de datos: {e}")
                            continue

                    while True:
                        try:
                            nombre = input("Ingrese el nombre del estudiante: ")
                            sistema.validar_nombre_estudiante(nombre)
                            break
                        except Exception as e:
                            print(f"Error en la entrada de datos: {e}")
                            continue

                    while True:
                        try:
                            promedio = float(input("Ingrese el promedio académico: "))
                            sistema.validar_promedio_academico(promedio)
                            break
                        except ValueError:
                            print("Debe ingresar un número válido.")

                    while True:
                        try:
                            num_materias = int(input("Ingrese el número de materias aprobadas: "))
                            sistema.validar_numero_materias_aprobadas(num_materias)
                            break
                        except ValueError:
                            print("Debe ingresar un número entero válido.")

                    while True:
                        try:
                            ubicacion_semestral = int(input("Ingrese la ubicación semestral (1-10): "))
                            sistema.validar_ubicaciones_semestrales(ubicacion_semestral)
                            break
                        except Exception as e:
                            print(f"Error en la entrada de datos: {e}")
                            continue

                    while True:
                        try:
                            carrera = input("Ingrese la carrera: ")
                            if sistema.validar_carrera(carrera):
                                break
                        except Exception as e:
                            print(f"Error en la entrada de datos: {e}")
                            continue

                    datos = [codigo, nombre, promedio, num_materias, ubicacion_semestral, carrera]
                    print(sistema.registrar_datos_estudiante(datos))
                except Exception as e:
                    print(f"Error en la entrada de datos: {e}")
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
        except Exception as e:
            print(f"Error: {e}")
            input("Presione Enter para continuar...")


if __name__ == "__main__":
    main()