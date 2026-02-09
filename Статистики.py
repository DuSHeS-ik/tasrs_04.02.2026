def print_statistics(arr):
    if not arr:
        print(0)
        print(0)
        print(0)
        print(0)
        print(0)
    else:
        num_elements = len(arr)
        avg_value = calculate_average(arr)
        min_value = min(arr)
        max_value = max(arr)
        median_value = find_median(arr)

        print(num_elements)
        print(avg_value)
        print(min_value)
        print(max_value)
        print(median_value)