import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")
print("Odd Index Elements:", arr[1::2])
print("Array after adding 5:", arr + 5)