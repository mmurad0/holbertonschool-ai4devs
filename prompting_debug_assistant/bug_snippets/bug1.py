def calculate_average(numbers):
    total = 0
    if len(numbers) == 0
        return 0
    for num in numbers:
        total += num
    average = total / len(numbers)
    return round(average, 2)

scores = [85, 92, 78, 90, 88]
print("Average score:", calculate_average(scores))
