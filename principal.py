import pickle

from registro import *
import random
import os


def menu():
    print("1 - Cargar empleos...- ")
    print("2 - Mostrar los empleos cargados... ")
    print("3 - Buscar un empleo y aumentar 15""%"" el salario si tiene experiencia mayor a 0")
    print("4 - Determinar el salario mensual pagado por cada tipo de empleo y experiencia requerida. ")
    print("5 - Crear un archivo para los empleos de tipo 10 y que posean mayor salario a ""m",
          "siendo m un valor que usted cargue")
    print(
        "6 - Mostrar el archivo, la cantidad total de empleos, la suma del salrio de esos empleos y el promedio de ellos. ")
    print("0 - Salir ")


def cargar(v, n):
    jobs = "Basurero", "Repartidor de comida", "Atencion al cliente", "Contador", "Abogado"
    for i in range(n):
        code = i + 1
        job = random.choice(jobs)
        type = random.randint(1, 50)
        exp = random.randint(0, 4)
        salary = (random.randint(10000, 50000))
        job = Empleo(code, job, type, exp, salary)
        v.append(job)


def mostrar(v):
    for i in v:
        print(i)


def busqueda(v, nom):
    for i in range(len(v)):
        if v[i].job == nom:
            return i
    return -1

def opc_4(v):
    m = [[0] * 5 for c in range(50)]
    for i in range(len(v)):
        tipo = v[i].type
        exp = v[i].exp
        m[tipo][exp] += v[i].salary
    return m



def show_m(m):
    filas = len(m)
    columnas = len(m[0])
    for i in range(filas):
        for j in range(columnas):
            if m[i][j] != 0:
                print("Como acumulado en: ", i, "y ", j, "es: ", m[i][j])


def crear_archivo(v, fd, n):
    m = open(fd, 'wb')
    for i in range(len(v)):
        if v[i].type > 10 and v[i].salary > n:
            pickle.dump(v[i], m)
    m.close()


def mostrar_archivo(fd):
    if os.path.exists(fd):
        m = open(fd, 'rb')
        t = os.path.getsize(fd)
        empleos = 0
        total = 0
        while m.tell() < t:
            empleo = pickle.load(m)
            empleos += 1
            total += empleo.salary
            print(empleo)
        print("El total de empleos mostrados fue: ", empleos)
        print("El total de pagos fue: ", total)
        if empleos > 0:
            print("El monto promedio es: ", total / empleos)
    else:
        print("El archivo no existe")






def sumar_monto(pos, v):
    porc = v[pos].salary * 0.15
    if v[pos].exp != 0:
        v[pos].salary += porc
        print("Se le sumo el 15% al salario")



def main():
    # v = []
    fd = "empleos.dat"
    op = - 1
    while op != 0:
        menu()
        op = int(input("Seleccione una opcion:"))
        if op == 1:
            v = []
            n = int(input("Seleccione la cantidad a cargar:"))
            cargar(v, n)

        elif op == 2:
            mostrar(v)
        elif op == 3:
            """: Determinar si existe en el arreglo un objeto cuyo nonbre de empleo sea igual a nom (cargar
            nom por teclado, sin exigencia de validación). Si existe, modifique ese objeto de modo que se sume al monto
            mesual pagado un 15% de su valor anterior pero solo si el nivel previo de experiencia requerido es distinto de cero,
            y muestre el objeto cambiado. Si no existe, informe con un mensaje. La búsqueda debe detenerse al encontrar el
            primer objeto que cumpla el criterio de busqueda pedido."""
            nom = (input("Ingrese el nombre del empleo a buscar:"))
            res = busqueda(v, nom)
            if res == -1:
                print("El trabajo no existe...")
            else:
                sumar_monto(res, v)
                print(v[res])
        elif op == 4:
            """Determinar el monto pagado mensual acumulado de los empleos para cada combinación
            posible entre tipo de empleo y nivel de experiencia exigido (un acumulador para los que sean tipo 1 y experiencia
            0, otro para el tipo 1 y experiencia 1, y así sucesivamente para las 50*5 = 250 combinaciones posibles). Mostrar
            solo los acumuladores diferentes de cero."""
            m = opc_4(v)
            show_m(m)

        elif op == 5:
            """: Grabar en un archivo binario los datos de los objetos del arreglo que correspondan a empleos
            cuyo tipo sea mayor a 10 y en los que además el monto mensual pagado sea mayor al valor m que se carga por
            teclado (sin exigencia de validación en la carga de m). Aclaración: para crear el archivo pedido, NO DEBE CREAR un
            segundo arreglo"""
            n = int(input("Ingrese el monto mensual al que debe ser mayor:"))
            crear_archivo(v, fd, n)
        elif op == 6:
            mostrar_archivo(fd)
        elif op == 0:
            print("Saliendo del programa...")
        else:
            print("Opcion incorrecta...")


if __name__ == "__main__":
    main()