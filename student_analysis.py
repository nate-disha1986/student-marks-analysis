import pandas as pd
import matplotlib.pyplot as plt

# Sample Data
data = {
    "Name": ["Amit", "Riya", "John", "Sneha", "Rahul"],
    "Marks": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

# Show Data
print("\nStudent Data:\n", df)

# Average Marks
avg = df["Marks"].mean()
print("\nAverage Marks:", avg)

# Topper
topper = df.loc[df["Marks"].idxmax()]
print("\nTopper:", topper["Name"], "-", topper["Marks"])

# Plot Graph
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
