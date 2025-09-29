class SistemaGestionBiblioteca:
    
    def __init__(self):
        self.usuarios = {}
        self.libros = {}
        self.generos_disponibles = {
            "Ficción", "No Ficción", "Fantasía", "Ciencia Ficción",
            "Romance", "Terror", "Misterio", "Historia", "Biografía",
            "Aventura", "Drama", "Poesía"
        }
        self.prestamos_activos = {}
    
    def registrar_usuario(self, cedula, nombre, generos_favoritos=None):
        if cedula in self.usuarios:
            return False
        
        if generos_favoritos is None:
            generos_favoritos = set()
        
        generos_validos = set()
        for genero in generos_favoritos:
            if genero in self.generos_disponibles:
                generos_validos.add(genero)
        
        self.usuarios.setdefault(cedula, {
            'nombre': nombre,
            'generos_favoritos': generos_validos,
            'historial': []
        })
        return True
    
    def agregar_libro(self, codigo, titulo, autor, genero):
        if codigo in self.libros:
            return False
        
        if genero not in self.generos_disponibles:
            return False
        
        self.libros.setdefault(codigo, {
            'titulo': titulo,
            'autor': autor,
            'genero': genero,
            'disponible': True
        })
        return True
    
    def agregar_genero_disponible(self, nuevo_genero):
        self.generos_disponibles.add(nuevo_genero)
    
    def actualizar_generos_usuario(self, cedula, nuevos_generos):
        usuario = self.usuarios.get(cedula)
        if not usuario:
            return False
        
        generos_validos = set()
        for genero in nuevos_generos:
            if genero in self.generos_disponibles:
                generos_validos.add(genero)
        
        usuario['generos_favoritos'].update(generos_validos)
        return True
    
    def prestar_libro(self, cedula, codigo):
        usuario = self.usuarios.get(cedula)
        libro = self.libros.get(codigo)
        
        if not usuario or not libro:
            return False
        
        if not libro['disponible']:
            return False
        
        libro['disponible'] = False
        
        prestamo = {
            'codigo': codigo,
            'titulo': libro['titulo'],
            'autor': libro['autor'],
            'genero': libro['genero']
        }
        
        usuario['historial'].append(prestamo)
        
        self.prestamos_activos[codigo] = {
            'cedula': cedula,
            'nombre_usuario': usuario['nombre']
        }
        
        return True
    
    def devolver_libro(self, codigo):
        libro = self.libros.get(codigo)
        
        if not libro:
            return False
        
        if libro['disponible']:
            return False
        
        libro['disponible'] = True
        
        if codigo in self.prestamos_activos:
            del self.prestamos_activos[codigo]
        
        return True
    
    def recomendar_libros(self, cedula):
        usuario = self.usuarios.get(cedula)
        if not usuario:
            return []
        
        recomendaciones = []
        generos_usuario = usuario['generos_favoritos']
        
        for codigo, libro in self.libros.items():
            if libro['genero'] in generos_usuario and libro['disponible']:
                recomendaciones.append({
                    'codigo': codigo,
                    'titulo': libro['titulo'],
                    'autor': libro['autor'],
                    'genero': libro['genero']
                })
        
        return recomendaciones
    
    def obtener_generos_comunes(self, cedula1, cedula2):
        user1 = self.usuarios.get(cedula1)
        user2 = self.usuarios.get(cedula2)
        
        if not user1 or not user2:
            return set()
        
        return user1['generos_favoritos'] & user2['generos_favoritos']
    
    def obtener_generos_unicos(self, cedula1, cedula2):
        user1 = self.usuarios.get(cedula1)
        user2 = self.usuarios.get(cedula2)
        
        if not user1 or not user2:
            return set()
        
        return user1['generos_favoritos'] ^ user2['generos_favoritos']
    
    def verificar_subconjunto_generos(self, cedula, generos_buscar):
        usuario = self.usuarios.get(cedula)
        if not usuario:
            return False
        
        generos_set = set(generos_buscar)
        return generos_set <= usuario['generos_favoritos']
    
    def obtener_historial_usuario(self, cedula):
        usuario = self.usuarios.get(cedula)
        if not usuario:
            return None
        
        return {
            'nombre': usuario['nombre'],
            'cedula': cedula,
            'total_prestamos': len(usuario['historial']),
            'historial': usuario['historial'],
            'generos_favoritos': list(usuario['generos_favoritos'])
        }
    
    def obtener_libros_disponibles(self):
        disponibles = []
        for codigo, libro in self.libros.items():
            if libro['disponible']:
                disponibles.append({
                    'codigo': codigo,
                    'titulo': libro['titulo'],
                    'autor': libro['autor'],
                    'genero': libro['genero']
                })
        return disponibles
    
    def obtener_libros_prestados(self):
        prestados = []
        for codigo, libro in self.libros.items():
            if not libro['disponible']:
                info_prestamo = self.prestamos_activos.get(codigo, {})
                prestados.append({
                    'codigo': codigo,
                    'titulo': libro['titulo'],
                    'autor': libro['autor'],
                    'genero': libro['genero'],
                    'prestado_a': info_prestamo.get('nombre_usuario', 'Desconocido')
                })
        return prestados
    
    def buscar_libros_por_genero(self, genero):
        if genero not in self.generos_disponibles:
            return []
        
        libros_genero = []
        for codigo, libro in self.libros.items():
            if libro['genero'] == genero:
                libros_genero.append({
                    'codigo': codigo,
                    'titulo': libro['titulo'],
                    'autor': libro['autor'],
                    'disponible': libro['disponible']
                })
        return libros_genero
    
    def buscar_libros_por_autor(self, autor):
        libros_autor = []
        for codigo, libro in self.libros.items():
            if autor.lower() in libro['autor'].lower():
                libros_autor.append({
                    'codigo': codigo,
                    'titulo': libro['titulo'],
                    'genero': libro['genero'],
                    'disponible': libro['disponible']
                })
        return libros_autor
    
    def obtener_usuarios_por_genero(self, genero):
        usuarios_genero = []
        for cedula, usuario in self.usuarios.items():
            if genero in usuario['generos_favoritos']:
                usuarios_genero.append({
                    'cedula': cedula,
                    'nombre': usuario['nombre'],
                    'total_prestamos': len(usuario['historial'])
                })
        return usuarios_genero
    
    def generar_estadisticas_generales(self):
        total_libros = len(self.libros)
        libros_disponibles = sum(1 for libro in self.libros.values() if libro['disponible'])
        libros_prestados = total_libros - libros_disponibles
        
        generos_en_uso = set()
        for libro in self.libros.values():
            generos_en_uso.add(libro['genero'])
        
        total_prestamos = sum(len(usuario['historial']) for usuario in self.usuarios.values())
        
        return {
            'total_usuarios': len(self.usuarios),
            'total_libros': total_libros,
            'libros_disponibles': libros_disponibles,
            'libros_prestados': libros_prestados,
            'total_generos': len(self.generos_disponibles),
            'generos_en_uso': len(generos_en_uso),
            'total_prestamos_historico': total_prestamos
        }
    
    def generar_reporte_completo(self):
        estadisticas = self.generar_estadisticas_generales()
        
        reporte = {
            'estadisticas': estadisticas,
            'usuarios': {},
            'libros_disponibles': self.obtener_libros_disponibles(),
            'libros_prestados': self.obtener_libros_prestados()
        }
        
        for cedula, usuario in self.usuarios.items():
            reporte['usuarios'][cedula] = {
                'nombre': usuario['nombre'],
                'generos_favoritos': list(usuario['generos_favoritos']),
                'total_prestamos': len(usuario['historial'])
            }
        
        return reporte
    
    def eliminar_usuario(self, cedula):
        usuario = self.usuarios.get(cedula)
        if not usuario:
            return False
        
        tiene_prestamos_activos = False
        for codigo, info in self.prestamos_activos.items():
            if info['cedula'] == cedula:
                tiene_prestamos_activos = True
                break
        
        if tiene_prestamos_activos:
            return False
        
        del self.usuarios[cedula]
        return True
    
    def eliminar_libro(self, codigo):
        libro = self.libros.get(codigo)
        if not libro:
            return False
        
        if not libro['disponible']:
            return False
        
        del self.libros[codigo]
        return True


