from subprocess import run
run("cls", shell=True) 

set_a = {1, 2, 3, 4, 5}
set_b = {6, 7, 8, 9, 10}

print("Set A:", set_a)
print("Set B:", set_b)
print("-----------------------------------")

union = set_a | set_b
print(f"Unión (set_a | set_b): {union}")

interseccion = set_a & set_b
print(f"Intersección (set_a & set_b): {interseccion}")

diferencia_a_b = set_a - set_b
print(f"Diferencia (set_a - set_b): {diferencia_a_b}")

diferencia_b_a = set_b - set_a
print(f"Diferencia (set_b - set_a): {diferencia_b_a}")