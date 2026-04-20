import random
bubbleList = [random.randint(0, 100) for _ in range(20)]

print(f"List to be sorted: \n{bubbleList}")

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
        
organizedList = bubble_sort(bubbleList)
print(f"List sorted using Bubble Sort: \n{organizedList}")