def mostrar_menu():
    print("\n" + "="*60)
    print("SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("="*60)
    print("USUARIOS:")
    print("1. Registrar usuario")
    print("2. Actualizar géneros favoritos de usuario")
    print("3. Ver historial de usuario")
    print("4. Eliminar usuario")
    print("\nLIBROS:")
    print("5. Agregar libro")
    print("6. Ver libros disponibles")
    print("7. Buscar libros por género")
    print("8. Buscar libros por autor")
    print("9. Eliminar libro")
    print("\nPRÉSTAMOS:")
    print("10. Prestar libro")
    print("11. Devolver libro")
    print("12. Ver libros prestados")
    print("\nRECOMENDACIONES Y ANÁLISIS:")
    print("13. Recomendar libros a usuario")
    print("14. Ver géneros comunes entre usuarios")
    print("15. Ver géneros únicos entre usuarios")
    print("16. Verificar si usuario tiene géneros específicos")
    print("\nREPORTES:")
    print("17. Ver usuarios que leen un género")
    print("18. Ver estadísticas generales")
    print("19. Generar reporte completo")
    print("\nOTROS:")
    print("20. Agregar nuevo género")
    print("0. Salir")
    print("-"*60)

def mostrar_usuarios_registrados(sistema):
    if not sistema.usuarios:
        print("No hay usuarios registrados")
        return
    print("\nUsuarios registrados:")
    for cedula, datos in sistema.usuarios.items():
        print(f"  {cedula}: {datos['nombre']} - Géneros: {datos['generos_favoritos']}")

def mostrar_generos_disponibles(sistema):
    print(f"\nGéneros disponibles: {sorted(sistema.generos_disponibles)}")

def mostrar_libros_sistema(sistema):
    if not sistema.libros:
        print("No hay libros en el sistema")
        return
    print("\nLibros en el sistema:")
    for codigo, libro in sistema.libros.items():
        estado = "Disponible" if libro['disponible'] else "Prestado"
        print(f"  {codigo}: {libro['titulo']} - {libro['autor']} [{libro['genero']}] - {estado}")

def ejecutar_menu():
    sistema = SistemaGestionBiblioteca()
    
    while True:
        try:
            mostrar_menu()
            print("\nOpciones rápidas:")
            print("1-4: Usuarios | 5-9: Libros | 10-12: Préstamos")
            print("13-16: Análisis | 17-19: Reportes | 20: Géneros | 0: Salir")
            opcion = input("Seleccione una opción: ").strip()
            
            if opcion == "1":
                try:
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    nombre = input("Ingrese nombre del usuario: ").strip()
                    mostrar_generos_disponibles(sistema)
                    generos_input = input("Ingrese géneros favoritos separados por coma (opcional): ").strip()
                    
                    generos = set()
                    if generos_input:
                        generos = {g.strip() for g in generos_input.split(",")}
                    
                    if sistema.registrar_usuario(cedula, nombre, generos):
                        print("Usuario registrado exitosamente")
                    else:
                        print("Error: No se pudo registrar el usuario (puede que ya exista)")
                except Exception as e:
                    print(f"Error al registrar usuario: {e}")
            
            elif opcion == "2":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    mostrar_generos_disponibles(sistema)
                    generos_input = input("Ingrese nuevos géneros separados por coma: ").strip()
                    
                    nuevos_generos = {g.strip() for g in generos_input.split(",")}
                    
                    if sistema.actualizar_generos_usuario(cedula, nuevos_generos):
                        print("Géneros actualizados exitosamente")
                    else:
                        print("Error: Usuario no encontrado")
                except Exception as e:
                    print(f"Error al actualizar géneros: {e}")
            
            elif opcion == "3":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    historial = sistema.obtener_historial_usuario(cedula)
                    
                    if historial:
                        print(f"\nHistorial de {historial['nombre']} (Cédula: {historial['cedula']})")
                        print(f"Total de préstamos: {historial['total_prestamos']}")
                        print(f"Géneros favoritos: {historial['generos_favoritos']}")
                        
                        if historial['historial']:
                            print("\nPréstamos realizados:")
                            for i, prestamo in enumerate(historial['historial'], 1):
                                print(f"  {i}. {prestamo['titulo']} - {prestamo['autor']}")
                                print(f"     Género: {prestamo['genero']} | Fecha: {prestamo['fecha_prestamo']}")
                        else:
                            print("No tiene préstamos registrados")
                    else:
                        print("Usuario no encontrado")
                except Exception as e:
                    print(f"Error al obtener historial: {e}")
            
            elif opcion == "4":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario a eliminar: ").strip()
                    
                    if sistema.eliminar_usuario(cedula):
                        print("Usuario eliminado exitosamente")
                    else:
                        print("Error: No se pudo eliminar (usuario no existe o tiene préstamos activos)")
                except Exception as e:
                    print(f"Error al eliminar usuario: {e}")
            
            elif opcion == "5":
                try:
                    try:
                        codigo = int(input("Ingrese código del libro (número): "))
                    except ValueError:
                        print("Error: El código debe ser un número")
                        continue
                    
                    titulo = input("Ingrese título del libro: ").strip()
                    autor = input("Ingrese autor del libro: ").strip()
                    mostrar_generos_disponibles(sistema)
                    genero = input("Ingrese género del libro: ").strip()
                    
                    if sistema.agregar_libro(codigo, titulo, autor, genero):
                        print("Libro agregado exitosamente")
                    else:
                        print("Error: No se pudo agregar el libro (código duplicado o género inválido)")
                except Exception as e:
                    print(f"Error al agregar libro: {e}")
            
            elif opcion == "6":
                try:
                    disponibles = sistema.obtener_libros_disponibles()
                    if disponibles:
                        print(f"\nLibros disponibles ({len(disponibles)}):")
                        for libro in disponibles:
                            print(f"  [{libro['codigo']}] {libro['titulo']} - {libro['autor']} ({libro['genero']})")
                    else:
                        print("No hay libros disponibles")
                except Exception as e:
                    print(f"Error al obtener libros disponibles: {e}")
            
            elif opcion == "7":
                try:
                    mostrar_generos_disponibles(sistema)
                    genero = input("Ingrese género a buscar: ").strip()
                    libros = sistema.buscar_libros_por_genero(genero)
                    
                    if libros:
                        print(f"\nLibros de género '{genero}' ({len(libros)}):")
                        for libro in libros:
                            estado = "Disponible" if libro['disponible'] else "Prestado"
                            print(f"  [{libro['codigo']}] {libro['titulo']} - {libro['autor']} ({estado})")
                    else:
                        print("No hay libros de ese género")
                except Exception as e:
                    print(f"Error al buscar libros: {e}")
            
            elif opcion == "8":
                try:
                    autor = input("Ingrese nombre del autor: ").strip()
                    libros = sistema.buscar_libros_por_autor(autor)
                    
                    if libros:
                        print(f"\nLibros del autor '{autor}' ({len(libros)}):")
                        for libro in libros:
                            estado = "Disponible" if libro['disponible'] else "Prestado"
                            print(f"  [{libro['codigo']}] {libro['titulo']} ({libro['genero']}) - {estado}")
                    else:
                        print("No hay libros de ese autor")
                except Exception as e:
                    print(f"Error al buscar libros por autor: {e}")
            
            elif opcion == "9":
                try:
                    mostrar_libros_sistema(sistema)
                    try:
                        codigo = int(input("Ingrese código del libro a eliminar: "))
                    except ValueError:
                        print("Error: El código debe ser un número")
                        continue
                    
                    if sistema.eliminar_libro(codigo):
                        print("Libro eliminado exitosamente")
                    else:
                        print("Error: No se pudo eliminar (libro no existe o está prestado)")
                except Exception as e:
                    print(f"Error al eliminar libro: {e}")
            
            elif opcion == "10":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    
                    disponibles = sistema.obtener_libros_disponibles()
                    if not disponibles:
                        print("No hay libros disponibles para prestar")
                        continue
                    
                    print(f"\nLibros disponibles ({len(disponibles)}):")
                    for libro in disponibles:
                        print(f"  [{libro['codigo']}] {libro['titulo']} - {libro['autor']}")
                    
                    try:
                        codigo = int(input("Ingrese código del libro a prestar: "))
                    except ValueError:
                        print("Error: El código debe ser un número")
                        continue
                    
                    if sistema.prestar_libro(cedula, codigo):
                        print("Libro prestado exitosamente")
                    else:
                        print("Error: No se pudo prestar el libro (usuario/libro no existe o libro no disponible)")
                except Exception as e:
                    print(f"Error al prestar libro: {e}")
            
            elif opcion == "11":
                try:
                    prestados = sistema.obtener_libros_prestados()
                    if not prestados:
                        print("No hay libros prestados")
                        continue
                    
                    print(f"\nLibros prestados ({len(prestados)}):")
                    for libro in prestados:
                        print(f"  [{libro['codigo']}] {libro['titulo']} - Prestado a: {libro['prestado_a']}")
                    
                    try:
                        codigo = int(input("Ingrese código del libro a devolver: "))
                    except ValueError:
                        print("Error: El código debe ser un número")
                        continue
                    
                    if sistema.devolver_libro(codigo):
                        print("Libro devuelto exitosamente")
                    else:
                        print("Error: No se pudo devolver el libro (libro no existe o ya está disponible)")
                except Exception as e:
                    print(f"Error al devolver libro: {e}")
            
            elif opcion == "12":
                try:
                    prestados = sistema.obtener_libros_prestados()
                    if prestados:
                        print(f"\nLibros prestados ({len(prestados)}):")
                        for libro in prestados:
                            print(f"  [{libro['codigo']}] {libro['titulo']} - {libro['autor']}")
                            print(f"     Prestado a: {libro['prestado_a']} | Fecha: {libro['fecha_prestamo']}")
                    else:
                        print("No hay libros prestados actualmente")
                except Exception as e:
                    print(f"Error al obtener libros prestados: {e}")
            
            elif opcion == "13":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    recomendaciones = sistema.recomendar_libros(cedula)
                    
                    if recomendaciones:
                        print(f"\nLibros recomendados ({len(recomendaciones)}):")
                        for libro in recomendaciones:
                            print(f"  [{libro['codigo']}] {libro['titulo']} - {libro['autor']} ({libro['genero']})")
                    else:
                        print("No hay recomendaciones disponibles (sin géneros favoritos o sin libros)")
                except Exception as e:
                    print(f"Error al recomendar libros: {e}")
            
            elif opcion == "14":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula1 = input("Ingrese cédula del primer usuario: ").strip()
                    cedula2 = input("Ingrese cédula del segundo usuario: ").strip()
                    
                    comunes = sistema.obtener_generos_comunes(cedula1, cedula2)
                    
                    if comunes:
                        print(f"\nGéneros en común: {sorted(comunes)}")
                    else:
                        print("No tienen géneros en común o algún usuario no existe")
                except Exception as e:
                    print(f"Error al buscar géneros comunes: {e}")
            
            elif opcion == "15":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula1 = input("Ingrese cédula del primer usuario: ").strip()
                    cedula2 = input("Ingrese cédula del segundo usuario: ").strip()
                    
                    unicos = sistema.obtener_generos_unicos(cedula1, cedula2)
                    
                    if unicos:
                        print(f"\nGéneros únicos (que solo uno tiene): {sorted(unicos)}")
                    else:
                        print("No hay géneros únicos o algún usuario no existe")
                except Exception as e:
                    print(f"Error al buscar géneros únicos: {e}")
            
            elif opcion == "16":
                try:
                    mostrar_usuarios_registrados(sistema)
                    cedula = input("Ingrese cédula del usuario: ").strip()
                    generos_input = input("Ingrese géneros a verificar separados por coma: ").strip()
                    
                    generos_buscar = [g.strip() for g in generos_input.split(",")]
                    
                    if sistema.verificar_subconjunto_generos(cedula, generos_buscar):
                        print(f"SÍ, el usuario tiene todos los géneros: {generos_buscar}")
                    else:
                        print(f"NO, el usuario no tiene todos los géneros especificados")
                except Exception as e:
                    print(f"Error al verificar géneros: {e}")
            
            elif opcion == "17":
                try:
                    mostrar_generos_disponibles(sistema)
                    genero = input("Ingrese género: ").strip()
                    usuarios = sistema.obtener_usuarios_por_genero(genero)
                    
                    if usuarios:
                        print(f"\nUsuarios que leen '{genero}' ({len(usuarios)}):")
                        for usuario in usuarios:
                            print(f"  {usuario['nombre']} (Cédula: {usuario['cedula']}) - {usuario['total_prestamos']} préstamos")
                    else:
                        print("No hay usuarios interesados en ese género")
                except Exception as e:
                    print(f"Error al buscar usuarios: {e}")
            
            elif opcion == "18":
                try:
                    stats = sistema.generar_estadisticas_generales()
                    print("\n" + "="*50)
                    print("ESTADÍSTICAS GENERALES")
                    print("="*50)
                    print(f"Total de usuarios: {stats['total_usuarios']}")
                    print(f"Total de libros: {stats['total_libros']}")
                    print(f"  - Disponibles: {stats['libros_disponibles']}")
                    print(f"  - Prestados: {stats['libros_prestados']}")
                    print(f"Total de géneros: {stats['total_generos']}")
                    print(f"Géneros con libros: {stats['generos_en_uso']}")
                    print(f"Total de préstamos históricos: {stats['total_prestamos_historico']}")
                except Exception as e:
                    print(f"Error al generar estadísticas: {e}")
            
            elif opcion == "19":
                try:
                    reporte = sistema.generar_reporte_completo()
                    print("\n" + "="*60)