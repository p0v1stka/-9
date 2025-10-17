import numpy as np

powers_of_3 = np.array([3**i for i in range(16)])

matrix = powers_of_3.reshape(4, 4)
print("Початкова матриця (4x4) зі степенями числа 3:")
print(matrix)

matrix[matrix % 10 == 3] = 0
print("\nМатриця після заміни елементів, що закінчуються на 3:")
print(matrix)

column_sums = matrix.sum(axis=0)
print(f"\nСуми стовпчиків масиву: {column_sums}")