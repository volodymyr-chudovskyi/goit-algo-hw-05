def binary_search_upper_bound(arr, target):
    """
    Виконує двійковий пошук у відсортованому масиві дробових чисел.
    Повертає кортеж (кількість_ітерацій, верхня_межа).
    
    Верхня межа (upper bound) - це найменший елемент у масиві, 
    який більший або дорівнює target.
    """
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        
        if arr[mid] < target:
            low = mid + 1
        else:
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)

if __name__ == "__main__":
    sorted_data = [0.1, 0.5, 1.3, 1.8, 2.4, 3.1, 4.5, 5.0]
    
    target1 = 2.4
    print(f"Target {target1}: {binary_search_upper_bound(sorted_data, target1)}")
    
    target2 = 1.5
    print(f"Target {target2}: {binary_search_upper_bound(sorted_data, target2)}")
    
    target3 = 6.0
    print(f"Target {target3}: {binary_search_upper_bound(sorted_data, target3)}")
    
    target4 = 0.05
    print(f"Target {target4}: {binary_search_upper_bound(sorted_data, target4)}")