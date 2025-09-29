import os
juegos = []

def clear_screen():
  os.system("cls" if os.name == "nt" else "clear")
  
def menu():
  print("Bienvenido a tu sistema de colección personal de videojuegos! ¿Qué deseas hacer?")
  print("1. Ingresar un nuevo juego")
  print("2. Ver mis juegos")
  print("3. Marcar juego como completado")
  print("4. Mostrar estadísticas de mi colección")
  print("5. Salir")
  try:
    choice = int(input("Ingrese la opción que desea: "))
    return choice
  except ValueError:
    print("Debes ingresar un número válido")
    return 0

def add_game():
  name = input("Ingrese el nombre del juego")
  genre = input("Ingrese el genero del videojuego")
  state_input = input("¿Este juego lo has completado? (s/n): ").strip().lower()
  state = True if state_input == "s" else False
  game = (name, genre, state)
  juegos.append(game)
  state_print = "Completado" if state else "Pendiente"
  print(f"{name} agregado a la colección como {state_print}.")
  
def view_games():
  if not juegos:
    print("La lista de videjuegos está vacía.")
    return
  for i, (name, genre, state) in enumerate(juegos, 1):
    estado = "✓" if state else "✗"
    print(f"{i}. {name} ({genre}) [{estado}]")
  
def complete_game():
  if not juegos:
      print("No hay juegos en la lista")
      return
  view_games()
  try:
    indice = int(input("Ingrese el número del juego a macar como completado: ")) - 1
    if indice < 0 or indice >= len(juegos):
      print("Número inválido.")
      return
    name, genre, _ = juegos[indice]
    juegos[indice] = (name, genre, True)
    print(f"{name} ahora está marcado como completado")
  except ValueError:
    print("Ingrese un número válido")

def show_stats():
  if not juegos:
    print("La lista de videojuegos esta vacía")
    return  
  total = len(juegos)
  completed = 0
  for _,_, state in juegos:
    if state:
      completados +=1
  pendientes = total - completed
  print(f"Total de juegos: {total}")
  print(f"Completados: {completed}")
  print(f"Pendientes:{pendientes}")

def main():
  running = True
  while running:
    clear_screen()
    choice = menu()
    
    if choice ==1:
      clear_screen()
      add_game()
    elif choice ==2:
      clear_screen()
      view_games()
    elif choice == 3:
      clear_screen()
      complete_game()
    elif choice == 4:
      clear_screen()
      show_stats()
    elif choice == 5:
      print("Saliendo del sistema, hasta pronto!")
      running = False
    else:
      print("Opción inválida")
    
    input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
  main()