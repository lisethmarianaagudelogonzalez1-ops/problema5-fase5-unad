print("Estudiante: Liseth Marianna Agudelo González")
print("Universidad: Universidad Nacional Abierta y a Distancia (UNAD)")
print("Carrera: Ingeniería de Sistemas")
print("Materia: Fundamentos de Programación (213022)")
print("Problema 5")

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
total_trabajadores = 4
resumen = []

for i in range(1, total_trabajadores + 1):
    print(f"\n--- Trabajador {i} ---")
    nombre = input("Nombre: ").strip()
    if not nombre:
        nombre = f"Trabajador {i}"

    total_horas = 0.0
    for dia in dias:
        while True:
            try:
                horas = float(input(f"Horas {dia}: "))
                if horas < 0:
                    print("Ingresa un número igual o mayor a 0.")
                else:
                    total_horas += horas
                    break
            except ValueError:
                print("Dato no válido. Escribe un número (ejemplo: 8 o 7.5).")

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    resumen.append((i, nombre, total_horas, clasificacion))

print("\n" + "=" * 55)
print("RESULTADOS FINALES")
print("=" * 55)

for num, nombre, total_horas, clasificacion in resumen:
    print(f"Trabajador {num} | Nombre: {nombre} | Total de horas: {total_horas} | Clasificación: {clasificacion}")

input("\nPresiona Enter para salir...")
