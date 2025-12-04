import sys

def get_valid_input_list():
    while True:
        try:
            input_line = input("Введіть цілі числа через пробіл (наприклад, 1 2 3 4 5 6): ").strip()
            
            if not input_line:
                print("Введення не може бути порожнім. Спробуйте ще раз.")
                continue

            int_list = [int(x) for x in input_line.split()]
            
            if not int_list:
                print("У рядку не знайдено цілих чисел. Спробуйте ще раз.")
                continue

            return int_list
        except ValueError:
            print("Некоректне введення! Будь ласка, вводьте лише цілі числа, розділені пробілами.")
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}. Спробуйте ще раз.")
        
def transform_to_2d_list(data_list, cols):
    if cols <= 0:
        print("Кількість стовпців має бути більшою за нуль.")
        return None
    
    if len(data_list) % cols != 0:
        print(f"Невідповідність розміру! Загальна кількість елементів ({len(data_list)}) "
              f"не ділиться націло на задану кількість стовпців ({cols}).")
        return None

    rows = len(data_list) // cols
    matrix = []
    for i in range(rows):
        row_slice = data_list[i * cols: (i + 1) * cols]
        matrix.append(row_slice)
        
    return matrix

def check_horizontal_symmetry(matrix):
    rows = len(matrix)
    
    if rows <= 1:
        return True

    for i in range(rows // 2):
        if matrix[i] != matrix[rows - 1 - i]:
            return False
            
    return True

if __name__ == "__main__":
    print("Початок виконання завдання: Створення та перевірка двовимірного списку на симетрію.")

    print("\n--- Етап 1: Введення та перевірка чисел ---")
    data_list = get_valid_input_list()
    print(f"Успішно отримано одновимірний список: {data_list}")
    
    print("\n--- Етап 2: Визначення розміру двовимірного списку ---")
    num_elements = len(data_list)
    cols = 0
    while cols <= 0 or num_elements % cols != 0:
        try:
            cols_input = input(f"Введіть бажану кількість стовпців для матриці (Загально елементів: {num_elements}): ")
            cols = int(cols_input)
            
            if cols <= 0:
                print("Кількість стовпців має бути більшою за 0.")
            elif num_elements % cols != 0:
                print(f"Кількість елементів ({num_elements}) має ділитися на кількість стовпців ({cols}) без остачі.")
            
        except ValueError:
            print("Некоректне введення! Будь ласка, введіть ціле число.")
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}. Спробуйте ще раз.")
            sys.exit(1)

    print("\n--- Етап 3: Трансформація ---")
    matrix = transform_to_2d_list(data_list, cols)
    
    if matrix:
        print("Створено двовимірний список (матрицю):")
        for row in matrix:
            print(f"  {row}")
            
        print("\n--- Етап 4: Перевірка симетрії ---")
        is_symmetric = check_horizontal_symmetry(matrix)
        
        if is_symmetric:
            print("**Двовимірний список має горизонтальну вісь симетрії.**")
            
        else:
            print("**Двовимірний список НЕ має горизонтальної осі симетрії.**")

    print("\nЗавдання завершено.")
