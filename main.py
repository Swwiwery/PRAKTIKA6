def show_menu():
    print('Главное меню:')
    print('1. Ввод размера массива')
    print('2. Создание массива')
    print('3. Просмотр массива')
    print('4. Выполнение функций')
    print('5. Выход')

def show_functions_menu():
    print('\nВыполнение функций')
    print('1. Функция 6: Суммы строк и столбцов')
    print('2. Функция 7: Главная и побочная диагонали')
    print('3. Функция 9: Сумма элементов выше главной диагонали')
    print('4. Функция 24: Индексы максимального элемента')
    print('5. Функция 26: Минимум среди максимумов строк')
    print('0. Назад')

def main():
    rows, cols = 0, 0
    matrix = []
    
    while True:
        show_menu()
        try:
            choice = int(input('Выберите пункт: '))
        except ValueError:
            print('Введите число от 1 до 5')
            continue
            
        if choice == 1:
            print('\nВведите размер массива')
            rows = int(input('Количество строк: '))
            cols = int(input('Количество столбцов: '))
            print(f'Размер установлен: {rows} строк, {cols} столбцов.\nГлавное меню:')
        elif choice == 2:
            if rows == 0 or cols == 0:
                print('Сначала введите размер массива (пункт 1)!')
                continue
            print('\nСоздание массива:')
            print('1. Вручную')
            print('2. Автоматически')
            print('3. Назад')
            sub_choice = int(input('Ваш выбор: '))
            if sub_choice == 1:
                matrix = []
                for i in range(rows):
                    row = []
                    for j in range(cols):
                        val = int(input(f'Элемент [{i}][{j}]: '))
                        row.append(val)
                    matrix.append(row)
                print('Массив создан')
        elif choice == 3:
            if not matrix:
                print('Массив еще не создан (пункт 2)!')
                continue
            print('\nВаш массив:')
            for row in matrix:
                print(row)
            print('Главное меню:')
        elif choice == 4:
            if not matrix:
                print('Сначала создайте массив!')
                continue
            while True:
                show_functions_menu()
                f_choice = int(input('Выберите функцию: '))
                
                if f_choice == 1:
                    print('\nФункция 6: Суммы строк и столбцов')
                    print('Суммы строк:')
                    for idx, r in enumerate(matrix):
                        print(f'Строка {idx}: {sum(r)}')
                    print('Суммы столбцов:')
                    for c_idx in range(cols):
                        c_sum = sum(matrix[r_idx][c_idx] for r_idx in range(rows))
                        print(f'   Столбец {c_idx}: {c_sum}')
                elif f_choice == 2:
                    print('\nФункция 7: Главная и побочная диагонали')
                    diag1 = [matrix[i][i] for i in range(min(rows, cols))]
                    diag2 = [matrix[i][cols - 1 - i] for i in range(min(rows, cols))]
                    print(f'Главная диагональ: {diag1}')
                    print(f'Побочная диагональ: {diag2}')
                elif f_choice == 3:
                    print('\nФункция 9: Сумма элементов выше главной диагонали')
                    s = sum(matrix[i][j] for i in range(rows) for j in range(cols) if j > i)
                    print(f'Сумма элементов выше главной диагонали: {s}')
                elif f_choice == 4:
                    print('\nФункция 24: Индексы максимального элемента')
                    max_val = max(max(r) for r in matrix)
                    print(f'Максимальный элемент: {max_val}')
                    for i in range(rows):
                        for j in range(cols):
                            if matrix[i][j] == max_val:
                                print(f'Находится в строке {i}, столбце {j}')
                elif f_choice == 26:
                    print('\nФункция 26: Минимум среди максимумов строк')
                    row_maxes = [max(r) for r in matrix]
                    min_of_max = min(row_maxes)
                    print(f'Минимальный элемент среди максимальных: {min_of_max}')
                    for i in range(rows):
                        if max(matrix[i]) == min_of_max:
                            for j in range(cols):
                                if matrix[i][j] == min_of_max:
                                    print(f'Находится в строке {i}, столбце {j}')
                elif f_choice == 0:
                    break
        elif choice == 5:
            print('Выход.')
            break

if __name__ == "__main__":
    main()