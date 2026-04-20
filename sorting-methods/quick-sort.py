data = [24, 12, 55, 57, 39, 25, 15, 34, 48, 62, 69, 40]
print (f"Lista a ser organizada por Quick Sort \n{data}")

def quick_sort(data):
    if len(data) <=1:
        return data    
    
    pivot = data[len(data)//2]

    left = [x for x in data if x < pivot]  
    center = [x for x in data if x == pivot]
    right = [x for x in data if x > pivot]

    return quick_sort(left) + center + quick_sort(right)

print (f"Lista organizada por Quick Sort \n{quick_sort(data)}")