def calculate_total(numbers):
    total = 0  # Intentional mistake

    for number in numbers:
        total += number

    return total


values = [1, 2, 3, 4, 5]

result = calculate_total(values)

print("Total:", result)