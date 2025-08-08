import pandas as pd

# Step 1 — Load dataset
df = pd.read_csv("housing.csv")  # Change to your dataset name
print("Dataset loaded successfully!\n")
print(df.head())

# Step 2 — Show available columns
print("\nAvailable columns in dataset:")
print(list(df.columns))

# Step 3 — Let user choose column names
price_col = input("Enter the column name for Price: ")
rooms_col = input("Enter the column name for Number of Rooms: ")

bath_col = None
if input("Does your dataset have a Bathrooms column? (y/n): ").lower() == "y":
    bath_col = input("Enter the column name for Bathrooms: ")

# Step 4 — Ask user for filters
min_price = float(input("Enter minimum price: "))
max_price = float(input("Enter maximum price: "))
min_rooms = float(input("Enter minimum number of rooms: "))
max_rooms = float(input("Enter maximum number of rooms: "))

if bath_col:
    min_bath = float(input("Enter minimum number of bathrooms: "))
    max_bath = float(input("Enter maximum number of bathrooms: "))

# Step 5 — Apply filters
filtered_df = df[
    (df[price_col] >= min_price) &
    (df[price_col] <= max_price) &
    (df[rooms_col] >= min_rooms) &
    (df[rooms_col] <= max_rooms)
]

if bath_col:
    filtered_df = filtered_df[
        (df[bath_col] >= min_bath) &
        (df[bath_col] <= max_bath)
    ]

# Step 6 — Show results
print("\nHouses matching your criteria:")
if filtered_df.empty:
    print("❌ No houses found for given criteria.")
else:
    print(filtered_df)

# Step 7 — Save results
filtered_df.to_csv("filtered_houses.csv", index=False)
print("\nResults saved to 'filtered_houses.csv'")
