import numpy as np
import matplotlib.pyplot as plt

# Проверяем наличие scipy
try:
    from scipy.interpolate import CubicSpline

    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False
    print("=" * 50)
    print("ВНИМАНИЕ: Библиотека scipy не установлена!")
    print("Будет использована линейная интерполяция")
    print("Для кубического сплайна установите: pip install scipy")
    print("=" * 50)


    def linear_spline(x_points, y_points, x_val):
        for i in range(len(x_points) - 1):
            if x_points[i] <= x_val <= x_points[i + 1]:
                t = (x_val - x_points[i]) / (x_points[i + 1] - x_points[i])
                return y_points[i] * (1 - t) + y_points[i + 1] * t
        return None

# ========== ВВОД ДАННЫХ ПОЛЬЗОВАТЕЛЕМ ==========
print("\n" + "=" * 50)
print("СПЛАЙН-ИНТЕРПОЛЯЦИЯ")
print("=" * 50)

# Ввод количества точек
while True:
    try:
        n = int(input("\nВведите количество точек: "))
        if n >= 2:
            break
        else:
            print("Ошибка: точек должно быть не меньше 2!")
    except ValueError:
        print("Ошибка: введите целое число!")

# Ввод значений x и y
x_points = []
y_points = []

print("\nВведите значения точек (x, y):")
for i in range(n):
    print(f"\nТочка {i + 1}:")
    while True:
        try:
            x = float(input(f"  x[{i}] = "))
            y = float(input(f"  y[{i}] = "))
            x_points.append(x)
            y_points.append(y)
            break
        except ValueError:
            print("  Ошибка: введите число!")

# ========== СОРТИРОВКА И ПРОВЕРКА ДАННЫХ ==========
print("\n" + "=" * 50)
print("ПРОВЕРКА ДАННЫХ")
print("=" * 50)

# Сортируем точки по x
sorted_indices = sorted(range(len(x_points)), key=lambda k: x_points[k])
x_points = [x_points[i] for i in sorted_indices]
y_points = [y_points[i] for i in sorted_indices]

print("Точки после сортировки:")
for i in range(len(x_points)):
    print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

# Проверяем на строгое возрастание x
has_duplicates = False
for i in range(len(x_points) - 1):
    if x_points[i] >= x_points[i + 1]:
        has_duplicates = True
        break

if has_duplicates:
    print("\nВНИМАНИЕ: Обнаружены повторяющиеся или одинаковые значения x!")
    print("Добавляю небольшое смещение для устранения проблемы...")

    # Добавляем небольшое смещение для повторяющихся значений
    new_x_points = []
    new_y_points = []
    i = 0
    while i < len(x_points):
        j = i
        # Находим группу одинаковых x
        while j < len(x_points) - 1 and x_points[j + 1] == x_points[i]:
            j += 1

        if j > i:  # Есть повторяющиеся значения
            # Берем среднее y для одинаковых x
            avg_y = sum(y_points[i:j + 1]) / (j - i + 1)
            new_x_points.append(x_points[i])
            new_y_points.append(avg_y)
            # Добавляем смещенные копии
            epsilon = 1e-6
            for k in range(1, j - i + 1):
                new_x_points.append(x_points[i] + k * epsilon)
                new_y_points.append(y_points[i + k])
            i = j + 1
        else:
            new_x_points.append(x_points[i])
            new_y_points.append(y_points[i])
            i += 1

    x_points = new_x_points
    y_points = new_y_points

    # Еще раз сортируем
    sorted_indices = sorted(range(len(x_points)), key=lambda k: x_points[k])
    x_points = [x_points[i] for i in sorted_indices]
    y_points = [y_points[i] for i in sorted_indices]

    print("\nТочки после обработки:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.6f}, {y_points[i]:.4f})")

# Ввод точки для интерполяции
while True:
    try:
        x_target = float(input("\nВведите значение x для интерполяции: "))
        # Проверяем, что x_target входит в диапазон
        if min(x_points) <= x_target <= max(x_points):
            break
        else:
            print(f"Предупреждение: x={x_target} вне диапазона [{min(x_points):.4f}; {max(x_points):.4f}]")
            print("Интерполяция будет экстраполяцией (может быть неточной)")
            break
    except ValueError:
        print("Ошибка: введите число!")

