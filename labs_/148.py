import numpy as np
import matplotlib.pyplot as plt

# --- 1. Данные ---
# ВАЖНО: Чтобы графики проходили через (0,0), в выборку нужно добавить точку (0,0),
# либо просто использовать модель без свободного члена (b=0).
# Мы используем модель y = kx, поэтому точка (0,0) будет учтена автоматически.

# Номера резонансов (ось X)
x = np.array([1, 2, 3, 4, 5])

# Частоты (ось Y)
y_med = np.array([3248.29, 6495.12, 9744.29, 12905.7, 16218.5])
y_stal = np.array([4124.37, 8263.43, 12377.3, 16510.1, 20619.4])
y_dural = np.array([4243.82, 8491.19, 12727.0, 16967.4, 21211.0])


# --- 2. Функция МНК без свободного члена (через 0,0) ---
def fit_through_origin(x, y):
    """
    Рассчитывает коэффициент k для уравнения y = kx (МНК без свободного члена).
    Возвращает k и R^2.
    """
    # Формула МНК для прямой, проходящей через начало координат: k = sum(x*y) / sum(x^2)
    k = np.sum(x * y) / np.sum(x ** 2)

    # Расчет коэффициента детерминации R^2
    y_pred = k * x
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1 - (ss_res / ss_tot)

    return k, r_squared


# --- 3. Расчеты и подготовка данных для графика ---
materials = {
    "Медь": (y_med, '#1f77b4'),  # Синий
    "Сталь": (y_stal, '#d62728'),  # Красный
    "Дюраль": (y_dural, '#ff7f0e')  # Оранжевый
}

plt.figure(figsize=(10, 6))

# Создаем массив X для построения гладких линий (от 0 до 6)
x_line = np.linspace(0, 6, 100)

print(f"{'Материал':<10} | {'Коэффициент k (y = kx)':<25} | {'R^2':<10}")
print("-" * 55)

for name, (y_data, color) in materials.items():
    k, r2 = fit_through_origin(x, y_data)

    # Вывод в консоль
    print(f"{name:<10} | {k:.2f} Гц/резонанс{'':<10} | {r2:.5f}")

    # Построение точек (экспериментальные данные)
    plt.scatter(x, y_data, color=color, s=40, zorder=3)

    # Построение линии тренда (МНК)
    # Формируем строку для легенды: "Медь: y = 3243.35x"
    label_text = f"{name}: y = {k:.2f}x"
    plt.plot(x_line, k * x_line, color=color, linestyle='-', label=label_text, linewidth=2, zorder=2)

# --- 4. Оформление графика ---
plt.title("Зависимость резонансной частоты от номера резонанса\n", fontsize=14)
plt.xlabel("Номер резонанса", fontsize=12)
plt.ylabel("Частота, Гц", fontsize=12)

# Настройка осей (чтобы было видно точку (0,0))
plt.xlim(0, 5.5)
plt.ylim(0, 23000)

# Добавление сетки
plt.grid(True, linestyle='--', alpha=0.7)

# Отображение легенды с коэффициентами
plt.legend(fontsize=11, loc='upper left')

plt.tight_layout()
plt.show()