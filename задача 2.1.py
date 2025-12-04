def get_user_list():
    min_elements = 5
    user_list = []

    while len(user_list) < min_elements:
        print(f"\nБудь ласка, введіть цілі числа (додатні або від'ємні), розділені пробілами.")
        print(f"Потрібно ввести не менше {min_elements} чисел.")

        user_input = input("Ваші числа: ")

        try:
            input_tokens = user_input.split()
            current_list = [int(token) for token in input_tokens]

            if len(current_list) < min_elements:
                print(f"Помилка: Ви ввели лише {len(current_list)} чисел. Спробуйте ще раз і введіть мінімум {min_elements}.")
            else:
                user_list = current_list
                print(f"Введено {len(user_list)} чисел. Продовжуємо обчислення.")
                break

        except ValueError:
            print("Помилка: Введено некоректні дані. Переконайтеся, що вводите лише цілі числа, розділені пробілами.")

    return user_list


def sum_of_cubes_of_five_largest(input_list):
    sorted_list = sorted(input_list, reverse=True)
    top_five = sorted_list[:5]
    sum_cubes = sum(element ** 3 for element in top_five)

    print("-" * 30)
    print(f"Відсортований список: {sorted_list}")
    print(f"5 найбільших елементів: {top_five}")
    print("-" * 30)

    return sum_cubes


if __name__ == "__main__":
    my_numbers = get_user_list()
    final_result = sum_of_cubes_of_five_largest(my_numbers)
    print(f"**Остаточний результат: Сума кубів 5 найбільших елементів = {final_result}**")
