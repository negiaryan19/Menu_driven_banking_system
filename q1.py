# Square of side 'N'
# Problem Description: You are given an integer n. Your task is to return a square pattern of size n x n made up of the character '*', represented as a list of strings.

# Input Parameters:
# n (int): The size of the square (number of rows and columns).

def square(n):
    pattern = []
    for i in range(n):
        pattern.append('*' * n )