from typing import List, Optional


class Persona:
    def __init__(self, nombre: str):
        self.__nombre = nombre

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, value: str) -> None:
        self.__nombre = value

    def __str__(self) -> str:
        return f"{self.__nombre}"


class Alumno(Persona):

    def __init__(self, nombre: str, carnet: str = "", promedio: float = 0.0):
        super().__init__(nombre)
        self.__carnet = str(carnet)
        self.__promedio = float(promedio)

    @property
    def carnet(self) -> str:
        return self.__carnet

    @carnet.setter
    def carnet(self, value: str) -> None:
        self.__carnet = str(value)

    @property
    def promedio(self) -> float:
        return self.__promedio

    @promedio.setter
    def promedio(self, value: float) -> None:
        self.__promedio = float(value)

    def __str__(self) -> str:
        persona_str = super().__str__()
        return f"Nombre: {persona_str} | Carnet: {self.__carnet} | Promedio: {self.__promedio:.2f}"


class Instructor(Persona):
    def __init__(self, nombre: str, especialidad: str = ""):
        super().__init__(nombre)
        self.__especialidad = str(especialidad)

    @property
    def especialidad(self) -> str:
        return self.__especialidad

    @especialidad.setter
    def especialidad(self, value: str) -> None:
        self.__especialidad = str(value)

    def __str__(self) -> str:
        persona_str = super().__str__()
        return f"{persona_str} | Especialidad: {self.__especialidad}"


class Academia:
    def __init__(self):
        self.__alumnos: List[Alumno] = []

    def inscribir(self, alumno: Alumno) -> bool:
        if alumno is None:
            return False
        if self.buscar_por_carnet(alumno.carnet) is not None:
            return False
        self.__alumnos.append(alumno)
        return True

    def listar(self) -> List[Alumno]:
        return list(self.__alumnos)

    def buscar_por_carnet(self, carnet: str) -> Optional[Alumno]:
        for a in self.__alumnos:
            if a.carnet == carnet:
                return a
        return None


__all__ = ["Persona", "Alumno", "Instructor", "Academia"]
