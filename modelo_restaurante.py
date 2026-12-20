class Restaurante:
    """Representa un restaurante como modelo básico de POO."""

    def __init__(self, nombre: str, ubicacion: str, capacidad_mesas: int, abierto: bool = False):
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.capacidad_mesas = capacidad_mesas
        self.abierto = abierto

    def cambiar_estado(self, nuevo_estado: bool) -> None:
        self.abierto = nuevo_estado

    def resumen_operativo(self) -> str:
        estado = "Abierto" if self.abierto else "Cerrado"
        return (
            f"Restaurante: {self.nombre} | Ubicación: {self.ubicacion} | "
            f"Mesas: {self.capacidad_mesas} | Estado: {estado}"
        )


if __name__ == "__main__":
    local_santa_rosa = Restaurante("Sabor Amazónico", "Santa Rosa, El Oro", 18, False)
    local_puyo = Restaurante("Fogón del Puyo", "Puyo, Pastaza", 24, True)

    local_santa_rosa.cambiar_estado(True)

    print(local_santa_rosa.resumen_operativo())
    print(local_puyo.resumen_operativo())
    