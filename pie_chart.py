# Install required libraries if not already installed:
# pip install pandas openpyxl matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
# Replace 'data.xlsx' with your actual file name
df = pd.read_excel(r"C:\Users\uterc\Documents\Learn Git\data.xlsx")

# Example: assume your Excel has two columns: "Category" and "Value"
# Category = labels, Value = numbers

# Create pie chart
plt.figure(figsize=(6,6))
plt.pie(df["Value"], labels=df["Category"], autopct="%1.1f%%", startangle=90)
plt.title("Pie Chart from Excel Data")
plt.show()
