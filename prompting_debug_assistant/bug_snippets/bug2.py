def sum_number(number):
    total = 0
    for i in number:
        total += i
        if total<0:
            return 0
        return total

score = [58, 42, 10]
more_scores = [1, 2, 3, 4]

print("Sum of numbers:", sum_number(score))
print("Sum of more scores:", sum_number(more_scores))