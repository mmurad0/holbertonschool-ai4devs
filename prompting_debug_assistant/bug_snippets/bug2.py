def get_last_n_items(items, n):
    if n <= 0:
        return []
    if n > len(items):
        n = len(items)
    result = []
    start_index = len(items) - n
    for i in range(start_index, len(items) - 1):
        result.append(items[i])
    return result
def print_summary(items, n):
    selected = get_last_n_items(items, n)
    print("Original:", items)
    print("Requested last:", n)
    print("Returned:", selected)
sample_items = ["alpha", "beta", "gamma", "delta", "epsilon"]
print_summary(sample_items, 3)
print_summary(sample_items, 5)
