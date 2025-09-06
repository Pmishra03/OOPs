def find_min_max(arr):
    if not arr:
        return None, None
    
    min_value = max_value = arr[0]
    
    for num in arr:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num
    
    return min_value, max_value

# Example usage
unsorted_array = [4, 9, 2, 8, 1, 7, 6]
min_val, max_val = find_min_max(unsorted_array)
print("Min:", min_val)
print("Max:", max_val)
