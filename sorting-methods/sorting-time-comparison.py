import time, random

def bubble_sort(bubbleList):
    if len(bubbleList) <= 1:
            return bubbleList

    n = len(bubbleList)
    organized = False
    while not organized:
        organized = True
        for i in range(n-1):
            if bubbleList[i] > bubbleList[i+1]: 
                    bubbleList[i], bubbleList[i+1] = bubbleList[i+1], bubbleList[i]
                    organized = False        
        n-=1

        if organized:
            return bubbleList

def quick_sort(quickList):
    if len(quickList) <= 1:
        return quickList    
    
    pivot = random.choice(quickList)

    left = [x for x in quickList if x < pivot]  
    center = [x for x in quickList if x == pivot]
    right = [x for x in quickList if x > pivot]

    return quick_sort(left) + center + quick_sort(right)

def selection_sort(selecList):
    if len(selecList) <= 1:
        return selecList

    lenList = len(selecList)
    for e in range(lenList):
        lowestIndex = e
        for i in range(e+1, lenList):
           if (selecList[i] < selecList[lowestIndex]):
               lowestIndex = i
    
        selecList[e], selecList[lowestIndex] = selecList[lowestIndex], selecList[e]
        
    return selecList

testList = [random.randint(0, 10000) for _ in range(3000)]
bubbleList = testList.copy()
quickList = testList.copy()
selecList = testList.copy()

start_b = time.perf_counter()
bubble_sort(bubbleList)
end_b = time.perf_counter()

start_q = time.perf_counter()
quick_sort(quickList)
end_q = time.perf_counter()

start_s = time.perf_counter()
selection_sort(selecList)
end_s = time.perf_counter()

print(f"Bubble Sort: {end_b - start_b:.5f} seg")
print(f"Quick Sort {end_q - start_q:.5f} seg")
print(f"Selection Sort: {end_s - start_s:.5f} seg")