print("First Five Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Headphone", "Keyboard"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Units": [10, 25, 15, 30, 20],
    "Price": [50000, 15000, 20000, 2000, 1000],
    "Region": ["Chennai", "Trichy", "Madurai", "Chennai", "Trichy"]
}

df = pd.DataFrame(data)

print(df)units = np.array(df["Units"])
price = np.array(df["Price"])

sales = units * price

df["Total_Sales"] = sales

print("Individual Product Sales:")
print(sales)

print("\nTotal Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))df.loc[2, "Units"] = np.nan

print("Missing Values:")
print(df.isnull().sum())

df["Units"] = df["Units"].fillna(df["Units"].median())

df = df.drop_duplicates()

print("\nCleaned Dataset:")
print(df)print("Product Wise Sales:")
print(df[["Product", "Total_Sales"]])

print("\nRegion Wise Sales:")

region_sales = df.groupby("Region")["Total_Sales"].sum()

print(region_sales)

print("\nCategory Wise Sales:")

category_sales = df.groupby("Category")["Total_Sales"].sum()

print(category_sales)plt.figure(figsize=(8, 5))

plt.bar(df["Product"], df["Total_Sales"])

plt.title("Product Wise Sales Analysis")
plt.xlabel("Products")
plt.ylabel("Total Sales")

plt.xticks(rotation=30)

plt.show()
