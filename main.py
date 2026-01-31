""" Gestor Personal de Contraseñas y Direcciones de Email """
"""
Generador de Mails y Contraseñas
"""


import json 
import random


letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
nums = "1234567890"
caracters = "!#$%&/=¿?¡.+-*|_-"
compilacion = (letras + nums + caracters)
js = "credenciales.json"


def cargar_datos():
    try:
        with open(js, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def guardar_datos(datos):
    with open(js, "w") as f:
        json.dump(datos, f, indent=4)
    print(f"Guardado en {js}")


def agregar_registro(registro):
    datos = cargar_datos()
    datos.append(registro)
    guardar_datos(datos)


def visualizar_registros():
    datos = cargar_datos()
    print("Registros Guardados")
    print(json.dumps(datos, indent=4))


def generar_clave_auto(longitud=21):
    clave =  ''.join(random.choices(compilacion, k=longitud))
    agregar_registro({
        "tipo": "contrasena_auto",
        "contrasena": clave,
        "longitud": longitud
    })
    return clave


def generar_clave_manual():
    print(
"""Guia para crear contraseñas seguras:
- Prioriza que sea larga (minimo 16 caracteres, ideal 20+)
- Utiliza distintos tipos de caracteres:
  • Mayusculas
  • Minusculas
  • Numeros
  • Simbolos (!@#$%^&*)
- Componla con varias palabras aleatorias o una passphrase
  (ejemplo: EmpanA.Pelus4-76)
""")
    cuerpo = input("Ingresa tu contrasena siguiendo la Guia para mas seguridad: ")
    print("Tu contraseña se genero exitosamente")
    print(f"tu contrasena es {cuerpo}")
    agregar_registro({
        "tipo": "contrasena_manual",
        "contrasena": cuerpo
    })
    return cuerpo


def generar_email_auto(longitud=15):
    dominio = input("Ingrese el dominio que queres para tu email (ej: gmail.com):")
    usuario = ''.join(random.choices(letras, k=longitud))
    todo = usuario + "@" + dominio
    if "@" in dominio:
        print("               ▲▲ ERROR: Incluiste el @ en el dominio (no deberías)")
        print("   La proxima vez escribi solo gmail.com, hotmail.com, etc.")
        not agregar_registro
    else:
        print(f"Tu email se genero  correctamente")
        print(f"{usuario}@{dominio}")
    agregar_registro({
        "tipo": "email_auto",
        "email": todo,
        "dominio": dominio
    })
    return 


def generar_email_manual():
    dominio = input("Ingrese el dominio que queres para tu email (ej: gmail.com):")
    cuerpo = input("Ingresa el usuario para tu nuevo Email: ")
    todo = cuerpo + "@" + dominio
    if "@" in dominio:
        print("               ▲▲ ERROR: Incluiste el @ en el dominio (no deberías)")
        print("   La proxima vez escribi solo gmail.com, hotmail.com, etc.")
        not agregar_registro
    else:
        print(f"Tu email se genero  correctamente")
        print(f"Su email es: {cuerpo}@{dominio}")
    agregar_registro({
        "tipo": "email_manual",
        "email": todo,
        "dominio": dominio
    })
    return todo


def menu():
        while True:
            print("         <<Gestor Personal de Contraseñas y Direcciones de Email>> ")
            print("1. Generar un email automaticamente")
            print("2. Generar un email manualmente ")
            print("3. Generar una contraseña de manera automatica  ")
            print("4. Generar una contraseña manualmente ")
            print("5. Gestionar Emails y Contraseñas")
            print("6. Salir")
            opcion = input(f"Elige una opcion de 1-6 : ")
            if opcion == "1":
                generar_email_auto(21)
            elif opcion == "2": 
                generar_email_manual()
            elif opcion == "3":
                print(generar_clave_auto(21))
            elif opcion == "4":
                generar_clave_manual()
            elif opcion == "5":
                visualizar_registros()
            elif opcion == "6":
                print("Chau que tengas suerte")
                break
            else:
                print("Opcion invalida, intenta de nuevo.") 
menu()