def sum_recur(n):
    if n == 1 or n==0:
        return 1
    return sum_recur(n-1) + n

print(sum_recur(10))