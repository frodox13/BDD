# EVALUACION3 - Gestión de Personas con Python y MongoDB

Este proyecto es una aplicación de consola en Python que permite gestionar una colección de personas en una base de datos MongoDB. Puedes buscar, insertar, actualizar y eliminar documentos de la colección `Personas` en la base de datos `EVALUCION3`.

## Requisitos

- MongoDB instalado y en ejecución en `localhost:27017`
- Paquete `pymongo`

## Instalación

1. **Clona o descarga este repositorio.**

2. **Instala las dependencias:**

3. **Asegúrate de que el servidor de MongoDB esté corriendo.**
- En Windows, puedes iniciar el servicio con:
  ```
  net start MongoDB
  ```
- O ejecuta `mongod` desde la terminal.

## Uso

Ejecuta la aplicación principal desde la terminal:

Verás un menú interactivo donde podrás:

1. Buscar documentos por RUT, EDAD o SEXO.
2. Insertar un nuevo documento.
3. Actualizar un documento existente.
4. Eliminar un documento.
5. Salir del programa.

## Estructura del Proyecto

- `main.PY`: Archivo principal con la lógica del menú y la interacción con el usuario.
- `db.py`: Funciones para interactuar con la base de datos MongoDB.
- `requirements.txt`: Dependencias necesarias.
- `README.md`: Este archivo.

## Notas

- La base de datos y la colección se crean automáticamente si no existen.
- Al iniciar por primera vez, se insertan 6 documentos de ejemplo.
- Si tienes problemas de conexión, asegúrate de que MongoDB esté corriendo en tu máquina.

---
