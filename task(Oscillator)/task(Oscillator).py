import numpy as np
import matplotlib.pyplot as plt
import math
import yaml


class Oscillator: #маятник
    def __init__(self, m, k, delta, x0=1.0, v0=0.0):
        self.m = m
        self.k = k
        self.delta = delta
        self.x = x0
        self.v = v0

    def get_acceleration(self): #ускорение
        b = 2 * self.delta * self.m #b - оэффициент трения
        return (-self.k * self.x - b * self.v) / self.m #F = -kx - bv

    def step(self, dt): #1шаг
        a = self.get_acceleration()
        self.x += self.v * dt + a * (dt ** 2) / 2
        self.v += a * dt

    def get_energy(self): #энергия
        p_e = 0.5 * self.k * (self.x ** 2)
        k_e = 0.5 * self.m * (self.v ** 2)
        return p_e + k_e


class Simulator: #симуляция
    def __init__(self, m, k, delta, x0, v0):
        self.body = Oscillator(m, k, delta, x0, v0)

    def simulate(self, t_end, dt): #запуск симуляции на время t_end с шагом dt
        self.energy_hist = [self.body.get_energy()]
        self.x_hist = [self.body.x]
        self.v_hist = [self.body.v]
        self.t_hist = [0]

        steps = math.floor(t_end / dt) #оличество шагов
        curr_t = 0

        for i in range(steps):
            self.body.step(dt)
            curr_t += dt
            self.t_hist.append(curr_t)
            self.x_hist.append(self.body.x)
            self.v_hist.append(self.body.v)
            self.energy_hist.append(self.body.get_energy())

    def plot_graphs(self): #отрисовка графиков
        fig, axs = plt.subplots(2, 2, figsize=(10, 8)) #4 графика

        axs[0, 0].plot(self.t_hist, self.x_hist)
        axs[0, 0].set_title('x(t)')

        axs[0, 1].plot(self.t_hist, self.v_hist)
        axs[0, 1].set_title('v(t)')

        axs[1, 0].plot(self.t_hist, self.energy_hist)
        axs[1, 0].set_title('E(t)')
        axs[1, 0].set_ylim(0, 80)

        axs[1, 1].plot(self.x_hist, self.v_hist)
        axs[1, 1].set_title('Фазовая диаграмма x(v)')

        plt.tight_layout()
        plt.show()


with open('config.yaml', 'r', encoding='utf-8') as file:
    data = yaml.safe_load(file) #перенос данных из yaml в словарь

s = Simulator(
    m=data['oscillator']['m'], #поиск данных по ключу
    k=data['oscillator']['k'],
    delta=data['oscillator']['delta'],
    x0=data['oscillator']['x0'],
    v0=data['oscillator']['v0']
)
s.simulate(data['simulation']['t_end'], data['simulation']['dt'])
s.plot_graphs() #отрисовка графиков