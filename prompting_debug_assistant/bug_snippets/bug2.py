def sum_number(number):
    total=0
    for i in number:
        total+=i
        return total
score=[58,42,10]
print("Sum of numbers: ",sum_number(score))