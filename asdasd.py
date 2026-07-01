import os
os.system("cls")

todas_las_mascotas = []

while True:
    os.system("cls")

    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")

    try:
        opcion = int(input("seleccione una opcion"))

        if opcion not in (1,2,3,4,5,6):
            print("opcion no disponible. ")
            input("presione enter para continuar")
            continue


    except:
        print("la opcion debe ser numerica")
        input("presione enter para ccontinuar")
        continue

    match opcion:
        case 1:
            os.system("cls")
            print("====== AGREGAR ======")

            nombre = input("nombre: ")
            edad = int(input("edad: "))
            peso = float(input("peso: "))
            adulta = input("es adulta (si/no)")

            nueva_mascota = {
                "nombre": nombre,
                "edad": edad,
                "peso": peso,
                "adulta": adulta,
            }
            
            todas_las_mascotas.append(nueva_mascota)

            print("la mascota fue agregada")
            input("presione enter para continuar. ")

        case 5:
            os.system("cls")
            print("==== LISTAR MASCOTA =====")

            for mascota in todas_las_mascotas:
                print("nombre:", mascota[nombre])
                print("edad:", mascota[edad])
                print("peso:", mascota[peso])
                print("adulta:", mascota[adulta])
                print("asd")




        case 6:
            print("Gracias por usar el sistema. Vuelva pronto.")
            break
