class SistemaGestionEstudiantes:
    
    def __init__(self):
        self.estudiantes = {}
        self.materias_disponibles = {
            "Matemáticas", "Física", "Química", "Historia", 
            "Literatura", "Inglés", "Biología", "Geografía"
        }
    
    def registrar_estudiante(self, id_estudiante, nombre):
        if id_estudiante in self.estudiantes:
            return False
        
        self.estudiantes.setdefault(id_estudiante, {
            'nombre': nombre,
            'materias': set(),
            'calificaciones': {}
        })
        return True
    
    def agregar_materia_disponible(self, nueva_materia):
        self.materias_disponibles.add(nueva_materia)
    
    def inscribir_estudiante_materia(self, id_estudiante, materia):
        estudiante = self.estudiantes.get(id_estudiante)
        if not estudiante:
            return False
        
        if materia not in self.materias_disponibles:
            return False
        
        estudiante['materias'].add(materia)
        estudiante['calificaciones'].setdefault(materia, [])
        return True
    
    def registrar_calificacion(self, id_estudiante, materia, nota):
        estudiante = self.estudiantes.get(id_estudiante)
        if not estudiante:
            return False
        
        if materia not in estudiante['materias']:
            return False
        
        if not (0 <= nota <= 100):
            return False
        
        estudiante['calificaciones'][materia].append(float(nota))
        return True
    
    def obtener_materias_comunes(self, id_estudiante1, id_estudiante2):
        est1 = self.estudiantes.get(id_estudiante1)
        est2 = self.estudiantes.get(id_estudiante2)
        
        if not est1 or not est2:
            return set()
        
        return est1['materias'] & est2['materias']
    
    def obtener_materias_diferentes(self, id_estudiante1, id_estudiante2):
        est1 = self.estudiantes.get(id_estudiante1)
        est2 = self.estudiantes.get(id_estudiante2)
        
        if not est1 or not est2:
            return set(), set()
        
        solo_est1 = est1['materias'] - est2['materias']
        solo_est2 = est2['materias'] - est1['materias']
        
        return solo_est1, solo_est2
    
    def obtener_todas_materias_con_estudiantes(self):
        todas_materias = set()
        for estudiante in self.estudiantes.values():
            todas_materias = todas_materias | estudiante['materias']
        return todas_materias
    
    def calcular_promedio_estudiante(self, id_estudiante):
        estudiante = self.estudiantes.get(id_estudiante)
        if not estudiante:
            return None
        
        todas_notas = []
        promedios_por_materia = {}
        
        for materia, notas in estudiante['calificaciones'].items():
            if notas:
                promedio_materia = sum(notas) / len(notas)
                promedios_por_materia[materia] = promedio_materia
                todas_notas.extend(notas)
        
        promedio_general = sum(todas_notas) / len(todas_notas) if todas_notas else 0
        
        return {
            'promedio_general': promedio_general,
            'promedios_por_materia': promedios_por_materia,
            'total_notas': len(todas_notas)
        }
    
    def generar_reporte_estudiante(self, id_estudiante):
        estudiante = self.estudiantes.get(id_estudiante)
        if not estudiante:
            return None
        
        reporte = {
            'nombre': estudiante['nombre'],
            'id': id_estudiante,
            'total_materias': len(estudiante['materias']),
            'materias_inscritas': list(estudiante['materias']),
            'calificaciones': {},
            'promedio_general': 0
        }
        
        todas_notas = []
        for materia in estudiante['materias']:
            notas = estudiante['calificaciones'].get(materia, [])
            if notas:
                promedio = sum(notas) / len(notas)
                reporte['calificaciones'][materia] = {
                    'notas': notas,
                    'promedio': promedio
                }
                todas_notas.extend(notas)
            else:
                reporte['calificaciones'][materia] = {
                    'notas': [],
                    'promedio': 0
                }
        
        if todas_notas:
            reporte['promedio_general'] = sum(todas_notas) / len(todas_notas)
        
        return reporte
    
    def generar_reporte_completo(self):
        reporte = {
            'total_estudiantes': len(self.estudiantes),
            'total_materias_disponibles': len(self.materias_disponibles),
            'materias_con_estudiantes': len(self.obtener_todas_materias_con_estudiantes()),
            'estudiantes': {},
            'estadisticas_materias': {}
        }
        
        contador_materias = {}
        
        for id_est, datos in self.estudiantes.items():
            reporte['estudiantes'][id_est] = self.generar_reporte_estudiante(id_est)
            
            for materia in datos['materias']:
                contador_materias[materia] = contador_materias.get(materia, 0) + 1
        
        reporte['estadisticas_materias'] = contador_materias
        
        materias_sin_estudiantes = self.materias_disponibles - self.obtener_todas_materias_con_estudiantes()
        reporte['materias_sin_estudiantes'] = list(materias_sin_estudiantes)
        
        return reporte
    
    def obtener_estudiantes_por_materia(self, materia):
        if materia not in self.materias_disponibles:
            return []
        
        estudiantes_en_materia = []
        for id_est, datos in self.estudiantes.items():
            if materia in datos['materias']:
                estudiantes_en_materia.append({
                    'id': id_est,
                    'nombre': datos['nombre'],
                    'calificaciones': datos['calificaciones'].get(materia, [])
                })
        
        return estudiantes_en_materia
    
    def obtener_mejor_estudiante_materia(self, materia):
        estudiantes_materia = self.obtener_estudiantes_por_materia(materia)
        if not estudiantes_materia:
            return None
        
        mejor_estudiante = None
        mejor_promedio = -1
        
        for estudiante in estudiantes_materia:
            if estudiante['calificaciones']:
                promedio = sum(estudiante['calificaciones']) / len(estudiante['calificaciones'])
                if promedio > mejor_promedio:
                    mejor_promedio = promedio
                    mejor_estudiante = estudiante
        
        return mejor_estudiante
    
    def eliminar_estudiante(self, id_estudiante):
        if id_estudiante in self.estudiantes:
            del self.estudiantes[id_estudiante]
            return True
        return False
    
    def desinscribir_estudiante_materia(self, id_estudiante, materia):
        estudiante = self.estudiantes.get(id_estudiante)
        if not estudiante:
            return False
        
        if materia in estudiante['materias']:
            estudiante['materias'].remove(materia)
            if materia in estudiante['calificaciones']:
                del estudiante['calificaciones'][materia]
            return True
        
        return False


