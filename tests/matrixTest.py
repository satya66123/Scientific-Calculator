from utils.matrix import MatrixCalculator


A = [
    [1, 2],
    [3, 4]
]

B = [
    [5, 6],
    [7, 8]
]

print("Addition")
print(MatrixCalculator.add(A, B))

print()

print("Subtraction")
print(MatrixCalculator.subtract(A, B))

print()

print("Multiplication")
print(MatrixCalculator.multiply(A, B))

print()

print("Transpose")
print(MatrixCalculator.transpose(A))

print()

print("Determinant")
print(MatrixCalculator.determinant(A))

print()

print("Inverse")
print(MatrixCalculator.inverse(A))

print()

print("Rank")
print(MatrixCalculator.rank(A))

print()

print("Trace")
print(MatrixCalculator.trace(A))

print()

print("Identity")
print(MatrixCalculator.identity(3))

print()

print("Zeros")
print(MatrixCalculator.zeros(2,3))

print()

print("Ones")
print(MatrixCalculator.ones(2,2))

print()

print("Diagonal")
print(MatrixCalculator.diagonal([1,2,3]))

print()

print("Dimensions")
print(MatrixCalculator.dimensions(A))

print()

print("Square")
print(MatrixCalculator.is_square(A))

print()

print("Eigenvalues")
print(MatrixCalculator.eigenvalues(A))

print()

print("Eigenvectors")
print(MatrixCalculator.eigenvectors(A))