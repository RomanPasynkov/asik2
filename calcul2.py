# Импорт необходимых библиотек
import numpy as np  # для работы с массивами и математическими операциями
import matplotlib.pyplot as plt  # для построения графиков

# ========== ПРОВЕРКА НАЛИЧИЯ БИБЛИОТЕКИ SCIPY ==========
# Пытаемся импортировать CubicSpline из scipy
try:
    from scipy.interpolate import CubicSpline  # класс для кубической сплайн-интерполяции

    HAS_SCIPY = True  # флаг, что scipy установлен
except ImportError:
    HAS_SCIPY = False  # флаг, что scipy не установлен
    print("=" * 50)
    print("ВНИМАНИЕ: Библиотека scipy не установлена!")
    print("Будет использована линейная интерполяция")
    print("Для кубического сплайна установите: pip install scipy")
    print("=" * 50)


    # Функция линейной интерполяции (работает без scipy)
    def linear_spline(x_points, y_points, x_val):
        """
        Линейная интерполяция между точками
        x_points: список x-координат точек
        y_points: список y-координат точек
        x_val: значение x, для которого нужно найти y
        """
        # Проходим по всем отрезкам между точками
        for i in range(len(x_points) - 1):
            # Проверяем, попадает ли x_val в текущий отрезок
            if x_points[i] <= x_val <= x_points[i + 1]:
                # Вычисляем параметр t (от 0 до 1) - относительное положение между точками
                t = (x_val - x_points[i]) / (x_points[i + 1] - x_points[i])
                # Линейная интерполяция: y = y1*(1-t) + y2*t
                return y_points[i] * (1 - t) + y_points[i + 1] * t
        return None  # если x вне диапазона

# ========== ВВОД ДАННЫХ ПОЛЬЗОВАТЕЛЕМ ==========
print("\n" + "=" * 50)
print("СПЛАЙН-ИНТЕРПОЛЯЦИЯ")
print("=" * 50)

# Ввод количества точек с проверкой корректности
while True:
    try:
        n = int(input("\nВведите количество точек: "))
        if n >= 2:  # для интерполяции нужно минимум 2 точки
            break
        else:
            print("Ошибка: точек должно быть не меньше 2!")
    except ValueError:  # если введено не число
        print("Ошибка: введите целое число!")

# Списки для хранения координат точек
x_points = []
y_points = []

print("\nВведите значения точек (x, y):")
# Цикл ввода всех точек
for i in range(n):
    print(f"\nТочка {i + 1}:")
    while True:
        try:
            x = float(input(f"  x[{i}] = "))  # ввод x-координаты
            y = float(input(f"  y[{i}] = "))  # ввод y-координаты
            x_points.append(x)
            y_points.append(y)
            break
        except ValueError:
            print("  Ошибка: введите число!")

# ========== СОРТИРОВКА И ПРОВЕРКА ДАННЫХ ==========
print("\n" + "=" * 50)
print("ПРОВЕРКА ДАННЫХ")
print("=" * 50)

# Сортировка точек по возрастанию x (необходимо для интерполяции)
# Создаем список индексов, отсортированных по значениям x
sorted_indices = sorted(range(len(x_points)), key=lambda k: x_points[k])
# Переупорядочиваем списки x и y согласно отсортированным индексам
x_points = [x_points[i] for i in sorted_indices]
y_points = [y_points[i] for i in sorted_indices]

print("Точки после сортировки:")
# Выводим отсортированные точки
for i in range(len(x_points)):
    print(f"  ({x_points[i]:.4f}, {y_points[i]:.4f})")

# Проверка на строгое возрастание x (каждое следующее x больше предыдущего)
has_duplicates = False
for i in range(len(x_points) - 1):
    if x_points[i] >= x_points[i + 1]:  # если x не возрастает строго
        has_duplicates = True
        break

# Если есть повторяющиеся или убывающие значения x
if has_duplicates:
    print("\nВНИМАНИЕ: Обнаружены повторяющиеся или одинаковые значения x!")
    print("Добавляю небольшое смещение для устранения проблемы...")

    # Обработка повторяющихся x
    new_x_points = []
    new_y_points = []
    i = 0
    while i < len(x_points):
        j = i
        # Находим группу одинаковых x
        while j < len(x_points) - 1 and x_points[j + 1] == x_points[i]:
            j += 1

        if j > i:  # Если есть повторяющиеся значения
            # Вычисляем среднее y для группы одинаковых x
            avg_y = sum(y_points[i:j + 1]) / (j - i + 1)
            new_x_points.append(x_points[i])
            new_y_points.append(avg_y)
            # Добавляем смещенные копии для остальных точек группы
            epsilon = 1e-6  # очень маленькое смещение
            for k in range(1, j - i + 1):
                new_x_points.append(x_points[i] + k * epsilon)
                new_y_points.append(y_points[i + k])
            i = j + 1
        else:
            # Если нет повторений, просто добавляем точку
            new_x_points.append(x_points[i])
            new_y_points.append(y_points[i])
            i += 1

    # Обновляем списки
    x_points = new_x_points
    y_points = new_y_points

    # Повторная сортировка после добавления смещений
    sorted_indices = sorted(range(len(x_points)), key=lambda k: x_points[k])
    x_points = [x_points[i] for i in sorted_indices]
    y_points = [y_points[i] for i in sorted_indices]

    print("\nТочки после обработки:")
    for i in range(len(x_points)):
        print(f"  ({x_points[i]:.6f}, {y_points[i]:.4f})")

