"""
utils/matrix.py

Matrix Utilities using SymPy
"""

from sympy import Matrix


class MatrixCalculator:

    @staticmethod
    def create(data):
        """
        data example:
        [[1,2],[3,4]]
        """
        return Matrix(data)

    @staticmethod
    def add(matrix1, matrix2):

        return Matrix(matrix1) + Matrix(matrix2)

    @staticmethod
    def subtract(matrix1, matrix2):

        return Matrix(matrix1) - Matrix(matrix2)

    @staticmethod
    def multiply(matrix1, matrix2):

        return Matrix(matrix1) * Matrix(matrix2)

    @staticmethod
    def scalar_multiply(matrix, scalar):

        return scalar * Matrix(matrix)

    @staticmethod
    def transpose(matrix):

        return Matrix(matrix).T

    @staticmethod
    def inverse(matrix):

        return Matrix(matrix).inv()

    @staticmethod
    def determinant(matrix):

        return Matrix(matrix).det()

    @staticmethod
    def rank(matrix):

        return Matrix(matrix).rank()

    @staticmethod
    def trace(matrix):

        return Matrix(matrix).trace()

    @staticmethod
    def eigenvalues(matrix):

        return Matrix(matrix).eigenvals()

    @staticmethod
    def eigenvectors(matrix):

        return Matrix(matrix).eigenvects()

    @staticmethod
    def identity(size):

        return Matrix.eye(size)

    @staticmethod
    def zeros(rows, cols):

        return Matrix.zeros(rows, cols)

    @staticmethod
    def ones(rows, cols):

        return Matrix.ones(rows, cols)

    @staticmethod
    def diagonal(values):

        return Matrix.diag(*values)

    @staticmethod
    def reshape(matrix, rows, cols):

        return Matrix(matrix).reshape(rows, cols)

    @staticmethod
    def is_square(matrix):

        m = Matrix(matrix)

        return m.rows == m.cols

    @staticmethod
    def dimensions(matrix):

        m = Matrix(matrix)

        return m.rows, m.cols

    @staticmethod
    def pretty(matrix):

        return Matrix(matrix).pretty()