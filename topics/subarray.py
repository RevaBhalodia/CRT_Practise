'''
Write a Python program to take an array as input from the user and print all possible subarrays.
'''
def create_array():
    n = int(input("Enter the number of elements: "))
    
    arr = []
    
    for i in range(n):
        element = int(input(f"Enter element {i + 1}: "))
        arr.append(element)
    
    return arr


def print_subarrays(arr):
    n = len(arr)

    print("\nAll Possible Subarrays:")

    for start in range(n):
        for end in range(start, n):
            print(arr[start:end + 1])


array = create_array()
print_subarrays(array)