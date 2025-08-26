import numpy as np

#1D Array
arr1 = np.array([1, 2, 3, 4, 5])
print("1D array:",arr1)

#2D Array
arr2 = np.array([[0,1, 2, 3, 4], [5, 6, 7, 8, 9]])
print("2D array:",arr2)

#Arrays of Zeros
zeros = np.zeros((4))
print("Zeros:\n", zeros)

#Arrays of ones
ones = np.ones((4))
print("ones:\n",ones)

#Range of numbers
range_arr = np.arange(0, 10, 2)
print("Range Array:",range_arr)

#Try work
a = np.array([10,20,30])
b = np.array([1,2,3])

print("Addition:",a + b)
print("Subtraction:",a - b)
print("Multiplication:",a * b)
print("Division:",a / b)
print("Mean:",np.mean(a))
print("Sum:",np.sum(a))