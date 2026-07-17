from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self._productos = []
        self._clientes = []

    # Métodos para Productos
    def registrar_producto(self, producto: Producto):
        self._productos.append(producto)
        print(f"✔ Producto '{producto.nombre}' registrado con éxito.")

    def listar_productos(self):
        if not self._productos:
            print("No hay productos registrados en el restaurante.")
            return
        print("\n--- LISTA DE PRODUCTOS ---")
        for prod in self._productos:
            prod.mostrar_informacion()

    def buscar_producto(self, nombre: str):
        encontrados = [p for p in self._productos if nombre.lower() in p.nombre.lower()]
        if not encontrados:
            print(f"No se encontró ningún producto que coincida con '{nombre}'.")
            return
        print(f"\nResultados para '{nombre}':")
        for prod in encontrados:
            prod.mostrar_informacion()

    # Métodos para Clientes
    def registrar_cliente(self, cliente: Cliente):
        self._clientes.append(cliente)
        print(f"✔ Cliente '{cliente.nombre}' registrado con éxito.")

    def listar_clientes(self):
        if not self._clientes:
            print("No hay clientes registrados en el sistema.")
            return
        print("\n--- LISTA DE CLIENTES ---")
        for cli in self._clientes:
            cli.mostrar_informacion()

    def buscar_cliente(self, id_cliente: str):
        encontrados = [c for c in self._clientes if id_cliente.lower() == c.id_cliente.lower()]
        if not encontrados:
            print(f"No se encontró ningún cliente con el ID '{id_cliente}'.")
            return
        for cli in encontrados:
            cli.mostrar_informacion()