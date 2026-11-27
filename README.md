# Software FJ - Sistema Integral de Gestion de Clientes, Servicios y Reservas

**UNAD - Programacion (213023) - Fase 4 - Practicas simuladas**

Aplicacion orientada a objetos en Python 3.9+ (sin bases de datos, sin librerias externas) que gestiona
clientes, servicios y reservas, con manejo avanzado de excepciones y registro de eventos en un archivo de logs.

## Ejecucion

```bash
python main.py                        # simulacion de 26 operaciones (validas e invalidas)
python -m unittest discover tests     # pruebas unitarias
```

El archivo `logs/software_fj.log` se genera/actualiza en cada ejecucion.

## Estructura

```
software-fj/
|-- main.py                  # punto de entrada
|-- software_fj/
|   |-- excepciones.py       # excepciones personalizadas
|   |-- logger.py            # configuracion del log en archivo
|   |-- entidad.py           # clase abstracta EntidadBase
|   |-- cliente.py           # Cliente (encapsulacion + validaciones)
|   |-- servicios.py         # Servicio (abstracta) + ReservaSala, AlquilerEquipo, AsesoriaEspecializada
|   |-- reserva.py           # Reserva (confirmar, cancelar, procesar)
|   |-- gestor.py            # GestorSistema (listas internas, errores controlados)
|   `-- simulacion.py        # 26 operaciones de demostracion
|-- tests/test_sistema.py
`-- logs/software_fj.log
```

## Requisitos del Anexo 3 y donde se cumplen

| Requisito | Donde |
|---|---|
| Clase abstracta de entidades generales | `EntidadBase` (`entidad.py`) |
| Cliente con validaciones y encapsulacion | `Cliente` (`cliente.py`): atributos privados + `@property` con validacion |
| Servicio abstracto + 3 especializados | `Servicio`, `ReservaSala`, `AlquilerEquipo`, `AsesoriaEspecializada` |
| Polimorfismo / metodos sobrescritos | `calcular_costo`, `describir`, `validar_parametros` en cada subclase |
| Reserva (cliente, servicio, duracion, estado) | `Reserva` + `EstadoReserva` |
| Metodos sobrecargados | `Servicio.calcular_costo_total(horas, impuesto=None, descuento=None)`; Python no tiene sobrecarga nativa, se emula con parametros opcionales y descuento numerico o por codigo |
| Excepciones personalizadas | `excepciones.py` (8 clases) |
| `try/except`, `try/except/else`, `try/except/finally` | `GestorSistema._ejecutar`, `Reserva.procesar`, `Servicio.calcular_costo_total` |
| Encadenamiento (`raise ... from e`) | `Reserva.__init__`, `Servicio.calcular_costo_total` |
| Archivo de logs | `logs/software_fj.log` |
| >= 10 operaciones (validas e invalidas) | `simulacion.py` (26) |

## Trabajo en equipo (sugerencia de reparto para 5 integrantes)

| Integrante | Modulo | Rama sugerida |
|---|---|---|
| 1 | `excepciones.py`, `logger.py` | `feature/excepciones` |
| 2 | `entidad.py`, `cliente.py` | `feature/cliente` |
| 3 | `servicios.py` | `feature/servicios` |
| 4 | `reserva.py`, `gestor.py` | `feature/reservas` |
| 5 | `simulacion.py`, `main.py`, `tests/`, README | `feature/simulacion` |

Cada integrante debe hacer **sus propios commits** desde su cuenta de GitHub.

## Integrantes

- Nombre 1 - codigo
- Nombre 2 - codigo
- Nombre 3 - codigo
- Nombre 4 - codigo
- Nombre 5 - codigo
