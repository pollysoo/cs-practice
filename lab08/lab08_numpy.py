import numpy as np

hours = np.array([0, 3, 6, 9, 12, 15, 18, 21])
line = np.linspace(0, 1, 5)
zeros = np.zeros(6)
unknown_table = np.array([[-1, -1, -1],
                          [-1, -1, -1]])
identity = np.eye(3, 3)

print('ex1')
print(hours)
print(hours.shape)
print(hours.ndim)
print(hours.size)
print(hours.dtype)

print('ex2')
print(hours[2], hours[-1], hours[2:6], hours[1::2], hours[::-1])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print('ex3')
print(temperatures.shape)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1,3])
print(temperatures[0])
print(temperatures[:,-1])
print(temperatures[:2, :3])
print(temperatures[0:1, 1:2])

print('ex4')
matrix = np.arange(1, 26).reshape(5, 5)
print(matrix[4], matrix[4].shape)
print(matrix[-2], matrix[-2].shape)
print(matrix[:, 3], matrix[:, 3].shape)
print(matrix[1:4, 2:5], matrix[1:4, 2:5].shape)
print(matrix[-2:, -2:], matrix[-2:, -2:].shape)

print('ex5')
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99       
changed_hours[1::2] = -1

print(changed_hours)
print(hours)

changed_matrix = matrix.copy()
changed_matrix[1] = 0
changed_matrix[:,-1] = -1
changed_matrix[1:3, 1:3] = 100

print(changed_matrix)
print(matrix)

print("ex6")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print(numbers.shape)
print(table.shape)
print(transposed.shape)