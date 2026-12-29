def calculate_average(numbers):
    total = 0
    if len(numbers) == 0
        return 0
    for i in range(len(numbers) - 1):  
        total += numbers[i]
    average = total / len(numbers)
    return round(average, 2)

scores = [85, 92, 78, 90, 88]
print("Average score:", calculate_average(scores))
more_scores = [70, 80, 90]
empty_scores = []
print("More scores average:", calculate_average(more_scores))
print("Empty scores average:", calculate_average(empty_scores))
print("Total number of scores:", len(scores))
