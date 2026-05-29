'''
Write a Python program that:
Takes the size of the array from the user.
Takes array elements as input from the user.
Stores the elements in an array (list).
Creates a function to input and return the array.
Creates another function to display the array elements sequentially.
Prints all the elements of the array one by one.
'''

def create_array():
    n = int(input("Enter the number of elements: "))

    arr = []

    for i in range(n):
        element = int(input(f"Enter element {i + 1}: "))
        arr.append(element)

    return arr

def display_array(arr):
    print("\nArray elements are:")

    for i in arr:
        print(i, end=" ")


array = create_array()
display_array(array)

