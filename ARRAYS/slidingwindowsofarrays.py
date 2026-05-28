# it refuses the previous subarray calculation
# used in subarray and consecutive elements

# find maximum sum of size 3
# arr = [1, 2, 3, 4, 5, 6]
# 1 2 3 = 6
# 2 3 4 = 9
# 3 4 5 = 12

# formula
# new sum = old sum - old + new

arr = [1, 2, 3, 4, 5, 6]
k = 3
window_sum = sum(arr[:k])
mx = window_sum
for i in range(k, len(arr)):
    window_sum += arr[i]
    window_sum -= arr[i-k]
    mx = max(mx, window_sum)
print(mx)