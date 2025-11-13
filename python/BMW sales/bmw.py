import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
bmw_sales_data = pd.read_csv(r"BMW sales\bmw.csv")
bmw_sales_data.info()
print(bmw_sales_data.describe())
bmw_sales_data.ffill()
bmw_sales_data["Price_USD"] = bmw_sales_data["Price_USD"]*88.70

# convert price into indian standard form
def format_indian_rupees(num):
    if pd.isna(num):
        return num
    
    s = f"{num:.2f}"
    
    parts = s.split('.')
    integer_part = parts[0]
    decimal_part = '.' + parts[1]

    if len(integer_part) <= 3:
        formatted_integer = integer_part
    else:
        last_three = integer_part[-3:]
        rest = integer_part[:-3]
        
        formatted_rest = ""
        while len(rest) > 2:
            formatted_rest = "," + rest[-2:] + formatted_rest
            rest = rest[:-2]
        formatted_rest = rest + formatted_rest
        
        formatted_integer = formatted_rest + "," + last_three

    return formatted_integer + decimal_part

# changing column name
bmw_sales_data.rename({'Price_USD': 'Price_IND'}, axis=1, inplace=True)
bmw_sales_data.duplicated()
print(bmw_sales_data.columns)

# which car sold at highest price in year 2020
car_2020 = bmw_sales_data[bmw_sales_data["Year"] == 2020]
car_2020_id=car_2020['Price_IND'].idxmax()
max_sales_details = bmw_sales_data.loc[car_2020_id]
print(f"Model: {max_sales_details['Model']}")
print(f"Price: {format_indian_rupees(max_sales_details['Price_IND'])}")

# total nummber of car sold per year
for i in range(2010,2025):
    print(f"Total number of car sold in {i} is : {bmw_sales_data[bmw_sales_data['Year'] == i].shape[0]}")
# or print(bmw_sales_data.groupby("Year")["Model"].count())

# most common model model of BMW sold
model_counts = bmw_sales_data['Model'].value_counts()
print(model_counts)
most_common_model = bmw_sales_data["Model"].mode()[0]
count = model_counts.max()
print(f"The most common model is: {most_common_model} with {count} units sold.")

# highest and lowest price per model
highest_priced_row = bmw_sales_data.loc[bmw_sales_data['Price_IND'].idxmax()]
print("--- Highest Priced Model ---")
print(f"  Model: {highest_priced_row['Model']}")
print(f"  Price: {format_indian_rupees(highest_priced_row['Price_IND'])}")
print(f"  Year: {highest_priced_row['Year']}")

lowest_priced_row = bmw_sales_data.loc[bmw_sales_data['Price_IND'].idxmin()]
print("\n--- Lowest Priced Model ---")
print(f"  Model: {lowest_priced_row['Model']}")
print(f"  Price: {format_indian_rupees(lowest_priced_row['Price_IND'])}")
print(f"  Year: {lowest_priced_row['Year']}")



#average price per year.
avg_price = bmw_sales_data.groupby('Year')['Price_IND'].mean().apply(format_indian_rupees)
print(avg_price)

#average price per fule type 
print(bmw_sales_data.groupby("Fuel_Type")["Price_IND"].mean().apply(format_indian_rupees))

groupby_model = bmw_sales_data.groupby("Fuel_Type")["Price_IND"].count().apply(format_indian_rupees)
print(groupby_model)

# total number of car as per fule type 
print(bmw_sales_data.groupby("Fuel_Type")["Model"].count())



# Plot 1: Bar Chart – Total sales per BMW model.
plt.figure(figsize=(12, 7))
sales_per_model = bmw_sales_data.groupby('Model')['Sales_Volume'].sum().sort_values(ascending=False)
plt.bar(sales_per_model.index, sales_per_model.values, color='royalblue')
plt.title('Total Sales Volume per BMW Model', fontsize=16)
plt.xlabel('BMW Model', fontsize=12)
plt.ylabel('Total Sales Volume', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("Total sales per BMW model.png")
plt.show()


# Plot 2: Line Chart – Average price trend over years.
plt.figure(figsize=(10, 6))
avg_price_per_year = bmw_sales_data.groupby('Year')['Price_IND'].mean()
plt.plot(avg_price_per_year.index, avg_price_per_year.values, marker='o', color='green', linestyle='-')
plt.title('Average Price Trend of BMW Cars Over Years', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Average Price (in IND)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.savefig("Average price trend over years.png")
plt.show()


# Plot 3: Pie Chart – Distribution by fuel type.
plt.figure(figsize=(10, 10))
fuel_counts = bmw_sales_data['Fuel_Type'].value_counts()
colors = plt.cm.Pastel1(np.arange(len(fuel_counts))/len(fuel_counts))
plt.pie(fuel_counts.values, 
        labels=fuel_counts.index, 
        autopct='%1.1f%%',
        startangle=140,
        colors=colors,
        pctdistance=0.85)

# Draw a circle to make it a donut chart
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)
plt.title('Distribution by Fuel Type', fontsize=16)
plt.axis('equal') 
plt.tight_layout()
plt.savefig("Distribution by fuel type.png")
plt.show()


# Plot 4: Histogram – Price distribution.
plt.figure(figsize=(10, 6))
price_data = bmw_sales_data['Price_IND'].dropna()
plt.hist(price_data, bins=30, color='darkorange', edgecolor='black', alpha=0.7)
plt.title('Distribution of BMW Car Prices', fontsize=16)
plt.xlabel('Price (in IND)', fontsize=12)
plt.ylabel('Frequency (Number of Cars)', fontsize=12)
plt.ticklabel_format(style='plain', axis='x')
def crore_formatter(x, pos):
    return f'{x/1e7:.1f} Cr'
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()  
plt.savefig("Price distribution.png")
plt.show()

bmw_sales_data.to_csv("bmw_cleaned.csv", index=False)
