class Cliente:
    """Representa un cliente que realiza o consume pedidos."""

    def __init__(self, cedula: str, nombre: str, mesa: int | None = None):
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.consumos = []

    def asignar_mesa(self, numero_mesa: int) -> None:
        """Asigna un numero de mesa al cliente."""
        self.mesa = numero_mesa

    def agregar_consumo(self, producto, cantidad: int = 1) -> None:
        """Registra un producto y su cantidad en el consumo del cliente."""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        self.consumos.append((producto, cantidad))

    def calcular_total(self) -> float:
        """Calcula el total acumulado del cliente."""
        return sum(producto.precio * cantidad for producto, cantidad in self.consumos)

    def __str__(self) -> str:
        mesa_txt = f"Mesa {self.mesa}" if self.mesa is not None else "Sin mesa"
        return f"{self.nombre} (CI: {self.cedula}) | {mesa_txt} | Total: ${self.calcular_total():.2f}"
