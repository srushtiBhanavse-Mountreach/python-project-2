import numpy as np

arr = np.random.randint(1, 51, 20)

print(arr)
print("Min:", arr.min(), "Index:", arr.argmin())
print("Max:", arr.max(), "Index:", arr.argmax())
print("Sum:", arr.sum())
print("Mean:", arr.mean())
print("Std:", arr.std())