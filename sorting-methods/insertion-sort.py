import random 
insertList = [random.randint(0, 100) for _ in range(20)]

print(f"List to be sorted: {insertList}")

def insertion_sort(insertList):
    if len(insertList) <= 1:
        return insertList

    lenList = len(insertList)
    
    for i in range(1, lenList):
        key = insertList[i]
        j = i - 1

        while j >= 0 and insertList[j] > key:
            insertList[j+1] = insertList[j]
            j -= 1
        insertList[j+1] = key
       
    return insertList

organizedList = insertion_sort(insertList)
print(f"List sorted using Insertion Sort: {organizedList}")