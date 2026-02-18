# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


class Inventario:
    def __init__(self):
        self.archivo = "inventario.txt"
        self.productos = []
        self.cargar()

    def cargar(self):
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 2:
                        self.productos.append(datos)
            print("Inventario cargado.")
        except FileNotFoundError:
            open(self.archivo, "w").close()
            print("Archivo creado.")
        except Exception:
            print("Error al leer el archivo.")

    def guardar(self):
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    f.write(p[0] + "," + p[1] + "\n")
            print("Datos guardados.")
        except PermissionError:
            print("No hay permiso para guardar.")
        except Exception:
            print("Error al guardar.")

    def agregar(self):
        nombre = input("Nombre: ")
        cantidad = input("Cantidad: ")
        self.productos.append([nombre, cantidad])
        self.guardar()
        print("Producto agregado.")


inv = Inventario()

while True:
    print("\n1. Agregar")
    print("2. Salir")
    op = input("Opción: ")

    if op == "1":
        inv.agregar()
    elif op == "2":
        break
    else:
        print("Opción incorrecta.")
