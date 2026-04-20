import random
quickList = [random.randint(0, 100) for _ in range(20)]

print (f"List to be sorted: \n{quickList}")

def quick_sort(quickList):
    if len(quickList) <=1:
        return quickList    
    
    pivot = quickList[len(quickList)//2]

    left = [x for x in quickList if x < pivot]  
    center = [x for x in quickList if x == pivot]
    right = [x for x in quickList if x > pivot]

    return quick_sort(left) + center + quick_sort(right)

organizedList = quick_sort(quickList)
print (f"List sorted using Quick Sort: \n{organizedList}")