def mostrar_menu():
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN DE ESTUDIANTES")
    print("="*50)
    print("1. Registrar estudiante")
    print("2. Agregar materia disponible")
    print("3. Inscribir estudiante a materia")
    print("4. Registrar calificación")
    print("5. Ver materias comunes entre estudiantes")
    print("6. Ver materias diferentes entre estudiantes")
    print("7. Ver reporte de estudiante")
    print("8. Ver reporte completo del sistema")
    print("9. Ver estudiantes por materia")
    print("10. Ver mejor estudiante en materia")
    print("11. Eliminar estudiante")
    print("12. Desinscribir estudiante de materia")
    print("0. Salir")
    print("-"*50)

def mostrar_materias_disponibles(sistema):
    print(f"Materias disponibles: {sorted(sistema.materias_disponibles)}")

def mostrar_estudiantes_registrados(sistema):
    if not sistema.estudiantes:
        print("No hay estudiantes registrados")
        return
    print("Estudiantes registrados:")
    for id_est, datos in sistema.estudiantes.items():
        print(f"  {id_est}: {datos['nombre']}")

def ejecutar_menu():
    sistema = SistemaGestionEstudiantes()
    
    while True:
        try:
            mostrar_menu()
            print("Opciones disponibles:")
            print("1: Registrar estudiante | 2: Agregar materia | 3: Inscribir estudiante")
            print("4: Registrar calificación | 5: Materias comunes | 6: Materias diferentes")
            print("7: Reporte estudiante | 8: Reporte completo | 9: Estudiantes por materia")
            print("10: Mejor estudiante | 11: Eliminar estudiante | 12: Desinscribir | 0: Salir")
            opcion = input("Seleccione una opción: ").strip()
            
            if opcion == "1":
                try:
                    id_estudiante = input("Ingrese ID del estudiante: ").strip()
                    nombre = input("Ingrese nombre del estudiante: ").strip()
                    if sistema.registrar_estudiante(id_estudiante, nombre):
                        print("Estudiante registrado exitosamente")
                    else:
                        print("Error: No se pudo registrar el estudiante")
                except Exception as e:
                    print(f"Error al registrar estudiante: {e}")
            
            elif opcion == "2":
                try:
                    materia = input("Ingrese nombre de la nueva materia: ").strip()
                    sistema.agregar_materia_disponible(materia)
                    print("Materia agregada exitosamente")
                except Exception as e:
                    print(f"Error al agregar materia: {e}")
            
            elif opcion == "3":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id_estudiante = input("Ingrese ID del estudiante: ").strip()
                    mostrar_materias_disponibles(sistema)
                    materia = input("Ingrese nombre de la materia: ").strip()
                    if sistema.inscribir_estudiante_materia(id_estudiante, materia):
                        print("Estudiante inscrito exitosamente")
                    else:
                        print("Error: No se pudo inscribir al estudiante")
                except Exception as e:
                    print(f"Error al inscribir estudiante: {e}")
            
            elif opcion == "4":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id_estudiante = input("Ingrese ID del estudiante: ").strip()
                    estudiante = sistema.estudiantes.get(id_estudiante)
                    if estudiante:
                        print(f"Materias de {estudiante['nombre']}: {sorted(estudiante['materias'])}")
                        materia = input("Ingrese nombre de la materia: ").strip()
                        try:
                            nota = float(input("Ingrese la calificación (0-100): "))
                            if sistema.registrar_calificacion(id_estudiante, materia, nota):
                                print("Calificación registrada exitosamente")
                            else:
                                print("Error: No se pudo registrar la calificación")
                        except ValueError:
                            print("Error: Ingrese un número válido para la calificación")
                    else:
                        print("Estudiante no encontrado")
                except Exception as e:
                    print(f"Error al registrar calificación: {e}")
            
            elif opcion == "5":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id1 = input("Ingrese ID del primer estudiante: ").strip()
                    id2 = input("Ingrese ID del segundo estudiante: ").strip()
                    materias_comunes = sistema.obtener_materias_comunes(id1, id2)
                    if materias_comunes:
                        print(f"Materias comunes: {sorted(materias_comunes)}")
                    else:
                        print("No tienen materias en común")
                except Exception as e:
                    print(f"Error al buscar materias comunes: {e}")
            
            elif opcion == "6":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id1 = input("Ingrese ID del primer estudiante: ").strip()
                    id2 = input("Ingrese ID del segundo estudiante: ").strip()
                    solo_est1, solo_est2 = sistema.obtener_materias_diferentes(id1, id2)
                    est1 = sistema.estudiantes.get(id1)
                    est2 = sistema.estudiantes.get(id2)
                    if est1 and est2:
                        print(f"Solo {est1['nombre']}: {sorted(solo_est1)}")
                        print(f"Solo {est2['nombre']}: {sorted(solo_est2)}")
                    else:
                        print("Uno o ambos estudiantes no existen")
                except Exception as e:
                    print(f"Error al buscar materias diferentes: {e}")
            
            elif opcion == "7":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id_estudiante = input("Ingrese ID del estudiante: ").strip()
                    reporte = sistema.generar_reporte_estudiante(id_estudiante)
                    if reporte:
                        print(f"\nReporte de {reporte['nombre']} (ID: {reporte['id']})")
                        print(f"Materias inscritas: {reporte['total_materias']}")
                        print(f"Promedio general: {reporte['promedio_general']:.2f}")
                        print("Calificaciones por materia:")
                        for materia, datos in reporte['calificaciones'].items():
                            print(f"  {materia}: {datos['notas']} (Promedio: {datos['promedio']:.2f})")
                    else:
                        print("Estudiante no encontrado")
                except Exception as e:
                    print(f"Error al generar reporte de estudiante: {e}")
            
            elif opcion == "8":
                try:
                    reporte = sistema.generar_reporte_completo()
                    print(f"\nTotal de estudiantes: {reporte['total_estudiantes']}")
                    print(f"Total de materias disponibles: {reporte['total_materias_disponibles']}")
                    print(f"Materias con estudiantes inscritos: {reporte['materias_con_estudiantes']}")
                    
                    if reporte['estadisticas_materias']:
                        print("\nEstadísticas por materia:")
                        for materia, cantidad in reporte['estadisticas_materias'].items():
                            print(f"  {materia}: {cantidad} estudiante(s)")
                    
                    if reporte['materias_sin_estudiantes']:
                        print(f"\nMaterias sin estudiantes: {reporte['materias_sin_estudiantes']}")
                except Exception as e:
                    print(f"Error al generar reporte completo: {e}")
            
            elif opcion == "9":
                try:
                    mostrar_materias_disponibles(sistema)
                    materia = input("Ingrese nombre de la materia: ").strip()
                    estudiantes = sistema.obtener_estudiantes_por_materia(materia)
                    if estudiantes:
                        print(f"\nEstudiantes en {materia}:")
                        for est in estudiantes:
                            promedio = sum(est['calificaciones']) / len(est['calificaciones']) if est['calificaciones'] else 0
                            print(f"  {est['nombre']} (ID: {est['id']}) - Promedio: {promedio:.2f}")
                    else:
                        print("No hay estudiantes inscritos en esta materia o la materia no existe")
                except Exception as e:
                    print(f"Error al buscar estudiantes por materia: {e}")
            
            elif opcion == "10":
                try:
                    mostrar_materias_disponibles(sistema)
                    materia = input("Ingrese nombre de la materia: ").strip()
                    mejor = sistema.obtener_mejor_estudiante_materia(materia)
                    if mejor:
                        promedio = sum(mejor['calificaciones']) / len(mejor['calificaciones'])
                        print(f"\nMejor estudiante en {materia}:")
                        print(f"  {mejor['nombre']} (ID: {mejor['id']}) - Promedio: {promedio:.2f}")
                    else:
                        print("No hay estudiantes con calificaciones en esta materia")
                except Exception as e:
                    print(f"Error al buscar mejor estudiante: {e}")
            
            elif opcion == "11":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id_estudiante = input("Ingrese ID del estudiante a eliminar: ").strip()
                    if sistema.eliminar_estudiante(id_estudiante):
                        print("Estudiante eliminado exitosamente")
                    else:
                        print("Error: Estudiante no encontrado")
                except Exception as e:
                    print(f"Error al eliminar estudiante: {e}")
            
            elif opcion == "12":
                try:
                    mostrar_estudiantes_registrados(sistema)
                    id_estudiante = input("Ingrese ID del estudiante: ").strip()
                    estudiante = sistema.estudiantes.get(id_estudiante)
                    if estudiante:
                        print(f"Materias de {estudiante['nombre']}: {sorted(estudiante['materias'])}")
                        materia = input("Ingrese materia a desinscribir: ").strip()
                        if sistema.desinscribir_estudiante_materia(id_estudiante, materia):
                            print("Estudiante desinscrito exitosamente")
                        else:
                            print("Error: No se pudo desinscribir al estudiante")
                    else:
                        print("Estudiante no encontrado")
                except Exception as e:
                    print(f"Error al desinscribir estudiante: {e}")
            
            elif opcion == "0":
                print("Saliendo del sistema...")
                break
            
            else:
                print("Opción no válida, intente nuevamente")
        
        except KeyboardInterrupt:
            print("\n\nSaliendo del sistema...")
            break
        except Exception as e:
            print(f"Error inesperado: {e}")
            print("Intente nuevamente")
        
        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    ejecutar_menu()