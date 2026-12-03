import numpy as np
import matplotlib.pyplot as plt

# 1. Ввод данных из таблицы
# Значения h^2 (см^2) - второй столбец
h_squared = np.array([0.00, 0.25, 1.00, 2.25, 4.00, 6.25, 9.00, 12.25, 16.00, 20.25,
                      25.00, 30.25, 36.00, 42.25, 49.00, 56.25, 64.00, 72.25])

# Значения J, умноженные на 10^4 (из последнего столбца)
J_scaled = np.array([88.04, 88.07, 88.29, 89.53, 91.42, 94.44, 96.46, 100.44, 104.34, 108.81,
                     113.60, 118.92, 125.21, 131.52, 139.27, 146.75, 154.19, 161.84])

# 2. Реализация МНК (Метод наименьших квадратов)
# Ищем линейную зависимость: J_scaled = a * (h^2) + b
coefficients = np.polyfit(h_squared, J_scaled, 1)

a = coefficients[0] # Коэффициент наклона
b = coefficients[1] # Свободный член

# 3. Вывод результатов
print("=" * 50)
print("МНК для зависимости J от h^2")
print("=" * 50)
print(f"Уравнение регрессии: J = ({a:.4f} * h^2 + {b:.4f}) * 10^(-4) кг*м^2")
print(f"Коэффициент a (наклон): {a:.4f}")
print(f"Коэффициент b (сдвиг):  {b:.4f}")

# Расчет коэффициента детерминации R^2
correlation_matrix = np.corrcoef(h_squared, J_scaled)
r_squared = correlation_matrix[0, 1] ** 2
print(f"Коэффициент детерминации R²: {r_squared:.5f}")
print("=" * 50)

# 4. Построение графика
plt.figure(figsize=(10, 6))

# Экспериментальные точки
plt.scatter(h_squared, J_scaled, color='red', s=60,
            label='Экспериментальные данные', zorder=5, edgecolors='black')

# Аппроксимирующая прямая
x_line = np.linspace(min(h_squared), max(h_squared), 100)
y_line = a * x_line + b
plt.plot(x_line, y_line, color='blue', linewidth=2,
         label=f'МНК: J = {a:.3f}·h² + {b:.3f}')

# Оформление графика
plt.title('Зависимость J (10⁻⁴ кг·м²) от h² (см²)', fontsize=14, fontweight='bold')
plt.xlabel('h², см²', fontsize=12)
plt.ylabel('J, 10⁻⁴ кг·м²', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=11)

# Показать график
plt.tight_layout()
plt.show()