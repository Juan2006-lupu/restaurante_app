from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Gestiona productos, clientes y pedidos del restaurante."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: dict[str, Producto] = {}
        self.clientes: dict[str, Cliente] = {}

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega un producto al catalogo."""
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes[cliente.cedula] = cliente

    def registrar_pedido(self, cedula: str, codigo_producto: str, cantidad: int = 1) -> None:
        """Asocia un producto disponible al consumo de un cliente."""
        if cedula not in self.clientes:
            raise KeyError(f"Cliente {cedula} no registrado.")
        if codigo_producto not in self.productos:
            raise KeyError(f"Producto {codigo_producto} no registrado.")

        producto = self.productos[codigo_producto]
        if not producto.disponible:
            raise ValueError(f"El producto '{producto.nombre}' no esta disponible.")

        self.clientes[cedula].agregar_consumo(producto, cantidad)

    def mostrar_menu(self) -> None:
        """Muestra en consola los productos registrados."""
        print(f"\n--- Menu: {self.nombre} ---")
        for prod in self.productos.values():
            print(f"  {prod}")

    def mostrar_clientes(self) -> None:
        """Muestra en consola los clientes y el detalle de sus pedidos."""
        print(f"\n--- Clientes y cuentas: {self.nombre} ---")
        for cli in self.clientes.values():
            print(f"  {cli}")
            for prod, cant in cli.consumos:
                print(f"    - {cant} x {prod.nombre} (${prod.precio * cant:.2f})")
