# Gestor de tareas pendientes El programa permite al usuario agregar tareas, verlas y marcarlas como completadas.

tareas = []
insesion = True



#Funciones

def mostrar():
    if len(tareas) == 0:
        print("No hay tareas pendientes...")
    print("Tareas pendientes...\n")
    for i,pendientes in enumerate(tareas,start=1):
        print(f"{i}.{pendientes}")

def agregar():
    tarea = input("Ingresar tarea: ")
    tareas.append(tarea)

def completar():
    mostrar()
    print("")
    try:
        num = int(input("Ingresa numero de tarea completado: "))
        if 1 <= num <= len(tareas):
            tarea = tareas.pop(num - 1)
            print(f"Tarea '{tarea}',completada y eliminada, vaya que sorpresa que termines algo .")
        else:
            print("Numero invalido.")
    except ValueError:
        print("Ingresa un numero valido, seras tonto.")
#PAGE ACTIVE
while (insesion == True):
    print("")
    print("---MENU---")
    print("1. Ver tareas")
    print("2. Agregar tareas")
    print("3. Completar tareas")
    print("4. Salir")

    option = int(input("Selecciona una opcion: "))
    print("")
        
    #Opciones
    match option:
        case 1:
            mostrar()
        case 2:
            agregar()
        case 3:
            completar()
        case 4:
            print("Sesion terminada,vuelva pronto ;) ")
            insesion = False
        case _:
            print("Opcion invalida")


