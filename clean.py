# SELF-ASSESSMENT

# 1. Filling feels the most ambiguous. Before deciding, I would want to know 
# why the information is missing and whether other records could help 
# determine the correct value.

# 2. My comments explain why I made each cleaning decision. I filled missing 
# quantities to keep useful order records, dropped rows missing order IDs or 
# dates because they are essential identifiers, and removed duplicate rows to 
# avoid counting orders twice. I also kept negative revenue because it represents 
# customer returns.

# 3. I was surprised by how much the mean revenue ($440.97) differed from the 
# median ($145.49). I also noticed missing customer information and inconsistent 
# dates.


import pandas as pd

# EXERCISE 1

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# DATA QUALITY ISSUES OBSERVED:
# 1. Customer ID has 362 missing values (7.54% of the dataset).
# 2. Region has 111 missing values (2.31% of the dataset).
# 3. Order ID has 31 missing values (0.65% of the dataset).
# 4. Order Date is stored as a string instead of a datetime.
# 5. Unit Price is stored as a string instead of a numeric value.

# EXERCISE 2

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())



# EXERCISE 3

# Save the original shape so we can compare later
before = df.shape

# Fill missing quantities with the average quantity
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

# Drop rows missing essential order identifiers
df = df.dropna(subset=['order_id', 'order_date'])

# Print the shapes before and after cleaning
print("Before:", before)
print("After:", df.shape)

# Check remaining missing values
print(df.isnull().sum())


# EXERCISE 4

# Convert order_date to datetime
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

# Count dates that could not be converted
print("Invalid dates:", df['order_date'].isna().sum())

# Remove dollar signs and commas, then convert unit_price to float
df['unit_price'] = df['unit_price'].str.replace("$", "", regex=False)
df['unit_price'] = df['unit_price'].str.replace(",", "", regex=False)
df['unit_price'] = df['unit_price'].astype(float)

# Convert quantity_sold to integer
df['quantity_sold'] = df['quantity_sold'].astype(int)

# Calculate revenue and round to 2 decimal places
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

# Check the new data types
print(df.dtypes)


# EXERCISE 5

# Count duplicate rows
print("Duplicates:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Print the updated shape
print("Shape after removing duplicates:", df.shape)



# EXERCISE 6

print(df.describe())

# Suspicious statistics:
# 1. Negative revenue may look unusual, but it represents customer returns.
#    These are legitimate transactions, so I will keep them.
# 2. A maximum quantity of 9,999 is suspicious because it is likely a
#    placeholder or data-entry error rather than a real order.

# Remove rows where quantity_sold is 9,999 because it is an invalid placeholder.
df = df[df['quantity_sold'] != 9999]

print("Shape after removing placeholder quantities:", df.shape)


# EXERCISE 7

# Save the cleaned DataFrame
df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV normally and check the information
check = pd.read_csv("data/clean_sales.csv")
print(check.info())

# Reload with order_date parsed as a date
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df.info())