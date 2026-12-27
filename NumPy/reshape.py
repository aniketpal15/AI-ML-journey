import numpy as np

print("Normal......")
arr = np.array([[1,2,3,0],[4,5,6,0],[7,8,9,0]])
print(arr)

print("\nReshaping the array........")
reshape_arr = arr.reshape((2,6))
print(reshape_arr)

print("\nFlatting an array into 1d array.........")
flat_arr = arr.flatten()
print(flat_arr)