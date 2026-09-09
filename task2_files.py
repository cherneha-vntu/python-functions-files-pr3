def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            print(line, end='')
    print("\n--- Читання завершено ---")

def write_file(filename):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("Це перший рядок для запису.\n")
        f.write("Це другий рядок для запису.\n")

def append_file(filename):
    with open(filename, 'a', encoding='utf-8') as f:
        f.write("Цей рядок було додано (append) 1.\n")
        f.write("Цей рядок було додано (append) 2.\n")

if __name__ == "__main__":
    read_file("example.txt")
    write_file("output.txt")
    append_file("append.txt")
