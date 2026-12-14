import pandas as pd

# 1. Import dataset and inspect structure
df = pd.read_csv('sales_data.csv')
print("--- RAW DATA (First 5 Rows) ---")
print(df.head())
print("\n--- RAW INFO ---")
print(df.info())

# 2. Identify missing values and duplicates
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
print(f"\nDuplicate rows found: {df.duplicated().sum()}")

# 3. Clean the dataset
# Remove duplicate rows
df = df.drop_duplicates()

# Fix Price column first (remove '$' and ',' and convert to float)
df['Price'] = df['Price'].replace(r'[\$,]', '', regex=True).astype(float)

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Price'] = df['Price'].fillna(df['Price'].median())
df['City'] = df['City'].fillna('Unknown')
df['Product'] = df['Product'].fillna('Unknown')

# Fix inconsistent text (remove extra spaces and standardize capitalization)
for col in ['Customer_Name', 'City', 'Product']:
    df[col] = df[col].astype(str).str.strip().str.title()

# Correct date data type
df['Order_Date'] = pd.to_datetime(df['Order_Date'], format='mixed', errors='coerce')

# 4. Prepare data for further analysis
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.reset_index(drop=True)

print("\n--- CLEANED DATA ---")
print(df)
print("\n--- CLEANED MISSING VALUES ---")
print(df.isnull().sum())

# Bonus: Save the cleaned dataset as a new CSV file
df.to_csv('cleaned_sales_data.csv', index=False)
print("\nDone! Saved as 'cleaned_sales_data.csv'")