import os
import pandas as pd

# 1. List your raw CSV files from the same folder as this script
base_dir = os.path.dirname(os.path.abspath(__file__))
file_names = [
    os.path.join(base_dir, 'daily_sales_data_0.csv'),
    os.path.join(base_dir, 'daily_sales_data_1.csv'),
    os.path.join(base_dir, 'daily_sales_data_2.csv'),
]

# Create an empty list to store the cleaned dataframes
cleaned_data = []

for file in file_names:
    # Read the CSV file using pandas
    df = pd.read_csv(file)
    
    # 2. Filter: Keep only rows where the 'product' column equals 'Pink Morsels'
    # (Note: Double-check the exact spelling/casing of your product column in the CSV)
    df_pink = df[df['product'].str.lower() == 'pink morsel'].copy()
    
    # 3. Squish/Calculate: Multiply quantity by price to create a 'sales' column
    # First, make sure they are numbers (remove any currency signs like '$' if present)
    df_pink['price'] = df_pink['price'].astype(str).str.replace('$', '').astype(float)
    df_pink['quantity'] = df_pink['quantity'].astype(int)
    
    df_pink['sales'] = df_pink['quantity'] * df_pink['price']
    
    # 4. Keep only the required columns: Sales, Date, Region
    df_final = df_pink[['sales', 'date', 'region']]
    
    # Add the cleaned data to our list
    cleaned_data.append(df_final)

# Combine all three cleaned files into one big table
final_df = pd.concat(cleaned_data, ignore_index=True)

# 5. Save the final output to a new CSV file
final_df.to_csv('formatted_pink_morsels_sales.csv', index=False)

print("Data processing complete! Saved as formatted_pink_morsels_sales.csv")