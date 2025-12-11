import json
from datetime import datetime


def load_tasks():
    """Завантажує задачі з файлу"""
    try:
        with open('tasks.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    """Зберігає задачі у файл"""
    with open('tasks.json', 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def show_menu():
    """Показує головне меню"""
    print("\n" + "=" * 40)
    print("      МЕНЕДЖЕР ЗАДАЧ")
    print("=" * 40)
    print("1. Показати всі задачі")
    print("2. Додати нову задачу")
    print("3. Позначити задачу як виконану")
    print("4. Видалити задачу")
    print("5. Зберегти та вийти")
    print("=" * 40)


def show_tasks(tasks):
    """Показує список всіх задач"""
    if not tasks:
        print("\n📋 Список задач порожній!")
        return

    print("\n📋 ВАШІ ЗАДАЧІ:")
    print("-" * 60)
    for i, task in enumerate(tasks, 1):
        status = "✅" if task['completed'] else "⏳"
        date = task.get('created', 'Невідомо')
        print(f"{i}. {status} {task['title']}")
        print(f"   Створено: {date}")
        if task['completed']:
            print(f"   Виконано: {task.get('completed_date', 'Невідомо')}")
        print("-" * 60)


def add_task(tasks):
    """Додає нову задачу"""
    title = input("\n📝 Введіть назву задачі: ").strip()

    if not title:
        print("❌ Назва задачі не може бути порожньою!")
        return

    task = {
        'title': title,
        'completed': False,
        'created': datetime.now().strftime("%d.%m.%Y %H:%M")
    }

    tasks.append(task)
    print(f"✅ Задачу '{title}' додано!")


def complete_task(tasks):
    """Позначає задачу як виконану"""
    if not tasks:
        print("\n📋 Немає задач для виконання!")
        return

    show_tasks(tasks)

    try:
        choice = int(input("\n🎯 Введіть номер задачі для виконання: "))

        if 1 <= choice <= len(tasks):
            if tasks[choice - 1]['completed']:
                print("⚠️  Ця задача вже виконана!")
            else:
                tasks[choice - 1]['completed'] = True
                tasks[choice - 1]['completed_date'] = datetime.now().strftime("%d.%m.%Y %H:%M")
                print(f"✅ Задачу '{tasks[choice - 1]['title']}' виконано!")
        else:
            print("❌ Невірний номер задачі!")
    except ValueError:
        print("❌ Будь ласка, введіть число!")


def delete_task(tasks):
    """Видаляє задачу"""
    if not tasks:
        print("\n📋 Немає задач для видалення!")
        return

    show_tasks(tasks)

    try:
        choice = int(input("\n🗑  Введіть номер задачі для видалення: "))

        if 1 <= choice <= len(tasks):
            deleted_task = tasks.pop(choice - 1)
            print(f"🗑  Задачу '{deleted_task['title']}' видалено!")
        else:
            print("❌ Невірний номер задачі!")
    except ValueError:
        print("❌ Будь ласка, введіть число!")


def main():
    """Головна функція програми"""
    tasks = load_tasks()
    print("\n🎉 Ласкаво просимо до Менеджера Задач!")

    while True:
        show_menu()
        choice = input("\n👉 Оберіть дію (1-5): ").strip()

        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("\n💾 Задачі збережено!")
            print("👋 До побачення!")
            break
        else:
            print("❌ Невірний вибір! Оберіть число від 1 до 5.")

        input("\n⏎ Натисніть Enter для продовження...")


if __name__ == "__main__":
    main()