import os
import pandas as pd
import matplotlib.pyplot as plt

# This line finds the folder where Question5.py is actually saved
current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, "health_data.csv")

# 1. Check if file exists AND is not empty
if os.path.exists(path):
    if os.stat(path).st_size > 0:
        print("File found! Loading data...")
        df = pd.read_csv(path)
        
        # 2. Basic processing
        if not df.empty:
            print("Columns found:", df.columns.tolist())
            
            # Map gender if column exists
            if 'gender' in df.columns:
                df['gender_num'] = df['gender'].str.upper().map({'M': 1, 'F': 0})

            # 3. Plotting Weight vs Height
            plt.figure(figsize=(8, 5))
            plt.scatter(df['weight'], df['height'], color='blue')
            plt.title("Weight vs Height")
            plt.xlabel("Weight")
            plt.ylabel("Height")
            plt.grid(True)
            plt.show()

            # 4. Plotting Age vs Weight
            plt.figure(figsize=(8, 5))
            plt.scatter(df['age'], df['weight'], color='green')
            plt.title("Age vs Weight")
            plt.xlabel("Age")
            plt.ylabel("Weight")
            plt.grid(True)
            plt.show()
    else:
        print(f"Error: The file at {path} is empty.")
else:
    print(f"Error: Could not find 'health_data.csv' at: {path}")
    print("Please ensure the CSV is in the same folder as this script.")
    