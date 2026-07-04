import numpy as np

arr = np.random.randn(6,6)

print("Shape:", arr.shape)
print("Size:", arr.size)
print("Type:", arr.dtype)

print("Max Index:", np.unravel_index(arr.argmax(), arr.shape))
print("Min Index:", np.unravel_index(arr.argmin(), arr.shape))

print("Top Left:\n", arr[:3,:3])

arr[arr < 0] = abs(arr[arr < 0])

print("Mean:", arr.mean())