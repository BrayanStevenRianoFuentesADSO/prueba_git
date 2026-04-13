tareas=[]

def agregar_tarea():

    nombre=input("ingrese el nombre de la tarea")
    descripcion=input("ingrese la descripcion de la tarea")
    
    tarea={nombre:descripcion}
    tareas.append(tarea)
    
def eliminar_tarea():
        
    tarea_eliminar=input("seleccione el nombre de la tarea a eliminar")
    
    for tarea in tareas:
        for nombres, descripcion in tarea.items():
            if nombres==tarea_eliminar:
                tareas.remove(tarea)

def editar_tarea():
    opcion=int("""1.editar nombre
2. editar descripcion
3. salir""")
    
    if opcion==1:
        nombre_tarea=input("ingrese el nombre de la tarea a editar")
        nombre_nuevo=input("ingrese el nuevo nombre")

        for tarea in tareas:
            if nombre_tarea in tarea:
                tarea[nombre_nuevo]=tarea.pop(nombre_tarea) 
                
                
    if opcion==2:
        descripcion_tarea=input("ingrese el nombre de la tarea a editar")
        descripcion_nueva=input("ingrese el nuevo nombre")

        for nombre in tarea:
            if nombre == descripcion_tarea:
                tarea[nombre] = descripcion_nueva
                
def mostrar_tareas():
    print(tareas)

def menu():

    while True:
        opcion=int(input("""
ingrese la opcion que desea realizar
1. agregar tarea
2. eliminar tarea
3. editar tarea
4. mostrar tareas
4. salir"""))
        if opcion==1:
            agregar_tarea()
        elif opcion==2:
            eliminar_tarea()
        elif opcion==3:
            editar_tarea()
        elif opcion==4:
            mostrar_tareas()
        elif opcion==4:
            break
        else:
            print("opcion no valida")    
menu()