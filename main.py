from db import (
    inicializar_datos,
    buscar_documento,
    insertar_documento,
    actualizar_documento,
    eliminar_documento,
)

def menu():
    print("\n--- Menú ---")
    print("1. Buscar documento")
    print("2. Insertar documento")
    print("3. Actualizar documento")
    print("4. Eliminar documento")
    print("5. Salir")

def main():
    inicializar_datos()
    while True:
        menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            campo = input("Buscar por (RUT/EDAD/SEXO): ").upper()
            valor = input(f"Ingrese valor de {campo}: ")
            if campo == "EDAD":
                valor = int(valor)
            resultados = buscar_documento(**{campo: valor})
            if resultados:
                print("Documentos encontrados:")
                for doc in resultados:
                    print(doc)
            else:
                print("El documento a buscar no existe.")
        elif opcion == "2":
            rut = input("RUT: ")
            edad = int(input("EDAD: "))
            sexo = input("SEXO: ")
            if insertar_documento(rut, edad, sexo):
                print("El documento fue guardado de manera correcta.")
            else:
                print("El documento a ingresar ya existe.")
        elif opcion == "3":
            rut = input("RUT del documento a actualizar: ")
            edad = int(input("Nueva EDAD: "))
            sexo = input("Nuevo SEXO: ")
            if actualizar_documento(rut, edad, sexo):
                print("El documento fue actualizado correctamente.")
            else:
                print("El documento a actualizar no Existe.")
        elif opcion == "4":
            rut = input("RUT del documento a eliminar: ")
            if eliminar_documento(rut):
                print("El documento fue eliminado correctamente.")
            else:
                print("El documento a eliminar no Existe.")
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()