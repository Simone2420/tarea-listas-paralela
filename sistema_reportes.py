class SistemaReportesAcademico:
    def __init__(self):
        self.codigos_estudiantiles = []
        self.nombres_estudiantes = []
        self.promedios_academicos = []
        self.numero_materias_aprobadas = []
        self.materias_aprobadas = []
        self.carreras = []

    def registrar_datos_estudiante(self,datos: list):
        self.codigos_estudiantiles.append(datos[0])
        self.nombres_estudiantes.append(datos[1])
        self.promedios_academicos.append(datos[2])
        self.numero_materias_aprobadas.append(datos[3])
        self.materias_aprobadas.append(datos[4])
        self.carreras.append(datos[5])
        return "Datos registrados exitosamente."
    def ordenar_por_codigo_estudiantil_burbuja(self):
        n = len(self.codigos_estudiantiles)
        for i in range(n):
            for j in range(0, n-i-1):
                if self.codigos_estudiantiles[j] > self.codigos_estudiantiles[j+1]:
                    # Intercambiar en todas las listas
                    self.codigos_estudiantiles[j], self.codigos_estudiantiles[j+1] = self.codigos_estudiantiles[j+1], self.codigos_estudiantiles[j]
                    self.nombres_estudiantes[j], self.nombres_estudiantes[j+1] = self.nombres_estudiantes[j+1], self.nombres_estudiantes[j]
                    self.promedios_academicos[j], self.promedios_academicos[j+1] = self.promedios_academicos[j+1], self.promedios_academicos[j]
                    self.numero_materias_aprobadas[j], self.numero_materias_aprobadas[j+1] = self.numero_materias_aprobadas[j+1], self.numero_materias_aprobadas[j]
                    self.materias_aprobadas[j], self.materias_aprobadas[j+1] = self.materias_aprobadas[j+1], self.materias_aprobadas[j]
                    self.carreras[j], self.carreras[j+1] = self.carreras[j+1], self.carreras[j]
        return "Datos ordenados por código estudiantil exitosamente."
    def ordenar_por_promedio_academico_mezcla(self):
        def merge_sort(indices):
            if len(indices) > 1:
                mid = len(indices) // 2
                L = indices[:mid]
                R = indices[mid:]

                merge_sort(L)
                merge_sort(R)

                i = j = k = 0

                while i < len(L) and j < len(R):
                    if self.promedios_academicos[L[i]] < self.promedios_academicos[R[j]]:
                        indices[k] = L[i]
                        i += 1
                    else:
                        indices[k] = R[j]
                        j += 1
                    k += 1

                while i < len(L):
                    indices[k] = L[i]
                    i += 1
                    k += 1

                while j < len(R):
                    indices[k] = R[j]
                    j += 1
                    k += 1

        indices = list(range(len(self.promedios_academicos)))
        merge_sort(indices)

        self.codigos_estudiantiles = [self.codigos_estudiantiles[i] for i in indices]
        self.nombres_estudiantes = [self.nombres_estudiantes[i] for i in indices]
        self.promedios_academicos = [self.promedios_academicos[i] for i in indices]
        self.numero_materias_aprobadas = [self.numero_materias_aprobadas[i] for i in indices]
        self.materias_aprobadas = [self.materias_aprobadas[i] for i in indices]
        self.carreras = [self.carreras[i] for i in indices]

        return "Datos ordenados por promedio académico exitosamente."
    def buscar_por_codigo_estudiantil_binaria(self, codigo: str):
        left, right = 0, len(self.codigos_estudiantiles) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.codigos_estudiantiles[mid] == codigo:
                return {
                    "Código Estudiantil": self.codigos_estudiantiles[mid],
                    "Nombre del Estudiante": self.nombres_estudiantes[mid],
                    "Promedio Académico": self.promedios_academicos[mid],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[mid],
                    "Materias Aprobadas": self.materias_aprobadas[mid],
                    "Carrera": self.carreras[mid]
                }
            elif self.codigos_estudiantiles[mid] < codigo:
                left = mid + 1
            else:
                right = mid - 1
        return "Código estudiantil no encontrado."
    def buscar_por_nombre(self, nombre: str): 
        for i, nom in enumerate(self.nombres_estudiantes):
            if nom.lower() == nombre.lower():
                return {
                    "Código Estudiantil": self.codigos_estudiantiles[i],
                    "Nombre del Estudiante": self.nombres_estudiantes[i],
                    "Promedio Académico": self.promedios_academicos[i],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                    "Materias Aprobadas": self.materias_aprobadas[i],
                    "Carrera": self.carreras[i]
                }
        return "Nombre del estudiante no encontrado."
    def mostrar_todos_estudiantes(self):
        estudiantes = []
        for i in range(len(self.codigos_estudiantiles)):
            estudiantes.append({
                "Código Estudiantil": self.codigos_estudiantiles[i],
                "Nombre del Estudiante": self.nombres_estudiantes[i],
                "Promedio Académico": self.promedios_academicos[i],
                "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                "Materias Aprobadas": self.materias_aprobadas[i],
                "Carrera": self.carreras[i]
            })
        return estudiantes
    def validar_codigo_estudiantil(self, codigo: str):
        return codigo.isdigit() and len(codigo) == 8
    def validar_nombre_estudiante(self, nombre: str):
        return all(c.isalpha() or c.isspace() for c in nombre) and len(nombre) > 0
    def validar_promedio_academico(self, promedio: float):
        return 0.0 <= promedio <= 5.0
    def validar_numero_materias_aprobadas(self, numero: int):
        return numero >= 0
    def validar_materias_aprobadas(self, materias: list):
        return all(isinstance(materia, str) and len(materia) > 0 for materia in materias)
    def validar_carrera(self, carrera: str):
        return carrera in ["Ingeniería de Sistemas", "Ingeniería Industrial", "Administración de Empresas", "Contaduría Pública"]
    def filtrar_por_rango_promedio(self, min_promedio: float, max_promedio: float):
        estudiantes_filtrados = []
        for i, promedio in enumerate(self.promedios_academicos):
            if min_promedio <= promedio <= max_promedio:
                estudiantes_filtrados.append({
                    "Código Estudiantil": self.codigos_estudiantiles[i],
                    "Nombre del Estudiante": self.nombres_estudiantes[i],
                    "Promedio Académico": self.promedios_academicos[i],
                    "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                    "Materias Aprobadas": self.materias_aprobadas[i],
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
                    "Materias Aprobadas": self.materias_aprobadas[i],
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
        return {
            "Total de Estudiantes": total_estudiantes,
            "Promedio General": promedio_general,
            "Máximo Promedio": max_promedio,
            "Estudiantes con Máximo Promedio": estudiantes_con_max_promedio,
            "Mínimo Promedio": min_promedio,
            "Estudiantes con Mínimo Promedio": estudiantes_con_min_promedio
        }
    def mostrar_top_5_estudiantes(self):
        if not self.promedios_academicos:
            return "No hay datos para mostrar."
        indices_ordenados = sorted(range(len(self.promedios_academicos)), key=lambda i: self.promedios_academicos[i], reverse=True)
        top_5 = []
        for i in indices_ordenados[:5]:
            top_5.append({
                "Código Estudiantil": self.codigos_estudiantiles[i],
                "Nombre del Estudiante": self.nombres_estudiantes[i],
                "Promedio Académico": self.promedios_academicos[i],
                "Número de Materias Aprobadas": self.numero_materias_aprobadas[i],
                "Materias Aprobadas": self.materias_aprobadas[i],
                "Carrera": self.carreras[i]
            })
        return top_5