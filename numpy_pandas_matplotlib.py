# numpy_pandas_matplotlib.py
# Demonstrating NumPy, Pandas, and Matplotlib

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ----- NumPy -----
arr = np.array([10, 20, 30, 40, 50])
print("NumPy Array:", arr)
print("Mean:", np.mean(arr))
print("Standard Deviation:", np.std(arr))

# ----- Pandas -----
data = {
    "Name": ["Aarav", "Diya", "Kabir", "Nandini"],
    "Marks": [88, 92, 79, 95],
    "City": ["Delhi", "Mumbai", "Bangalore", "Pune"]
}
df = pd.DataFrame(data)
print("\nPandas DataFrame:\n", df)

# ----- Matplotlib -----
plt.plot(df["Name"], df["Marks"], marker='o', linestyle='--', color='purple')
plt.title("Student Marks Chart")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.grid(True)
plt.show()
