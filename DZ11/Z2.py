items = []

def add_item():
    value = input("Введите число: ")
    number = float(value)  # может выбросить ValueError
    items.append(number)
    print(f"Добавлено: {number}")

def remove_item():
    index = int(input("Введите индекс элемента для удаления: "))
    removed = items.pop(index)  # может выбросить IndexError
    print(f"Удалено: {removed} (индекс {index})")


def show_items():
    if not items:
        print("Список пуст.")
    else:
        for i, item in enumerate(items):
            print(f"{i}: {item}")


def main():
    while True:
        command = input("Введите команду: ").strip().lower()

        if command == "add":
            try:
                add_item()
            except ValueError:
                print("Ошибка: введено не число.")

        elif command == "remove":
            try:
                remove_item()
            except ValueError:
                print("Ошибка: неужно целое число.")
            except IndexError:
                print("Ошибка: некорректный индекс")

        elif command == "show":
            show_items()

        elif command == "exit":
            print("Выход")
            break

        else:
            print(f"Ошибка: неизвестная команда '{command}'. "
                  f"Доступные команды: add, remove, show, exit.")