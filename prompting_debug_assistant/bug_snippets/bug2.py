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
extra_scores = [5, 10, 15, 20]
empty_list = []
print("Sum of extra scores:", sum_number(extra_scores))
print("Sum of empty list:", sum_number(empty_list))
print("First score value:", score[0])

