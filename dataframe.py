import pandas as pd

# Sample employee data
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Role": ["Engineer", "Manager", "Engineer", "Analyst"],
    "Salary": [85000, 95000, 87000, 72000],
}

# Create DataFrame
df = pd.DataFrame(data)

print("\n--- First few rows ---")
print(df.head())

# Average salary
avg_salary = df["Salary"].mean()
print("\nAverage salary:", avg_salary)

# Filter engineers
engineers = df[df["Role"] == "Engineer"]
print("\n--- Engineers ---")
print(engineers)
