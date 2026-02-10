def list(l, idx=1):
    if(idx == len(l)):
        return
    print(l[idx])
    list(l, idx+1)

fruits = ['mango', 'banana', 'apple', 'orange']
list(fruits)