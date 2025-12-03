aprendices_registrados = []
aprendices_ingresados = []
aprendices_salidos = []
def registro_aprendiz():
  print("Bienvenido a la Biblioteca")
  print("Por favor ingrese sus datos")
  nombre = input("Ingrese su nombre: ")
  apellido = input("Ingrese su apellido: ")
  correo = input("Ingrese su correo: ")
  ficha = input("Ingresa tu numero de ficha:")
  documento_identidad = input("Ingrese su numero de documento: ")
  print("registro exitoso")
  aprendices_registrados.append(nombre)
  aprendices_registrados.append(apellido)
  aprendices_registrados.append(correo)
  aprendices_registrados.append(ficha)
  aprendices_registrados.append(documento_identidad)
  print(aprendices_registrados)


def ingreso_aprendiz():
  print("Bienvenido a la Biblioteca")
  print("Por favor ingrese sus datos")
  documento_identidad = input("Ingrese su numero de documento:")
  if documento_identidad in aprendices_registrados:
    print("ingreso exitoso")
    aprendices_ingresados.append(documento_identidad)
    print(aprendices_ingresados)
  else:
    print("aprendiz no encontrado")
    registro_aprendiz()

def salida_aprendiz():
  print("porfavor ingrese sus datos")
  documento_identidad = input("Ingrese su numero de documento:")
  if documento_identidad in aprendices_ingresados:
    print("salida exitosa")
    aprendices_salidos.append(documento_identidad)
    aprendices_ingresados.remove(documento_identidad)
    print(aprendices_salidos)

instructores_registrados = []
instructores_ingresados = []
instructores_salidos = []
def registro_instructor():
  print("Bienvenido a la Biblioteca")
  print("Por favor ingrese sus datos")
  nombre = input("Ingrese su nombre: ")
  apellido = input("Ingrese su apellido: ")
  correo = input("Ingrese su correo: ")
  cargo = input("Ingresa su cargo:")
  documento_identidad = input("Ingrese su numero de documento: ")
  print("registro exitoso")
  instructores_registrados.append(nombre)
  instructores_registrados.append(apellido)
  instructores_registrados.append(correo)
  instructores_registrados.append(cargo)
  instructores_registrados.append(documento_identidad)
  print(instructores_registrados)

def ingreso_instructor():
  print("Bienvenido a la Biblioteca")
  print("Por favor ingrese sus datos")
  documento_identidad = input("Ingrese su numero de documento:")
  if documento_identidad in instructores_registrados:
    print("ingreso exitoso")
    instructores_ingresados.append(documento_identidad)
    print(instructores_ingresados)
  else:
    print("instructor no encontrado")
    registro_instructor()

def salida_instructor():
  print("porfavor ingrese sus datos")
  documento_identidad = input("Ingrese su numero de documento:")
  if documento_identidad in instructores_ingresados:
    print("salida exitosa")
    instructores_salidos.append(documento_identidad)
    instructores_ingresados.remove(documento_identidad)
    print(instructores_salidos)

def menu():

  while True:
    print("Bienvenido a la Biblioteca")
    print("Por favor seleccione una opcion")
    print("1. Registro de aprendiz")
    print("2. Ingreso de aprendiz")
    print("3. Salida de aprendiz")
    print("4. Registro de instructor")
    print("5. Ingreso de instructor")
    print("6. Salida de instructor")
    print("7. Salir")
    opcion = int(input("ingresa el numero de la opcion que nesesites \n"))
    if opcion ==1:
      registro_aprendiz()
    elif opcion ==2:
      ingreso_aprendiz()
    elif opcion ==3:
      salida_aprendiz()
    elif opcion ==4:
      registro_instructor()
    elif opcion ==5:
      ingreso_instructor()
    elif opcion ==6:
      salida_instructor()
    elif opcion ==7:
      print("Gracias por usar la Biblioteca")
      break
    else:
      print("opcion invalida")

menu()
