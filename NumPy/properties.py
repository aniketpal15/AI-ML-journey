import numpy as np

print("Normal......")
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr)

print("\nShape of array........")
print(arr.shape)

print("\nSize of array........")
print(arr.size)

print("\nData type of the array........")
print(arr.dtype)

print("\nDimentions of array........")
print(arr.ndim)

print("\nChange datatype of array........")
print(arr.astype(np.str_))