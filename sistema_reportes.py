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
    