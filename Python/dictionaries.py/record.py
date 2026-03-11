import csv
import random
from datetime import datetime, timedelta

# 1. Define the column headers for your dataset
headers = ["Transaction_ID", "Date", "Product_Category", "Quantity", "Unit_Price", "Total_Revenue", "Region"]

# 2. Set up pools of data to randomly choose from
categories = ["Software License", "Hardware", "Consulting", "Cloud Storage"]
regions = ["North America", "Europe", "Asia", "South America"]

# 3. Generate exactly 200 records
data = []
start_date = datetime(2025, 1, 1)

for i in range(1, 201):
    t_id = f"TRX-{1000 + i}"
    
    # Generate a random date within the year
    days_offset = random.randint(0, 365)
    trx_date = (start_date + timedelta(days=days_offset)).strftime("%Y-%m-%d")
    
    category = random.choice(categories)
    quantity = random.randint(1, 10)
    
    # Assign a logical price based on the category
    if category == "Software License":
        price = 150.00
    elif category == "Hardware":
        price = 850.00
    elif category == "Consulting":
        price = 300.00
    else:
        price = 50.00
        
    total = quantity * price
    region = random.choice(regions)
    
    # Append the row to our data list
    data.append([t_id, trx_date, category, quantity, price, total, region])

# 4. Write everything to a physical CSV file
filename = "sales_data_200.csv"
with open(filename, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(headers) # Write the top header row
    writer.writerows(data)   # Write all 200 rows of data

print(f"Success! {filename} has been created in your current folder.")