class NegativeNumberError(Exception):
    pass

def check_positive(n):
    if n < 0:
        raise NegativeNumberError("Помилка: число від'ємне!")
    return True

if __name__ == "__main__":
    while True:
        try:
            val = input("Введіть число: ")
            num = float(val)
            print("Ви успішно ввели число:", num)
            break
        except ValueError:
            print("Помилка: це не число. Спробуйте ще раз.")

    try:
        with open("non_existent_file.txt", "r", encoding='utf-8') as f:
            print(f.read())
    except FileNotFoundError:
        print("Файл не знайдено.")

    try:
        check_positive(-10)
    except NegativeNumberError as e:
        print(e)
