# Title Nailing Planks
# Author Kaiden Bowen
# To figure out how many planks get nailed in
# Assignment 2
# Date November 11th 2026

# checks if the first j nails nail every plank
def check(A, B, C, j):
    # size big enough for every position
    size = 2 * len(C) + 1
    # marks where nails are
    nails = [0] * size
    # put in the first j nails
    for i in range(j):
        nails[C[i]] = 1
    # running count of nails up to each spot
    count = [0] * size
    total = 0
    # build the running count
    for p in range(size):
        total = total + nails[p]
        count[p] = total
    # go through each plank
    for k in range(len(A)):
        # start of the plank
        start = A[k]
        # end of the plank
        end = B[k]
        # no nails between start and end, plank not nailed
        if count[end] - count[start - 1] == 0:
            return False
    # every plank is nailed
    return True


# finds the fewest nails needed to nail every plank
def solution(A, B, C):
    # smallest number of nails to try
    lo = 1
    # biggest number of nails to try
    hi = len(C)
    # -1 means it can't be done
    best = -1
    # binary search for the fewest nails
    while lo <= hi:
        # try the middle amount
        mid = (lo + hi) // 2
        # check if that many nails works
        ok = check(A, B, C, mid)
        # it works, save it and try fewer
        if ok == True:
            best = mid
            hi = mid - 1
        # it doesn't work, try more
        else:
            lo = mid + 1
    # return the fewest nails needed
    return best
