def targetSum(a, z, n):
    count = 0
    for i in range(n):
        for j in range(i+1, n):
            if a[i] + a[j] == z:
                count += 1
        
    return count 



a = [ 1, -2, 1, 0, 5 ]
z = 0
n = len(a)

print(targetSum(a, z, n))