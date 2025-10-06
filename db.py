from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["EVALUCION3"]
personas = db["Personas"]

def inicializar_datos():
    datos_iniciales = [
        {"RUT": "1-9", "EDAD": 5, "SEXO": "Masculino"},
        {"RUT": "2-8", "EDAD": 10, "SEXO": "Femenino"},
        {"RUT": "3-7", "EDAD": 15, "SEXO": "Masculino"},
        {"RUT": "4-6", "EDAD": 20, "SEXO": "Femenino"},
        {"RUT": "5-5", "EDAD": 25, "SEXO": "Femenino"},
        {"RUT": "6-4", "EDAD": 30, "SEXO": "Masculino"},
    ]
    if personas.count_documents({}) == 0:
        personas.insert_many(datos_iniciales)

def buscar_documento(**kwargs):
    resultados = list(personas.find(kwargs, {"_id": 0}))
    return resultados

def insertar_documento(rut, edad, sexo):
    if personas.find_one({"RUT": rut}):
        return False
    personas.insert_one({"RUT": rut, "EDAD": edad, "SEXO": sexo})
    return True

def actualizar_documento(rut, nueva_edad, nuevo_sexo):
    resultado = personas.update_one({"RUT": rut}, {"$set": {"EDAD": nueva_edad, "SEXO": nuevo_sexo}})
    return resultado.matched_count > 0

def eliminar_documento(rut):
    resultado = personas.delete_one({"RUT": rut})
    return resultado.deleted_count > 0