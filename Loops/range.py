# range functions returns a sequence of numbers, starting from 0 by default, and increments by 1(by default), and stops before a specified number
# renge (start?, stop, step?)

# range(5) start=0, step=1, end=5

print(range(5))
print()
# 1-way of representation

for i in range(10): # range(stop)
    print(i)
print()
# 2-way of representation

for i in range(2,10): # range(start, stop)
    print(i)
print()
# 3-way of representation

for i in range(2,100,5): # range(start, stop, step)
    print(i)
print()