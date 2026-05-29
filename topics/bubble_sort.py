'''
Write a Python program to sort an array using Optimized Bubble Sort with a Flag (Boolean Variable).

'''
def bubble_sort(arr):
    n = len(arr)

    for i in range(n - 1):

        swapped = False  # Flag variable

        for j in range(n - 1 - i):

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                swapped = True

        # If no swapping occurred, array is already sorted
        if not swapped:
            break

    return arr

n = int(input("Enter the number of elements: "))

arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i + 1}: ")))

print("Original Array:", arr)

bubble_sort(arr)

print("Sorted Array:", arr)