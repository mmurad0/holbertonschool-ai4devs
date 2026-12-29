def sum_of_list(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
        if total<0:
            return 0
    return total

values = [10, 20, 30, 40, 50]
print("Input list:", values)
print("List length:", len(values))
print("Total sum:", sum_of_list(values))