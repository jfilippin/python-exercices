import random
selecList = [random.randint(0, 100) for _ in range(20)]

print(f"List to be sorted: \n{selecList}")

def selection_sort(selecList):
    lenList = len(selecList)

    if lenList <= 1:
        return selecList

    for e in range(lenList):
        lowestIndex = e
        for i in range(e+1, lenList):
           if (selecList[i] < selecList[lowestIndex]):
               lowestIndex = i
    
        selecList[e], selecList[lowestIndex] = selecList[lowestIndex], selecList[e]
        
    return selecList
    
organizedList = selection_sort(selecList)
print(f"List sorted using Selection Sort: \n{organizedList}")