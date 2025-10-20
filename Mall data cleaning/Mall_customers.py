import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Step 2: Inspect data
print(df.info())
print(df.head())

# Step 3: Check for missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

# Step 4: Handle missing values (if any)
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Annual Income (k$)'] = df['Annual Income (k$)'].fillna(df['Annual Income (k$)'].mean())
df['Spending Score (1-100)'] = df['Spending Score (1-100)'].fillna(df['Spending Score (1-100)'].mean())

# Step 5: Remove duplicates
df = df.drop_duplicates()

# Step 6: Standardize text columns (Gender)
df['Gender'] = df['Gender'].str.strip().str.lower()
df['Gender'] = df['Gender'].replace({'male':'Male', 'female':'Female'})

# Step 7: Rename columns to clean format
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('(', '').str.replace(')', '')

# Step 8: Check data types and fix if needed
df['age'] = df['age'].astype(int)
df['annual_income_k$'] = df['annual_income_k$'].astype(float)
df['spending_score_1-100'] = df['spending_score_1-100'].astype(float)

# Step 9: Final check
print("\nAfter Cleaning:")
print(df.info())
print(df.head())

# Step 10: Save cleaned dataset
df.to_csv("cleaned_mall_customers.csv", index=False)
print(" Cleaned dataset saved as 'cleaned_mall_customers.csv'")
