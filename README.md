# Software FJ · Sistema Integral de Gestión de Clientes, Servicios y Reservas

**UNAD · Programación (213023) · Fase 4 – Prácticas simuladas**

Aplicación orientada a objetos en Python 3.9+ (sin bases de datos, sin librerías externas) que gestiona
clientes, servicios y reservas, con manejo avanzado de excepciones y registro de eventos en un archivo de logs.

## Ejecución

```bash
python main.py                        # simulación de 26 operaciones (válidas e inválidas)
python -m unittest discover tests     # pruebas unitarias
```

El archivo `logs/software_fj.log` se genera/actualiza en cada ejecución.

## Estructura

```
software-fj/
├── main.py                  # punto de entrada
├── software_fj/
│   ├── excepciones.py       # excepciones personalizadas
│   ├── logger.py            # configuración del log en archivo
│   ├── entidad.py           # clase abstracta EntidadBase
│   ├── cliente.py           # Cliente (encapsulación + validaciones)
│   ├── servicios.py         # Servicio (abstracta) + ReservaSala, AlquilerEquipo, AsesoriaEspecializada
│   ├── reserva.py           # Reserva (confirmar, cancelar, procesar)
│   ├── gestor.py            # GestorSistema (listas internas, errores controlados)
│   └── simulacion.py        # 26 operaciones de demostración
├── tests/test_sistema.py
└── logs/software_fj.log
```

## Requisitos del Anexo 3 y dónde se cumplen

| Requisito | Dónde |
|---|---|
| Clase abstracta de entidades generales | `EntidadBase` (`entidad.py`) |
| Cliente con validaciones y encapsulación | `Cliente` (`cliente.py`): atributos privados + `@property` con validación |
| Servicio abstracto + 3 especializados | `Servicio`, `ReservaSala`, `AlquilerEquipo`, `AsesoriaEspecializada` |
| Polimorfismo / métodos sobrescritos | `calcular_costo`, `describir`, `validar_parametros` en cada subclase |
| Reserva (cliente, servicio, duración, estado) | `Reserva` + `EstadoReserva` |
| Métodos sobrecargados | `Servicio.calcular_costo_total(horas, impuesto=None, descuento=None)`; Python no tiene sobrecarga nativa, se emula con parámetros opcionales y descuento numérico o por código |
| Excepciones personalizadas | `excepciones.py` (8 clases) |
| `try/except`, `try/except/else`, `try/except/finally` | `GestorSistema._ejecutar`, `Reserva.procesar`, `Servicio.calcular_costo_total` |
| Encadenamiento (`raise ... from e`) | `Reserva.__init__`, `Servicio.calcular_costo_total` |
| Archivo de logs | `logs/software_fj.log` |
| ≥ 10 operaciones (válidas e inválidas) | `simulacion.py` (26) |

## Trabajo en equipo (sugerencia de reparto para 5 integrantes)

| Integrante | Módulo | Rama sugerida |
|---|---|---|
| 1 | `excepciones.py`, `logger.py` | `feature/excepciones` |
| 2 | `entidad.py`, `cliente.py` | `feature/cliente` |
| 3 | `servicios.py` | `feature/servicios` |
| 4 | `reserva.py`, `gestor.py` | `feature/reservas` |
| 5 | `simulacion.py`, `main.py`, `tests/`, README | `feature/simulacion` |

Cada integrante debe hacer **sus propios commits** desde su cuenta de GitHub.

## Integrantes

- Nombre 1 – código
- Nombre 2 – código
- Nombre 3 – código
- Nombre 4 – código
- Nombre 5 – código
