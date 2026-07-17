# Sistema de Gestión - Restaurante App

**Estudiante:** [ROBINSON ENRIQUE SHARIAN PINCHU]  
**Asignatura:** Programación Orientada a Objetos - Semana 7  

## Descripción del Sistema
Este proyecto es un sistema de consola interactivo diseñado en Python bajo el paradigma de la Programación Orientada a Objetos (POO). Permite la gestión interna (registro, listado y búsqueda) de los productos y clientes de un establecimiento de comida de forma dinámica.

## Arquitectura del Proyecto
El software implementa una **arquitectura modular por capas** distribuida de la siguiente manera:
- **`modelos/`**: Capa de datos y entidades de negocio puro (`Producto` y `Cliente`).
- **`servicios/`**: Capa lógica encargada de estructurar las reglas operativas y listas de almacenamiento en memoria (`Restaurante`).
- **`main.py`**: Punto de acceso principal de la aplicación, controlando la interfaz visual por consola y los flujos `input()`.

## Conceptos Avanzados de POO Aplicados
1. **Constructor Tradicional (`__init__`)**: Utilizado en la clase `Producto` para inicializar y forzar la validación de propiedades desde el nacimiento del objeto.
2. **Encapsulamiento y Decoradores (`@property` y `@setter`)**: Implementado en la clase `Producto` para restringir accesos directos e impedir estados anómalos como nombres vacíos o precios negativos ($\le 0$).
3. **Clases de Datos (`@dataclass`)**: Empleado en la clase `Cliente` para optimizar código boilerplate estructurando de forma limpia los atributos de lectura rápido.

## Reflexión sobre la Creación Dinámica de Objetos
La transformación de strings provenientes de la consola (`input()`) hacia instancias complejas en memoria demuestra el verdadero potencial del encapsulamiento. Evita que la aplicación trabaje con variables sueltas ("datos quemados") permitiendo centralizar la lógica, blindar las entradas con validaciones en tiempo real antes del almacenamiento persistente en las listas de servicio y delegar responsabilidades de forma ordenada.