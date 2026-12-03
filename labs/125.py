import numpy as np
import matplotlib.pyplot as plt

# 1. Ввод данных из таблицы
# M - момент силы (Н*м)
M = np.array([0.1091328, 0.1660512, 0.2576616, 0.3205776, 0.4011336])

# O - угловое ускорение (рад/с^2)
O = np.array([0.057, 0.087, 0.137, 0.170, 0.213
])

# 2. Реализация МНК (Метод наименьших квадратов)
# Модель: O = k * M + b
# Используем функцию polyfit для нахождения коэффициентов полинома 1-й степени
k, b = np.polyfit(M, O, 1)

print(f"Уравнение регрессии: y = {k:.4f} * x + {b:.4f}")
print(f"Коэффициент k (угловой коэффициент): {k:.4f}")
print(f"Свободный член b: {b:.4f}")

# 3. Расчет теоретических значений и погрешности (R^2)
O_pred = k * M + b
ss_res = np.sum((O - O_pred) ** 2)  # Сумма квадратов остатков
ss_tot = np.sum((O - np.mean(O)) ** 2)  # Общая сумма квадратов
r_squared = 1 - (ss_res / ss_tot)

print(f"Коэффициент детерминации R^2: {r_squared:.4f}")

# 4. Визуализация
plt.figure(figsize=(8, 5))
plt.scatter(M, O, color='black', label='Экспериментальные точки')
plt.plot(M, O_pred, color='green', linestyle='--', label=f'МНК: O={k:.4f}M+{b:.4f}')

plt.title('Зависимость угловой скорости прецессии от момента силы')
plt.xlabel('Момент силы, Н*м')
plt.ylabel('Угловая скорость прецессии, рад/с')
plt.legend()
plt.grid(True)
plt.show()
