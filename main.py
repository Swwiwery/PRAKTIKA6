import numpy as np

def print_menu():
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")

rows, cols = 0, 0
matrix = None

while True:
    print_menu()
    choice = input("Выберите пункт из меню: ")

    if choice == '1':
        print("\nВведите размер массива")
        rows = int(input("Количество строк: "))
        cols = int(input("Количество столбцов: "))
        print(f"Размер установлен: {rows} строк, {cols} столбцов.")

    elif choice == '2':
        if rows == 0 or cols == 0:
            print("Сначала введите размер массива в пункте 1!")
            continue
        print("\nСоздание массива:")
        print("1. Вручную\n2. Автоматически\n3. Назад")
        sub_choice = input("Ваш выбор: ")
        
        if sub_choice == '1':
            matrix = np.zeros((rows, cols), dtype=int)
            for i in range(rows):
                for j in range(cols):
                    matrix[i][j] = int(input(f"Элемент [{i}][{j}]: "))
            print("Массив создан")
        elif sub_choice == '2':
            matrix = np.random.randint(0, 101, size=(rows, cols))
            print("Массив автоматически заполнен случайными числами от 0 до 100")
            
    elif choice == '3':
        if matrix is None:
            print("Массив еще не создан!")
        else:
            print("\nВаш массив:")
            print(matrix)

    elif choice == '4':
        if matrix is None:
            print("Массив еще не создан!")
            continue
        
        while True:
            print("\nВыполнение функций")
            print("1. Функция 7: Главная и побочная диагонали")
            print("2. Функция 9: Сумма элементов выше главной диагонали")
            print("3. Функция 26: Минимум среди максимумов строк")
            print("4. Функция 29: Сумма элементов ниже побочной диагонали")
            print("5. Функция 31: Максимум среди минимумов столбцов")
            print("0. Назад")
            
            f_choice = input("Выберите функцию: ")
            
            if f_choice == '1':
                if rows != cols:
                    print("Матрица должна быть квадратной для диагоналей!")
                    continue
                diag_main = np.diag(matrix)
                diag_sec = np.diag(np.fliplr(matrix))
                print(f"Главная диагональ: {diag_main.tolist()}")
                print(f"Побочная диагональ: {diag_sec.tolist()}")
                
            elif f_choice == '2':
                if rows != cols:
                    print("Матрица должна быть квадратной!")
                    continue
                total_above = np.sum(matrix[np.triu_indices(rows, k=1)])
                print(f"Сумма элементов выше главной диагонали: {total_above}")
                
            elif f_choice == '3':
                row_maxes = np.max(matrix, axis=1)
                result_3 = np.min(row_maxes)
                idx = np.where(matrix == result_3)
                print(f"Минимальный элемент среди максимальных строк: {result_3}")
                print(f"Находится в строке {idx[0][0]}, столбце {idx[1][0]}")
                
            elif f_choice == '4':
                if rows != cols:
                    print("Матрица должна быть квадратной!")
                    continue
                flipped = np.fliplr(matrix)
                mask = np.tril(np.ones_like(flipped), k=-1)
                total_below_sec = np.sum(flipped[mask == 1])
                print(f"Сумма элементов ниже побочной диагонали: {total_below_sec}")
                
            elif f_choice == '5':
                col_mins = np.min(matrix, axis=0)
                result_5 = np.max(col_mins)
                idx = np.where(matrix == result_5)
                print(f"Максимальный элемент среди минимальных столбцов: {result_5}")
                print(f"Находится в строке {idx[0][0]}, столбце {idx[1][0]}")
                
            elif f_choice == '0':
                break

    elif choice == '5':
        print("Выход из программы.")
        break
