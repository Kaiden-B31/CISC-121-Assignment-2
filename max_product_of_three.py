# Title Max Product of Three
# Author Kaiden Bowen
# To find the largest product of three integers
# Assignment 2
# Date November 11th 2026

# finds the largest product of any three numbers in A
def solution(A):
    # sort smallest to biggest
    A.sort()
    # product of the two smallest (two negatives make a positive)
    negative_product = A[0]*A[1]
    # product of the second and third biggest
    positive_product = A[-2]*A[-3]
    # biggest number is positive
    if A[-1]>0:
        # use whichever pair gives the bigger product
        if positive_product>negative_product:
            return A[-1]*positive_product
        else:
            return A[-1]*negative_product
    # biggest number is not positive, use the three biggest
    else:
        return A[-1]*positive_product
