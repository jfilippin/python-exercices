data = [24, 12, 55, 57, 39, 25, 15, 34, 48, 62, 69, 40]

print(f"Lista à ser organizada por Bubble Sort: \n{data}")

def bubble_sort(data):
    n = len(data)
    organized = False
    while not organized:
        organized = True
        for i in range(n-1):
            if data[i] > data[i+1]: 
                    data[i], data[i+1] = data[i+1], data[i]
                    organized = False        
        n-=1

        if organized:
            return print(f"Lista organizada por Bubble Sort: \n{data}")

bubble_sort(data)