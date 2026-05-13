# SEARCHING & SORTING
import numpy as np
a = np.array([1,4,3,2,5,6,8,7])
print('Value of Array-A')
print(a)

print('Sorted Array: ')
print(np.sort(a))

print('Search the Even number')
x=np.where(a%2==0)
print(x)