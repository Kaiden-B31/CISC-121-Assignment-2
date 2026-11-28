# Minimum Abs Sum of Two
# Author Kaiden Bowen
# To figure out how the smallest addition of 2 numbers absolute value in a array
# Assignment 2
# Date November 12th 2026

# finds the smallest absolute value of any two numbers added together
def solution(A):
    # sort smallest to biggest
    A.sort()
    # left pointer at the start
    i=0
    # right pointer at the end
    j=len(A)-1
    # -1 means nothing found yet
    smallest = -1
    # loop until the pointers cross
    while i<=j:
        # save this sum if it is the smallest so far
        if abs(A[i]+A[j]) < smallest or smallest==-1:
            smallest=abs(A[i]+A[j])
        # right number is bigger, move right pointer left
        if abs(A[i])<abs(A[j]):
            j-=1
        # left number is bigger, move left pointer right
        elif abs(A[i])>abs(A[j]):
            i+=1
        # they are equal, can't get any smaller
        else:
            return smallest
    # return the smallest sum
    return smallest
