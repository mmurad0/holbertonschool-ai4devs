def calculate_average(scores):
    total = 0.0
    count = 0
    for score in scores:
        if score is not None:
            total += score
            count += 1
    average = total / count
    return round(average, 2)
def report_class(class_name, scores):
    avg = calculate_average(scores)
    print(class_name, "average:", avg)
math_scores = [85, 90, None, 78]
empty_scores = [None, None]
report_class("Math", math_scores)
report_class("Empty", empty_scores)