# ========== ВЫПОЛНЕНИЕ ИНТЕРПОЛЯЦИИ ==========
x = np.array(x_points)
y = np.array(y_points)

if HAS_SCIPY:
    # Выбор типа сплайна
    print("\nВыберите тип сплайна:")
    print("  1 - Естественный сплайн (natural)")
    print("  2 - Сплайн с зажатыми концами (clamped)")
    print("  3 - Not-a-knot сплайн")

    while True:
        choice = input("Ваш выбор (1/2/3): ")
        if choice == '1':
            cs = CubicSpline(x, y, bc_type='natural')
            spline_type = "Естественный сплайн"
            break
        elif choice == '2':
            cs = CubicSpline(x, y, bc_type='clamped')
            spline_type = "Сплайн с зажатыми концами"
            break
        elif choice == '3':
            cs = CubicSpline(x, y, bc_type='not-a-knot')
            spline_type = "Not-a-knot сплайн"
            break
        else:
            print("Неверный выбор, попробуйте снова!")

    try:
        y_target = cs(x_target)
        x_smooth = np.linspace(min(x), max(x), 500)
        y_smooth = cs(x_smooth)
        method_name = spline_type
        print(f"\n✓ Интерполяция выполнена успешно!")
    except Exception as e:
        print(f"\nОшибка при построении сплайна: {e}")
        print("Переключаюсь на линейную интерполяцию...")
        y_target = linear_spline(x_points, y_points, x_target)
        x_smooth = np.linspace(min(x), max(x), 500)
        y_smooth = [linear_spline(x_points, y_points, xi) for xi in x_smooth]
        method_name = "Линейная интерполяция (запасной вариант)"
else:
    y_target = linear_spline(x_points, y_points, x_target)
    x_smooth = np.linspace(min(x), max(x), 500)
    y_smooth = [linear_spline(x_points, y_points, xi) for xi in x_smooth]
    method_name = "Линейная интерполяция"

# ========== ВЫВОД РЕЗУЛЬТАТОВ ==========
print("\n" + "=" * 50)
print("РЕЗУЛЬТАТЫ ИНТЕРПОЛЯЦИИ")
print("=" * 50)
print(f"Метод: {method_name}")
print(f"\nИсходные точки (отсортированные):")
for i in range(len(x)):
    print(f"  ({x[i]:.6f}, {y[i]:.4f})")
print(f"\nИнтерполяция в точке x = {x_target:.6f}")
print(f"Значение y = {y_target:.6f}")
print("=" * 50)

# Вычисление дополнительных характеристик для кубического сплайна
if HAS_SCIPY and 'cs' in locals():
    try:
        dy_dx = cs.derivative()(x_target)
        d2y_dx2 = cs.derivative(2)(x_target)
        print(f"\nДОПОЛНИТЕЛЬНЫЕ ХАРАКТЕРИСТИКИ:")
        print(f"Первая производная: dy/dx = {dy_dx:.6f}")
        print(f"Вторая производная: d²y/dx² = {d2y_dx2:.6f}")
    except:
        pass

# ========== ПОСТРОЕНИЕ ГРАФИКА ==========
plt.figure(figsize=(12, 7))

# Исходные точки
plt.scatter(x, y, color='red', s=100, zorder=5,
            label='Исходные точки', marker='o')

# Интерполяционная кривая
plt.plot(x_smooth, y_smooth, 'b-', linewidth=2,
         label=method_name)

# Точка интерполяции
plt.scatter(x_target, y_target, color='green', s=200, zorder=6,
            marker='*', edgecolors='black', linewidth=2,
            label=f'x = {x_target:.4f}\ny = {y_target:.4f}')

# Оформление графика
plt.xlabel('x', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title(f'Сплайн-интерполяция ({method_name})', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.legend(fontsize=10)
plt.tight_layout()

# Показываем график
plt.show()

print("\n✓ График успешно построен!")