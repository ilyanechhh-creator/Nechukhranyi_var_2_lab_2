import random

def guess_game_simulation():
    
    secret_number = random.randint(1, 100)
    
    while True:
        try:
            max_attempts = int(input("Введіть максимальну кількість спроб для Олени: "))
            if max_attempts > 0:
                break
            else:
                print("Кількість спроб повинна бути натуральним числом.")
        except ValueError:
            print("Некоректний ввід. Будь ласка, введіть ціле число.")
            
    attempts_left = max_attempts
    help_set = set() 
    
    print("\n" + "="*50)
    print(f"Гра розпочато! Петро загадав число від 1 до 100.")
    print(f"У Вас є {max_attempts} спроб.")
    print("Вводити числа потрібно через кому з пропуском (наприклад: 5, 15, 25).")
    print("Для допомоги введіть 'HELP'.")
    print("="*50 + "\n")

    while attempts_left > 0:
        print(f"Спроба {max_attempts - attempts_left + 1} з {max_attempts}. Залишилось: {attempts_left}")
        
        user_input = input("Ваші числа або команда (наприклад, 10, 20, 30 або HELP): ").strip()
        
        if user_input.upper() == "HELP":
            print("\n>>> ПЕТРО (HELP):")
            if help_set:
                sorted_help = sorted(list(help_set))
                print("Олена, правильна відповідь була серед таких чисел, які ти вже називала:")
                print(", ".join(map(str, sorted_help)))
            else:
                print("Ти ще не назвала жодної множини, яка б містила правильну відповідь.")
            print("<<<")
            continue 

        try:
            guessed_numbers_list = [int(num.strip()) for num in user_input.split(',')]
            guessed_set = set(guessed_numbers_list)
            
            if not all(1 <= num <= 100 for num in guessed_set):
                print("Увага: Усі числа повинні бути в діапазоні від 1 до 100. Спробуйте ще раз.")
                continue
            
            is_present = secret_number in guessed_set
            
            if is_present:
                print("\n>>> ПЕТРО: Yes! (Твоє число є в цій множині.)")
                help_set.update(guessed_set) 
            else:
                print("\n>>> ПЕТРО: No. (Твого числа немає в цій множині.)")
            print("<<<")

            attempts_left -= 1

            if is_present and len(guessed_set) == 1 and secret_number in guessed_set:
                print("\nОЛЕНА ВІДГАДАЛА!")
                print(f"Секретне число: {secret_number}. Вітаємо!")
                return
            
        except ValueError:
            print("Некоректний ввід. Переконайтеся, що ви вводите цілі числа, розділені комою з пропуском, або команду 'HELP'.")
        except Exception as e:
            print(f"Виникла непередбачена помилка: {e}")

    print("\n" + "="*50)
    print("Час вийшов! Спроби закінчилися.")
    print(f"Секретне число, загадане Петром, було: {secret_number}")
    if secret_number in help_set:
        print("Хороші новини: Ти називала це число раніше (воно є у множині HELP).")
    else:
        print("Погані новини: Ти жодного разу не назвала це число.")
    print("Дякуємо за гру!")
    print("="*50)

if __name__ == "__main__":
    guess_game_simulation()
