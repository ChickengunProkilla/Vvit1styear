def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    return sum(numbers) / len(numbers)


def find_max(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    return max(numbers)


def count_positive(numbers):
    return sum(1 for value in numbers if value > 0)


def analyze_numbers(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")

    minimum = numbers[0]
    maximum = numbers[0]
    total = 0

    for value in numbers:
        total += value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value

    average = total / len(numbers)
    return minimum, maximum, average
