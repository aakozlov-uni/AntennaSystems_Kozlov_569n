
import numpy
import matplotlib.pyplot as plt
import math
from scipy.signal import argrelextrema

# Ініціалізація списків
F1E = [1]
FC = [1]
FE = [1]
steps = [0]
SGP1 = 0
SGP2 = 0
fS1 = 0
fS2 = 0
Zeros = []

max_x_FC = []
max_y_FC = []
max_x_FE = []
max_y_FE = []

min_x_FC = []
min_y_FC = []
min_x_FE = []
min_y_FE = []

N = 8
F = 440 * 10 ** 6

lambd = 299792458 / F
print("λ = " + str(lambd) + "(m)")
d = 0.25 * lambd
print("dcp = " + str(d) + "(m)")
k = (2 * numpy.pi) / lambd
print("k = " + str(k) + "(rad/m)")


# Основний цикл розрахунку
for teta in numpy.arange(0.01, numpy.pi / 2, 0.00001):
    # Множник елемента (вібратора)
    mn1 = abs((numpy.cos(numpy.pi/2 * numpy.sin(teta))/numpy.cos(teta)))
    
    # Множник решітки (системи)
    mn2 = abs(numpy.sin((N * k * d * (1 - numpy.cos(teta)) / 2)) / (N * numpy.sin((k * d * (1 - numpy.cos(teta))) / 2)))
    
    # Результуюча ДС
    mn3 = mn1 * mn2

    F1E += [mn1]
    FC += [mn2]
    FE += [mn3]

    # Пошук ширини головної пелюстки (рівень 0.707)
    if 0.707 < mn2 < 0.708:
        SGP1 = 2 * math.degrees(teta)
        fS1 = mn2

    if 0.707 < mn3 < 0.708:
        SGP2 = 2 * math.degrees(teta)
        fS2 = mn3

    steps += [math.degrees(teta)]


# Пошук максимумів
for i in range(1, len(FC) - 1):
    if FC[i] > FC[i - 1] and FC[i] > FC[i + 1]:
        max_x_FC.append(steps[i])
        max_y_FC.append(FC[i])
    if FE[i] > FE[i - 1] and FE[i] > FE[i + 1]:
        max_x_FE.append(steps[i])
        max_y_FE.append(FE[i])


# Пошук мінімумів
for i in range(1, len(FC) - 1):
    if FC[i] < FC[i - 1] and FC[i] < FC[i + 1]:
        min_x_FC.append(steps[i])
        min_y_FC.append(FC[i])
    if FE[i] < FE[i - 1] and FE[i] < FE[i + 1]:
        min_x_FE.append(steps[i])
        min_y_FE.append(FC[i])


print("Ширина головної пелюстки в площині H = " + str(round(SGP1, 2)) + '°')
print("Ширина головної пелюстки в площині E = " + str(round(SGP2, 2)) + '°')


# Виведення таблиці результатів
len_value = [len(max_x_FC), len(max_x_FE), len(min_x_FC), len(min_x_FE)]
print("Табл. 1 - Аналіз ДС Директорної антени в площині Н та Е")
print("-----------------------------------------")
print("| № |θminH|θminE|θmaxH|FH(θ)|θmaxE|FE(θ)|")
for i in range(0, max(len_value)):
    v1 = f" {i + 1:.0f}"
    if len(v1) < len(str(max(len_value))) + 2:
        v1 += " "
    v2 = f"{min_x_FC[i]:.2f}" if i < len_value[3] else '  -  '
    if len(v2) < 5:
        v2 += "0"
    v3 = f"{min_x_FE[i]:.2f}" if i < len_value[2] else '  -  '
    if len(v3) < 5:
        v3 += "0"
    v4 = f"{max_x_FC[i]:.2f}" if i < len_value[0] else '  -  '
    if len(v4) < 5:
        v4 += "0"
    h4 = f"{max_y_FC[i]:.3f}" if i < len_value[0] else '  -  '
    if len(h4) < 5:
        h4 += "0"
    v5 = f"{max_x_FE[i]:.2f}" if i < len_value[1] else '  -  '
    if len(v5) < 5:
        v5 += "0"
    h5 = f"{max_y_FE[i]:.3f}" if i < len_value[1] else '  -  '
    if len(h5) < 5:
        h5 += "0"
    print(f"|{v1}|{v2}|{v3}|{v4}|{h4}|{v5}|{h5}|")
print("-----------------------------------------")


# Побудова графіка
fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(steps, F1E, linewidth=1.5, linestyle=':', color='gray', label="$ F_{1e}(θ) $ (Вібратор)")
ax.plot(steps, FC, linewidth=1.5, label="$ F_{H}(θ) $ (Площина H)")
ax.plot(steps, FE, linewidth=1.5, label="$ F_{E}(θ) $ (Площина E)")
ax.plot(SGP1/2, fS1, 'ro', markersize=6, label="ШГП в площині H")
ax.plot(SGP2/2, fS2, 'go', markersize=6, label="ШГП в площині E")

plt.annotate(f'({fS1:.3f}, {SGP1/2:.2f}°)',
                 xy=(SGP1 / 2, fS1),
                 xytext=((SGP1/2)+5, fS1+0.05),
                 arrowprops=dict(arrowstyle='->', color='black'), fontsize=10)

plt.annotate(f'({fS2:.3f}, {SGP2/2:.2f}°)',
                 xy=(SGP2 / 2, fS2),
                 xytext=((SGP2/2)-15, fS2+0.05),
                 arrowprops=dict(arrowstyle='->', color='black'), fontsize=10)

ax.plot([0, SGP1/2], [fS2, fS2], 'r--', linewidth=0.5)
ax.plot([SGP2/2, SGP2/2], [0, fS2], 'r--', linewidth=0.5)
ax.plot([SGP1/2, SGP1/2], [0, fS1], 'r--', linewidth=0.5)

ax.plot(max_x_FC, max_y_FC, "o", markersize=4, color="black", label="$ \theta_{max} $ FH")
ax.plot(max_x_FE, max_y_FE, "o", markersize=4, color="grey", label="$ \theta_{max} $ FE")
ax.plot(min_x_FC, min_y_FC, "o", markersize=4, color="blue", label="$ \theta_{min} $ FH та FE")

ax.set_xlabel('Кут θ (градуси)', fontsize=12)
ax.set_ylabel('Нормоване значення поля |F(θ)|', fontsize=12)
ax.set_title(f'ДС Директорної антени (Варіант 3: F={F/1e6} МГц, N={N})', fontsize=14)

plt.xticks(numpy.arange(0, 95, 5), fontsize=9)
plt.yticks(numpy.arange(0, 1.1, 0.1), fontsize=9)
plt.ylim(-0.01, 1.05)
plt.xlim(0, 90.5)

plt.legend(loc="upper right", fontsize=10)
plt.grid(which='both', linestyle='--', linewidth=0.5, color='gray')

plt.savefig("Variant_3_Result.jpg", dpi=300)
# plt.show() # Коментуємо show, щоб графік не переривав виконання скрипта у фоні, але файл зберігся
