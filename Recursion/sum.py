def show(n):
    if(n == 0):
        return 0
    return show(n-1) + n

sum = show(5)
print(sum)