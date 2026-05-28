# using two variables to move through array smartly
# sometimes 1 pointer is at the starting and 1 is at the end (used  in sorted array , pair sums)
# sometimes both pointers starts from left and moves with different speed 
# (used in removing duplicates, sliding windows)
# use to reduce time complexity and to avoid nested loops
# time complexity is O(n) and space complexity is O(1)


# find a pair whose sum is 10?

arr = [1 , 2 , 3 , 4, 6, 8]

target = 10
l = 0 
r = len(arr)-1

while l < r :
    s = arr[l] + arr[r]

    if s == target :
        print("Pair found: ", arr[l], arr[r])
        break

    elif s < target :
        l += 1

    else:
        r -= 1