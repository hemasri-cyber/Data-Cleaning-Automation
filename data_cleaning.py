
import pandas as pd

# Load raw dataset
input_file = "task4_raw_customer_data.csv"
df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# 1. Remove duplicate records
df = df.drop_duplicates(subset="Customer_ID")

# 2. Remove extra spaces from text columns
text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# 3. Standardize text values
df["Customer_Name"] = df["Customer_Name"].str.title()
df["Gender"] = df["Gender"].str.strip().str.title().replace({
    "M": "Male",
    "F": "Female"
})
df["City"] = df["City"].str.title()
df["Payment_Method"] = df["Payment_Method"].str.title()
df["Order_Status"] = df["Order_Status"].str.title()
df["Email"] = df["Email"].str.lower()

# 4. Clean Age column
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df.loc[(df["Age"] < 1) | (df["Age"] > 100), "Age"] = pd.NA
df["Age"] = df["Age"].fillna(df["Age"].median())

# 5. Clean Purchase Amount
df["Purchase_Amount"] = pd.to_numeric(
    df["Purchase_Amount"], errors="coerce"
)
df.loc[df["Purchase_Amount"] <= 0, "Purchase_Amount"] = pd.NA
df["Purchase_Amount"] = df["Purchase_Amount"].fillna(
    df["Purchase_Amount"].median()
)

# 6. Fill missing text values
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")
df["Gender"] = df["Gender"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")
df["Order_Status"] = df["Order_Status"].fillna("Unknown")
df["Email"] = df["Email"].fillna("Not Provided")

# 7. Save cleaned dataset
output_file = "automatically_cleaned_customer_data.csv"
df.to_csv(output_file, index=False)

# 8. Display cleaning report
print("\nDATA CLEANING COMPLETED!")
print("Original rows:", 505)
print("Cleaned rows:", len(df))
print("Duplicate records removed:", 505 - len(df))
print("Remaining missing values:", df.isnull().sum().sum())
print("Cleaned file saved as:", output_file)
print("\nCleaned Dataset Preview:")
print(df.head())
