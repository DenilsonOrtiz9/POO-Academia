from academia import Academia, Alumno
import time

def pedir_promedio(prompt: str) -> float:
    while True:
        try:
            valor = float(input(prompt))
            return valor
        except ValueError:
            print("Dato inválido\nIntroduce un número válido.")


def inscribir(u_academia: Academia) -> None:
    print("--- Inscribir Alumno ---")
    nombre = input("Nombre: ").strip()
    carnet = input("Carnet: ").strip()
    promedio = pedir_promedio("Promedio: ")

    nuevo_alumno = Alumno(nombre=nombre, carnet=carnet, promedio=promedio)
    ok = u_academia.inscribir(nuevo_alumno)
    if ok:
        print("Alumno inscrito correctamente.")
    else:
        print("Error: ya existe un alumno con ese carnet.")


def listar(u_academia: Academia) -> None:
    print("--- Lista de Alumnos ---")
    alumnos = u_academia.listar()
    if not alumnos:
        print("Aún no hay alumnos inscritos.")
        return
    for idx, a in enumerate(alumnos, start=1):
        print(f"{idx}. {a}")


def buscar(u_academia: Academia) -> None:
    print("--- Buscar alumno por carnet ---")
    carnet = input("Ingrese número de carnet: ").strip()
    alumno_encontrado = u_academia.buscar_por_carnet(carnet)
    if alumno_encontrado is None:
        print("No se encontró ningún alumno con ese carnet.")
    else:
        print("Alumno encontrado:")
        print(alumno_encontrado)


def main() -> None:
    academia = Academia()

    while True:
        print("\n=== MENÚ ===")
        print("1. Inscribir nuevo alumno")
        print("2. Listar alumnos inscritos")
        print("3. Buscar alumno por carnet")
        print("4. Salir")

        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            inscribir(academia)
        elif opcion == "2":
            listar(academia)
            time.sleep(4)
        elif opcion == "3":
            buscar(academia)
            time.sleep(4)
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.\nIntente de nuevo.")


if __name__ == "__main__":
    main()
