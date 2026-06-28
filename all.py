import numpy as np

# Исходные данные
xi1, xi2, xi3 = 1, 3, 5
R1, R2, R3 = 2, 4, 2

print("="*60)
print("РАСЧЁТ ЭЛЕКТРИЧЕСКОЙ ЦЕПИ (ЗАДАЧА 2.3)")
print("="*60)

# Система уравнений
A = np.array([
    [1, 1, 1],
    [R1, -R2, 0],
    [0, R2, -R3]
], dtype=np.float64)

B = np.array([0, xi1 - xi2, xi2 - xi3], dtype=np.float64)

print("Система уравнений:")
print("I1 + I2 + I3 = 0")
print(f"{R1}·I1 - {R2}·I2 = {xi1 - xi2}")
print(f"{R2}·I2 - {R3}·I3 = {xi2 - xi3}")
print()

# Решение с использованием встроенной функции (наиболее точное)
I = np.linalg.solve(A, B)

print("РЕЗУЛЬТАТЫ:")
print("-"*60)
print(f"I1 = {I[0]:.10f} A")
print(f"I2 = {I[1]:.10f} A")
print(f"I3 = {I[2]:.10f} A")
print()

print("ПРОВЕРКА:")
print("-"*60)
# Проверка решения
residual = np.dot(A, I) - B
for i in range(3):
    status = "✓" if abs(residual[i]) < 1e-9 else "✗"
    print(f"Уравнение {i+1}: {np.dot(A[i], I):.10f} (должно быть {B[i]:.2f}) | невязка: {residual[i]:.2e} {status}")

print("-"*60)
print("\nИнтерпретация:")
print(f"I1 = {I[0]:.4f} А → {'по направлению' if I[0] > 0 else 'против направления' if I[0] < 0 else 'ноль'}")
print(f"I2 = {I[1]:.4f} А → {'по направлению' if I[1] > 0 else 'против направления' if I[1] < 0 else 'ноль'}")
print(f"I3 = {I[2]:.4f} А → {'по направлению' if I[2] > 0 else 'против направления' if I[2] < 0 else 'ноль'}")
print("="*60)