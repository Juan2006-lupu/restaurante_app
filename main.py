from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    restaurante = Restaurante("Restaurante Santa Rosa")

    tigrillo = Producto("P01", "Tigrillo", 4.50, disponible=True)
    jugo = Producto("P02", "Jugo de naranja", 1.50, disponible=True)
    encebollado = Producto("P03", "Encebollado", 5.00, disponible=False)

    restaurante.registrar_producto(tigrillo)
    restaurante.registrar_producto(jugo)
    restaurante.registrar_producto(encebollado)

    cliente1 = Cliente("0701112233", "Juan David Lupu Villa", mesa=3)
    cliente2 = Cliente("0704445566", "Ana Lucia Vera", mesa=1)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    restaurante.registrar_pedido("0701112233", "P01", 1)
    restaurante.registrar_pedido("0701112233", "P02", 2)
    restaurante.registrar_pedido("0704445566", "P02", 1)

    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
