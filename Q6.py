import pandas as pd
import numpy as np
import os

# Get correct path of the CSV file (same folder as script)
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "health_data.csv")

# 1. Check file exists
if not os.path.exists(file_path):
    print("Error: health_data.csv not found in the same folder as this script.")
    exit()

# 2. Read CSV safely
try:
    df = pd.read_csv(file_path)
except Exception as e:
    print("Error reading file:", e)
    exit()

# 3. Check required columns
required_columns = ['weight', 'height']

if not all(col in df.columns for col in required_columns):
    print("Error: CSV must contain 'weight' and 'height' columns.")
    exit()

# 4. Convert to numeric (safe handling)
df['weight'] = pd.to_numeric(df['weight'], errors='coerce')
df['height'] = pd.to_numeric(df['height'], errors='coerce')

# Remove invalid rows
df = df.dropna(subset=['weight', 'height'])

# 5. BMI Calculation
df['BMI'] = df['weight'] / (df['height'] ** 2)

# Replace invalid values
df['BMI'] = df['BMI'].replace([np.inf, -np.inf], np.nan)

# 6. Health categories
bins = [0, 18.5, 25, 30, 35, float('inf')]
labels = ["Underweight", "Healthy", "Overweight", "High Risk", "Critical"]

df['Health_Status'] = pd.cut(df['BMI'], bins=bins, labels=labels, right=False)

# 7. Output preview
print("\nUpdated Data Preview:")
print(df.head())

# 8. Save output file
output_path = os.path.join(current_dir, "updated_health_data.csv")
df.to_csv(output_path, index=False)

print("\nSuccess: 'updated_health_data.csv' has been created.")
