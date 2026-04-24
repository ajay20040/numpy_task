import numpy as np

# Define matrices
M1 = np.array([[1, 2], [3, 4]])
M2 = np.array([[5, 6], [7, 8]])

print("Matrix M1:\n", M1)
print("Matrix M2:\n", M2)

# Matrix Addition
sum_matrix = np.add(M1, M2)
print("\nSum of matrices:\n", sum_matrix)

# Matrix Multiplication
product_matrix = np.matmul(M1, M2)
print("\nProduct of matrices:\n", product_matrix)

# Transpose of matrix
transpose_M1 = np.transpose(M1)
print("\nTranspose of M1:\n", transpose_M1)

# Determinant
det_M1 = np.linalg.det(M1)
print("\nDeterminant of M1:", det_M1)

# Inverse check
if abs(det_M1) > 1e-6:
    inv_M1 = np.linalg.inv(M1)
    print("\nInverse of M1:\n", inv_M1)
else:
    print("\nM1 is not invertible")