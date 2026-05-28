arr = [10, 9, 11, 4, 1]

larg = [0]
sec_larg = [0]

for num in arr :
    if num > larg[0] :
        sec_larg[0] = larg[0]
        larg[0] = num
    elif num > sec_larg[0] and num != larg[0] :
        sec_larg[0] = num

print("Largest element is:", larg[0])
print("Second largest element is:", sec_larg[0])