# Abs Distinct
# Author Kaiden Bowen
# To figure out how many unique absolute values there are
# Assignment 2
# Date November 12th 2026

# counts how many different absolute values are in A
def solution(A):
    # start at the front of the array
    i=0
    # go through the negative numbers (array is sorted)
    while i<len(A) and A[i]<0:
        # make the number positive
        A[i]=A[i]*-1
        i+=1
    # set removes duplicates, return how many are left
    return len(set(A))
