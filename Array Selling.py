# Write a program that initialize an array selling
# selling prices different months per year = 80, 50, 35, 65, 127, 77, 92, 85, 123, 90, 55, 124
# Function takes an array and size as parameter and returns the largest, second largest, and smallest elements

def sort_sales(array, size):
    if len(array) < 2:
        return None, None, None
    
    smallest = array[0]
    for num in array:
        if num < smallest:
            smallest = num
    
    largest = array[-1]
    second_largest = array[-2]

    for num in array: 
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    
    return largest, second_largest, smallest


selling_prices = [80, 50, 35, 65, 127, 77, 92, 85, 123, 90, 55, 124]
array_size = len(selling_prices)

largest_price, second_largest, smallest_price = sort_sales(selling_prices, array_size)

print("Sales Prices Monthly: ", selling_prices )
print("Array Size: ", array_size)
print("---------------------------------------------------")
print("Largest Price: ", largest_price)
print("Second Largest Price: ", second_largest)
print("Smallest Price: ", smallest_price)
