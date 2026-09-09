# Practical Work 3: Functions, Files, and Exception Handling

This project is a practical work for the "Object-Oriented Programming" course.

## Description

The main objective of this practice is to learn how to work with functions in Python, master methods for reading, writing, and appending files, and apply mechanisms for exception handling.

## Programs Included

### 1. Working with Functions (`task1_functions.py`)
Contains the implementation of 6 mini-functions. Features a frequency dictionary (using both `dict` and `collections.Counter`), palindrome check via string slicing `s[::-1]`, tax calculation using `if-elif-else`, square root calculation using Newton's method via a `while` loop, and exponentiation/substring search using built-in methods.

### 2. File Operations (`task2_files.py`)
Implements functions for file operations in different modes: read (`'r'`), write (`'w'`), and append (`'a'`). It extensively uses the `with open()` context manager to ensure automatic file closure after operations.

### 3. Exception Handling (`task3_exceptions.py`)
Utilizes a `try...except ValueError` loop to continually prompt the user until a valid number is entered. It handles `FileNotFoundError` for missing files and defines a custom `NegativeNumberError` exception (inheriting from `Exception`) which is manually raised when a number is less than zero.

## How to Compile and Run

Ensure you have Python 3 installed on your system. You can run any of the scripts directly from the terminal:

```bash
python3 task1_functions.py
```

## Example Usage

**Task 1 (`task1_functions.py`)**
```text
$ python3 task1_functions.py
{'apple': 3, 'banana': 2, 'orange': 1}
{'apple': 3, 'banana': 2, 'orange': 1}
True
20000.0
1024
4.0
2
```

![Task 1 execution demonstration](screenshot1.png)

**Task 2 (`task2_files.py`)**
```text
$ python3 task2_files.py
Це тестовий файл example.txt
Він створений для перевірки функції читання.
Усе працює чудово!

--- Читання завершено ---
```

![Task 2 execution demonstration](screenshot2.png)

**Task 3 (`task3_exceptions.py`)**
```text
$ python3 task3_exceptions.py
Введіть число: 256
Ви успішно ввели число: 256.0
Файл не знайдено.
Помилка: число від'ємне!
```

![Task 3 execution demonstration](screenshot3.png)

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.
