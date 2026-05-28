# maximum array element means the largest element in the array.
# now we have to compare every elemet in array
# after sorting last element will be the maximum element but sorting takes O(nlogn) time complexity

arr = [10, 45, 7, 89, 23]

mx = arr[0]

for num in arr:
    if num > mx:
        mx = num

print("Maximum element is:", mx)