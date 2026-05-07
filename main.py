import pandas as pd
import matplotlib.pyplot as plt
import os

file_name = "expenses.csv"

# Create CSV file if not exists
if not os.path.exists(file_name):
    df = pd.DataFrame(columns=["Category", "Amount"])
    df.to_csv(file_name, index=False)

# User input
category = input("Enter Expense Category: ")
amount = float(input("Enter Amount: "))

# Load existing data
df = pd.read_csv(file_name)

# Add new expense
new_data = pd.DataFrame({
    "Category": [category],
    "Amount": [amount]
})

df = pd.concat([df, new_data], ignore_index=True)

# Save updated data
df.to_csv(file_name, index=False)

# Display all expenses
print("\nAll Expenses:")
print(df)

# Total expense
total = df["Amount"].sum()
print("\nTotal Expense:", total)

# Graph
category_total = df.groupby("Category")["Amount"].sum()

plt.figure(figsize=(6,6))
category_total.plot(kind="pie", autopct="%1.1f%%")

plt.title("Expense Distribution")
plt.ylabel("")

plt.show()