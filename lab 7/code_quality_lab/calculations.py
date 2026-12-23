def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    total = 0
    for value in numbers:
        total = total + value
    return total / len(numbers)


def find_max(numbers):
    max_value = numbers[0]
    for value in numbers:
        if value > max_value:
            max_value = value
    return max_value


def count_positive(numbers):
    count = 0
    for value in numbers:
        if value > 0:
            count = count + 1
    return count
