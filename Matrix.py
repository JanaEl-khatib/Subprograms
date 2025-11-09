# Write a program that initialize a matrix called quantity
# Quantity = Row 0: 2, 4, 3, 6, 9 
#            Row 1: 5, 8, 9, 3, 7 
#            Row 2: 1, 4, 3, 2, 10
# Function that takes the matrix, rows, columns, and row number then reverse that row number in matrix

def reverse_matrix(matrix, rows, columns, row_number):
    if rows < 0 or rows >= len(matrix):
        print("Error: Row index {rows} is out of bounds.")
        return

    target_row = matrix[rows]
    target_row.reverse()

    print("Row ", rows, " was successfully reversed.")


Quantity = [[2, 4, 3, 6, 9], [5, 8, 9, 3, 7], [1, 4, 3, 2, 10]]

row_number = len(Quantity)
columns = len(Quantity[0]) if row_number > 0 else 0

print("Matrix before reversal: ")
for row in Quantity:
    print(row)

print("Calling the function reverse_matrix")
reverse_matrix(Quantity, 2, columns, row_number)
print("Matrix after reversal")
for row in Quantity:
    print(row)