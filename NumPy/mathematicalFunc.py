import numpy as np

print("Normal......")
arr = np.array([[1,2,3,10],[4,5,6,20],[7,8,9,30]])
print(arr)

# Aggregation functions................
print("\nSum of all Elements.............")
print(np.sum(arr))

print("\nProduct of all Elements.............")
print(np.prod(arr))

print("\nMinimum value of all Elements.............")
print(np.min(arr))

print("\nMaximum value of all Elements.............")
print(np.max(arr))

print("\nstandard deviation of all Elements.............")
print(np.std(arr))

print("\nVariance of all Elements.............")
print(np.var(arr))

print("\nMedian of all Elements.............")
print(np.median(arr))

print("\nMean of all Elements.............")
print(np.mean(arr))

print("\nMinimum valued elemet index.............")
print(np.argmin(arr))

print("\nMaximum valued elemet index.............")
print(np.argmax(arr))



# Power Function...............
print("\nSquare of all elements and return array.............")
print(np.square(arr))

print("\nSquare root of all elements and return array.............")
print(np.sqrt(arr))

print("\nPower of all elements and return array.............")
print(np.pow(arr,3))



# Log and exponential .............
print("\nNatural Log of all elements and return array.............")
print(np.log(arr))

print("\nLog10 of all elements and return array.............")
print(np.log10(arr))

print("\nLog2 of all elements and return array.............")
print(np.log2(arr))

print("\nExponential of all elements and return array.............")
print(np.exp(arr))


# Rounding........
print("\nRounding of all elements and return array.............")
print(np.round(np.log2(arr)))

print("\nFloor value of all elements and return array.............")
print(np.floor(np.log2(arr)))

print("\nCeiling of all elements and return array.............")
print(np.ceil(np.log2(arr)))

print("\nRemove decimal of all elements and return array.............")
print(np.trunc(np.log2(arr)))



# Extras...........
print("\nUnique value of all elements and return array.............")
print(np.unique(arr))

print("\nSort all elements and return array.............")
print(np.sort(arr))

print("\nAbs value of all elements and return array.............")
print(np.abs(arr))