# ========== ВВОД ТОЧКИ ДЛЯ ИНТЕРПОЛЯЦИИ ==========
while True:
    try:
        x_target = float(input("\nВведите значение x для интерполяции: "))
        # Проверяем, находится ли x в диапазоне исходных данных
        if min(x_points) <= x_target <= max(x_points):
            break
        else:
            print(f"Предупреждение: x={x_target} вне диапазона [{min(x_points):.4f}; {max(x_points):.4f}]")
            print("Интерполяция будет экстраполяцией (может быть неточной)")
            break
    except ValueError:
        print("Ошибка: введите число!")

# ========== ВЫПОЛНЕНИЕ ИНТЕРПОЛЯЦИИ ==========
# Преобразуем списки в массивы numpy для удобства
x = np.array(x_points)
y = np.array(y_points)

# Если scipy установлен, используем кубический сплайн
if HAS_SCIPY:
    # Меню выбора типа сплайна
    print("\nВыберите тип сплайна:")
    print("  1 - Естественный сплайн (natural)")  # нулевая вторая производная на концах
    print("  2 - Сплайн с зажатыми концами (clamped)")  # нулевая первая производная на концах
    print("  3 - Not-a-knot сплайн")  # непрерывность третьей производной

    while True:
        choice = input("Ваш выбор (1/2/3): ")
        if choice == '1':
            # Естественный сплайн: вторые производные на концах = 0
            cs = CubicSpline(x, y, bc_type='natural')
            spline_type = "Естественный сплайн"
            break
        elif choice == '2':
            # Сплайн с зажатыми концами: первые производные на концах = 0
            cs = CubicSpline(x, y, bc_type='clamped')
            spline_type = "Сплайн с зажатыми концами"
            break
        elif choice == '3':
            # Not-a-knot: третий полином непрерывен в узлах
            cs = CubicSpline(x, y, bc_type='not-a-knot')
            spline_type = "Not-a-knot сплайн"
            break
        else:
            print("Неверный выбор, попробуйте снова!")

    try:
        # Вычисляем значение интерполяции в заданной точке
        y_target = cs(x_target)

        # Создаем гладкую сетку для построения графика (500 точек)
        x_smooth = np.linspace(min(x), max(x), 500)
        # Вычисляем значения сплайна во всех точках сетки
        y_smooth = cs(x_smooth)

        method_name = spline_type
        print(f"\n✓ Интерполяция выполнена успешно!")
    except Exception as e:
        # Если произошла ошибка при построении сплайна, используем линейную интерполяцию
        print(f"\nОшибка при построении сплайна: {e}")
        print("Переключаюсь на линейную интерполяцию...")
        y_target = linear_spline(x_points, y_points, x_target)
        x_smooth = np.linspace(min(x), max(x), 500)
        y_smooth = [linear_spline(x_points, y_points, xi) for xi in x_smooth]
        method_name = "Линейная интерполяция (запасной вариант)"
else:
    # Если scipy не установлен, используем линейную интерполяцию
    y_target = linear_spline(x_points, y_points, x_target)
    x_smooth = np.linspace(min(x), max(x), 500)
    # Генерируем значения линейной интерполяции для всех точек сетки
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

# ========== ВЫЧИСЛЕНИЕ ПРОИЗВОДНЫХ ==========
# Для кубического сплайна можно вычислить производные
if HAS_SCIPY and 'cs' in locals():
    try:
        # Первая производная сплайна в заданной точке
        dy_dx = cs.derivative()(x_target)
        # Вторая производная сплайна в заданной точке
        d2y_dx2 = cs.derivative(2)(x_target)
        print(f"\nДОПОЛНИТЕЛЬНЫЕ ХАРАКТЕРИСТИКИ:")
        print(f"Первая производная: dy/dx = {dy_dx:.6f}")  # скорость изменения функции
        print(f"Вторая производная: d²y/dx² = {d2y_dx2:.6f}")  # кривизна функции
    except:
        pass  # если не удалось вычислить производные, пропускаем

# ========== ПОСТРОЕНИЕ ГРАФИКА ==========
# Создаем фигуру с указанным размером
plt.figure(figsize=(12, 7))

# Рисуем исходные точки (красные кружочки)
plt.scatter(x, y, color='red', s=100, zorder=5,
            label='Исходные точки', marker='o')
# s=100 - размер точек
# zorder=5 - порядок отрисовки (чтобы точки были поверх линий)
# marker='o' - форма маркера (круг)

# Рисуем интерполяционную кривую (синяя линия)
plt.plot(x_smooth, y_smooth, 'b-', linewidth=2,
         label=method_name)
# 'b-' - синяя сплошная линия
# linewidth=2 - толщина линии

# Отмечаем точку интерполяции (зеленая звездочка)
plt.scatter(x_target, y_target, color='green', s=200, zorder=6,
            marker='*', edgecolors='black', linewidth=2,
            label=f'x = {x_target:.4f}\ny = {y_target:.4f}')
# s=200 - размер звездочки
# edgecolors='black' - черная обводка
# label - подпись с координатами

# Оформление графика
plt.xlabel('x', fontsize=12)  # подпись оси X
plt.ylabel('y', fontsize=12)  # подпись оси Y
plt.title(f'Сплайн-интерполяция ({method_name})', fontsize=14, fontweight='bold')  # заголовок
plt.grid(True, alpha=0.3)  # сетка с прозрачностью 0.3
plt.legend(fontsize=10)  # легенда (подписи к линиям)
plt.tight_layout()  # автоматическая настройка отступов

# Показываем график на экране
plt.show()

print("\n✓ График успешно построен!")