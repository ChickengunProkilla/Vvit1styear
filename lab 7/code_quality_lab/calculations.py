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
