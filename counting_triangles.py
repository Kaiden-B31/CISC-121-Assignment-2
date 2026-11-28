# Counting Triangles
# Author Kaiden Bowen
# To figure out how many triangles can be made from the array
# Assignment 2
# Date November 12th 2026

# counts how many triangles can be made from the numbers in A
def solution(A):
    # sort smallest to biggest
    A.sort()
    # length of the array
    n = len(A)
    # number of triangles found
    count = 0
    # first side
    for p in range(0, n-2):
        # third side starts two spots ahead
        r=p+2
        # second side
        for q in range(p+1, n-1):
            # move r while the third side is shorter than the other two added
            while r<n and A[r]<A[q]+A[p]:
                r=r+1
            # every side between q and r makes a triangle
            count= count + (r-q-1)
    # return the total triangles
    return count
