🧹 Data Cleaning & Preprocessing – Mall Customer Segmentation Dataset
📘 Project Overview

This project focuses on cleaning and preprocessing the Mall Customer Segmentation Dataset from Kaggle.
The objective is to prepare raw data for analysis by identifying and fixing issues like missing values, duplicates, inconsistent formatting, and incorrect data types.

🗂 Dataset Information

Dataset Name: Mall Customer Segmentation Data
Source: Kaggle – Mall Customer Segmentation Data

Columns:

Column	Description
CustomerID	Unique customer ID
Gender	Male / Female
Age	Age of customer
Annual Income (k$)	Annual income in thousand dollars
Spending Score (1-100)	Score assigned based on customer behavior and spending patterns
⚙️ Tools & Libraries Used

Python 3.10+

Pandas

NumPy

(Optional) Excel for manual cleaning and verification



🧾 Summary of Cleaning Operations
Task	Action	Description
Missing Values	Filled missing values	Used mean for Age, mode for Gender
Duplicates	Removed	Ensured all rows are unique
Text Formatting	Standardized gender labels	Converted to consistent “Male” / “Female”
Column Names	Renamed	Converted to lowercase, no spaces
Data Types	Corrected	Age → int, Income & Spending Score → float
Output File	Saved as CSV	cleaned_mall_customers.csv
📊 Cleaned Dataset Preview
customerid	gender	age	annual_income_k$	spending_score_1-100
1	Male	19	15.0	39.0
2	Male	21	15.0	81.0
3	Female	20	16.0	6.0
4	Female	23	16.0	77.0
5	Female	31	17.0	40.0


