# Write a program that initialize an array stock
# stock prices = 22.2, 22.7, 23.25, 22.8, 24.3, 25.6
# Function that takes an array and size as parameter and returns the sum and average of the array (the mean)
# The mean = add all the numbers in the array and divide by the size of the array

def mean(array, size):
    array_sum = 0
    for number in array:
        array_sum += number
    if size > 0:
        mean = array_sum / size
    else: 
        mean = 0
    return array_sum, mean

stock_prices = [22.2, 22.7, 23.5, 22.8, 24.3, 25.6]
array_size = len(stock_prices)
total_sum_result, average_result = mean(stock_prices, array_size)

print("Stock Prices: ", stock_prices)
print("Array Size: ", array_size)
print("------------------------------------------")
print("Total Sum of Stock Prices: ", total_sum_result)
print("Mean Stock Prices (Average): ", average_result)