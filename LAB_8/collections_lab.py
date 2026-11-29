def word_counts(text):
    counts = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(".,!?;:")
        if word == "":
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts_sorted(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category, 0) + amount
    return totals


def titles_in_category(records, category):
    result = []
    for record in records:
        if record["category"] == category:
            result.append(record["title"])
    return result


def demo_record_and_tuple():
    # Задание 3: запись и пара
    course = {"title": "Python Basics", "hours": 4}
    course["hours"] = 6
    course["completed"] = False

    pair = (course["title"], course["hours"])
    title, hours = pair

    print("Словарь записи:", course)
    print("Кортеж:", pair)
    print(f"Распаковка -> title: {title}, hours: {hours}")


def main():
    # 1) Частоты слов
    text = input("Введите текст для подсчёта слов: ")
    counts = word_counts(text)
    print("Частоты слов:")
    print_word_counts_sorted(counts)

    # 2) Учебные интересы
    first = input("Темы первого студента (через пробел): ").split()
    second = input("Темы второго студента (через пробел): ").split()

    print("Общие темы:", common_topics(first, second))
    print("Все темы:", all_topics(first, second))

    # 3) Запись и пара
    demo_record_and_tuple()

    # 4) Индивидуальный вариант 10: печатные заказы (amount = страницы)
    records = [
        {"title": "Визитки", "category": "реклама", "amount": 120},
        {"title": "Буклет", "category": "реклама", "amount": 48},
        {"title": "Инструкция", "category": "документы", "amount": 32},
        {"title": "Договор", "category": "документы", "amount": 12},
        {"title": "Меню", "category": "полиграфия", "amount": 16},
        {"title": "Каталог", "category": "полиграфия", "amount": 64},
    ]

    totals = totals_by_category(records)
    print("Сводка по категориям:")
    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    user_category = input("Введите категорию для поиска: ")
    print("Названия в категории:", titles_in_category(records, user_category))


if __name__ == "__main__":
    main()