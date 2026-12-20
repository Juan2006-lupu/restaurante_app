# Sistema Basico de Gestion de Restaurante (POO en Python)

- **Estudiante:** Juan David Lupu Villa
- **Asignatura:** Programacion Orientada a Objetos (Semana 4)

## Descripcion del sistema
Proyecto modular en Python que modela un restaurante basico aplicando Programacion Orientada a Objetos: clases de dominio (`Producto` y `Cliente`), servicio de gestion (`Restaurante`) y ejecucion centralizada en `main.py`.

## Estructura del proyecto
- `modelos/producto.py`: clase `Producto` con constructor, control de disponibilidad y `__str__()`.
- `modelos/cliente.py`: clase `Cliente` con asignacion de mesa, registro de consumos, calculo de total y `__str__()`.
- `servicios/restaurante.py`: clase `Restaurante` para administrar productos, clientes y pedidos.
- `main.py`: punto de arranque que instancia objetos, ejecuta operaciones y muestra resultados en consola.

## Reflexion sobre modularidad y separacion de responsabilidades
Separar entidades en `modelos/`, logica de gestion en `servicios/` y el flujo de prueba en `main.py` reduce el acoplamiento, facilita el mantenimiento y permite reutilizar clases sin duplicar codigo.
