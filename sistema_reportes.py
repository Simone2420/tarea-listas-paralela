from errores import *
class SistemaReportesAcademico:
    codigos_estudiantiles = []
    nombres_estudiantes = []
    promedios_academicos = []
    numero_materias_aprobadas = []
    ubicaciones_semestrales = []
    carreras = []

    def __init__(self):
        self.codigos_estudiantiles = []
        self.nombres_estudiantes = []
        self.promedios_academicos = []
        self.numero_materias_aprobadas = []
        self.ubicaciones_semestrales = []
        self.carreras = []

    def registrar_datos_estudiante(self,datos: list):
        self.codigos_estudiantiles.append(datos[0])
        self.nombres_estudiantes.append(datos[1])
        self.promedios_academicos.append(datos[2])
        self.numero_materias_aprobadas.append(datos[3])
        self.ubicaciones_semestrales.append(datos[4])
        self.carreras.append(datos[5])
        return "Datos registrados exitosamente."
    def ordenar_por_codigo_estudiantil_burbuja(self):
        n = len(self.codigos_estudiantiles)
        for i in range(n):
            for j in range(0, n-i-1):
                if self.codigos_estudiantiles[j] > self.codigos_estudiantiles[j+1]:
                    self.codigos_estudiantiles[j], self.codigos_estudiantiles[j+1] = self.codigos_estudiantiles[j+1], self.codigos_estudiantiles[j]
                    self.nombres_estudiantes[j], self.nombres_estudiantes[j+1] = self.nombres_estudiantes[j+1], self.nombres_estudiantes[j]
                    self.promedios_academicos[j], self.promedios_academicos[j+1] = self.promedios_academicos[j+1], self.promedios_academicos[j]
                    self.numero_materias_aprobadas[j], self.numero_materias_aprobadas[j+1] = self.numero_materias_aprobadas[j+1], self.numero_materias_aprobadas[j]
                    self.ubicaciones_semestrales[j], self.ubicaciones_semestrales[j+1] = self.ubicaciones_semestrales[j+1], self.ubicaciones_semestrales[j]
                    self.carreras[j], self.carreras[j+1] = self.carreras[j+1], self.carreras[j]
        return "Datos ordenados por código estudiantil exitosamente."
    
    def ordenamiento_mezcla(self,promedios_academicos, codigos_estudiantiles, nombres_estudiantes,
                             numero_materias_aprobadas, ubicaciones_semestrales, carreras):
        if len(promedios_academicos) > 1:

            mitad = len(promedios_academicos) // 2
            izquierda_promedios, derecha_promedios = promedios_academicos[:mitad], promedios_academicos[mitad:]
            izquierda_codigos, derecha_codigos = codigos_estudiantiles[:mitad], codigos_estudiantiles[mitad:]
            izquierda_nombres, derecha_nombres = nombres_estudiantes[:mitad], nombres_estudiantes[mitad:]
            izquierda_materias, derecha_materias = numero_materias_aprobadas[:mitad], numero_materias_aprobadas[mitad:]
            izquierda_ubicaciones, derecha_ubicaciones = ubicaciones_semestrales[:mitad], ubicaciones_semestrales[mitad:]
            izquierda_carreras, derecha_carreras = carreras[:mitad], carreras[mitad:]
            self.ordenamiento_mezcla(izquierda_promedios, izquierda_codigos, izquierda_nombres,
                                     izquierda_materias, izquierda_ubicaciones, izquierda_carreras)
            self.ordenamiento_mezcla(derecha_promedios, derecha_codigos, derecha_nombres,
                                     derecha_materias, derecha_ubicaciones, derecha_carreras)
            i = j = k = 0
            while i < len(izquierda_promedios) and j < len(derecha_promedios):
                if izquierda_promedios[i] < derecha_promedios[j]:
                    promedios_academicos[k] = izquierda_promedios[i]
                    codigos_estudiantiles[k] = izquierda_codigos[i]
                    nombres_estudiantes[k] = izquierda_nombres[i]
                    numero_materias_aprobadas[k] = izquierda_materias[i]
                    ubicaciones_semestrales[k] = izquierda_ubicaciones[i]
                    carreras[k] = izquierda_carreras[i]
                    i += 1
                else:
                    promedios_academicos[k] = derecha_promedios[j]
                    codigos_estudiantiles[k] = derecha_codigos[j]
                    nombres_estudiantes[k] = derecha_nombres[j]
                    numero_materias_aprobadas[k] = derecha_materias[j]
                    ubicaciones_semestrales[k] = derecha_ubicaciones[j]
                    carreras[k] = derecha_carreras[j]
                    j += 1
                k += 1
            while i < len(izquierda_promedios):
                promedios_academicos[k] = izquierda_promedios[i]
                codigos_estudiantiles[k] = izquierda_codigos[i]
                nombres_estudiantes[k] = izquierda_nombres[i]
                numero_materias_aprobadas[k] = izquierda_materias[i]
                ubicaciones_semestrales[k] = izquierda_ubicaciones[i]
                carreras[k] = izquierda_carreras[i]
                i += 1
                k += 1
            while j < len(derecha_promedios):
                promedios_academicos[k] = derecha_promedios[j]
                codigos_estudiantiles[k] = derecha_codigos[j]
                nombres_estudiantes[k] = derecha_nombres[j]
                numero_materias_aprobadas[k] = derecha_materias[j]
                ubicaciones_semestrales[k] = derecha_ubicaciones[j]
                carreras[k] = derecha_carreras[j]
                j += 1
                k += 1

    def ordenar_por_promedio_academico_mezcla(self):
        self.ordenamiento_mezcla(self.promedios_academicos, self.codigos_estudiantiles, self.nombres_estudiantes,
                                 self.numero_materias_aprobadas, self.ubicaciones_semestrales, self.carreras)
        return "Datos ordenados por promedio académico exitosamente."

    def buscar_por_codigo_estudiantil_binaria(self, codigo: int):
        self.ordenar_por_codigo_estudiantil_burbuja()
        left, right = 0, len(self.codigos_estudiantiles) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.codigos_estudiantiles[mid] == codigo:
                return [{
                    "Código Estudiantil": self.codigos_estudiantiles[mid],
                    "Nombre del Estudiante": self.nombres_estudiantes[mid],
                    "Promedio Académico": self.promedios_academicos[mid],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[mid],
                    "Ubicación Semestral": self.ubicaciones_semestrales[mid],
                    "Carrera": self.carreras[mid]
                }]
            elif self.codigos_estudiantiles[mid] < codigo:
                left = mid + 1
            else:
                right = mid - 1
        return "Código estudiantil no encontrado."
    def buscar_por_nombre(self, nombre: str): 
        for i, nom in enumerate(self.nombres_estudiantes):
            if nom.lower() == nombre.lower():
                return [{
                    "Código Estudiantil": self.codigos_estudiantiles[i],
                    "Nombre del Estudiante": self.nombres_estudiantes[i],
                    "Promedio Académico": self.promedios_academicos[i],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                    "Ubicación Semestral": self.ubicaciones_semestrales[i],
                    "Carrera": self.carreras[i]
                }]
        return "Nombre del estudiante no encontrado."
    def mostrar_todos_estudiantes(self):
        estudiantes = []
        for i in range(len(self.codigos_estudiantiles)):
            estudiantes.append({
                "Código Estudiantil": self.codigos_estudiantiles[i],
                "Nombre del Estudiante": self.nombres_estudiantes[i],
                "Promedio Académico": self.promedios_academicos[i],
                "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                "Ubicación Semestral": self.ubicaciones_semestrales[i],
                "Carrera": self.carreras[i]
            })
        return estudiantes
    def validar_codigo_estudiantil(self, codigo: str):
        if not (codigo.isdigit() and len(codigo) == 4 and int(codigo) not in self.codigos_estudiantiles):
            raise CodigoEstudiantilError("El código estudiantil debe ser un número de 4 dígitos.")
        return True
    def validar_nombre_estudiante(self, nombre: str):
        if not (all(c.isalpha() or c.isspace() for c in nombre) and len(nombre) > 0):
            raise NombreEstudianteError("El nombre del estudiante debe contener solo letras y espacios.")
        return True
    def validar_promedio_academico(self, promedio: float):
        if not (0.0 <= promedio <= 5.0):
            raise PromedioAcademicoError("El promedio académico debe estar entre 0.0 y 5.0.")
        return True
    def validar_numero_materias_aprobadas(self, numero: int, ubicacion_semestral: int):
        if not (numero >= 0):
            raise NumeroMateriasAprobadasError("El número de materias aprobadas debe ser un entero no negativo.")
        elif (numero > ubicacion_semestral * 6 or numero < (ubicacion_semestral) * 6):
            raise NumeroMateriasAprobadasError("El número de materias aprobadas debe ser proporcional segun el semestre")
        return True
    def validar_ubicaciones_semestrales(self, ubicacion_semestral: int):
        if not (ubicacion_semestral >= 1 and ubicacion_semestral <= 10): 
            raise UbicacionSemestralError("La ubicación semestral debe estar entre 1 y 10.")
        return True
    def validar_carrera(self, carrera: str):
        if carrera not in ["Ingeniería de Software", "Enfermería", "Administración de Empresas", "Ingeniería Ambiental"]:
            raise CarreraError("La carrera debe ser una de las siguientes: Ingeniería de Software, Enfermería, Administración de Empresas, Ingeniería Ambiental.")
        return True
    def filtrar_por_rango_promedio(self, min_promedio: float, max_promedio: float):
        estudiantes_filtrados = []
        for i, promedio in enumerate(self.promedios_academicos):
            if min_promedio <= promedio <= max_promedio:
                estudiantes_filtrados.append({
                    "Código Estudiantil": self.codigos_estudiantiles[i],
                    "Nombre del Estudiante": self.nombres_estudiantes[i],
                    "Promedio Académico": self.promedios_academicos[i],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                    "Ubicación Semestral": self.ubicaciones_semestrales[i],
                    "Carrera": self.carreras[i]
                })
        return estudiantes_filtrados
    def filtrar_por_carrera(self, carrera: str):
        estudiantes_filtrados = []
        for i, car in enumerate(self.carreras):
            if car.lower() == carrera.lower():
                estudiantes_filtrados.append({
                    "Código Estudiantil": self.codigos_estudiantiles[i],
                    "Nombre del Estudiante": self.nombres_estudiantes[i],
                    "Promedio Académico": self.promedios_academicos[i],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                    "Ubicación Semestral": self.ubicaciones_semestrales[i],
                    "Carrera": self.carreras[i]
                })
        return estudiantes_filtrados
    def mostrar_estadisticas(self):
        if not self.promedios_academicos:
            return "No hay datos para mostrar estadísticas."
        total_estudiantes = len(self.promedios_academicos)
        promedio_general = sum(self.promedios_academicos) / total_estudiantes
        max_promedio = max(self.promedios_academicos)
        min_promedio = min(self.promedios_academicos)
        estudiantes_con_max_promedio = [self.nombres_estudiantes[i] for i, p in enumerate(self.promedios_academicos) if p == max_promedio]
        estudiantes_con_min_promedio = [self.nombres_estudiantes[i] for i, p in enumerate(self.promedios_academicos) if p == min_promedio]
        return f"""
            "Total de Estudiantes": {total_estudiantes},
            "Promedio General": {promedio_general},
            "Máximo Promedio": {max_promedio},
            "Estudiantes con Máximo Promedio": {estudiantes_con_max_promedio},
            "Mínimo Promedio": {min_promedio},
            "Estudiantes con Mínimo Promedio": {estudiantes_con_min_promedio}
        """
    def mostrar_top_5_estudiantes(self):
        if not self.promedios_academicos:
            return "No hay datos para mostrar."
        self.ordenar_por_promedio_academico_mezcla()
        indices_ordenados = list(range(len(self.promedios_academicos)))
        top_5 = []
        for i in indices_ordenados[:4:-1]:
            top_5.append({
                "Código Estudiantil": self.codigos_estudiantiles[i],
                "Nombre del Estudiante": self.nombres_estudiantes[i],
                "Promedio Académico": self.promedios_academicos[i],
                "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                "Ubicación Semestral": self.ubicaciones_semestrales[i],
                "Carrera": self.carreras[i]
            })
        return top_5