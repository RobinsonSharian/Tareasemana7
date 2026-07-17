from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def mostrar_menu():
    print("\n========================================")
    print("         SISTEMA DE RESTAURANTE         ")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")

def ejecutar_sistema():
    servicio_restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-7): ").strip()

        try:
            if opcion == "1":
                print("\n[ Registrar Nuevo Producto ]")
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                
                nuevo_prod = Producto(nombre, categoria, precio)
                servicio_restaurante.registrar_producto(nuevo_prod)

            elif opcion == "2":
                servicio_restaurante.listar_productos()

            elif opcion == "3":
                print("\n[ Buscar Producto ]")
                nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
                servicio_restaurante.buscar_producto(nombre_buscar)

            elif opcion == "4":
                print("\n[ Registrar Nuevo Cliente ]")
                id_cliente = input("Identificador / ID Cliente: ").strip()
                if not id_cliente:
                    print("Error: El ID del cliente no puede estar vacío.")
                    continue
                nombre = input("Nombre completo: ").strip()
                if not nombre:
                    print("Error: El nombre no puede estar vacío.")
                    continue
                correo = input("Correo electrónico: ").strip()
                if not correo:
                    print("Error: El correo no puede estar vacío.")
                    continue
                
                nuevo_cliente = Cliente(nombre, correo, id_cliente)
                servicio_restaurante.registrar_cliente(nuevo_cliente)

            elif opcion == "5":
                servicio_restaurante.listar_clientes()

            elif opcion == "6":
                print("\n[ Buscar Cliente ]")
                id_buscar = input("Ingrese el ID del cliente a buscar: ")
                servicio_restaurante.buscar_cliente(id_buscar)

            elif opcion == "7":
                print("\nGracias por utilizar el Sistema de Restaurante. ¡Hasta pronto!")
                break
            else:
                print("Opción no válida. Por favor, intente de nuevo.")
        
        except ValueError as err:
            print(f"❌ Error de validación: {err}")
        except Exception as e:
            print(f"❌ Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    ejecutar_sistema()